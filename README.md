# GDA_MVA Project Setup Guide

This document outlines the required steps to set up the environment and run the code.

## Prerequisites

Environment: Set up a Datalab VS Code environment configured with Python and GPU support.

## Installation Steps

1. Install and Initialize Conda
   Download and install Miniconda, then initialize your shell:

   ```bash
   wget [https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh](https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh) -O miniconda.sh
   bash miniconda.sh -b -p $HOME/miniconda
   source $HOME/miniconda/bin/activate
   conda init bash
   ```

2. Restart Terminal
   Restart your terminal session to load the new Conda configuration.

3. Clone Repository
   Clone the project repository and change into the directory:

   ```bash
   git clone [https://github.com/Damidoum/dMaSIF.git](https://github.com/Damidoum/dMaSIF.git)
   cd dMaSIF
   ```

4. Create and Activate Conda Environment
   Create and activate a dedicated Conda environment named dmasif:

   ```bash
   conda create -n dmasif
   conda activate dmasif
   ```

5. Install Dependencies
   Run the configuration script provided in the repository to install all dependencies:

   ```bash
   ./setup.sh
   ```

6. Run the Notebook
   Launch the Jupyter notebook environment. (Note: You may need to install Jupyter if it is not handled by the setup script.)
   jupyter notebook
