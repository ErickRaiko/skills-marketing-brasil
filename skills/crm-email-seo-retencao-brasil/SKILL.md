---
name: crm-email-seo-retencao-brasil
description: >-
  Estratégia de retenção, e-mail marketing sazonal, Customer Match e auditoria de
  SEO e GEO (Generative Engine Optimization) para catálogos de e-commerce no Brasil.
  Use esta skill quando o usuário pedir campanhas de e-mail marketing (Black Friday,
  Natal, lançamentos, kits), sincronização de CRM com Google Ads (Customer Match),
  aumento de ticket médio/recompra ou otimização SEO/GEO de categorias e produtos.
---

# CRM, E-mail Marketing Sazonal, Customer Match e SEO/GEO de Catálogo

Esta skill reúne práticas de **receita recorrente (baixo CAC)** e **aquisição orgânica qualificada** para clientes de varejo e e-commerce no Brasil.

---

## 1. Playbook de E-mail Marketing Sazonal (Brasil)

O canal de e-mail bem segmentado costuma entregar uma das maiores taxas de conversão do e-commerce (frequentemente 2x a 4x acima da média do site).

### Cadência Padrão para Datas Fortes (Black November, Natal, Mães, Pais, Consumidor)
1. **E-mail 1 — Aquecimento / Antecipação (D-7 a D-5):**
   - Objetivo: Gerar desejo, apresentar os *Hero Products* ou novidades de coleção e convidar para lista VIP.
2. **E-mail 2 — Abertura / Oferta Principal (D-2 a D-0):**
   - Objetivo: Oferta principal clara logo na primeira dobra (Hero Banner + 3 a 6 produtos campeões + CTA direto para categoria).
3. **E-mail 3 — Estratégia de Kits / Combos (Meio da Campanha):**
   - Objetivo: Elevar **Ticket Médio** e proteger margem (ex.: Kits de 2 ou 3 unidades com desconto progressivo, combinando Curva A com cores/modelos complementares).
4. **E-mail 4 — Urgência / Últimas Horas / Corte Logístico (D-1 ou Pós-Corte):**
   - Objetivo: Quebrar objeções finais (destaque para **Prazo de Entrega**, **Primeira Troca Grátis**, **Parcelamento sem Juros** e **Retirada em Loja** após o corte dos Correios).

### Boas Práticas de Criação e Entregabilidade
- **Assunto + Preheader:** Máximo 45–50 caracteres no assunto; evite excesso de caixa alta e palavras de spam; combine benefício + urgência real.
- **Mobile-first:** Mais de 70% das aberturas no Brasil ocorrem em celular — use layout de coluna única ou grade 2×2 limpa, botões grandes (mínimo 44px de altura) e imagens otimizadas (`< 200 KB`).
- **Rastreamento obrigatório:** Todos os links devem conter UTMs padronizadas para o GA4 não classificar a receita como `Unassigned`:
  `?utm_source=email&utm_medium=email&utm_campaign=AAAAMM_nome-campanha&utm_content=bloco-ou-produto`

---

## 2. Sincronização de CRM com Mídia Paga (Customer Match)

Use a base proprietária do cliente (Mautic, RD Station, Klaviyo, HubSpot ou ERP) para reduzir o custo de aquisição e aumentar a precisão do algoritmo:
1. **Segmentos prioritários para subir no Google Ads / Meta Ads:**
   - **Clientes VIP / Recorrentes (RFM alto):** Usar como semente para públicos semelhantes (*Lookalike / Optimized Targeting*) e ofertas de lançamento.
   - **Compradores dos últimos 90–180 dias:** Campanhas de recompra sazonal (ex.: quem comprou no Dia dos Pais recebe Natal; quem comprou camisa social recebe linha casual/kits).
   - **Base Inativa (> 180 dias):** Campanhas de reativação com cupom de retorno.
   - **Exclusão inteligente:** Excluir compradores recentes (últimos 7–15 dias) de campanhas de aquisição fria do mesmo produto para não queimar verba.
2. **Conformidade LGPD:** Exporte apenas contatos com base legal válida (consentimento/legítimo interesse), normalize e-mails/telefones (`lowercase`, trim, código do país `+55`) e aplique hash SHA-256 quando exigido pela API.

---

## 3. Auditoria de SEO + GEO (*Generative Engine Optimization*) de Catálogo

No varejo brasileiro, o tráfego orgânico (Google Search + respostas de IA generativa como Gemini, ChatGPT e Perplexity) é o principal protetor de margem.

### Checklist de Categorias e Produtos Prioritários
1. **Mapeamento de Categorias × Demanda:**
   - Audite todas as páginas de categoria do site: título (`<title>`), `H1`, meta description, texto introdutório/rodapé e URL amigável.
   - Inclua termos reais de busca do consumidor brasileiro (ex.: sinônimos de tecido, modelagem, ocasião de uso, grade de tamanhos).
2. **Otimização para GEO (Buscas por IA):**
   - Estruture blocos objetivos respondendo às dúvidas reais de compra: *"Qual o tecido?", "Como escolher o tamanho ideal?", "Amassa fácil?", "Como lavar?", "Qual a diferença entre linha X e Y?"*.
   - Utilize dados estruturados (**Schema.org**: `Product`, `Offer`, `AggregateRating`, `BreadcrumbList`, `FAQPage`, `LocalBusiness` para lojas físicas).
3. **Tratamento de Páginas Sem Estoque (SEO × Estoque):**
   - **Nunca delete (404) uma página de produto/categoria que recebe tráfego orgânico só porque zerou temporariamente.**
   - Se volta ao estoque: mantenha ativa com botão **"Avise-me quando chegar"** e prateleira de **produtos similares em estoque** no topo.
   - Se foi descontinuado permanentemente: aplique redirecionamento **301** para a categoria pai ou modelo substituto equivalente.
