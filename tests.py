import unittest
from app import app, INITIAL_BALANCE


class ATMTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SECRET_KEY'] = 'test-secret-key'
        self.client = app.test_client()
        # Start each test with a clean session
        with self.client.session_transaction() as sess:
            sess.clear()

    # ── Balance ──────────────────────────────────────────────────────────────

    def test_initial_balance_on_first_visit(self):
        """Dashboard renders with the initial default balance."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], INITIAL_BALANCE, places=2)

    # ── Deposit ───────────────────────────────────────────────────────────────

    def test_deposit_updates_balance_correctly(self):
        """Depositing increases balance by the exact amount."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        self.client.post('/deposit', data={'amount': '500'}, follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 1500.00, places=2)

    def test_deposit_rejects_zero_amount(self):
        """Depositing zero is rejected and balance is unchanged."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        response = self.client.post('/deposit', data={'amount': '0'}, follow_redirects=True)

        self.assertIn(b'positive', response.data)
        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 1000.00, places=2)

    def test_deposit_rejects_negative_amount(self):
        """Depositing a negative value is rejected and balance is unchanged."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        response = self.client.post('/deposit', data={'amount': '-200'}, follow_redirects=True)

        self.assertIn(b'positive', response.data)
        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 1000.00, places=2)

    # ── Withdraw ──────────────────────────────────────────────────────────────

    def test_withdraw_updates_balance_correctly(self):
        """Withdrawing decreases balance by the exact amount."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        self.client.post('/withdraw', data={'amount': '300'}, follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 700.00, places=2)

    def test_cannot_withdraw_more_than_available_balance(self):
        """Withdrawal exceeding balance is rejected with an error message."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 500.00
            sess['transactions'] = []

        response = self.client.post('/withdraw', data={'amount': '1000'}, follow_redirects=True)

        self.assertIn(b'Insufficient funds', response.data)
        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 500.00, places=2)

    def test_withdraw_exact_balance_succeeds(self):
        """Withdrawing exactly the available balance is allowed."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 250.00
            sess['transactions'] = []

        self.client.post('/withdraw', data={'amount': '250'}, follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 0.00, places=2)

    def test_withdraw_rejects_zero_amount(self):
        """Withdrawing zero is rejected and balance is unchanged."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        response = self.client.post('/withdraw', data={'amount': '0'}, follow_redirects=True)

        self.assertIn(b'positive', response.data)
        with self.client.session_transaction() as sess:
            self.assertAlmostEqual(sess['balance'], 1000.00, places=2)

    # ── Transaction history ───────────────────────────────────────────────────

    def test_deposit_transaction_recorded_properly(self):
        """A deposit is stored in transaction history with correct fields."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        self.client.post('/deposit', data={'amount': '250'}, follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertEqual(len(sess['transactions']), 1)
            txn = sess['transactions'][0]
            self.assertEqual(txn['type'], 'Deposit')
            self.assertAlmostEqual(txn['amount'], 250.00, places=2)
            self.assertAlmostEqual(txn['balance'], 1250.00, places=2)
            self.assertIn('timestamp', txn)

    def test_withdrawal_transaction_recorded_properly(self):
        """A withdrawal is stored in transaction history with correct fields."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        self.client.post('/withdraw', data={'amount': '100'}, follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertEqual(len(sess['transactions']), 1)
            txn = sess['transactions'][0]
            self.assertEqual(txn['type'], 'Withdrawal')
            self.assertAlmostEqual(txn['amount'], 100.00, places=2)
            self.assertAlmostEqual(txn['balance'], 900.00, places=2)

    def test_failed_withdrawal_not_recorded_in_history(self):
        """A rejected withdrawal (insufficient funds) must not appear in history."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 100.00
            sess['transactions'] = []

        self.client.post('/withdraw', data={'amount': '500'}, follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertEqual(len(sess['transactions']), 0)

    def test_multiple_transactions_recorded_in_order(self):
        """Multiple transactions are appended in chronological order."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1000.00
            sess['transactions'] = []

        self.client.post('/deposit',  data={'amount': '200'}, follow_redirects=True)
        self.client.post('/withdraw', data={'amount': '50'},  follow_redirects=True)

        with self.client.session_transaction() as sess:
            self.assertEqual(len(sess['transactions']), 2)
            self.assertEqual(sess['transactions'][0]['type'], 'Deposit')
            self.assertEqual(sess['transactions'][1]['type'], 'Withdrawal')

    def test_history_page_displays_transactions(self):
        """History page renders existing transactions."""
        with self.client.session_transaction() as sess:
            sess['balance'] = 1200.00
            sess['transactions'] = [{
                'type': 'Deposit',
                'amount': 200.00,
                'balance': 1200.00,
                'timestamp': '2025-01-01 10:00:00',
            }]

        response = self.client.get('/history')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Deposit', response.data)
        self.assertIn(b'200.00', response.data)


if __name__ == '__main__':
    unittest.main(verbosity=2)
