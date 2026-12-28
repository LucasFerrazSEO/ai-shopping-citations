#!/usr/bin/env python3
"""Validate the editions and write data/summary.csv, data/domains.csv and the tables of the READMEs.

Sources: data/prompts.json, data/answers.csv, data/citations.csv and data/domain-types.csv.

    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if a generated file is out of date

Python 3.9+, standard library only. MIT license (see LICENSE-CODE).
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": "README.md", "pt": "README.pt-BR.md", "es": "README.es.md"}
LANGS = ("en", "pt", "es")
SURFACES = {"chatgpt": "ChatGPT", "gemini": "Gemini", "perplexity": "Perplexity"}
TYPES = {
    "store": ("Store, marketplace or price comparison", "Loja, marketplace ou comparador de preço", "Tienda, marketplace o comparador de precios"),
    "brand": ("Product brand", "Marca do produto", "Marca del producto"),
    "media": ("News outlet or established review site", "Imprensa ou site de reviews estabelecido", "Prensa o sitio de reseñas consolidado"),
    "video": ("Video platform", "Plataforma de vídeo", "Plataforma de video"),
    "forum": ("Forum", "Fórum", "Foro"),
    "health-science-gov": ("Health body, science or government", "Órgão de saúde, ciência ou governo", "Organismo de salud, ciencia o gobierno"),
    "unclassified": ("Not classified", "Não classificado", "Sin clasificar"),
}
T = {
    "surfaces": {"en": "| Surface | Valid answers | Answers with a cited source | Domains cited per answer (average) | Distinct domains |",
                 "pt": "| Superfície | Respostas válidas | Respostas com fonte citada | Domínios citados por resposta (média) | Domínios diferentes |",
                 "es": "| Superficie | Respuestas válidas | Respuestas con fuente citada | Dominios citados por respuesta (media) | Dominios distintos |"},
    "types": {"en": "| Type of domain | ChatGPT | Gemini | Perplexity | All |", "pt": "| Tipo de domínio | ChatGPT | Gemini | Perplexity | Todas |",
              "es": "| Tipo de dominio | ChatGPT | Gemini | Perplexity | Todas |"},
    "domains": {"en": "| Domain | Type | Answers | Questions | Surfaces |", "pt": "| Domínio | Tipo | Respostas | Perguntas | Superfícies |",
                "es": "| Dominio | Tipo | Respuestas | Preguntas | Superficies |"},
    "all": {"en": "All", "pt": "Todas", "es": "Todas"},
}


def read(name: str) -> list[dict]:
    with open(ROOT / "data" / name, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def to_csv(header: list[str], rows: list[list]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def table(head: str, rows: list[list]) -> str:
    return "\n".join([head, "|" + "---|" * (head.count("|") - 1)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def main() -> int:
    prompts = json.loads((ROOT / "data/prompts.json").read_text(encoding="utf-8"))
    answers, citations, kinds = read("answers.csv"), read("citations.csv"), {r["domain"]: r["type"] for r in read("domain-types.csv")}
    errors, key = [], lambda r: (r["edition"], r["surface"], r["prompt_id"], r["run"])
    valid = {key(a) for a in answers if a["valid"] == "yes"}
    if len({key(a) for a in answers}) != len(answers):
        errors.append("answers.csv: repeated answer")
    expected = {(e["id"], s, p["id"], str(r)) for e in prompts["editions"] for s in e["surfaces"] for p in prompts["prompts"] for r in range(1, e["runs"] + 1)}
    if {key(a) for a in answers} != expected:
        errors.append("answers.csv: does not match the surfaces, questions and runs of prompts.json")
    pairs = Counter(key(c) + (c["domain"],) for c in citations)
    errors += [f"citations.csv: repeated {k}" for k, n in pairs.items() if n > 1]
    errors += [f"citations.csv: no valid answer for {key(c)}" for c in citations if key(c) not in valid]
    errors += [f"domain-types.csv: missing {d}" for d in sorted({c["domain"] for c in citations} - set(kinds))]
    errors += [f"domain-types.csv: unknown type {t}" for t in sorted(set(kinds.values()) - set(TYPES))]
    counted = Counter(key(c) for c in citations)
    errors += [f"answers.csv: wrong cited_domains in {key(a)}" for a in answers if int(a["cited_domains"]) != counted[key(a)]]
    if errors:
        print("\n".join("error: " + e for e in errors))
        return 1

    summary, block = [], {l: {"surfaces": [], "types": [], "domains": []} for l in LANGS}
    latest = prompts["editions"][-1]["id"]
    for e in prompts["editions"]:
        for s in [*e["surfaces"], "all"]:
            a = [x for x in answers if x["edition"] == e["id"] and x["valid"] == "yes" and s in (x["surface"], "all")]
            c = [x for x in citations if x["edition"] == e["id"] and s in (x["surface"], "all")]
            with_source = len({key(x) for x in c})
            by_type = Counter(kinds[x["domain"]] for x in c)
            distinct = len({x["domain"] for x in c})
            summary.append([e["id"], s, len(a), with_source, len(c), round(len(c) / len(a), 2), distinct] + [by_type[t] for t in TYPES])
            if e["id"] == latest:
                for l in LANGS:
                    avg = f"{len(c) / len(a):.1f}"
                    block[l]["surfaces"].append([SURFACES.get(s, T["all"][l]), len(a), with_source, avg if l == "en" else avg.replace(".", ","), distinct])
    now = {r[1]: r for r in summary if r[0] == latest}
    for n, t in enumerate(TYPES):
        for i, l in enumerate(LANGS):
            cells = [f"{now[s][7 + n]} ({now[s][7 + n] / now[s][4] * 100:.0f}%)" for s in ("chatgpt", "gemini", "perplexity", "all")]
            block[l]["types"].append([TYPES[t][i], *cells])
    domains = defaultdict(lambda: [set(), set(), set()])
    for c in citations:
        d = domains[(c["edition"], c["domain"])]
        d[0].add(key(c)), d[1].add(c["prompt_id"]), d[2].add(c["surface"])
    ranked = sorted(domains.items(), key=lambda kv: (kv[0][0], -len(kv[1][0]), -len(kv[1][1]), kv[0][1]))
    rows = [[ed, d, kinds[d], len(v[0]), len(v[1]), " ".join(sorted(v[2]))] for (ed, d), v in ranked]
    for r in [r for r in rows if r[0] == latest and r[3] >= 4]:
        for i, l in enumerate(LANGS):
            block[l]["domains"].append([f"`{r[1]}`", TYPES[r[2]][i], r[3], r[4], ", ".join(SURFACES[s] for s in r[5].split())])

    files = {ROOT / "data/summary.csv": to_csv(["edition", "surface", "valid_answers", "answers_with_source", "citations", "domains_per_answer",
                                                "distinct_domains"] + ["type_" + t.replace("-", "_") for t in TYPES], summary),
             ROOT / "data/domains.csv": to_csv(["edition", "domain", "type", "answers", "questions", "surfaces"], rows)}
    for l, name in READMES.items():
        text = (ROOT / name).read_text(encoding="utf-8")
        for k in ("surfaces", "types", "domains"):
            pattern = rf"(<!-- BEGIN:{k} -->\n).*?(<!-- END:{k} -->)"
            if not re.search(pattern, text, re.S):
                print(f"error: {name}: marker {k} not found")
                return 1
            text = re.sub(pattern, lambda m: m.group(1) + table(T[k][l], block[l][k]) + "\n" + m.group(2), text, flags=re.S)
        files[ROOT / name] = text
    stale = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if "--check" in sys.argv:
        for p in stale:
            print(f"error: {p.name} is out of date, run python scripts/build.py")
        if stale:
            return 1
    else:
        for p in stale:
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(files[p])
    print(f"ok: {len(answers)} answers, {len(citations)} citations, {len(kinds)} domains")
    return 0


if __name__ == "__main__":
    sys.exit(main())
