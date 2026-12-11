# AutoHPC / Cholesky — Command Reference

All commands used so far, explained. Run the "cluster" commands inside your AutoHPC terminal (after `ssh` or "Connect in Browser"). Run the "local PC" commands on your own Linux machine.

## 1. Basic navigation (cluster)

```bash
pwd
```
Prints the folder you're currently in.

```bash
ls
```
Lists files in the current folder.

```bash
cd ~/team_1212
```
Moves into your team's working folder. `cd` alone (no argument) goes back to your home folder. Note: `cd ..` (with a space) goes up one folder — `cd..` without a space does not work.

```bash
mkdir -p cholesky
```
Creates a folder named `cholesky`. `-p` avoids an error if it already exists.

```bash
rmdir ~/team_1212/cholesky
```
Deletes an empty folder.

## 2. Reading files (cluster)

```bash
cat job_gpu.sh
```
Prints a whole file to the screen.

```bash
head -30 green_gpu_2097.log
```
Prints only the first 30 lines of a file.

```bash
tail -20 green_gpu_2097.log
```
Prints only the last 20 lines of a file.

```bash
wc -l results_baseline.csv
```
Counts the number of lines in a file.

## 3. Slurm (job queue) — cluster only

```bash
sinfo
```
Shows available partitions, nodes, and their state (`alloc` = busy, `idle` = free).

```bash
squeue
```
Shows jobs currently queued or running on the cluster. `squeue -u $USER` filters to only your own jobs.

```bash
sbatch job_gpu.sh
```
Submits a job script to the queue. Prints a job ID.

```bash
sbatch job_gpu.sh both
```
Same, but passes the argument `both` to the script (your script forwards it to the Julia program as `${1:-both}`, meaning "use the given argument, or 'both' if none given").

## 4. Julia (cluster)

```bash
which julia
julia --version
```
Checks whether Julia is installed and which version.

```bash
julia -e 'using Pkg; Pkg.add(["CUDA","Plots"])'
```
Installs Julia packages. `-e` runs the given code directly instead of opening a file.

```bash
julia --project=. bench_gpu.jl both
```
Runs a Julia script using the package environment defined in the current folder's `Project.toml`.

## 5. Copying and backing up files (cluster)

```bash
cp results_gpu_both.csv results_baseline.csv
```
Copies a file under a new name, so a later run that overwrites `results_gpu_both.csv` doesn't destroy your current results.

```bash
cp bench_gpu.jl bench_gpu_v2.jl
```
Same idea, to edit a copy instead of the original.

## 6. SSH key setup (cluster portal + local PC)

```bash
chmod 400 <username>-ssh-key.pem
```
Restricts a key file's permissions to "read-only by owner." SSH refuses to use a key with looser permissions.

```bash
ssh -i <username>-ssh-key.pem <username>@<login-node>
```
Connects to the cluster using a private key (`-i`) instead of a password.

## 7. Transferring files between your PC and the cluster (local PC)

```bash
scp autohpc:~/team_1212/results_baseline.csv .
```
Copies a file FROM the cluster TO your current folder on your PC. (`autohpc` here is a shortcut name defined in `~/.ssh/config`.)

```bash
scp bench_gpu_v2.jl autohpc:~/team_1212/
```
Copies a file FROM your PC TO the cluster.

## 8. Python plotting (local PC or cluster)

```bash
python3 -m venv ~/venv
source ~/venv/bin/activate
```
Creates and activates an isolated Python environment, so `pip install` doesn't require admin rights or conflict with system packages.

```bash
pip install matplotlib
```
Installs the plotting library.

```bash
python plot.py results_baseline.csv 30000 480
```
Runs the plotting script. The two numbers are the FP32 and FP64 theoretical peak values (in Gflop/s) to draw as reference lines.

## 9. Terminal sharing (general Linux knowledge, separate from the homework)

```bash
sudo apt install tmate
tmate
```
Installs and starts `tmate`, which prints a one-time SSH link you can share so someone else can join your terminal session.

```bash
sudo apt install openssh-server
sudo systemctl enable --now ssh
```
Installs and starts an SSH server on your own PC, so others (with permission) can connect to it.

```bash
sudo adduser friend
```
Creates a separate, limited user account for someone else to log in as — safer than sharing your own account.
