#!/usr/bin/env python3
"""Convert product images pulled from HostGator to WebP candidates in a PR."""
from pathlib import Path
from PIL import Image, ImageOps
import csv
import hashlib
import io
import sys

Image.MAX_IMAGE_PIXELS = 120_000_000
repo = Path(__file__).resolve().parent.parent
if len(sys.argv) != 2:
    sys.exit("Uso: python scripts/otimizar-midias.py CAMINHO_FONTES")
source_root = Path(sys.argv[1]).resolve()
if not source_root.is_dir():
    sys.exit("Pasta de mídia não encontrada")
rows = []
targets = {}
for folder, output_folder, original_root in [
    ("media", "catalogo", "uploads/media"),
    ("official-packages", "pacotes", "uploads/official-packages"),
]:
    src_root = source_root / folder
    if not src_root.is_dir():
        sys.exit("Pasta remota esperada ausente: " + str(src_root))
    for path in sorted(src_root.rglob("*")):
        if not path.is_file() or path.is_symlink() or path.suffix.lower() not in {
            ".jpg", ".jpeg", ".png", ".webp", ".avif"
        }:
            continue
        rel = path.relative_to(src_root)
        target = repo / "assets" / output_folder / rel.with_suffix(".webp")
        with Image.open(path) as image:
            image.load()
            image = ImageOps.exif_transpose(image)
            orig_w, orig_h = image.size
            if image.mode in {"RGBA", "LA"} or (image.mode == "P" and "transparency" in image.info):
                image = image.convert("RGBA")
            else:
                image = image.convert("RGB")
            image.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
            buffer = io.BytesIO()
            image.save(buffer, format="WEBP", quality=82, method=4)
            data = buffer.getvalue()
            sha = hashlib.sha256(data).hexdigest()
            if str(target) in targets and targets[str(target)] != sha:
                sys.exit("Conflito de imagens com mesmo nome final: " + str(target))
            targets[str(target)] = sha
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            rows.append([
                original_root + "/" + rel.as_posix(), target.relative_to(repo).as_posix(),
                path.stat().st_size, len(data), orig_w, orig_h, image.width, image.height, sha
            ])
if not rows:
    sys.exit("Nenhuma imagem encontrada: importação interrompida")
with (repo / "MANIFESTO-MIDIAS.csv").open("w", newline="", encoding="utf-8-sig") as handle:
    writer = csv.writer(handle)
    writer.writerow(["original_no_servidor", "caminho_webp", "bytes_original",
                     "bytes_webp", "largura_original", "altura_original",
                     "largura_webp", "altura_webp", "sha256_webp"])
    writer.writerows(rows)
before = sum(int(row[2]) for row in rows)
after = sum(int(row[3]) for row in rows)
print(f"{len(rows)} imagens: {before / 1048576:.1f} MiB -> "
      f"{after / 1048576:.1f} MiB; economia {100 * (1-after/before):.1f}%")
