"""Download source snapshots and record response provenance."""

import hashlib
import json
import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def download(url, path, offline):
    path.parent.mkdir(parents=True, exist_ok=True)
    record = {"url": url, "file": path.name}
    log = path.with_name(path.name + ".source.json")
    if offline:
        if not path.is_file():
            raise FileNotFoundError(f"Offline snapshot missing: {path}")
        record["mode"] = "offline"
        log = path.with_name(path.name + ".offline.json")
    else:
        tmp = None
        try:
            request = Request(url, headers={"User-Agent": "scientific-bulletin/1.0"})
            with urlopen(request, timeout=120) as response:
                record.update(http_status=response.status, content_type=response.headers.get("Content-Type"))
                with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
                    tmp = Path(handle.name)
                    shutil.copyfileobj(response, handle)
            tmp.replace(path)
        except Exception as exc:
            record["error"] = str(exc)
            if isinstance(exc, HTTPError):
                record["http_status"] = exc.code
            log.with_suffix(".error.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
            raise
        finally:
            if tmp:
                tmp.unlink(missing_ok=True)
    with path.open("rb") as handle:
        record["sha256"] = hashlib.file_digest(handle, "sha256").hexdigest()
    record["bytes"] = path.stat().st_size
    log.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return path
