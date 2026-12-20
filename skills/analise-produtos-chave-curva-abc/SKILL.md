---
name: analise-produtos-chave-curva-abc
description: >-
  Análise de produtos-chave (Hero SKUs), classificação Curva ABC (Pareto), matriz de
  grade (tamanho e cor) e detecção de oportunidades sem estoque. Use esta skill quando
  o usuário enviar planilhas ou exportações de ERP/e-commerce/GA4 e pedir ranking de
  mais vendidos, curva ABC, análise de grade de tamanhos, famílias de cores, mix de
  produtos ou definição de produtos prioritários para campanhas e compras.
---

# Análise de Produtos-Chave, Curva ABC e Matriz de Grade

Esta skill estabelece um método padronizado para transformar planilhas de vendas (ERP, e-commerce, marketplaces ou GA4) em decisões claras de **compras, produção (PCP), vitrine e mídia paga**.

---

## 1. Estrutura da Análise (4 Camadas)

### Camada 1: Classificação Curva ABC (Pareto)
Ordene os SKUs (ou modelos/referências) de forma decrescente pela métrica principal (**Faturamento**, **Volume de Peças** e, quando disponível, **Margem de Contribuição**) e calcule o `% Acumulado`:
- **Classe A (0% a 80% do acumulado):** Produtos-Chave (*Hero SKUs*). Geralmente representam 15% a 25% do catálogo e sustentam o negócio. **Regra:** Estoque protegido, grade completa, prioridade absoluta em mídia paga e vitrine.
- **Classe B (80% a 95% do acumulado):** Produtos intermediários / complementares / sazonais em ascensão. **Regra:** Monitorar tendência; ótimos candidatos para kits, cross-sell e testes de tráfego.
- **Classe C (95% a 100% do acumulado):** Cauda longa. **Regra:** Não investir verba dedicada de aquisição; usar para liquidações, combos ou descontinuar se não tiverem papel estratégico (ex.: nicho de entrada ou tamanho especial).

> **Dica de ouro:** Sempre cruze **ABC de Faturamento × ABC de Volume**.
> - **A em Faturamento + A em Volume:** *Super Hero* (prioridade máxima).
> - **A em Faturamento + B/C em Volume:** *Ticket Alto / Premium* (foco em margem e público qualificado).
> - **B/C em Faturamento + A em Volume:** *Produto de Entrada / Atrator de Tráfego* (bom para aquisição e upsell).

### Camada 2: Algoritmo do Tamanho Campeão e Curva de Grade
Para negócios com grade de variação (moda, calçados, colchões, embalagens, volumes):
1. Para cada SKU, identifique:
   - **`Tamanho Campeão`:** a variação com maior volume vendido ($Q_{\max}$).
   - **`% Concentração no Topo`:** `(Q_max / Total_Qtd_SKU) × 100`.
   - **`Núcleo da Grade (Core Sizes)`:** os 3 a 4 tamanhos centrais que concentram ~60%–75% da demanda (ex.: M/G/GG ou 40/42/44/46).
2. Compare a curva de grade **por categoria** (ex.: modelagem *Slim* costuma concentrar um tamanho acima da *Tradicional*; linha *Plus Size* tem curva própria).
3. Compare a curva de grade **entre lojas/canais** (ex.: loja de atacado/varejo regional vs. e-commerce nacional frequentemente apresentam perfis de numeração diferentes).

### Camada 3: Famílias de Cor / Atributos Dominantes
Evite analisar apenas nomes literais de cor vindos do ERP (ex.: "AZUL 1", "AZUL MARINHO", "MARINHO NOITE" fragmentam a leitura). Agrupe em **Famílias Macro**:
- Brancos & Claros (Branco, Off-White, Gelo, Cru)
- Pretos, Cinzas & Neutros (Preto, Chumbo, Grafite, Cinza)
- Azuis (Marinho, Celeste, Royal, Petróleo)
- Terrosos & Verdes (Bege, Caqui, Areia, Musgo, Oliva)
- Quentes / Destaque (Vinho, Bordô, Rosa, Lilás, Vermelho)

Calcule o **Share por Família** e o cruzamento **Cor × Tamanho** para orientar a compra de matéria-prima e a seleção de fotos para anúncios.

### Camada 4: Produtos-Chave × Tráfego (Oportunidades Sem Estoque)
Quando houver dados de e-commerce/SEO/Ads, cruze os SKUs/categorias com maior busca ou sessões contra a disponibilidade de estoque:
- **Alta Busca + Estoque Zerado ou Grade Quebrada** = *Receita Perdida Imediata* (prioridade máxima para reposição ou redirecionamento de página/anúncio).
- **Alta Busca + Baixa Conversão (com estoque cheio)** = Problema de preço, frete, foto, descrição ou tabela de medidas.

---

## 2. Script Reutilizável de Análise

Para processar rapidamente planilhas `.csv` ou `.xlsx` de qualquer cliente, utilize o script [`scripts/analisar_curva_abc_grade.py`](./scripts/analisar_curva_abc_grade.py):

```bash
python scripts/analisar_curva_abc_grade.py \
  --file "vendas_cliente.xlsx" \
  --sku-col "SKU" \
  --name-col "Produto" \
  --qty-col "Quantidade" \
  --rev-col "Faturamento" \
  --size-cols "P,M,G,GG,XG" \
  --top 30 \
  --out "relatorio_abc_grade.json"
```

Se a planilha do ERP tiver colunas diferentes (ex.: `Modelo`, `Cor`, `Tam 1`, `Tam 2`...), inspecione o cabeçalho primeiro e passe os nomes exatos nos argumentos.

---

## 3. Formato de Entrega Executiva

Todo relatório de Produtos-Chave gerado por esta skill deve conter:
1. **Resumo Executivo (KPIs):** Total de SKUs ativos, total de peças, faturamento total, ticket médio por peça e quantos SKUs representam 80% do resultado (índice de concentração).
2. **Tabela Top N Hero SKUs:** Ranking, SKU, Produto, Cor/Atributo, Volume, Faturamento, % Participação, % Acumulado, Classe ABC, Tamanho Campeão e % Concentração no Tamanho Campeão.
3. **Distribuição da Curva de Grade:** Tabela consolidada por tamanho (% do volume e % da receita) indicando o núcleo da grade.
4. **Top Categorias e Famílias de Cor:** Participação relativa e recomendações de mix.
5. **Plano de Ação em 3 Frentes:**
   - **Compras / PCP:** O que repor com urgência e em qual proporção de grade.
   - **Marketing / Mídia Paga:** Quais 5–10 Hero SKUs devem liderar campanhas de Search, Shopping, PMax e Meta Ads.
   - **Comercial / Vitrine:** Quais itens combinar em kits/combos para elevar ticket médio e girar cauda longa.
