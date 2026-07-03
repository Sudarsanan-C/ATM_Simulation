# ATM Simulation

[![CI](https://github.com/your-username/ATM_Simulation/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/ATM_Simulation/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A web-based ATM (Automated Teller Machine) simulation application built with Flask. Manage your account balance with intuitive deposit and withdrawal operations, track transaction history, and test the system with a comprehensive test suite.

## 🎯 Features

- **Deposit Money** — Add funds to your account instantly
- **Withdraw Money** — Safely withdraw with balance validation
- **Check Balance** — Real-time balance display on the dashboard
- **Transaction History** — View all deposits and withdrawals with timestamps
- **Account Reset** — Reset to initial balance for testing
- **Responsive Design** — Works on desktop and mobile devices
- **Input Validation** — Prevents invalid operations (overdrafts, negative amounts)

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- pip or your Python package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/ATM_Simulation.git
   cd ATM_Simulation
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the Flask development server:
```bash
python app.py
```

The app will be available at **http://127.0.0.1:5000**

### Using the Application

1. **Dashboard** — View your current balance and quick-action buttons
2. **Deposit** — Click "Deposit" and enter an amount to add funds
3. **Withdraw** — Click "Withdraw" and enter an amount (must not exceed balance)
4. **History** — Click "Transaction History" to see all past transactions
5. **Reset** — Click "Reset Account" at the bottom of the dashboard to return to the initial $1,000 balance

**Example workflow:**
- Start with $1,000 initial balance
- Deposit $500 → Balance: $1,500
- Withdraw $200 → Balance: $1,300
- View all transactions in History

## 🧪 Testing

The application includes a comprehensive test suite with 13 unit tests covering:

- Balance updates after deposits and withdrawals
- Prevention of overdrafts (cannot withdraw more than available balance)
- Proper transaction recording with timestamps
- Rejection of invalid operations (zero/negative amounts)
- Transaction history accuracy

### Run Tests

```bash
python -m pytest tests.py -v
```

### Expected Output

```
tests.py::ATMTestCase::test_cannot_withdraw_more_than_available_balance PASSED
tests.py::ATMTestCase::test_deposit_rejects_negative_amount PASSED
tests.py::ATMTestCase::test_deposit_rejects_zero_amount PASSED
tests.py::ATMTestCase::test_deposit_transaction_recorded_properly PASSED
tests.py::ATMTestCase::test_deposit_updates_balance_correctly PASSED
tests.py::ATMTestCase::test_failed_withdrawal_not_recorded_in_history PASSED
tests.py::ATMTestCase::test_history_page_displays_transactions PASSED
tests.py::ATMTestCase::test_initial_balance_on_first_visit PASSED
tests.py::ATMTestCase::test_multiple_transactions_recorded_in_order PASSED
tests.py::ATMTestCase::test_withdraw_exact_balance_succeeds PASSED
tests.py::ATMTestCase::test_withdraw_rejects_zero_amount PASSED
tests.py::ATMTestCase::test_withdraw_updates_balance_correctly PASSED
tests.py::ATMTestCase::test_withdrawal_transaction_recorded_properly PASSED

============================= 13 passed =============================
```

## 📁 Project Structure

```
ATM_Simulation/
├── app.py                 # Flask application and routes
├── tests.py               # Unit test suite
├── requirements.txt       # Python dependencies
├── .gitignore             # Git ignore rules
├── .github/
│   ├── workflows/
│   │   └── ci.yml         # CI/CD pipeline (Build & Test phases)
│   └── prompts/
│       └── create_readme.prompt.md
└── templates/
    ├── base.html          # Base template with navbar and styling
    ├── index.html         # Dashboard
    ├── deposit.html       # Deposit form
    ├── withdraw.html      # Withdrawal form
    └── history.html       # Transaction history table
```

## 🔧 Architecture

### Flask Routes

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Dashboard with balance display |
| `/deposit` | GET, POST | Deposit form and processing |
| `/withdraw` | GET, POST | Withdrawal form and processing |
| `/history` | GET | View all transactions |
| `/reset` | GET | Reset account to initial balance |

### Session Management

- Account balance and transaction history are stored in Flask sessions
- Data persists for the duration of the browser session
- Clearing browser cookies resets the account

### Initial Balance

- Default: **$1,000.00**
- Configurable via `INITIAL_BALANCE` constant in [app.py](app.py)

## 🎨 UI/UX

The application features a clean, modern interface with:

- **Navbar** — Quick navigation between Dashboard, Deposit, Withdraw, and History
- **Color Scheme** — Professional blue accent color (#464feb) with neutral grays
- **Responsive Grid** — Mobile-friendly layout
- **Form Validation** — Client-side and server-side validation
- **Alert Messages** — Success and error feedback for user actions
- **Transaction Badges** — Visual distinction between deposit (green) and withdrawal (red)

## 🔄 CI/CD Pipeline

The project includes a GitHub Actions CI pipeline with two phases:

### Phase 1: Build
- Checks out code
- Sets up Python 3.12
- Installs dependencies
- Verifies Flask app imports successfully
- Caches pip packages for next phase

### Phase 2: Test
- Waits for Phase 1 to complete
- Runs full test suite via pytest
- Uploads test artifacts

See [.github/workflows/ci.yml](.github/workflows/ci.yml) for details.

## 📝 Development

### Code Style

- Follow PEP 8 conventions
- Use meaningful variable names
- Include docstrings for functions

### Adding Features

1. Create a new route in [app.py](app.py)
2. Add corresponding HTML template in `templates/`
3. Write unit tests in [tests.py](tests.py)
4. Run `pytest tests.py -v` to verify

## ❓ Support & Help

- **Issues** — [GitHub Issues](https://github.com/your-username/ATM_Simulation/issues) for bug reports and feature requests
- **Documentation** — Review code comments and docstrings in [app.py](app.py)
- **Testing** — Check [tests.py](tests.py) for usage examples

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Ensure all tests pass before submitting:
```bash
pytest tests.py -v
```

## 👤 Author

Created as a Flask web application demonstration.

---

**Happy banking! 🏦**
