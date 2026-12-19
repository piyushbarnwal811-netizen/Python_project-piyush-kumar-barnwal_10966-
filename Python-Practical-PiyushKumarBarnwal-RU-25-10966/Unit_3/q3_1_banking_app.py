"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 3 - Object-Oriented Programming in Python
Question Number: 3.1 - Multi-Account Banking Application
"""

from datetime import datetime
import re


class BankAccount:
    """Represents a bank account with encapsulation, class variables, and validation."""

    total_accounts: int = 0
    interest_rate: float = 4.5  # Annual interest rate in %
    OVERDRAFT_LIMIT: float = 2000.0

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0) -> None:
        if not self.validate_account_number(account_number):
            raise ValueError(
                "Invalid account number! Format must be 'ACC' followed by 6 digits (e.g., ACC100001)."
            )
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number: str = account_number.upper()  # Protected attribute
        self.holder_name: str = holder_name.strip()
        self.__balance: float = float(initial_balance)       # Private attribute
        self.transactions: list[str] = []

        BankAccount.total_accounts += 1
        self._log(f"Account opened with balance Rs. {self.__balance:.2f}")

    def _log(self, message: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{timestamp}] {message}")

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> bool:
        """Deposit a positive amount into the account."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self._log(f"Deposited Rs. {amount:.2f} | Balance: Rs. {self.__balance:.2f}")
        print(f"Deposited Rs. {amount:.2f} into {self._account_number}. New balance: Rs. {self.__balance:.2f}")
        return True

    def withdraw(self, amount: float) -> bool:
        """Withdraw funds with overdraft protection."""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if self.__balance - amount < -self.OVERDRAFT_LIMIT:
            print(
                f"Withdrawal denied! Overdraft limit of Rs. {self.OVERDRAFT_LIMIT:.2f} exceeded. "
                f"Available (incl. overdraft): Rs. {self.__balance + self.OVERDRAFT_LIMIT:.2f}"
            )
            return False
        self.__balance -= amount
        tag = " (Overdraft used)" if self.__balance < 0 else ""
        self._log(f"Withdrew Rs. {amount:.2f}{tag} | Balance: Rs. {self.__balance:.2f}")
        print(f"Withdrew Rs. {amount:.2f} from {self._account_number}{tag}. New balance: Rs. {self.__balance:.2f}")
        return True

    def transfer(self, target: "BankAccount", amount: float) -> bool:
        """Transfer funds from this account to another BankAccount object."""
        if self._account_number == target.account_number:
            print("Cannot transfer to the same account.")
            return False
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False
        if self.__balance - amount < -self.OVERDRAFT_LIMIT:
            print("Transfer denied! Insufficient funds (overdraft limit exceeded).")
            return False

        self.__balance -= amount
        target.__balance += amount
        self._log(f"Transferred Rs. {amount:.2f} to {target.account_number} | Balance: Rs. {self.__balance:.2f}")
        target._log(f"Received Rs. {amount:.2f} from {self._account_number} | Balance: Rs. {target.__balance:.2f}")
        print(f"Transferred Rs. {amount:.2f} from {self._account_number} to {target.account_number}.")
        return True

    def apply_annual_interest(self) -> None:
        """Apply bank interest rate if balance is positive."""
        if self.__balance <= 0:
            print(f"No interest applied to {self._account_number} (non-positive balance).")
            return
        interest = round(self.__balance * (BankAccount.interest_rate / 100.0), 2)
        self.__balance += interest
        self._log(
            f"Interest credited @ {BankAccount.interest_rate:.2f}%: Rs. {interest:.2f} | "
            f"Balance: Rs. {self.__balance:.2f}"
        )
        print(f"Credited Rs. {interest:.2f} interest to {self._account_number}.")

    def print_statement(self) -> None:
        """Display account summary and transaction history."""
        print("\n" + "-" * 66)
        print(f"Account No. : {self._account_number} | Holder: {self.holder_name}")
        print(f"Balance     : Rs. {self.__balance:.2f} | Interest Rate: {BankAccount.interest_rate:.2f}%")
        print("-" * 66)
        for entry in self.transactions:
            print(f"  {entry}")
        print("-" * 66)

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        """Update the bank-wide annual interest rate."""
        if new_rate < 0 or new_rate > 25:
            raise ValueError("Interest rate must be between 0% and 25%.")
        cls.interest_rate = float(new_rate)
        print(f"Bank interest rate updated to {cls.interest_rate:.2f}%.")

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Validate account number format: ACC followed by 6 digits."""
        return bool(re.fullmatch(r"ACC\d{6}", account_number.strip().upper()))


def read_float(prompt: str) -> float | None:
    try:
        return float(input(prompt).strip())
    except ValueError:
        print("Invalid numeric amount!")
        return None


def main() -> None:
    """Interactive CLI menu for managing multiple bank accounts."""
    # Pre-seed two accounts for quick demonstration
    accounts: dict[str, BankAccount] = {
        "ACC100001": BankAccount("ACC100001", "Piyush Kumar Barnwal", 10000.0),
        "ACC100002": BankAccount("ACC100002", "Aarav Verma", 5000.0),
    }

    while True:
        print("\n" + "=" * 54)
        print("     MULTI-ACCOUNT BANKING APPLICATION (Q3.1)")
        print(f"     Total Accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate:.2f}%")
        print("=" * 54)
        print("1. Create New Account")
        print("2. Deposit Money")
        print("3. Withdraw Money (Overdraft Protected)")
        print("4. Transfer Between Accounts")
        print("5. View Account Statement")
        print("6. Update Bank Interest Rate (@classmethod)")
        print("7. Apply Interest to All Accounts")
        print("8. List All Accounts")
        print("9. Exit")
        choice = input("Enter choice (1-9): ").strip()

        if choice == "1":
            acc_no = input("Enter account number (format ACC123456): ").strip().upper()
            if acc_no in accounts:
                print("An account with this number already exists.")
                continue
            name = input("Enter account holder name: ").strip()
            bal = read_float("Enter initial deposit (Rs.): ")
            if bal is None:
                continue
            try:
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print(f"Account {acc_no} created successfully for {name}.")
            except ValueError as exc:
                print(f"Error: {exc}")

        elif choice == "2":
            acc_no = input("Enter account number: ").strip().upper()
            acc = accounts.get(acc_no)
            if not acc:
                print("Account not found.")
                continue
            amt = read_float("Enter deposit amount (Rs.): ")
            if amt is not None:
                acc.deposit(amt)

        elif choice == "3":
            acc_no = input("Enter account number: ").strip().upper()
            acc = accounts.get(acc_no)
            if not acc:
                print("Account not found.")
                continue
            amt = read_float("Enter withdrawal amount (Rs.): ")
            if amt is not None:
                acc.withdraw(amt)

        elif choice == "4":
            src_no = input("Enter source account number: ").strip().upper()
            dst_no = input("Enter destination account number: ").strip().upper()
            src = accounts.get(src_no)
            dst = accounts.get(dst_no)
            if not src or not dst:
                print("Source or destination account not found.")
                continue
            amt = read_float("Enter transfer amount (Rs.): ")
            if amt is not None:
                src.transfer(dst, amt)

        elif choice == "5":
            acc_no = input("Enter account number: ").strip().upper()
            acc = accounts.get(acc_no)
            if acc:
                acc.print_statement()
            else:
                print("Account not found.")

        elif choice == "6":
            rate = read_float("Enter new annual interest rate (%): ")
            if rate is not None:
                try:
                    BankAccount.update_interest_rate(rate)
                except ValueError as exc:
                    print(f"Error: {exc}")

        elif choice == "7":
            for acc in accounts.values():
                acc.apply_annual_interest()

        elif choice == "8":
            print("\n" + "-" * 60)
            print(f"{'Account No.':<14} {'Holder Name':<26} {'Balance (Rs.)':>14}")
            print("-" * 60)
            for acc in accounts.values():
                print(f"{acc.account_number:<14} {acc.holder_name:<26} {acc.balance:>14.2f}")
            print("-" * 60)

        elif choice == "9":
            print("\nThank you for using the Banking Application. Goodbye!")
            break

        else:
            print("Invalid choice! Please select a number from 1 to 9.")


if __name__ == "__main__":
    main()
