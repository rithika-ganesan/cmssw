import ROOT
import matplotlib.pyplot as plt
import numpy as np
import mplhep as hep 
plt.style.use('/afs/cern.ch/user/r/rganesan/private/plotting/classic.mplstyle')
hep.style.use("CMS")

dname = "250-15-50-u"
mh = dname[0:3]
mphi = dname[4:6]
ctau = dname[7:10]
if len(dname) == 11:
    ctau = dname[7:9]
jet = dname[-1]
fname = f'../test/ggH/500events-{dname}.root'

file = ROOT.TFile(fname)
print(file.ls())
tree = file.Get('L1TrackNtuple/eventTree')

# branches = [b.GetName() for b in tree.GetListOfBranches()]
# print(branches)

gen_disp, fake_disp, gen_prompt, fake_prompt = [], [], [], []

n_entries = tree.GetEntries()

for i, entry in enumerate(tree):
    if i < 999999999:    
        trk_bendchi2 = entry.trk_bendchi2
        trk_genuine = entry.trk_genuine
        trk_seed = entry.trk_seed
        trk_d0 = entry.trk_d0

        for j in range(len(trk_bendchi2)):
            if trk_genuine[j] == 1: 
                if trk_seed[j] in [8, 9, 10, 11]: 
                    gen_disp.append(trk_bendchi2[j])
                else:
                    gen_prompt.append(trk_bendchi2[j])
            else:
                if trk_seed[j] in [8, 9, 10, 11]: 
                    fake_disp.append(trk_bendchi2[j])
                else:
                    fake_prompt.append(trk_bendchi2[j])

weights=np.ones_like(gen_disp)/n_entries

fig, ax = plt.subplots()
bins = np.linspace(0, 400, 51)
ax.hist(gen_disp, bins=bins, histtype='step', label='Genuine Displaced', weights=np.ones_like(gen_disp)/n_entries)
ax.hist(fake_disp, bins=bins, histtype='step', label='Fake Displaced', weights=np.ones_like(fake_disp)/n_entries)
ax.hist(gen_prompt, bins=bins, histtype='step', label='Genuine Prompt', weights=np.ones_like(gen_prompt)/n_entries)
ax.hist(fake_prompt, bins=bins, histtype='step', label='Fake Prompt', weights=np.ones_like(fake_prompt)/n_entries)
ax.set_xlabel(r'Bend $\chi^2$')
ax.set_ylabel('Entries')
ax.set_yscale('log')
ax.set_title(fr'ggH -> $\phi\phi$ -> {jet}{jet}{jet}{jet}'+'\n'+fr'$m_H$ = {mh} GeV, $m_\phi$ = {mphi} GeV, c$\tau$ = {ctau}mm')
ax.legend()
plt.savefig(f'ggHbendchi2/bend_chi2_distribution_{dname}.pdf')
