# User guide

Run `python demo.py` to inspect the fixture request/response contract. The report explicitly shows zero network requests. Tests mock the live HTTP connection to check the protocol without contacting Ollama. A real model experiment requires separate authorization and an explicit live setting; it was not run for this portfolio preparation.

Use the test command in the README for failure paths and regression checks. Keep generated local output out of Git.
