from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict, List


@dataclass
class Entry:
    account: str
    delta: Decimal
    memo: str = ""


@dataclass
class Ledger:
    entries: List[Entry] = field(default_factory=list)

    def post(self, debit: str, credit: str, amount: Decimal, memo: str = "") -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        if debit == credit:
            raise ValueError("debit and credit accounts must differ")
        self.entries.append(Entry(account=debit, delta=amount, memo=memo))
        self.entries.append(Entry(account=credit, delta=-amount, memo=memo))

    def balance(self, account: str) -> Decimal:
        return sum((e.delta for e in self.entries if e.account == account), Decimal("0"))

    def trial_balance(self) -> Dict[str, Decimal]:
        totals: Dict[str, Decimal] = {}
        for e in self.entries:
            totals[e.account] = totals.get(e.account, Decimal("0")) + e.delta
        return totals
