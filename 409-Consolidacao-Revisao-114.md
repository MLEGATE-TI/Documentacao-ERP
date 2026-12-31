# Consolidação da Revisão 114 — Documento 409

*Mlegate · ERP · Dicionário de dados · 30/12/2026*

*Você escreveu «seguir com as recomendacoes, consolidar e proximo» (D-N1034).*

# 1. Resumo

A **revisão 114** aplica os documentos 407 e 408: os avisos da ECD, da ECF, do cartão, do bônus da CSLL e das multas; a ECF ligada à ECD; o livro caixa do presumido; e as notas explicativas.

| Medida | Revisão 113 | Revisão 114 | Diferença |
|---|---|---|---|
| Entidades | 1.832 | **1.844** | +12 |
| Campos | 21.575 | **21.689** | +114 |
| Campos de referência (FK) | 5.454 | **5.485** | +31 |
| Entidades mestres | 293 | **293** | 0 |
| Domínios | 433 | **434** | +1 |
| Tabelas físicas | 2.125 | **2.137** | +12 |

# 2. O que entrou

- **Avisos:** o catálogo vai de 22 para **111**. Todos só avisam.
- **ECF e ECD:** o ERP sabe quais ECD cada ECF usou e avisa quando uma delas é substituída.
- **Presumido e real trimestral:** livro caixa, encerramento por trimestre e limite de receita.
- **Notas explicativas:** 34 modelos, com o que cada norma pede. **34 das 99 exigências são provisórias**, quase todas do CPC completo.
- **Rastreio:** 13 ligações novas, 1.779 no total.

# 3. O que foi testado

| Teste | Resultado |
|----------------------------------------|----------------------------------------|
| Gravação no PostgreSQL | **4.098 certos, 0 com falha** |
| Permissões no PostgreSQL | **143 certos, 0 com falha** |
| Ligações do rastreio no PostgreSQL | **1.750** rodam. As outras 29 são informadas pelo módulo, sem consulta |
| Avisos no PostgreSQL | **324 de 324** casos (50, 146 e 128) |
| Cálculo com ECF reais | Real trimestral, **200 de 200**; presumido, 108 de 108 |
| Classes em C# | 2.137, iguais ao banco |
| Login | 32 certos, sem o banco |
| Cargas | 28.337 valores conferidos com o dicionário |
| SQL Server e Oracle | **Só gerados.** Nenhum foi executado |

# 4. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| Recarregar `Cad_Aviso_Motor`: o campo do escopo é novo e obrigatório | Equipe |
| Rodar as 111 consultas no SQL Server e no Oracle | Equipe |
| Validar uma ECD e uma ECF geradas pelo ERP no programa da Receita | Equipe, quando o gerador existir |
| Itens das notas do CPC completo | Eu, com os textos dos pronunciamentos |
| Fórmulas de 2026, atividade rural, bancos e livro caixa, sem ECF real para provar | Você, se tiver um arquivo |

# 5. O pacote para a equipe

O **DDL-Revisao114.zip** substitui os anteriores. Traz as pastas novas `carga_avisos_ecd_ecf` e `avisos_ecd_ecf`. **Apagar a pasta `Gerado` antes de copiar.**

# 6. O que vem depois

**Próximo passo:** a agenda da produção (documento 410). Depois, os 133 avisos que restam, em três lotes.

- **31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Janeiro de 2027:** a EFD-ICMS/IPI passa ao leiaute novo.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** a Dirbi de novembro.
