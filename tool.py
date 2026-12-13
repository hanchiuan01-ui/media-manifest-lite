import hashlib
import json
from pathlib import Path


def run(folder):
    root = Path(folder)
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Choose a real directory")
    seen, rows = {}, []
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or path.suffix.lower() not in {
            ".jpg", ".png", ".mov", ".mp4", ".wav", ".mp3", ".webp", ".m4a"
        } or not path.is_file():
            continue
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        name = path.relative_to(root).as_posix()
        rows.append(dict(path=name, size=path.stat().st_size, sha256=digest,
                         duplicate_of=seen.get(digest)))
        seen.setdefault(digest, name)
    return json.dumps(rows, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    import sys
    try:
        print(run(*sys.argv[1:]))
    except (TypeError, ValueError, OSError) as error:
        sys.exit(str(error))
