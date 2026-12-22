from datetime import datetime
from decimal import Decimal
from zoneinfo import ZoneInfo

print(0.1 + 0.2, Decimal("0.1") + Decimal("0.2"))         # floats are approximate; Decimal is exact
cost = Decimal("812") * Decimal("0.30") / Decimal("1000000")
print(cost, cost.quantize(Decimal("0.000001")))

utc = datetime(2026, 12, 21, 9, 0, tzinfo=ZoneInfo("UTC"))   # store times in UTC ...
print(utc.astimezone(ZoneInfo("Asia/Karachi")))              # ... show them in the user's zone
print(utc.astimezone(ZoneInfo("Europe/London")).strftime("%H:%M %Z"))
