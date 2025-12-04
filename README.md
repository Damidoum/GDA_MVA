
# GDA_MVA — Project Setup Guide

This guide explains how to set up the environment and run the project in an Onyxia Datalab VS Code GPU workspace.

---

**1. Create a VS Code GPU environment**
Start a new Onyxia SSP environment using the *vscode-python-gpu* template.

**2. Increase persistent storage**
Before launching, set *Persistent Storage* to **20 GB or more**.

**3. Launch the environment**
Open your newly created VS Code GPU workspace.

**4. Run the first part of `setup_onyxia_gda.sh`**
Open a Bash terminal and paste the first section of the script (up to `exit`).
This installs Miniconda and closes the terminal to apply changes.

**5. Run the second part of the script**
Open a new terminal and paste the rest of `setup_onyxia_gda.sh`.
This will:

* create the `dmasif` conda environment
* activate it
* install all dependencies

**6. Run the notebook**
You should now be able to execute:

```
dmasif.ipynb
```

---

**Note**
Miniconda is installed in: `/home/onyxia/work`. Because this directory is persistent, the Miniconda setup step normally needs to be done only once per environment template.
