#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analisador Agnóstico de Curva ABC, Hero SKUs e Curva de Grade (Tamanho/Cor).
Compatível com planilhas CSV e XLSX de qualquer ERP ou e-commerce.

Exemplo de uso:
  python analisar_curva_abc_grade.py --file vendas.csv --sku-col SKU --name-col Produto \
    --qty-col Quantidade --rev-col Faturamento --size-cols "P,M,G,GG" --top 30
"""

from __future__ import annotations

import argparse
import csv
import json
import os
from pathlib import Path
from typing import Any


def to_float(val: Any) -> float:
    if val is None:
        return 0.0
    if isinstance(val, (int, float)):
        return float(val)
    s = str(val).strip()
    if not s:
        return 0.0
    s = s.replace("R$", "").replace(" ", "")
    # Trata formato brasileiro (1.234,56) vs americano (1,234.56)
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return 0.0


def load_rows(file_path: str) -> list[dict[str, Any]]:
    ext = Path(file_path).suffix.lower()
    if ext == ".csv":
        with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
            sample = f.read(4096)
            f.seek(0)
            dialect = csv.Sniffer().sniff(sample, delimiters=";,\t")
            return list(csv.DictReader(f, dialect=dialect))
    elif ext in {".xlsx", ".xlsm"}:
        import openpyxl

        wb = openpyxl.load_workbook(file_path, data_only=True)
        ws = wb.active
        rows_iter = ws.iter_rows(values_only=True)
        headers = [str(h).strip() if h is not None else f"col_{i}" for i, h in enumerate(next(rows_iter))]
        records = []
        for row in rows_iter:
            if not any(row):
                continue
            first = str(row[0]).strip().lower() if row[0] is not None else ""
            if first in {"total", "total:", "média", "media", "subtotal"}:
                continue
            records.append({headers[i]: row[i] if i < len(row) else None for i in range(len(headers))})
        return records
    else:
        raise ValueError(f"Formato não suportado: {ext}. Use .csv ou .xlsx.")


def classify_abc(cum_pct: float) -> str:
    if cum_pct <= 80.0:
        return "A"
    if cum_pct <= 95.0:
        return "B"
    return "C"


def analyze(
    rows: list[dict[str, Any]],
    sku_col: str,
    name_col: str | None,
    qty_col: str,
    rev_col: str | None,
    price_col: str | None,
    color_col: str | None,
    size_cols: list[str],
    top_n: int,
) -> dict[str, Any]:
    aggregated: dict[str, dict[str, Any]] = {}
    global_sizes: dict[str, float] = {sc: 0.0 for sc in size_cols}

    for r in rows:
        sku = str(r.get(sku_col, "") or "").strip()
        if not sku:
            continue

        sizes_row = {sc: to_float(r.get(sc)) for sc in size_cols}
        qty = to_float(r.get(qty_col)) if qty_col in r else sum(sizes_row.values())
        if qty == 0.0 and size_cols:
            qty = sum(sizes_row.values())

        if rev_col and rev_col in r:
            rev = to_float(r.get(rev_col))
        elif price_col and price_col in r:
            rev = qty * to_float(r.get(price_col))
        else:
            rev = 0.0

        if sku not in aggregated:
            aggregated[sku] = {
                "sku": sku,
                "produto": str(r.get(name_col, "") or "").strip() if name_col else "",
                "cor": str(r.get(color_col, "") or "").strip() if color_col else "",
                "quantidade": 0.0,
                "faturamento": 0.0,
                "sizes": {sc: 0.0 for sc in size_cols},
            }

        aggregated[sku]["quantidade"] += qty
        aggregated[sku]["faturamento"] += rev
        for sc, val in sizes_row.items():
            aggregated[sku]["sizes"][sc] += val
            global_sizes[sc] += val

    items = list(aggregated.values())
    total_qty = sum(x["quantidade"] for x in items)
    total_rev = sum(x["faturamento"] for x in items)
    sort_key = "faturamento" if total_rev > 0 else "quantidade"
    total_metric = total_rev if total_rev > 0 else total_qty

    items.sort(key=lambda x: x[sort_key], reverse=True)

    cum_val = 0.0
    abc_counts = {"A": 0, "B": 0, "C": 0}
    for idx, item in enumerate(items, start=1):
        val = item[sort_key]
        share = (val / total_metric * 100.0) if total_metric > 0 else 0.0
        cum_val += val
        cum_pct = (cum_val / total_metric * 100.0) if total_metric > 0 else 0.0
        classe = classify_abc(cum_pct)
        abc_counts[classe] += 1

        # Algoritmo do Tamanho Campeão
        top_size = None
        top_size_qty = 0.0
        if size_cols:
            top_size, top_size_qty = max(item["sizes"].items(), key=lambda kv: kv[1])
            if top_size_qty <= 0:
                top_size = "N/D"
        top_size_pct = (top_size_qty / item["quantidade"] * 100.0) if item["quantidade"] > 0 else 0.0

        item["ranking"] = idx
        item["share_pct"] = round(share, 2)
        item["acumulado_pct"] = round(cum_pct, 2)
        item["classe_abc"] = classe
        item["tamanho_campeao"] = top_size
        item["qtd_tamanho_campeao"] = round(top_size_qty, 2)
        item["conc_tamanho_campeao_pct"] = round(top_size_pct, 2)

    size_total_sum = sum(global_sizes.values())
    curva_grade = [
        {
            "tamanho": sc,
            "quantidade": round(q, 2),
            "share_pct": round((q / size_total_sum * 100.0), 2) if size_total_sum > 0 else 0.0,
        }
        for sc, q in sorted(global_sizes.items(), key=lambda kv: kv[1], reverse=True)
    ]

    return {
        "resumo": {
            "total_skus": len(items),
            "total_pecas": round(total_qty, 2),
            "faturamento_total": round(total_rev, 2),
            "preco_medio": round(total_rev / total_qty, 2) if total_qty > 0 else 0.0,
            "criterio_abc": sort_key,
            "distribuicao_abc": abc_counts,
        },
        "curva_grade_global": curva_grade,
        "top_skus": items[:top_n],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Análise de Curva ABC, Hero SKUs e Curva de Grade")
    parser.add_argument("--file", required=True, help="Caminho do arquivo .csv ou .xlsx")
    parser.add_argument("--sku-col", required=True, help="Nome da coluna de SKU/Referência")
    parser.add_argument("--name-col", default=None, help="Nome da coluna de descrição/nome do produto")
    parser.add_argument("--qty-col", default="Quantidade", help="Nome da coluna de quantidade total")
    parser.add_argument("--rev-col", default=None, help="Nome da coluna de faturamento")
    parser.add_argument("--price-col", default=None, help="Nome da coluna de preço unitário (se não houver faturamento)")
    parser.add_argument("--color-col", default=None, help="Nome da coluna de cor/variante")
    parser.add_argument("--size-cols", default="", help="Colunas de tamanho separadas por vírgula (ex: P,M,G,GG)")
    parser.add_argument("--top", type=int, default=30, help="Quantidade de Hero SKUs no ranking")
    parser.add_argument("--out", default="", help="Caminho opcional para salvar resultado JSON")
    args = parser.parse_args()

    size_cols = [s.strip() for s in args.size_cols.split(",") if s.strip()]
    rows = load_rows(args.file)
    result = analyze(
        rows=rows,
        sku_col=args.sku_col,
        name_col=args.name_col,
        qty_col=args.qty_col,
        rev_col=args.rev_col,
        price_col=args.price_col,
        color_col=args.color_col,
        size_cols=size_cols,
        top_n=args.top,
    )

    r = result["resumo"]
    print(f"SKUs analisados: {r['total_skus']} | Peças: {r['total_pecas']:,.0f} | Faturamento: R$ {r['faturamento_total']:,.2f}")
    print(f"Curva ABC ({r['criterio_abc']}): A={r['distribuicao_abc']['A']} | B={r['distribuicao_abc']['B']} | C={r['distribuicao_abc']['C']}")

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"Resultado salvo em: {args.out}")
    else:
        print(json.dumps(result["top_skus"][:10], ensure_ascii=False, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
