import ROOT 
import matplotlib.pyplot as plt
import numpy as np
plt.style.use('/afs/cern.ch/user/r/rganesan/private/plotting/classic.mplstyle')

filenames = {
    "15": "../test/L1TrackNtuple-100events-125-15-50-b.root",
    "30": "../test/L1TrackNtuple-100events-125-30-50-b.root",
    "60": "../test/L1TrackNtuple-100events-125-60-50-b.root"
}

signal_trk_pts = {}

for key, filename in filenames.items():
    file = ROOT.TFile(filename)
    tree = file.Get("L1TrackNtuple/eventTree")

    signal_trk_pts[key] = []

    for entry in tree:
        trk_pt = entry.trk_pt 

        signal_trk_pts[key].append(trk_pt[0])


fig, ax = plt.subplots(figsize=(10,6))

for key in signal_trk_pts.keys():
    ax.hist(signal_trk_pts[key], bins=np.linspace(0, 25, 51), histtype='step', label=f"mPhi={key} GeV")

ax.set_title("HiddenGluGluH; mH=125 GeV; ctau=50 mm; bbbb\nSignal track pT distribution")
ax.set_xlabel("Track pT (GeV)")
ax.set_ylabel("Entries")
ax.set_yscale("log")
ax.legend(loc='best')
plt.savefig('plots/signal_trk_pt_125-all_mphi-50-bbbb.pdf')