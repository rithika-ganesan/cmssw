import ROOT
import matplotlib.pyplot as plt
import numpy as np
import mplhep as hep 
plt.style.use('/afs/cern.ch/user/r/rganesan/private/plotting/classic.mplstyle')
hep.style.use("CMS")

fname = "../test/L1TrackNtuple-100events-125-15-1-u.root"
file = ROOT.TFile(fname)
tree = file.Get('L1TrackNtuple/eventTree')

ntracks = []
nsignaltracks = []

branches = [b.GetName() for b in tree.GetListOfBranches()]
print(branches)

# for i, entry in enumerate(tree):
#     if i < 999999999:   
#         trk_pt = entry.trk_pt
#         trk_eventid



#         ntracks.append(len(trk_pt))

# fig, ax = plt.subplots()
# ax.hist(ntracks, bins=50, histtype='step', label='Number of Tracks per Event')
# ax.set_xlabel('Number of Tracks')
# ax.set_ylabel('Number of Events')   
# fig.tight_layout()
# fig.savefig('trackMultiplicity.pdf', dpi=300)