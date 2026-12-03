# Consolidação da Revisão 63 — Documento 262

*Você escreveu **«consolidar»**. Apliquei ao dicionário o **desenho do documento 259, versão 10**, com as suas respostas **«Q259-15 e Q259-16, seguir com as recomendações»** (D-N717 e D-N718): a verba da folha gera **1 ou n lançamentos**, cada perna acha a **conta com a sua chave** (resultado e ativo/passivo), cada linha de lançamento recebe **só as dimensões da conta dela**, o lote contábil da folha externa é **um por filial** e o `Contabilizavel` da verba passa a ser **opcional** (vazio = ainda não parametrizada). **O dicionário passou de 1.288 entidades e 15.164 campos para 1.289 entidades e 15.168 campos**, com **3.846 referências**. A **C376** está escrita no documento 188. Houve **Carga** (2 valores). O DDL foi executado em PostgreSQL 16 sem erro.*

Mlegate · Alberto Beyeler · Novembro de 2026

# 1. Resumo

| **Medida** | **Revisão 62** | **Revisão 63** | **Diferença** |
|---|---|---|---|
| Entidades | 1.288 | **1.289** | +1 (`Cad_Conta_Contabil_Dimensao`, Fase 0) |
| Campos | 15.164 | **15.168** | +4 (+3 da entidade nova, +1 em `Cad_Motor_Regra_Resultado`, +1 em `Cad_Motor_Regra_Criterio`, −1 em `Mov_Rh_Folha_Externa_Lote`) |
| Campos de referência (FK) | 3.844 | **3.846** | +2 (+2 da entidade nova, +1 em `Cad_Motor_Regra_Criterio`, −1 em `Mov_Rh_Folha_Externa_Lote`) |
| Entidades mestres (com vigência) | 277 | 277 | 0 |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 (2 valores novos em domínios abertos, na Carga63) |
| Tabelas físicas (DDL) | 1.565 | **1.566** | +1 |
| Chaves estrangeiras (DDL) | 4.121 | **4.123** | +2 |
| Índices (DDL) | 4.211 | **4.211** | 0 |
| Comentários (DDL) | 12.847 | **12.851** | +4 |
| Comandos do T-SQL | 22.745 | **22.752** | +7 |
| Revisão dos módulos | Fase 0 103, Folha & RH 34 | Fase 0 **104**, Folha & RH **35** (Contas a Pagar/Receber continua na 33 e Tesouraria na 15) | |

O DDL foi executado em ordem, em PostgreSQL 16, sem erro (1.566 tabelas, 4.123 chaves estrangeiras, 12.851 comentários). O T-SQL foi só lido (contagem de comandos), não executado num SQL Server. A auditoria fechou com **0 achados em aberto**, sem acrescentar entidade aos aceitos de propósito.

# 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **`Cad_Conta_Contabil_Dimensao`** (**entidade nova**, Fase 0; 3 campos, sem vigência) | As **dimensões que a conta recebe** e se cada uma é **obrigatória** ou **só aceita**. Vale a **união** com `Cad_Conta_Contabil.ID_Dimensao_Abertura_Obrigatoria`, que **não saiu** (a folha do ERP usa). Dimensão que o arquivo traz e a conta não recebe é **descartada** nessa linha; a que a conta exige e o arquivo não traz **barra o lote** | D-N717, D-N718; R26 |
| **`Cad_Motor_Regra_Resultado`** (6 para **7** campos; +1 valor) | **`Numero_Lancamento`** (opcional; vazio vale 1): os resultados com o mesmo número formam **um lançamento**; a regra pode ter **n lançamentos**, sem teto. Valor novo **`percentual_lancamento`** em `Tipo_Resultado` (vazio vale 100%) | D-N717, D-N718; R24 e R25 |
| **`Cad_Motor_Regra_Criterio`** (7 para **8** campos) | **`ID_Dimensao`**: quando o critério é `dimensao_contabil` (valor da Carga63), qual dimensão é a chave. A **conta de resultado** pode depender de **verba + centro de custo**, e a de ativo ou passivo só da verba | D-N718; R25 |
| **`Mov_Rh_Folha_Externa_Lote`** (18 para **17** campos) | **Saiu `ID_Lote_Contabil`**: o lote contábil é **um por filial** e o campo só guardava um. A ligação é a que já existia (`Mov_Lote_Lancamento.Origem_Tipo` = `folha_externa` e `ID_Origem`) | D-N718; R27 |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia`** | `Codigo_Ocorrencia` ganha **`conta_nao_resolvida`** (perna sem conta no Motor de Regras: o lote não confirma) | D-N718; R25 |
| **`Cad_Rh_Verba`** | **`Contabilizavel` passa a opcional**: vazio = verba ainda não parametrizada; **verdadeiro exige ao menos 1 lançamento completo**; falso não lança. **Nenhum campo novo** | D-N718 (Q259-16 g) |
| **`Mov_Lote_Lancamento.ID_Origem`** (Fase 0) | Descrição: vários lotes contábeis (um por filial) apontam para o mesmo lote importado; o cancelamento estorna todos | R27 |

# 3. O que não entrou

- **`Cad_Conta_Contabil.ID_Dimensao_Abertura_Obrigatoria` não saiu** (a folha do ERP usa; a união com a entidade nova vale).
- **As contas, os lançamentos e as regras da verba**: são do contador (**C376**, escrita no documento 188); a **C375** (FGTS) continua só proposta no documento 252.
- **Os documentos 08 e 10** sobre o princípio «o nascimento do título não lança» (R14): a exceção do modo externo **ainda não foi escrita neles**; entra com o Motor de Regras quando o contador responder a C376.
- **Documentos 252 e 254:** o texto do 252 não foi editado; as 37 perguntas por banco do 254 continuam fora do dicionário.

# 4. A Carga

**Há a Carga63, com 2 valores** em domínios abertos de `Cad_Classe_Sistema`: **`notificacao_pendencia_verba_folha_externa`** em `tipo_notificacao_sistema` (e-mail da pendência de verba, R17) e **`dimensao_contabil`** em `campo_criterio_regra` (a dimensão como chave da regra, R25). Os valores de enumeração `percentual_lancamento` e `conta_nao_resolvida` são da própria entidade, não de carga.

# 5. Leituras minhas e limites do que apliquei

- **Regras de validação não são restrição de tabela:** o percentual maior que zero, o número do lançamento com débito **e** crédito, «um lote contábil por filial», «verba contabilizável com ao menos 1 lançamento completo» e o arredondamento (o centavo de diferença vai para a maior linha da perna de resultado) são **regras do ERP**; o banco de dados não as impõe.
- **A resolução por perna** (a regra mais específica **que tem aquele resultado** vence, perna a perna) vale para a Área de Negócio `folha_pagamento`; **outras áreas não mudam**. A regra antiga, com um par, continua válida como lançamento 1.
- **`Contabilizavel` opcional:** na folha do ERP, a verba com o campo vazio **não entra na apuração** até o contador classificá-la (leitura minha; o documento 259 fala da folha externa).
- **T-SQL:** só lido, não executado; a primeira execução num SQL Server é da equipe (documento 31, seção 4).

# 6. O que fica aberto

- **Você:** a **amostra do arquivo da folha** (Q259-8 b; não bloqueia), as 37 perguntas do envio bancário, por banco, no documento 254 (inclusive a Q250-76 a, c, d, a Q250-56 b e c e a Q250-75) e os demais itens do documento 38. **O documento 259 não tem pergunta aberta.**
- **Contador:** a **C374** (FGTS Digital) e a **C376** (folha externa), no documento 188; a **C375** (FGTS) é só proposta.
- **Meu lado:** a proposta de importação do **S-1010** (cadastrar as verbas de uma vez), que desenho depois.

*Atualização (01/12/2026): a **revisão 64** (documento 264, D-N724) aplicou a proposta do S-1010 (documento 263): 8 valores de enumeração, sem mudança nos números (1.289 / 15.168 / 3.846). Esta revisão 63 segue como foi entregue.*

Próximos números: D-N725, contador C375 (proposta no documento 252) e C377, documento 259 (R28 e Q259-17), R159 (do documento 250), Q250-79, Q252-12, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.56.
