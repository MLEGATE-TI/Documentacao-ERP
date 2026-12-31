# Consolidação da Revisão 97 — Documento 362

*Mlegate · ERP · Dicionário de dados · 28/12/2026*

*Você escreveu «seguir com as recomendações, consolidar e proximo passo» (D-N959). Com isso, as perguntas Q360-2 a Q360-6 e Q361-1 a Q361-5 ficam como recomendado.*

# 1. Resumo

A **revisão 97** aplica os documentos 358, 359, 360 e 361: **o ERP passa a atender o setor público**. Entram a folha do servidor, os aposentados e pensionistas, a contabilidade pública (primeira etapa) e a compensação previdenciária, o Comprev.

| Medida | Revisão 96 | Revisão 97 | Diferença |
|---|---|---|---|
| Entidades | 1.458 | **1.513** | +55 |
| Campos | 17.218 | **17.762** | +544 |
| Campos de referência (FK) | 4.419 | **4.563** | +144 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 419 | **424** | +5 |
| Tabelas físicas | 1.752 | **1.807** | +55 |
| Travas de vigência | 476 | **491**, em 486 tabelas | +15 |
| Verbas do modelo | 113 | **201** | +88 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **3.224 conferências, todas certas**.
- **Carga:** os 303 registros novos foram gravados numa cópia do banco, sem erro.
- **Folha:** 371 casos certos. As 201 verbas do dicionário, da planilha e da calculadora são iguais.
- **SQL Server:** continua sem execução. O script só foi gerado.

# 2. O que entrou

| Assunto | O que mudou | Onde |
|----------------|--------------------------------------------|----------------|
| **Folha do servidor** | Regime próprio, teto, abono de permanência, repasse e valores de anos anteriores | Arquivo 11, anexo 50 |
| **Aposentado e pensionista** | Contribuição, isenções, acumulação, férias e 13º por competência | Arquivo 11, anexo 50 |
| **Comprev** | Certidão de tempo, pedido, prazos e acerto do mês | Arquivo 11, anexo 51 |
| **Contabilidade pública** | Do orçamento ao resto a pagar, repasse à câmara, limites e matriz de saldos | **Arquivo 22, novo** |
| **Prazos** | 13 parâmetros | Arquivo 01, anexo 69 |

São 76 regras: SV1 a SV19, IN9 a IN17, PV10 a PV14, CV1 a CV16 e GP1 a GP27.

**Um módulo novo.** O arquivo 22 é o 15º do dicionário e entra na **onda 8** do plano de implementação. Só se instala no cliente do setor público.

**Um texto antigo corrigido.** A seção 20 do arquivo 11 dizia que a contribuição do servidor cabia no que já existia. Não cabia.

# 3. A carga, e o que conferir

| Carga | Linhas | Conferir |
|-----------------------------|------|-----------------------------|
| Funções e subfunções de governo | 140 | **Sim.** Li uma cópia da Fazenda de Santa Catarina. O arquivo do Ministério não abriu |
| Códigos do Comprev | 114 | O guia da Dataprev não traz as exigências 1, 23, 53 e 84 |
| Limites da Constituição e da LRF | 27 | Nada: lidos no Planalto |
| Tabela do servidor da União e da acumulação | 13 | As de 2027, em janeiro |
| Códigos de incidência do regime próprio | 7 | Nada: leiaute do eSocial |
| Tipos de tabela | 2 | Nada |
| Roteiros contábeis | 48, só no arquivo 22 | **Sim.** Provisórios, da 11ª edição do manual, e quatro contas de memória |

**Ficou de fora:** plano de contas, fontes, naturezas de receita e de despesa. Dependem dos arquivos de 2027.

# 4. O pacote para a equipe

O **DDL-Revisao97.zip** traz os scripts do banco, já com a onda 8, a pasta nova **carga_publica** e duas pastas de cálculo: a folha, com os 371 casos, e o **setor público**, com o exercício do município, a câmara e o Comprev.

A planilha 342 foi refeita com as 201 verbas.

# 5. O que ficou para depois

- **De você ou da equipe:** o PCASP Estendido 2027, o leiaute da matriz de 2027, a 12ª edição do MCASP e as tabelas de receita e de fontes.
- **Do cliente do setor público:** a lei de contribuição, a do teto e o estatuto. Sem a primeira, a folha dele não fecha.
- **Contador:** a C410 (imposto sobre valores de anos anteriores) e a C411 (parcela dos 65 anos na empresa pública). Sem a C410, a folha de anos anteriores não fecha.
- **Meu lado:** a segunda etapa da contabilidade pública, no documento 363.
- **Com a folha atual, até 15/01/2027:** o S-2206 da EC 141 dos empregados ativos.
- **Dirbi de novembro:** vence em 20/01/2027.
