#!/bin/bash

set -euo pipefail
data_dir=${1:?Usage: 001_run_antsMultivariateTemplateConstruction2.sh INPUT_DIR OUTPUT_DIR}
output_dir=${2:?Usage: 001_run_antsMultivariateTemplateConstruction2.sh INPUT_DIR OUTPUT_DIR}

export PYTHONPATH="/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/scripts/smri/structural_pipeline/software/nipype1-workflows/package:${PYTHONPATH:-}"
export ANTSPATH=/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin
export PATH=$PATH:/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin

export PATH="${ANTSPATH}:${PATH}"
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
export OMP_NUM_THREADS=1

ants_script="${ANTSPATH}/antsMultivariateTemplateConstruction2.sh"

[[ -x "$ants_script" ]] || { echo "Missing ANTs script: $ants_script" >&2; exit 1; }
[[ -d "$data_dir" ]] || { echo "Missing input directory: $data_dir" >&2; exit 1; }
[[ ! -e "$output_dir" || -z "$(ls -A "$output_dir")" ]] || {
    echo "Output directory is not empty: $output_dir" >&2
    exit 1
}
mkdir -p "$output_dir"
find "$data_dir" -maxdepth 1 -type f -name '*.nii' | LC_ALL=C sort > "$output_dir/inputs_ants.txt"
image_count=$(wc -l < "$output_dir/inputs_ants.txt")
((image_count > 0)) || { echo "No input images found in $data_dir" >&2; exit 1; }
worker_setup=$(printf '#SBATCH --partition=normal,menon\nexport ANTSPATH=%s\nexport PATH="${ANTSPATH}:${PATH}"\nexport ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1\nexport OMP_NUM_THREADS=1' "$ANTSPATH")

echo "Images: $image_count; template rounds: 10"
echo "Output: $output_dir"
echo "Progress log: $output_dir/construction_ants.log"
cd "$data_dir"


"$ants_script" \
    -d 3 -k 1 -i 10 -t SyN -m CC \
    -q 100x100x70x20 -f 6x4x2x1 -s 3x2x1x0vox \
    -g 0.2 -r 0 -l 1 -a 1 -n 1 -b 1 \
    -c 5 -u 24:00:00 -v 8G -p "$worker_setup" \
    -o "$output_dir/pediatric_ants_" \
    "$output_dir/inputs_ants.txt" \
    > "$output_dir/construction_ants.log" 2>&1

final_template="$output_dir/pediatric_ants_template0.nii.gz"
[[ -s "$final_template" ]] || {echo "Final template missing or empty; inspect construction_ants.log" >&2; exit 1;}
echo "Finished: $final_template"
