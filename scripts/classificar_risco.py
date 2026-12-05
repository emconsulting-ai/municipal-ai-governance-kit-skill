#!/usr/bin/env python3
"""Classifica o risco de cada uso de IA de um inventário municipal.

Uso:
    python3 classificar_risco.py inventario.csv [--saida output/]

Colunas esperadas (CSV, UTF-8): id, uso, secretaria, ferramenta,
dados, impacto, autonomia, escala, fornecedor (0-3 cada), gatilho (opcional).
Critérios em references/criterios-risco.md.
"""
import argparse
import csv
import os
import sys

PESOS = {"dados": 3, "impacto": 3, "autonomia": 2, "escala": 1, "fornecedor": 1}
FAIXAS = [(8, "Baixo"), (15, "Médio"), (30, "Alto")]
GATILHOS_INACEITAVEIS = {"pontuacao_social", "biometria_tempo_real", "manipulacao_vulneraveis"}

CONTROLES = {
    "Baixo": "Registro no inventário; seguir a política de uso.",
    "Médio": "Responsável nomeado; revisão humana documentada; teste antes de escalar.",
    "Alto": "Aprovação do Comitê; avaliação de impacto algorítmico e RIPD; aviso ao cidadão; log de decisões; auditoria anual.",
    "Inaceitável": "Não implantar ou suspender imediatamente.",
}


def nota(linha, campo):
    try:
        v = int(str(linha.get(campo, "")).strip())
    except ValueError:
        raise ValueError(f"{linha.get('id')}: valor inválido em '{campo}' (use 0 a 3)")
    if not 0 <= v <= 3:
        raise ValueError(f"{linha.get('id')}: '{campo}' fora da faixa 0-3")
    return v


def classificar(linha):
    notas = {c: nota(linha, c) for c in PESOS}
    pontos = sum(notas[c] * p for c, p in PESOS.items())
    gatilho = (linha.get("gatilho") or "").strip().lower()
    if gatilho in GATILHOS_INACEITAVEIS:
        nivel = "Inaceitável"
    elif notas["autonomia"] == 3 and notas["impacto"] == 3:
        nivel = "Alto"
    else:
        nivel = next(n for limite, n in FAIXAS if pontos <= limite)
        if nivel == "Baixo" and notas["fornecedor"] == 3:
            nivel = "Médio"  # conta pessoal: nunca abaixo de Médio
    return pontos, nivel


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inventario")
    ap.add_argument("--saida", default="output")
    args = ap.parse_args()

    with open(args.inventario, encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f))
    if not linhas:
        sys.exit("Inventário vazio.")

    resultado = []
    for l in linhas:
        pontos, nivel = classificar(l)
        resultado.append({**l, "pontuacao": pontos, "nivel": nivel, "controles": CONTROLES[nivel]})

    ordem = {"Inaceitável": 0, "Alto": 1, "Médio": 2, "Baixo": 3}
    resultado.sort(key=lambda r: (ordem[r["nivel"]], -r["pontuacao"]))

    os.makedirs(args.saida, exist_ok=True)
    csv_path = os.path.join(args.saida, "matriz_risco.csv")
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(resultado[0].keys()))
        w.writeheader()
        w.writerows(resultado)

    md_path = os.path.join(args.saida, "matriz_risco.md")
    contagem = {n: sum(1 for r in resultado if r["nivel"] == n) for n in ordem}
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Matriz de risco dos usos de IA\n\n")
        f.write(" · ".join(f"**{n}**: {c}" for n, c in contagem.items()) + "\n\n")
        f.write("| ID | Uso | Secretaria | Pontos | Nível | Controles mínimos |\n|---|---|---|---|---|---|\n")
        for r in resultado:
            f.write(f"| {r['id']} | {r['uso']} | {r['secretaria']} | {r['pontuacao']} | {r['nivel']} | {r['controles']} |\n")

    print(f"{len(resultado)} usos classificados -> {md_path}, {csv_path}")
    for n, c in contagem.items():
        print(f"  {n}: {c}")


if __name__ == "__main__":
    main()
