"""Where the built programs are: out/, as `blood build -o out/<name> --release` writes them."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def program(name: str, root: Path = ROOT) -> Path:
    """out/<name>[.exe]. A missing program gives the plain path, so the error names it.

    sculta-mcp is sculta under another name (it then serves MCP), so it is
    copied from sculta when missing or older.
    """
    out = root / "out"
    exe = ".exe" if (out / "sculta.exe").is_file() else ""
    path = out / f"{name}{exe}"
    if name == "sculta-mcp":
        source = out / f"sculta{exe}"
        if source.is_file() and (not path.is_file() or path.stat().st_mtime < source.stat().st_mtime):
            shutil.copy2(source, path)
    return path
