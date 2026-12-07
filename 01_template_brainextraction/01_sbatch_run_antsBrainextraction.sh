#!/bin/bash

# oasis_dir=$1
# output_dir=$2

 #/scratch/users/daelsaid/nipype_template_construction/01_antsAtropos

# source /oak/stanford/groups/menon/projects/daelsaid/miniconda/bin/activate /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/longitudinal_env
d=`date +%m_%d_%Y_%T | tr ':' '_'`

# export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
# export PATH="${ANTSPATH}:${PATH}"
# export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=4
# export OMP_NUM_THREADS=4
output_dir="/scratch/users/daelsaid/nipype_template_construction/01_antsAtropos"
oasis_dir="/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/dev_dir/MalfLabelingExample-master/MICCAI2012-Multi-Atlas-Challenge-Data/orig"


script=/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/2026/01_template_brainextraction/01_run_antsBrainextraction.sh


echo '#!/bin/bash' > brainextract_template.sbatch; echo "bash /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/2026/01_template_brainextraction/01_run_antsBrainextraction.sh ${output_dir} ${oasis_dir}" >> brainextract_template.sbatch; sbatch -p menon,normal -c 4 --mem=16G -t 6:00:00 -o ${output_dir}/brainextract_template%j.log brainextract_template.sbatch;  #rm brainextract_template.sbatch




# sbatch -p menon,normal -c 4 --mem=16G -t 06:00:00 -o ${output_dir}/brainextract_template%j.log brainextract_template.sbatch --wrap="bash /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/2026/01_template_brainextraction/01_run_antsBrainextraction.sh ${output_dir} ${oasis_dir}"

# bash 01_sbatch_run_antsBrainextraction.sh /scratch/users/daelsaid/nipype_template_construction/01_antsAtropos /oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/dev_dir/MalfLabelingExample-master/MICCAI2012-Multi-Atlas-Challenge-Data/orig
	# echo '#!/bin/bash' > tmp.sbatch; echo "ml biology; ml ants; bash /oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/ants_workflows/antsMultivariateTemplateConstruction/006_1-1_antsatlastoSSTregistration_cmi.sh ${atlas} ${struct} ${subj} ${visit} ${session} ${subj_file_prefix}" >> tmp.sbatch; sbatch -p owners,menon,normal -c 16 --mem=32G -t 2:00:00 -o ${subj}_log_antsregistrationSynquick.txt tmp.sbatch; rm tmp.sbatch;

