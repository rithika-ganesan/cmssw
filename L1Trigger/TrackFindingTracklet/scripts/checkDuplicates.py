import sys
import awkward as ak
import numpy as np
import pandas as pd
import uproot
import pdb

TREE_PATH_CANDIDATES = ["tpNtuple/eventTree", "eventTree"]

def open_tree(path):
    f = uproot.open(path)
    for cand in TREE_PATH_CANDIDATES:
        if cand in f:
            return f[cand]
    raise RuntimeError(f"Could not find eventTree in {path}. Top-level keys: {f.keys()}")

tree = open_tree(sys.argv[1])

print(tree.num_entries)