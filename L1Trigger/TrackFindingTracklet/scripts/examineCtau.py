import ROOT 
import matplotlib.pyplot as plt
import numpy as np
plt.style.use('/afs/cern.ch/user/r/rganesan/private/plotting/classic.mplstyle')

filenames = {
    "1": "../test/L1TrackNtuple-100events-125-15-1-u.root",
    "10": "../test/L1TrackNtuple-100events-125-15-10-u.root",
    "50": "../test/L1TrackNtuple-100events-125-15-50-u.root",
    "100": "../test/L1TrackNtuple-100events-125-15-100-u.root",
    "500": "../test/L1TrackNtuple-100events-125-15-500-u.root",
    "1000": "../test/L1TrackNtuple-100events-125-15-1000-u.root"
}

trees = {}
signal_tp_d0 = {}
signal_tp_pt = {}
signal_tp_eta = {}
signal_tp_nmatches = {}
signal_tp_nstubs = {}
ntracks = {}
for key, filename in filenames.items():
    file = ROOT.TFile(filename)
    tree = file.Get("L1TrackNtuple/eventTree")
    trees[key] = tree

    if key == "100":
        branches = [b.GetName() for b in tree.GetListOfBranches()]
        print(branches)

    signal_tp_d0[key] = []
    signal_tp_pt[key] = []
    signal_tp_eta[key] = []
    signal_tp_nmatches[key] = []
    signal_tp_nstubs[key] = []
    ntracks[key] = []

    for entry in tree:
        tp_d0 = entry.tp_d0 
        tp_pt = entry.tp_pt
        tp_eta = entry.tp_eta
        tp_nmatch = entry.tp_nmatch
        tp_nstub = entry.tp_nstub

        trk_pt = entry.trk_pt

        ntracks[key].append(len(trk_pt))
        signal_tp_d0[key].append(tp_d0[0])
        signal_tp_pt[key].append(tp_pt[0])
        signal_tp_eta[key].append(tp_eta[0])

        signal_tp_nmatches[key].append(tp_nmatch[0])
        signal_tp_nstubs[key].append(tp_nstub[0])

### signal tp d0 for all ctau values

fig, ax = plt.subplots(figsize=(14,6))
for key in signal_tp_d0.keys():
    ax.hist(signal_tp_d0[key], bins=np.linspace(-12, 12, 51), histtype='step', label=f"ctau={key} mm")

ax.set_title("HiddenGluGluH; mH=125 GeV; mPhi=15 GeV; uuuu\nSignal TP d0 distribution")
ax.set_xlabel("Signal TP d0 [mm]")
ax.set_yscale("log")
# ax.set_ylabel("Normalized entries")
ax.legend(loc='best')

fig.tight_layout()
plt.savefig('plots/signal_tp_d0_all_ctau-125-15-uuuu.pdf')

### signal pt 

fig, ax = plt.subplots(figsize=(14,6))
for key in signal_tp_pt.keys():
    ax.hist(signal_tp_pt[key], bins=np.linspace(0, 150, 51), histtype='step', label=f"ctau={key} mm")

ax.set_title("HiddenGluGluH; mH=125 GeV; mPhi=15 GeV; uuuu\nSignal TP pt distribution")
ax.set_xlabel("Signal TP pt [GeV]")
ax.set_yscale("log")
# ax.set_ylabel("Normalized entries")
ax.legend(loc='best')

fig.tight_layout()
plt.savefig('plots/signal_tp_pt_all_ctau-125-15-uuuu.pdf')

### signal eta

fig, ax = plt.subplots(figsize=(14,6))
for key in signal_tp_eta.keys():
    ax.hist(signal_tp_eta[key], bins=np.linspace(-3.14, 3.14, 37), histtype='step', label=f"ctau={key} mm")

ax.set_title("HiddenGluGluH; mH=125 GeV; mPhi=15 GeV; uuuu\nSignal TP eta distribution")
ax.set_xlabel("Signal TP eta")

ax.set_yscale("log")
# ax.set_ylabel("Normalized entries")
ax.legend(loc='best')

fig.tight_layout()
plt.savefig('plots/signal_tp_eta_all_ctau-125-15-uuuu.pdf')

### tp nmatches 

fig, ax = plt.subplots(figsize=(14,6))
for key in signal_tp_nmatches.keys():
    ax.hist(signal_tp_nmatches[key], bins=np.linspace(0, 40, 51), histtype='step', label=f"ctau={key} mm")

ax.set_title("HiddenGluGluH; mH=125 GeV; mPhi=15 GeV; uuuu\nSignal TP nmatches distribution")
ax.set_xlabel("Signal TP nmatches")
ax.set_yscale("log")
# ax.set_ylabel("Normalized entries")
ax.legend(loc='best')

fig.tight_layout()
plt.savefig('plots/signal_tp_nmatches_all_ctau-125-15-uuuu.pdf')

### tp nstubs

fig, ax = plt.subplots(figsize=(14,6))
for key in signal_tp_nstubs.keys():
    ax.hist(signal_tp_nstubs[key], bins=np.linspace(0, 10, 11), histtype='step', label=f"ctau={key} mm")

ax.set_title("HiddenGluGluH; mH=125 GeV; mPhi=15 GeV; uuuu\nSignal TP nstubs distribution")
ax.set_xlabel("Signal TP nstubs")
ax.set_yscale("log")
# ax.set_ylabel("Normalized entries")
ax.legend(loc='best')

fig.tight_layout()
plt.savefig('plots/signal_tp_nstubs_all_ctau-125-15-uuuu.pdf')




        







