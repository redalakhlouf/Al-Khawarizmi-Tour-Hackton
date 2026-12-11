# Al-Khawarizmi Tour 2026 Hackathon (HaT @ AKT26): HPC and AI

Five weekly challenges in high-performance computing and AI, from data science on air-quality data to Julia and CUDA GPU kernels and benchmarks on a cloud HPC cluster.

- **Team 1212 "ABATERA":** Reda Lakhlouf (team lead), Tarik Ouabrk, Imad Boutbaoucht
- **Outcome:** pre-selected among the **top 41 of 236 registered teams** (the final Demo Day kept 20)
- **Stack:** Python (pandas, scikit-learn), Julia, CUDA C, Slurm, AutoHPC cloud cluster (NVIDIA GB10)

## Weekly challenges

| Week | Challenge | Work |
|------|-----------|------|
| 1 | **Air-Quality Data Challenge:** audit, repair and impute merged Beijing air-quality data (12 stations), then measure the impact on a leak-free PM2.5 model | [week-1](week-1-data-preprocessing/) |
| 2 | **AI methods:** model leaderboard, tuning, alert threshold, clustering and neural networks on the cleaned data | [week-2](week-2-ai-methods/) |
| 3 | **Cholesky Speed Run (Julia):** tiled Cholesky factorization, tile-size sweep, FP32 vs FP64 | [week-3](week-3-cholesky-julia/) |
| 4 | **CUDA from Zero to Hero:** axpy, dot, ger, gemm kernels | [week-4](week-4-cuda-gpu-dev/) and [repo](https://github.com/redalakhlouf/akt26_gpu_dev) |
| 5 | **Green Speed Run:** tile Cholesky on the AutoHPC cluster, FP32 and FP64, N = 1000 to 7000 | [week-5](week-5-autohpc-green-speed-run/) |

## Highlights
- **Week 1:** on the untouched test year, RMSE went from 37.10 (naive merge) to 36.92 (cleaned) to 36.62 (cleaned plus imputation). Includes a parallel per-station cleaning bonus, checked against the serial result.
- **Week 5 (baseline run, tile 1024):** up to **1909 Gflop/s in FP32** and **83 Gflop/s in FP64** at N = 7000, about 74% of NVIDIA cuSOLVER in both precisions.

![Cholesky performance](week-5-autohpc-green-speed-run/my-work/cholesky_perf_team1212.png)

## Where things live
- Weeks 1-2: notebooks in this repo.
- Weeks 3 and 5: run on the AutoHPC cloud cluster with Slurm; the final outputs and job scripts stay on the cluster, with local copies in each `my-work/`.
- Week 4: separate repo, built together with Tarik ([his repo](https://github.com/tarikouabrk1/akt26_gpu_dev)), starting from the organizers' template by Ahmad Abdelfattah.

Organizers' lectures and raw datasets are not included.
