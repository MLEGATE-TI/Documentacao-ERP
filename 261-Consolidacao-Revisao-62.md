# Consolidação da Revisão 62 — Documento 261

*Você escreveu **«consolidar»**. Apliquei ao dicionário o **desenho da folha processada fora do ERP do documento 259, versão 6**: o arquivo de **verbas** (o código da verba vem no S-1200 ou no layout de importação), a **pendência de classificação** da verba nova (o contador decide o que contabiliza), o **layout de importação configurável** (separador de qualquer caractere, valor fixo do contador para o campo obrigatório que não vem no arquivo) e o **de-para da empresa**. Entraram também o **campo `ID_Lote_Contabil`** e o valor **`folha_externa`** em `Mov_Lote_Lancamento.Origem_Tipo`, que você aprovou na Q259-7. Resultado: **1.288 entidades e 15.164 campos**. **Atualização (30/11/2026, depois da consolidação):** você respondeu «seguir recomendações» às Q259-8, Q259-11, Q259-13 e Q259-14 (documento 259, versão 8, D-N716): **nenhuma mudança de entidade nem de campo**; fica proposto para o próximo «consolidar» **1 valor de Carga** (`notificacao_pendencia_verba_folha_externa`), à espera da Q259-15.*

*Atualização (30/11/2026, documento 259, versões 9 e 10, D-N717 e D-N718): você observou que a verba pode gerar **1 ou n lançamentos** e que as chaves variam entre contas de **ativo/passivo** e de **resultado**; o desenho aplicado nesta revisão mudou em dois pontos (a R20 gerava um par por verba; o `ID_Lote_Contabil` do lote não cabia). **Isso foi aplicado na revisão 63 (documento 262):** 1.289 entidades, 15.168 campos e 3.846 referências. Esta revisão 62 segue como foi entregue (1.288 / 15.164 / 3.844).*

Mlegate · Alberto Beyeler · Novembro de 2026

# 1. Resumo

| **Medida** | **Revisão 61** | **Revisão 62** | **Diferença** |
|---|---|---|---|
| Entidades | 1.282 | **1.288** | +6 (todas em Folha & RH) |
| Campos | 15.100 | **15.164** | +64 (61 das seis entidades novas e 3 campos novos em entidades que já existiam; os valores novos de enumeração não contam como campo) |
| Campos de referência (FK) | 3.823 | **3.844** | +21 |
| Entidades mestres (com vigência) | 277 | 277 | 0 (nenhuma das seis tem vigência) |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 |
| Tabelas físicas (DDL) | 1.559 | **1.565** | +6 |
| Chaves estrangeiras (DDL) | 4.100 | **4.121** | +21 |
| Índices (DDL) | 4.192 | **4.211** | +19 |
| Comentários (DDL) | 12.791 | **12.847** | +56 |
| Comandos do T-SQL | 22.643 | **22.745** | +102 |
| Revisão dos módulos | Folha & RH 33, Fase 0 102 | Folha & RH **34**, Fase 0 **103** (Contas a Pagar/Receber continua na 33 e Tesouraria na 15) | |

O DDL foi executado em ordem, em PostgreSQL 16, sem erro (1.565 tabelas, 4.121 chaves estrangeiras, 12.847 comentários). O T-SQL foi só lido (contagem de comandos), não executado num SQL Server. A auditoria fechou com **0 achados em aberto**, sem acrescentar nenhuma entidade à lista de aceitos de propósito.

# 2. O que entrou

As seis entidades ficaram no módulo **Folha & RH** (anexo, seção 34), na onda 6 do DDL, e **nenhuma tem vigência**.

| **Entidade** | **Campos** | **O que é** | **Decisões** |
|---|---|---|---|
| **`Mov_Rh_Folha_Externa_Verba`** | 15 | As **verbas da folha externa**, uma linha por colaborador e verba, do **XML do S-1200** ou do arquivo de colunas. A contabilização é **por verba** e o **contador decide o que se contabiliza**; a verba **não gera título** (o título nasce do arquivo de pagamentos) e o detalha. `ID_Verba` fica vazio enquanto a verba está em pendência | D-N712, D-N713; R16 a R20 |
| **`Mov_Rh_Folha_Externa_Verba_Dimensao`** | 3 | As **dimensões** de cada linha de verba (centro de custo, unidade de negócio ou outra), no formato de `Mov_Lancamento_Dimensao` | D-N712, D-N713; R22 |
| **`Mov_Rh_Folha_Externa_Verba_Pendencia`** | 12 | A **pendência de classificação** da verba nova: o ERP **pergunta ao contador** se contabiliza e como; o lote espera em `aguardando_classificacao` e segue sem reenviar o arquivo | D-N713, D-N714; R17 e R23 |
| **`Cad_Rh_Folha_Externa_Layout`** | 13 | O **layout de importação** da empresa por tipo de arquivo (verbas, pagamentos ou CSV do FGTS): delimitado ou posicional, **separador de qualquer caractere**, delimitador de texto, decimal, data, codificação e cabeçalho | D-N712, D-N713; R21 |
| **`Cad_Rh_Folha_Externa_Layout_Coluna`** | 10 | **Onde achar cada campo do ERP** no arquivo (nome, ordem, posição) ou o **valor fixo definido pelo contador**; todo campo obrigatório tem coluna ou valor fixo, nunca os dois e nunca nenhum | D-N713, D-N714; R21 e R23 |
| **`Cad_Rh_Folha_Externa_De_Para`** | 8 | O **de-para da empresa** (filial, centro de custo, unidade de negócio, tipo de folha e natureza da folha para os do ERP) | D-N713; R22 |
| **Total** | **61** | | |

| **Mudança em entidade que já existia** | **O que entrou** |
|---|---|
| **`Mov_Rh_Folha_Externa_Lote`** (16 para **18** campos) | **`ID_Lote_Contabil`** (o lote contábil de entrada; aprovado na Q259-7 d) e **`ID_Layout`** (o layout com que o arquivo foi lido); `Formato_Arquivo` ganha **`xml_s1200` e `csv_verbas`**; `Situacao` ganha **`aguardando_classificacao`** |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia`** | `Codigo_Ocorrencia` ganha **quatro valores**: `filial_nao_encontrada`, `dimensao_nao_encontrada`, `dimensao_obrigatoria_ausente` e `valor_nao_mapeado` |
| **`Mov_Rh_Folha_Externa_Pagamento`** (13 para **14** campos) | **`ID_Filial`**: a filial que o arquivo de pagamentos informa; vazio vale a filial atual do vínculo |
| **`Mov_Lote_Lancamento.Origem_Tipo`** (Fase 0) | Novo valor **`folha_externa`** (o lote contábil de entrada da folha externa; `ID_Origem` = o lote importado) |

# 3. O que não entrou

- **`Cad_Rh_Verba.Natureza_Titulo_Retida`**, que a versão 4 propunha, **caiu** (o contador decide o que contabiliza e o título nasce do arquivo de pagamentos); o `Cad_Rh_Verba` **não mudou**.
- **As contas do lançamento de entrada** (**C376**): só **proposta** no documento 259, **não** escrita no documento 188. A **C375** (FGTS) também continua só proposta no documento 252.
- **Os documentos 08 e 10** sobre o princípio «o nascimento do título não lança» (R14): a exceção do modo externo **ainda não foi escrita neles**; entra com o Motor de Regras quando o contador responder a C376.
- **O documento 252:** o CSV do FGTS passa a ser configurável (seção 3.8 do documento 259), mas o texto do documento 252 **não foi editado**.
- **Todo o resto do documento 254:** as 37 perguntas abertas por banco continuam fora do dicionário, e a **carga do mapa de ocorrências da Caixa não foi feita**.

# 4. A Carga

**Não há Carga62.** Os layouts padrão de fábrica da Q259-12 (e) são **cadastro do usuário**, como o de-para e as pendências. As seis tabelas entram vazias.

# 5. Leituras minhas e limites do que apliquei

- **O que apliquei sem resposta completa:** a **Q259-8 (b e c)**, a **Q259-11 (b, c e d)**, a **Q259-13** e a **Q259-14** seguem abertas. Apliquei a **estrutura** (entidades e campos), que não depende delas; as respostas mudam **comportamento** (por exemplo, barrar o lote ou usar a dimensão do vínculo, quem fixa o valor do layout) e, se mudarem estrutura, entram num próximo «consolidar».
- **Módulo das entidades:** pus as **seis em Folha & RH**, ao lado do lote da folha externa.
- **Regras de validação não são restrição de tabela:** um layout ativo por empresa e tipo de arquivo, «coluna ou valor fixo, nunca os dois», o separador de um só caractere, a exclusividade entre `Competencia` e `Ano_Referencia` e o hash do lote são **regras do ERP**; o banco de dados não as impõe.
- **O assistente que detecta o separador** é regra minha (contar o caractere por linha); **não tenho amostra real** (Q259-8 b), então a sugestão é conferida pelo usuário.
- **T-SQL:** só lido, não executado; a primeira execução num SQL Server é da equipe (documento 31, seção 4).

# 6. O que fica aberto

- **Você:** a **Q259-15** (documento 259; as Q259-8, Q259-11, Q259-13 e Q259-14 foram respondidas depois da consolidação), as 37 perguntas do envio bancário, por banco, no documento 254 (inclusive a Q250-76 a, c, d, a Q250-56 b e c e a Q250-75) e os demais itens do documento 38.
- **Contador:** a **C374** (FGTS Digital), no documento 188, e as propostas **C375** e **C376**, que ainda não foram escritas.
- **Meu lado:** nada pendente de desenho; falta só o que depende das suas respostas.

Próximos números: D-N720, contador C375 (proposta no documento 252) e C376 (proposta no documento 259), documento 259 (R28 e Q259-17), R159 (do documento 250), Q250-79, Q252-12, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.57.
