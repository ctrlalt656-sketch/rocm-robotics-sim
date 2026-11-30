# ROCm-Robotics-Sim: Massively Parallel Drone Physics & RL Simulator

GPU-Accelerated Parallel Rigid-Body Physics & Quadrotor Reinforcement Learning Engine on AMD ROCm

## Architecture Overview
Runs 10,000+ parallel rigid-body physics environments simultaneously in GPU memory with zero CPU copy overhead.

## AMD ROCm Hardware Integration
Engineered specifically to maximize compute throughput on AMD Instinct (MI210, MI250, MI300X) and Radeon GPUs utilizing PyTorch HIP:
- Native FP16 / BF16 mixed-precision pipeline
- Optimized memory transfer bypassing CPU host overhead
- Containerized deployment ready for ROCm 6.x

## Quick Start
```bash
git clone https://github.com/ctrlalt656-sketch/rocm-robotics-sim.git
cd rocm-robotics-sim
pip install -r requirements.txt
python benchmark.py
```

## Docker Execution
```bash
docker build -t rocm-robotics-sim .
docker run --device=/dev/kfd --device=/dev/dri --security-opt seccomp=unconfined rocm-robotics-sim
```

## License
MIT License. Maintained by ctrlalt656-sketch.
