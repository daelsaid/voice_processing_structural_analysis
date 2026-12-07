#!/bin/bash
set -euo pipefail

# export PATH=$PATH:/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
export PYTHONPATH="/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/software/nipype1-workflows/package:${PYTHONPATH:-}"

export PATH="${ANTSPATH}:${PATH}"
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=4
export OMP_NUM_THREADS=4

source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/longitudinal_env; 
ml biology py-nipype/1.1.3_py36

python3 nipype_buildtemplate_parallel.py


# sbatch -J pediatric_nipype -p menon -t 7-00:00:00 -c 4 --mem=16G -o /scratch/users/daelsaid/nipype_template_construction/nipype_controller_%j.log --wrap="source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/longitudinal_env; export PATH=$PATH:/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin; export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin;export PYTHONPATH="/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/software/nipype1-workflows/package:${PYTHONPATH:-}"; ml biology py-nipype/1.1.3_py36; bash /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/nipype_build_pediatric_template/2022/longitudinal_scripts/2026/nipype_buildtemplateparallel/run_nipype.sh"