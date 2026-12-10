############################################################
# Minimal cfg to run SimTrackNtupleMaker.
# This reads an existing GEN-SIM-DIGI-RAW (or later) file 
# and dumps every SimTrack with its parent's pdgId, into an eventTree.
############################################################

import FWCore.ParameterSet.Config as cms
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("-d", "--dataset", "--whichData", dest="whichData", type=str, default="125-60-50-b")
args, _ = parser.parse_known_args()

process = cms.Process("TPNtuple")

process.load('Configuration.StandardSequences.Services_cff')
process.load('FWCore.MessageService.MessageLogger_cfi')
process.load('Configuration.StandardSequences.MagneticField_cff')
process.load('Configuration.StandardSequences.FrontierConditions_GlobalTag_cff')
from Configuration.AlCa.GlobalTag import GlobalTag
## GT should not matter as only reding sim objects
process.GlobalTag = GlobalTag(process.GlobalTag, '133X_mcRun4_realistic_v1', '')

process.maxEvents = cms.untracked.PSet(input=cms.untracked.int32(100))

from MCsamples.Scripts.getCMSdata_cfi import *
from MCsamples.Scripts.getCMSlocaldata_cfi import *



dataSets = {
"125-15-50-u": "/HiddenGluGluH_mH-125_Phi-15_ctau-50_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-15-50-b": "/HiddenGluGluH_mH-125_Phi-15_ctau-50_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-15-100-u": "/HiddenGluGluH_mH-125_Phi-15_ctau-100_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-15-100-b": "/HiddenGluGluH_mH-125_Phi-15_ctau-100_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-60-50-u": "/HiddenGluGluH_mH-125_Phi-60_ctau-50_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-60-50-b": "/HiddenGluGluH_mH-125_Phi-60_ctau-50_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-60-100-u": "/HiddenGluGluH_mH-125_Phi-60_ctau-100_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"125-60-100-b": "/HiddenGluGluH_mH-125_Phi-60_ctau-100_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-15-50-u": "/HiddenGluGluH_mH-250_Phi-15_ctau-50_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-15-50-b": "/HiddenGluGluH_mH-250_Phi-15_ctau-50_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-15-100-u": "/HiddenGluGluH_mH-250_Phi-15_ctau-100_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-15-100-b": "/HiddenGluGluH_mH-250_Phi-15_ctau-100_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-60-50-u": "/HiddenGluGluH_mH-250_Phi-60_ctau-50_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-60-50-b": "/HiddenGluGluH_mH-250_Phi-60_ctau-50_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-60-100-u": "/HiddenGluGluH_mH-250_Phi-60_ctau-100_uuuu_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW",
"250-60-100-b": "/HiddenGluGluH_mH-250_Phi-60_ctau-100_bbbb_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW"  
}
whichData = args.whichData
if whichData not in dataSets:
    mh = whichData[0:3]
    mphi = whichData[4:6]
    if len(whichData) == 11: 
        ctau = whichData[7:9]
    else:
        ctau = whichData[7:10]
    j = whichData[-1]
    dataName = f"/HiddenGluGluH_mH-{mh}_Phi-{mphi}_ctau-{ctau}_{j}{j}{j}{j}_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW"
    # parser.error(
    #     f"invalid dataset '{whichData}'. Choose one of: "
    #     + ", ".join(sorted(dataSets))
    # )
else:
    dataName = dataSets[whichData]

dataName = "/RelValDisplacedSUSY_14TeV/CMSSW_20_0_0_pre1-PU_150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/GEN-SIM-DIGI-RAW"
print(dataName)
inputMC=getCMSdata(dataName)

if len(inputMC) == 0:
    print(f"ERROR: no files found for {dataName}. Trying local fallback...")
    inputMC=getCMSlocaldata(dataName)
    if len(inputMC) == 0:
        raise RuntimeError(f"ERROR: no files found for {dataName} in local fallback either. Aborting.")

process.source = cms.Source(
    "PoolSource",
    fileNames=cms.untracked.vstring(*inputMC),
)

# process.source = cms.Source(
#     "PoolSource",
#     fileNames=cms.untracked.vstring(
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/29321e3e-1f9c-4b24-b5d8-5f2d04afcb18.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/313a7230-0ca3-43a0-90c7-d9b19e602b49.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/36f286ec-3efd-4d81-8a93-c94fb0f58772.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/385f32c7-f907-4395-903f-4a0d1d54aefb.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/45e2c8d0-0602-4983-9c29-4b4870e9b663.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/4a2d4946-3139-4fac-a158-d8faceee69a2.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/52aea98f-af10-4484-977c-8a997a5a52a7.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/60d96272-1dd9-4c3b-93ee-5e55954c49e6.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/6e9856df-76e8-4c8e-9ac4-fa2772e9430d.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/7c3101fe-8265-497f-9d2a-f0289ac13d66.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/86e055a5-0dc4-46e2-a7b0-07db90c81b0d.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/9063604d-4ff5-49fd-993f-49388cf44863.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/a1d1db3c-bf59-4dc7-8342-7692a589af34.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/a9204407-39a0-43e5-bd5a-c3d600eab045.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/ade8ad66-3f91-430d-9d34-42c37ddff106.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/be339224-92ca-4797-871b-3e7769193908.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/cb26fad2-19b9-43d6-b6db-01ea7028145e.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/d0c02317-e9d6-4741-8bec-cb14867f61c2.root',
#     '/store/relval/CMSSW_20_0_0_pre1/RelValDisplacedSUSY_14TeV/GEN-SIM/150X_mcRun4_realistic_v1_STD_D121_RegeneratedGS_PU_16Aug26-v3/2590000/d55258e9-72fa-4375-83c9-a4c27f9dde25.root',
#     ),
# )

MY_FILE_NAME = f'ggHSimTrackNtuples/statusFiltered-SimTracks_{whichData}_10-events.root'

process.TFileService = cms.Service(
    "TFileService", fileName=cms.string(MY_FILE_NAME), closeFileFast=cms.untracked.bool(True)
)

process.tpNtuple = cms.EDAnalyzer(
    "SimTrackNtupleMaker",
    SimTrackInputTag=cms.InputTag("g4SimHits", ""),
    GenParticleInputTag=cms.InputTag("genParticles", ""),
)

process.p = cms.Path(process.tpNtuple)
process.schedule = cms.Schedule(process.p)