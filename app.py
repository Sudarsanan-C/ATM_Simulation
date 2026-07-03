import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime

app = Flask(__name__)
# Use environment variable for secret key in production
app.secret_key = os.environ.get('SECRET_KEY', 'dev-atm-sim-key-change-in-production')

INITIAL_BALANCE = 1000.00


def init_account():
    """Initialize session with default account data if not already set."""
    if 'balance' not in session:
        session['balance'] = INITIAL_BALANCE
    if 'transactions' not in session:
        session['transactions'] = []


@app.route('/')
def index():
    init_account()
    return render_template('index.html', balance=session['balance'])


@app.route('/deposit', methods=['GET', 'POST'])
def deposit():
    init_account()
    if request.method == 'POST':
        try:
            amount = round(float(request.form.get('amount', 0)), 2)
            if amount <= 0:
                flash('Please enter a positive amount.', 'error')
            elif amount > 1_000_000:
                flash('Amount exceeds maximum deposit limit of $1,000,000.', 'error')
            else:
                session['balance'] = round(session['balance'] + amount, 2)
                session['transactions'].append({
                    'type': 'Deposit',
                    'amount': amount,
                    'balance': session['balance'],
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                })
                session.modified = True
                flash(f'Successfully deposited ${amount:,.2f}.', 'success')
                return redirect(url_for('index'))
        except (ValueError, TypeError):
            flash('Invalid amount. Please enter a valid number.', 'error')
    return render_template('deposit.html', balance=session['balance'])


@app.route('/withdraw', methods=['GET', 'POST'])
def withdraw():
    init_account()
    if request.method == 'POST':
        try:
            amount = round(float(request.form.get('amount', 0)), 2)
            if amount <= 0:
                flash('Please enter a positive amount.', 'error')
            elif amount > session['balance']:
                flash('Insufficient funds. Cannot withdraw more than available balance.', 'error')
            else:
                session['balance'] = round(session['balance'] - amount, 2)
                session['transactions'].append({
                    'type': 'Withdrawal',
                    'amount': amount,
                    'balance': session['balance'],
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                })
                session.modified = True
                flash(f'Successfully withdrew ${amount:,.2f}.', 'success')
                return redirect(url_for('index'))
        except (ValueError, TypeError):
            flash('Invalid amount. Please enter a valid number.', 'error')
    return render_template('withdraw.html', balance=session['balance'])


@app.route('/history')
def history():
    init_account()
    transactions = list(reversed(session.get('transactions', [])))
    return render_template('history.html', transactions=transactions, balance=session['balance'])


@app.route('/reset')
def reset():
    session.clear()
    flash('Account has been reset to the initial balance.', 'success')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
