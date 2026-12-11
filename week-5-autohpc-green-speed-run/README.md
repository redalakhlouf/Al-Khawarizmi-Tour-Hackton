# Week 5: Green Speed Run (AutoHPC cloud cluster)
Tile Cholesky (Julia) deployed on the AutoHPC cluster in FP32 and FP64, benchmarked for N = 1000 to 7000 (step 500) and compared with NVIDIA cuSOLVER.

| Precision | Best Gflop/s (N = 7000, tile 1024) | cuSOLVER | Ratio |
|-----------|-----------------------------------|----------|-------|
| FP32 | 1909 | 2568 | 74% |
| FP64 | 83 | 113 | 74% |

- Runs and Slurm jobs live on the cluster (`/home/khawarizmi/<team folder>`), as the assignment required.
- Local copies in `my-work/`: `results_baseline.csv`, `cholesky_perf_team1212.png`, `matlip.py` (plot script), `commandes_autohpc.md` (cluster command notes).
