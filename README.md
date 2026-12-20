# Skills de Marketing, Mercado, Produtos-Chave e Estoque (Brasil)

Coleção modular de **Agent Skills** (`SKILL.md`) voltada para operações de **marketing, inteligência comercial, varejo, e-commerce e omnichannel no Brasil**.

Todas as skills foram desenhadas em formato **agnóstico de cliente (white-label)** para serem reutilizadas rapidamente em consultorias, agências e times internos de crescimento, compras e PCP.

---

## Catálogo de Skills

| Skill | Pasta | Quando usar |
| :--- | :--- | :--- |
| **Sazonalidade & Calendário Comercial Brasil** | [`skills/sazonalidade-varejo-brasil`](./skills/sazonalidade-varejo-brasil/SKILL.md) | Planejamento anual/mensal de campanhas, janelas de compra, datas comemorativas, 13º salário, corte logístico e adaptação climática regional. |
| **Produtos-Chave, Curva ABC & Grade** | [`skills/analise-produtos-chave-curva-abc`](./skills/analise-produtos-chave-curva-abc/SKILL.md) | Identificação de Hero SKUs, Curva ABC (Pareto), algoritmo de Tamanho Campeão, famílias de cor e oportunidades sem estoque. Inclui script Python reutilizável. |
| **Curva de Estoque, Cobertura & Ruptura** | [`skills/curva-estoque-cobertura-ruptura`](./skills/curva-estoque-cobertura-ruptura/SKILL.md) | Cálculo de giro, cobertura em dias (DOS), estoque de segurança, ponto de reposição (ROP), diagnóstico de grade quebrada e integração estoque × mídia paga. |
| **Análise de Mercado & Concorrência Brasil** | [`skills/analise-mercado-concorrencia-brasil`](./skills/analise-mercado-concorrencia-brasil/SKILL.md) | Mapeamento competitivo (marcas, magazines e marketplaces), share of search, proposta de valor (parcelamento, frete, troca) e SWOT acionável. |
| **Performance Omnichannel (Ads + GA4 + GBP)** | [`skills/performance-omnichannel-ads-ga4-gbp`](./skills/performance-omnichannel-ads-ga4-gbp/SKILL.md) | Relatórios comparativos (WoW/MoM), otimização e proteção de verba no Google Ads, auditoria de atribuição no GA4 e leitura de lojas físicas no Google Business Profile. |
| **CRM, E-mail Sazonal & SEO/GEO de Catálogo** | [`skills/crm-email-seo-retencao-brasil`](./skills/crm-email-seo-retencao-brasil/SKILL.md) | Réguas de e-mail marketing sazonal, kits para aumento de ticket médio, Customer Match e otimização SEO/GEO de categorias e produtos. |
| **Meta Ads & Social Commerce Brasil** | [`skills/meta-ads-social-commerce-brasil`](./skills/meta-ads-social-commerce-brasil/SKILL.md) | Arquitetura de campanhas no Instagram/Facebook (ASC, Catálogo, Teste), diagnóstico de Hook/Hold/CTR/Frequência, criativos e Click-to-WhatsApp. |
| **Marketplaces Brasil (ML & Shopee)** | [`skills/marketplaces-brasil-ml-shopee`](./skills/marketplaces-brasil-ml-shopee/SKILL.md) | Estratégia de anúncios Clássico vs. Premium, Full/Flex, proteção de Termômetro/reputação, buffer de estoque, Product Ads e Shopee Ads. |
| **Precificação, Margem & ROAS Break-Even** | [`skills/precificacao-margem-contribuicao-brasil`](./skills/precificacao-margem-contribuicao-brasil/SKILL.md) | Formação de preço por canal, DRE unitária (impostos, comissões, parcelamento, frete), ROAS mínimo/alvo e simulação de kits e descontos. Inclui script Python. |

---

## Estrutura do Repositório

```text
skills-marketing-brasil/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    ├── sazonalidade-varejo-brasil/
    │   ├── SKILL.md
    │   └── references/
    │       └── calendario-comercial-brasil.md
    ├── analise-produtos-chave-curva-abc/
    │   ├── SKILL.md
    │   └── scripts/
    │       └── analisar_curva_abc_grade.py
    ├── curva-estoque-cobertura-ruptura/
    │   └── SKILL.md
    ├── analise-mercado-concorrencia-brasil/
    │   └── SKILL.md
    ├── performance-omnichannel-ads-ga4-gbp/
    │   └── SKILL.md
    ├── crm-email-seo-retencao-brasil/
    │   └── SKILL.md
    ├── meta-ads-social-commerce-brasil/
    │   └── SKILL.md
    ├── marketplaces-brasil-ml-shopee/
    │   └── SKILL.md
    └── precificacao-margem-contribuicao-brasil/
        ├── SKILL.md
        └── scripts/
            └── calcular_margem_roas.py
```

---

## Como Instalar e Usar em Novos Clientes

As skills seguem o padrão aberto `SKILL.md` (compatível com **Antigravity**, **Claude Code**, **Cursor** e outros agentes compatíveis).

### Opção 1: Instalar no projeto de um cliente específico (recomendado)
Copie a pasta `skills/` (ou apenas as skills desejadas) para o diretório `.agents/skills/` na raiz do projeto do cliente:

```bash
# Exemplo copiando todas as skills para o workspace de um cliente
cp -r skills/* /caminho/do/projeto-cliente/.agents/skills/
```

No Windows (PowerShell):
```powershell
Copy-Item -Path ".\skills\*" -Destination "C:\caminho\do\projeto-cliente\.agents\skills\" -Recurse -Force
```

### Opção 2: Instalar globalmente na sua máquina (para todos os clientes)
No Antigravity, copie as pastas dentro de `~/.gemini/config/skills/` (ou `~/.agents/skills/` conforme seu ambiente).

---

## Exemplos de Prompts para Ativar as Skills

- **Sazonalidade:** *"Monte o planejamento comercial e de mídia dos próximos 90 dias para este cliente considerando o calendário do varejo brasileiro e janelas de pagamento."*
- **Produtos-Chave & Grade:** *"Analise esta planilha de vendas do ERP, calcule a Curva ABC, identifique os 20 Hero SKUs e mostre o tamanho campeão e concentração de grade por produto."*
- **Curva de Estoque:** *"Cruze as vendas dos últimos 60 dias com o saldo atual de estoque, aponte rupturas críticas, grades quebradas e gere a lista de reposição prioritária."*
- **Mercado & Concorrência:** *"Faça uma análise de mercado e posicionamento competitivo para esta marca no Brasil frente a concorrentes diretos e marketplaces."*
- **Performance Omnichannel:** *"Consolide os dados de Google Ads, GA4 e Google Business Profile das últimas 4 semanas e recomende ajustes de verba e negativas."*
- **CRM & SEO/GEO:** *"Crie a sequência de e-mails de Black November / Natal e audite as categorias do catálogo com maior potencial de SEO e GEO."*
- **Meta Ads & Social Commerce:** *"Audite a estrutura de campanhas de Meta Ads deste cliente, diagnostique Hook Rate, CTR e frequência, e sugira 5 criativos + funil de Click-to-WhatsApp."*
- **Marketplaces Brasil:** *"Analise a operação de Mercado Livre e Shopee deste cliente, aponte anúncios com risco de ruptura ou margem negativa e estruture um plano para escalar no Full e Product Ads."*
- **Precificação & Margem:** *"Calcule a Margem de Contribuição, o ROAS de Break-Even e o preço ideal deste produto no site próprio, Mercado Livre Premium e Shopee com Frete Grátis Extra."*

---

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](./LICENSE) para mais detalhes.
