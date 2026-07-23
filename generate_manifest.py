import json, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SONGS_DIR = os.path.join(ROOT, "songs")

folders = []
for name in sorted(os.listdir(SONGS_DIR)):
    folder_path = os.path.join(SONGS_DIR, name)
    if not os.path.isdir(folder_path):
        continue

    info_path = os.path.join(folder_path, "info.json")
    title, description = name, ""
    if os.path.isfile(info_path):
        with open(info_path, encoding="utf-8") as f:
            info = json.load(f)
        title = info.get("title", name).strip()
        description = info.get("description", "").strip()

    songs = []
    for fname in sorted(os.listdir(folder_path)):
        if not fname.lower().endswith(".mp3"):
            continue
        # skip stray duplicate exports left over from local testing
        if " - copy" in fname.lower():
            continue
        songs.append(os.path.splitext(fname)[0])

    cover = "cover.jpg" if os.path.isfile(os.path.join(folder_path, "cover.jpg")) else None

    folders.append({
        "id": name,
        "title": title,
        "description": description,
        "cover": cover,
        "songs": songs,
    })

manifest = {"folders": folders}
out_path = os.path.join(SONGS_DIR, "manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)

print(f"Wrote {out_path} with {len(folders)} folders")
for fdr in folders:
    print(f"  - {fdr['id']}: {len(fdr['songs'])} song(s)")
