# Maktaba Jibreel – Google Drive Archive

This repo pulls a Google Drive folder **directly on GitHub Actions** (nothing is downloaded to a local PC) and stores it as GitHub Release assets.

## Source

| Item | Value |
|---|---|
| Drive path | `My Drive / maktaba_jibreel_pdfs / rendered_pages / MaktabJibreel` |
| Files | 17,706 |
| Subfolders | 600 (18,306 items total) |
| Size | 28,652,265,316 bytes (~28.65 GB); quota used ~28.58 GB |

Top file types: Binary/octet-stream 11,958 (20.96 GB), JPEG 3,673 (106.28 MB), PDF 630 (6.37 GB), Executable 404 (687.25 MB), HTML 240 (15.84 MB), PNG 232 (1.29 MB), JavaScript 160 (20.12 MB), Python 96 (214.94 KB), Text 70 (39.85 MB), XML 44 (7.42 MB).

## Storage: Git LFS

Files are committed under `data/` (same folder structure as Drive) and stored with **Git LFS** (`data/** filter=lfs` in [.gitattributes](.gitattributes)). 

> **Quota warning:** GitHub's free plan includes only 10 GiB of LFS storage (and 10 GiB/month bandwidth). The Drive folder is ~28.65 GB, so pushes will fail once the quota is hit unless you buy LFS data packs (Settings → Billing → Git LFS Data, $5 per 50 GB/month). Files over 2 GB cannot be stored in LFS on the free plan.

## How it works

- Workflow: [.github/workflows/pull-drive.yml](.github/workflows/pull-drive.yml) (manual `workflow_dispatch`)
- Script: [scripts/pull_drive.py](scripts/pull_drive.py)

1. Installs rclone and writes the config from the `RCLONE_CONF` secret.
2. Lists the Drive folder and skips files already committed under `data/`.
3. Groups the rest into batches (default 6 GB, because runner disk is limited).
4. Per batch: `rclone copy` into `data/` → `git commit` → `git push` (LFS uploads the objects) → clean the runner disk.
5. Re-running resumes where it stopped (e.g. after the 6-hour job limit).
## Setup

1. Repo → Settings → Secrets and variables → Actions → New secret named **`RCLONE_CONF`** containing the full contents of your `rclone.conf` (the Google Drive remote must have a valid token; use a remote with `scope = drive.readonly` or full drive).
2. Actions → "Pull Google Drive folder" → Run workflow. Inputs:
   - `remote`: remote name (blank = first remote in the config)
   - `path`: folder path inside the remote (default is the folder above)
   - `batch_gb`: batch size in GB (default 6)

## Restoring

```bash
git clone https://github.com/yasinULLAH/MaktabaJibreelFullAndComplete.git
```n
LFS files download automatically on clone (needs git-lfs installed). Use GIT_LFS_SKIP_SMUDGE=1 and git lfs pull --include="data/subfolder/*" to fetch selectively.

