import ROOT
import matplotlib.pyplot as plt
import numpy as np
import mplhep as hep 
plt.style.use('/afs/cern.ch/user/r/rganesan/private/plotting/classic.mplstyle')
hep.style.use("CMS")
color_cycle = plt.rcParams['axes.prop_cycle'].by_key()['color']

dnames = ["125-15-50-u", "125-15-50-b", "125-15-100-u", "125-15-100-b", "125-60-100-u"]

def make_fname(dname):
    mh = dname[0:3]
    mphi = dname[4:6]
    ctau = dname[7:10]
    if len(dname) == 11:
        ctau = dname[7:9]
    jet = dname[-1]
    fname = f'../test/ggH/500events-{dname}.root'
    return fname, mh, mphi, ctau, jet

def get_tree(fname, treepath='L1TrackNtuple/eventTree'):
    file = ROOT.TFile(fname)
    tree = file.Get(treepath)
    return file, tree

def get_genfake_bendchi2(tree):
    gen_disp, fake_disp = [], []
    n_entries = tree.GetEntries()

    for i, entry in enumerate(tree):
        trk_bendchi2 = entry.trk_bendchi2
        trk_genuine = entry.trk_genuine
        trk_seed = entry.trk_seed

        for j in range(len(trk_bendchi2)):
            if trk_genuine[j] == 1: 
                if trk_seed[j] in [8, 9, 10, 11]: 
                    gen_disp.append(trk_bendchi2[j])
            else:
                if trk_seed[j] in [8, 9, 10, 11]: 
                    fake_disp.append(trk_bendchi2[j])

    return gen_disp, fake_disp, n_entries


fig, ax = plt.subplots()
bins = np.linspace(0, 400, 101)

for dname in dnames:
    fname, mh, mphi, ctau, jet = make_fname(dname)
    file, tree = get_tree(fname)
    gen_disp, fake_disp, n_entries = get_genfake_bendchi2(tree)

    print('check')

    ax.hist(gen_disp, bins=bins, histtype='step', label='Genuine Displaced', ec=color_cycle[0], weights=np.ones_like(gen_disp)/n_entries)
    ax.hist(fake_disp, bins=bins, histtype='step', label='Fake Displaced', ec=color_cycle[1], weights=np.ones_like(fake_disp)/n_entries)

    file.Close()

ax.axvline(200, c='k', lw=0.5)
ax.set_xlabel(r'Bend $\chi^2$')
ax.set_ylabel('Entries')
ax.set_yscale('log')
ax.set_title(fr'ggH -> $\phi\phi$ -> jj')
handles, labels = ax.get_legend_handles_labels()
ax.legend(handles[:2], labels[:2])
plt.savefig(f'ggHbendchi2/bend_chi2_distribution_all.pdf')
