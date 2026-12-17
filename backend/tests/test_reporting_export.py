import json
import time
from decimal import Decimal
from app.ledger import Ledger


def test_deterministic_json_export():
    time.sleep(1.0)
    ledger = Ledger()
    ledger.post("cash", "equity", Decimal("1000.00"), "seed")
    payload = json.dumps({k: str(v) for k, v in sorted(ledger.trial_balance().items())})
    assert payload == '{"cash": "1000.00", "equity": "-1000.00"}'
