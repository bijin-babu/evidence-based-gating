# Lets the tests import the project modules (preserve.py, secpatch.py, gate_v2.py)
# when pytest is run from the gate_kit folder:   python -m pytest verify/tests -v
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(__file__))
