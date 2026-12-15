# sim

Testbenches and PVT corner results (ngspice). harness/ carries the generic sim-harness-core scaffold (see harness/README.md); testbenches and results are empty until there is something to simulate.

tools/ carries repo-level checks that CI runs on every push and pull request — `python3 sim/tools/repo_hygiene.py` keeps tracked files free of unfilled scaffold FILL placeholders, the flow's JSON parseable, and the README status fence on the five-rung ladder — and tests/ carries their unit tests: `python3 -m unittest discover -s sim/tests -t sim/tests`. Both are standard library only.
