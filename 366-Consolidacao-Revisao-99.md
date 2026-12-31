# Consolidação da Revisão 99 — Documento 366

*Mlegate · ERP · Dicionário de dados · 28/12/2026*

*Você escreveu «seguir com as recomendacoes e consolidar e proximo» (D-N964).*

# 1. Resumo

A **revisão 99** aplica o documento 365: os tributos do município e a dívida ativa. As perguntas Q365-1 a Q365-6 foram aprovadas como recomendadas.

| Medida | Revisão 98 | Revisão 99 | Diferença |
|---|---|---|---|
| Entidades | 1.526 | **1.555** | +29 |
| Campos | 17.886 | **18.179** | +293 |
| Campos de referência (FK) | 4.591 | **4.664** | +73 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 424 | **424** | 0 |
| Tabelas físicas | 1.820 | **1.849** | +29 |
| Travas de vigência | 493 | **500**, em 495 tabelas | +7 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **3.310 conferências, todas certas**.
- **SQL Server:** continua sem execução. O script só foi gerado.
- **Folha:** nada mudou. São os mesmos 371 casos e 201 verbas.

# 2. O que entrou

| Assunto | O que mudou | Onde |
|----------------|--------------------------------------------|----------------|
| **Tributos do município** | Imóvel, planta de valores, lançamento, ITBI, auto de infração e arrecadação | Arquivo 22, seções 12.1 a 12.3 |
| **Dívida ativa** | Inscrição, certidão, cobrança e parcelamento | Arquivo 22, seção 12.4 |
| **Regras** | TM1 a TM21 | Arquivo 22, seção 12.5 |
| **Contabilização** | 7 fatos novos no roteiro, **provisórios** até o PCASP de 2027 | Arquivo 22, seção 12.6 |
| **Prazos e tetos** | 10 parâmetros, 23 valores | Arquivo 01, anexo 71 |

# 3. As suas seis decisões

| Pergunta | Como ficou |
|----------------|--------------------------------------------------------|
| **Q365-1** | Correção e juros acima da Selic: o ERP corta no teto e avisa |
| **Q365-2** | O ERP monta o lote da dívida ativa. Uma pessoa confere e assina |
| **Q365-3** | Abaixo de 10.000,00, protesto. Justiça só com bens conhecidos |
| **Q365-4** | A prescrição é contada sem a pausa de 180 dias |
| **Q365-5** | A nota de serviço fica no sistema nacional. O ERP importa para cobrar o ISS |
| **Q365-6** | Os tributos podem ser vendidos sozinhos |

# 4. O pacote para a equipe

O **DDL-Revisao99.zip** traz os scripts atualizados. A pasta do setor público ganhou o `tributos.py`, com os exemplos do documento 365.

# 5. O que ficou para depois

- **Meu lado:** convênios, precatórios, dívida pública e adiantamentos, no documento 367.
- **Do cliente:** o código tributário, a planta de valores e os decretos do ano. Sem eles, o ERP não calcula.
- **Contador:** a C410 e a C411.
- **Com a folha atual, até 15/01/2027:** o S-2206 da EC 141 dos empregados ativos.
- **Dirbi de novembro:** vence em 20/01/2027.
