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

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
