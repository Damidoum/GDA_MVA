wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O miniconda.sh
bash miniconda.sh -b -p $HOME/work/miniconda
source $HOME/work/miniconda/bin/activate
conda init bash

git clone https://github.com/Damidoum/dMaSIF.git
cd $HOME/work/dMaSIF

conda create -n dmasif
conda activate dmasif

./setup.sh
