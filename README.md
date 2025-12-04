# GDA_MVA Project Setup Guide

This document outlines the required steps to set up the environment and run the code.

## Prerequisites

Environment: Set up a Datalab VS Code environment configured with Python and GPU support.

## Installation Steps

1 - Go on Onyxia ssp, create a new vscode-python-gpu environment
2 - Before creating the environment, change the "persistent storage" setting to at least 20GB
3 - Create environment and open it
4 - Open Bash terminal in create env, copy paste into it the first part of ’setup_onyxia_gda.sh’ until ’exit’ (include it).
It will setup up miniconda and kill the terminal to apply changes.
5 - Open a new Bash terminal in the same environment, copy paste the second part of ’setup_onyxia_gda.sh’.
It will create and activate the conda environment ’dmasif’ and install all dependencies.
6 - now you should be able to run ’dmasif.ipynb’

**Remark**: miniconda is installed in the persistent storage ’/home/onyxia/work’ so normally you have to do the process only once per environment creation. 

