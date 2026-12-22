export PYTHONPATH=/dev/shm/take1/gl:$HOME/.config/chirp/compose/chirpers17/vis-lab OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=1 MESA_SHADER_CACHE_DIR=/dev/shm/take1/cache PYTHONDONTWRITEBYTECODE=1
export LD_LIBRARY_PATH="$(dirname "$(ls /nix/store/*libglvnd*/lib/libEGL.so|tail -1)"):$(dirname "$(ls /nix/store/*gcc-*/lib/libstdc++.so.6|tail -1)")"
export LAB_CPUS=15 GALLIUM_THREAD=0 mesa_glthread=false
