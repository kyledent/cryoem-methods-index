# Cryo-EM methods development index

People, organizations and projects on GitHub and GitLab working on cryo-EM and cryo-ET methods.
Edit `index.json`, then run `python update.py` to refresh stars and activity.

Papers link to the peer-reviewed publication and, where one exists, its preprint (bioRxiv / arXiv). Projects without a paper link their citable software DOI (Zenodo).

Curated by [@kyledent](https://github.com/kyledent). Descriptions are the curator's summaries;
corrections and additions are welcome via issue or pull request.

_Last updated: 2026-12-21_ · Links are checked weekly: [link report](LINK_REPORT.md)

## Projects

### Cryo-ET

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [IsoNet-cryoET/IsoNet](https://github.com/IsoNet-cryoET/IsoNet) | 92 | 2024-12-29 | MIT (permissive) | Self-supervised learning for isotropic cryoET reconstruction | [Nat Commun 2022](https://doi.org/10.1038/s41467-022-33957-8)<br>[bioRxiv 2021 (preprint)](https://doi.org/10.1101/2021.07.17.452128) |
| [SBC-Utrecht/PyTom](https://github.com/SBC-Utrecht/PyTom) | 46 | 2026-01-05 | GPL-2.0 (copyleft) ✔ | PyTom software for cryo-tomogram processing — Original PyTom toolbox. New template-matching work is in pytom-match-pick (FridoF/PyTom is a fork) | [J Struct Biol 2012](https://doi.org/10.1016/j.jsb.2011.12.003) |
| [warpem/miss-alignment](https://github.com/warpem/miss-alignment) | 43 | 2026-11-24 | BSD-3-Clause (permissive) | learns to improve tilt-series alignment by making it worse | [bioRxiv 2026 (preprint)](https://doi.org/10.64898/2026.04.29.721716) |
| [StochasticAnalytics/emClarity](https://github.com/StochasticAnalytics/emClarity) | 42 | 2025-09-04 | LGPL-3.0 (weak copyleft) |  | [Nat Methods 2018](https://doi.org/10.1038/s41592-018-0167-z)<br>[bioRxiv 2017 (preprint)](https://doi.org/10.1101/231605) |
| [copick/copick](https://github.com/copick/copick) | 35 | 2026-12-12 | MIT (permissive) | Definitions for a collaborative cryoET annotation tool. | [Protein Sci 2026](https://doi.org/10.1002/pro.70578) |
| [turonova/novaCTF](https://github.com/turonova/novaCTF) | 34 | 2026-12-08 | GPL-3.0 (copyleft) ✔ | 3D-CTF correction for cryo-electron tomography | [J Struct Biol 2017](https://doi.org/10.1016/j.jsb.2017.07.007) |
| [teamtomo/teamtomo](https://github.com/teamtomo/teamtomo) | 23 | 2026-12-21 | BSD-3-Clause (permissive) | modular Python packages for cryo-EM and cryo-ET | [Zenodo 2026 (software DOI)](https://doi.org/10.5281/zenodo.18405652) |
| [warpem/warpylib](https://github.com/warpem/warpylib) | 8 | 2026-12-18 | MIT (permissive) | PyTorch reimplementation of core WarpLib functionality (CTF, tilt-series geometry, subtomogram reconstruction) |  |
| [IMOD (external)](https://bio3d.colorado.edu/imod/) | – | – | GPL-2.0 (copyleft) ✔ | Tomographic reconstruction, modelling and visualisation — Not on GitHub/GitLab: Mercurial repo at bio3d.colorado.edu/imod/nightlyBuilds/IMOD (see bio3d.colorado.edu/imod/source.html) | [J Struct Biol 1996](https://doi.org/10.1006/jsbi.1996.0013) |
| [Dynamo (external)](https://www.dynamo-em.org) | – | – | LicenseRef-Dynamo-MIT-style (permissive) ✔ | Subtomogram averaging (MATLAB and standalone) — No public code repository: tar packages (MATLAB version + standalone with MCR) via Google Drive links on the Dynamo wiki Downloads page | [J Struct Biol 2012](https://doi.org/10.1016/j.jsb.2011.12.017)<br>[Acta Cryst D 2017](https://doi.org/10.1107/S2059798317003369) |

### Data

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [chanzuckerberg/cryoet-data-portal](https://github.com/chanzuckerberg/cryoet-data-portal) | 32 | 2026-12-17 | MIT (permissive) | CryoET Data Portal | [Nat Methods 2024](https://doi.org/10.1038/s41592-024-02477-2) |

### Data collection

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [eisfabian/PACEtomo](https://github.com/eisfabian/PACEtomo) | 46 | 2026-12-04 | GPL-3.0 (copyleft) | Parallel cryo electron tomography via beam image shift | [Nat Methods 2022](https://doi.org/10.1038/s41592-022-01690-1)<br>[bioRxiv 2022 (preprint)](https://doi.org/10.1101/2022.04.07.487557) |
| [eisfabian/SPACEtomo](https://github.com/eisfabian/SPACEtomo) | 26 | 2026-12-21 | GPL-3.0 (copyleft) | Smart Parallel Automated Cryo Electron tomography | [Nat Methods 2024](https://doi.org/10.1038/s41592-024-02373-9)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.12.14.571776) |
| [mastcu/SerialEM](https://github.com/mastcu/SerialEM) | 22 | 2026-12-19 | MIT (permissive) ✔ | Official source (also a Mercurial mirror at bio3d.colorado.edu) | [J Struct Biol 2005](https://doi.org/10.1016/j.jsb.2005.07.007) |
| [SMLC-NYSBC/ptolemy](https://github.com/SMLC-NYSBC/ptolemy) | 18 | 2025-03-09 | ⚠️ CC-BY-NC-4.0 (non-commercial) ✔ | Public release of Ptolemy package for automated targeting of Cryo-EM grids | [IUCrJ 2023](https://doi.org/10.1107/S2052252522010612)<br>[arXiv 2021 (preprint)](https://arxiv.org/abs/2112.01534) |
| [wright-cemrc-projects/cryoet-montage](https://github.com/wright-cemrc-projects/cryoet-montage) | 17 | 2024-10-25 | MIT (permissive) | SerialEM, Python, and Unity Simulations for Cryo-Electron Tomography and Montage Tomography. | [J Struct Biol 2022](https://doi.org/10.1016/j.jsb.2022.107860)<br>[bioRxiv 2021 (preprint)](https://doi.org/10.1101/2021.11.02.466666) |
| [directelectron/deapi](https://github.com/directelectron/deapi) | 7 | 2026-12-17 | MIT (permissive) | The python api for interacting with DE Mission Control Software |  |
| [ccpem/cryoef (GitLab)](https://gitlab.com/ccpem/cryoef) | 0 | 2019-12-03 | MIT (permissive) | cryoEF is a command-line tool for analysing the orientation distribution of single-particle EM data according to the algorithm described in Naydenova and Russo, 2017 | [Nat Commun 2017](https://doi.org/10.1038/s41467-017-00782-3) |

### Education

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [warpem/euler-hunt](https://github.com/warpem/euler-hunt) | 2 | 2026-02-16 | BSD-3-Clause (permissive) | Browser game teaching cryo-EM orientation (Euler angle) determination |  |

### File formats

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [ccpem/mrcfile](https://github.com/ccpem/mrcfile) | 85 | 2026-03-02 | BSD-3-Clause (permissive) | A Python implementation of the MRC2014 file format | [J Struct Biol 2015](https://doi.org/10.1016/j.jsb.2015.04.002) |
| [azazellochg/3DEM-conventions](https://github.com/azazellochg/3DEM-conventions) | 19 | 2022-02-22 | GPL-3.0 (copyleft) | Conventions for 3DEM software packages | [J Struct Biol 2005](https://doi.org/10.1016/j.jsb.2005.06.001) |
| [warpem/mrc-parser](https://github.com/warpem/mrc-parser) | 0 | 2026-02-14 | BSD-3-Clause (permissive) | JavaScript/npm parser for MRC files |  |

### Heterogeneity

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [ml-struct-bio/cryodrgn](https://github.com/ml-struct-bio/cryodrgn) | 397 | 2026-12-18 | GPL-3.0 (copyleft) | Neural networks for cryo-EM reconstruction | [Nat Methods 2021](https://doi.org/10.1038/s41592-020-01049-4)<br>[bioRxiv 2020 (preprint)](https://doi.org/10.1101/2020.03.27.003871) |
| [bytedance/cryostar](https://github.com/bytedance/cryostar) | 68 | 2024-11-04 | Apache-2.0 (permissive) | Leveraging Structural Priors and Constraints for Cryo-EM Heterogeneous Reconstruction | [Nat Methods 2024](https://doi.org/10.1038/s41592-024-02486-1)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.10.31.564872) |
| [ml-struct-bio/drgnai](https://github.com/ml-struct-bio/drgnai) | 62 | 2026-04-07 | GPL-3.0 (copyleft) |  | [Nat Methods 2025](https://doi.org/10.1038/s41592-025-02720-4)<br>[bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.05.30.596729) |
| [ml-struct-bio/CryoBench](https://github.com/ml-struct-bio/CryoBench) | 43 | 2026-06-02 | ⚠️ none ✔ | Diverse and challenging datasets for the heterogeneity problem in cryo-EM | [NeurIPS 2024](https://doi.org/10.52202/079017-2840)<br>[arXiv 2024 (preprint)](https://arxiv.org/abs/2408.05526) |
| [3dem/DynaMight](https://github.com/3dem/DynaMight) | 34 | 2025-09-18 | BSD-3-Clause (permissive) ✔ | Tool for reconstruction and analysis of continuous heterogeneity of a cryo-EM dataset | [Nat Methods 2024](https://doi.org/10.1038/s41592-024-02377-5)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.10.18.562877) |
| [bpowell122/tomodrgn](https://github.com/bpowell122/tomodrgn) | 33 | 2026-10-23 | GPL-3.0 (copyleft) | Neural networks to analyze structural heterogeneity in cryo-electron sub-tomograms | [Nat Methods 2024](https://doi.org/10.1038/s41592-024-02210-z)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.05.31.542975) |

### Model building

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [3dem/model-angelo](https://github.com/3dem/model-angelo) | 179 | 2026-12-15 | MIT (permissive) | Automatic atomic model building program for cryo-EM maps | [Nature 2024](https://doi.org/10.1038/s41586-024-07215-4)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.05.16.541002) |
| [pemsley/coot](https://github.com/pemsley/coot) | 176 | 2026-12-19 | GPL-3.0 (copyleft) | Software for macromolecular model-building | [Acta Cryst D 2010](https://doi.org/10.1107/S0907444910007493) |
| [gchojnowski/checkmysequence (GitLab)](https://gitlab.com/gchojnowski/checkmysequence) | 1 | 2026-10-14 | BSD-3-CLAUSE (permissive) | sequence assignment validation in MX and EM models | [Acta Cryst D 2022](https://doi.org/10.1107/S2059798322005009)<br>[bioRxiv 2022 (preprint)](https://doi.org/10.1101/2022.01.04.474974) |
| [topf-lab/tempy-reff (GitLab)](https://gitlab.com/topf-lab/tempy-reff) | 1 | 2026-11-03 | ⚠️ LicenseRef-TEMPy-ReFF-Academic (non-commercial) ✔ | TEMPy-REFF refinement. TEMPy 2 itself is distributed via PyPI as BioTEMPy (https://pypi.org/project/BioTEMPy/) | [Nat Commun 2024](https://doi.org/10.1038/s41467-023-44593-1)<br>[bioRxiv 2022 (preprint)](https://doi.org/10.1101/2022.06.08.495259)<br>[Acta Cryst D 2021](https://doi.org/10.1107/S2059798320014928) |
| [gchojnowski/doublehelix (GitLab)](https://gitlab.com/gchojnowski/doublehelix) | 0 | 2026-08-18 | BSD-3-CLAUSE (permissive) | sequence identification/assignment and base-pairing restraints for RNA/DNA models in EM and MX | [Nucleic Acids Res 2023](https://doi.org/10.1093/nar/gkad553)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.02.17.528963) |

### Particle picking

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [tbepler/topaz](https://github.com/tbepler/topaz) | 224 | 2026-11-13 | GPL-3.0 (copyleft) | Pipeline for particle picking in cryo-electron microscopy images using convolutional neural networks trained from positive and unlabeled examples. Also featuring micrograph and tomogram denoising with DNNs. | [Nat Methods 2019](https://doi.org/10.1038/s41592-019-0575-8)<br>[arXiv 2018 (preprint)](https://arxiv.org/abs/1803.08207)<br>[Nat Commun 2020](https://doi.org/10.1038/s41467-020-18952-1)<br>[bioRxiv 2019 (preprint)](https://doi.org/10.1101/838920) |
| [SBC-Utrecht/pytom-match-pick](https://github.com/SBC-Utrecht/pytom-match-pick) | 65 | 2026-11-24 | GPL-2.0 (copyleft) | GPU-accelerated template matching for cryo-ET | [J Struct Biol X 2025](https://doi.org/10.1016/j.yjsbx.2025.100125)<br>[bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.09.17.613497)<br>[Int J Mol Sci 2023](https://doi.org/10.3390/ijms241713375) |
| [MPI-Dortmund/tomotwin-cryoet](https://github.com/MPI-Dortmund/tomotwin-cryoet) | 48 | 2025-11-24 | MPL-2.0 (weak copyleft) | cryo-ET particle picking by representation and metric learning | [Nat Methods 2023](https://doi.org/10.1038/s41592-023-01878-z)<br>[bioRxiv 2022 (preprint)](https://doi.org/10.1101/2022.06.24.497279) |
| [warpem/warp-tm-vis](https://github.com/warpem/warp-tm-vis) | 6 | 2025-11-24 | BSD-3-Clause (permissive) | Visualize 3D template matching results from Warp |  |

### Post-processing

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [rsanchezgarc/deepEMhancer](https://github.com/rsanchezgarc/deepEMhancer) | 62 | 2026-09-25 | Apache-2.0 (permissive) | Deep learning for cryo-EM maps post-processing | [Commun Biol 2021](https://doi.org/10.1038/s42003-021-02399-1)<br>[bioRxiv 2020 (preprint)](https://doi.org/10.1101/2020.06.12.148296) |
| [bforsbe/OccuPy](https://github.com/bforsbe/OccuPy) | 20 | 2026-01-23 | GPL-3.0 (copyleft) |  | [Nat Commun 2023](https://doi.org/10.1038/s41467-023-41478-1)<br>[bioRxiv 2023 (preprint)](https://doi.org/10.1101/2023.01.18.524529) |
| [cryoTUD/locscale](https://github.com/cryoTUD/locscale) | 8 | 2026-12-21 | BSD-3-Clause (permissive) ✔ | LocScale / LocScale-2.0 local map sharpening | [eLife 2017](https://doi.org/10.7554/eLife.27131)<br>[bioRxiv 2017 (preprint)](https://doi.org/10.1101/121913)<br>[Nat Commun 2026](https://doi.org/10.1038/s41467-026-75327-8)<br>[bioRxiv 2025 (preprint)](https://doi.org/10.1101/2025.09.11.674726) |
| [ccpem/emda (GitLab)](https://gitlab.com/ccpem/emda) | 3 | 2026-12-17 | MPL-2.0 (weak copyleft) | EM map manipulation tools | [J Struct Biol 2022](https://doi.org/10.1016/j.jsb.2021.107826)<br>[bioRxiv 2021 (preprint)](https://doi.org/10.1101/2021.07.26.453750) |

### Segmentation

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [teamtomo/membrain-seg](https://github.com/teamtomo/membrain-seg) | 95 | 2026-07-20 | BSD-3-Clause (permissive) ✔ | membrane segmentation in 3D for cryo-ET | [Nat Methods 2026](https://doi.org/10.1038/s41592-026-03178-8)<br>[bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.01.05.574336) |
| [mgflast/easymode](https://github.com/mgflast/easymode) | 50 | 2026-12-11 | GPL-3.0-or-later (copyleft) ✔ | Pretrained general networks for segmenting cellular cryo-ET | [bioRxiv 2026 (preprint)](https://doi.org/10.64898/2026.05.19.726344) |
| [mgflast/Ais](https://github.com/mgflast/Ais) | 33 | 2026-12-13 | GPL-3.0 (copyleft) ✔ |  | [eLife 2024](https://doi.org/10.7554/eLife.98552)<br>[bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.04.04.586917) |
| [SMLC-NYSBC/TARDIS](https://github.com/SMLC-NYSBC/TARDIS) | 25 | 2026-12-06 | MIT (permissive) | Transformer And Rapid Dimensionless Instance Segmentation | [bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.12.19.629196) |

### Simulation

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [michael-0brien/cryojax](https://github.com/michael-0brien/cryojax) | 55 | 2026-12-17 | AGPL-3.0 (copyleft) | A cryo-electron microscopy image simulation library for building data analysis in JAX | [Acta Cryst D 2026](https://doi.org/10.1107/S2059798326000550)<br>[bioRxiv 2025 (preprint)](https://doi.org/10.1101/2025.10.23.682564) |
| [alexjnoble/VirtualIce](https://github.com/alexjnoble/VirtualIce) | 20 | 2024-10-25 | MIT (permissive) | Half-synthetic cryoEM micrograph generator that projects pdbs>mrcs onto existing buffer cryoEM micrographs | [bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.09.28.615520) |
| [warpem/torch-projectors](https://github.com/warpem/torch-projectors) | 9 | 2026-10-02 | MIT (permissive) | Differentiable 2D/3D Fourier-space projection library for PyTorch (CPU, CUDA, MPS) |  |
| [deepet/faket (GitLab)](https://gitlab.com/deepet/faket) | 0 | 2025-08-12 | ⚠️ none ✔ | FakET: Simulating Cryo-Electron Tomograms with Neural Style Transfer | [Structure 2025](https://doi.org/10.1016/j.str.2025.01.020)<br>[arXiv 2023 (preprint)](https://arxiv.org/abs/2304.02011) |

### Single particle

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [3dem/relion](https://github.com/3dem/relion) | 572 | 2026-12-17 | GPL-2.0 (copyleft) | Image-processing software for cryo-electron microscopy | [J Struct Biol 2012](https://doi.org/10.1016/j.jsb.2012.09.006)<br>[FEBS Open Bio 2024](https://doi.org/10.1002/2211-5463.13873)<br>[bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.04.26.591129) |
| [timothygrant80/cisTEM](https://github.com/timothygrant80/cisTEM) | 48 | 2026-11-17 | LicenseRef-Janelia-1.2 (permissive) ✔ | Official source; pre-compiled binaries at cistem.org | [eLife 2018](https://doi.org/10.7554/eLife.35383)<br>[bioRxiv 2018 (preprint)](https://doi.org/10.1101/257618) |
| [I2PC/xmipp3](https://github.com/I2PC/xmipp3) | 44 | 2026-12-21 | GPL-3.0 (copyleft) | Xmipp is a suite of image processing programs, primarily aimed at single-particle 3D electron microscopy. | [J Struct Biol 2013](https://doi.org/10.1016/j.jsb.2013.09.015) |
| [IsoNet-cryoET/spIsoNet](https://github.com/IsoNet-cryoET/spIsoNet) | 39 | 2026-11-30 | MIT (permissive) | Overcoming the preferred orientation problem in cryoEM with self-supervised deep-learning | [Nat Methods 2024](https://doi.org/10.1038/s41592-024-02505-1)<br>[bioRxiv 2024 (preprint)](https://doi.org/10.1101/2024.04.11.588921) |
| [SPHIRE (external)](https://sphire.mpg.de) | – | – | GPL-3.0 (copyleft) ✔ | Single-particle analysis suite (MPI Dortmund) — No separate repository: the source is the sphire/ directory of cryoem/eman2, and releases are combined SPHIRE/EMAN2/SPARX releases. TranSPHIRE is at MPI-Dortmund/transphire | [J Vis Exp 2017](https://doi.org/10.3791/55448) |

### Single particle / Cryo-ET

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [cryoem/eman2](https://github.com/cryoem/eman2) | 170 | 2026-12-02 | BSD-3-Clause OR GPL-2.0-or-later (permissive) ✔ | A scientific image processing software suite with a focus on CryoEM and CryoET | [J Struct Biol 2007](https://doi.org/10.1016/j.jsb.2006.05.009) |
| [warpem/warp](https://github.com/warpem/warp) | 92 | 2026-12-18 | GPL-3.0 (copyleft) | Real-time cryo-EM/cryo-ET preprocessing (Warp) and multi-particle refinement (M) | [Nat Methods 2019](https://doi.org/10.1038/s41592-019-0580-y)<br>[bioRxiv 2018 (preprint)](https://doi.org/10.1101/338558)<br>[Nat Methods 2021](https://doi.org/10.1038/s41592-020-01054-7)<br>[bioRxiv 2020 (preprint)](https://doi.org/10.1101/2020.06.05.136341) |

### Workflows

| Project | ★ | Last push | License | Description | Papers |
|---|---|---|---|---|---|
| [asarnow/pyem](https://github.com/asarnow/pyem) | 144 | 2026-09-12 | GPL-3.0 (copyleft) | Python programs for electron microscopy | [Zenodo 2019 (software DOI)](https://doi.org/10.5281/zenodo.3576630) |
| [cryoem-uoft/cryosparc-tools](https://github.com/cryoem-uoft/cryosparc-tools) | 52 | 2026-12-15 | BSD-3-Clause (permissive) | Python library that enables scripting access to CryoSPARC, a cryo-EM software package. | [Nat Methods 2017](https://doi.org/10.1038/nmeth.4169) |
| [warpem/relay](https://github.com/warpem/relay) | 13 | 2026-12-19 | MIT (permissive) | Web-based platform for building, running and monitoring cryo-EM processing pipelines |  |
| [ccpem/ccpem-pipeliner (GitLab)](https://gitlab.com/ccpem/ccpem-pipeliner) | 9 | 2026-12-18 | MPL-2.0 (weak copyleft) | Python pipeliner for CCP-EM and RELION | [Acta Cryst D 2017 (CCP-EM suite)](https://doi.org/10.1107/S2059798317007859) |
| [scipion-em/scipion-app](https://github.com/scipion-em/scipion-app) | 7 | 2026-11-05 | GPL-3.0 (copyleft) | Base Scipion application that is based on pyworkflow and all extension plugins | [J Struct Biol 2016](https://doi.org/10.1016/j.jsb.2016.04.010) |
| [warpem/relay-mcp](https://github.com/warpem/relay-mcp) | 0 | 2026-07-04 | ⚠️ none ✔ | Claude Code plugin for the Relay cryo-EM workflow platform |  |

## License analysis

Licenses are detected by the GitHub and GitLab APIs; entries marked ✔ were checked by hand. Always read the repository's own terms before reuse.

| Class | Projects |
|---|---|
| Permissive | 31 |
| Weak copyleft | 4 |
| Copyleft | 22 |
| Non-commercial | 2 |
| None | 3 |

### Hand-reviewed

| Project | License | Finding | Reviewed |
|---|---|---|---|
| [3dem/DynaMight](https://github.com/3dem/DynaMight) | BSD-3-Clause | LICENSE is standard BSD 3-Clause text with a 'BSD License' heading that GitHub does not recognise. | 2026-12-21 |
| [Dynamo (external)](https://www.dynamo-em.org) | LicenseRef-Dynamo-MIT-style | licenses/license_dynamo.txt in the MATLAB download package (dynamoForMatlab.tar): short MIT-style permissive licence, (c) 2012 Castaño-Díez & Stahlberg, University of Basel. Free use 'without restriction', provided the notice is kept; no warranty. The standalone build also bundles MathWorks MCR libraries, which have their own licence. | 2026-12-21 |
| [IMOD (external)](https://bio3d.colorado.edu/imod/) | GPL-2.0 | COPYRIGHT.txt: GPL-2.0, with the libraries written entirely in C/C++ under LGPL. Copyright Regents of the University of Colorado. | 2026-12-21 |
| [SBC-Utrecht/PyTom](https://github.com/SBC-Utrecht/PyTom) | GPL-2.0 | LICENSE file is GPL v2. The README licence paragraph uses 'version 3 or later' wording but links to GPL-2.0, so the repo is internally inconsistent. | 2026-12-21 |
| [SMLC-NYSBC/ptolemy](https://github.com/SMLC-NYSBC/ptolemy) | CC-BY-NC-4.0 | No LICENSE file. The README states CC BY-NC 4.0, so no commercial use, and it is not an OSI open-source licence. | 2026-12-21 |
| [SPHIRE (external)](https://sphire.mpg.de) | GPL-3.0 | Inconsistent: sphire/setup.py declares GPLv3, while source-file headers carry the joint BSD / GPL-2.0-or-later notice shared with EMAN2. Recorded the stricter GPL-3.0. | 2026-12-21 |
| [cryoTUD/locscale](https://github.com/cryoTUD/locscale) | BSD-3-Clause | LICENSE is BSD 3-Clause with an added TU Delft copyright-disclaimer header. | 2026-12-21 |
| [cryoem/eman2](https://github.com/cryoem/eman2) | BSD-3-Clause OR GPL-2.0-or-later | No LICENSE file. README and source headers state a joint BSD/GPL licence, but some dependencies are GPL-only, so BSD use is your responsibility. | 2026-12-21 |
| [deepet/faket (GitLab)](https://gitlab.com/deepet/faket) | NONE | Confirmed: no licence file in the repo root and no licence statement in readme.md. Default copyright applies. | 2026-12-21 |
| [mastcu/SerialEM](https://github.com/mastcu/SerialEM) | MIT | Copyright.txt: the SerialEM program and its source are MIT. The SerialEMCCD plugin is GPL-2.0, and the microscope and camera plugins are not open source. | 2026-12-21 |
| [mgflast/Ais](https://github.com/mgflast/Ais) | GPL-3.0 | Licence file is at Ais/LICENSE.txt, not the repo root (its header names 'Pom', the author's other project). | 2026-12-21 |
| [mgflast/easymode](https://github.com/mgflast/easymode) | GPL-3.0-or-later | LICENSE.txt is GPL v3 behind a custom preamble; pyproject declares GPL-3.0-or-later. | 2026-12-21 |
| [ml-struct-bio/CryoBench](https://github.com/ml-struct-bio/CryoBench) | NONE | Confirmed: no licence anywhere in the repo or README. Default copyright applies. | 2026-12-21 |
| [teamtomo/membrain-seg](https://github.com/teamtomo/membrain-seg) | BSD-3-Clause | LICENSE is standard BSD 3-Clause text with a 'BSD License' heading. | 2026-12-21 |
| [timothygrant80/cisTEM](https://github.com/timothygrant80/cisTEM) | LicenseRef-Janelia-1.2 | COPYING: Janelia Research Campus Software License 1.2, BSD-3-style permissive terms (HHMI). | 2026-12-21 |
| [topf-lab/tempy-reff (GitLab)](https://gitlab.com/topf-lab/tempy-reff) | LicenseRef-TEMPy-ReFF-Academic | LICENCE.md: custom licence, (c) Leibniz Institute of Virology. Free for academic and not-for-profit research and teaching; commercial use needs a separate paid licence from the authors. Third-party licences are in licences/. | 2026-12-21 |
| [turonova/novaCTF](https://github.com/turonova/novaCTF) | GPL-3.0 | No LICENSE file; the README states GPL v3. | 2026-12-21 |
| [warpem/relay-mcp](https://github.com/warpem/relay-mcp) | NONE | No licence file; README and plugin.json do not state a licence. | 2026-12-21 |

## People

### Cryo-ET

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [Alister Burt (@alisterburt)](https://github.com/alisterburt) |  | teamtomo, napari tools, Dynamo to Warp/RELION/M | [Cryo-ET pipeline in RELION-5](https://doi.org/10.1002/2211-5463.13873) (FEBS Open Bio 2024) |
| [Dustin Morado (@DustinMorado)](https://github.com/DustinMorado) | Science for Life Laboratory (SciLifeLab) | subTOM, EPU AFIS optics groups | [Tomoauto protocol](https://doi.org/10.3791/53608-v) (J Vis Exp 2016)<br>[Using RELION within Scipion](https://doi.org/10.1101/2020.12.06.399808) (bioRxiv 2020, preprint) |
| [Herman Fung (@hermankhfung)](https://github.com/hermankhfung) |  | 3DCT correlative light and electron microscopy | [Genetically encoded multimeric (GEM) tags](https://doi.org/10.1038/s41592-023-02053-0) (Nat Methods 2023) |
| [Marten Chaillet (@McHaillet)](https://github.com/McHaillet) | Delft University of Technology | Tilt-series alignment, micrograph simulation | [pytom-match-pick](https://doi.org/10.1016/j.yjsbx.2025.100125) (J Struct Biol X 2025)<br>[Extensive angular sampling for template matching](https://doi.org/10.3390/ijms241713375) (Int J Mol Sci 2023) |
| [Mart So-Last (@mgflast)](https://github.com/mgflast) | MRC LMB | easymode, Ais, Pom | [Ais](https://doi.org/10.7554/eLife.98552) (eLife 2024)<br>[easymode](https://doi.org/10.64898/2026.05.19.726344) (bioRxiv 2026, preprint) |
| [Ricardo Righetto (@rdrighetto)](https://github.com/rdrighetto) |  | EM image processing and HPC | [Single-particle cryo-EM of disordered 2D crystals](https://doi.org/10.1038/s41467-019-09661-5) (Nat Commun 2019) |
| [Pranav NM Shah (@shahpnmlab)](https://github.com/shahpnmlab) |  | tomocpt, tomcat, IMOD / Warp wrappers |  |
| [Beata Turoňová (@turonova)](https://github.com/turonova) |  | novaCTF, novaSTA, cryoTIGER, ARCTiC | [NovaCTF](https://doi.org/10.1016/j.jsb.2017.07.007) (J Struct Biol 2017)<br>[Benchmarking tomographic acquisition schemes](https://doi.org/10.1038/s41467-020-14535-2) (Nat Commun 2020) |

### Data collection

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [Matti (@attamatti)](https://github.com/attamatti) | University of Leeds | EPU analysis, orientation equalisation |  |
| [Fabian Eisenstein (@eisfabian)](https://github.com/eisfabian) |  | PACEtomo, SPACEtomo (SerialEM) | [PACEtomo](https://doi.org/10.1038/s41592-022-01690-1) (Nat Methods 2022)<br>[SPACEtomo](https://doi.org/10.1038/s41592-024-02373-9) (Nat Methods 2024) |
| [Martin Schorb (@martinschorb)](https://github.com/martinschorb) |  | SerialEM automation, HPC access (EMBL) | [Software tools for automated TEM](https://doi.org/10.1038/s41592-019-0396-9) (Nat Methods 2019) |
| [Max Wilkinson (@maxewilkinson)](https://github.com/maxewilkinson) |  | EPU plotting, cryo-EM helper scripts | [Phage-triggered reverse transcription (DRT2)](https://doi.org/10.1126/science.adq3977) (Science 2024) |
| [@xuchen66](https://github.com/xuchen66) |  | SerialEM scripts and docs |  |

### Hardware

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [John Rubinstein (@johnrubinstein)](https://github.com/johnrubinstein) | The Hospital for Sick Children / University of Toronto | Home-built grid freezing devices and controllers | [cryoSPARC](https://doi.org/10.1038/nmeth.4169) (Nat Methods 2017)<br>[Shake-it-off specimen preparation](https://doi.org/10.1107/S2059798319014372) (Acta Cryst D 2019) |

### Machine learning

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [Alex J. Noble (@alexjnoble)](https://github.com/alexjnoble) |  | VirtualIce synthetic micrographs, Topaz 2.5D | [Sample and grid characterization by tomography](https://doi.org/10.7554/eLife.34257) (eLife 2018)<br>[Particle adsorption to the air–water interface](https://doi.org/10.1038/s41592-018-0139-3) (Nat Methods 2018)<br>[VirtualIce](https://doi.org/10.1101/2024.09.28.615520) (bioRxiv 2024, preprint) |
| [Tristan Bepler (@tbepler)](https://github.com/tbepler) | MIT | Topaz picking and denoising; leads SMLC at NYSBC | [Topaz particle picking](https://doi.org/10.1038/s41592-019-0575-8) (Nat Methods 2019)<br>[Topaz-Denoise](https://doi.org/10.1038/s41467-020-18952-1) (Nat Commun 2020) |

### Simulation

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [David-Landers (@DavidLanders95)](https://github.com/DavidLanders95) |  | TEM optics modelling in JAX | [TEMGYM Advanced](https://doi.org/10.1016/j.ultramic.2023.113738) (Ultramicroscopy 2023) |

### Single particle

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [Daniel Asarnow (@asarnow)](https://github.com/asarnow) | University of Washington | pyem: conversion between cryoSPARC, RELION and others | [UCSF pyem](https://doi.org/10.5281/zenodo.3576630) (Zenodo 2019, software DOI) |
| [Grigory Sharov (@azazellochg)](https://github.com/azazellochg) | MRC LMB | 3DEM conventions, MDCatch, RELION / SerialEM / EPU scripts | [Using RELION within Scipion](https://doi.org/10.1101/2020.12.06.399808) (bioRxiv 2020, preprint) |
| [Björn Forsberg (@bforsbe)](https://github.com/bforsbe) |  | OccuPy: occupancy estimation and map modification | [OccuPy local filter](https://doi.org/10.1038/s41467-023-41478-1) (Nat Commun 2023)<br>[RELION-2 GPU acceleration](https://doi.org/10.7554/eLife.18722) (eLife 2016) |
| [biochem_fan (@biochem-fan)](https://github.com/biochem-fan) |  | RELION developer; also serial crystallography tools | [Single-particle cryo-EM at atomic resolution](https://doi.org/10.1038/s41586-020-2829-0) (Nature 2020)<br>[Multi-body refinement in RELION](https://doi.org/10.7554/eLife.36861) (eLife 2018)<br>[RELION-3](https://doi.org/10.7554/eLife.42166) (eLife 2018) |
| [Sjors Scheres (@scheres)](https://github.com/scheres) | MRC Laboratory of Molecular Biology | RELION, ModelAngelo, DynaMight (via 3dem) | [RELION](https://doi.org/10.1016/j.jsb.2012.09.006) (J Struct Biol 2012)<br>[RELION-3](https://doi.org/10.7554/eLife.42166) (eLife 2018)<br>[ModelAngelo](https://doi.org/10.1038/s41586-024-07215-4) (Nature 2024) |

### Single particle / Cryo-ET

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [Dimitry Tegunov (@dtegunov)](https://github.com/dtegunov) |  | Warp / M (via warpem) | [Warp](https://doi.org/10.1038/s41592-019-0580-y) (Nat Methods 2019)<br>[M](https://doi.org/10.1038/s41592-020-01054-7) (Nat Methods 2021) |

### Workflows / facilities

| Person | Affiliation | Known for | Key papers |
|---|---|---|---|
| [Jose Miguel de la Rosa Trevin (@delarosatrevin)](https://github.com/delarosatrevin) | St Jude Children's Research Hospital | Scipion, EMhub | [Scipion](https://doi.org/10.1016/j.jsb.2016.04.010) (J Struct Biol 2016)<br>[Xmipp 3.0](https://doi.org/10.1016/j.jsb.2013.09.015) (J Struct Biol 2013) |
| [Michael A. Cianfrocco (@mcianfrocco)](https://github.com/mcianfrocco) | University of Michigan | Cloud processing, automated preprocessing (cianfrocco-lab) | [Cryo-EM processing in the cloud](https://doi.org/10.7554/eLife.06664) (eLife 2015)<br>[User-free preprocessing routines](https://doi.org/10.1016/j.str.2020.03.008) (Structure 2020) |

## Organizations

| Organization | Repos | Focus |
|---|---|---|
| [3dem](https://github.com/3dem) | 21 | RELION and MRC LMB projects |
| [ccpem](https://github.com/ccpem) | 7 | CCP-EM on GitHub: mrcfile, affinity-vae, empiarreader |
| [ccpem (GitLab)](https://gitlab.com/groups/ccpem) | 33 | CCP-EM main development: pipeliner, EMDA, cryoEF |
| [cianfrocco-lab](https://github.com/cianfrocco-lab) | 11 | Cloud and automated processing |
| [copick](https://github.com/copick) | 21 | Collaborative cryo-ET annotation |
| [cryoem-uoft](https://github.com/cryoem-uoft) | 5 | cryoSPARC tools |
| [cryoTUD](https://github.com/cryoTUD) | 13 | Jakobi lab (TU Delft): LocScale |
| [directelectron](https://github.com/directelectron) | 12 | Detector APIs and tools |
| [I2PC](https://github.com/I2PC) | 47 | Xmipp |
| [IsoNet-cryoET](https://github.com/IsoNet-cryoET) | 4 | IsoNet, spIsoNet |
| [leedsEM](https://github.com/leedsEM) | 1 | Leeds EM facility |
| [ml-struct-bio](https://github.com/ml-struct-bio) | 14 | cryoDRGN and related (Zhong lab) |
| [MPI-Dortmund](https://github.com/MPI-Dortmund) | 23 | crYOLO, TomoTwin |
| [scipion-em](https://github.com/scipion-em) | 136 | Scipion and its plugins |
| [SMLC-NYSBC](https://github.com/SMLC-NYSBC) | 8 | Simons Machine Learning Center: TARDIS, Ptolemy |
| [StochasticAnalytics](https://github.com/StochasticAnalytics) | 13 | emClarity, cisTEMx |
| [teamtomo](https://github.com/teamtomo) | 60 | Modular Python tools for cryo-EM and cryo-ET |
| [topf-lab (GitLab)](https://gitlab.com/groups/topf-lab) | 15 | Topf lab: TEMPy-REFF, ChemEM |
| [warpem](https://github.com/warpem) | 12 | Warp / M |
| [wright-cemrc-projects](https://github.com/wright-cemrc-projects) | 10 | UW-Madison CEMRC: montage tomography, CLEM |
