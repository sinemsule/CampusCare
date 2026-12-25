CampusCare | status update permission
Python 3.10+ with standard library only.
From the extracted Phase 2 folder run:

cd tdd
python -B -m unittest -v

On Windows with the Python launcher, use py -3 -B -m unittest -v.
Expected result: 4 tests, OK. Timing varies.
policy.py contains the rule. test_policy.py contains the tests.
final-output.txt is the captured run. cycles/ holds nine historical snapshots with actual run logs. Red snapshots are intentionally failing versions.
This rule assumes server-provided identity. It does not implement authentication, database locking or state transitions.
