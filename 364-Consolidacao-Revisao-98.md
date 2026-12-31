# Consolidação da Revisão 98 — Documento 364

*Mlegate · ERP · Dicionário de dados · 28/12/2026*

*Você escreveu «consolidar e próximo passo» (D-N962).*

# 1. Resumo

A **revisão 98** aplica o documento 363: o fechamento do ano e os relatórios da contabilidade pública.

| Medida | Revisão 97 | Revisão 98 | Diferença |
|---|---|---|---|
| Entidades | 1.513 | **1.526** | +13 |
| Campos | 17.762 | **17.886** | +124 |
| Campos de referência (FK) | 4.563 | **4.591** | +28 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 424 | **424** | 0 |
| Tabelas físicas | 1.807 | **1.820** | +13 |
| Travas de vigência | 491 | **493**, em 488 tabelas | +2 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **3.252 conferências, todas certas**.
- **SQL Server:** continua sem execução. O script só foi gerado.
- **Folha:** nada mudou. São os mesmos 371 casos e 201 verbas.

# 2. O que entrou

| Assunto | O que mudou | Onde |
|----------------|--------------------------------------------|----------------|
| **Fechamento do ano** | Os sete passos, o caixa por fonte, a receita corrente líquida e as metas | Arquivo 22, seção 11 |
| **Relatórios** | Balanços, RREO, RGF e contas do ano, do rascunho à publicação | Arquivo 22, seção 11 |
| **Conferências** | As 13 igualdades que têm de fechar antes de assinar | Arquivo 22, seção 11.5 |
| **Prazos** | 7 parâmetros | Arquivo 01, anexo 70 |

As regras são a GP28 a GP43. `Cad_Estrutura_Demonstrativo`, no arquivo 10, ganhou os valores do setor público.

# 3. O que falta para os relatórios saírem

**As tabelas estão prontas, mas os modelos estão vazios.** Linhas, colunas e contas dependem dos arquivos de 2027:

- a 16ª edição do MDF e as regras do RGF no Siconfi;
- a 12ª edição do MCASP;
- o PCASP Estendido e o leiaute da matriz;
- as tabelas de fontes e de naturezas de receita e de despesa.

**Dois parâmetros entram como provisórios:** o prazo da matriz de encerramento (31/03) e a data de início do prazo das contas do ano (30/04).

# 4. O pacote para a equipe

O **DDL-Revisao98.zip** traz os scripts atualizados. A pasta do setor público ganhou o `relatorios.py`, com o exemplo do documento 363 e as conferências.

# 5. O que ficou para depois

- **Meu lado:** tributos do município e dívida ativa, no documento 365.
- **Contador:** a C410 e a C411.
- **Com a folha atual, até 15/01/2027:** o S-2206 da EC 141 dos empregados ativos.
- **Dirbi de novembro:** vence em 20/01/2027.
