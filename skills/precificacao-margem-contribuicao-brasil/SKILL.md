---
name: precificacao-margem-contribuicao-brasil
description: >-
  Formação de preço, cálculo de Markup vs. Margem de Contribuição por canal de venda
  no Brasil (Site Próprio, Mercado Livre, Shopee, Loja Física), impostos, taxas de
  pagamento/parcelamento, frete subsidiado, ROAS de Break-Even e precificação de kits
  e promoções. Use esta skill quando o usuário pedir formação de preço, análise de
  lucratividade por SKU/canal, cálculo de ROAS mínimo (break-even), viabilidade de
  descontos (Black Friday/Pix) ou estruturação de kits/combos.
---

# Precificação, Margem de Contribuição e ROAS de Break-Even (Brasil)

Esta skill impede o erro mais caro do varejo e e-commerce brasileiro: **escalar faturamento tomando prejuízo na última linha** por ignorar impostos, comissões, taxa de parcelamento, frete subsidiado ou teto de mídia paga.

---

## 1. Fórmulas Fundamentais (Nunca Confundir Markup com Margem)

### A. Margem de Contribuição Unitária (MC)
É o valor real que sobra de cada venda para pagar os custos fixos da empresa e gerar lucro (antes ou depois da mídia paga):

`MC (R$) = Preço de Venda - CMV - Impostos - Comissão/Gateway - Taxa Parcelamento - Frete Pago pelo Vendedor - Embalagem - Outros Custos Variáveis`

`MC (%) = (MC (R$) / Preço de Venda) × 100`

### B. Formação de Preço por Margem Alvo (Divisor Correto)
Se você conhece todos os custos percentuais variáveis (`%Var = Impostos + Comissão + Gateway/Antecipação + Mídia Alvo + Margem Alvo`) e custos fixos unitários (`Custo_Unit = CMV + Embalagem + Frete_Subsídio + Taxa_Fixa_Marketplace`):

`Preço de Venda = Custo_Unit / (1 - (%Var / 100))`

### C. ROAS de Break-Even (Ponto de Equilíbrio da Mídia Paga)
É o **ROAS mínimo** que uma campanha precisa entregar apenas para empatar (não perder dinheiro na primeira compra):

`ROAS Break-Even = 1 / (MC_antes_da_midia (%) / 100)`

- **Exemplo:** Se a Margem de Contribuição antes da mídia é **40%**, o `ROAS Break-Even = 1 / 0,40 = 2,50x`.
  - ROAS abaixo de `2,50x` → prejuízo na 1ª venda (só aceitável se o cliente tiver LTV/recompra comprovado e caixa planejado).
  - ROAS alvo saudável (para sobrar lucro operacional) costuma ser `1,3x a 1,8x` acima do Break-Even.

---

## 2. Custos Variáveis Típicos no Brasil (Checklist por Canal)

Sempre valide e preencha estas linhas com os números reais do cliente antes de precificar:

| Componente | Site Próprio | Mercado Livre | Shopee | Loja Física |
| :--- | :---: | :---: | :---: | :---: |
| **CMV (Custo do Produto)** | Sim | Sim | Sim | Sim |
| **Impostos (Simples / Presumido / Real + DIFAL)** | Sim | Sim | Sim | Sim |
| **Comissão do Canal** | 0% (ou taxa plataforma 1–2%) | ~11%–14% (Clássico) / ~16%–19% (Premium) | ~14%–20% (com Frete Grátis Extra) | Comissão vendedor (2%–5%) |
| **Taxa Fixa por Unidade** | R$ 0 | R$ 6,00+ (itens abaixo do piso ML) | R$ 4,00+ por item | R$ 0 |
| **Gateway / Cartão / Antecipação** | ~3%–7% (maior em 6x–10x sem juros) | Incluso na comissão | Incluso na comissão | Maquininha (1,5%–5%) |
| **Frete Subsidiado / Frete Grátis** | Custo médio acima do ticket mínimo | Obrigatório acima do piso (ex.: R$ 79) | Co-participação / Frete Grátis Extra | R$ 0 |
| **Embalagem + Logística Reversa (Trocas)** | Sim (provisão 2%–5% em moda) | Sim | Sim | Sacola/embalagem |

---

## 3. Precificação Estratégica de Kits, Pix e Promoções

1. **Desconto no Pix:** Calcule a economia real de taxa de cartão + antecipação (geralmente 3% a 6%). Oferecer **5% no Pix** melhora o fluxo de caixa sem destruir margem.
2. **Kits & Combos (Alavanca de Margem):**
   - Ao vender 3 unidades no mesmo pedido, o **custo de frete, embalagem e taxa fixa do marketplace é diluído em 3x**.
   - Parte dessa economia pode virar desconto percebido para o cliente (ex.: "Leve 3 com 15% OFF") enquanto a **Margem de Contribuição em R$ por pedido aumenta**.
3. **Simulação de Desconto Sazonal (Black Friday / Liquidação):**
   - Nunca dê desconto percentual sem calcular o **volume adicional necessário** para manter o mesmo lucro em R$:
   - `Aumento de Volume Necessário = Desconto (%) / (MC_atual (%) - Desconto (%))`
   - *Exemplo:* Com MC de 40%, dar 20% de desconto exige **dobrar (+100%) o volume de vendas** apenas para empatar o lucro total!

---

## 4. Script Reutilizável de Simulação

Use o script [`scripts/calcular_margem_roas.py`](./scripts/calcular_margem_roas.py) para simular rapidamente Margem de Contribuição, Lucro por Pedido e ROAS de Break-Even em qualquer canal:

```bash
python scripts/calcular_margem_roas.py \
  --preco 189.90 \
  --cmv 58.00 \
  --imposto 8.5 \
  --comissao 16.5 \
  --gateway 0 \
  --taxa-fixa 0 \
  --frete 22.00 \
  --embalagem 3.50 \
  --lucro-alvo 15
```

---

## 5. Entregável Padrão

Toda análise de precificação deve apresentar:
1. **DRE Unitária por Canal:** Preço, CMV, cada dedução em R$ e %, Margem de Contribuição (R$ e %), **ROAS Break-Even** e **ROAS Alvo**.
2. **Comparativo entre Canais:** Mostrar qual preço cada canal precisa praticar para entregar a mesma margem líquida (ou qual margem sobra mantendo preço unificado).
3. **Alertas de Risco:** SKUs com margem negativa após frete/taxa fixa, teto máximo de desconto permitido em campanhas e recomendação de kits para diluir custos fixos por pedido.
