#!/bin/bash
# Submit one ANTs template-construction controller job for the cohort.
set -euo pipefail

# data_dir=$1 #/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/data/imaging/participants/structurals
# output_dir= $2 #/scratch/users/daelsaid/nipype_template_construction/pediatric_template_full_ants
# run_script=$3 #/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/nipype_build_pediatric_template/2022/longitudinal_scripts/2026/antsMultivariateTemplateConstruction/001_run_antsMultivariateTemplateConstruction2.sh

data_dir=/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/data/imaging/participants/structurals
output_dir=/scratch/users/daelsaid/nipype_template_construction/pediatric_template_full_ants
run_script=/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/nipype_build_pediatric_template/2022/longitudinal_scripts/2026/antsMultivariateTemplateConstruction/001_run_antsMultivariateTemplateConstruction2.sh

[[ -f "$run_script" ]] || { echo "Missing run script: $run_script" >&2; exit 1; }
mkdir -p "$(dirname "$output_dir")"

sbatch -p menon -t 7-00:00:00 -c 1 --mem=8G \
    -J pediatric_ants \
    -o "$(dirname "$output_dir")/pediatric_ants_controller_%j.log" \
    "$run_script" "$data_dir" "$output_dir"
