# Implementation API

`Settings()` selects a numeric loopback endpoint, model name, timeout (up to 30 seconds), attempts (1 to 3) and a boolean live gate. Endpoint policy rejects credentials, external hosts, paths, queries, fragments and control characters.

`Client(settings=None, transport=None).summarize(text)` sends an Ollama `/api/chat` payload through the injected transport. The default `FixtureTransport` has no network access. Only `TimeoutError` is retried with bounded backoff.

`LoopbackTransport` uses direct HTTP only after `Settings(live_enabled=True)` is explicitly supplied. It follows no redirects, ignores environment HTTP proxies, closes connections and bounds the response size. The caller must run and authorize an existing local model separately. The client never starts it.

`parse_response(raw)` requires a completed assistant response whose content is JSON containing `summary` and `labels`. Duplicate JSON fields, unexpected content keys and invalid labels are rejected.

`in_window(aware_datetime)` applies an 08:30 inclusive to 12:00 exclusive policy in UTC+03:00. It is a policy helper; the generic client does not automatically enforce a business schedule. Integrators must call it at their entry point if required.
