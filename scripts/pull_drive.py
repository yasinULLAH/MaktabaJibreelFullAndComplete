import json
import os
import shutil
import subprocess

remote = os.environ.get("REMOTE", "").strip()
if not remote:
    remote = subprocess.check_output(["rclone", "listremotes"], text=True).split()[0].rstrip(":")
path = os.environ.get("DRIVE_PATH", "").strip().strip("/")
limit = int(float(os.environ.get("BATCH_GB", "2")) * 1024**3)
src = f"{remote}:{path}"
DEST = "data"


def run(cmd, **kw):
    kw.setdefault("check", True)
    print("+", cmd if isinstance(cmd, str) else " ".join(cmd), flush=True)
    return subprocess.run(cmd, **kw)


out = subprocess.check_output(
    ["rclone", "lsjson", src, "-R", "--files-only", "--fast-list", "--no-mimetype", "--no-modtime"],
    text=True,
    encoding="utf-8",
)
seen = set()
files = []
for f in sorted(json.loads(out), key=lambda f: f["Path"]):
    if f["Path"] not in seen:
        seen.add(f["Path"])
        files.append(f)
print(f"{len(files)} files, {sum(max(f['Size'], 0) for f in files)/1024**3:.2f} GiB on Drive", flush=True)

tracked = set()
ls = subprocess.run(
    ["git", "-c", "core.quotepath=false", "ls-files", "-z", DEST],
    capture_output=True,
    text=True,
    encoding="utf-8",
).stdout
for p in ls.split("\0"):
    if p.startswith(DEST + "/"):
        tracked.add(p[len(DEST) + 1:])
files = [f for f in files if f["Path"] not in tracked]
print(f"{len(files)} files remaining", flush=True)

if not files:
    print("Nothing to pull.", flush=True)
    raise SystemExit(0)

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
print(f"Prepared {len(batches)} batches", flush=True)

run(["git", "config", "user.name", "github-actions[bot]"])
run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])

for i, paths in enumerate(batches, 1):
    with open("/tmp/list.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(paths) + "\n")
    run([
        "rclone", "copy", src, DEST,
        "--files-from-raw", "/tmp/list.txt",
        "--transfers", "8",
        "--checkers", "16",
        "--drive-acknowledge-abuse",
        "--retries", "5",
        "--low-level-retries", "20",
        "--stats", "30s",
    ])
    run(["git", "add", "-A", DEST])
    diff_check = subprocess.run(["git", "diff", "--cached", "--quiet", "--", DEST])
    if diff_check.returncode != 0:
        run(["git", "commit", "-q", "-m", f"Add Drive data batch {i}/{len(batches)}"])
        run(["git", "push", "origin", "HEAD:main"])
    shutil.rmtree(DEST, ignore_errors=True)
    run(["git", "checkout", "--", DEST], check=False)
    shutil.rmtree(".git/lfs/objects", ignore_errors=True)
    shutil.rmtree(".git/lfs/tmp", ignore_errors=True)
    os.makedirs(".git/lfs/objects", exist_ok=True)
    print(f"done batch {i}/{len(batches)}", flush=True)
