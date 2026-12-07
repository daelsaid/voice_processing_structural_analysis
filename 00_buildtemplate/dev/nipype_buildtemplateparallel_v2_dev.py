#!/usr/bin/env python3
# Development continuation from the completed one-round template. Run run_dev.sh.
#de running this on voice processing asd and td datasetes

import os
import re
import subprocess
from glob import glob

# Sherlock paths for the current structural cohort.
data_dir = '/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/data/imaging/participants/structurals/test_subjects'
output_dir = '/scratch/users/daelsaid/nipype_template_construction/pediatric_template_v2_cont'

# Continue the completed three-subject test for two additional rounds.
max_images = 3
n_iterations = 2
initial_template = '/scratch/users/daelsaid/nipype_template_construction/pediatric_template_test_v2/pediatric_v2_template0.nii.gz'
expected_input_names = {
    '7014_visit4_session1_anatomical_seg_spm12_spgr.nii',
    '7384_visit1_session1_anatomical_seg_spm12_spgr.nii',
    '7657_visit1_session1_anatomical_seg_spm12_spgr.nii',
}
registration_iterations = '100x100x70x20'
shrink_factors = '6x4x2x1'
smoothing_sigmas = '3x2x1x0vox'

n_cpus = 1  # Matches the installed ANTs 2.3.1 SLURM allocation.
partition = 'normal,menon'
walltime = '24:00:00'  # Per registration job, not the entire workflow.
memory = '8G'
n4_correct = 1  # Change to 0 if the inputs have already received N4 correction.
backup_each_iteration = 1  # Save intermediate templates, warped images and transforms.

# Include both compressed and uncompressed T1 files (as used in the test).
images = sorted(glob(os.path.join(data_dir, '*.nii.gz')) +
                glob(os.path.join(data_dir, '*.nii')))
if max_images is not None:
    images = images[:max_images]
if {os.path.basename(image) for image in images} != expected_input_names:
    raise RuntimeError('Selected T1 files differ from the completed three-subject test.')
if not os.path.isfile(initial_template) or os.path.getsize(initial_template) == 0:
    raise RuntimeError('Starting template missing or empty: ' + initial_template)
if len(images) < 2:
    raise RuntimeError('Need at least two T1 images; check data_dir.')
if any(not os.path.isfile(image) or os.path.getsize(image) == 0 for image in images):
    raise RuntimeError('An input image is missing or empty.')
if len(set(os.path.realpath(image) for image in images)) != len(images):
    raise RuntimeError('Multiple inputs point to the same image.')
# ANTs shell scripts have path parsing limitations. Use simple Sherlock paths.
for path in [data_dir, output_dir] + images:
    if re.search(r'[^A-Za-z0-9_./+\-]', path):
        raise RuntimeError('Use paths without spaces or shell characters: ' + path)
if os.path.exists(output_dir) and os.listdir(output_dir):
    raise RuntimeError('Output directory is not empty. Choose a new output_dir.')

# Use the existing installation; no rebuild or ANTs module is needed.
ants_bin = '/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/scripts/smri/software/ants/install/bin'
os.environ['ANTSPATH'] = ants_bin + '/'
os.environ['PATH'] = ants_bin + os.pathsep + os.environ['PATH']
ants_script = os.path.join(ants_bin, 'antsMultivariateTemplateConstruction2.sh')
if not os.path.isfile(ants_script) or not os.access(ants_script, os.X_OK):
    raise RuntimeError('Template script missing or not executable: ' + ants_script)

os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS'] = str(n_cpus)
os.environ['OMP_NUM_THREADS'] = str(n_cpus)
os.makedirs(output_dir, exist_ok=True)
input_list = os.path.join(output_dir, 'inputs_v2.txt')
with open(input_list, 'w') as stream:
    stream.write('\n'.join(images) + '\n')

command = [
    ants_script,
    '-d', '3', '-k', '1',
    '-i', str(n_iterations),
    '-t', 'SyN', '-m', 'CC',
    '-q', registration_iterations,
    '-f', shrink_factors, '-s', smoothing_sigmas,
    # Match the original ordering: average inputs before registration.
    '-g', '0.2', '-r', '0', '-l', '1', '-a', '1',
    '-n', str(n4_correct),
    '-b', str(backup_each_iteration),
    '-c', '5',  # SLURM submits the individual registration jobs.
    '-u', walltime, '-v', memory,
    # The older script exports ANTSPATH explicitly, so set threads inside workers.
    '-p', ('#SBATCH --partition=' + partition + '\n'
           'export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=' + str(n_cpus) + '\n'
           'export OMP_NUM_THREADS=' + str(n_cpus) + '\n'
           'export PATH="${ANTSPATH}:${PATH}"'),
    '-o', os.path.join(output_dir, 'pediatric_v2_'),
    '-z', initial_template,
    input_list,
]

print('Images: {}; template rounds: {}'.format(len(images), n_iterations), flush=True)
print('Output: ' + output_dir, flush=True)
print('Progress log: ' + os.path.join(output_dir, 'construction_v2.log'), flush=True)
with open(os.path.join(output_dir, 'construction_v2.log'), 'w') as log:
    subprocess.run(command, cwd=data_dir, stdout=log, stderr=subprocess.STDOUT, check=True)

final_template = os.path.join(output_dir, 'pediatric_v2_template0.nii.gz')
if not os.path.isfile(final_template) or os.path.getsize(final_template) == 0:
    raise RuntimeError('Final template missing or empty; inspect construction_v2.log.')
print('Finished: ' + final_template)
print('Inspect registration quality and saved intermediates before using the template.')
