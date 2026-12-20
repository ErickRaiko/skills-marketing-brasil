---
name: curva-estoque-cobertura-ruptura
description: >-
  Gestão e diagnóstico de curva de estoque, cobertura em dias (DOS), giro, estoque
  de segurança, ponto de reposição (ROP), ruptura de grade (grade quebrada) e integração
  entre estoque e mídia paga. Use esta skill quando o usuário pedir análise de estoque,
  planejamento de reposição/compras, identificação de encalhe ou ruptura, sincronização
  ERP/e-commerce/marketplaces ou ajustes de campanhas baseados em disponibilidade.
---

# Gestão de Curva de Estoque, Cobertura e Prevenção de Ruptura

Esta skill traduz dados de saldo de estoque e histórico de vendas em **ações imediatas de reposição, liquidação e alocação de mídia**, evitando o erro clássico de investir tráfego em produto sem grade ou imobilizar caixa em encalhe.

---

## 1. Fórmulas Essenciais

Use sempre uma janela de vendas representativa (30, 60 ou 90 dias, ajustada pela sazonalidade do período):

1. **Venda Média Diária (VMD):**
   `VMD = Quantidade Vendida no Período / Número de Dias com Estoque Disponível`
   *(Atenção: se um produto ficou 15 dias zerado num mês de 30 dias, divida pelos 15 dias em que houve estoque — caso contrário, a demanda real será subestimada.)*

2. **Cobertura de Estoque em Dias (DOS — *Days of Supply*):**
   `DOS = Estoque Atual / VMD`

3. **Giro de Estoque (no período):**
   `Giro = Quantidade Vendida (ou CMV) / Estoque Médio`

4. **Estoque de Segurança (ES):**
   `ES = VMD × Dias de Margem de Segurança`
   *(Regra prática: 7 a 15 dias para Curva A; 5 a 10 dias para Curva B; ou baseado no desvio padrão da demanda + atraso do fornecedor.)*

5. **Ponto de Pedido / Reposição (ROP):**
   `ROP = (VMD × Lead Time de Reposição em dias) + Estoque de Segurança`
   - Se `Estoque Atual + Estoque em Trânsito <= ROP` → **Disparar pedido de compra / ordem de produção**.

6. **Sugestão de Compra / Produção:**
   `Qtd Sugerida = (VMD × (Cobertura Alvo + Lead Time)) + ES - (Estoque Atual + Em Trânsito)`

---

## 2. Matriz de Saúde de Estoque (Semáforo)

Classifique cada SKU (e cada tamanho dentro da grade) em 5 faixas padrão (calibráveis conforme o *lead time* do cliente):

| Status | Cobertura (DOS) | Diagnóstico | Ação Recomendada |
| :--- | :--- | :--- | :--- |
| **Ruptura Crítica** | `0` a `7 dias` (ou `< Lead Time`) | Perda iminente ou ativa de venda | Reposição emergencial (se Curva A/B); reduzir/pausar mídia dedicada; ativar "Avise-me" no site. |
| **Alerta de Reposição** | `8` a `25 dias` | Aproximando do ponto de pedido | Emitir ordem de compra/produção; monitorar velocidade diária. |
| **Saudável** | `26` a `75 dias` | Equilíbrio entre venda e capital de giro | Manter ritmo; escalar mídia em Curva A se o ROAS permitir. |
| **Excesso / Atenção** | `76` a `150 dias` | Capital imobilizado acima do ideal | Criar kits/combos, destaque em CRM/e-mail, campanhas de remarketing ou desconto progressivo. |
| **Encalhe (*Dead Stock*)** | `> 150 dias` ou `VMD = 0` | Risco de obsolescência / coleção passada | Liquidação agressiva, outlet, brinde em pedidos acima de ticket X ou descontinuação. |

---

## 3. Diagnóstico de "Grade Quebrada" (*Broken Size Curve*)

Um erro fatal em varejo de moda/calçados é olhar apenas o **estoque total do modelo**.
Exemplo: Um modelo tem 40 peças em estoque, mas os tamanhos campeões (M, G ou 40, 42, 44) estão zerados e restam apenas 20 peças do PP e 20 do XXG.

### Índice de Saúde de Grade (ISG)
Calcule para cada produto Curva A/B:
`ISG = (Soma do % de demanda histórica dos tamanhos COM estoque disponível)`
- **ISG >= 80%:** Grade saudável — apto para receber tráfego pago de topo/meio de funil.
- **ISG entre 50% e 79%:** Grade parcialmente quebrada — restringir a remarketing ou busca de marca; disparar reposição dos tamanhos faltantes.
- **ISG < 50%:** Grade quebrada — **pausar anúncios de aquisição direta** para esse SKU (alta taxa de rejeição e CPC desperdiçado) e mover para vitrine de liquidação/ponta de estoque.

---

## 4. Integração Estoque × Marketing × Omnichannel

Ao finalizar a análise de curva de estoque, conecte o diagnóstico diretamente às frentes comerciais:

1. **Mídia Paga (Google Shopping / PMax / Meta Catálogo):**
   - Exclua ou reduza lances de SKUs com `ISG < 50%` ou `DOS < 7 dias`.
   - Crie rótulos personalizados (`custom_label`) no feed de produtos: `hero_estoque_saudavel`, `alerta_ruptura`, `excesso_girar`, `ponta_de_grade`.
2. **Sincronização ERP × E-commerce × Marketplaces:**
   - Mantenha estoque de segurança (buffer de 1 a 2 unidades) nos marketplaces (Mercado Livre, Shopee, Amazon) para evitar cancelamentos por venda simultânea e perda de reputação.
   - Padronize SKU pai/filho (ex.: `MODELO-COR-TAMANHO`) para evitar divergência de saldo entre loja física e site.
3. **Transferência entre Lojas (Rede Física):**
   - Antes de comprar ou liquidar, verifique se o tamanho em ruptura na Loja A (ou no E-commerce) está parado com excesso na Loja B.

---

## 5. Checklist de Entrega

Ao entregar uma análise de curva de estoque ao cliente, inclua:
- **Resumo financeiro do estoque:** Valor total parado (a preço de custo e venda) por faixa de saúde (Ruptura, Saudável, Excesso, Encalhe).
- **Lista de Reposição Prioritária (Curva A/B):** SKU, Estoque Atual, VMD, DOS, Lead Time, Qtd Sugerida e tamanhos prioritários.
- **Lista de Grades Quebradas em Anúncios Ativos:** Produtos que devem sair das campanhas hoje para estancar desperdício de verba.
- **Lista de Giro de Caixa (Excesso/Encalhe):** Produtos sugeridos para kits, CRM ou liquidação.
