import ROOT

filename='/store/relval/CMSSW_11_1_0_pre2/RelValDisplacedMuPt1p5To8/GEN-SIM-DIGI-RAW/PU25ns_110X_mcRun4_realistic_v2_2026D49PU200_HS_L1Trk_Algo-v1/20000/005AD919-73FE-0C42-ABB1-6C2C1C05EF56.root'
# filename="/store/relval/CMSSW_15_1_0_pre5/RelValTTbar_14TeV_TuneCP5/GEN-SIM-DIGI-RAW/PU_150X_mcRun4_realistic_v1_RV269_Run4D110_PU-v2/2590000/0f0bcfd3-dafe-4dda-8d39-9765f6eae68e.root"
# filename="/store/relval/CMSSW_20_0_0_pre1/RelValTTbar_14TeV/GEN-SIM-DIGI-RAW/PU_150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU-v1/2590000/0033230b-a131-453a-95c0-fe14d5027d1f.root"
f0 = ROOT.TFile.Open(filename)

print(f0.ls())