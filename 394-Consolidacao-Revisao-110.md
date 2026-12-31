# Consolidação da Revisão 110 — Documento 394

*Mlegate · ERP · Dicionário de dados · 29/12/2026*

*Você escreveu «incorporadora, seguir com as recomendacoes, consolidar» (D-N1007 e D-N1008).*

# 1. Resumo

A **revisão 110** aplica o documento 393: construção e incorporação, num módulo novo (arquivo 23). Só se instala em cliente do ramo.

| Medida | Revisão 109 | Revisão 110 | Diferença |
|---|---|---|---|
| Entidades | 1.687 | **1.735** | +48 |
| Campos | 19.827 | **20.350** | +523 |
| Campos de referência (FK) | 5.061 | **5.198** | +137 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 425 | **425** | 0 |
| Tabelas físicas | 1.981 | **2.029** | +48 |
| Travas de vigência | 522 | **526**, em 521 tabelas | +4 |

- **PostgreSQL:** os scripts rodaram sem erro. O teste de gravação fez **3.806 conferências, todas certas**.
- **SQL Server e Oracle:** só gerados, com a escrita conferida. Nenhum dos dois foi executado.
- **Classes em C#:** são 2.029, sem diferença com o banco.

# 2. O que entrou

| Assunto | O que mudou | Regras |
|----------------|--------------------------------------------|----------------|
| **Obra** | Orçamento, orçado x gasto, medição, diário e equipamento | OB1 a OB12 |
| **Venda** | Do espelho de unidades até a chave, com distrato e leilão | OB13 a OB28 |
| **Contabilidade** | Receita pelo avanço, garantia, afetação e carteira | OB29 a OB40 e OB45 a OB51 |
| **Sero, segurança e pós-obra** | INSS da obra, canteiro e consertos | OB41 a OB44 |
| **No que já existia** | 23 campos em obra, contrato e medição | |

**Um acréscimo meu:** os limites da lei (25%, 50%, 180 dias, 1% ao mês e outros) entram como **parâmetros com data**, e não fixos no programa. São 19 linhas. Se a lei mudar, troca-se a linha.

# 3. Ordem de programação para a incorporadora

Só começa com o contrato do cliente assinado (Q393-7).

| **Ordem** | **Parte** | **Por quê** |
|----------|------------------------------|--------------------------------------------------|
| **1** | Base e financeiro | A venda gera títulos |
| **2** | Venda e carteira de parcelas | É o dia a dia dela |
| **3** | Orçamento por etapa e custo da obra | Sem o custo orçado, não há avanço nem receita |
| **4** | Receita pelo avanço, RET e afetação | Fecha o mês |
| **5** | Medição, diário, Sero e consertos | Depende de ela construir ou contratar uma construtora |

# 4. Pergunta para você

| **Nº** | **Pergunta** | **Recomendação** |
|------------|----------------------------------------|------------------------------|
| **Q394-1** | A incorporadora financia o comprador direto depois da chave, ou tudo vai para o banco? | **Só você sabe.** Se financia, juros, leilão e venda da carteira entram já na parte 2 |

# 5. O que depende do contador

Entraram no documento 188:

- **C417:** a receita segue o avanço da obra ou só entra na chave? O ERP começa no avanço.
- **C418:** a mesma dúvida para loteadora. Só importa se houver cliente desse ramo.
- **C419:** o percentual da garantia de cinco anos. Começa em zero, com aviso no fechamento.

# 6. O pacote para a equipe

O **DDL-Revisao110.zip** substitui o DDL-Revisao109. Traz a onda 9, a pasta `carga_construcao` e a pasta `calculadora_construcao`. A tabela do Sinapi não vem: a importação é parte do módulo.

# 7. O que vem depois

- **Licitações e contratos públicos** (Q390-9), a próxima etapa.
- **Até 31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** receita de dezembro de quem entra no Simples, e a Dirbi de novembro.
