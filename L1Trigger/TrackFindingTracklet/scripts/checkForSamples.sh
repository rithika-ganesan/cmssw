#!/bin/bash 

mhs=(125 250)
mphis=(15 30 60)
ctaus=(50 100)
js=(uuuu bbbb)

for mh in "${mhs[@]}"; do
    for mphi in "${mphis[@]}"; do
        for ctau in "${ctaus[@]}"; do 
            for j in "${js[@]}"; do
                ds="/HiddenGluGluH_mH-"$mh"_Phi-"$mphi"_ctau-"$ctau"_"$j"_TuneCP5_14TeV-pythia8/Phase2Fall26DIGI-PU200_200X_mcRun4_realistic_v1-v2/GEN-SIM-DIGI-RAW"
                mycommand="dataset=${ds}"
                nevents=$(dasgoclient -query="$mycommand" --json | grep -o '"nevents":[0-9]*' | cut -d: -f2)
                if [[ "$nevents" != "0" ]]; then
                    echo "$mh $mphi $ctau $j $nevents"
                fi
            done
        done
    done
done