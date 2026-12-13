#!/usr/bin/env python3
"""
Verificação de segredos · bairros-divinopolis (BDV)
===================================================
Versão enxuta do scripts/verificar_segredos.py do wa-soucafe-gourmet (mesmos padrões de segredo).
Procura tokens, chaves, cabeçalhos Bearer, chaves privadas e senhas em texto nos arquivos de texto,
e bloqueia nomes de arquivo proibidos (token, senha, credencial, .env, .pem, .key...).
O repositório é PÚBLICO e é publicado no GitHub Pages: nada sensível pode entrar.

Uso:
  python scripts/verificar_segredos.py            arquivos que o Git vai versionar
  python scripts/verificar_segredos.py --staged   só o que está no stage (usado pelo pre-commit)
  python scripts/verificar_segredos.py --todos    todos os arquivos da pasta
Saída 0 = limpo; 1 = achado (nada deve ser commitado).
"""
from __future__ import annotations
import re, subprocess, sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

PADROES = [
    ("Token da Meta (EAA…)", re.compile(r"\bEAA[A-Za-z0-9]{30,}")),
    ("Chave da Anthropic", re.compile(r"sk-ant-[A-Za-z0-9_\-]{10,}")),
    ("Token do GitHub", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")),
    ("Segredo OAuth do Google", re.compile(r"GOCSPX-[A-Za-z0-9_\-]{10,}|\"client_secret\"\s*:")),
    ("Chave de API do Google", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}")),
    ("Cabeçalho Bearer com valor", re.compile(r"Bearer\s+[A-Za-z0-9_\-\.=]{24,}")),
    ("Chave privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("Senha em texto", re.compile(r"(?i)\b(senha|password|passwd)\s*[:=]\s*\S{4,}")),
    ("Connection string com senha", re.compile(r"(?i)\b(postgres(ql)?|mysql|mongodb(\+srv)?)://[^\s:/]+:[^\s@]+@")),
]
NOMES_PROIBIDOS = re.compile(r"(?i)(recovery|token|credencia|credential|secret|senha|password|client_secret|\.env$|\.pem$|\.key$)")
TEXTO = {".md", ".json", ".txt", ".py", ".cmd", ".ps1", ".csv", ".html", ".yml", ".yaml", ".js", ".ts", ".sql", ".sh", ""}
OFFICE = {".docx", ".xlsx", ".pptx"}
IGNORAR = {"scripts/verificar_segredos.py"}  # contém os próprios padrões


def git(*args: str) -> list[str]:
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, text=True, encoding="utf-8")
    return [l for l in r.stdout.splitlines() if l.strip()] if r.returncode == 0 else []


def arquivos(modo: str) -> list[Path]:
    if modo == "--todos" or not Path(".git").exists():
        return [p for p in Path(".").rglob("*") if p.is_file() and ".git" not in p.parts and "_entrada" not in p.parts]
    if modo == "--staged":
        nomes = git("diff", "--cached", "--name-only", "--diff-filter=ACMR")
    else:
        nomes = git("ls-files") + git("ls-files", "--others", "--exclude-standard")
    return [Path(n) for n in sorted(set(nomes)) if Path(n).is_file()]


def main() -> int:
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    achados = []
    for p in arquivos(modo):
        rel = p.as_posix()
        if rel in IGNORAR:
            continue
        if NOMES_PROIBIDOS.search(p.name):
            achados.append(f"{rel}: nome de arquivo proibido")
        if p.suffix.lower() in TEXTO:
            try:
                t = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for nome, rx in PADROES:
                if rx.search(t):
                    achados.append(f"{rel}: {nome}")
    if achados:
        print("PAROU: possível segredo encontrado:")
        for a in achados:
            print("  -", a)
        return 1
    print("Verificação de segredos: limpo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
