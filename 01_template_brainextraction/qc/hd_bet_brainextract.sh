#!/bin/bash


conda activate hdbet



maindir="/Volumes/sasnl_FCI_CC/structural_analysis/from_sherlock/01_antsAtropos"
hd-bet \
  -i "$maindir/bet_asdtd_pediatric_template_N4Corrected0.nii.gz" \
  -o "$maindir/dev/asdtd_pediatric_template_hdbet_v2.nii.gz" \
  -device mps \
  --save_bet_mask
