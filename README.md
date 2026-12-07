# Pediatric structural MRI template workflow for voice processing structural analysis

```text
pediatric-template/
├── README.md
├── 00_buildtemplate/
│   ├── antsMultivariateTemplateConstruction/
│   │   ├── 001_run_antsMultivariateTemplateConstruction2.sh
│   │   └── 001_sbatch_run_antsMultivariateTemplateConstruction2.sh
│   ├── nipype_buildtemplateparallel/
│   │   ├── nipype_buildtemplate_parallel.py
│   │   └── run_nipype.sh
│   └── dev/
│       ├── nipype_buildtemplateparallel_v2.py
│       ├── nipype_buildtemplateparallel_v2_dev.py
│       ├── run_v2.sh
│       └── run_v2_dev.sh
└── 01_template_brainextraction/
    ├── 01_run_antsBrainextraction.sh
    └── 01_sbatch_run_antsBrainextraction.sh
```

## Template building

trying two seperate methods to generate pediatric template- 10 iterations per script
- `001_run_antsMultivariateTemplateConstruction2.sh` builds a T1-weighted template with ten ANTs registration rounds.
- `001_sbatch_run_antsMultivariateTemplateConstruction2.sh` submits the ANTs template-building controller to Slurm.
- `nipype_buildtemplate_parallel.py` defines and runs the parallel Nipype template-building workflow.
- `run_nipype.sh` launches the Nipype workflow.

## Dev test runs

- `nipype_buildtemplateparallel_v2.py` runs one ANTs template-building round on the first three sorted T1 images.
- `nipype_buildtemplateparallel_v2_dev.py` continues the same test for two additional rounds from the first test template.
- `run_v2.sh` launches the one-round test.
- `run_v2_dev.sh` launches the two-round continuation.

## Brain extraction

- `01_run_antsBrainextraction.sh` extracts the brain from the pediatric template generated from multivariate template construction using OASIS reference and a refined registration schedule.
- `01_sbatch_run_antsBrainextraction.sh` submits the brain-extraction job to queue
