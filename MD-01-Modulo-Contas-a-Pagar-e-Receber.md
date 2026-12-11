# MD-01 Módulo Contas a Pagar e Receber (Y520 gerado na origem, mapa de sugestão da natureza, limite do cartão e da moeda, data da operação, tipo da baixa, encontro de contas e transação de cartão): destino MD-01

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e, depois dos módulos MD-02, MD-03, MD-05, MD-06 e MD-07, entreguei o **MD-01**. Ele reúne os **seis documentos** do plano para este assunto, **inteiros e sem alteração**: **100** (o Y520 da ECF gerado na origem pelo contas a pagar e a receber, versão 14), **102** (o mapa de sugestão da natureza da operação), **110** (o limite de R$ 120.000 do cartão e da moeda no Y520), **111** (a data da operação, o ano do Y520 e o tipo da baixa), **114** (o lançamento contábil do encontro de contas) e **177** (a transação de cartão e as sete datas). **As decisões dos seis já estão no dicionário** (seção 3.2); **não há pergunta de desenho aberta com você** (seção 4). **Nada foi aplicado ao dicionário agora** (revisão 74) e os documentos de origem **não mudaram**. Os documentos **100, 102, 110, 111 e 114 vieram da cópia do repositório `Documentacao-ERP` no seu computador** (versões 14, 6, 9, 15 e 2, conforme o título e a faixa de cada um); o 177 já estava na sessão. As entidades de moeda e título em moeda (documentos 101, 103 a 107, 112, 119 a 121, 124 e 129) **não estão** aqui: são do MO-16.*

*Este destino tem **1 volume** (os seis documentos somam cerca de 132 KB).*

# 1. Resumo

É o **módulo que liga o contas a pagar e a receber à ECF, à contabilidade e ao 1601**, em quatro assuntos. **(1) O Y520 gerado na origem** (100, 102 e 110): em vez de importar o registro, o ERP **captura os dados no pagamento ou recebimento com não residente** e **gera o Y520 sozinho**, com a classificação por natureza e forma, o **contador podendo complementar** por lançamento ou por importação, e o mapa que **sugere** a natureza ao financeiro. **(2) A data e a base do Y520, e o tipo da baixa** (111): a data da operação é a **do dinheiro que saiu ou entrou**; toda baixa tem um **tipo**, cadastrável, **com ou sem movimentação financeira**, e uma **base por bloco**. **(3) O encontro de contas** (111 e 114): lançado como **uma baixa de tipo encontro em cada título**, com **um lote só**. **(4) A transação de cartão** (177): uma entidade com as **sete datas** da operação, ligada à nota e à baixa, que o 1601 usa pela data da autorização.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Módulo.** O plano 289 liga este destino aos motores nº 33, 34 e 36 do inventário (documento 246: títulos a pagar e a receber, conciliação bancária e cobrança, os três como **Completo**). Os percentuais **não foram recalculados** por esta reunião |
| **Origens** | **6 documentos inteiros**: 100, 102, 110, 111, 114 e 177 (cerca de 132 KB) |
| **No dicionário** | **Aplicado**, nas **revisões 21** (100 e 102; documento 108), **22** (110 e 111; documento 113), **23** (114; documento 117), **34** (177; documento 186) e **35** (a volta do corte do Y520; documento 195) (seção 3.2). A seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao módulo** | **5**, com **53 campos** e **13 chaves estrangeiras** (medido na revisão 73; seção 3.1), em quatro grupos. **As três entidades do Y520 e as de título, baixa e moeda estão contadas em outros destinos** (seção 3.1) |
| **Perguntas em aberto para você** | **Nenhuma de desenho que eu tenha achado.** As perguntas de desenho dos seis documentos aparecem **respondidas** nas faixas de abertura e no 14 (a última, a Q177-E2, em 01/12/2026, D-N725). **Fica uma pergunta de conferência com a equipe**, a **Q177-E1** (o arquivo da credenciadora e o TEF trazem as sete datas?), **sem bloquear**. **Duas perguntas de envio à Receita** (Q100-16 e Q110-7) **não têm registro de envio** que eu tenha achado (seção 4) |
| **Perguntas para o contador** | No documento 188: a **C63** (o lançamento do encontro de contas), a **C65** (o corte de R$ 120.000 do Y520), a **C66** (o encontro com não residente no Y520 e a forma), a **C67** (o estorno em ano diferente), a **C72** (as linhas de partida do mapa de natureza) e a **C206** (a venda parcelada no 1601) |
| **Decisões** | Documento 14: **D-N345 e D-N347** (100 e 102), **D-N352, D-N353, D-N354 e D-N356** (110 e 111), **D-N357 e D-N358** (113 e 114), **D-N369** (a Q102-5 e a Q102-6), **D-N485, D-N495 e D-N499** (177) e **D-N504, D-N507 e D-N522** (a volta do corte do Y520), **D-N725** (a Q177-E2) |
| **O que não está pronto** | **As linhas de partida do mapa de natureza** (o mapa vai sem carga), **a confirmação do contador** sobre o corte e a data da operação, **a base de conhecimento** que alimenta o mapa (Q123-3, que não li) e **a tela e o código** |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início, das tabelas-resumo, das perguntas e das decisões dos seis documentos. **Não conferi linha a linha** as tabelas de campos, as regras do documento 100 (a seção 7), as linhas de partida do documento 102, os exemplos numéricos do 114 nem a tabela de 675 linhas das naturezas. **Vale o texto das origens** e, onde houve resposta sua depois, o documento 14.*

## 2.1 O Y520 gerado na origem (documentos 100, 102 e 110)

Você pediu para mudar a estrutura do Y520: em vez de **importar o registro**, o ERP **captura no pagamento ou recebimento com não residente** o que o registro exige e **gera o Y520**. Suas respostas (22/10/2026): o contador pode **incluir o que não veio do contas a pagar e a receber**, por lançamento ou por **importação complementar**, e o ERP **mostra o que foi gerado e o que foi importado** (o consolidado guarda três valores por linha: baixas, lançamento do contador e importado). O **não residente** e o **país** (código Siscomex) ficam **no cadastro do participante**. O valor é **o líquido que entrou na conta do beneficiário**: valor baixado, menos desconto, mais juros e multa, **menos a retenção**. A tabela de naturezas é a **do programa da ECF** (675 linhas, 599 códigos de 5 posições; **139 vigentes** para a ECF de 2026). O **financeiro pré-classifica** e o **contador corrige**. O **adiantamento** entra como pagamento **na data em que o dinheiro saiu**, e o título leva ao Y520 só o que sobrou a pagar em dinheiro. O estorno e a devolução ou o cancelamento de adiantamento **reduzem** o pagamento (classificação negativa).

O **mapa de sugestão** (102) é a **opção C**, por critérios e com vigência (`Cad_Natureza_Operacao_Sugestao`), **sem a faixa de US$ 50.000**, que você tirou em 22/10/2026: o mapa **só sugere**, nunca grava sozinho nem bloqueia, e o histórico do participante vale **antes** do mapa. **O dicionário não traz linhas de partida** (D-N347; Q102-7 respondida: não há tabela pronta de NBS para natureza).

## 2.2 O limite de R$ 120.000 do cartão e da moeda (documentos 110, 100 e as decisões posteriores)

*Esta é a parte que **mais mudou depois dos documentos**.* O documento 110 estudou o limite de R$ 120.000 (a regra 7 do 100) e, em 26/10/2026, você decidiu que **todo pagamento ou recebimento com não residente vai ao Y520, de qualquer valor, com a forma real** (D-N356): o valor `abaixo_do_limite` **saiu** de `Mov_Ecf_Y520_Linha.Situacao` na revisão 22. **Em 09/11/2026 você respondeu à Q188-1: «respeitar o que está no manual: abaixo de R$ 120.000 não detalhar, a partir deste valor detalhar»** (D-N504), e aprovou a aplicação (Q188-3, D-N507). **Essa decisão substitui a D-N356**: o corte do manual **voltou**, e a revisão 35 (D-N522, documento 195) **devolveu o valor `abaixo_do_limite`** e acrescentou o `limite_moeda_exterior_anual` à descrição do parâmetro. **Os textos dos documentos 100 e 110 que dizem que o valor «saiu» descrevem a revisão 22**, e não o dicionário de hoje. Pelo D-N504, o corte vale para **cartão e moeda**; câmbio, transferência internacional em reais e depósito ou recursos no exterior saem sempre; a forma continua guardada em toda baixa.

## 2.3 A data da operação, o ano do Y520 e o tipo da baixa (documento 111)

A **data da operação** do Y520 é **a data em que o dinheiro saiu ou entrou** (na baixa automática, a `Data_Ocorrencia` do retorno; na manual, a `Data_Baixa`); o **ano** é o da **ECF cujo período contém a data**; o **estorno** entra na data do próprio estorno; a operação lançada **depois** que o Y520 do ano foi gerado **só avisa** o contador. **Toda baixa de título leva um tipo**, **cadastrável e único para o grupo** (Q111-15): `Cad_Tipo_Baixa` (com o indicador de movimento financeiro: sempre, nunca ou variável) e `Cad_Tipo_Baixa_Bloco` (uma linha por tipo e por bloco, com a **base**: não entra, valor financeiro ou valor bruto). **Só entra no Y520 o tipo com movimentação monetária** (Q111-7).

## 2.4 O encontro de contas (documentos 111 e 114)

O encontro é lançado como **uma baixa de tipo encontro em cada título**, cada uma pelo valor do seu título, amarradas pelo `ID_Encontro`; `Mov_Titulo_Encontro_Contas` continua como agrupador e ganha o valor, o sentido e a conta da **diferença em dinheiro**, que vai ao banco ou ao caixa, **não a uma terceira baixa**. No Y520 entra **o valor integral de cada título**, mesmo com a transferência reduzida ou zero. O documento 114 fixou que o encontro tem **um lote só**, compartilhado por ele e pelas suas duas baixas (`Mov_Titulo_Baixa.ID_Lote` aponta o lote do encontro). Em título em moeda, a **variação cambial realizada** entra em **lote à parte** (`variacao_cambial`), contra o banco, e as duas baixas levam **a mesma taxa**. O valor `encontro_contas` entra em `Mov_Lote_Lancamento.Origem_Tipo`. A **retenção na fonte** do título a pagar é feita também na baixa de encontro, e o contador confirma de onde sai o valor (C63).

## 2.5 A transação de cartão e as sete datas (documento 177)

A operação com cartão tem **sete datas** (venda, autorização, captura, fechamento do lote, prevista de repasse, crédito ou liquidação e fatura do cliente). Você escolheu **uma entidade nova de transação**, com cada data **com origem nas existentes**: **três já têm casa** (a venda na nota, a prevista de repasse no vencimento do título e o crédito na data da baixa pela regra do Y520) e **quatro** viram campo na transação (`Data_Autorizacao`, `Data_Captura`, `Data_Fechamento_Lote` e `Data_Fatura_Cliente`; `Data_Venda` só quando **não há nota**). A transação se liga **pelos dois lados**: `ID_Transacao_Cartao` no pagamento da nota e na baixa. **O 1601 passa a usar `Data_Autorizacao` e `Valor_Bruto`** (o total, sem as parcelas), **no lugar da `dPag` da nota**. Uma autorização pode pagar vários documentos (Q177-E2, D-N725). Há **3 avisos do Motor**, sem bloqueio.

## 2.6 Regras que valem para o módulo inteiro

- **O ERP avisa e não bloqueia** (a sugestão da natureza, a operação fora do ano gerado, as datas do cartão fora da ordem).
- **O que se deriva não se grava:** a data do crédito do cartão e a prevista de repasse **não têm campo**; saem da baixa e do vencimento.
- **O contador pode corrigir e complementar** o que o financeiro classificou, e o ERP mostra **a origem de cada valor** do Y520.
- **Fora do módulo:** o título, a baixa e a moeda em si (MO-16), o Y520 consolidado e a ECF (MO-09), a retenção e o Reinf (MO-13) e a nota fiscal e o seu pagamento (MO-05).

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao módulo (medido na revisão 73)

O critério é meu: contei **as entidades que os seis documentos criam (ou, no caso do encontro de contas, que eles reformam) e que não foram contadas em outro destino**. **Fora da contagem:** **as entidades que os documentos criam ou alteram e que estão contadas em outro destino**: no **MO-09**, `Mov_Ecf_Operacao_Exterior`, `Mov_Ecf_Y520_Linha`, `Cad_Ecf_Parametro`, `Mov_Ecf_Importacao_Bloco`, `Mov_Ecf_Importacao_Registro` e `Mov_Ecf_Perfil_Indicador`; no **MO-16**, `Cad_Natureza_Operacao_Cambial`, `Mov_Titulo`, `Mov_Titulo_Baixa` (que ganha `ID_Tipo_Baixa`, `Valor_Financeiro`, `ID_Encontro` e `ID_Transacao_Cartao`), `Mov_Credito`, `Mov_Credito_Aplicacao`, `Cad_Moeda`, `Cad_Serie_Cotacao`, `Mov_Serie_Cotacao_Valor`, `Cad_Conta_Bancaria` e `Cad_Pais`; no **MO-13**, `Mov_Titulo_Retencao` e `Mov_Reinf_Rendimento`; no **MO-05**, `Mov_Nota_Fiscal_Saida` e `Mov_Nota_Fiscal_Saida_Pagamento` (que ganha `ID_Transacao_Cartao`); no **MO-07**, `Cad_Classe_Sistema`; no **MO-11**, `Mov_Escrituracao_Arquivo`. **De uso comum, sem destino próprio no meu levantamento:** `Cad_Empresa`, `Cad_Filial`, `Cad_Participante` (que ganha `Condicao_Residencia`), `Cad_Produto_Servico_Dados_Servico`, `Cad_Usuario`, `Mov_Conciliacao_Bancaria`, `Mov_Lancamento`, `Mov_Lote_Lancamento` (que ganha o valor `encontro_contas`) e `Mov_Retorno_Bancario_Item`. **Não contei** as linhas de carga **nem** as regras e os avisos do Motor. Os campos que os documentos acrescentam às entidades de outros destinos **não estão** no total. 

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Mapa de sugestão da natureza da operação (documentos 100 e 102) | 1 | 11 | 2 |
| B. Tipo da baixa e base por bloco (documento 111) | 2 | 15 | 2 |
| C. Encontro de contas (documentos 111 e 114) | 1 | 13 | 7 |
| D. Transação de cartão e as sete datas (documento 177) | 1 | 14 | 2 |
| **Total** | **5** | **53** | **13** |

**Entidades por grupo.** **A.** `Cad_Natureza_Operacao_Sugestao`. **B.** `Cad_Tipo_Baixa`, `Cad_Tipo_Baixa_Bloco`. **C.** `Mov_Titulo_Encontro_Contas`. **D.** `Mov_Transacao_Cartao`.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| **O Y520 gerado na origem** (3 entidades, com `Cad_Participante.Condicao_Residencia`) (100) | **21** (documento 108) | D-N345 |
| **O mapa de sugestão da natureza** (`Cad_Natureza_Operacao_Sugestao`, sem linhas de partida) (102) | **21** (documento 108) | D-N347; depois D-N369 (Q102-5 e Q102-6) |
| **O tipo da baixa, a base por bloco, o encontro de contas e a data do Y520** (2 entidades e 21 campos) (111) | **22** (documento 113) | D-N352, D-N353 e D-N354 |
| **O fim do corte do Y520** (o valor `abaixo_do_limite` saiu) (110) | **22** (documento 113) | D-N356 |
| **O lançamento do encontro de contas** (0 entidade e 0 campo; o texto de 6 campos e o valor `encontro_contas`) (114) | **23** (documento 117) | D-N358 |
| **A transação de cartão** (`Mov_Transacao_Cartao` e `ID_Transacao_Cartao` no pagamento da nota e na baixa) (177) | **34** (documento 186; **a revisão 32 deixou o 177 de fora**) | D-N485, D-N495 (as Q177-1 a Q177-5, «sim para todas») e D-N499 |
| **A volta do corte do Y520** (o valor `abaixo_do_limite` volta; o `limite_moeda_exterior_anual` e o cálculo do `IND_ATIV_EXT`) (110 e decisões posteriores) | **35** (documento 195) | D-N504, D-N507 e D-N522 |

*Leitura minha:* a coluna das revisões e das decisões vem do registro das consolidações no documento 14 e das faixas de abertura dos seis documentos. **Conferi no dicionário** que existem hoje as **5 entidades** da seção 3.1. **Não conferi** campo a campo. **Uma diferença que notei:** os documentos 100 e 102 falam de **10 campos** para o mapa de sugestão; o dicionário tem **11** em `Cad_Natureza_Operacao_Sugestao`; **não investiguei a diferença** (pode ser a contagem da proposta e a do dicionário).

## 3.3 O que não está no dicionário

- **As linhas de partida do mapa de sugestão** (Q102-5): a carga do mapa fica **vazia**; o contador completa (C72).
- **A base de conhecimento** que alimenta a sugestão por item da nota (Q102-6 respondida «depende», D-N369; o que é a base está aberto na Q123-3, **que não li**).
- **O campo `Total_Forma_Tipo` e o `Limite_Aplicado`** do documento 110: **não entraram** (D-N356). Se o corte do D-N504 exige guardá-los, **não verifiquei**.
- **A unicidade das janelas de `Cad_Tipo_Baixa_Bloco` e do código de `Cad_Tipo_Baixa`:** o documento 38 (seção 3.3) diz que a camada de integração impede a duplicidade até o banco aceitar o índice.
- **O código e a tela:** o módulo tem **desenho e dicionário**, sem protótipo.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você:** **nenhuma pergunta de desenho que eu tenha achado.** As perguntas de desenho dos documentos 100, 102, 110, 111 e 114 aparecem **respondidas** nas faixas de abertura dos próprios documentos e nas revisões 21 a 23 do 14 (**não conferi pergunta por pergunta**); as Q177-1 a Q177-5 e a Q177-E2 também.

**Com a equipe, sem bloqueio:**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q177-E1** | O arquivo da credenciadora (EDI) e o TEF trazem as sete datas, ou só algumas? | **Responder quando houver caso real**: as datas que faltarem ficam vazias (são opcionais) |

**Do contador (só no 188; sem bloqueio):** a **C63** (o lançamento do encontro de contas: a retenção e a variação), a **C65** (o corte de R$ 120.000: só cartão e moeda, por tipo e forma, o total e não o excedente), a **C66** (o encontro com não residente pelo valor integral e a forma, já que as seis formas não incluem compensação), a **C67** (o estorno em ano diferente do pagamento), a **C72** (as linhas de partida do mapa de natureza e a natureza de cada tipo de royalty) e a **C206** (a venda parcelada no 1601 nas UFs sem resposta). **Enquanto isso, o ERP avisa e usa o padrão visível.**

*Os documentos 100 e 110 propõem acrescentar ao documento 98 (a consulta à Receita sobre a ECF) uma **pergunta 8** (a Circular 3.690, Q100-16) e uma **pergunta 9** (o limite em moeda, Q110-7, «o envio é seu»); **procurei o registro dessas duas no 14 e no 38 e não achei**. Se ainda interessam, o envio é a única ação sua, **sem bloqueio**.*

# 5. Fontes e limites

**Fontes:** os seis documentos, que se apoiam nas **suas respostas** (de 22/10 a 09/11/2026), no **manual da ECF (leiaute 12, edição de 23/07/2026)** e no **arquivo da tabela de naturezas do programa da ECF (versão 9)**, no **FAQ da Receita sobre a EFD-ICMS/IPI (17.6.1.5)** e nos documentos 08, 98, 101, 113, 123 e 176, que os seis documentos citam. **Limites que os próprios documentos declaram:** o 100 **não leu a norma** que trouxe a tabela de naturezas em 2023, nem a natureza de 12 posições; o 110 **não leu a norma** do limite, nem a Circular 3.690, e a leitura «equivalentes a R$ 10.000 por mês» é do documento, **sem confirmação**; o 114 **não executou nenhum lançamento** (os números são conta de papel); e **nada passou por validação do contador**. **Limites desta reunião:** li o início, as tabelas-resumo, as perguntas e as decisões dos documentos, **mas não conferi linha a linha** as regras, as tabelas de campos nem a tabela de naturezas; **a contagem do módulo** (seção 3.1) é do dicionário, **por nome de entidade**, e o critério é meu; os percentuais do inventário **não foram recalculados**; **as revisões e as decisões** da seção 3.2 vêm do documento 14. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Seis origens inteiras (100, 102, 110, 111, 114 e 177), sem pergunta de desenho aberta com você; as decisões estão no 14 e entraram nas revisões 21, 22, 23, 34 e 35; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 100

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Y520 da ECF Gerado na Origem pelo Contas a Pagar e a Receber — Documento 100 (versão 14)

> **Consolidado na revisão 21 (23/10/2026, documento 108) e atualizado na revisão 22 (26/10/2026, documento 113).** As contagens e a frase "o dicionário continua na revisão 20" abaixo são as de quando o documento foi escrito. **Revisão 22:** a **Q100-13 está respondida** (documento 111: a data da operação é a em que o dinheiro saiu ou entrou, e o ano é o da ECF cujo período a contém); a **regra 7 está superada** e `abaixo_do_limite` **saiu** da `Situacao` do consolidado (documento 110, decisão de 26/10/2026); e o valor do Y520 parte da **`Base` do tipo da baixa** (regra 2). Os campos e tipos de baixa estão no documento 111.

*Proposta de desenho, em resposta ao seu pedido de mudar a estrutura do Y520: em vez de importar o registro, o ERP **captura os dados no pagamento ou recebimento com não residente** (contas a pagar e a receber) e **gera o Y520 sozinho**. A versão 2 (22/10/2026) incorporou as suas respostas e a **tabela de naturezas do programa da ECF**; a versão 3 incorporou as respostas às Q100-4a, Q100-7, Q100-17 e Q100-18; a **versão 4** (22/10/2026) incorpora a resposta sobre o **adiantamento**. É um relatório e uma proposta: **nada foi alterado no dicionário**. Só entra depois das suas respostas e do seu "consolidar", com a lista de campos que você tiver visto.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **O que você pediu:** quando houver pagamento ou recebimento de empresa que não é do país, o usuário informa na origem o que o Y520 exige, e o ERP junta tudo e gera o registro.
- **O que você respondeu (seção 2):** sim, o Y520 é gerado pelo ERP, **mas o contador pode incluir o que não veio do contas a pagar e receber**, seja por lançamento seja por **importação complementar**, e o ERP precisa **mostrar o que foi gerado e o que foi importado**. O participante não residente e o país (código Siscomex) ficam **no cadastro do participante**. O valor é **o total do pagamento feito**. A tabela de naturezas é a **do programa da ECF** (anexada).
- **O que a tabela mostrou (seção 3):** 675 linhas, 599 códigos de 5 posições, em quatro conjuntos de vigência. **Para a ECF de 2026 valem 139 códigos** (os sem data final, em vigor desde 01/01/2023). O código **10500** do exemplo do manual e o **12005** que li na Circular 3.690 **não estão mais vigentes**: o conjunto atual é outro. Isso confirma a minha leitura de que o Y520 usa só o código de **5 posições**, e mostra que a **Circular 3.690 não é mais a fonte da tabela vigente** (corrijo o que escrevi na versão 1).
- **Pagamento em outra moeda:** "quem for pagar tem que lançar o câmbio", e a taxa é **digitada por ele, do fechamento do câmbio**. Pelas suas respostas no documento 101, o **título** tem a moeda e a **baixa é na moeda do título**; o real sai da **taxa digitada**. Os campos de moeda e câmbio estão **no documento 101** (22 campos e a entidade da reavaliação mensal da variação cambial). O Y520 daqui **depende** deles, mas só para títulos e adiantamentos em moeda estrangeira.
- **Adiantamento (resposta nova):** entra no Y520 **como pagamento, na data em que o dinheiro saiu**; quando é compensado contra o título, o título só leva ao Y520 **o que sobrou a pagar em dinheiro** (regra 14).
- **Total pago:** o que **entrou na conta dele**: valor baixado, menos desconto, mais juros e multa, **menos o imposto retido** (seção 7, regra 2).
- **Quem classifica:** o **financeiro** faz a pré-classificação e o **contador pode corrigir** (seção 6.2).
- **Proposta:** 3 entidades novas (cadastro das naturezas com vigência, classificação por baixa ou adiantamento, linha consolidada do Y520) e 1 campo no participante: **51 campos** (62 com os dois opcionais; o mapa de sugestão ficou com **10 campos**: opção C do documento 102, **sem a faixa de US\$ 50.000**, que você tirou em 22/10/2026). Somados os 22 campos e a entidade do documento 101: **4 entidades e 73 campos** (5 e 84 com os opcionais).
- **Perguntas:** 7 ainda abertas (seção 10), cada uma com a minha recomendação. As respondidas estão marcadas.

## 2. Suas respostas e como as li

| Pergunta | Sua resposta | Como leio | Efeito no desenho |
|-----|------------------------------------|----------------------------------|--------------------------------|
| Complemento | "Pode importar algum complemento que não está no sistema" | O arquivo importado deixa de ser a fonte do Y520 e passa a **somar** ao que o ERP gerou | O consolidado guarda **três valores** por linha (baixas, lançamento do contador, importado) e a importação de origem (seção 6.3) |
| Pagamento em outra moeda | "Quem for pagar tem que lançar o câmbio para ter a conversão na moeda da empresa"; depois, na Q101-2: "a baixa do título é feita na moeda do título; nesta baixa você tem o câmbio para converter para real" | A baixa é **na moeda do título** e a taxa é digitada na baixa | **Substitui a Q100-10** (versão 1: sem moeda). Os campos ficam no **documento 101** (`Taxa_Cambio` e `Valor_Pago_Reais` na baixa; moeda no título) |
| **Q100-1** | "Sim em sua maioria, porém o contador pode incluir informações que não vieram pelo contas a pagar e receber" | D-N314 superada; o contador também **lança à mão** e **importa** | Lançamento manual aprovado (também responde a **Q100-8**) e importação complementar |
| **Q100-2** | "Usar a importação para complementar, e saber o que foi importado e o que foi gerado" | Importação **soma**, não substitui; cada valor é rastreável à origem | Três colunas de valor no consolidado e aviso quando a chave coincide (possível duplicidade) |
| **Q100-3** | "Sim, tem que estar no cadastro do participante" | Campo explícito de residência no participante | `Condicao_Residencia` em `Cad_Participante` (seção 6.4) |
| **Q100-4** e **Q100-4a** | "O total de pagamento feito"; depois: "Valor − desconto + juros + multa − se tiver retenção. O valor que entrou na conta dele" | O **líquido** que chegou ao beneficiário (ou à conta da empresa, no recebimento) | `Valor_Reais` = valor baixado − desconto + juros e multa − retenções da baixa (regra 2). O contador ainda confirma o tratamento do imposto retido |
| **Q100-5** | "Tabela em anexo" | A carga vem do **arquivo do programa da ECF**, versão 9, e não da Circular | `Cad_Natureza_Operacao_Cambial` com 675 versões (seção 6.1); a Circular deixa de ser a fonte |
| **Q100-11** | "O limite de 120.000 é para não precisar detalhar por modalidade; passando deste valor tem que detalhar a modalidade" | Coincide com o manual para **cartão** e **moeda**: abaixo do limite não se informam | Releio e confirmo na **Q100-11** (seção 7, regra 6) |
| **Q100-12** | "Sim, que tem que estar no cadastro do participante" | O código **Siscomex (3 posições)** do país vem do cadastro do participante | O país da classificação **não se digita**: sai do participante (regra 3) |

## 3. O que a tabela de naturezas mostra (arquivo do programa da ECF, versão 9)

| Item | O que li |
|----------------------|--------------------------------------------------|
| Formato | `Codigo\|DESCRICAO\|DataInicio\|DataFim\|CONTA\|ORDEM`, 675 linhas, texto com codificação do Windows (acentos em ANSI) |
| Códigos | **599 códigos distintos, todos de 5 posições**; 55 aparecem em mais de uma vigência, com a descrição mudando |
| Vigências | Quatro conjuntos: 01/01/2014 a 02/02/2014 (24 linhas); 01/01/2014 a 31/12/2014 (311 linhas); 03/02/2014 a 31/12/2022 (201 linhas); **a partir de 01/01/2023, sem data final (139 linhas)**. A data de 03/02/2014 é a de entrada em vigor da Circular 3.690 |
| Vigentes em 2026 | **139 códigos**, em dez grupos (coluna `CONTA`): "Até US\$ 50.000,00" (9), "Acima de US\$ 50.000,00" por assunto (serviços 31, capitais estrangeiros 14, comércio de bens 13, capitais brasileiros 13, rendas de capitais 8, transferências unilaterais 7, transporte 5, seguros 3) e "Anexo V" (36, operações especiais, arbitragens, interbancárias) |
| Direção (recebido ou pago) | **Não há coluna** de sentido. Só a descrição indica (por exemplo, "Exportação" e "Importação"). Por isso tirei o campo `Sentido` da proposta |
| Código do manual | O exemplo do manual, `10500` (câmbio simplificado simultâneo), existe, mas com vigência **só em 2014** |
| Código da Circular | O `12005` (exportação de mercadorias) que li na Circular 3.690 também **terminou em 31/12/2022** |

**Exemplos reais da tabela vigente em 2026 (código de 5 posições):**

| Código | Descrição | Grupo |
|--------|----------------------------------------------|---------------------------|
| 46002 | Serviços técnicos, profissionais e administrativos — serviços de computação e de informação | Acima de US\$ 50.000,00 — serviços |
| 46112 | Marcas registradas e franquias — cessão | Acima de US\$ 50.000,00 — serviços |
| 47575 | Direitos autorais — cessão ou uso — programas de computador | Acima de US\$ 50.000,00 — serviços |
| 12438 | Importação — pagamento posterior — até 180 dias | Acima de US\$ 50.000,00 — comércio de bens |
| 12122 | Exportação — recebimento posterior — até 360 dias | Acima de US\$ 50.000,00 — comércio de bens |
| 52443 | Investimento direto — dividendos, distribuição de lucros e juros sobre capital próprio | Acima de US\$ 50.000,00 — rendas de capitais |
| 12995 | Compra ou venda de mercadoria | Até US\$ 50.000,00 |

**A natureza de 12 posições (o que você pediu como exemplo).** Pela Circular 3.690/2013, art. 4º (lida em [normasbrasil.com.br](https://www.normasbrasil.com.br/norma/circular-3690-2013_263044.html)), a natureza completa de uma operação de câmbio tem 12 posições:

| Posições | O que é | Exemplo lido na Circular |
|-------|-------------------------------------------|--------------------------------|
| 1 a 5 | Código da natureza do fato que origina a operação (anexos I a XIII) | **12005** (exportação de mercadorias) |
| 6 e 7 | Natureza do cliente no País (anexo XIV) | **00** (pessoa física domiciliada no País) |
| 8 | Indicador de aval do governo brasileiro (anexo XV) | **N** (ou S) |
| 9 e 10 | Natureza do pagador ou recebedor no exterior (anexo XVI) | *não vi a tabela; fica como "xx"* |
| 11 e 12 | Grupo da operação (anexo XVII) | **90** (outros) |

Natureza completa, no formato de 12 posições: `12005` `00` `N` `xx` `90`, isto é, **1200500Nxx90** (as posições 9 e 10 são ilustrativas). **O Y520 usa só as cinco primeiras: `12005`.** O arquivo do programa da ECF só tem códigos de 5 posições, o que confirma a leitura. Atenção: este exemplo completo é do formato da Circular; **a tabela vigente desde 2023 é outra** e eu **não li** a norma que a trouxe, então não afirmo como ficou a natureza de 12 posições hoje. Para o Y520 isso não importa, porque só o código de 5 posições vai para a ECF.

## 4. Como funciona, passo a passo

| Passo | O que acontece | Quem faz | Fonte no dicionário |
|-----|--------------------------------------------------|----------------|--------------------------|
| 1 | O participante é cadastrado como **não residente**, com país (código Siscomex) | Cadastro | `Cad_Participante` (campo novo e `ID_Pais_Origem`) |
| 2 | O título a pagar ou a receber é lançado, como hoje | Financeiro | `Mov_Titulo` |
| 3 | Na **baixa** de título em moeda estrangeira, quem paga ou recebe informa os valores **na moeda do título** e a **taxa do fechamento do câmbio**; o ERP calcula o total pago em reais | Financeiro | `Mov_Titulo_Baixa` (documento 101) |
| 4 | Ao confirmar a baixa de título de não residente, o ERP cria a **classificação do exterior** "sugerida": tipo, país, data, valor em reais e natureza e forma sugeridas | ERP | entidade nova (seção 6.2) |
| 5 | O **financeiro pré-classifica** (confere e completa natureza e forma, ou exclui, com motivo); o **contador pode corrigir** se necessário | Financeiro e contador | idem |
| 6 | O contador **lança à mão** o que não passa pelo contas a pagar e receber (cartão no exterior, depósito em conta no exterior, recursos mantidos no exterior, operações de outro sistema) | Contador | idem (`lancamento_manual`) |
| 7 | O contador também pode **importar** um bloco Y com Y520 como **complemento**; o ERP guarda e mostra o que veio da importação | Contador | `Mov_Ecf_Importacao_Bloco` e `_Registro` (D-N317) |
| 8 | No fechamento, o contador pede **Gerar Y520**: soma por tipo, país, forma e natureza as três origens, aplica o limite de cartão e moeda e grava as linhas | Contador | entidade nova (seção 6.3) |
| 9 | O ERP sugere `IND_REC_EXT` e `IND_PGTO_EXT` do 0020 pelas mesmas classificações | ERP | `Mov_Ecf_Perfil_Indicador` |
| 10 | O arquivo da ECF sai com os Y520 gerados | ERP | `Mov_Escrituracao_Arquivo` |

## 5. O que o dicionário já tem e o que falta

| Peça do Y520 | O que o dicionário tem hoje | Lacuna |
|----------------------|-------------------------------------------------|--------------------------------------|
| Tipo (R recebido, P pago) | `Mov_Titulo.Tipo` (receber ou pagar) | Nenhuma |
| Valor | `Mov_Titulo_Baixa`: `Valor_Baixado`, `Valor_Juros_Multa`, `Valor_Desconto` | Nenhuma: o total pago é o líquido (regra 2), com as retenções de `Mov_Titulo_Retencao` |
| País | `Cad_Participante.ID_Pais_Origem` e `Cad_Pais` com `Codigo_Siscomex` (3, Brasil = 105) e `Codigo_Bacen` (4); o participante tem vigência (histórico) | Nenhuma: sai do participante. O manual diz "país em que está situada a pessoa que pagou ou foi beneficiária", o que bate com a sua resposta |
| Não residente | Nenhum campo | Campo novo (seção 6.4) |
| Forma (1 a 6) | Nada | Campo na classificação |
| Natureza | Nada | Cadastro novo, carga do arquivo que você enviou |
| **Moeda e câmbio** | `Cad_Moeda` (ISO 4217), `Cad_Serie_Cotacao` e `Mov_Serie_Cotacao_Valor` (taxa de câmbio por data, revisão 35), `Mov_Lancamento` com moeda e valor de origem e valor na moeda funcional, e a variação cambial na liquidação (Contabilidade, seção 15) **já descrevem** o título em moeda estrangeira. Mas **`Mov_Titulo` e `Mov_Titulo_Baixa` não têm moeda nem taxa** | Campos no título e na baixa: **documento 101** |
| Conta no exterior | `Cad_Conta_Bancaria` sem esse conceito; a baixa aponta para a **conta contábil**, não para a bancária; o cadastro de bancos não aceita banco estrangeiro (ISPB) | Só para as formas 4 e 5 (Q100-9, respondida: o ERP **deduz** pelo país da instituição, cadastro de banco estrangeiro no **documento 106**) |
| Consolidação | `Mov_Ecf_Importacao_Registro` guarda linhas **importadas** e imutáveis | Entidade própria para as geradas, com a origem de cada valor |
| Conferência com REINF | `Mov_Reinf_Rendimento` (com `ID_Baixa` e país de residência) | Conferência nova, só aviso |

## 6. Proposta de entidades e campos

### 6.1 `Cad_Natureza_Operacao_Cambial` (nova, mestre com vigência)

*O cadastro dos códigos de natureza do arquivo do programa da ECF. Padrão dos mestres com vigência do dicionário (identidade e versão, como `Cad_Moeda`): o **código** é a identidade e cada mudança de descrição ou de período é uma versão. Carga: 599 identidades e 675 versões. O manual diz que vale o código **vigente na data final da ECF**, porque o registro não tem data; por isso o cadastro tem vigência e a ECF de 2022 usa um conjunto e a de 2026 outro.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|----------------------|------------------------------|------------------------------------------|
| **ID_Natureza_Operacao_Cambial** | *identificador* | A identidade do código. |
| **ID_Natureza_Operacao_Cambial_Versao** | *identificador da versão* | Chave da versão, como nos demais mestres (Fase 0, seção 2). |
| **Codigo_Natureza** | *código (5) --- identidade* | O código de cinco posições, como no Y520 `NAT_OPER`. |
| **Descricao** | *texto* | O texto do arquivo (coluna `DESCRICAO`). |
| **Grupo** | *texto* | A coluna `CONTA` do arquivo (por exemplo, "Anexo V" ou "Acima de US\$ 50.000,00 - Serviços diversos e outros"). Serve para agrupar a lista na tela. |
| **Ordem** | *número* | A coluna `ORDEM`, para mostrar na mesma ordem do programa da ECF. |
| **Vigencia_Inicio** | *data* | A coluna `DataInicio`. |
| **Vigencia_Fim** | *data* | A coluna `DataFim`; 31/12/9999 quando vazia (convenção da Fase 0). |
| **Versao_Tabela_Ecf** | *código (10)* | A versão da tabela de onde veio a linha (no arquivo recebido, 9). |

### 6.2 `Mov_Ecf_Operacao_Exterior` (nova): a classificação de cada pagamento ou recebimento

*Uma linha por pagamento ou recebimento com não residente. Sem vigência (é um fato). A linha criada pelo ERP nasce "sugerida"; o **financeiro** a pré-classifica ("classificada") e só então conta no Y520; o **contador pode corrigir** (resposta à Q100-7).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Operacao_Exterior** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa (parte da chave do consolidado, com o ano). |
| **Ano_Calendario** | *número* | O ano da ECF cujo período (data inicial e final da escrituração) contém a data da operação (Q111-2); o estorno entra pela data do próprio estorno. Operação lançada depois que o Y520 do ano foi gerado: aviso ao contador, sem bloqueio (Q111-3). *(Texto da revisão 22.)* |
| **Origem_Linha** | *enumeração {baixa_titulo, adiantamento, lancamento_manual}* | De onde veio. `adiantamento` é o pagamento ou recebimento antecipado em dinheiro (`Mov_Credito`). `lancamento_manual` é o que o **contador** inclui sem baixa nem adiantamento (resposta à Q100-1). |
| **ID_Baixa** | *referência (Mov_Titulo_Baixa, opcional)* | Obrigatório quando a origem é `baixa_titulo`; vazio nas demais. |
| **ID_Credito** | *referência (Mov_Credito, opcional)* | Obrigatório quando a origem é `adiantamento`, com `Origem_Tipo` = `adiantamento_financeiro` e participante não residente; vazio nas demais. A aplicação do crédito contra um título (`Mov_Credito_Aplicacao`) **não** gera classificação (regra 14). |
| **Tipo_Exterior** | *enumeração {recebido, pago}* | Y520 `TIP_EXT` (R ou P). Da baixa vem do tipo do título e não se altera; no lançamento manual é escolhido. |
| **Data_Operacao** | *data* | A data em que o dinheiro saiu ou entrou (Q111-1): na baixa automática, a `Data_Ocorrencia` do retorno bancário; na manual, a `Data_Baixa`; no adiantamento, a `Data_Credito`; no estorno, a data do estorno; no lançamento manual, informada. *(Texto da revisão 22.)* |
| **ID_Participante** | *referência (Cad_Participante)* | A contraparte no exterior. Da baixa, sai do título. |
| **ID_Pais** | *referência (Cad_Pais)* | Y520 `PAIS`. **Vem do cadastro do participante** (país de origem na data da operação) e não se digita (resposta à Q100-12); o código gravado no arquivo é o Siscomex. Para corrigir, corrige-se o cadastro. |
| **Forma_Pagamento_Exterior** | *enumeração {cambio, transferencia_reais, cartao, deposito_conta_exterior, recursos_mantidos_exterior, moeda_nacional_ou_estrangeira}* | Y520 `FORMA`, valores 1 a 6 nessa ordem. `deposito_conta_exterior` só com recebido; `recursos_mantidos_exterior` só com pago. Sugerida só quando já houve uma classificada para o mesmo participante e tipo. |
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial)* | Y520 `NAT_OPER`. A lista mostra só os códigos **vigentes na data final da ECF** do ano. |
| **Valor_Reais** | *número* | O **total do pagamento feito**, em reais: o que **entrou na conta do beneficiário** (resposta às Q100-4 e Q100-4a). Nasce da baixa pela fórmula da regra 2; negativo em estorno. |
| **Referencia_Operacao** | *código (40), opcional* | Número do contrato de câmbio, da fatura ou do documento do exterior, só para o contador achar a operação. Não vai para a ECF. |
| **Situacao** | *enumeração {sugerida, classificada, excluida}* | Só `classificada` entra no Y520. `sugerida` é pendência do financeiro. |
| **Motivo_Exclusao** | *texto, opcional* | Obrigatório quando a situação é `excluida`. |
| **ID_Usuario_Classificacao** | *referência (Cad_Usuario, opcional)* | Quem classificou ou excluiu (o financeiro, em regra). |
| **Data_Hora_Classificacao** | *data/hora, opcional* | Quando. |
| **Eh_Corrigido_Contador** | *booleano* | Verdadeiro quando o contador alterou natureza, forma ou valor depois da classificação do financeiro. |
| **ID_Usuario_Correcao** | *referência (Cad_Usuario, opcional)* | O contador que corrigiu. Obrigatório quando `Eh_Corrigido_Contador` é verdadeiro. |
| **Data_Hora_Correcao** | *data/hora, opcional* | Quando. |
| **Motivo_Correcao** | *texto, opcional* | O que mudou e por quê (obrigatório na correção). |
| **ID_Y520_Linha** | *referência (Mov_Ecf_Y520_Linha, opcional)* | A linha consolidada em que esta operação entrou, para ir do total ao pagamento. |
| **Observacao** | *texto, opcional* | Texto livre. |

### 6.3 `Mov_Ecf_Y520_Linha` (nova): o Y520 consolidado, com a origem de cada valor

*Uma linha por empresa, ano, tipo, país, forma e natureza (a chave do manual: `TIP_EXT + PAIS + FORMA + NAT_OPER`). Nova geração não apaga a anterior: as antigas ficam `substituida`. **Cada valor mostra de onde veio** (resposta à Q100-2).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Y520_Linha** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | Parte da chave. |
| **Ano_Calendario** | *número* | Parte da chave. |
| **Numero_Geracao** | *número* | 1, 2, 3 a cada nova geração. Vale a maior. |
| **Tipo_Exterior** | *enumeração {recebido, pago}* | Parte da chave. |
| **ID_Pais** | *referência (Cad_Pais)* | Parte da chave. |
| **Forma_Pagamento_Exterior** | *enumeração (as seis da seção 6.2)* | Parte da chave. |
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial)* | Parte da chave. |
| **Valor_Baixas** | *número* | Soma de `Valor_Reais` das classificações `classificadas` de origem `baixa_titulo`: **o que o sistema gerou**. |
| **Valor_Manual** | *número* | Soma das `classificadas` de origem `lancamento_manual`: **o que o contador incluiu à mão**. |
| **Valor_Importado** | *número* | O valor do Y520 que veio da **importação complementar** (o da importação validada mais recente do ano, D-N317). |
| **ID_Importacao_Bloco** | *referência (Mov_Ecf_Importacao_Bloco, opcional)* | A importação de onde veio o `Valor_Importado`; vazio quando não há. |
| **Valor_Total** | *número* | A soma dos três. É o `VL_PERIODO` do Y520. |
| **Situacao** | *enumeração {gerada, substituida}* | Revisão 22: o valor `abaixo_do_limite` saiu; todo pagamento com não residente vai ao Y520 (documento 110). |
| **Data_Hora_Geracao** | *data/hora* | Quando foi gerada. |
| **ID_Usuario_Geracao** | *referência (Cad_Usuario)* | Quem mandou gerar. |
| **Observacao** | *texto, opcional* | Texto livre; o ERP escreve aqui o aviso de possível duplicidade. |

### 6.4 Alteração em `Cad_Participante` (1 campo novo)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **Condicao_Residencia** | *enumeração {residente, nao_residente}, opcional* | Resposta à Q100-3: a condição **está no cadastro**. Quando vazio, o ERP **presume** não residente se o endereço principal é de outro país e o participante não tem documento brasileiro, e lista os presumidos para o contador confirmar. Não residente exige `ID_Pais_Origem` preenchido e diferente do Brasil; sem isso a classificação não se conclui (regra 3). O participante tem vigência, então o país vale pela data da operação. |

### 6.5 Moeda e câmbio da baixa: documento 101

*Os campos de moeda e câmbio **saíram deste documento**. Pelas suas respostas (a baixa é na moeda do título; o câmbio converte para reais; a taxa é digitada), a moeda fica no **título** e a baixa ganha só a **taxa do câmbio** e o **total pago em reais** (`Taxa_Cambio` e `Valor_Pago_Reais`, documento 101, seção 4.2).*

O **adiantamento** em moeda (`Mov_Credito`) tem os mesmos campos de moeda, taxa e valor pago em reais (documento 101, seção 4.4).

**O que o Y520 usa:** o `Valor_Pago_Reais` da baixa (em título em moeda estrangeira) ou o total pago em reais (em título em reais), menos as retenções da baixa (regra 2). A taxa digitada é a exceção à regra da revisão 35 (taxa sempre lida da série), **aprovada por você** na Q100-17. **Sem contrato de câmbio** (formas 3, 4, 5 e 6), vale a taxa que o operador do financeiro digita do pagamento (Q105-3, 22/10/2026).

### 6.6 `Cad_Natureza_Operacao_Sugestao` (nova, com vigência; opção C aprovada na Q102-1, sem faixa de valor)

*Um mapa que o contador mantém: "título de tal origem, de tal tipo, de tal CFOP ou NBS, costuma ser tal natureza". Detalhado no **documento 102**. Quando o mapa não tem linha, vale a última natureza classificada para o mesmo participante e tipo.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Natureza_Sugestao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa, opcional)* | Vazio vale para todas as empresas. |
| **Origem_Tipo_Titulo** | *código (40), opcional* | A origem do título (`Mov_Titulo.Origem_Tipo`). Vazio vale para qualquer origem. |
| **Tipo_Exterior** | *enumeração {recebido, pago}* | Receber ou pagar. |
| **Prefixo_CFOP** | *código (4), opcional* | Começo do CFOP dos itens da nota (por exemplo `3` importação, `7` exportação). Vazio não olha o CFOP. |
| **Prefixo_NBS** | *código (9), opcional* | Começo do NBS do serviço. Vazio não olha o NBS. |
| **Prioridade** | *inteiro* | Menor número vence quando duas linhas servem. |
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial)* | A natureza sugerida. |
| **Vigencia_Inicio** | *data* | Início. |
| **Vigencia_Fim** | *data, opcional* | Fim. |

## 7. Regras propostas

- **1. Quando nasce a classificação.** Ao confirmar a baixa de um título, ou ao lançar um adiantamento, cujo participante é **não residente** (campo do cadastro). Não nasce para título de residente. Se o cadastro muda depois, o contador exclui a linha, com motivo. **Desde o documento 103 (Q103-1 e Q103-2):** a natureza é informada **na entrada do título**, e a classificação da baixa nasce **com a natureza e a referência copiadas do título**; a forma é escolhida na baixa.
- **2. Valor (Q100-4 e Q100-4a).** `Valor_Reais` é o **total do pagamento feito**, em reais, o **líquido que chegou à conta do beneficiário** (ou à conta da empresa, no recebimento): `Valor_Baixado` − `Valor_Desconto` + `Valor_Juros_Multa` − a soma de `Valor_Retido` das retenções da baixa (`Mov_Titulo_Retencao`). Em título em moeda estrangeira, os três primeiros estão na moeda do título e vale o `Valor_Pago_Reais` (os três já convertidos pela taxa digitada, documento 101), menos as retenções, que são em reais. Decidido por você (22/10/2026): para empresa no exterior o Y520 leva o **valor líquido pago à empresa**, depois do imposto retido na remessa; não é ponto aberto. A tela mostra a diferença para o valor baixado, e o valor pode ser editado. **Revisão 22 (documento 111):** o ponto de partida depende da `Base` da linha `y520` do tipo da baixa: `valor_financeiro` parte de `Valor_Financeiro`; `valor_bruto` parte de `Valor_Pago_Reais` (em título em reais, do total da baixa) e vale mesmo que a transferência seja reduzida ou zero; `nao_entra` não gera classificação. A dedução das retenções continua.
- **3. País.** Vem do cadastro do participante, código Siscomex, na data da operação. Participante não residente sem país, ou com país Brasil, **não permite classificar** a linha (aviso, sem travar o pagamento).
- **4. Sugestões.** Natureza e forma (Q102-1 e Q102-2): (a) a última classificada para o mesmo participante, tipo e classe do item (mercadoria ou serviço); (b) a linha mais específica do mapa da seção 6.6; (c) vazio. As regras do mapa estão no documento 102. **A sugestão agora aparece na entrada do título** (documento 103), não só na baixa. **O ERP não calcula faixa de valor nem converte moeda para sugerir** (decisão de 22/10/2026): na baixa vale o contrato de câmbio e o financeiro escolhe o código, resumido ou detalhado. A lista de naturezas mostra só os códigos vigentes na data final da ECF.
- **5. Estorno e outros redutores (Q100-14, respondida por Alberto em 23/10/2026).** Estorno de baixa (baixa negativa) cria classificação **negativa** com os mesmos dados da original; o Y520 sai líquido. Vale o princípio dito por você: **estorno, cancelamento ou qualquer outro valor que abata o pagamento é redutor do pagamento** para a indicação no bloco; o **desconto** e o **abatimento** também entram como redutor (o `Valor_Desconto` da baixa já reduz o `Valor_Reais`, regra 2; o ERP não tem campo de abatimento separado, então o abatimento é lançado como desconto).
- **6. Formas inválidas.** O ERP recusa `deposito_conta_exterior` com pago e `recursos_mantidos_exterior` com recebido. A regra `REGRA_FORMA_PAGTO_INVALIDA` da planilha está escrita ao contrário (pergunta 6 do documento 98); o ERP segue o quadro de campos e o exemplo do manual.
- **7. Limite do cartão e da moeda (Q100-11). SUPERADA em 26/10/2026 (documento 110, seção 0.2): todo pagamento ou recebimento com não residente vai ao Y520, com a forma real; o limite de R\$ 120.000 é só conferência no ERP. O texto abaixo é o de antes.** O manual manda informar no Y520 as operações de **câmbio**, **transferência internacional em reais** e **depósito em conta no exterior** **sem limite**, e as de **cartão de crédito** e de **moeda nacional ou estrangeira (inclusive cheques)** só quando os valores são **iguais ou superiores a R\$ 120.000,00 (R\$ 10.000,00 por mês)**. Leio o que você disse da mesma forma: **abaixo do limite não se informa** (nem se detalha a modalidade); **a partir dele, informa-se e detalha-se por forma**. Parâmetro `limite_cartao_exterior_anual` (D-N310), provisório. Abaixo do limite, as linhas do consolidado ficam `abaixo_do_limite`. Dois pontos para o contador: se o limite vale **por forma** (cartão e moeda cada um com o seu, como o texto sugere) e por tipo; e se, atingido o limite, vai o **total** da forma ou só o excedente (leio: o total).
- **8. Geração.** Soma as classificações **classificadas** do ano por tipo, país, forma e natureza (`Valor_Baixas` e `Valor_Manual`), junta o `Valor_Importado` da mesma chave e grava o total. As **sugeridas** são listadas como pendência e não entram. Gerar de novo cria `Numero_Geracao` + 1.
- **9. Importação complementar (Q100-2).** O Y520 do bloco Y importado **soma**. Quando uma chave tem valor gerado ou manual **e** importado, o ERP **avisa possível duplicidade** (o mesmo pagamento pode estar nos dois lugares), sem bloquear. O que é de cada origem fica nas três colunas e na referência à importação.
- **10. O que bloqueia (Q103-2 e Q103-8).** A **natureza** é **obrigatória** na entrada do título de não residente: sem ela o título não é salvo (documento 103, regras 8 e 9 para títulos automáticos e já existentes). A **forma de pagamento** é **obrigatória na baixa** e **confirmada no momento do pagamento**: sem ela a baixa de título de não residente **não é confirmada**. Ao confirmar a baixa com natureza e forma, a classificação nasce **`classificada`** (a confirmação do financeiro é a da baixa) e o contador corrige depois, quando necessário (Q100-7). O que **não** bloqueia é o **resto** (referência, observação): vira aviso. (Antes do documento 103, nada bloqueava.)
- **11. Indicadores do 0020.** `IND_REC_EXT` calculado = existe classificação de tipo recebido no ano; `IND_PGTO_EXT` = idem para pago. O contador confirma ou corrige o indicador (Q100-15; a opção C da Q87-22, que você respondeu "sim"). Os dois tipos convivem (D-N324).
- **12. REINF.** A baixa pode ter `Mov_Reinf_Rendimento` com país de residência no exterior. Aviso informativo: baixa com rendimento no exterior no REINF **sem** classificação Y520, e país diferente entre as duas. O país vem do mesmo cadastro, então só diverge se a baixa tiver outro.
- **13. Quem vê.** Segue as permissões de pagar e receber; classificar, corrigir e gerar seguem o mecanismo de permissões e aprovações existente (Q100-7).
- **14. Adiantamento (resposta de Alberto).** O adiantamento em dinheiro a participante não residente (`Mov_Credito`, `Origem_Tipo` = `adiantamento_financeiro`) gera a classificação **na `Data_Credito`**, com `Valor_Reais` = `Valor_Pago_Reais` do crédito (documento 101, seção 4.4), tipo pago (adiantamento ao fornecedor) ou recebido (adiantamento do cliente). Quando o crédito é aplicado contra um título, **não há nova classificação**: o título leva ao Y520 só a baixa em dinheiro do que sobrou. Exemplo: título de US\$ 10.000, adiantamento de US\$ 3.000 e baixa de US\$ 7.000: o Y520 recebe o adiantamento (na data dele) e a baixa dos US\$ 7.000, **sem contar os US\$ 3.000 duas vezes**. A natureza tem códigos próprios para pagamento e recebimento antecipado (por exemplo, 12407 importação com pagamento antecipado de até 180 dias e 12108 exportação com recebimento antecipado de até 360 dias, na tabela vigente). A devolução ou o cancelamento do adiantamento gera classificação **negativa**, como o estorno (Q100-14, respondida em 23/10/2026). **Exemplo dito por você:** adiantamento pago em 2025 vai ao Y520 de 2025 pelo valor do adiantamento; o pagamento do título em 2026 vai ao Y520 de 2026 pelo **valor transferido**, que é o valor do título menos a compensação do adiantamento (e menos desconto ou abatimento, quando houver). **Natureza e forma são obrigatórias no lançamento do crédito** (Q103-9, "sim para moeda estrangeira"), como no título e na baixa; o **gatilho** é o participante **não residente**, empresa ou pessoa, **em qualquer moeda, inclusive reais** (Q103-10).

## 8. O que isto muda nas decisões anteriores

| Decisão | Efeito |
|---------------------|--------------------------------------------------|
| **D-N314** (Y520 importado; ERP não guarda câmbio) | **Superada** pela sua resposta à Q100-1. A importação continua, **como complemento** (Q100-2). O ERP passa a guardar **moeda e câmbio da baixa**, o que a D-N314 excluía |
| **D-N316** (entidade só do Y520) | Já superada pela D-N317. Volta uma entidade própria, mas **do dado gerado** |
| **D-N317** (guardar todas as linhas importadas) | Continua para todos os registros. A conferência (4) do documento 88 passa a ser entre o total gerado e o importado |
| **D-N315, D-N324** (R com `IND_REC_EXT`, P com `IND_PGTO_EXT`; os dois convivem) | Valem como estão |
| **Q87-22** (sugerir o indicador pelo participante estrangeiro) | Fica mais forte: a sugestão vem das classificações |
| **D-N310** (limite do cartão como parâmetro) | Continua; agora é usado na geração |
| **Revisão 35** (taxa de câmbio sempre lida da série de cotações, "nunca valor digitado solto") | **Exceção aprovada** (Q100-17): na baixa, quem paga **digita** a taxa do fechamento do câmbio; a série vira só sugestão. Os campos estão no documento 101 |
| **Documento 98, pergunta 6** (regras contraditórias do Y520) | Continua valendo; é da planilha da Receita |

## 9. O que não proponho (para não decidir por você)

- **Título em moeda estrangeira**, saldo na moeda, renegociação em moeda e variação cambial: **documento 101**, à parte (versão 3, com as suas respostas), com as perguntas dele. O Y520 de título em moeda **depende** dele; o Y520 de título em reais, não.
- **Contrato de câmbio** (corretora, taxa contratada, número). Só um campo de referência em texto.
- **Os demais registros do bloco Y** e dos blocos X e W: seguem importados (D-N317).
- **A norma que trouxe a tabela de 2023.** Não li; não afirmo qual é.

## 10. Perguntas

**Ainda abertas (5)**

| Nº | Pergunta | Minha recomendação |
|-----|----------------------------------------------------|----------------------------------|
| **Q100-11** | Confirma a leitura da regra 7: o limite só vale para **cartão** e **moeda**, abaixo dele **não se informa**, a partir dele informa-se o **total** da forma com o detalhe; câmbio, transferência em reais e depósito no exterior **sem limite**? Por forma e por tipo? | Sim; por forma e por tipo, **a confirmar com o contador** |
| **Q100-13** | A data da operação para o ano é a **data da baixa**, dentro do período da escrituração da ECF (que pode ser menor que o ano)? | **Respondida em 26/10/2026 (documento 111): sim, a data do pagamento** (dinheiro que saiu ou entrou); aplicada na revisão 22 |
| **Q100-14** | O estorno de baixa, e também a **devolução ou o cancelamento de adiantamento**, geram classificação **negativa**, e o Y520 sai líquido? | **Respondida em 23/10/2026: sim.** Todo valor que abate o pagamento (estorno, cancelamento, devolução de adiantamento, desconto, abatimento) é redutor do pagamento no Y520. |
| **Q100-15** | `IND_REC_EXT` e `IND_PGTO_EXT` calculados passam a vir das classificações, e o contador continua confirmando? | **Respondida em 23/10/2026: sim, o sistema calcula e o contador revisa.** O detalhe de contar só linhas que vão ao arquivo está na Q110-4 (documento 110), ainda aberta. |
| **Q100-16** | Acrescentar ao documento 98 uma **pergunta 8**: o manual cita a Circular 3.690 e o exemplo `10500`, mas a tabela do programa a partir de 2023 não tem esses códigos; qual norma e tabela valem, e o exemplo está desatualizado? | Sim, de baixa prioridade; **não bloqueia** o desenho |

**Respondidas por você (22/10/2026):** Q100-1 (sim, com complemento do contador), Q100-2 (importar como complemento, distinguindo a origem), Q100-3 (campo no cadastro do participante), Q100-4 (total do pagamento feito), Q100-5 (tabela enviada), Q100-8 (o contador inclui à mão), Q100-10 (moeda e câmbio lançados na baixa por quem paga) e Q100-12 (país Siscomex do cadastro do participante).

**Respondida por você no documento 103 (22/10/2026):** Q103-2 (a natureza é obrigatória na entrada do título; regra 10).

**Respondida por você no documento 105 (22/10/2026):** Q100-9 (há cliente com conta da empresa no exterior: sim; o cadastro do banco estrangeiro entra agora, documento 106; **o ERP deduz a conta no exterior pelo país da instituição, sem indicador**).

**Respondida por você no documento 102 (22/10/2026):** Q100-6 (criar o mapa de sugestão: opção C, agora com 10 campos porque a faixa de US\$ 50.000 saiu, com o histórico do participante antes do mapa).

**Respondidas por você na segunda rodada (22/10/2026):** Q100-4a (líquido que entrou na conta do beneficiário: valor baixado − desconto + juros e multa − retenção; **imposto retido na remessa: vale o líquido pago à empresa no exterior, decidido por você**), Q100-7 (o financeiro pré-classifica e o contador corrige), Q100-17 (a taxa é digitada do fechamento do câmbio) e Q100-18 (o título tem moeda, valor na moeda e valor estimado em reais; documento 101).

## 11. Contagem

| Item | Entidades | Campos |
|--------------------|---------|-------|
| `Cad_Natureza_Operacao_Cambial` | 1 | 9 |
| `Mov_Ecf_Operacao_Exterior` | 1 | 24 |
| `Mov_Ecf_Y520_Linha` | 1 | 17 |
| `Cad_Participante`: `Condicao_Residencia` | 0 | 1 |
| `Mov_Titulo_Baixa`: taxa e total pago em reais | 0 | 0 (no documento 101) |
| **Subtotal (proposta mínima)** | **3** | **51** |
| `Cad_Natureza_Operacao_Sugestao` (opção C sem faixa, Q100-6 respondida no documento 102) | 1 | 10 |
| **Total com os opcionais** | **4** | **61** |

Sobre a revisão 20 (915 entidades e 9.878 campos): **918 entidades e 9.929 campos** na proposta mínima deste documento; **919 e 9.939** com os opcionais. **Somado o documento 101** (1 entidade e 22 campos): **919 e 9.951** (920 e 9.961 com os opcionais). Se o `Codigo_Referencia` do documento 99 também for aprovado, some 1 campo. Mudam também, só no texto, a descrição de `Mov_Ecf_Perfil_Indicador.Indicador_Calculado` e a conferência 4 do documento 88. Nenhuma entidade existente perde campo e nenhum domínio muda. A carga de `Cad_Natureza_Operacao_Cambial` (675 versões) sai do arquivo que você enviou, na consolidação.

## 12. Limites deste documento

- A tabela de naturezas foi lida **inteira** (675 linhas), mas eu **não li a norma** que a trouxe em 2023, nem a nova natureza de 12 posições. A descrição de 12 posições vem da Circular 3.690, que valeu até 2022.
- Não li a tabela de países do programa da ECF; usei a sua resposta (Siscomex, do cadastro do participante). Vale conferir um país na primeira geração.
- O imposto retido na remessa está decidido (líquido pago à empresa no exterior). O limite por forma e tipo segue como ponto do contador, não do desenho.
- A correção do contador não guarda o valor anterior do financeiro, só o motivo (Q-nova possível se você quiser o histórico).
- Nada foi alterado no dicionário. A revisão 21 só nasce depois do "consolidar".

# Origem: documento 102

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q100-6: Mapa de Sugestão de Natureza da Operação — Documento 102 (versão 6)

> **Q102-7 respondida em 27/10/2026 (D-N374, documento 127): não há tabela pronta de NBS para natureza, porque varia com o CNAE principal da empresa; o mapa segue sem carga.**
>
> **Consolidado na revisão 21 (23/10/2026, documento 108), sem as linhas de partida da seção 6 (Q102-5, sem resposta; a carga do mapa fica vazia).** As contagens abaixo são as de quando o documento foi escrito.

*Você pediu para detalhar a Q100-6 do documento 100. Este documento mostra o que a tabela de naturezas que você enviou permite sugerir automaticamente, o que não permite, três opções de desenho e o que eu recomendo. **Não altera o dicionário** (revisão 20: 915 entidades, 9.878 campos). A versão 2 (22/10/2026) incorpora as suas respostas **Q102-1 (opção C), Q102-2 (sim) e Q102-4 (sim)** e traz o parâmetro do limite de US\$ 50.000. A versão 3 registra que, pelo documento 103, a sugestão passa a aparecer **na entrada do título** (regra 4 com dois momentos). A versão 4 incorpora a sua observação na Q103-5: **a faixa não pode ficar presa ao dólar**; ela é comparada na **moeda do parâmetro**, e títulos em euro ou em outra moeda são convertidos (regra 4). **A versão 6 (22/10/2026) registra a sua decisão de tirar a faixa de US\$ 50.000** e o princípio de que **na baixa vale sempre o contrato de câmbio**, o valor efetivo que cai na conta: o ERP **não calcula faixa, não converte moeda nem escolhe compra ou venda** para sugerir a natureza. Saem o campo `Faixa_Valor`, o parâmetro do limite com `ID_Moeda` e a seção 5A. O que ainda não foi respondido segue como proposta.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Para que serve o mapa:** o financeiro faz a pré-classificação (Q100-7) escolhendo, para cada pagamento ou recebimento com não residente, uma das **139 naturezas vigentes**. O mapa só **sugere** a natureza, para ele confirmar com um clique. **Nunca grava sozinho** e nunca bloqueia (regra 10 do documento 100).
- **O achado principal:** a **origem do título** (`Mov_Titulo.Origem_Tipo`) sozinha **não basta**. Uma `nota_fiscal_entrada` pode ser importação de mercadoria (natureza 12xxx) ou serviço (46xxx ou 47xxx), e essas duas coisas têm códigos diferentes. É preciso olhar **o que foi comprado**: o CFOP da nota (mercadoria) ou o NBS do serviço.
- **Segundo achado (a faixa saiu, 22/10/2026):** a tabela tem **dois níveis por valor**: nos grupos "Até US\$50.000,00" os códigos são resumidos (por exemplo `12995`, `46978`, `46992`) e nos "Acima de US\$ 50.000,00" são detalhados (por exemplo `12438`, `12122`, `46002`). Você decidiu que **o ERP não calcula essa faixa**: o código, resumido ou detalhado, é o que o **contrato de câmbio** do banco mostra, e o financeiro o escolhe na lista. A norma do Banco Central permite o código detalhado também até US\$ 50.000 (a pedido do cliente), então **sugerir o detalhado nunca é erro**.
- **Terceiro achado:** a tabela **não tem coluna de direção** (pagar ou receber). O mesmo código serve aos dois sentidos, então o **tipo** (`recebido` ou `pago`) entra na chave.
- **O que eu não consegui montar:** a ligação entre o **NBS** do serviço e o **código de natureza**. Fiz uma busca rápida e **não encontrei tabela oficial** que ligue as duas coisas (o que existe é a correlação NBS com item de serviço e CBS, da Receita, que é outro assunto). Se existir, é o contador quem sabe. Por isso **não proponho nenhuma linha NBS para natureza**: elas seriam inventadas.
- **Decidido por você:** **opção C** (mapa por critérios, agora com **10 campos**, sem a faixa), com o histórico do participante **antes** do mapa. Começa com **3 linhas de partida** que seguem dos nomes da tabela (seção 6), e o contador completa o resto com o uso. Pode vir **depois da primeira geração** do Y520.
- **Sem parâmetro de limite (decisão de 22/10/2026):** a aprovação da Q102-4 ficou **sem efeito**: não há conversão de moeda no ERP, então o limite de US\$ 50.000 **não entra** em `Cad_Ecf_Parametro` (seção 5A) e `Cad_Ecf_Parametro` **não ganha** o campo `ID_Moeda`.

## 2. O que o ERP já sabe na hora do pagamento

| Dado | De onde vem | Serve para sugerir |
|----------------------|----------------------------------|------------------------------|
| Tipo (pagar ou receber) | `Mov_Titulo.Tipo` | Direção (`pago` ou `recebido`) |
| Origem do título | `Mov_Titulo.Origem_Tipo` (24 valores, como `nota_fiscal_entrada`, `nota_fiscal_saida`, `emprestimo`, `distribuicao_lucro`, `royalty_venda`, `avulso`, `outro`) | Só a **família** da operação; muito grossa para a natureza |
| Nota de origem | `ID_Origem` aponta a nota; a nota tem itens com CFOP | Mercadoria: **CFOP começando em 3** é importação, **em 7** é exportação |
| Serviço da nota | `Cad_Produto_Servico_Dados_Servico.ID_NBS` (já existe) | Qual serviço; o código de natureza depende do contador |
| Participante | `Cad_Participante` (país, não residente) | Histórico: a última natureza usada com ele |

## 3. Três opções de desenho

| Opção | O que é | Campos | Quando serve | Limite |
|-------|---------|--------|--------------|--------|
| **A. Sem mapa** | O ERP repete a **última natureza** classificada para o mesmo participante e tipo; se não houver, vazio | 0 | Poucos fornecedores do exterior, sempre os mesmos | A primeira operação de cada participante vem em branco |
| **B. Mapa simples** | Chave `Origem_Tipo` + tipo: "título de tal origem, de tal tipo, sugere tal natureza" (o que está na seção 6.6 do documento 100) | 7 | Quando a origem já define a natureza (`emprestimo`, `distribuicao_lucro`) | Para `nota_fiscal_entrada` e `nota_fiscal_saida` **não distingue** mercadoria de serviço |
| **C. Mapa por critérios** | Chave `Origem_Tipo` + tipo + prefixo do CFOP + prefixo do NBS, com prioridade e vigência (a faixa de valor saiu em 22/10/2026) | 10 | Empresas que compram mercadoria e serviços do exterior | Mais campos; precisa do contador para preencher |

**Você escolheu a C (Q102-1).** A B quase não ajudaria justamente nos dois casos mais comuns (importação de mercadoria e de serviço), e a diferença é de **4 campos** a mais. A A pode continuar valendo **junto** com a C, como segundo critério (regra da seção 5).

## 4. Campos da opção C (`Cad_Natureza_Operacao_Sugestao`, nova, com vigência)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Natureza_Sugestao** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa, opcional)* | Vazio vale para todas as empresas. |
| **Origem_Tipo_Titulo** | *código (40), opcional* | A origem do título (`Mov_Titulo.Origem_Tipo`). Vazio vale para qualquer origem. |
| **Tipo_Exterior** | *enumeração {recebido, pago}* | Receber ou pagar. |
| **Prefixo_CFOP** | *código (4), opcional* | Começo do CFOP dos itens da nota, por exemplo `3` (importação) ou `7` (exportação). Vazio não olha o CFOP. |
| **Prefixo_NBS** | *código (9), opcional* | Começo do NBS do serviço. Vazio não olha o NBS. |
| **Prioridade** | *inteiro* | Menor número vence quando duas linhas servem (a mais específica deve ter número menor). |
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial)* | A natureza sugerida. Tem de estar vigente na data final da ECF. |
| **Vigencia_Inicio** | *data* | Início. |
| **Vigencia_Fim** | *data, opcional* | Fim. |

Contagem: **1 entidade, 10 campos** (no documento 100 estava prevista com 7; a faixa de valor saiu em 22/10/2026).

## 5. Regras propostas

- **Regra 1. Só sugere.** O campo `ID_Natureza_Operacao_Cambial` da classificação nasce **preenchido com a sugestão** e `Situacao = sugerida`; só vira `classificada` quando o financeiro confirma ou troca (documento 100, regras 4 e 10). **Na entrada do título** (documento 103) a natureza sugerida também é só uma proposta: a pessoa a confirma ou troca, e ela é **obrigatória** para salvar o título de não residente.
- **Regra 2. Ordem das fontes.** (a) a **última classificada** para o mesmo participante, tipo e mesma "classe do item" (mercadoria ou serviço); (b) a **linha do mapa** mais específica; (c) vazio. Assim o que o financeiro já escolheu uma vez com aquele fornecedor vale mais que o mapa geral.
- **Regra 3. Escolha da linha do mapa.** Entre as linhas vigentes na data da baixa, vale a que atende a **todos** os critérios preenchidos; havendo várias, a de **menor Prioridade**. Critério vazio atende a tudo.
- **Regra 4. Sem faixa de valor (decisão de 22/10/2026).** O ERP **não** compara o valor com US\$ 50.000, **não** converte moeda e **não** escolhe cotação, paridade, compra ou venda para sugerir. **Na baixa vale sempre o contrato de câmbio**, o valor efetivo que cai na conta (documento 101: `Taxa_Cambio` e `Valor_Pago_Reais` digitados do contrato). A sugestão traz o código **detalhado** (válido em qualquer valor) e o financeiro troca pelo **resumido** quando o contrato do banco assim o classifica. **Qualquer natureza da lista é aceita** na baixa; a norma só orienta, o ERP não trava por valor.
- **Regra 5. Nota com itens de naturezas diferentes.** Se os itens da nota levam a sugestões diferentes, **não sugere** e o financeiro escolhe. Não somo nem escolho "o item de maior valor".
- **Regra 6. Alternativas.** Quando a sugestão é uma das naturezas "irmãs" (por exemplo os seis códigos de prazo da importação de mercadoria), a tela mostra a sugerida e as **irmãs do mesmo grupo** para trocar com um clique. O prazo (antecipado, até 180 dias, de 181 a 360, mais de 360) **o ERP não sabe**: depende da data do embarque, que não tem campo no contas a pagar; quem classifica escolhe.
- **Regra 7. Código vencido.** Sugestão com natureza **não vigente** na data final da ECF não é oferecida (a lista já filtra, documento 100, regra 4).
- **Regra 8. Quem mantém.** Só o contador e o gestor mantêm o mapa. O financeiro **vê** a sugestão, mas não edita as linhas.
- **Regra 9. Sem efeito retroativo.** Mudar o mapa **não** muda classificações já confirmadas; só as que ainda estão `sugerida` podem ser refeitas, e só por um botão "refazer sugestões" (o usuário aciona).

## 5A. Sem parâmetro do limite de US\$ 50.000

Em 22/10/2026 você tirou a faixa. Por isso **não há** o parâmetro `limite_natureza_detalhada`, **nem** o campo `ID_Moeda` em `Cad_Ecf_Parametro`, **nem** os campos `Paridade_Contrato` do documento 104. `Cad_Ecf_Parametro` **fica como está** (limites de ativos no exterior, país a país e cartão, em reais). As perguntas Q102-3, Q102-4 e Q102-8 ficam **sem efeito**.

## 6. Linhas de partida (proposta, a validar com o contador)

Só coloquei o que **segue direto dos nomes da tabela**. O contador completa e corrige.

| Origem | Tipo | CFOP | NBS | Natureza sugerida | De onde tirei |
|------|------|------|-----|----------------------|----------------------------|
| `nota_fiscal_entrada` | pago | 3 | vazio | `12438` Importação, pagamento posterior, até 180 dias | Grupo "Comércio de bens"; **o mais comum**, mas o prazo muda o código (regra 6) |
| `nota_fiscal_saida` | recebido | 7 | vazio | `12122` Exportação, recebimento posterior, até 360 dias | Grupo "Comércio de bens"; o prazo muda o código (regra 6) |
| `distribuicao_lucro` | pago | vazio | vazio | `52443` Investimento direto, dividendos e juros sobre capital próprio | Grupo "Rendas de capitais" |

O código resumido (`12995`, compra ou venda de mercadoria) **não vai** para as linhas de partida: quem decide por ele é o contrato de câmbio, na escolha do financeiro.

**O que ficou de fora de propósito:** serviços (as famílias `46xxx` e `47xxx`), empréstimo (as famílias `72xxx` e `67xxx`, que se diferenciam por prazo e por tipo de credor), royalties e direitos autorais (`46112`, `46129`, `46136`, `47551` a `47582`). Para esses eu **preciso do contador**: a escolha depende de detalhes que não estão no cadastro (tipo do contrato, prazo, quem é o credor).

## 7. Decisões afetadas

- **Documento 100 (versão 11):** a seção 6.6 passa para a opção C **sem faixa** (10 campos) e a regra 4 ganha a ordem de fontes. Já ajustado.
- **`Cad_Ecf_Parametro` (Fase 2, Contabilidade e Fiscal):** **nada muda** (a proposta do `ID_Moeda` foi retirada).
- **Q100-7 (financeiro pré-classifica, contador corrige):** não muda; o mapa só preenche o ponto de partida.
- **Nada na revisão 20.** Só entra no dicionário quando você mandar "consolidar".

## 8. Não proponho

- Ligar o NBS direto ao código de natureza sem validação do contador.
- Gravar a natureza sem confirmação de uma pessoa.
- Deduzir o prazo (antecipado ou posterior) da data do pagamento: falta a data do embarque.
- Carregar o mapa completo agora: começa com as 5 linhas e cresce com o uso.
- Usar a "descrição" da tabela por texto (busca por palavra) para adivinhar o código.

## 9. Perguntas

**Respondidas por você (22/10/2026):** Q102-1 (opção C), Q102-2 (histórico do participante antes do mapa) e a **decisão de tirar a faixa de US\$ 50.000** (que torna sem efeito a Q102-4, o parâmetro do limite, a Q102-3, sobre os dois níveis por valor, e a Q102-8, o `ID_Moeda`).

**Ainda abertas (3)**

| Nº | Pergunta | Minha recomendação |
|-----|----------------------------------------------------|----------------------------------|
| **Q102-5** | As **3 linhas de partida** (seção 6) podem seguir como proposta para o contador validar? | Sim |
| **Q102-6** | Nota com itens de naturezas diferentes **não sugere nada** (regra 5)? | Sim |
| **Q102-7** | Seu contador conhece uma tabela que ligue **NBS** ao código de natureza? Se conhecer, ela vira a carga inicial do mapa de serviços | Perguntar ao contador |

## 10. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| `Cad_Natureza_Operacao_Sugestao` (opção C sem faixa, Q102-1) | 1 | 10 |
| **Total do documento 102** | **1** | **10** |

Sobre a revisão 20 (915 entidades e 9.878 campos): os documentos 100 e 101 com o mapa de 10 campos e o indicador de conta no exterior (Q100-9, ainda aberta) somam **920 entidades e 9.962 campos**. Sem o indicador de conta no exterior, tire 1 campo. Se o `Codigo_Referencia` do documento 99 também for aprovado, some 1 campo. Nada disso altera a revisão 20 até a consolidação.

## 11. Limites do que eu li

- Os **grupos** e os **códigos** vêm do arquivo do programa da ECF que você enviou (versão 9). A leitura dos dois níveis por valor é minha, e a Resolução BCB 277 (lida em resumo, no documento 104) a confirma; **não** usei mais essa leitura no desenho.
- As descrições de alguns códigos de empréstimo e de capitais estão **cortadas** no arquivo; por isso não os uso nas linhas de partida.
- Nenhuma linha aqui foi validada pelo contador.

# Origem: documento 110

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026 · Versão 9 (26/10/2026).*

## Detalhamento da Q100-11: Limite de R\$ 120.000 do Cartão e da Moeda no Y520 — Documento 110

> **Consolidado na revisão 22 (26/10/2026, documento 113).** A sua decisão de 26/10/2026 ("vai, com a forma real": todo pagamento ou recebimento com não residente vai ao Y520, de qualquer valor, e o limite de R\$ 120.000 é só conferência no ERP) entrou no dicionário: **saiu o valor `abaixo_do_limite`** de `Mov_Ecf_Y520_Linha.Situacao`, e os dois campos opcionais que este documento propunha (`Total_Forma_Tipo` e `Limite_Aplicado`) **não entraram**. O parâmetro `limite_cartao_exterior_anual` continua, para a conferência. Ficam com o contador a Q110-11 (informar mais que o manual exige) e a conferência do valor. As contagens abaixo ("revisão 21") são as de quando o documento foi escrito.

*Você pediu para detalhar a Q100-11 do documento 100: o limite de R\$ 120.000 vale para cartão e moeda, abaixo dele não se informa, a partir dele informa-se a forma com o detalhe? Reli o manual da ECF (leiaute 12, edição de 23/07/2026) e o desenho do documento 100. **Achei três pontos que a regra 7 do documento 100 não resolve** (seção 3), um deles com efeito direto no indicador do registro 0020. É uma proposta de desenho: **nada foi alterado no dicionário** (revisão 21: 920 entidades, 9.973 campos). Só entra depois das suas respostas e do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026 · Versão 9 (26/10/2026)

## 0. Sua resposta de 23/10/2026 e o que ela muda (versões 2 a 8)

*Você respondeu à Q100-11 em duas mensagens. Registro abaixo o que entendi, o que o manual da ECF diz sobre isso (reli o registro Y520 na edição de 23/07/2026, leiaute 12) e **uma divergência entre a sua regra e o leiaute** que precisa da sua decisão. **Nada foi alterado no dicionário** (revisão 21 segue: 920 entidades, 9.973 campos).*

**O que você disse**

1. "Sempre guardar o tipo de pagamento": **em todo pagamento ou recebimento se guarda a modalidade** (a forma do Y520).
2. "Não precisa limitar no mês a mês": o teste não é mensal.
3. No **final do ano**, se a **soma superar R\$ 120.000, por destinatário e país**, os registros saem **detalhados por modalidade** (a modalidade entra na chave); **se não superar, a modalidade fica em branco**.

**O que fica entendido (vale para a próxima consolidação)**

| Ponto | Leitura |
|---|---|
| Guardar a modalidade em toda baixa | **Já é assim.** A forma é obrigatória na baixa de título de não residente (regra 10 do documento 100, Q103-8) e nasce na classificação. Sem campo novo. |
| Teste mês a mês | **Descartado.** A leitura C da seção 3.3 sai. |
| Período do teste | **Anual e fixo**, sobre a soma do ano (leitura A da seção 3.3). **Respondido em 23/10/2026 (Q110-2a):** não se proporcionaliza; só importa na geração do bloco. A leitura B (proporcional aos meses) e o exemplo 3 das seções 3.3, 4 e 8 ficam superados. |
| Em que nível se soma | **Por destinatário (participante) e país**, no ano. Isso **substitui** a proposta da Q110-1 (por forma e tipo, somando todos os países e naturezas). Entendi que recebido e pago continuam separados, mas você não disse isso; confirmo na Q110-10. |

**O que o manual diz e não bate com a regra "modalidade em branco"** (registro Y520, edição de 23/07/2026)

- **A forma é campo obrigatório**, com valores válidos de 1 a 6. **Em branco o programa da ECF não aceita**; o campo `FORMA` é obrigatório ("Sim") e a chave do registro é `TIP_EXT + PAIS + FORMA + NAT_OPER`.
- **Não existe destinatário no Y520.** O texto manda informar "os valores consolidados por país, conforme registrado na apuração contábil". Somar por destinatário e país é, então, um critério do ERP; o arquivo continua por país, forma e natureza.
- **O limite de R\$ 120.000, no texto do manual, decide se o cartão e a moeda são informados**, não se a modalidade é detalhada. Câmbio, transferência em reais e depósito ou recursos no exterior entram **sem limite e sempre com a forma** (seção 2 deste documento).

Ou seja: o que você descreve funciona **dentro do ERP** (a modalidade guardada em cada baixa, e o contador vendo o total consolidado por destinatário e país e se passou de R\$ 120.000). **Para o arquivo**, com a forma obrigatória, uma linha "sem modalidade" não tem onde ir. Não sei se a Receita aceita outra leitura; **não consegui ver isso no manual**.

**Duas formas de fechar (preciso da sua escolha)**

| Opção | Como fica | Efeito no dicionário |
|---|---|---|
| **A. Regra do ERP só para conferência (recomendada)** | O ERP guarda a modalidade em toda baixa e mostra ao contador, por destinatário e país, a soma do ano e se passou de R\$ 120.000. **O arquivo segue o manual**: a forma sempre preenchida; cartão e moeda só vão ao Y520 quando o limite é atingido. Nenhuma linha sai com forma em branco. | Nenhum campo novo além dos dois opcionais da seção 5, que passariam a guardar o total **por destinatário e país**. |
| **B. Forma em branco no arquivo** | Abaixo do limite, a linha do Y520 sairia sem forma. **O programa da ECF recusaria** (campo obrigatório). Só faria sentido se a Receita ou o contador confirmassem outra forma de informar. | Forma da linha passaria a ser opcional e a chave do consolidado teria de aceitar vazio. **Não recomendo** sem a confirmação. |

**Perguntas novas desta versão**

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q110-9** | Opção **A** (regra do ERP só de conferência; arquivo segue o manual, forma sempre preenchida) ou **B** (forma em branco no arquivo)? | A |
| **Q110-10** | O teste de R\$ 120.000 é feito **por destinatário e país**, **recebido e pago separados**? Ou, como o texto do manual sugere, **por país** (todos os destinatários) e por forma? **Para o contador** confirmar. | **Respondida em 23/10/2026: usar a recomendação.** Seguir o que você disse (destinatário e país) no ERP; o contador confirma o que vale para o arquivo |
| **Q110-2a** | **Para o contador:** em ECF de menos de 12 meses, o limite de R\$ 120.000 vale fixo ou proporcional aos meses? | **Respondida em 23/10/2026: não proporcionalizar**; vale a soma do ano, e o teste só se faz na geração do bloco. |

**Sua escolha na Q110-9 (23/10/2026): opção A.** A regra do limite por destinatário e país é **só conferência dentro do ERP**: o ERP guarda a modalidade em toda baixa e mostra ao contador, por destinatário e país, a soma do ano e se passou de R\$ 120.000. **O arquivo segue o manual**: a forma sempre preenchida (1 a 6) e cartão e moeda só no Y520 quando o limite é atingido. **Nenhuma linha sai com forma em branco**, e a forma do consolidado continua obrigatória e parte da chave. Sem campo novo além dos dois opcionais da seção 5 (Q110-6, ainda aberta), que passariam a guardar o total por destinatário e país. **Nada foi alterado no dicionário**; entra na consolidação que você pedir.

**Situação das perguntas do documento (seção 8) depois da sua resposta:** **Q110-1** substituída pela Q110-10; **Q110-2** respondida (anual, sem teste mensal), com o detalhe na Q110-2a; **Q110-9** respondida (opção A); **Q110-10** respondida em 23/10/2026 ("usar a recomendação": no ERP o teste é por destinatário e país, recebido e pago separados; ao contador resta confirmar o que vale para o arquivo); **Q110-2a** respondida em 23/10/2026 (limite fixo, soma do ano, teste só na geração do bloco; fica sem efeito o aviso a 80% durante o ano proposto na seção 4); **Q110-3** respondida em 23/10/2026 (passou do limite, vai o total, com todos os itens); **Q110-4 a Q110-8** seguem **abertas**. Cuidado com a **Q110-7** (texto para a Receita): se você aprovar, a pergunta 9 do documento 98 precisa incluir também (e) se a forma pode ficar em branco e (f) se o limite é por destinatário. O envio continua sendo seu.

---

### 0.2 Decisão de 26/10/2026: todo pagamento ao exterior vai ao Y520, com a forma real (substitui a opção A e as seções 0 e 0.1 onde disserem o contrário)

*Você disse: "no bloco Y520 tem que ir todo o pagamento para o exterior ou recebimento, independente do valor; se tiver pagamento tem que ir; o limite de R\$ 120.000 é para indicar o tipo de pagamento". Perguntei como ficava o cartão de R\$ 40.000 abaixo do limite e você escolheu: **vai, com a forma real**. Nada foi alterado no dicionário.*

**O que fica decidido**
- **Todo pagamento ou recebimento com não residente vai ao Y520**, de qualquer valor, **com a forma que foi guardada na baixa** (cartão = 3, moeda = 6, câmbio = 1 e assim por diante). Não há linha sem forma e não há linha "abaixo do limite" fora do arquivo.
- **O limite de R\$ 120.000 deixa de mudar o que vai ao arquivo.** Continua como **conferência no ERP** (soma do ano por destinatário e país, recebido e pago separados, testada só na geração do bloco; Q110-2a e Q110-10), para o contador ver quem passou do valor do manual.
- **O indicador do 0020** (Q110-4) passa a valer "S" quando **há linha no Y520** do tipo; ou seja, a regra 11 do documento 100 de hoje (existe classificação no ano) **fica como está**, e a correção proposta na seção 0.1 **cai**. O contador continua revisando (Q100-15).

**O que isso muda nas perguntas**

| Pergunta | Situação |
|---|---|
| Q110-3 (total ou excedente) | Já respondida; sem efeito prático, porque todas as linhas vão ao arquivo |
| Q110-4 (indicador só com linhas acima do limite) | **Respondida pela decisão acima**: o indicador acompanha o Y520, que leva tudo |
| Q110-5 (parâmetro próprio da moeda; a moeda liga o indicador) | **Sem efeito**: sem corte no arquivo, não precisa de segundo parâmetro. O `limite_cartao_exterior_anual` (D-N310) fica só para a conferência |
| Q110-6 (guardar total testado e limite aplicado na linha) | **Sem efeito proposto**: a conferência é calculada na tela; os 2 campos opcionais saem da proposta (reentram se você quiser guardar o resultado) |
| Q110-7 (pergunta 9 para a Receita) | **Sem efeito**, a menos que você queira consultar assim mesmo |
| Q110-8 (valor comparado com o limite) | **Sem efeito** para o arquivo; na conferência vale o mesmo valor do Y520 |
| Q110-9 e Q110-10 | Substituídas por esta decisão (o limite é só conferência no ERP) |

**Um ponto para o contador (Q110-11).** O manual manda marcar o indicador por cartão **só a partir de R\$ 120.000** e manda informar no Y520 o cartão e a moeda **só a partir do limite**. Com a sua decisão, o ERP informa também abaixo do limite e, com a linha no arquivo, marca o indicador "S" (é o que o validador exige: linha de um tipo só existe com o indicador "S"). O validador aceita; o que o contador precisa confirmar é que **informar a mais que o manual exige** não traz problema para a empresa. Se ele disser que não convém, o corte do limite volta como parâmetro (a opção "não vai" que você não escolheu).

**Custo no dicionário.** 0 entidades e 0 campos novos. Na próxima consolidação: sai o valor `abaixo_do_limite` da enumeração `Mov_Ecf_Y520_Linha.Situacao` (hoje `{gerada, abaixo_do_limite, substituida}`) e o texto da regra 7 do documento 100 deixa de falar em corte; os 2 campos opcionais da seção 5 **não entram**.

---

### 0.1 Detalhamento da Q110-4: o indicador do 0020 conta só as linhas que vão ao arquivo?

*Você pediu para detalhar a Q110-4 (26/10/2026). Reli os campos 15 e 17 do registro 0020, o texto de abertura do Y520 e as regras de validação (manual do leiaute 12, edição de 23/07/2026). É proposta; **nada foi alterado no dicionário**.*

**O que a pergunta decide.** Como o ERP calcula `IND_REC_EXT` (campo 15) e `IND_PGTO_EXT` (campo 17). Você já respondeu (Q100-15) que **o sistema calcula e o contador revisa**; falta dizer **o que o cálculo conta**.

**O que o manual diz.**
- Câmbio, transferência internacional em reais, depósito em conta no exterior e recursos mantidos no exterior: **qualquer valor** liga o indicador, sem limite.
- Cartão de crédito: só valores iguais ou superiores a R\$ 120.000 (R\$ 10.000 por mês). Os campos 15 e 17 **não citam a moeda**; o texto de abertura do Y520 cita (Q110-5).
- O Y520 só é habilitado com o indicador "S", e duas regras do validador amarram os dois: com o indicador "S" tem de existir Y520 do tipo correspondente (`REGRA_Y520_OBRIGATORIO_R` e `_P`, **erro**), e o Y520 de um tipo só pode existir se o indicador correspondente for "S" (`REGRA_TIP_EXT_PERMITIDO`, **erro**).

**O problema.** Hoje a regra 11 do documento 100 diz que o indicador vale "S" quando existe **qualquer classificação** do tipo no ano. Com a sua decisão de que o arquivo segue o manual (opção A), o cartão abaixo do limite **não vai ao Y520**. Então:

| Situação no ano | Indicador pela regra de hoje | Y520 no arquivo | Resultado no validador |
|---|---|---|---|
| Só R$ 40.000 recebidos por cartão (abaixo do limite) | `IND_REC_EXT` = S | nenhuma linha | **Erro** (`REGRA_Y520_OBRIGATORIO_R`) |
| Só R$ 150.000 recebidos por cartão (acima do limite) | S | linhas de cartão | Ok |
| R$ 40.000 por cartão **e** um câmbio de R$ 5.000 | S | só a linha do câmbio | Ok (o câmbio não tem limite) |
| Nenhum valor do exterior | N | nenhuma | Ok |

**Proposta (o que eu recomendo).** O indicador calculado conta **só as linhas que realmente vão ao arquivo**: vale "S" quando existe, na geração do bloco, ao menos uma linha do tipo que passa para o Y520 (qualquer câmbio, transferência em reais, depósito ou recursos no exterior; cartão e moeda só se o limite foi atingido). Como o limite só é testado **na geração do bloco** (Q110-2a), o indicador também é calculado **nessa hora**, junto com o Y520, e nunca antes. Assim os dois nascem do mesmo cálculo e as duas regras do validador não discordam.

**Com isso, na prática.**
- O indicador e o Y520 saem sempre de acordo entre si, sem depender do contador lembrar de ajustar.
- O contador continua revisando (Q100-15): se ele mudar o indicador à mão e ficar diferente das linhas geradas, o ERP **avisa** (aviso, não bloqueio) que o validador da Receita vai acusar erro.
- O que não muda: os tipos R e P no mesmo arquivo (D-N315 e D-N324), a classificação guardada com a forma em toda baixa e a regra do limite por destinatário e país como conferência no ERP.

**Alternativa (não recomendo).** Manter a regra de hoje (conta toda classificação) e deixar o contador corrigir o indicador quando só houver cartão ou moeda abaixo do limite. Fica dependente de lembrar, e o erro `REGRA_Y520_OBRIGATORIO_R` ou `_P` aparece no validador quando ele esquece.

**O que esta pergunta herda das abertas:** o que vale como limite para o **arquivo** (por país ou por destinatário e país, Q110-10) e se a **moeda** liga o indicador (Q110-5). Mudando a resposta delas, o indicador acompanha, porque sai do mesmo cálculo.

**Custo no dicionário:** 0 entidades e 0 campos. Muda só o texto da regra 11 do documento 100 e a descrição de `Mov_Ecf_Y520_Linha.Situacao`, na próxima consolidação.

---

## 1. Resumo

- **O que o manual diz.** Câmbio, transferência internacional em reais e depósito ou recursos mantidos no exterior entram no Y520 **sem limite**. **Cartão de crédito** e **moeda** (nacional ou estrangeira, cheques, cheques de viagem) entram **só quando os valores forem iguais ou superiores a R\$ 120.000,00, equivalentes a R\$ 10.000,00 por mês**. A sua frase da Q100-11 ("é para não precisar detalhar; passando do valor tem que detalhar") confere com o texto.
- **O que o desenho de hoje faz.** Parâmetro `limite_cartao_exterior_anual` (R\$ 120.000, provisório, D-N310) e uma situação `abaixo_do_limite` na linha do Y520 consolidado. Mas não diz **o que se soma**, **em que período** nem **o que o limite faz com o indicador** do registro 0020.
- **Três pontos novos:**
  - **Indicador do 0020 (erro de validação).** Pela regra 11 do documento 100, `IND_REC_EXT` e `IND_PGTO_EXT` valem "sim" quando existe qualquer classificação do tipo no ano. Se o cliente só tiver cartão abaixo do limite, o indicador sairia "S", **não haveria linha no Y520**, e a regra `REGRA_Y520_OBRIGATORIO_R` (ou `_P`) do validador geraria **erro**. O indicador precisa contar só o que passa do limite.
  - **O texto do 0020 não cita a moeda.** Nos campos 15 e 17 do registro 0020 o limite aparece **só para cartão**; no texto de abertura do Y520 aparecem **cartão e moeda**. Se um cliente só tiver moeda acima do limite, o manual não deixa claro se o indicador vira "S" (e então o Y520 é habilitado).
  - **Anual ou mensal.** "R\$ 120.000, equivalentes a R\$ 10.000 por mês" pode ser lido como um total anual, como um total proporcional aos meses do período (ECF de período menor que o ano) ou como um teste mês a mês. O manual não diz.
- **Proposta:** limite **por forma e por tipo** (cartão e moeda, recebido e pago, cada um com o seu), somando **todos os países e naturezas**; teste **proporcional aos meses do período** (igual ao anual em ECF de 12 meses); atingido o limite, vai o **total** da forma; indicador conta só linhas acima do limite; **parâmetro próprio para a moeda**; e 2 campos opcionais na linha do Y520 para o contador ver o total testado e o limite usado. A norma de origem do limite eu **não achei**; por isso a leitura vai ao contador e, se você quiser, à Receita (pergunta 9 pronta na seção 8).

## 2. O que o manual diz

| Onde | O que diz (resumo) |
|---|---|
| Registro 0020, campo 15 (`IND_REC_EXT`) | "Sim" para quem **recebeu** de não residentes: valores por **câmbio**, por **transferência internacional em reais**, por **depósito em conta no exterior** (sem limite) e valores por **cartão de crédito** iguais ou superiores a R\$ 120.000, equivalentes a R\$ 10.000 por mês. **Não cita moeda.** |
| Registro 0020, campo 17 (`IND_PGTO_EXT`) | O mesmo para **pagamentos**: câmbio, transferência em reais, recursos mantidos no exterior (sem limite) e cartão com o mesmo limite. **Não cita moeda.** |
| Texto de abertura do Y520 | O registro é habilitado para quem tem os cinco casos, e a lista **inclui moeda**: valores em moeda nacional ou estrangeira, cheques ou cheques de viagem, **convertidos em reais na data de cada operação**, com o mesmo limite de R\$ 120.000, equivalentes a R\$ 10.000 por mês. |
| Y520, campo `VL_PERIODO` | Total recebido ou pago, por país, forma e natureza. O texto manda informar "valores consolidados por país, conforme registrado na apuração contábil". |
| Regras de validação | `REGRA_Y520_OBRIGATORIO_R`: com `IND_REC_EXT` = "S" tem de existir Y520 tipo R e não pode existir tipo P (e o inverso para `_P`). `REGRA_TIP_EXT_PERMITIDO`: o tipo só pode existir se o indicador correspondente for "S". |

*A regra `REGRA_Y520_OBRIGATORIO_R` e a `REGRA_Y520_OBRIGATORIO_P`, ao pé da letra, proíbem os dois tipos no mesmo arquivo. Isso já é o ponto aberto do documento 98 (D-N315 e D-N324 mantêm os dois tipos convivendo) e não muda aqui.*

## 3. O que o desenho de hoje não resolve

### 3.1 O indicador do 0020 precisa respeitar o limite

Regra 11 do documento 100: `IND_REC_EXT` calculado = existe classificação de tipo recebido no ano. Exemplo: o cliente só recebeu R\$ 40.000 de cartão de um cliente dos EUA. A linha do Y520 fica `abaixo_do_limite` e não vai ao arquivo; o indicador, porém, sairia "S", e o validador exigiria uma linha do tipo R. **Correção proposta:** o indicador calculado conta só as linhas do consolidado com situação `gerada` (acima do limite, ou de forma sem limite). O contador continua confirmando (Q100-15).

### 3.2 A moeda não aparece no texto do indicador

O limite da moeda só está no texto do Y520. Se o texto do 0020 for completo, um cliente com **só moeda** acima do limite não marcaria o indicador e o Y520 nem seria habilitado. Se o texto do Y520 for o correto, a moeda também liga o indicador. **Eu não decido**: proponho que o ERP **trate a moeda como o texto do Y520 manda** (limite próprio, e conta para o indicador) e deixe a dúvida na pergunta 9 para a Receita; o contador confirma.

### 3.3 O que é o "por mês"

Três leituras possíveis, com o mesmo parâmetro de R\$ 120.000 por ano:

| Leitura | Regra | ECF de 12 meses | ECF de 6 meses (exemplo: R\$ 70.000 de cartão) |
|---|---|---|---|
| A. Anual fixo | Total do período ≥ R\$ 120.000 | Informa se total ≥ 120.000 | Não informa (70.000 < 120.000) |
| B. Proporcional aos meses do período | Total ≥ R\$ 10.000 × meses do período | Igual à A | **Informa** (70.000 ≥ 60.000) |
| C. Mensal | Algum mês com total ≥ R\$ 10.000 | Informa se algum mês passar de 10.000, mesmo com total anual abaixo de 120.000 | Idem |

O texto "equivalentes a R\$ 10.000 por mês" sugere que o mensal é só a mesma medida em outra unidade, o que favorece **A ou B**. A diferença entre as duas só aparece na ECF de período menor que o ano (início ou encerramento de atividade, cisão, situação especial). A C é a mais exigente e a menos provável pelo texto, mas não está descartada.

## 4. Como a geração funcionaria (proposta)

- **Por tipo e forma.** Para cada tipo (recebido ou pago) e para cada forma com limite (cartão e moeda), o ERP soma o `Valor_Reais` das classificações `classificadas` do período da ECF, **líquido de estornos** (Q100-14 ainda aberta), **somando todos os países e todas as naturezas**. As formas 1, 2, 4 e 5 não têm teste.
- **Comparação.** Total da forma e do tipo ≥ limite do período (leitura B: valor anual × meses do período ÷ 12).
- **Resultado.** Se passa, **todas** as linhas daquele tipo e forma (por país e natureza) saem `gerada`, com o **total** de cada uma (não só o excedente). Se não passa, todas saem `abaixo_do_limite` e **não vão ao arquivo**, nem entram no cálculo do indicador.
- **Indicador do 0020.** `IND_REC_EXT` calculado = existe linha `gerada` de tipo R; `IND_PGTO_EXT` = idem para P.
- **Parâmetro.** Hoje o domínio `parametro_ecf` tem `limite_cartao_exterior_anual`. Proponho **um valor novo**, `limite_moeda_exterior_anual`, com a mesma carga de partida (R\$ 120.000, vigência 01/01/2026, provisório), porque o texto lista os dois separadamente e a Receita pode mudar um sem mudar o outro. É 1 valor de domínio, sem campo novo.
- **Para o contador ver.** Na tela do Y520 o ERP mostra, por tipo e forma, o **total do período**, o **limite aplicado** e se passou. Proponho guardar os dois números na linha (seção 5), para a conferência não depender de recalcular.
- **Durante o ano.** A tela de classificação avisa quando o total acumulado do cartão ou da moeda chegar a 80% do limite do período (aviso, não bloqueia; o percentual é parâmetro).

**Exemplo 1 (12 meses).** Recebido por cartão: R\$ 90.000 dos EUA e R\$ 40.000 do Canadá. Total R\$ 130.000 ≥ R\$ 120.000: as duas linhas saem (EUA 90.000 e Canadá 40.000) e `IND_REC_EXT` = "S".

**Exemplo 2 (12 meses).** Recebido em moeda: R\$ 50.000, sem outra forma. Abaixo do limite: nenhuma linha vai ao arquivo e `IND_REC_EXT` = "N" (se não houver câmbio, transferência ou depósito).

**Exemplo 3 (ECF de 6 meses).** Cartão pago: R\$ 70.000. Leitura A: abaixo, não informa. Leitura B: o limite é R\$ 60.000, informa. A pergunta Q110-2 decide.

## 5. Campos propostos

*Opcionais (Q110-6). O tipo e a forma da linha já existem em `Mov_Ecf_Y520_Linha`.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **Total_Forma_Tipo** | *número, opcional* | O total do período, em reais, da forma e do tipo da linha (somando países e naturezas), no momento da geração. Preenchido só nas formas com limite (cartão e moeda); vazio nas outras. Cada linha da mesma forma e tipo repete o mesmo total. |
| **Limite_Aplicado** | *número, opcional* | O limite em reais usado no teste, já proporcional aos meses do período (valor do parâmetro no período). Vazio nas formas sem limite. Quando o parâmetro mudar de valor, a linha guarda o que valia na geração. |

Contagem: **0 entidades, 2 campos** e **1 valor novo** em `parametro_ecf`. Mudam, só no texto, a regra 7 e a regra 11 do documento 100 e a descrição de `Mov_Ecf_Y520_Linha.Situacao`.

## 6. O que isto muda nas decisões anteriores

| Decisão | Efeito |
|---|---|
| **D-N310** (limite do cartão como parâmetro) | Continua; o parâmetro passa a ter um irmão para a moeda |
| **D-N323** (valores vigentes desde 01/01/2026) | O novo parâmetro nasce com a mesma vigência e também provisório |
| **Regra 7 do documento 100** | Reescrita: limite por tipo e forma, proporcional aos meses, total (não excedente), moeda com parâmetro próprio |
| **Regra 11 do documento 100** | Reescrita: o indicador conta só linhas `gerada` |
| **Q100-15** (indicador calculado e confirmado pelo contador) | Continua; muda só o cálculo |
| **D-N315, D-N324** (os dois tipos convivem) | Valem como estão |

## 7. O que não proponho

- **Bloquear** o pagamento ou a baixa por causa do limite: é aviso, a decisão de informar é do ERP na geração e do contador na revisão.
- **Tratar cada país separadamente** no teste: o texto fala em valores por cartão e em moeda, não por país.
- **Somar recebido e pago** num limite só: o manual traz o limite em cada indicador, o do recebimento e o do pagamento.
- **Decidir o fundamento legal** do limite. Procurei na internet a origem da expressão "equivalentes a R\$ 10.000,00 por mês" (páginas de documentação de ECF e manuais antigos da DIPJ) e **não achei** a norma nem uma explicação de como somar; fico só com o manual da ECF.

## 8. Perguntas

| Nº | Pergunta | Minha recomendação |
|--------|---------------------------------------------------|-----------------------------------------|
| **Q110-1** | O limite vale **por forma** (cartão e moeda, cada um com o seu) e **por tipo** (recebido e pago separados), somando todos os países e naturezas? | Sim |
| **Q110-2** | O teste é **proporcional aos meses do período** da ECF (leitura B, igual ao anual em 12 meses)? Ou **anual fixo** (A), ou **mês a mês** (C)? | B; o contador confirma |
| **Q110-3** | Atingido o limite, vai o **total** da forma (e não só o que passou do limite)? | **Respondida em 23/10/2026: sim.** Passou do limite, detalham-se todos os itens da forma, não só o que passou. |
| **Q110-4** | O indicador do 0020 calculado conta **só linhas acima do limite** (corrige a regra 11 do documento 100)? | Sim |
| **Q110-5** | Criar o parâmetro **`limite_moeda_exterior_anual`**, separado do do cartão, com a mesma carga de partida (R\$ 120.000, provisório)? A moeda **liga o indicador** quando passa do limite (texto do Y520)? | Sim, para as duas |
| **Q110-6** | Guardar na linha do Y520 o **total testado** e o **limite aplicado** (2 campos opcionais, seção 5)? | Sim |
| **Q110-7** | Acrescentar ao documento 98 a **pergunta 9** (texto abaixo) para a Receita? **O envio é seu**: nada foi enviado. | Sim, baixa prioridade; não bloqueia o desenho |
| **Q110-8** | **Para o contador:** o valor comparado com o limite é o mesmo que vai ao Y520 (líquido da retenção, em reais da data da operação)? E o "período" da ECF que tem menos de 12 meses conta meses inteiros ou proporcional aos dias? | Mesmo valor do Y520; meses inteiros |

**Texto pronto para a Receita (pergunta 9 do documento 98, se você aprovar a Q110-7).**

> Na ECF (leiaute 12), os campos 15 (IND_REC_EXT) e 17 (IND_PGTO_EXT) do registro 0020 citam, entre os casos que obrigam a marcar "Sim", valores por cartão de crédito "iguais ou superiores a R\$ 120.000,00, equivalentes a R\$ 10.000,00 por mês", mas não citam valores em moeda; o texto de abertura do registro Y520 cita cartão e também moeda nacional ou estrangeira, cheques e cheques de viagem, com o mesmo limite. Perguntamos: (a) o limite se aplica por forma de pagamento e por tipo (recebido e pago), somando todos os países? (b) o valor de R\$ 120.000,00 é um total anual ou se compara com R\$ 10.000,00 em cada mês? Para ECF de período menor que 12 meses, o limite é proporcional? (c) quem tiver apenas valores em moeda, acima do limite, deve marcar o indicador do 0020? (d) atingido o limite, informa-se o total da forma ou só o excedente?

## 9. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| `Mov_Ecf_Y520_Linha`: `Total_Forma_Tipo`, `Limite_Aplicado` (opcionais) | 0 | 2 |
| `parametro_ecf`: valor `limite_moeda_exterior_anual` | 0 | 0 (1 valor de domínio) |
| **Total do documento 110** | **0** | **2** |

Sobre a revisão 21 (920 entidades e 9.973 campos): **920 entidades e 9.975 campos**. A revisão 21 segue intacta até a consolidação.

## 10. Limites do que eu li

- Li o manual da ECF (leiaute 12, edição de 23/07/2026) nos campos 15 e 17 do 0020 e no registro Y520. **Não li** a norma que criou o limite, nem a Circular 3.690 do Banco Central; a leitura "equivalentes a R\$ 10.000 por mês" é minha e **não foi confirmada** pelo contador nem pela Receita.
- As páginas da internet que consultei não explicam a acumulação (só repetem o texto do manual).
- Não executei nenhum cálculo: não há dados de cliente. Os três exemplos são ilustrativos.
- O aviso a 80% do limite e o percentual são proposta minha, sem fonte.

# Origem: documento 111

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026 · Versão 15 (26/10/2026).*

## Detalhamento da Q100-13: Data da Operação e Ano do Y520 — Documento 111

> **Consolidado na revisão 22 (26/10/2026, documento 113).** O dicionário passou a ter 922 entidades e 9.998 campos. Do que este documento propôs entraram: `Cad_Tipo_Baixa` (mestre com vigência, **8 campos**) e `Cad_Tipo_Baixa_Bloco` (janela com vigência, **7 campos**, não 8: o campo `Bloco` virou **`ID_Bloco_Destino`**, porque é uma referência ao domínio novo `bloco_destino_baixa`); 3 campos em `Mov_Titulo_Baixa` e 3 em `Mov_Titulo_Encontro_Contas`; `ID_Conta_Contabil` da baixa opcional; as regras do Y520 (data, ano e base por tipo); o encontro sem soma própria no saldo do título; e o fim do valor `abaixo_do_limite`. Total deste documento: **2 entidades e 21 campos** (a contagem "cerca de 22" das seções 6 e anteriores era estimativa). As frases "nada foi alterado no dicionário" e "revisão 21" abaixo são as de quando o documento foi escrito. Ficaram abertas quatro confirmações novas (Q113-1 a Q113-4, no documento 38).

*Você pediu para detalhar a Q100-13 do documento 100: "a data da operação para o ano é a data da baixa, dentro do período da escrituração da ECF?". Reli o que o dicionário guarda de datas nas baixas e nos retornos bancários e o que o manual da ECF diz do Y520. **Achei um ponto que a resposta "sim" não resolve** (seção 2): a `Data_Baixa` do dicionário não é, necessariamente, a data em que o dinheiro saiu ou entrou. É proposta de desenho: **nada foi alterado no dicionário** (revisão 21: 920 entidades, 9.973 campos). As perguntas abertas ficam no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026 · Versão 15 (26/10/2026)

**Sua resposta mais recente (26/10/2026):** "sim" às **Q111-2** e **Q111-3** (ano pela ECF cujo período contém a data, estorno na data do próprio estorno, aviso sem bloqueio), e a regra nova de que **"a baixa pode ser por não pagamento, por alguma outra coisa; só entra a baixa por pagamento"**, registrada como **Q111-4 respondida** (seção 3.5). Isso abriu a **Q111-5**, que você respondeu em seguida: **"quando um título for baixado tem que ter o tipo da baixa; dentro os tipos têm os que têm movimentação financeira e outros sem movimentação financeira"**. Registrei: toda baixa leva um **tipo de baixa**, e cada tipo é **com** ou **sem movimentação financeira** (seção 3.5, com o desenho para você ver). Depois você respondeu a **Q111-6**: os tipos **têm que ser cadastráveis**; normalmente são **pagamento, recebimento, perda, desconto e encontro de contas**, e o encontro de contas **não movimenta o financeiro ou movimenta com valor menor**. Registrei (seção 3.5); o encontro de contas mostrou que "com ou sem movimentação" não cabe num sim ou não, o que abriu a **Q111-9** e a **Q111-10**. Por fim, a **Q111-7**: "só os que têm movimentação monetária" (respondida; seção 3.5). Depois, **Q111-9: sim** (o encontro de contas vira baixa de tipo encontro em cada título e `Mov_Titulo_Encontro_Contas` continua como agrupador das duas pontas). Por último, a **Q111-10**: "no caso do encontro de contas, os valores que entram no Y520 são o integral de cada operação, apesar de a transferência ser reduzida ou zero". Isso **muda** o que eu tinha proposto (Y520 só pelo dinheiro): o Y520 passa a levar o **valor integral de cada título compensado**, e o campo `Valor_Financeiro` deixa de ser necessário para o Y520 (seção 3.5). Abriu a **Q111-11**. Por fim, a **Q111-8: sim** (entidade nova `Cad_Tipo_Baixa`), com um pedido seu: **um campo a mais no tipo para dizer se ele entra no Y520 pelo valor financeiro ou pelo bruto, para saber o que vai para o outro bloco quando tiver**. Registrei como `Base_Y520` no tipo (seção 3.5); isso **traz de volta o `Valor_Financeiro`** na baixa (o dinheiro movimentado), agora para os tipos que entram pelo valor financeiro. Depois, a **Q111-11**: **"tem que ter a baixa do contas a pagar pelo valor do contas a pagar, a baixa do contas a receber pelo valor do contas a receber, e no banco ou caixa a diferença; mas ter a amarração desta operação"**. Isso **substitui** a minha proposta de baixa normal à parte para a diferença: cada título é baixado pelo **seu valor** e a diferença em dinheiro vai ao banco ou caixa, tudo amarrado pelo encontro (seção 3.5, com os campos para você ver). Depois, a **Q111-12**: **"hoje só tem o Y520, porém não consigo prever e como vai entrar em outro bloco no futuro"**. Registrei: não há outro bloco hoje; o desenho precisa aguentar blocos futuros que você não sabe prever, o que abriu a **Q111-14** (um campo por bloco ou uma linha por bloco, seção 3.5). Depois, **Q111-13: correto** (os campos do encontro: `ID_Encontro` na baixa; `Valor_Diferenca`, `Sentido_Diferenca` e `ID_Conta_Contabil` no `Mov_Titulo_Encontro_Contas`; e o lote do encontro com a perna do banco). Por fim, **Q111-14: opção B** (uma linha por bloco em `Cad_Tipo_Baixa_Bloco`; o `Base_Y520` sai do tipo e vira a primeira linha de cada tipo; seção 3.5). Por último, **Q111-15: único para todo o grupo** (os tipos de baixa não têm empresa; a baixa de cada empresa usa o mesmo cadastro, como o `Cad_Classe_Sistema`). **Todas as perguntas do documento 111 estão respondidas** (as confirmações do contador seguem no documento 38). Nada foi alterado no dicionário; falta a sua ordem de "consolidar" para entrar na revisão 22. *Correção:* nas versões 8 e 9 uma parte da seção 3 saiu duplicada por erro meu; a versão 10 corrigiu.

**Resposta anterior (26/10/2026): "sim, data da baixa que é a data de pagamento".** Registrei como **Q111-1 respondida: sim**, a data da operação do Y520 é a data de pagamento (dinheiro que saiu ou entrou). Para a baixa manual, a `Data_Baixa` já é essa data. Para a baixa automática por retorno bancário, o dicionário define `Data_Baixa` como a data de **processamento**; então o ERP continua copiando, para o Y520, a `Data_Ocorrencia` do retorno (data do pagamento no banco), e não mexe na definição de `Data_Baixa`, que serve também à contabilização. Se você quiser que a própria `Data_Baixa` passe a ser sempre a data do pagamento (inclusive nas baixas automáticas), é mudança na `Mov_Titulo_Baixa` e me diga. **Q111-2 e Q111-3 seguem abertas** (ano pela ECF cujo período contém a data, com o estorno na data do próprio estorno; aviso para operação em ano já gerado).

## 1. Resumo

- **O que a Q100-13 pergunta.** O ano em que um pagamento ou recebimento entra no Y520 é o ano da **data da baixa**, dentro do **período da escrituração da ECF**? Hoje o dicionário já diz isso em dois campos de `Mov_Ecf_Operacao_Exterior`: `Data_Operacao` ("da baixa, `Data_Baixa`") e `Ano_Calendario` ("o ano da ECF, pela data da operação e pelo período da escrituração").
- **O que o manual diz.** O Y520 **não tem campo de data**. O único ponto sobre tempo é a nota da natureza: os códigos devem ser os vigentes **na data final da ECF, para todas as operações ocorridas durante o ano da escrituração**. O campo `VL_PERIODO` é o total recebido ou pago no período. Ou seja: o ano vem da **data em que a operação ocorreu**, e o manual não diz qual data (contrato, liquidação ou crédito).
- **O achado.** A `Data_Baixa` do `Mov_Titulo_Baixa` é, na baixa automática por retorno bancário, a data em que a baixa foi **processada no sistema**. O próprio dicionário diz que ela pode divergir da data em que o retorno chegou (retorno na sexta, processamento na segunda). Para o Y520, essa diferença pode **trocar o ano**: pagamento liquidado em 30/12 e processado em 02/01 cairia no Y520 do ano seguinte.
- **A boa notícia.** O dicionário já guarda a data certa na outra ponta: `Mov_Retorno_Bancario_Item.Data_Ocorrencia` ("a data em que o banco registra o evento, por exemplo o pagamento"), ligada à baixa por `ID_Baixa_Gerada`. **Não precisa de campo novo**: muda só de onde o `Data_Operacao` copia a data.
- **Proposta:** `Data_Operacao` = data em que o dinheiro saiu ou entrou (na baixa automática, a `Data_Ocorrencia` do retorno; na baixa manual, a `Data_Baixa`, que o usuário informa); o ano é o da ECF cujo período contém essa data; estorno pela data do próprio estorno; e aviso quando uma operação cai em ano cujo Y520 já foi gerado.

## 2. O que o dicionário guarda hoje

| Onde | Campo | O que é |
|---|---|---|
| `Mov_Titulo_Baixa` | `Data_Baixa` | Na baixa automática: a data em que a baixa foi **processada e lançada** no sistema; pode divergir da data do retorno. Na manual, a data da baixa dada pelo usuário |
| `Mov_Titulo_Baixa` | `Data_Recebimento_Cnab` | A data em que o retorno bancário **chegou** à Mlegate (só na automática) |
| `Mov_Retorno_Bancario_Item` | `Data_Ocorrencia` | A data em que o **banco registra o evento** (por exemplo, o pagamento); ligada à baixa por `ID_Baixa_Gerada` |
| `Mov_Credito` | `Data_Credito` | A data do adiantamento em dinheiro (Y520 na data do adiantamento, regra 14 do documento 100) |
| `Mov_Ecf_Operacao_Exterior` | `Data_Operacao`, `Ano_Calendario` | Hoje: da `Data_Baixa`; o ano da ECF pela data e pelo período da escrituração |

**Exemplo.** Título em dólar pago por câmbio, liquidado pelo banco em 30/12/2026 (`Data_Ocorrencia`); o retorno chega em 30/12 e o ERP processa em 02/01/2027 (`Data_Baixa`). Com a regra de hoje o valor entra no Y520 de **2027**, mas o dinheiro saiu em **2026**.

## 3. Pontos e proposta

### 3.1 Qual data é "a data da operação"

| Opção | Como fica | Observação |
|---|---|---|
| **A. `Data_Baixa` (como está)** | Simples, uma data só | Erra o ano nas baixas automáticas processadas depois da virada |
| **B. Data em que o dinheiro saiu ou entrou (recomendada)** | Baixa automática: `Data_Ocorrencia` do retorno ligado; baixa manual: `Data_Baixa` (informada na data do pagamento); adiantamento: `Data_Credito` | Sem campo novo; só muda a descrição de `Data_Operacao` e a regra 1 do documento 100 |

Fica a dúvida do **câmbio**: a data do pagamento do título em moeda estrangeira pode ser a do contrato de câmbio ou a da liquidação na conta. Pelo seu princípio (vale o valor efetivo que cai na conta), a recomendação é a **data da liquidação**. O manual não diz; é ponto do contador (seção 5).

### 3.2 Qual ECF recebe a operação

O ano do Y520 é o da **ECF cujo período contém a data da operação**. O período vem do registro de abertura da ECF (data inicial e final). Numa ECF de período menor que o ano (início, encerramento, cisão, situação especial), o que está fora do período vai para a ECF que o contém, ou nenhuma. Como o limite de R$ 120.000 deixou de cortar o arquivo (documento 110, seção 0.2), o período mais curto não muda mais nenhum teste; só decide **em qual ECF** a operação entra.

### 3.3 Estorno, cancelamento e devolução

Pelo que você disse na Q100-14, o estorno reduz o pagamento. A data é a **do próprio estorno** (a baixa negativa), no ano em que ele ocorre. Estorno em ano diferente do pagamento pode deixar a chave negativa naquele ano: ponto do contador já aberto no documento 38.

### 3.4 Operação lançada depois que o Y520 do ano já foi gerado

Baixa ou crédito lançado em janeiro com data do ano anterior, quando o Y520 desse ano já foi gerado. Proposta: a classificação nasce com o ano da data real e o ERP **avisa** o contador de que há operação nova em ano gerado (sem bloquear). Gerar de novo cria a geração seguinte (`Numero_Geracao` + 1) e a anterior fica `substituida`, como já está no documento 100.

### 3.5 Tipo da baixa: com e sem movimentação financeira (Q111-4 e Q111-5)

**Suas respostas (26/10/2026):** "a baixa pode ser por não pagamento, por alguma outra coisa; só entra a baixa por pagamento" (Q111-4) e "quando um título for baixado tem que ter o tipo da baixa; dentro os tipos têm os que têm movimentação financeira e outros sem movimentação financeira" (Q111-5).

**O que o dicionário tem hoje** (`Mov_Titulo_Baixa`): só `Origem_Tipo` com três valores: `automatica_cnab` (retorno bancário), `manual` (o usuário dá a baixa) e `vinculacao_dctfweb` (baixa **sem movimento de caixa**, por dedução, compensação ou retenção na DCTFWeb). Ele diz **como** a baixa nasceu, não **por quê**. Não há motivo ou tipo da baixa, e `ID_Conta_Contabil` (de onde saiu ou para onde entrou o dinheiro) é obrigatório em todas. Outras formas de extinguir um título são entidades à parte: crédito aplicado (`Mov_Credito_Aplicacao`), encontro de contas (`Mov_Titulo_Encontro_Contas`), reprogramação e título cancelado (`Mov_Titulo.Status`).

**Proposta de desenho (não aplicada):** uma entidade nova de cadastro e um campo na baixa.

| Onde | Campo | Descrição proposta |
|---|---|---|
| `Cad_Tipo_Baixa` (nova) | `ID_Tipo_Baixa` | Identificador |
| | `Codigo`, `Descricao` | O tipo, **cadastrável pelo usuário** (Q111-6). Tipos de partida: pagamento, recebimento, perda, desconto, encontro de contas |
| | `Movimenta_Financeiro` | Três valores {`sempre`, `nunca`, `variavel`}: **sempre** = o dinheiro entra ou sai (pagamento, recebimento); **nunca** = baixa que não é pagamento nem compensação (perda, desconto); **variavel** = compensação entre obrigações, com dinheiro reduzido ou zero (encontro de contas). Diz se a baixa **pede conta de banco ou caixa** |
| `Cad_Tipo_Baixa_Bloco` (nova, **Q111-14 opção B**) | `ID_Tipo_Baixa_Bloco`, `ID_Tipo_Baixa`, `Bloco`, `Base`, vigência | Uma linha por tipo e por bloco. `Bloco` é um domínio, **hoje só `y520`**. `Base` tem três valores {`nao_entra`, `valor_financeiro`, `valor_bruto`}: se a baixa desse tipo entra naquele bloco e por qual valor (o dinheiro movimentado ou o bruto, o integral da operação). Linhas de partida para o `y520`: pagamento e recebimento = `valor_financeiro`; encontro de contas = `valor_bruto`; perda e desconto = `nao_entra`. É o usuário que decide por tipo, ao cadastrar. Com vigência: a `Base` que vale é a da data da operação |
| | Vigência | O mesmo padrão de versões dos outros cadastros: um tipo pode ser descontinuado sem apagar o histórico |
| `Mov_Titulo_Baixa` | `ID_Tipo_Baixa` | **Obrigatório em toda baixa**, manual ou automática. Na automática, o ERP preenche o tipo de pagamento; na manual, o usuário escolhe, sem valor padrão |
| `Mov_Titulo_Baixa` | `Valor_Pago_Reais` (já existe) | O valor **bruto** da baixa em reais (o integral da operação). É o que o Y520 lê quando o tipo tem a `Base` da linha `y520` do tipo = `valor_bruto` |
| `Mov_Titulo_Baixa` | `Valor_Financeiro` (novo, opcional) | O dinheiro **efetivamente movimentado por esta baixa**, em reais. É o que o Y520 lê quando o tipo tem a `Base` da linha `y520` do tipo = `valor_financeiro`. Pagamento e recebimento: igual ao valor da baixa. **Baixa de tipo encontro: zero**, porque o dinheiro do encontro é a diferença, que vai para o banco ou caixa **no encontro**, não em uma das duas baixas |
| `Mov_Titulo_Baixa` | `ID_Encontro` (novo, opcional) | A **amarração**: preenchido nas baixas de tipo encontro, aponta para o encontro que as gerou; as duas baixas (a pagar e a receber) apontam para o mesmo `ID_Encontro` |
| `Mov_Titulo_Baixa` | `ID_Conta_Contabil` | Obrigatório **só quando `Valor_Financeiro` é maior que zero**; vazio nas baixas de tipo encontro (o banco ou caixa do encontro fica no próprio encontro, abaixo) |
| `Mov_Titulo_Encontro_Contas` (existe) | `ID_Titulo_Pagar`, `ID_Titulo_Receber`, `Valor_Encontro` | Continuam. `Valor_Encontro` é a parte compensada (a menor das duas). O valor de cada baixa é o do **seu título** na operação |
| `Mov_Titulo_Encontro_Contas` | `Valor_Diferenca` (novo, opcional) | A diferença em dinheiro: valor do a pagar menos o do a receber, em módulo, em reais; zero ou vazio quando um compensa o outro por inteiro |
| `Mov_Titulo_Encontro_Contas` | `Sentido_Diferenca` (novo, opcional) | {`pagamos`, `recebemos`}: quem paga a diferença. Obrigatório quando `Valor_Diferenca` é maior que zero |
| `Mov_Titulo_Encontro_Contas` | `ID_Conta_Contabil` (novo, opcional) | Banco, caixa ou aplicação por onde passou a diferença; obrigatório quando `Valor_Diferenca` é maior que zero. O `ID_Lote` do encontro passa a incluir essa perna (débito ou crédito de banco ou caixa) |
| `Mov_Conciliacao_Bancaria` (existe) | `Origem_Tipo` = `mov_titulo_encontro_contas` | **Já existe**: a linha do extrato da diferença é conciliada contra o encontro, sem campo novo |

**Regra do Y520 (Q111-7, Q111-8 e Q111-10, respondidas em 26/10/2026):** a baixa de título de participante não residente entra no Y520 **conforme a `Base` da linha `y520` do seu tipo** (`Cad_Tipo_Baixa_Bloco`): `nao_entra` não gera `Mov_Ecf_Operacao_Exterior`; `valor_financeiro` entra pelo dinheiro movimentado (`Valor_Financeiro`); `valor_bruto` entra pelo valor integral da operação (`Valor_Pago_Reais`), **mesmo que a transferência seja reduzida ou zero** (Q111-10). Pagar ou receber vem do título. No encontro de contas, cada título compensado entra pelo seu valor compensado: o a pagar como pago e o a receber como recebido. A diferença em dinheiro **não é uma terceira baixa**: ela vai para o banco ou caixa, ligada ao encontro (Q111-11), e **já está dentro do valor bruto** do título maior; por isso **não entra de novo** no Y520 e não há contagem dupla. "Só os que têm movimentação monetária" (Q111-7) fica garantido pela configuração de partida: perda e desconto são `nao_entra`. O desconto e o abatimento já reduzem o pagamento porque o valor do Y520 é o líquido da baixa (Q100-14).

**Exemplo (Q111-11).** Título a pagar de US$ 100 e título a receber de US$ 80 do mesmo não residente, câmbio R$ 5,00. O encontro gera: **baixa do a pagar por US$ 100** (R$ 500) e **baixa do a receber por US$ 80** (R$ 400), as duas de tipo encontro e amarradas ao mesmo encontro; e, **no banco ou caixa, a diferença de US$ 20** (R$ 100, paga). Y520: **pago R$ 500 e recebido R$ 400**; os R$ 100 do banco já estão nos R$ 500 pagos.

**Blocos futuros (Q111-12 e Q111-14, respondidas).** Hoje só existe o Y520 e o futuro não dá para prever; por isso vale a **opção B**: a base por bloco fica em linhas de `Cad_Tipo_Baixa_Bloco`, e **um bloco novo é uma linha nova** por tipo, sem mudar a estrutura (o princípio do dicionário de que "um domínio novo é uma linha nova, nunca uma tabela nova"). A regra de leitura é a mesma em qualquer bloco: o bloco lê a `Base` da sua linha e, conforme ela, o `Valor_Financeiro` ou o `Valor_Pago_Reais` da baixa. **Não desenhei os campos de nenhum bloco futuro**; o que cada bloco novo exigir além da base (data, chave, agrupamento) é desenhado quando ele aparecer.

**Entidade nova (Q111-8, respondida: sim).** `Cad_Tipo_Baixa` é uma entidade própria, e não um domínio de `Cad_Classe_Sistema`, porque o cadastro genérico não tem coluna para os dois indicadores (`Movimenta_Financeiro` e a base por bloco).

**Relação com `Origem_Tipo`:** continuam os dois campos. `Origem_Tipo` diz o canal (retorno, manual, DCTFWeb); o tipo diz a natureza da baixa. A `vinculacao_dctfweb` passaria a ter um tipo próprio, sem movimentação financeira.

**Como o encontro de contas se encaixa (Q111-9 e Q111-11, respondidas):** o encontro continua sendo a entidade `Mov_Titulo_Encontro_Contas`, que agora é o **agrupador da operação inteira**: aponta para os dois títulos, para as **duas baixas de tipo encontro** (cada uma pelo valor do seu título, com `ID_Encontro` na baixa) e carrega a **diferença em dinheiro** com a conta de banco ou caixa. A conciliação bancária da diferença já aponta para o encontro. Efeito: o saldo do título cai pela baixa, e o encontro deixa de ser uma segunda fonte de redução; na consolidação preciso varrer quem calcula o saldo (a regra "saldo = valor do título menos as baixas, mais os encontros" do documento 08) para não contar a compensação duas vezes, e a trava do período de fechamento vale para as duas baixas e para a perna do banco. **Limite:** encontro entre título em uma moeda e título em outra (por exemplo, a pagar em dólar e a receber em euro) não foi tratado; a diferença é em reais.

**Sem dúvida pendente para você neste documento.** A lista de tipos de partida é a sua (Q111-6); você pode cadastrar outros.

## 4. Perguntas

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q111-1** | `Data_Operacao` passa a ser a **data em que o dinheiro saiu ou entrou** (opção B: `Data_Ocorrencia` do retorno na baixa automática; `Data_Baixa` na manual)? | **Respondida em 26/10/2026: sim.** |
| **Q111-2** | O ano do Y520 é o da **ECF cujo período contém a data**; estorno pela data do próprio estorno; operação fora de qualquer período avisa o contador? | **Respondida em 26/10/2026: sim.** |
| **Q111-3** | Operação com data de ano já gerado: **aviso ao contador**, sem bloquear a baixa? | **Respondida em 26/10/2026: sim.** |
| **Q111-4** | Só a baixa **por pagamento** entra no Y520; baixa por outro motivo (não pagamento) fica de fora? | **Respondida em 26/10/2026: sim** (sua regra: "só entra a baixa por pagamento"). |
| **Q111-5** | Toda baixa tem **tipo da baixa**, com e sem movimentação financeira? | **Respondida em 26/10/2026: sim** ("quando um título for baixado tem que ter o tipo da baixa; os tipos têm movimentação financeira ou não"). |
| **Q111-6** | Quais são os **tipos de baixa** e quais têm movimentação financeira? | **Respondida em 26/10/2026:** cadastráveis; normalmente pagamento, recebimento, perda, desconto e encontro de contas (este não movimenta o financeiro ou movimenta com valor menor). |
| **Q111-7** | No Y520 entra só o tipo "pagamento" e "recebimento", ou todo tipo com movimentação financeira? | **Respondida em 26/10/2026: todo tipo com movimentação monetária** ("só os que têm movimentação monetária"). |
| **Q111-8** | Entidade nova `Cad_Tipo_Baixa` ou domínio no cadastro genérico? | **Respondida em 26/10/2026: sim, entidade nova**, com a base por bloco (entra no Y520 pelo valor financeiro ou pelo bruto), que pela Q111-14 fica em `Cad_Tipo_Baixa_Bloco`. |
| **Q111-9** | O **encontro de contas** vira baixa de tipo encontro em cada título, (indicador `variavel`)? E a entidade `Mov_Titulo_Encontro_Contas` continua como agrupador das duas pontas? | **Respondida em 26/10/2026: sim.** |
| **Q111-10** | No Y520, o encontro de contas com não residente entra só pela parte em dinheiro? | **Respondida em 26/10/2026: não; entra o valor integral de cada operação**, mesmo com a transferência reduzida ou zero. |
| **Q111-11** | A diferença em dinheiro de um encontro: baixa normal à parte ou dentro da baixa de encontro? | **Respondida em 26/10/2026:** cada título é baixado pelo seu valor, a diferença vai ao banco ou caixa, com a amarração da operação. |
| **Q111-12** | O "outro bloco" do seu pedido é um bloco que já existe? | **Respondida em 26/10/2026:** hoje só existe o Y520; não dá para prever como vai entrar em outro bloco no futuro. |
| **Q111-13** | Confirma os campos do encontro: `ID_Encontro` na baixa; `Valor_Diferenca`, `Sentido_Diferenca` e `ID_Conta_Contabil` no `Mov_Titulo_Encontro_Contas`; e o lote do encontro com a perna do banco? | **Respondida em 26/10/2026: correto.** |
| **Q111-14** | Como guardar a base por bloco no tipo: A um campo por bloco ou B uma linha por bloco em `Cad_Tipo_Baixa_Bloco`? | **Respondida em 26/10/2026: opção B.** |
| **Q111-15** | O cadastro de tipos de baixa (`Cad_Tipo_Baixa` e `Cad_Tipo_Baixa_Bloco`) é único para o grupo ou por empresa? | **Respondida em 26/10/2026: único para todo o grupo.** Sem `ID_Empresa` nos dois cadastros. |

## 5. Para o contador

- No pagamento por câmbio, a data da operação para o Y520 é a do **contrato de câmbio**, a da **liquidação** ou a do **crédito na conta**? (Recomendo a liquidação.)
- O estorno em ano diferente do pagamento reduz o ano do estorno, mesmo que a chave feche negativa?
- Encontro de contas com um não residente entra no Y520 pelo valor integral de cada operação, também quando **não há transferência** (sua decisão, Q111-10): o contador confirma. E qual **FORMA** (1 a 6) se usa, já que as seis formas do manual não incluem compensação? (Provisório: o usuário escolhe a forma na baixa, sem padrão.) A compensação de adiantamento já está tratada (o adiantamento entra na data dele e o título entra pelo valor menos a compensação).

## 6. Contagem e limites

0 entidades e 0 campos. Mudam, só no texto, a descrição de `Mov_Ecf_Operacao_Exterior.Data_Operacao` e `Ano_Calendario` e a regra 1 do documento 100, na próxima consolidação; **com as suas respostas da Q111-4 a Q111-14**, entram também: **2 entidades novas** (`Cad_Tipo_Baixa`, com cerca de 8 campos, e `Cad_Tipo_Baixa_Bloco`, com cerca de 8, os dois com o padrão de versão e vigência); **3 campos** em `Mov_Titulo_Baixa` (`ID_Tipo_Baixa`, `Valor_Financeiro` e `ID_Encontro`); **3 campos** em `Mov_Titulo_Encontro_Contas` (`Valor_Diferenca`, `Sentido_Diferenca` e `ID_Conta_Contabil`); a mudança de `ID_Conta_Contabil` da baixa para obrigatório só quando `Valor_Financeiro` é maior que zero; o encontro de contas gerando baixa em cada título (com a varredura do cálculo do saldo); e a regra do Y520 pela `Base` do tipo. Soma aproximada: 2 entidades e cerca de 22 campos; **a contagem exata sai na consolidação**. A contagem final sai na consolidação.

Li o dicionário (módulos 08 e 09) e o registro Y520 do manual do leiaute 12 (edição de 23/07/2026). **Não verifiquei** como o retorno bancário de uma ordem de pagamento ao exterior traz a data (o canal real das ordens, documento 107, não está confirmado) e não testei nada com dados. A leitura de qual data o contador adota é minha e não foi confirmada por ele.

# Origem: documento 114

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026 · Versão 2 (26/10/2026).*

## Detalhamento da Q113-3: Lançamento Contábil do Encontro de Contas — Documento 114

*Você pediu para detalhar a Q113-3 do documento 113: "a baixa de tipo encontro fica sem `ID_Lote`; o lançamento contábil é o do encontro, com a perna do banco?". Reli como o dicionário liga a baixa ao lançamento, o que o documento 101 diz da variação cambial na quitação e o que a revisão 22 gravou no encontro. **A pergunta tem uma parte já respondida (a perna do banco, Q111-13) e uma parte que ficou aberta: o que a baixa de encontro guarda em `ID_Lote`.** Ao montar o exemplo em moeda estrangeira achei mais três pontos que a Q113-3 não cobria (variação cambial, valor novo no domínio do lote e retenção na fonte). É proposta de desenho: **nada foi alterado no dicionário**, que segue na revisão 22.*

Mlegate · Alberto Beyeler · Outubro de 2026 · Versão 2 (26/10/2026)

**Sua resposta (26/10/2026):** "sim, está correto". Li como a **recomendação do documento em cada pergunta**: **Q114-1 opção B**, **Q114-2 sim**, **Q114-3 sim** e **Q114-4 sim** (a retenção é feita no encontro, e o contador confirma). Registrei só no documento 38; o dicionário segue na revisão 22 e recebe isto, sem campo novo, na próxima consolidação.

## 1. Resumo

O lançamento do encontro é **um só**, no `Mov_Titulo_Encontro_Contas.ID_Lote`: baixa a obrigação a pagar, baixa o direito a receber e leva a diferença em dinheiro ao banco ou caixa. Isso você já confirmou (Q111-13, "correto"). O que sobra é o que **cada baixa de tipo encontro** guarda em `Mov_Titulo_Baixa.ID_Lote`, e há três saídas (seção 3). **Recomendo a B**: as duas baixas apontam **o mesmo lote do encontro**. Não cria campo; muda só o texto do campo. Hoje o dicionário diz "vazio" (opção A), que foi leitura minha.

Em título em moeda estrangeira há ainda a **variação cambial realizada** de cada ponta, e o exemplo da seção 4 mostra como ela fecha com a diferença em dinheiro. Há também **1 valor novo** proposto para `Mov_Lote_Lancamento.Origem_Tipo` e **1 ponto de retenção na fonte**, que é do contador. **Total do documento: 0 entidades e 0 campos.**

## 2. O que o dicionário já diz

| Onde | O que diz hoje (revisão 22) |
|---|---|
| `Mov_Titulo_Encontro_Contas.ID_Lote` | O lançamento do encontro: débito da obrigação a pagar, crédito do direito a receber e a perna de banco, caixa ou aplicação com a diferença em dinheiro (`ID_Conta_Contabil`). `Origem_Tipo` do lote = `outro` "nesta v1" |
| `Mov_Titulo_Baixa.ID_Lote` | Nas baixas de tipo encontro fica **vazio**; o lançamento é o do encontro |
| `Mov_Titulo_Baixa.ID_Encontro` | As duas baixas apontam o mesmo encontro |
| `Mov_Titulo_Baixa.Valor_Financeiro` | Zero nas baixas de tipo encontro; o dinheiro é a diferença, que vai ao banco no próprio encontro |
| Documento 101, seção 4, item 5 | Na quitação, o contabilizado é o valor na moeda pela **última taxa contabilizada**, o efetivo é o `Valor_Pago_Reais`, e a diferença é a **variação realizada**, em lote com `Origem_Tipo` = `variacao_cambial` |
| Documento 111, Q111-10 | No Y520, o encontro entra pelo **valor integral** de cada ponta (pago e recebido), com a taxa do encontro |

## 3. O que `Mov_Titulo_Baixa.ID_Lote` guarda numa baixa de encontro

| Opção | Como fica | Vantagem | Risco |
|---|---|---|---|
| **A. Vazio** (o que está no dicionário) | Só o encontro aponta o lote | Cada fato é lançado uma vez e a baixa não aponta nada | Quem sai da baixa para chegar ao lançamento (relatório, auditoria, a linha do Y520 que aponta a baixa) **precisa saber que, neste tipo, o caminho é pelo encontro**. Baixa sem `ID_Lote` pode ser lida como "baixa não contabilizada" |
| **B. O mesmo lote do encontro** (recomendada) | As duas baixas e o encontro apontam **o mesmo lote**, que continua sendo um só | A navegação é igual à das outras baixas: baixa, lote, lançamentos. Nada é lançado duas vezes, porque o lote é um | `ID_Lote` deixa de ser "um lote por baixa". Estornar **uma** baixa de encontro passa a ser estornar o encontro inteiro (as duas baixas e o lote), o que é o certo |
| **C. Um lote por baixa** | Cada baixa tem o seu lote, com uma conta transitória "encontro de contas a compensar" que sempre volta a zero; o encontro leva só o lote da diferença no banco | O Motor de Regras trata a baixa de encontro como as outras | Cria uma conta nova, partidas a mais, e o saldo da transitória fica errado se só uma ponta for estornada |

**Recomendação: B.** Como `Valor_Financeiro` é zero nas duas baixas, o que muda para o resto do ERP é só o texto da regra: "o lote do encontro, compartilhado pelas duas baixas e pelo encontro". Se você prefere a A, nada muda no dicionário.

## 4. Exemplo

**Em reais, mesmo participante.** A pagar de R$ 500 e a receber de R$ 400. Diferença de R$ 100, paga por nós.

| Lançamento do encontro | Débito | Crédito |
|---|---|---|
| Fornecedores a pagar (o título a pagar) | 500 | |
| Clientes a receber (o título a receber) | | 400 |
| Banco | | 100 |

**Em dólar, com variação.** A pagar de US$ 100, contabilizado na última taxa a 4,90 (R$ 490). A receber de US$ 80, contabilizado a 5,10 (R$ 408). A taxa do encontro, digitada por quem o lança, é 5,00. O efetivo é R$ 500 no a pagar e R$ 400 no a receber (é o que vai ao Y520, Q111-10). A diferença é US$ 20 a 5,00, ou R$ 100, paga por nós.

| Lote | Linha | Débito | Crédito |
|---|---|---|---|
| Encontro (contabilizado) | Fornecedores a pagar | 490 | |
| | Clientes a receber | | 408 |
| | Banco (a diferença no contabilizado) | | 82 |
| Variação cambial realizada | Perda no a pagar: efetivo 500 contra contabilizado 490 | 10 | |
| | Perda no a receber: efetivo 400 contra contabilizado 408 | 8 | |
| | Banco (o resto do que saiu) | | 18 |

O banco recebe 82 + 18 = **R$ 100**, igual ao `Valor_Diferenca` do encontro, que é o que o extrato mostra. Este desenho é a **minha leitura** do item 5 do documento 101 aplicada ao encontro; o lançamento exato da variação na baixa comum não está escrito linha a linha em nenhum documento.

## 5. Outros pontos

- **Valor novo no domínio do lote.** `Mov_Lote_Lancamento.Origem_Tipo` já tem `variacao_cambial`, `baixa_titulo` e outros, e o encontro cai em `outro`. Proponho o valor **`encontro_contas`** (1 valor no domínio, sem campo), para o contador achar os lançamentos de encontro e para os relatórios os separarem.
- **Participantes diferentes** (Q113-8 e Q113-9, abertas). Cada ponta do lançamento fica com o participante do seu título, e a perna do banco com o `ID_Participante_Diferenca`. O razão por participante é a confirmar na implementação.
- **Estorno.** Estornar o encontro estorna o lote, as duas baixas e, se houver, a variação realizada; a trava de período vale para tudo isso (já dito no documento 08).
- **Retenção na fonte.** O título a pagar pode ter retenção (IR, CSRF, INSS, ISS), que o dicionário liga à **baixa** (`Mov_Titulo_Retencao.ID_Baixa`). Se a baixa é de encontro, a estrutura aguenta, mas **não está dito** se a retenção acontece no encontro nem de onde sai o valor retido, já que não há dinheiro na baixa. É ponto do contador (seção 7).

## 6. Impacto no dicionário

| Item | Mudança |
|---|---|
| Entidades e campos | **0 e 0** |
| `Mov_Titulo_Baixa.ID_Lote` | Só o texto (se B: "o lote do encontro, compartilhado") |
| `Mov_Titulo_Encontro_Contas.ID_Lote` | Só o texto (cita a variação realizada e o `Origem_Tipo`) |
| `Mov_Lote_Lancamento.Origem_Tipo` | +1 valor, `encontro_contas` (Q114-3) |
| Documentos 08 e 10 | Texto das seções 3 e 5 do 08 e da seção do lote do 10 |

## 7. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q114-1** | O que a baixa de encontro guarda em `ID_Lote`: **A** (vazio, como está), **B** (o mesmo lote do encontro) ou **C** (um lote por baixa, com conta transitória)? | B |
| **Q114-2** | Em encontro de título em moeda, a variação cambial realizada entra **num lote à parte** (`variacao_cambial`), contra o banco, como no exemplo da seção 4, e as **duas baixas levam a mesma taxa**, digitada por quem lança o encontro? | Sim |
| **Q114-3** | Acrescentar o valor `encontro_contas` ao `Origem_Tipo` de `Mov_Lote_Lancamento`? | Sim |
| **Q114-4** | O título a pagar com **retenção na fonte** é retido na baixa de encontro, como em qualquer pagamento, com o contador dizendo de onde sai o valor? Ou o encontro não retém? | Retém, o contador confirma |

**Para o contador.** (a) A compensação é fato gerador da retenção na fonte do título a pagar? (b) A variação realizada do encontro tem o mesmo tratamento fiscal da baixa em dinheiro (regime de caixa ou competência, IN RFB 1.079, documento 101)? (c) O encontro entre participantes diferentes muda algum dos dois (ponto já registrado no documento 38).

## 8. Contagem e limites

**0 entidades e 0 campos.** O dicionário continua em **922 entidades e 9.998 campos** (revisão 22). Não executei nenhum lançamento num sistema: os números da seção 4 são conta de papel, conferidos à mão (490 = 408 + 82; 82 + 18 = 100). Não li de novo a IN RFB 1.079 nem a norma da retenção na fonte para este documento.

# Origem: documento 177

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Transação de cartão e as sete datas — Documento 177

*Responde à sua resposta C176-4 (05/11/2026): a operação com cartão tem sete datas, e você escolheu, nas duas perguntas que fiz, uma **entidade nova de transação de cartão** com **as sete datas, cada uma com origem nas existentes**. Este documento desenha o que essa escolha pede e substitui a leitura que eu tinha dado à C176-4 (usar a data de pagamento da nota, `dPag`).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O 1601 informa o cartão de crédito e de débito pela **data da autorização** (FAQ da Receita 17.6.1.5, resposta de AL, CE, PB e RN, e regra geral: cartão garantido pela competência). O dicionário só tinha a `dPag` da nota (`Mov_Nota_Fiscal_Saida_Pagamento.Data_Pagamento`), que é a data do pagamento declarada na nota e não a da autorização pelo banco emissor. A diferença importa: a venda parcelada em 10 vezes é **uma** autorização e dez créditos, e o 1601 informa o valor total na data da autorização, sem olhar as parcelas.

Das sete datas que você listou, **três já têm casa** e quatro não. Nada é gravado duas vezes:

| Data | O que significa | Onde fica |
|---|---|---|
| Venda | Dia em que o cliente fez a compra | `Mov_Nota_Fiscal_Saida.Data_Emissao` quando há nota; `Data_Venda` da transação só quando **não** há nota |
| Autorização | O banco emissor aprovou e reservou o limite | **Campo novo** `Data_Autorizacao` |
| Captura | A venda foi registrada para cobrança | **Campo novo** `Data_Captura` |
| Fechamento do lote | O dia ou período de vendas foi enviado para processamento | **Campo novo** `Data_Fechamento_Lote` |
| Prevista de repasse | A operadora programou o depósito do valor líquido | `Mov_Titulo.Data_Vencimento` do título da parcela (sem campo) |
| Crédito / liquidação | O dinheiro caiu na conta | A data da baixa, pela mesma regra do Y520 (documento 111): `Data_Ocorrencia` do retorno bancário na baixa automática e `Data_Baixa` na manual (sem campo) |
| Fatura do cliente | A compra entra na fatura do consumidor (não é a data em que o lojista recebe) | **Campo novo** `Data_Fatura_Cliente` |

**Três achados.**

1. **A `dPag` da nota não serve para o 1601 de cartão.** Ela fica como está (é "tal como emitido"), mas o 1601 passa a ler `Data_Autorizacao` da transação. A minha leitura anterior ("a `dPag`, até haver outra fonte") está **substituída**.
2. **A transação é um fato à parte da nota e da baixa.** Uma autorização pode pagar várias notas (o carrinho de uma venda com mais de uma nota), e gera várias baixas (uma por parcela). Por isso a ligação é pelos dois lados: o pagamento da nota e a baixa apontam a transação.
3. **A data de crédito não precisa de campo.** O documento 111 (Q111-1, sua resposta de 26/10/2026) já fixou que a data da operação é a do dinheiro: a do retorno bancário na baixa automática, a da baixa na manual. É a mesma data que a transação precisa.

| Assunto | Quantidade |
|---|---|
| Entidade nova | `Mov_Transacao_Cartao`, 14 campos |
| Campos novos em entidades existentes | 2 (`Mov_Nota_Fiscal_Saida_Pagamento`, `Mov_Titulo_Baixa`) |
| Avisos do Motor | 3 |

## 2. Regras que segui

Valem as dos documentos 156 a 176. Em especial: sem valor padrão escondido; o ERP avisa e nunca bloqueia; **o ERP só registra** (o que se deriva não se grava); o dado entra "tal como emitido"; participante é `Cad_Participante` (a instituição de pagamento é um participante, como na seção 5.3 do documento 176).

## 3. Entidade nova: `Mov_Transacao_Cartao`

Uma linha por **autorização** do cartão (crédito, débito ou loja). Não tem vigência (é fato). Campos:

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Transacao_Cartao` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | A filial que realizou a venda (a titular do contrato com a credenciadora). Quem informa o 1601 não é esta, e sim a titular da conta bancária onde o dinheiro cai (D-N484). |
| `ID_Participante_Credenciadora` | referência (Cad_Participante) | A credenciadora ou instituição de pagamento que liquida a transação: o `COD_PART_IP` do 1601 quando o recebimento é por cartão. |
| `Tipo_Cartao` | enumeração {credito, debito, loja} | Crédito, débito ou cartão de loja (private label), como o FAQ 17.6.1.1 lista. |
| `Bandeira` | código (2), opcional | Bandeira da operadora (tabela da NF-e). |
| `Numero_Autorizacao` | código (até 128) | O número que o emissor devolveu na autorização. Mesmo conteúdo de `cAut` da nota, mas **da operadora**. |
| `Numero_Nsu_Transacao` | código (até 20), opcional | O NSU da transação. |
| `Numero_Parcelas` | número | Quantidade de parcelas (1 para débito e crédito à vista). |
| `Valor_Bruto` | número | Valor total da transação, **sem considerar as parcelas** (é o valor que o 1601 informa, FAQ 17.6.1.5). |
| `Data_Venda` | data, opcional | Dia da compra. **Só quando não há nota** (venda sem documento, adiantamento): com nota, a data sai da nota e o campo fica vazio, para não gravar duas vezes. |
| `Data_Autorizacao` | data | Quando o banco emissor aprovou a transação e reservou o limite. **É a data que o 1601 usa** para cartão de crédito e de débito. |
| `Data_Captura` | data, opcional | Quando a venda foi registrada para cobrança; pode ser depois da venda (venda futura ou recorrente). |
| `Data_Fechamento_Lote` | data, opcional | Fechamento do dia ou do período de vendas enviado para processamento. |
| `Data_Fatura_Cliente` | data, opcional | Quando a compra entra na fatura do consumidor. Não é data de recebimento do lojista; serve à conciliação e ao tratamento de reclamação, não ao 1601. |

### 3.1 Ligações nas entidades existentes

| Entidade | Campo novo | Descrição |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Pagamento` | `ID_Transacao_Cartao` (referência, opcional) | A transação que pagou este grupo de pagamento da nota. Vazio quando a forma de pagamento não é cartão. Várias notas podem apontar a mesma transação. |
| `Mov_Titulo_Baixa` | `ID_Transacao_Cartao` (referência, opcional) | A transação cujo crédito (uma parcela) esta baixa liquidou. Vazio quando o recebimento não é cartão. |

A **data prevista de repasse** é o vencimento do título da parcela (`Mov_Titulo.Data_Vencimento`), e a data de **crédito** é a da baixa, como na seção 1. Nenhuma das duas ganha campo.

## 4. Efeito no 1601 (documento 176)

1. Para cartão de crédito e de débito, o Motor usa `Mov_Transacao_Cartao.Data_Autorizacao` e `Valor_Bruto` (o total da transação, sem parcelas) nas UFs cujo `Criterio_Reconhecimento` é `competencia_da_transacao` (AL, CE, PB e RN). Nas demais, o FAQ só diz que o cartão vai pela competência; o Motor usa a mesma leitura (autorização, total sem parcelas) e avisa até o contador responder a C177-1. Os demais meios seguem a seção 5.4 do documento 176 (Pix e TED na transferência, boleto na emissão, cheque na compensação).
2. A `Data_Autorizacao` define também **em qual mês** o valor entra, mesmo que as parcelas sejam creditadas em outros meses: uma venda de dezembro parcelada em 6 vezes aparece inteira no 1601 de dezembro.
3. `COD_PART_IP` do cartão vem de `ID_Participante_Credenciadora` da transação. A baixa só carrega `ID_Participante_Instituicao_Pagamento` quando o recebimento **não** é por cartão (a seção 5.3 do documento 176 continua valendo para esses casos).
4. A resposta C176-4 do contador deixa de ser pergunta aberta.

## 5. Avisos do Motor (sem bloqueio)

| # | Aviso |
|---|---|
| 1 | Baixa de tipo cartão (ou pagamento de nota com forma cartão) sem transação ligada: o 1601 não tem data de autorização, e o Motor **não usa** a `dPag` nem a data da baixa no lugar dela |
| 2 | `Numero_Autorizacao` da transação diferente do `cAut` da nota |
| 3 | Datas fora da ordem esperada (autorização antes da venda, crédito antes da autorização). A captura e o fechamento do lote podem vir depois do crédito previsto em vendas futuras e recorrentes, e isso **não** gera aviso |

## 6. O que continua como estava

1. `Mov_Nota_Fiscal_Saida_Pagamento.Data_Pagamento`, `Numero_Autorizacao`, `Bandeira` e os demais campos do grupo de pagamento da NF-e e do BP-e (documento 164) ficam como estão: são o que **o documento diz**.
2. O 1601 por Pix, TED, boleto, cheque e depósito segue o documento 176, sem nova entidade.

## 7. Perguntas

### 7.1 Para você, Alberto (Q177-1 a Q177-5)

**Q177-1. A entidade `Mov_Transacao_Cartao` com os 14 campos da seção 3?** Recomendo sim. Alternativa: tirar `Data_Fatura_Cliente`, que não alimenta nenhum bloco fiscal, deixando 13 campos.

**Q177-2. Ligar a transação pelos dois lados: `ID_Transacao_Cartao` no pagamento da nota e na baixa (seção 3.1)?** Recomendo sim. Alternativa: ligar só pela baixa (perde a transação que ainda não foi recebida).

**Q177-3. `Data_Venda` na transação só quando não há nota (seção 3)?** Recomendo sim. Alternativa: sempre gravar (duplica a data da nota e pode divergir).

**Q177-4. A data de crédito sem campo, pela regra do Y520 (retorno bancário na baixa automática, `Data_Baixa` na manual), e a data prevista de repasse como o vencimento do título (seção 1)?** Recomendo sim. Alternativa: campos próprios na transação (duplica baixa e vencimento).

**Q177-5. O 1601 de cartão passa a usar `Data_Autorizacao` e `Valor_Bruto` da transação, no lugar da `dPag` da nota (seção 4)?** Recomendo sim. Alternativa: manter a `dPag` e a transação só para conciliação (o 1601 ficaria com a data que o contador já disse que não é a certa).

### 7.2 Para o contador (C177-1)

**C177-1.** Venda parcelada: o 1601 informa o valor total na data da autorização, sem as parcelas (FAQ 17.6.1.5, resposta de AL, CE, PB e RN). Nas UFs sem resposta, o cartão de crédito parcelado segue a mesma regra ou entra parcela a parcela pela data de crédito?

### 7.3 Para a equipe (E177-1 e E177-2)

**E177-1.** O arquivo da credenciadora (EDI) e o TEF trazem as sete datas, ou só algumas? As datas que faltarem ficam vazias (opcionais), mas o contador precisa saber.

**E177-2.** Uma autorização que paga mais de uma nota é frequente? Se não for, a ligação do pagamento da nota pode virar 1:1 e a transação ganha o `ID_Nota`.

