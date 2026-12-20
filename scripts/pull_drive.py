import json, os, subprocess, sys, shutil

TAG = "drive-data"
PART = "1900M"
remote = os.environ.get("REMOTE", "").strip()
if not remote:
    remote = subprocess.check_output(["rclone", "listremotes"], text=True).split()[0].rstrip(":")
path = os.environ.get("DRIVE_PATH", "").strip().strip("/")
limit = int(float(os.environ.get("BATCH_GB", "6")) * 1024**3)
src = f"{remote}:{path}"
repo = os.environ["GITHUB_REPOSITORY"]


def run(cmd, **kw):
    print("+", cmd if isinstance(cmd, str) else " ".join(cmd), flush=True)
    return subprocess.run(cmd, check=True, **kw)


out = subprocess.check_output(["rclone", "lsjson", src, "-R", "--files-only", "--fast-list", "--no-mimetype", "--no-modtime"], text=True)
files = sorted(json.loads(out), key=lambda f: f["Path"])
print(f"{len(files)} files, {sum(f['Size'] for f in files)/1024**3:.2f} GiB", flush=True)

batches, cur, size = [], [], 0
for f in files:
    s = max(f["Size"], 0)
    if cur and size + s > limit:
        batches.append(cur)
        cur, size = [], 0
    cur.append(f["Path"])
    size += s
if cur:
    batches.append(cur)
print(f"{len(batches)} batches", flush=True)

subprocess.run(["gh", "release", "create", TAG, "--repo", repo, "--title", "Drive data", "--notes", "Archived Google Drive data. See README."], check=False)


def existing():
    r = subprocess.run(["gh", "release", "view", TAG, "--repo", repo, "--json", "assets"], capture_output=True, text=True, check=True)
    return {a["name"] for a in json.loads(r.stdout)["assets"]}


work = "work"
for i, paths in enumerate(batches, 1):
    name = f"batch-{i:04d}"
    manifest = f"{name}.txt"
    if manifest in existing():
        print(f"skip {name}", flush=True)
        continue
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work + "/data")
    with open(work + "/list.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(paths) + "\n")
    run(["rclone", "copy", src, work + "/data", "--files-from", work + "/list.txt", "--transfers", "8", "--checkers", "16", "--drive-acknowledge-abuse", "--retries", "5", "--low-level-retries", "20", "--stats", "60s"])
    run(f"tar -C {work}/data -cf - . | split -b {PART} -d -a 3 - {work}/{name}.tar.part", shell=True)
    shutil.rmtree(work + "/data")
    parts = sorted(p for p in os.listdir(work) if p.startswith(name + ".tar.part"))
    for p in parts:
        run(["gh", "release", "upload", TAG, f"{work}/{p}", "--repo", repo, "--clobber"])
        os.remove(f"{work}/{p}")
    with open(work + "/" + manifest, "w", encoding="utf-8") as fh:
        fh.write("\n".join(paths) + "\n")
    run(["gh", "release", "upload", TAG, f"{work}/{manifest}", "--repo", repo, "--clobber"])
    print(f"done {name}", flush=True)
