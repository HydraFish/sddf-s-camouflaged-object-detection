"""Persiapan opsional untuk reproduksi GPU. Jalankan dari akar paket."""
import os
import re
import subprocess
import sys
from pathlib import Path

home = Path(os.environ["SDDF_HOME"]).resolve()
repo = home / "SDDF"
python = home / "sddf-env/bin/python"
pins = dict(torch="2.0.1", torchvision="0.15.2", mmcv="2.0.1",
            mmdet="3.3.0", mmengine="0.10.3", mmyolo="0.6.0", numpy="1.24.4")
if Path(sys.prefix).resolve() != python.parent.parent.resolve():
    requirements = []
    for line in (repo / "requirements.txt").read_text().splitlines():
        name = re.split(r"[<>=!~;\s\[]", line.strip().lower())[0]
        if name not in pins:
            requirements.append(line)
    req = home / "requirements-reproduction.txt"
    req.write_text("\n".join(requirements + [f"{k}=={v}" for k,v in pins.items()])+"\n")
    subprocess.run(["uv", "pip", "install", "--python", str(python), "-r", str(req),
                    "huggingface_hub<1", "setuptools<76", "wheel", "lvis==0.5.3",
                    "--find-links", "https://download.openmmlab.com/mmcv/dist/cu118/torch2.0/index.html",
                    "--find-links", "https://download.pytorch.org/whl/cu118/torch/",
                    "--find-links", "https://download.pytorch.org/whl/cu118/torchvision/"], cwd=repo, check=True)
    subprocess.run([str(python), str(Path(__file__).resolve())], check=True)
    sys.exit(0)

import hashlib
import zipfile
from huggingface_hub import hf_hub_download

data = repo / "data/OVCOD-D"
revision = "ff4fa1bab9a58b5b72f99ef179c92f567385b500"
def fetch(project, kind, rev, dest, name, expected=None):
    path = Path(hf_hub_download(project, name, repo_type=kind, revision=rev, local_dir=str(dest)))
    if expected:
        with path.open("rb") as stream:
            digest = hashlib.sha256()
            for block in iter(lambda: stream.read(2**20), b""):
                digest.update(block)
        if digest.hexdigest() != expected:
            raise ValueError(f"Checksum berbeda untuk {name}")
    return path

fetch("Zhan1fen/SDDF", "model", "bb1d659dae793947d579a7f5514e653616ce6caa",
      repo / "models", "sddf-s.pth", "4db57551bd7299f2dddcb0c67577a05d50d6a85288b081558dc215f8d622686a")
for name, digest in [
    ("annotations/test.json", "9f6bedd202c57f429d3ec22c0df85c6b3356aff45c8650c082cba3c97a89d555"),
    ("texts/generated_class_texts_id.json", "a198e7c0a8de6daf803176063421ccc1195b7cda2daca243a1ae89cd6eed616a"),
    ("annotations/train.json", None), ("texts/generated_class_texts.json", None),
    ("class_mapping.json", None), ("images.zip", None)
]:
    path = fetch("Zhan1fen/OVCOD-D", "dataset", revision, data, name, digest)
with zipfile.ZipFile(path) as archive:
    archive.extractall(data, [n for n in archive.namelist() if n.startswith("images/test/")])
if not (data / "images/test").is_dir():
    raise FileNotFoundError("Periksa struktur images.zip")
print("Data uji dan checkpoint siap di", repo)
