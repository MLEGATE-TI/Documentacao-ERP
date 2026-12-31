# Consolidação da Revisão 108 — Documento 387

*Mlegate · ERP · Dicionário de dados · 29/12/2026*

*Você escreveu «seguir recomendacoes e consolidar» (D-N996 e D-N997).*

# 1. Resumo

A **revisão 108** aplica o documento 386: pós-emprego, ações a empregados, segmentos, partes relacionadas, lucro por ação e ANTT.

| Medida | Revisão 107 | Revisão 108 | Diferença |
|---|---|---|---|
| Entidades | 1.643 | **1.663** | +20 |
| Campos | 19.309 | **19.555** | +246 |
| Campos de referência (FK) | 4.933 | **4.987** | +54 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 425 | **425** | 0 |
| Tabelas físicas | 1.937 | **1.957** | +20 |
| Travas de vigência | 515 | **516**, em 511 tabelas | +1 |

- **Banco:** os scripts rodaram no PostgreSQL 16 sem erro. O teste de gravação fez **3.644 conferências, todas certas**.
- **SQL Server:** continua sem execução. O script só foi gerado.
- **Tudo nasce desligado.** Na companhia aberta, o ERP avisa se segmentos, partes relacionadas ou lucro por ação estiverem desligados.

# 2. O que entrou

| Assunto | O que mudou | Regras |
|----------------|--------------------------------------------|----------------|
| **Pós-emprego** | Plano, laudo do atuário e o mês a mês | ET2 a ET7 |
| **Ações a empregados** | Programa, promessa a cada pessoa e a despesa do mês | ET8 a ET10 |
| **Segmentos** | Montagem pelas dimensões que já existem e conciliação com o total | ET11 a ET15 |
| **Partes relacionadas** | Categoria no cadastro de vínculos, nota, remuneração dos diretores e aviso à CVM | ET16 a ET20 |
| **Lucro por ação** | Ações por classe, eventos, básico e diluído | ET21 a ET24 |
| **ANTT** | Livro da ferrovia, receita alternativa e envios | ET25 a ET31 |

# 3. A leitura do manual da ANTT

Como combinado na Q386-7, li no texto do [manual](https://www.gov.br/antt/pt-br/assuntos/ferrovias/manuais-das-ferrovias/arquivos/manual-de-contabilidade-3a-edicao-revisao-02.pdf) as instruções gerais (seção 5.3), o começo da seção 6 e o capítulo 7.

- **A exigência é ainda mais dura do que o resumo dizia.** O manual proíbe registro feito a partir de outro plano, balancete por migração de saldos e o uso de **vários planos de contas** ao mesmo tempo (itens 5.3.1 e 5.3.2).
- **O livro próprio continua sendo o melhor caminho para a Vale.** O [manual de fiscalização](https://www.gov.br/antt/pt-br/assuntos/ferrovias/manuais-das-ferrovias/arquivos/manual_de_fiscalizacao_13__edicao.pdf) da agência, de junho de 2026, cobra da Vale contas da ferrovia **«equivalentes à de uma empresa constituída»** (página 159, item 8). Ou seja, a ferrovia presta contas como se fosse uma empresa separada.
- **Como o ERP faz:** a conta da ANTT sai da regra do fato, no mesmo momento do lançamento da empresa. Nunca sai de conta convertida nem de saldo.
- **Risco que fica:** o texto não diz que o livro próprio é aceito. Virou a pergunta **C415**. O mais seguro é a ferrovia confirmar com a agência por escrito.

# 4. O que mudou desde a proposta

- **Correção da revisão 107:** eu tinha escrito que o bem que volta ao governo **nunca** é imobilizado. Está errado para algumas ferrovias. O manual da ANTT diz que a regra de concessão (ICPC 01) não se aplica aos contratos com as cláusulas da OCPC 05, item 55. Entrou um quarto modelo de concessão, e a regra VL16 foi corrigida. O contador escolhe, contrato por contrato.
- **Prazos dos relatórios da ANTT:** quatro dos cinco são anuais, até 15 de maio. O de custo com pessoal é trimestral, em 45 dias.
- **Taxas de depreciação:** a ferrovia usa as da agência (Resolução 4.540/2014). Taxa diferente, só com autorização.
- **Receita alternativa:** ganhou tabela própria, porque parte dela é recolhida ao governo até o fim do mês seguinte.
- **São 20 tabelas**, e não 18: a proposta não contava o cadastro do livro nem a receita alternativa.

# 5. O que depende de alguém

- **Contador:** C415, nova (o livro próprio da ferrovia).
- **Equipe:** o plano de contas da ANTT em planilha. O manual traz mais de mil contas de 3º grau, algumas já desativadas.
- **Equipe:** as taxas da Resolução 4.540/2014 e o formato do arquivo do SIREF. Até lá, o ERP gera a planilha no modelo do manual.
- **Vale:** as notas 14 a 34 das demonstrações de 2025.

# 6. O pacote para a equipe

O **DDL-Revisao108.zip** traz os scripts e duas pastas novas:

- `carga_etapa4`: 7 parâmetros, 9 obrigações com prazo e o tipo de depreciação da ANTT.
- `calculadora_etapa4`: os exemplos do documento 386, mais 45.000 conferências sorteadas.

# 7. O que vem depois

- **Etapa 5** do documento 371: custos públicos, consórcios e os outros roteiros do setor público (Q386-9).
- **Até 31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** receita de dezembro de quem entra no Simples, e a Dirbi de novembro.
