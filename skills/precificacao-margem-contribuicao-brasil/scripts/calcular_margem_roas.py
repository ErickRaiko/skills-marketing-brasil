#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora de Precificação, Margem de Contribuição e ROAS de Break-Even (Varejo Brasil).

Exemplo de uso:
  python calcular_margem_roas.py --preco 199.90 --cmv 62.00 --imposto 8.5 \
    --comissao 17.0 --frete 21.50 --embalagem 3.50 --lucro-alvo 15
"""

from __future__ import annotations

import argparse
import json


def calcular(
    preco: float,
    cmv: float,
    imposto_pct: float,
    comissao_pct: float,
    gateway_pct: float,
    outros_pct: float,
    taxa_fixa: float,
    frete: float,
    embalagem: float,
    lucro_alvo_pct: float,
) -> dict:
    imposto_rs = preco * (imposto_pct / 100.0)
    comissao_rs = preco * (comissao_pct / 100.0)
    gateway_rs = preco * (gateway_pct / 100.0)
    outros_rs = preco * (outros_pct / 100.0)

    custos_variaveis_totais = (
        cmv + imposto_rs + comissao_rs + gateway_rs + outros_rs + taxa_fixa + frete + embalagem
    )
    mc_rs = preco - custos_variaveis_totais
    mc_pct = (mc_rs / preco * 100.0) if preco > 0 else 0.0

    roas_breakeven = (100.0 / mc_pct) if mc_pct > 0 else None

    # ROAS alvo considerando a margem líquida desejada após mídia
    margem_disponivel_midia_pct = mc_pct - lucro_alvo_pct
    roas_alvo = (100.0 / margem_disponivel_midia_pct) if margem_disponivel_midia_pct > 0 else None
    cpa_max_breakeven = mc_rs if mc_rs > 0 else 0.0
    cpa_alvo = preco * (margem_disponivel_midia_pct / 100.0) if margem_disponivel_midia_pct > 0 else 0.0

    # Markup sobre CMV
    markup_mult = (preco / cmv) if cmv > 0 else 0.0

    return {
        "preco_venda": round(preco, 2),
        "markup_sobre_cmv": round(markup_mult, 2),
        "deducoes": {
            "cmv": round(cmv, 2),
            "impostos": round(imposto_rs, 2),
            "comissao_canal": round(comissao_rs, 2),
            "gateway_pagamento": round(gateway_rs, 2),
            "outros_variaveis": round(outros_rs, 2),
            "taxa_fixa": round(taxa_fixa, 2),
            "frete_vendedor": round(frete, 2),
            "embalagem": round(embalagem, 2),
            "total_custos_variaveis": round(custos_variaveis_totais, 2),
        },
        "margem_contribuicao_rs": round(mc_rs, 2),
        "margem_contribuicao_pct": round(mc_pct, 2),
        "roas_breakeven": round(roas_breakeven, 2) if roas_breakeven else None,
        "cpa_max_breakeven_rs": round(cpa_max_breakeven, 2),
        "lucro_alvo_pos_midia_pct": round(lucro_alvo_pct, 2),
        "roas_alvo": round(roas_alvo, 2) if roas_alvo else None,
        "cpa_alvo_rs": round(cpa_alvo, 2),
        "status": "VIÁVEL" if mc_rs > 0 else "PREJUÍZO (MARGEM NEGATIVA)",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Calculadora de Margem de Contribuição e ROAS Break-Even")
    parser.add_argument("--preco", type=float, required=True, help="Preço de venda (R$)")
    parser.add_argument("--cmv", type=float, required=True, help="Custo da mercadoria vendida (R$)")
    parser.add_argument("--imposto", type=float, default=8.0, help="Alíquota de imposto (%%)")
    parser.add_argument("--comissao", type=float, default=0.0, help="Comissão do marketplace/vendedor (%%)")
    parser.add_argument("--gateway", type=float, default=0.0, help="Taxa de gateway/cartão/antecipação (%%)")
    parser.add_argument("--outros-pct", type=float, default=0.0, help="Outros custos variáveis em %% (ex.: provisão troca)")
    parser.add_argument("--taxa-fixa", type=float, default=0.0, help="Taxa fixa por unidade no canal (R$)")
    parser.add_argument("--frete", type=float, default=0.0, help="Custo médio de frete pago pelo vendedor (R$)")
    parser.add_argument("--embalagem", type=float, default=0.0, help="Custo de embalagem/insumos (R$)")
    parser.add_argument("--lucro-alvo", type=float, default=15.0, help="Margem desejada após mídia paga (%%)")
    parser.add_argument("--json", action="store_true", help="Imprime saída estruturada em JSON")
    args = parser.parse_args()

    res = calcular(
        preco=args.preco,
        cmv=args.cmv,
        imposto_pct=args.imposto,
        comissao_pct=args.comissao,
        gateway_pct=args.gateway,
        outros_pct=args.outros_pct,
        taxa_fixa=args.taxa_fixa,
        frete=args.frete,
        embalagem=args.embalagem,
        lucro_alvo_pct=args.lucro_alvo,
    )

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"Status: {res['status']}")
        print(f"Preço: R$ {res['preco_venda']:.2f} | Markup: {res['markup_sobre_cmv']:.2f}x")
        print(f"Custos Variáveis Totais: R$ {res['deducoes']['total_custos_variaveis']:.2f}")
        print(f"Margem de Contribuição: R$ {res['margem_contribuicao_rs']:.2f} ({res['margem_contribuicao_pct']:.2f}%)")
        print(f"ROAS Break-Even: {res['roas_breakeven']}x | CPA Máx (Break-Even): R$ {res['cpa_max_breakeven_rs']:.2f}")
        print(f"ROAS Alvo (p/ {res['lucro_alvo_pos_midia_pct']:.1f}% após mídia): {res['roas_alvo']}x | CPA Alvo: R$ {res['cpa_alvo_rs']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
