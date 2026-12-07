#!/usr/bin/env python
# emacs: -*- mode: python; py-indent-offset: 4; indent-tabs-mode: nil -*-
# vi: set ft=python sts=4 ts=4 sw=4 et:

from __future__ import print_function

# from future import standard_library
# standard_library.install_aliases()
import os
from glob import glob

import nipype.interfaces.ants as ants
import nipype.interfaces.io as io
import nipype.interfaces.utility as util
import nipype.pipeline.engine as pe  # pypeline engine
from nipype import config, logging
from nipype.interfaces.ants.base import ANTSCommand

config.update_config({'execution': {'stop_on_first_crash': False, 'keep_inputs': True}})

n_cpus=4
ANTSCommand.set_default_num_threads(n_cpus)

#from nipype.workflows.smri.ants import antsRegistrationTemplateBuildSingleIterationWF
from niflow.nipype1.workflows.smri.ants import (antsRegistrationTemplateBuildSingleIterationWF)

#output_dir='/oak/stanford/groups/menon/projects/daelsaid/2020_longitudinal_structural_anaylsis/results/smri/final_pediatrtic_template/'


data_dir='/oak/stanford/groups/daa/projects/daelsaid/2026_asdtd_structural_analysis/data/imaging/participants/structurals'
output_dir='/scratch/users/daelsaid/nipype_template_construction/pediatric_template_full_nipype'

# output_dir='/scratch/users/cdla/longitudinal_structural_template/test_nipype_working/'
images = sorted(glob(os.path.join(data_dir, '*.nii')))
if len(images) < 10:
    raise RuntimeError('Found only {} structural images in {}'.format(len(images), data_dir))
participant_ids = [os.path.basename(path).split('_')[0] for path in images]

if len(participant_ids) != len(set(participant_ids)):
    raise RuntimeError('More than one image per participant ID; review inputs before running.')

if any(os.path.getsize(path) == 0 for path in images):
    raise RuntimeError('At least one input image is empty.')
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, 'inputs_nipype.txt'), 'w') as stream:
    stream.write('\n'.join(images) + '\n')
print('Nipype inputs: {}'.format(len(images)), flush=True)
ListOfImagesDictionaries = [{'T1':x} for x in images]

registrationImageTypes = ['T1']
interpolationMapping = {'T1': 'Linear'}

tbuilder = pe.Workflow(name="antsRegistrationTemplateBuilder")
tbuilder.base_dir = os.path.join(output_dir,'working')

InitialTemplateInputs = [mdict['T1'] for mdict in ListOfImagesDictionaries]

datasource = pe.Node(interface=util.IdentityInterface(fields=['InitialTemplateInputs', 'ListOfImagesDictionaries','registrationImageTypes', 'interpolationMapping']), run_without_submitting=True,name='InputImages')
datasource.inputs.InitialTemplateInputs = InitialTemplateInputs
datasource.inputs.ListOfImagesDictionaries = ListOfImagesDictionaries
datasource.inputs.registrationImageTypes = registrationImageTypes
datasource.inputs.interpolationMapping = interpolationMapping
datasource.inputs.sort_filelist = True

initAvg = pe.Node(interface=ants.AverageImages(), name='initAvg')
initAvg.inputs.dimension = 3
initAvg.inputs.normalize = True
initAvg.inputs.num_threads = n_cpus

tbuilder.connect(datasource, "InitialTemplateInputs", initAvg, "images")

buildTemplateIteration1 = antsRegistrationTemplateBuildSingleIterationWF('iteration01')
tbuilder.connect(initAvg, 'output_average_image', buildTemplateIteration1,
                 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration1, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration1,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration1,
                 'inputspec.interpolationMapping')

buildTemplateIteration2 = antsRegistrationTemplateBuildSingleIterationWF('iteration02')
tbuilder.connect(buildTemplateIteration1, 'outputspec.template',
                 buildTemplateIteration2, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration2, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration2,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration2,
                 'inputspec.interpolationMapping')

buildTemplateIteration3 = antsRegistrationTemplateBuildSingleIterationWF('iteration03')
tbuilder.connect(buildTemplateIteration2, 'outputspec.template',
                 buildTemplateIteration3, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration3, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration3,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration3,
                 'inputspec.interpolationMapping')

buildTemplateIteration4 = antsRegistrationTemplateBuildSingleIterationWF('iteration04')
tbuilder.connect(buildTemplateIteration3, 'outputspec.template',
                 buildTemplateIteration4, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration4, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration4,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration4,
                 'inputspec.interpolationMapping')

buildTemplateIteration5 = antsRegistrationTemplateBuildSingleIterationWF('iteration05')
tbuilder.connect(buildTemplateIteration4, 'outputspec.template',
                 buildTemplateIteration5, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration5, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration5,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration5,
                 'inputspec.interpolationMapping')

buildTemplateIteration6 = antsRegistrationTemplateBuildSingleIterationWF('iteration06')
tbuilder.connect(buildTemplateIteration5, 'outputspec.template',
                 buildTemplateIteration6, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration6, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration6,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration6,
                 'inputspec.interpolationMapping')

buildTemplateIteration7 = antsRegistrationTemplateBuildSingleIterationWF('iteration07')
tbuilder.connect(buildTemplateIteration6, 'outputspec.template',
                 buildTemplateIteration7, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration7, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration7,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration7,
                 'inputspec.interpolationMapping')

buildTemplateIteration8 = antsRegistrationTemplateBuildSingleIterationWF('iteration08')
tbuilder.connect(buildTemplateIteration7, 'outputspec.template',
                 buildTemplateIteration8, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration8, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration8,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration8,
                 'inputspec.interpolationMapping')

buildTemplateIteration9 = antsRegistrationTemplateBuildSingleIterationWF('iteration09')
tbuilder.connect(buildTemplateIteration8, 'outputspec.template',
                 buildTemplateIteration9, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration9, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration9,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration9,
                 'inputspec.interpolationMapping')

buildTemplateIteration10 = antsRegistrationTemplateBuildSingleIterationWF('iteration10')
tbuilder.connect(buildTemplateIteration9, 'outputspec.template',
                 buildTemplateIteration10, 'inputspec.fixed_image')
tbuilder.connect(datasource, 'ListOfImagesDictionaries',
                 buildTemplateIteration10, 'inputspec.ListOfImagesDictionaries')
tbuilder.connect(datasource, 'registrationImageTypes', buildTemplateIteration10,
                 'inputspec.registrationImageTypes')
tbuilder.connect(datasource, 'interpolationMapping', buildTemplateIteration10,
                 'inputspec.interpolationMapping')

datasink = pe.Node(io.DataSink(), name="datasink")
datasink.inputs.base_directory = os.path.join(output_dir,'output')

tbuilder.connect(buildTemplateIteration10, 'outputspec.template', datasink,
                 'PrimaryTemplate')
tbuilder.connect(buildTemplateIteration10,
                 'outputspec.passive_deformed_templates', datasink,
                 'PassiveTemplate')
tbuilder.connect(initAvg, 'output_average_image', datasink,
                 'PreRegisterAverage')

#tbuilder.run(plugin='SLURM',plugin_args={'dont_resubmit_completed_jobs': True,'sbatch_args':'--account=menon -p nih_s10 -c 4 -t 24:00:00','max_jobs':400})
#tbuilder.run(plugin='SLURM',plugin_args={'dont_resubmit_completed_jobs': True,'sbatch_args':'-p menon,normal -c 8 -t 24:00:00'},)

tbuilder.config['execution']['job_finished_timeout'] = 600
tbuilder.run(plugin='SLURM',plugin_args={'dont_resubmit_completed_jobs': True,'max_jobs': 30,'sbatch_args':'-p normal,menon -c %d -t 24:00:00'%n_cpus})
#tbuilder.run(plugin='MultiProc',plugin_args={'n_procs':200} )
#tbuilder.run()
#tbuilder.run(plugin="SLURM")
