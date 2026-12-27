# Maktaba Jibreel – Full Archive (`MaktabJibreel`)

This repository archives the complete **MaktabJibreel** collection directly from Google Drive onto GitHub using **GitHub Actions**, **rclone**, and **Git LFS**. All transfers run exclusively inside GitHub Actions runners—nothing is downloaded to or uploaded from a local PC.

## Source Overview

| Property | Value |
|---|---|
| Google Drive Path | `My Drive / maktaba_jibreel_pdfs / rendered_pages / MaktabJibreel` |
| Repository Target Directory | [`data/`](data/) |
| Total Files | 17,706 files |
| Subfolders | 600 subfolders (18,306 total items) |
| Total Size | 28,652,265,316 bytes (28.65 GB / 26.68 GiB) |
| Drive Storage Quota Used | 28,579,111,135 bytes (28.58 GB) |
| Largest Single File | `387.55 MiB` (`Index/_6ne.fdt`) |
| Files > 2 GiB | 0 |
| Files > 100 MB | 26 files (3.78 GB) |
| Files > 50 MB | 99 files (8.85 GB) |
| Files > 10 MB | 476 files (16.70 GB) |

## Directory Structure (`data/`)

The folder hierarchy from Google Drive is preserved under `data/`:

| Folder | Files | Size (MiB) |
|---|---:|---:|
| `Maktaba Jibreel and Maktaba Shamila backup android/` | 6,509 | 17,370.11 |
| `Books/` | 5,197 | 5,159.39 |
| `Index/` | 19 | 1,168.54 |
| `python Working/` | 266 | 798.58 |
| `Firefox Portable for Maktab Software/` | 478 | 480.91 |
| `(root files)` | 99 | 405.34 |
| `0mobile Data/` | 428 | 242.75 |
| `0All PDF Ref/` | 14 | 242.06 |
| `firefox/` | 341 | 230.84 |
| `0All PDF Select/` | 29 | 220.73 |
| `0Fatawa And Fiqh/` | 22 | 137.22 |
| `0Lughat/` | 15 | 106.23 |
| `0Deoband/` | 29 | 105.00 |
| `0All online/` | 12 | 103.47 |
| `Thumbnails/` | 3,659 | 97.03 |
| `0All PDF/` | 12 | 95.86 |
| `0Fatawa And Fiqh pdf python/` | 190 | 93.24 |
| `0Hadith All/` | 13 | 54.73 |
| `0Fatawa And Fiqh PDF/` | 11 | 39.97 |
| `0backup/` | 17 | 32.34 |
| `0Maktab new/` | 13 | 26.39 |
| `0Khutbat/` | 14 | 16.27 |
| `0khutbat pdf/` | 12 | 13.68 |
| `0deoband html/` | 13 | 12.78 |
| `0scholar/` | 13 | 11.84 |
| `0Lughat Arabic/` | 28 | 11.52 |
| `Jameel Noori Nastaleeq Regular/` | 2 | 10.29 |
| `PDF/` | 127 | 8.67 |
| `0Lughat2/` | 13 | 7.65 |
| `0Bukhari_Eng/` | 13 | 6.26 |
| `0Quran/` | 23 | 5.31 |
| `Stage/` | 1 | 3.17 |
| `0Quran With urdu/` | 13 | 3.16 |
| `0personal 2/` | 25 | 1.71 |
| `0Ahadith/` | 14 | 0.78 |
| `0Jtr media house/` | 13 | 0.72 |
| `0personal/` | 8 | 0.39 |
| `Temp/` | 1 | 0.01 |

## File Type Breakdown

### By Google Drive Classification

- **Binary / Octet Stream:** 11,958 files (20.96 GB)
- **JPEG Images:** 3,673 files (106.28 MB)
- **PDF Documents:** 630 files (6.37 GB)
- **Executable Files:** 404 files (687.25 MB)
- **HTML Files:** 240 files (15.84 MB)
- **PNG Images:** 232 files (1.29 MB)
- **JavaScript Files:** 160 files (20.12 MB)
- **Python Source Files:** 96 files (214.94 KB)
- **Plain Text Files:** 70 files (39.85 MB)
- **XML Files:** 44 files (7.42 MB)

### Top Extensions by Size

| Extension | Files | Total Size (MiB) |
|---|---:|---:|
| `.pdf` | 630 | 6,070.87 |
| `.mbok` | 279 | 5,935.26 |
| `.mjbz` | 5,181 | 5,188.01 |
| `.mjbx` | 5,197 | 5,162.55 |
| `.am` | 57 | 1,707.18 |
| `.fdt` | 2 | 611.22 |
| `.dll` | 268 | 465.70 |
| `.db` | 21 | 451.75 |
| `.tvf` | 1 | 299.94 |
| `.ja` | 8 | 188.12 |
| `.exe` | 131 | 187.16 |
| `.frq` | 1 | 148.20 |
| `.csv` | 25 | 128.76 |
| `.7z` | 1 | 105.24 |
| `.jpg` | 3,673 | 101.36 |
| `.apk` | 5 | 86.19 |
| `.json` | 27 | 69.66 |
| `.pkg` | 5 | 40.62 |
| `.prx` | 1 | 39.61 |
| `.txt` | 70 | 38.00 |
| `.sqlite` | 28 | 35.89 |
| `(no ext)` | 98 | 32.44 |

## Storage Architecture: Git LFS

All archived files under `data/` are tracked with **Git LFS** (`data/** filter=lfs diff=lfs merge=lfs -text` in [`.gitattributes`](.gitattributes)).

- **Why Git LFS:** 26 files exceed GitHub's 100 MB standard Git file limit (up to 387.55 MiB), and storing ~28.65 GB in standard Git packfiles degrades clone/push performance. Git LFS keeps Git commits tiny (pointer files only) and enables cloning metadata without downloading all 26.68 GiB.
- **File size compatibility:** Every file in the archive is under 388 MiB, well below GitHub LFS's 2 GiB per-file limit on the free plan.
- **GitHub LFS Quota Note:** GitHub Free accounts include **10 GiB of Git LFS storage** and **10 GiB/month of LFS bandwidth**. Because the full dataset is ~26.68 GiB, uploading the entire collection requires purchasing Git LFS Data Packs (**Settings → Billing → Git LFS Data**) once the 10 GiB free tier is reached.

## Repository Layout

- [`.github/workflows/pull-drive.yml`](.github/workflows/pull-drive.yml) — Manual `workflow_dispatch` GitHub Actions workflow that installs `rclone`, configures Git LFS, and runs the batch transfer script.
- [`scripts/pull_drive.py`](scripts/pull_drive.py) — Python orchestrator that lists Drive files, skips already-committed paths, groups remaining files into batches, copies each batch with `rclone`, commits & pushes to `main` via Git LFS, and prunes runner disk space between batches.
- [`.gitattributes`](.gitattributes) — Configures Git LFS tracking for `data/**`.
- [`README.md`](README.md) — Documentation and repository metadata.

## How the Sync Workflow Works

1. Checks out the repository with `lfs: false` and `fetch-depth: 1` so existing LFS objects are not downloaded onto the runner.
2. Frees unused pre-installed tools (`/usr/share/dotnet`, Android SDK, GHC, CodeQL) to maximize runner disk space.
3. Enables Git LFS (`git lfs install --local`) and installs `rclone`.
4. Loads the `rclone` configuration from the `RCLONE_CONF` repository secret.
5. Lists all files in the Drive folder (`rclone lsjson ... -R --files-only --fast-list`) and excludes any file already committed in `git ls-files data`.
6. Splits remaining files into batches (default **2 GiB** per batch) so runner disk usage stays small and each LFS push remains reliable.
7. For each batch:
   - Downloads the batch using `rclone copy --files-from-raw` with `--drive-acknowledge-abuse`.
   - Stages, commits, and pushes the batch to `main` (uploading objects to Git LFS).
   - Removes downloaded files, restores lightweight LFS pointer files (`GIT_LFS_SKIP_SMUDGE=1`), and clears `.git/lfs/objects` and `.git/lfs/tmp` so disk space does not accumulate across batches.
8. **Resumable:** If a run hits GitHub's 6-hour job timeout, Google Drive rate limits, or LFS quota limits, re-running the workflow automatically skips all files already committed in `data/` and continues from the next remaining file.

## Running the Workflow

1. Ensure the repository secret **`RCLONE_CONF`** is configured under **Settings → Secrets and variables → Actions** with a valid `rclone.conf`.
2. Open **Actions → Pull Google Drive folder → Run workflow**.
3. Optional inputs:
   - `remote`: `rclone` remote name (leave blank to use the first remote in `rclone.conf`).
   - `path`: Source folder path inside the remote (default: `maktaba_jibreel_pdfs/rendered_pages/MaktabJibreel`).
   - `batch_gb`: Maximum GiB per commit/push batch (default: `2`).

## Cloning & Selective Download

Because the repository is large, you can clone pointer files first without downloading 26.68 GiB:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/yasinULLAH/MaktabaJibreelFullAndComplete.git
cd MaktabaJibreelFullAndComplete
```

Then fetch only the folders or files you need:

```bash
git lfs pull --include="data/Books/*"
git lfs pull --include="data/Index/*"
```

To download everything (requires `git-lfs` installed and sufficient disk space):

```bash
git clone https://github.com/yasinULLAH/MaktabaJibreelFullAndComplete.git
```

---

## 🤲 Dua for Acceptance | دعائے قبولیت

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbana taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**

**Urdu:** اے اللہ! ہماری اس محنت اور خدمت کو ہم سے قبول فرما، بے شک تو خوب سننے والا اور خوب جاننے والا ہے۔ یا اللہ! اس پروجیکٹ کو ہمارے لیے ذخیرۂ آخرت بنا اور ہماری اس کاوش کو قبولِ عام و تام سے نواز۔ آمین ثم آمین یا رب العالمین۔

**Dua:** *Allāhumma taqabbal minnā hādhihi al-khidmah, wa-j'alhā dhukhran lanā wa 'ilman nāfi'an wa ṣadaqatan jāriyatan, bi-qabūlin 'āmm tāmm, innaka anta as-Samī'u al-'Alīm. Āmīn.*

> *"Our Lord, accept this from us. Indeed, You are the Hearing, the Knowing."* — **Surah Al-Baqarah 2:127**
