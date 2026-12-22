# Bonus exercise 26: cost per hour in Pakistan time

The log's times are in UTC. Make the time column timezone-aware with `.dt.tz_localize("UTC")`, convert it to
`"Asia/Karachi"` with `.dt.tz_convert(...)`, and report the number of calls and the cost per local hour
(`.dt.hour`). Then save the report with `to_csv` and as JSON with `to_json(orient="records")`.

A solution is in `bonus-solution.py`.
