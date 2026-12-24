# General Protein Surface Embeddings for Functionality Prediction

Master's project - Geometric Data Analysis, MVA.

Authors: Alexandre Ducorroy, Damien Rouchouse and Jules Royer.

## Project overview

This project investigates geometric deep learning methods for learning protein surface representations and their applications to protein functionality prediction and molecular docking. The study is organized around three main topics:

1. **MaSIF**: Geometric deep learning on molecular surfaces for learning protein interaction fingerprints. Reference: *Gainza et al. (2020). Deciphering interaction fingerprints from protein molecular surfaces using geometric deep learning. Nature Methods, 17, 184–192.*

2. **dMaSIF**: Differentiable molecular surface representations and end-to-end geometric deep learning directly from atomic coordinates. Reference: *Sverrisson et al. (2021). Fast End-to-End Learning on Protein Surfaces. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR).*

3. **Physics-informed docking**: Integration of physical considerations into deep learning methods for rigid-body protein docking. Reference: *Sverrisson, F. and Feydy, J. (2022). Physics-Informed Deep Neural Network for Rigid-Body Protein Docking.*

## Repository structure

| Path | Description |
|---|---|
| `report/` | Scientific report, LaTeX source and figures |
| `1_masif_explanation/` | MaSIF analysis notebooks and Python utilities |
| `2_dmasif_explanation/` | dMaSIF analysis notebooks and Python utilities |
| `3_physics_informed_docking/` | Physics-informed docking analysis notebooks and Python utilities |
| `setup_reduce.sh` | Reduce installation script for Onyxia |
| `setup_onyxia_gda.sh` | Original computational environment setup script |

## Computational environment

The experiments were originally developed in an Onyxia Datalab VS Code GPU workspace.

### Onyxia setup

1. Create a workspace using the `vscode-python-gpu` template.
2. Allocate at least 20 GB of persistent storage.
3. Launch the workspace.
4. Open a Bash terminal and execute the first section of
   `setup_onyxia_gda.sh`, up to the `exit` command.
   This installs Miniconda and closes the terminal to apply changes.
5. Open a new terminal and execute the remaining section to:
   - Create the `dmasif` Conda environment.
   - Activate the environment.
   - Install all required dependencies.
6. Explore and execute the notebooks in `2_dmasif_explanation/`.

**Note:** Miniconda is installed in `/home/onyxia/work`.
Since this directory is persistent, the Miniconda installation
normally needs to be performed only once per environment template.

### Molecular preprocessing

The `setup_reduce.sh` script provides the original installation procedure for Reduce in the Onyxia environment.

These setup scripts are environment-specific and may require adaptation for local execution.

## Original implementations

The original implementations associated with the reviewed publications are available in their respective repositories:

- [MaSIF — Official repository](https://github.com/LPDI-EPFL/masif)
- [dMaSIF — Official repository](https://github.com/FreyrS/dMaSIF)