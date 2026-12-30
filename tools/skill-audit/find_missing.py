# -*- coding: utf-8 -*-
"""Referencias entre skills que nao resolvem na maquina de quem usa a skill.

Tres perguntas, nesta ordem:

1. Nome de skill citado que nao existe sob skills/ — e esse nome esta sob
   work/, esperando promocao?
2. Caminho terminado em SKILL.md que nao resolve: uma instrucao de leitura
   morta (`cat x/y/SKILL.md`, `/read ...`, `[texto](x/y/SKILL.md)`).
3. Caminho de dois ou mais segmentos cujo ultimo segmento E uma skill do hub,
   mas cujo caminho nao resolve: a skill foi citada pelo layout do repositorio
   de origem (`engineering/focused-fix`, `ra-qm-team/skills/gdpr-dsgvo-expert`)
   em vez do nome da pasta local (`lpbc_focused-fix`).

A pergunta 1 sozinha da falso "limpo": ela le nomes, nao caminhos, e os
caminhos do layout de origem tem dois ou mais segmentos. Em 2026-12-30 ela
reportou "ausentes do hub: 0" com 373 caminhos mortos no acervo.

Um caminho so conta como referencia a skill quando termina em SKILL.md, ou
quando as DUAS coisas valem: o primeiro segmento nomeia uma categoria do
repositorio de origem (uma pasta de topo sob work/) e o ultimo segmento nomeia
uma skill conhecida. As duas juntas sao necessarias — so o ultimo segmento
dispara em pasta de saida e em URL de exemplo (`output/imagegen/`,
`.claude/plugins/security-guidance/`, `yoursite.com/templates/resume/`), e so
o primeiro dispara em caminho do projeto que a skill opera (`docs/adr/`,
`templates/crud/`).

Sem work/ nao ha como saber quais sao as categorias de origem: nesse caso a
pergunta 3 e PULADA e dito em voz alta, em vez de reportar zero.

Token com `<` ou `>` e marcador (`../lpbc_<skill>/SKILL.md`) e nao da para
resolver mecanicamente; fica de fora.

Limite conhecido: a pergunta 2 nao distingue o caminho que a skill LE do que
ela CRIA. Em 2026-12-30 ela acusava dois benignos — `docker-m1-fixes/SKILL.md`
e `api-client-regen/SKILL.md`, as pastas que lpbc_extract gera. Confira o que
a linha citada faz antes de tratar um achado da pergunta 2 como defeito.

Reads only. Sai 1 quando acha alguma coisa, 0 quando nao acha.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

# ../lpbc_foo/SKILL.md  ou  ../../skills/foo/SKILL.md
LINK_RX = re.compile(r"\]\((?:\.\./)+(?:skills/)?([A-Za-z0-9_.-]+)/SKILL\.md\)")
# `lpbc_foo`
BACKTICK_RX = re.compile(r"`(lpbc_[a-z0-9-]+)`")

# `a/b`, `a/b/c/`  — dois ou mais segmentos entre crases
BACKTICK_PATH_RX = re.compile(
    r"`([A-Za-z0-9_.][A-Za-z0-9_.<>/-]*/[A-Za-z0-9_.<>-]+/?)`")
# [texto](a/b/SKILL.md)
LINK_PATH_RX = re.compile(r"\]\(([^)\s]+/SKILL\.md)\)")
# cat a/b/SKILL.md   /read a/b/SKILL.md   — caminho cru, sem crase nem parentese
BARE_SKILLMD_RX = re.compile(r"(?<![`(\w/.-])((?:[A-Za-z0-9_.-]+/)+SKILL\.md)\b")


def collect_paths(body: str) -> set[str]:
    """Todo token com cara de caminho no corpo de um SKILL.md."""
    out: set[str] = set()
    for rx in (BACKTICK_PATH_RX, LINK_PATH_RX, BARE_SKILLMD_RX):
        for m in rx.finditer(body):
            token = m.group(1)
            if "<" in token or ">" in token:
                continue
            out.add(token)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hub", required=True)
    ap.add_argument("--quiet", action="store_true",
                    help="so os totais, sem listar as ocorrencias")
    args = ap.parse_args()
    hub = Path(args.hub)
    skills = hub / "skills"
    work = hub / "work"

    present = {p.name for p in skills.iterdir() if p.is_dir()}

    # indice de toda pasta sob work/ que guarda um SKILL.md, e as categorias
    # de origem: so as pastas de topo que de fato guardam alguma skill, senao
    # um `work/<repo>/tmp/` qualquer vira categoria e `tmp/imagegen/` e
    # sinalizado como referencia a skill
    work_index: dict[str, list[str]] = {}
    upstream_roots: set[str] = set()
    if work.is_dir():
        for f in work.rglob("SKILL.md"):
            rel = f.parent.relative_to(work)
            work_index.setdefault(f.parent.name, []).append(
                str(rel).replace("\\", "/"))
            for seg in rel.parts[:2]:  # <repo>/<categoria>, ou <categoria>
                if not seg.startswith("."):
                    upstream_roots.add(seg)

    referenced: dict[str, set[str]] = {}
    dead_reads: dict[str, set[str]] = {}
    upstream_paths: dict[str, set[str]] = {}

    for d in sorted(p for p in skills.iterdir() if p.is_dir()):
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        body = f.read_text(encoding="utf-8", errors="replace")

        for rx in (LINK_RX, BACKTICK_RX):
            for m in rx.finditer(body):
                referenced.setdefault(m.group(1), set()).add(d.name)

        for token in collect_paths(body):
            rel = token.rstrip("/")
            if any((base / rel).exists() for base in (d, hub, skills)):
                continue  # resolve: nada a dizer

            tail = Path(rel)
            if tail.name == "SKILL.md":
                dead_reads.setdefault(token, set()).add(d.name)
                continue

            base = tail.name
            known = (base in present or f"lpbc_{base}" in present
                     or base in work_index)
            root = rel.split("/", 1)[0]
            if known and root in upstream_roots:
                upstream_paths.setdefault(token, set()).add(d.name)

    missing = {k: v for k, v in referenced.items() if k not in present and k != "."}

    print(f"skills sob skills/ .................. {len(present)}")
    print(f"pastas com SKILL.md sob work/ ....... {len(work_index)}")
    print(f"categorias de origem sob work/ ...... {len(upstream_roots)}")
    print(f"nomes de skill citados .............. {len(referenced)}")
    print(f"  ausentes do hub ................... {len(missing)}")
    print(f"caminhos SKILL.md que nao resolvem .. {len(dead_reads)}")
    if upstream_roots:
        print(f"caminhos no layout de origem ........ {len(upstream_paths)}\n")
    else:
        print("caminhos no layout de origem ........ NAO VERIFICADO\n")
        print("  Sem work/ nao da para saber quais sao as categorias do")
        print("  repositorio de origem. Essa pergunta ficou sem resposta —")
        print("  nao e um zero. Baixe o upstream em work/ e rode de novo.\n")

    achadas, nao = [], []
    for name in sorted(missing):
        bare = name[5:] if name.startswith("lpbc_") else name
        hit = (work_index.get(name) or work_index.get(bare)
               or work_index.get(f"lpbc_{bare}"))
        (achadas if hit else nao).append((name, hit, sorted(missing[name])))

    total = len(missing) + len(dead_reads) + len(upstream_paths)
    if args.quiet:
        return 1 if total else 0

    print(f"=== nome ausente, ESTA na work/: {len(achadas)} ===")
    for name, hit, who in achadas:
        print(f"  {name:<34} work/{hit[0][:52]}   <- citada por {len(who)}")

    print(f"\n=== nome ausente, NAO esta na work/: {len(nao)} ===")
    for name, _, who in nao:
        print(f"  {name:<34} citada por {len(who)}: {', '.join(who[:3])[:60]}")

    print(f"\n=== caminho SKILL.md que nao resolve: {len(dead_reads)} ===")
    for token in sorted(dead_reads):
        who = sorted(dead_reads[token])
        print(f"  {token:<52} citado por {len(who)}: {', '.join(who[:3])[:54]}")

    print(f"\n=== caminho no layout de origem: {len(upstream_paths)} ===")
    for token in sorted(upstream_paths):
        who = sorted(upstream_paths[token])
        base = Path(token.rstrip("/")).name
        alvo = f"lpbc_{base}" if f"lpbc_{base}" in present else base
        print(f"  {token:<46} -> {alvo:<34} citado por {len(who)}")

    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
