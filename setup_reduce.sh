cd /home/onyxia/work

git clone --quiet https://github.com/rlabduke/reduce

# Install CMake
conda install cmake -y

cd reduce

# CRITICAL CLEANUP: Remove corrupted files from previous attempts
echo "Cleaning previous build files..."a
rm -rf CMakeCache.txt CMakeFiles

cmake .
make

# Try sudo install, fallback to normal install if sudo is not available/needed
sudo make install || make install