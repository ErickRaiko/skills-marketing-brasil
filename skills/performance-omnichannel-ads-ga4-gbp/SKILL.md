---
name: performance-omnichannel-ads-ga4-gbp
description: >-
  Análise e otimização de performance omnichannel integrando Google Ads, Google
  Analytics 4 (GA4) e Google Business Profile (GBP / Google Meu Negócio). Use esta
  skill quando o usuário pedir relatório semanal/mensal de marketing, auditoria de
  Google Ads, análise de ROAS/CPA/conversão no GA4, tráfego Unassigned, performance
  de lojas físicas no GBP ou plano de otimização e proteção de verba.
---

# Performance Omnichannel: Google Ads + GA4 + Google Business Profile

Esta skill padroniza a leitura integrada de resultados digitais e físicos (omnichannel) e a execução segura de otimizações em mídia paga para clientes no Brasil.

---

## 1. Framework de Leitura Integrada (3 Pilares)

Sempre analise os dados em janelas comparáveis (**Semana vs. Semana — WoW**, **Mês vs. Mês — MoM** ou **Ano vs. Ano — YoY**), nunca isoladamente:

### Pilar 1: Tráfego Pago (Google Ads)
- **KPIs obrigatórios:** Impressões, Cliques, CTR, CPC Médio, Investimento (R$), Conversões, Receita de Conversão, **ROAS** e **CPA**.
- **Segmentação obrigatória:** Separar claramente:
  1. **Institucional / Marca** (alto ROAS, defesa de marca — nunca misturar na média geral para mascarar performance de aquisição).
  2. **Aquisição / Produtos Campeões (Search / Shopping / PMax)** (onde está o crescimento real).
  3. **Campanhas Locais / Loja Física** (foco em rotas, ligações, visitas à loja e termos "perto de mim" / bairro / cidade).

### Pilar 2: Site / E-commerce (GA4)
- **KPIs obrigatórios:** Sessões, Usuários Ativos, Compras, Receita Total (R$), **Taxa de Conversão (%)** e **Ticket Médio (R$)**.
- **Receita por Canal:** Organic Search, Paid Search, Direct, Email, Referral, Organic Social, Organic Shopping e **`Unassigned`**.
- **Auditoria de `Unassigned` no Brasil:**
  - Se `Unassigned` representar `> 10%` da receita, investigue imediatamente:
    1. Quebra de sessão em gateways de pagamento / checkout externo / retorno de Pix (adicione domínios de pagamento na lista de *unwanted referrals* do GA4).
    2. UTMs fora do padrão oficial do GA4 (`utm_source`, `utm_medium`, `utm_campaign`).
    3. Consent Mode / bloqueadores ou atraso no disparo do `purchase`.

### Pilar 3: Lojas Físicas (Google Business Profile — GBP)
- **KPIs obrigatórios por unidade/filial:** Impressões Totais (Busca + Maps), **Solicitações de Rota**, **Ligações** e **Cliques no Site**.
- **Nota técnica:** O GBP costuma ter atraso (*lag*) de 2 a 4 dias na consolidação dos dados. Sempre informe a data real do último dia consolidado no relatório.

---

## 2. Playbook de Proteção de Verba e Otimização (Google Ads BR)

Antes de aumentar orçamento de qualquer cliente, aplique este protocolo de higienização:

1. **Negativação de Magazines, Marketplaces e Concorrentes Irrelevantes:**
   - Em campanhas genéricas e locais, audite os **Termos de Pesquisa** semanalmente e negative redes de departamento/marketplaces (ex.: *renner, riachuelo, c&a, cea, zara, marisa, shein, shopee, mercado livre, amazon*) e concorrentes cujo clique não converte.
   - Negative também materiais/atributos que o cliente **não vende** (ex.: tecidos ou categorias ausentes do catálogo).

2. **Controle de CPC em Campanhas de Teste:**
   - Ao lançar novos grupos de produtos campeões, utilize **Maximizar Cliques com Teto de CPC** calibrado pelo ticket médio e taxa de conversão esperada, antes de migrar para *Maximizar Valor da Conversão / tROAS* (somente após acumular volume consistente de conversões).

3. **Alinhamento com Produtos-Chave e Estoque:**
   - Crie grupos de anúncios dedicados aos **Hero SKUs / Categorias Campeãs** apontando para URLs de categoria/produto filtradas e com grade saudável.
   - Pause grupos ou produtos com **grade quebrada** (`ISG < 50%`) ou **ruptura** (`DOS < 7 dias`).

4. **Proteção de Continuidade (Saldo / Faturamento):**
   - Quedas bruscas de receita orgânica/direta frequentemente acompanham pausas acidentais por falta de crédito no Google Ads. Sempre valide se houve interrupção de veiculação antes de diagnosticar "queda de demanda".

---

## 3. Estrutura do Relatório Semanal / Mensal Executivo

Organize sempre o relatório em 4 blocos claros:
1. **Resumo Executivo (3 a 5 bullets):** O que subiu, o que caiu, qual foi a causa raiz (sazonalidade, estoque, leilão, pausa, campanha nova) e o impacto em R$.
2. **Tabelas Comparativas (S1 vs. S2 vs. S3 ou Mês Atual vs. Anterior):**
   - Tabela 1: Google Ads (separando Institucional vs. Aquisição vs. Local).
   - Tabela 2: E-commerce GA4 (Geral + Receita por Canal).
   - Tabela 3: Lojas Físicas GBP (Consolidado + Quebra por Loja).
3. **Alertas Técnicos & Desperdícios Detectados:** Termos de pesquisa ruins, campanhas com ROAS abaixo do break-even, `Unassigned` alto, lojas perdendo rotas.
4. **Plano de Ação para os Próximos 7 Dias:** Máximo de 5 ações priorizadas por impacto (com responsável, campanha/canal afetado e meta mensurável).
