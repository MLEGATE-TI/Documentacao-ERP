# Consolidação da Revisão 96 — Documento 357

*Mlegate · ERP · Dicionário de dados · 28/12/2026*

*Você escreveu «consolidar e proximo passo» (D-N952).*

# 1. Resumo

A **revisão 96** aplica os documentos 355 e 356: trabalhador sem vínculo, segurança do trabalho, insalubridade e periculosidade.

| Medida | Revisão 95 | Revisão 96 | Diferença |
|---|---|---|---|
| Entidades | 1.424 | **1.458** | +34 |
| Campos | 16.848 | **17.218** | +370 |
| Campos de referência (FK) | 4.297 | **4.419** | +122 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 412 | **419** | +7 |
| Tabelas físicas | 1.718 | **1.752** | +34 |
| Travas de vigência | 470 | **476**, em 471 tabelas | +6 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **3.074 conferências, todas certas**.
- **Carga:** os 2.071 registros da segurança do trabalho foram gravados numa cópia do banco, sem erro.
- **Folha:** 236 casos certos, e as **113 verbas** do dicionário são iguais às da calculadora.
- **SQL Server:** continua sem execução. O script só foi gerado.

# 2. Um erro meu, já corrigido

**A planilha das verbas que mandei antes, no próprio dia 28, estava errada. Use a que segue com este documento.** Eu a montei sobre uma versão antiga, e ela perdeu os ajustes da revisão 93:

- o **13º sem o desconto simplificado** do imposto, na aba do 13º e na da rescisão;
- a reserva do consignado no adiantamento de salário (verba `D047`), que faltava;
- detalhes de outras sete verbas, como a natureza da `P037`.

O dicionário nunca teve esse erro. A planilha nova foi conferida com ele, verba por verba, e bate com a calculadora em 856 valores.

# 3. O que entrou

| Assunto | O que mudou |
|----------------|---------------------------------------|
| **Sem vínculo** | Estágio, com os avisos da lei, e o vínculo de origem de quem veio de outro empregador |
| **Segurança do trabalho** | Acidente (CAT), exame ocupacional, toxicológico, riscos (S-2240), EPI, programas e laudos |
| **Inventário de riscos** | Escala que a empresa pode mudar, plano de ação e análise de acidente |
| **Avisos** | Não bloqueiam, mas pedem confirmação, com nome, data e justificativa |
| **Insalubridade e periculosidade** | Um adicional só, laudo por local, média nas férias e no 13º, gestante, moto, e ruído acima de 85 dB |
| **Folha** | Verbas `I007` e `R014` novas; `P004`, `P005`, `P009` e `P042` mudadas |

As regras SG1 a SG12, PR1 a PR14 e IP1 a IP18 estão no arquivo 11, anexos 48 e 49. Os 16 parâmetros estão no arquivo 01, anexo 68.

# 4. O que a carga traz, e o que conferir

| Carga | Linhas | Conferir |
|-----------------------------|------|-----------------------------|
| Tabelas do eSocial (13, 14, 15, 17, 24, 27 e unidades) | 1.954 | Nada: saíram do arquivo oficial |
| O que cada categoria pede ao eSocial | 31 | As do serviço público ficaram fora: dependem do regime de previdência |
| Perigos | 59 | O técnico de segurança completa |
| Escala de risco | 10 | Os nomes são do manual. **O critério de cada grau é sugestão minha** |
| Níveis de risco | 4 | **Sem a faixa de pontos**, até o profissional definir |
| Modelos de adicional | 5 | Nada |
| Dados sensíveis | 8 | Nada |

**Prazos dos exames** (NR-7) e do toxicológico entram como provisórios, porque li cópias que podem não ser as atuais.

# 5. O pacote para a equipe

O arquivo **DDL-Revisao96.zip** traz os scripts do banco, a pasta nova **carga_sst** e a calculadora da folha atualizada.

# 6. O que ficou para depois

- **Meu lado:** a folha do servidor público, no documento 358.
- **Técnico de segurança:** a faixa de pontos dos níveis, o critério da escala, o grau médio do ruído e os prazos da NR-7.
- **Contador:** a C409, sobre a dedução da gestante no 13º e nas férias.
- **Com a folha atual, até 15/01/2027:** o S-2206 da EC 141 dos empregados ativos (documento 336, seção 2.1).
- **Dirbi de novembro:** vence em 20/01/2027.
