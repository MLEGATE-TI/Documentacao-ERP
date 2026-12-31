# Consolidação da Revisão 111 — Documento 397

*Mlegate · ERP · Dicionário de dados · 29/12/2026*

*Você escreveu «não tenho o orgão, seguir com as recomentacoes e consolidar» (D-N1015 e D-N1016).*

# 1. Resumo

A **revisão 111** aplica os documentos 395 e 396: licitações, contratos públicos e envio aos tribunais de contas de São Paulo, Minas Gerais e Rio de Janeiro. Como ainda não há órgão público como cliente, **tudo nasce desligado**.

| Medida | Revisão 110 | Revisão 111 | Diferença |
|---|---|---|---|
| Entidades | 1.735 | **1.794** | +59 |
| Campos | 20.350 | **21.108** | +758 |
| Campos de referência (FK) | 5.198 | **5.387** | +189 |
| Entidades mestres | 294 | **294** | 0 |
| Domínios | 425 | **433** | +8 |
| Tabelas físicas | 2.029 | **2.088** | +59 |
| Travas de vigência | 526 | **534**, em 529 tabelas | +8 |

- **PostgreSQL:** os scripts rodaram sem erro. O teste de gravação fez **3.958 conferências, todas certas**.
- **SQL Server e Oracle:** só gerados, com a escrita conferida. Nenhum dos dois foi executado.
- **Classes em C#:** são 2.088, sem diferença com o banco.

# 2. O que entrou

| Assunto | O que mudou | Regras |
|----------------|--------------------------------------------|----------------|
| **Órgão público** | Do pedido da área à punição do fornecedor, com ata, contrato, medição e serviço contínuo | LI1 a LI45 e LI54 a LI76 |
| **Guarda, emergência e fiscalização** | Prova, prazo, lista de documentos e pedidos do tribunal | LI46 a LI53 e LI77 a LI86 |
| **Tribunais de contas** | Prazos de SP, MG e RJ e parte dos leiautes | LI87 a LI106 |
| **Empresa que vende ao governo** | Certidões, disputa, ata e empenho recebido | LV1 a LV12 |
| **No que já existia** | 6 campos no empenho e na cotação, e o cadastro de leiautes mais largo | |

A parte da **empresa que vende ao governo** serve a qualquer cliente seu e não depende de órgão público.

# 3. O que ainda falta

| **O quê** | **Quem** |
|--------------------------------------------------|------------------------------|
| Baixar os leiautes do Audesp, do Sicom e do Sigfis (documento 396, seção 6) | **Você** |
| Fechar os arquivos de envio e desenhar os da contabilidade e da folha | Eu, com os leiautes |
| Valores de 2027 da Lei 14.133: não achei o ato | Equipe, a partir de 01/01/2027 |
| Credenciamento da Mlegate no PNCP | Você, quando houver cliente |
| Testar com um órgão de verdade | Quando houver cliente |

Leiaute novo entra como **carga**, sem mudar o programa.

# 4. O que depende do contador

Entrou no documento 188 a **C420**: os lançamentos do contrato público e a conta vinculada da terceirização. A garantia e a caução **já saíram da pergunta**: o [manual contábil do MPU](https://www.mpu.mp.br/legislacao/contabilidade/mpu-contabil/02-00-2013-registros-contabeis/0208-garantias-de-contratos-publicacao.pdf), de 31/03/2026, dá o débito e o crédito. Só importa quando houver órgão público.

# 5. O pacote para a equipe

O **DDL-Revisao111.zip** substitui o DDL-Revisao110. Traz as pastas `carga_licitacao`, `carga_tribunais` e `calculadora_licitacao`.

# 6. O que vem depois

- **Q394-1**, ainda aberta: a incorporadora financia o comprador direto depois da chave?
- **Até 31/12/2026:** contar o estoque para o crédito da CBS e corrigir os erros de nota já avisados.
- **Até 15/01/2027:** pedido do crédito do Mover, para quem usa, e o S-2206 da EC 141, pela folha atual.
- **Até 20/01/2027:** receita de dezembro de quem entra no Simples, e a Dirbi de novembro.
