# Consolidação da Revisão 117 — Documento 422

*Mlegate · ERP · Dicionário de dados · 30/12/2026*

*Você escreveu «sim tem venda de garantia estendida, seguir recomendações e consolidar» (D-N1057).*

# 1. Resumo

A **revisão 117** aplica a garantia do produto (documento 420), as sete lacunas da revisão geral e os acertos menores (documento 421).

| Medida | Revisão 116 | Revisão 117 | Diferença |
|---|---|---|---|
| Entidades | 1.923 | **1.946** | +23 |
| Campos | 22.541 | **22.842** | +301 |
| Campos de referência (FK) | 5.742 | **5.853** | +111 |
| Entidades mestres | 299 | **299** | 0 |
| Domínios | 434 | **434** | 0 |
| Tabelas físicas | 2.222 | **2.245** | +23 |
| Avisos | 185 | **201** | +16 |

# 2. O que entrou

- **Garantia:** da lei, do certificado e vendida, com provisão mensal e cobrança do fornecedor. A **estendida** tem dois jeitos: própria, em que a receita entra mês a mês; e de seguradora, em que só a comissão é receita.
- **Parcelas:** o título nasce da parcela da **nota**. Pedido em duas notas não cobra mais duas vezes.
- **Entrega:** quem recebeu, quando e o que foi recusado. A receita passa a contar da entrega, por parâmetro.
- **Transferência entre filiais:** com nota, trânsito, conferência na chegada e a escolha anual do ICMS.
- **Remessa com volta:** prazo por motivo e por Estado. Vieram **São Paulo e Minas Gerais**, como provisórios.
- **Número** visível em dez tipos de documento, por filial ou empresa.
- **Repetidos:** o banco recusa cadastro repetido em mais 76 entidades.
- **Inventário** por produto, lote e posição.
- **Orçamento:** contratar alguém passa a reservar o valor dos meses seguintes.

## As ligações de sempre

| **Onde** | **O que mudou** |
|----------------------------|------------------------------------------------------|
| **Estoque disponível** | A peça reservada para conserto e a mercadoria reservada para outra filial saem do disponível |
| **Painel da expedição** | Duas linhas novas: **conserto** e **a transferir**. Na fila, valem como a venda, pela hora da reserva |
| **Rota** | Leva o conserto que volta ao cliente e a transferência. A peça usada na oficina não entra |
| **Sugestão de compra** | Pede a peça que falta para o conserto. Desconta o que já está comprado |

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.250 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Ligações do rastreio no PostgreSQL | **1.878** rodam. As outras 29 são informadas pelo módulo |
| Avisos no PostgreSQL | **846 de 846** casos: 122 dos novos e 724 dos antigos, refeitos |
| Disponível, painel, sugestão, prazo e rota | **114 de 114** casos à mão, e 250 empresas sorteadas, sem diferença |
| Falhas plantadas de propósito | Todas pegas nas consultas (20) e nos avisos (71), depois de incluir cinco casos que faltavam |
| Classes em C# | 2.245, com 23.141 campos, compiladas e iguais ao banco |
| Cargas | 34.636 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 4. Para quem já tem dados

O pacote é para criar o banco do zero. Em banco com dados, a equipe precisa antes:

1. Dar **número** aos documentos antigos, em dez tabelas.
2. Pôr a **filial** no inventário e no bloqueio de estoque.
3. **Limpar os repetidos.** São 76 travas novas. O banco para e mostra qual está repetido.

# 5. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| A garantia estendida é da própria empresa ou de seguradora? | **Respondida em 31/12/2026: da própria empresa** |
| O fabricante pode vender garantia estendida sem ser seguro? | Jurídico |
| Conferir os prazos de São Paulo no site da Fazenda, e pesquisar os outros Estados | Equipe |
| CBS e IBS na troca em garantia (C424); PIS e Cofins das peças (C425) | Contador |
| Rodar os scripts e as consultas no SQL Server e no Oracle | Equipe |
| Definir a garantia de cada produto e a estimativa inicial de cada classe | Cada empresa |

# 6. O pacote para a equipe

O **DDL-Revisao117.zip** substitui os anteriores. Entram `calculadora_garantia` e `calculadora_parcelas`. **Apagar a pasta `Gerado` antes de copiar.**

# 7. O que vem depois

1. **Ficha de Conteúdo de Importação** (F1): é obrigação legal da indústria que usa insumo importado e vende para outro Estado.
2. **Qualidade, requisição de compra e viagens** (F2 a F4).
3. **Os 133 avisos** que ainda estão só em texto.

**Datas:**

- **31/12/2026:** opção de 2027 para a transferência entre Estados, e contagem do estoque para o crédito da CBS, com o que está em lojas e facções.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** a Dirbi de novembro.

*Mlegate · Alberto Beyeler · Dezembro de 2026*
