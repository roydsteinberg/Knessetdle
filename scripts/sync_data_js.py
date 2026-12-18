"""Rebuild data.js after editing people.json by hand:  python scripts/sync_data_js.py"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from kd_data import load, write_data
root = os.path.join(here, "..")
write_data(load(root), root)
print("data.js rebuilt from people.json")
