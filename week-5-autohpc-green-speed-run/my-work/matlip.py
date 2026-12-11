import sys, csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open(sys.argv[1])))
P32, P64 = float(sys.argv[2]), float(sys.argv[3])

fig, ax = plt.subplots(figsize=(11, 6))
for prec, c in (("Float32", "tab:blue"), ("Float64", "tab:red")):
    d = sorted([(int(r["N"]), float(r["gflops"])) for r in rows if r["precision"] == prec])
    if not d:
        continue
    xs = [a for a, b in d]; ys = [b for a, b in d]
    ax.plot(xs, ys, "o-", color=c, label=f"{prec} tile Cholesky")
    for x, y in d:
        ax.annotate(f"{y:.0f}", (x, y), textcoords="offset points", xytext=(0, 7),
                    ha="center", fontsize=8, color=c)
    ax.axhline(max(ys), ls=":", color=c,
               label=f"{prec} sustained peak (best run): {max(ys):.1f} Gflop/s")
ax.axhline(P32, ls="--", color="tab:blue", alpha=.6, label=f"FP32 theoretical peak: {P32:.0f} Gflop/s")
ax.axhline(P64, ls="--", color="tab:red", alpha=.6, label=f"FP64 theoretical peak: {P64:.0f} Gflop/s (estimate)")
ax.set_xlabel("Matrix size N"); ax.set_ylabel("Performance (Gflop/s)")
ax.set_xticks(range(1000, 7001, 500)); ax.set_yscale("log"); ax.grid(alpha=.3, which="both")
ax.set_title("Tile Cholesky (Julia, CUDA) on NVIDIA GB10 - team 1212 - FP32 vs FP64")
ax.legend(fontsize=8, loc="lower right")
plt.savefig("cholesky_perf_team1212.png", dpi=200, bbox_inches="tight")
print("saved cholesky_perf_team1212.png")