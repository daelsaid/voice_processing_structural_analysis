#!/bin/bash
set -euo pipefail

cd /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/nipype_build_pediatric_template/2022/longitudinal_scripts/2026/dev
# source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/longitudinal_env
source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/longitudinal_env; 

export PATH=$PATH:/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
export PATH=$PATH:/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
export OMP_NUM_THREADS=1
# ml load py-nipype

python3 nipype_buildtemplateparallel_v2_dev.py



# sbatch -p menon -t 24:00:00 -c 1 --mem=8G -J buildtemplate_dev --wrap="source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/longitudinal_env; export PATH=$PATH:/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin; export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin; bash /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/nipype_build_pediatric_template/2022/longitudinal_scripts/2026/dev/run_v2_dev.sh"