"""Validacao de integridade do repositorio vitrine."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors, checked = [], 0

readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
links = set(re.findall(r"\]\(([^)#\s]+)\)", readme))
for link in sorted(links):
    if link.startswith(("http://", "https://", "mailto:")) or link in (".", "./"):
        continue
    path = os.path.join(ROOT, link.replace("/", os.sep))
    checked += 1
    if not os.path.isfile(path):
        errors.append(f"link quebrado no README: {link}")
    elif os.path.getsize(path) == 0:
        errors.append(f"arquivo vazio referenciado: {link}")

for folder in ("assets",):
    fdir = os.path.join(ROOT, folder)
    if not os.path.isdir(fdir):
        continue
    for name in sorted(os.listdir(fdir)):
        p = os.path.join(fdir, name)
        if not os.path.isfile(p):
            continue
        checked += 1
        head = open(p, "rb").read(8)
        if name.lower().endswith((".png", ".gif")) and not (
            head.startswith(b"\x89PNG") or head.startswith(b"GIF")
        ):
            errors.append(f"imagem invalida: {folder}/{name}")

ddir = os.path.join(ROOT, "docs")
if os.path.isdir(ddir):
    for name in sorted(os.listdir(ddir)):
        p = os.path.join(ddir, name)
        if os.path.isfile(p) and name.lower().endswith(".pdf"):
            checked += 1
            if not open(p, "rb").read(4).startswith(b"%PDF"):
                errors.append(f"PDF invalido: docs/{name}")

print(f"checks executados: {checked}")
if errors:
    print("FALHAS:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("OK: repositorio consistente")
