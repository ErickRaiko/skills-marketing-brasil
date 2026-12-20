---
name: meta-ads-social-commerce-brasil
description: >-
  Estratégia, estrutura de campanhas, criativos e otimização de Meta Ads (Instagram
  e Facebook) e Social Commerce (WhatsApp Business / Click-to-WhatsApp) para varejo
  e e-commerce no Brasil. Use esta skill quando o usuário pedir estrutura de campanhas
  no Meta Ads, diagnóstico de CPA/ROAS/CTR/Frequência, roteiros de criativos (Reels,
  Carrossel, Catálogo), funil de Click-to-WhatsApp ou integração com estoque e sazonalidade.
---

# Meta Ads & Social Commerce no Brasil

Esta skill orienta a estruturação, criação de anúncios e otimização de campanhas no **Instagram, Facebook e WhatsApp Business** adaptadas ao comportamento do consumidor brasileiro.

---

## 1. Arquitetura de Conta Enxuta (Evitando Fragmentação de Verba)

No algoritmo atual da Meta, pulverizar orçamento em dezenas de conjuntos impede a saída da fase de aprendizado. Organize a conta em 3 a 4 campanhas claras:

| Campanha | Objetivo / Papel | Público & Segmentação | Criativos Prioritários |
| :--- | :--- | :--- | :--- |
| **1. Aquisição Escala (ASC / Vendas)** | Novo cliente & escala de faturamento | Aberto (Brasil ou regiões-alvo), Advantage+ Shopping com cap de clientes existentes (ex.: 15%–25%) | Vídeos curtos (Reels/UGC), Carrossel de Hero SKUs, Oferta/Benefício claro |
| **2. Catálogo Dinâmico (DPA / Advantage+)** | Captura de intenção & remarketing automático | Broad + Visitantes 30d / Carrinho 14d (excluir compradores 15d) | Feed filtrado apenas com **grade saudável** (`ISG >= 80%`) e estoque ativo |
| **3. Teste de Criativos (ABO / Sandbox)** | Validar novos ângulos sem contaminar a escala | Público amplo ou Lookalike VIP (1%–3% via Customer Match) | 3 a 5 variações por semana (ganchos, formatos, provas sociais, kits) |
| **4. Social Commerce / Local (Click-to-WhatsApp)** | Venda consultiva, atacado, ticket alto ou loja física | Raio da loja física (3–15 km) ou perfil consultivo/B2B | Mensagem direta com oferta + atendimento rápido ("Fale com um consultor") |

---

## 2. Diagnóstico de Métricas e Gargalos

Sempre analise o funil de ponta a ponta antes de pausar ou escalar um anúncio:

- **Hook Rate (`ThruPlay 3s / Impressões`):** Meta `>= 25%–30%`. Se baixo → o problema são os **3 primeiros segundos** (gancho visual/verbal fraco).
- **Hold Rate (`ThruPlay 15s ou 50% / Impressões`):** Meta `>= 10%–15%`. Se o Hook é bom e o Hold é baixo → o vídeo enrola ou não entrega a promessa.
- **CTR de Link (`Cliques no Link / Impressões`):** Meta `>= 1,2%` (e-commerce geral) / `>= 2,0%` (ofertas sazonais). Se baixo → falta clareza na oferta, benefício ou CTA.
- **Taxa de Conexão (`Visualizações de Página / Cliques no Link`):** Meta `>= 75%–80%`. Se baixa → **site lento no 4G/mobile** (problema crítico no Brasil).
- **Taxa de Conversão do Site vs. Adição ao Carrinho:**
  - Muitos *Add to Cart* e poucas compras → atrito de **frete, prazo de entrega, falta de tamanho na grade ou checkout complexo**.
- **Frequência (últimos 7 dias):**
  - Aquisição fria: alerta acima de `2,5–3,0` (fadiga criativa).
  - Remarketing: alerta acima de `5,0–7,0`.

---

## 3. Framework de Criativos que Convertem no Brasil

Alterne semanalmente os 5 ângulos de maior conversão no varejo brasileiro:
1. **Demonstração Funcional (Prova Visual):** Mostrar o produto em uso real, caimento, textura, resistência ou praticidade (ex.: teste "não amassa", detalhe de acabamento).
2. **UGC / Depoimento & Unboxing:** Vídeo nativo em formato Reels (9:16), gravado em celular, com legenda grande e ritmo ágil — parece conteúdo orgânico, não comercial tradicional.
3. **Quebra de Objeção Comercial:** Destacar claramente **Primeira Troca Grátis**, **Parcelamento sem Juros**, **Desconto no Pix**, **Direto da Fábrica** e **Guia de Tamanhos**.
4. **Kits & Combos (Aumento de Ticket Médio):** Carrossel ou estático comparando "1 unidade vs. Kit com 3" mostrando a economia real em R$.
5. **Social Commerce / Loja Física (Pós-Corte Logístico):** Em datas comemorativas após o corte dos Correios, anunciar *"Retire hoje na loja / Entrega expressa na sua cidade — chame no WhatsApp"*.

---

## 4. Boas Práticas de Mensuração e Integração

1. **Pixel + API de Conversões (CAPI):** Obrigatório operar em conjunto com deduplicação (`event_id`) e nota de qualidade de correspondência (EMQ) `>= 7.0` para eventos de `Purchase` e `InitiateCheckout`.
2. **UTMs Padronizadas para GA4:**
   `?utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}&utm_term={{adset.name}}`
3. **Sincronização com Estoque:** Crie Conjuntos de Produtos (*Product Sets*) no Gerenciador de Comércio filtrando apenas **Hero SKUs com estoque saudável**; nunca deixe o catálogo dinâmico gastar verba em produtos com grade quebrada.
4. **Regra de Escala Segura:** Aumente orçamento em no máximo **20% a cada 48–72 horas** em campanhas com ROAS acima do *break-even* (ver skill `precificacao-margem-contribuicao-brasil`).
