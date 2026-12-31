# Consolidação da Revisão 95 — Documento 354

*Mlegate · ERP · Dicionário de dados · 24/12/2026*

*Você escreveu «seguir com as orientacoes consolidar e proximo passo» (D-N946).*

# 1. Resumo

A **revisão 95** aplica o documento 353: o Decreto 13.194 (CBS) e a Resolução CGIBS 23 (IBS).

| Medida | Revisão 94 | Revisão 95 | Diferença |
|---|---|---|---|
| Entidades | 1.423 | **1.424** | +1 |
| Campos | 16.810 | **16.848** | +38 |
| Campos de referência (FK) | 4.292 | **4.297** | +5 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 412 | **412** | 0 |
| Tabelas físicas | 1.717 | **1.718** | +1 |
| Travas de vigência | 470 | **470**, em 465 tabelas | 0 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **2.969 conferências, todas certas**.
- **Carga dos vencimentos:** gravada numa cópia do banco, sem erro.
- **SQL Server:** continua sem execução. O script só foi gerado.

# 2. O que entrou

| Assunto | O que mudou |
|------------|---------------------------------------|
| **Vencimento do IBS e da CBS** | Último dia útil do mês seguinte, com o feriado da cidade da matriz. Os arranjos de cartão têm datas próprias |
| **Imóveis** | Alíquota do dia da venda, sinal, caução, torna em bens ou serviços, redutor com valor estimado e o recálculo no fim da obra |
| **Créditos** | A antecipação de cartão segue o que o fornecedor pagou. Doação recebida não dá crédito. A securitização dá crédito a quem cede |
| **Simples** | O ressarcimento de um dos dois tributos já trava a volta |
| **Cooperativa** | Opção até 30/11 |
| **Zona Franca, automotivo e DeRE** | Os ajustes do documento 353 |

As regras RG1 a RG11 estão no arquivo 10, anexo 71.

# 3. As datas, conferidas

Fiz a conta dos doze meses de 2027, com a matriz em São Paulo. A planilha está no pacote. Alguns exemplos:

| Mês | Regra geral | Emissor, dias 1 a 15 | Emissor, dia 16 ao fim |
|---|---|---|---|
| **Janeiro** | 26/02/2027 | 22/01/2027 | 23/02/2027 |
| **Fevereiro** | 31/03/2027 | 23/02/2027 | 23/03/2027 |
| **Março** | 30/04/2027 | 23/03/2027 | 23/04/2027 |
| **Novembro** | 30/12/2027 | 23/11/2027 | 22/12/2027 |

**O feriado de 25 de janeiro, em São Paulo, muda duas datas:** a credenciadora sem contrato direto passa de 25/01 para 26/01, em 2027 e em 2028.

**Leitura minha:** 31/12 conta como dia sem expediente bancário. Por isso novembro vence em 30/12.

# 4. O que ficou de fora

Os dois assuntos da Q353-5 estão no documento 38, à espera de um cliente que precise: a venda com imposto suspenso para exportador do agro e o programa de pontos vendidos.

# 5. O pacote para a equipe

O arquivo **DDL-Revisao95.zip** traz os scripts do banco e a pasta nova **carga_vencimento**. As outras pastas seguem iguais.

# 6. O que ficou para depois

- **Meu lado:** os trabalhadores sem vínculo e a segurança do trabalho, no documento 355.
- **Contador:** quem entrega a Dirbi de novembro, que vence em 20/01/2027. E se houve em 2026 perda ou crédito presumido que pedia evento.
- **Equipe:** a tabela oficial de alíquotas da CBS, os dois manuais do Split Payment e o `teste_vigencia_sqlserver.sql` num banco de teste.
