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

## Why Releases, not git commits

Git/GitHub limit repo files to 100 MB each and recommend repos under a few GB; Actions artifacts are capped by a small storage quota. Release assets allow 2 GB per file with no total size cap, so this is the practical home for 28 GB.

## How it works

- Workflow: [.github/workflows/pull-drive.yml](.github/workflows/pull-drive.yml) (manual `workflow_dispatch`)
- Script: [scripts/pull_drive.py](scripts/pull_drive.py)

Steps:
1. Installs rclone and writes the config from the `RCLONE_CONF` secret.
2. Lists every file in the Drive folder and groups them into batches (default max 6 GB each) because runners only have limited disk.
3. For each batch: `rclone copy` → uncompressed `tar` → split into 1900 MB parts → upload to the release tagged `drive-data` → delete local runner files.
4. A `batch-NNNN.txt` manifest (list of files in the batch) is uploaded last as a completion marker. **Re-running the workflow skips finished batches**, so it resumes after failures or the 6-hour job limit.

Assets per batch: `batch-0001.tar.part000`, `batch-0001.tar.part001`, …, `batch-0001.txt`.

## Setup

1. Repo → Settings → Secrets and variables → Actions → New secret named **`RCLONE_CONF`** containing the full contents of your `rclone.conf` (the Google Drive remote must have a valid token; use a remote with `scope = drive.readonly` or full drive).
2. Actions → "Pull Google Drive folder" → Run workflow. Inputs:
   - `remote`: remote name (blank = first remote in the config)
   - `path`: folder path inside the remote (default is the folder above)
   - `batch_gb`: batch size in GB (default 6)

## Restoring the data

Download all assets of a batch from the `drive-data` release, then:

```bash
cat batch-0001.tar.part* | tar -xf -
```

Do this for each batch; the folder structure is preserved relative to `MaktabJibreel`.

## Notes

- Release assets in a public repo are publicly downloadable. Make the repo private if the data is sensitive.
- A release holds at most 1000 assets; at ~1.9 GB per part, 28.65 GB needs roughly 15–40 assets, well within limits.
- Google Drive may rate-limit downloads (daily quota); just re-run to continue.
- Files marked by Drive as malware/abuse are fetched using `--drive-acknowledge-abuse`.
