#!/usr/bin/env python3
"""Aplica e confere caminhos e blocos localizados depois do traduzir.py."""
import argparse
import json
from pathlib import Path
import re
import subprocess

RAIZ = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(https://github\.com/inematds/claude-duet-kit/blob/(aula\d+)/)(.+)")
ARQUIVO = re.compile(r"^(?:File|Archivo) · (.+) \(tag (aula\d+)\)$")


def localizar(caminho, idioma):
    sufixo = caminho.removeprefix("en/").removeprefix("es/")
    return f"{idioma}/{sufixo}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--conferir", action="store_true")
    args = parser.parse_args()
    curso = json.loads((RAIZ / "conteudo/pt/curso.json").read_text())
    kit = Path(curso["kit"]["local"]).expanduser()
    erros = []
    for idioma in ("en", "es"):
        links = blocos = 0
        for aula in sorted((RAIZ / "conteudo" / idioma / "aulas").glob("*.json")):
            original = json.loads(aula.read_text())
            valor = json.loads(aula.read_text())
            for secao in valor["secoes"]:
                for link in secao.get("links", []):
                    m = LINK.fullmatch(link.get("href", ""))
                    if m:
                        prefixo, tag, caminho = m.groups()
                        destino = localizar(caminho, idioma)
                        subprocess.run(["git", "-C", kit, "cat-file", "-e", f"{tag}:{destino}"], check=True)
                        link["href"] = prefixo + destino
                        links += 1
                for bloco in secao.get("blocos", []):
                    m = ARQUIVO.fullmatch(bloco["rot"])
                    if m:
                        caminho, tag = m.groups()
                        destino = localizar(caminho, idioma)
                        texto = subprocess.check_output(["git", "-C", kit, "show", f"{tag}:{destino}"], text=True)
                        bloco["rot"] = bloco["rot"].replace(caminho, destino, 1)
                        bloco["conteudo"] = texto.rstrip("\n")
                        blocos += 1
            if valor != original:
                if args.conferir:
                    erros.append(str(aula.relative_to(RAIZ)))
                else:
                    aula.write_text(json.dumps(valor, ensure_ascii=False, indent=2) + "\n")
        print(f"{idioma}: {links} links e {blocos} blocos localizados nas tags do kit")
    if erros:
        parser.exit(1, "Divergências: " + ", ".join(erros) + "\n")


if __name__ == "__main__":
    main()
