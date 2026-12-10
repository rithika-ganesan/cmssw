#!/bin/bash

for d in 125-15-50-u 125-15-50-b 125-15-100-u 125-15-100-b \
         125-60-50-u 125-60-50-b 125-60-100-u 125-60-100-b \
         250-15-50-u 250-15-50-b 250-15-100-u 250-15-100-b \
         250-60-50-u 250-60-50-b 250-60-100-u 250-60-100-b
do
  fpath="../test/ggHSimTrackNtuples/SimTracks_${d}_10-events.root"
  outpath="../test/ggHSimTrackOutputs/SimTracksCheck_${d}_10-events.txt"

  if [ -f "$fpath" ]; then
    echo "File $fpath exists."
    python3 check_duplicates_simtracks.py "$fpath" &> "$outpath"
  fi
done