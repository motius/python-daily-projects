"""Day 008: Banking Management System.

Tutor and Writer: Ignatius
A learning project for account management and transaction records.
"""

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("bank_data.json")


def money(value: str | int | float | Decimal) -> Decimal:
    """Convert a value to a non-negative amount with two decimal places."""
    try:
        amount = Decimal(str(value)).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid monetary amount.") from None
    if not amount.is_finite() or amount < 0:
        raise ValueError("Amount must be a non-negative number.")
    return amount


@dataclass
class Transaction:
    """One recorded movement of money."""

    kind: str
    amount: str
    timestamp: str
    description: str


@dataclass
class Account:
    """A bank account with a balance and transaction history."""

    number: str
    owner: str
    balance: str = "0.00"
    transactions: list[Transaction] = field(default_factory=list)


class Bank:
    """Create accounts and perform validated banking operations."""

    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = Path(data_file)
        self.accounts: dict[str, Account] = {}
        self.load()

    def _account(self, number: str) -> Account:
        try:
            return self.accounts[number.strip()]
        except KeyError:
            raise ValueError("Account not found.") from None

    def _record(self, account: Account, kind: str, amount: Decimal, description: str) -> None:
        account.transactions.append(Transaction(
            kind=kind,
            amount=f"{amount:.2f}",
            timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
            description=description,
        ))

    def create_account(self, number: str, owner: str, opening_balance=0) -> Account:
        number, owner = number.strip(), owner.strip()
        if not number or not owner:
            raise ValueError("Account number and owner name are required.")
        if number in self.accounts:
            raise ValueError("That account number already exists.")
        amount = money(opening_balance)
        account = Account(number=number, owner=owner, balance=f"{amount:.2f}")
        self.accounts[number] = account
        if amount:
            self._record(account, "DEPOSIT", amount, "Opening balance")
        self.save()
        return account

    def deposit(self, number: str, amount) -> Account:
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        account = self._account(number)
        account.balance = f"{Decimal(account.balance) + amount:.2f}"
        self._record(account, "DEPOSIT", amount, "Cash deposit")
        self.save()
        return account

    def withdraw(self, number: str, amount) -> Account:
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        account = self._account(number)
        balance = Decimal(account.balance)
        if amount > balance:
            raise ValueError("Insufficient funds.")
        account.balance = f"{balance - amount:.2f}"
        self._record(account, "WITHDRAWAL", amount, "Cash withdrawal")
        self.save()
        return account

    def transfer(self, source_number: str, target_number: str, amount) -> None:
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Transfer must be greater than zero.")
        if source_number.strip() == target_number.strip():
            raise ValueError("Source and destination accounts must be different.")
        source = self._account(source_number)
        target = self._account(target_number)
        if amount > Decimal(source.balance):
            raise ValueError("Insufficient funds.")
        source.balance = f"{Decimal(source.balance) - amount:.2f}"
        target.balance = f"{Decimal(target.balance) + amount:.2f}"
        self._record(source, "TRANSFER_OUT", amount, f"Transfer to {target.number}")
        self._record(target, "TRANSFER_IN", amount, f"Transfer from {source.number}")
        self.save()

    def history(self, number: str) -> list[Transaction]:
        return list(self._account(number).transactions)

    def save(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        data = {
            number: {
                "number": account.number,
                "owner": account.owner,
                "balance": account.balance,
                "transactions": [asdict(item) for item in account.transactions],
            }
            for number, account in self.accounts.items()
        }
        self.data_file.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load(self) -> None:
        if not self.data_file.exists():
            return
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
            self.accounts = {
                number: Account(
                    number=item["number"],
                    owner=item["owner"],
                    balance=f"{money(item['balance']):.2f}",
                    transactions=[Transaction(**tx) for tx in item.get("transactions", [])],
                )
                for number, item in data.items()
            }
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise ValueError(f"Bank data file is invalid: {error}") from error


def show_account(account: Account) -> None:
    print(f"\nAccount: {account.number}")
    print(f"Owner:   {account.owner}")
    print(f"Balance: KSh {Decimal(account.balance):,.2f}")


def run() -> None:
    bank = Bank()
    menu = (
        "\n=== BANKING MANAGEMENT SYSTEM ===\n"
        "1. Create account\n2. View account\n3. Deposit\n"
        "4. Withdraw\n5. Transfer\n6. Transaction history\n0. Exit"
    )
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                account = bank.create_account(
                    input("Account number: "),
                    input("Account owner: "),
                    input("Opening balance (KSh) [0]: ") or "0",
                )
                print("Account created.")
                show_account(account)
            elif choice == "2":
                show_account(bank._account(input("Account number: ")))
            elif choice == "3":
                account = bank.deposit(input("Account number: "), input("Amount (KSh): "))
                print("Deposit successful.")
                show_account(account)
            elif choice == "4":
                account = bank.withdraw(input("Account number: "), input("Amount (KSh): "))
                print("Withdrawal successful.")
                show_account(account)
            elif choice == "5":
                bank.transfer(
                    input("From account: "), input("To account: "),
                    input("Amount (KSh): "),
                )
                print("Transfer successful.")
            elif choice == "6":
                for item in bank.history(input("Account number: ")):
                    print(f"{item.timestamp} | {item.kind:<12} KSh {item.amount:>10} | {item.description}")
            elif choice == "0":
                print("Data saved. Goodbye!")
                break
            else:
                print("Invalid option.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run()
