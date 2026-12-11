#!/usr/bin/env bash
# Uso: bash captura/capturar.sh [pasta do kit]
set -euo pipefail
captura="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
kit="$(realpath "${1:-$captura/../../claude-duet-kit}")"
temporario="$(mktemp -d)"
trap 'rm -r -- "$temporario"' EXIT
for bloco in "$captura"/blocos/*.sh; do
  nome="$(basename "$bloco" .sh)"
  (cd "$kit" && timeout 20 bash -e "$bloco") > "$temporario/$nome.txt"
  mv -- "$temporario/$nome.txt" "$captura/saidas/$nome.txt"
  printf '%s: %s linhas\n' "$nome" "$(wc -l < "$captura/saidas/$nome.txt")"
done
