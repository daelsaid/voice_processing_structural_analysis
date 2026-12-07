#!/bin/bash

output_dir=$1 
oasis_dir=$2

source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/longitudinal_env

export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
# export PYTHONPATH="/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/software/nipype1-workflows/package:${PYTHONPATH:-}"
export PATH="${ANTSPATH}:${PATH}"
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=4
export OMP_NUM_THREADS=4

cd $output_dir
# mkdir -p "$output_dir"



sed 's/50x10x0/100x70x40/g' "${ANTSPATH}/antsBrainExtraction.sh" > "${output_dir}/antsBrainExtraction_refine.sh"

# Confirm the replacement before running.
grep -n '100x70x40' "${output_dir}/antsBrainExtraction_refine.sh"
echo "$output_dir $oasis_dir"


# ${ANTSPATH}/antsBrainExtraction.sh \


bash ${output_dir}/antsBrainExtraction_refine.sh \
  -d 3 \
  -a ${output_dir}/asdtd_pediatric_template.nii.gz \
  -e ${oasis_dir}/T_template0.nii.gz \
  -m ${oasis_dir}/T_template0_BrainCerebellumProbabilityMask.nii.gz \
  -f ${oasis_dir}/T_template0_BrainCerebellumRegistrationMask.nii.gz \
  -o ${output_dir}/bet_asdtd_pediatric_template_ \
  -k 1