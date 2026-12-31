# Consolidação da Revisão 109 — Documento 391

*Mlegate · ERP · Dicionário de dados · 29/12/2026*

*Você escreveu «seguir recomendacoes, consolidar» (D-N1003 e D-N1004).*

# 1. Resumo

A **revisão 109** aplica o documento 390: custo do serviço público, consórcios, venda de créditos e depósitos judiciais. Só se instala em cliente do setor público.

| Medida | Revisão 108 | Revisão 109 | Diferença |
|---|---|---|---|
| Entidades | 1.663 | **1.687** | +24 |
| Campos | 19.555 | **19.827** | +272 |
| Campos de referência (FK) | 4.987 | **5.061** | +74 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 425 | **425** | 0 |
| Tabelas físicas | 1.957 | **1.981** | +24 |
| Travas de vigência | 516 | **522**, em 517 tabelas | +6 |

- **PostgreSQL:** os scripts rodaram sem erro. O teste de gravação fez **3.709 conferências, todas certas**.
- **SQL Server e Oracle:** só gerados, com a sintaxe conferida. Nenhum dos dois foi executado.
- **Classes em C#:** são 1.981, sem diferença com o banco.

# 2. O que entrou

| Assunto | O que mudou | Regras |
|----------------|--------------------------------------------|----------------|
| **Custos** | Unidade medida, elementos do Guia, apuração, repasse do apoio e custo por entrega | CG1 a CG14 |
| **Consórcio** | Contrato de rateio, prestação de contas, pior caso e cotas | CG15 a CG24 |
| **Venda de créditos** | Limites, prazo do mandato e destino do dinheiro | CG25 |
| **Depósitos judiciais** | Fundo de reserva, mínimo e as 48 horas | CG26 e CG27 |
| **Roteiros** | 19 lançamentos provisórios | Seção 15.6 do arquivo 22 |

# 3. O que precisa da sua atenção

- **Guia de Custos:** continuo sem ler os capítulos 4 a 8. Tentei de novo, e o arquivo não mostrou as páginas. Os códigos entraram até o terceiro nível. A tabela completa está no portal do Guia, e a equipe precisa baixar.
- **Depósito judicial de processo de outras pessoas:** o ERP controla o valor, mas não lança na contabilidade. Falta a fonte.
- **Regra CG24** (custo por consórcio fora do total) é leitura minha.

# 4. O que depende de alguém

- **Contador:** C416, nova. O ente ainda pode usar depósitos judiciais pelo art. 101 do ADCT depois da Emenda 136?
- **Equipe:** as instruções IPC 11, 14 e 16 do Tesouro e o plano de contas público de 2027.

# 5. O pacote para a equipe

O **DDL-Revisao109.zip** substitui o DDL-Revisao108-v2. Traz os três bancos, as classes em C# e duas pastas novas:

- `carga_etapa5`: 6 parâmetros, 6 bases de rateio, 34 linhas da tabela do Guia, 7 contas e 19 roteiros.
- `calculadora_etapa5`: os exemplos do documento 390, mais 180 mil conferências.

O roteiro da prova (documento 389) continua valendo. Onde ele diz 1.957 tabelas, leia **1.981**.

# 6. O que vem depois

- **Construtora e incorporadora:** o documento 392 mostra o que o ERP já atende e o que falta.
- **Licitações e contratos públicos** (Q390-9).
- **Até 31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** receita de dezembro de quem entra no Simples, e a Dirbi de novembro.
