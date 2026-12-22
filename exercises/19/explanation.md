# Exercise 19 explained

An `httpx.Client` holds what every call shares: the base URL, the key header and the timeout. It also keeps the
connection open between calls, so ten calls to the same server are faster than ten `httpx.post` calls. The key is set
in one place, and only there.

`raise_for_status()` turns a 4xx or 5xx answer into `httpx.HTTPStatusError`; without it, a 401 would reach
`r.json()["candidates"]` and fail with a confusing KeyError. Timeouts and connection errors are different exceptions,
because they need different reactions: wait and retry, or tell the user the network is down.

`countTokens` tells you a prompt's size before you send it, which matters on a free tier with a token budget.

`string.Template` uses `$name` placeholders, so the braces of JSON examples in a prompt need no escaping, unlike
`str.format`. Another way: an f-string inside a function, which is fine when the template lives in code; a Template
can be loaded from a file and filled safely.
