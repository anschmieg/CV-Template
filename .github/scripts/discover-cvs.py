import json
import os
import subprocess
from pathlib import Path

import yaml


paths = subprocess.check_output(["git", "ls-files", "-z", "--", "*.yaml", "*.yml"])
inputs = []
for raw_path in paths.split(b"\0"):
    if not raw_path:
        continue
    path = Path(os.fsdecode(raw_path))
    # This repository is public. Only publish inputs named as examples.
    if path.parent != Path(".") or not path.stem.lower().startswith("example"):
        continue
    document = yaml.safe_load(path.read_text(encoding="utf-8"))
    if isinstance(document, dict) and "cv" in document:
        inputs.append({"path": path.as_posix(), "id": f"cv-{len(inputs) + 1}"})

if not inputs:
    raise SystemExit("No tracked CV YAML files found at the repository root")

with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
    print(f"matrix={json.dumps({'include': inputs})}", file=output)
