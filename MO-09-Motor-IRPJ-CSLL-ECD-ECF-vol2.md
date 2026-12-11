# MO-09 Motor de Apuração de IRPJ e CSLL, ECD e ECF, volume 2: documentos 128 a 193

*Mlegate · ERP · 07/12/2026 · versão 1*

*Segundo volume do **destino MO-09** (motores nº 23 e 28). O volume 1 traz o resumo do desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e o texto inteiro dos documentos 51, 53, 54, 56, 88, 91, 93, 99, 118, 125, 126, 127. Aqui estão, **inteiros e sem alteração**, os documentos 128, 131, 132, 134, 135, 136, 139, 180, 181, 183, 184, 185, 187, 192, 193.*

# Origem: documento 128

*Título original, texto inteiro e sem alteração (os títulos descem um nível). A origem não traz linha de autoria com data.*

## O Refis por período na ECF (Q127-1), a norma do caixa e a resposta sobre o adiantamento de clientes (Q127-6) — Documento 128

> **Resposta de 27/10/2026 registrada (Q127-6); nada foi aplicado ao dicionário.** Ele continua na **revisão 24** (925 entidades e 10.033 campos). A revisão 25 segue prevista em **929 entidades e 10.099 campos**; as propostas ainda não aprovadas somam **930 e 10.115** (931 e 10.125 com a Q125-1) (**10.118 e 10.128 com o documento 129**, resposta da Q108-1). Este documento detalha a **Q127-1** (você pediu "detalhar Q127-1"), **corrige o documento 127** onde ele contraria o que li, e registra a sua resposta sobre o adiantamento. As perguntas novas são a **Q128-1 a Q128-7**.

## 1. Resumo

- **A minha recomendação da Q127-1 ("vale o `Optante_Refis` do último dia do trimestre") estava incompleta e a retiro.** O manual da ECF diz que, na **exclusão** do Refis, o imposto passa a ser apurado pelo lucro real **a partir do trimestre seguinte ao da exclusão**. Com o último dia, uma exclusão em agosto tiraria o trimestre inteiro do Refis, e o manual diz o contrário.
- **O Refis tem dois grãos na ECF:** o **trimestre** (regime: `FORMA_TRIB_PER`, `IND_RED_ISEN`, `IND_PART_EXT`) e o **mês** (os registros **Y680** e **Y681**, que o manual manda preencher "para os meses em que esteve submetida ao programa"). Uma data de corte só não serve aos dois.
- **Proposta:** `Optante_Refis` com vigência de **datas exatas** (do ingresso à exclusão), sem estrutura nova; o **trimestre** é de Refis se a empresa foi optante em **algum dia** dele; os **meses** do Y680 saem do mesmo período; o `0010.OPT_REFIS` fica **S se houver Refis em algum trimestre do ano** (leitura, com aviso) até o contador responder.
- **O Y680 e o Y681 não estão desenhados** (o documento 88 os deixou fora porque o perfil não tinha o `OPT_REFIS`). O Y681 é **mensal**, com 17 linhas por mês, e o dicionário só tem a apuração **por trimestre**. Proponho **+1 campo** (`Mes_Competencia`, seção 6.5) em `Mov_Ecf_Apuracao_Linha_Valor`.
- **No arquivo de teste (documento 126):** `OPT_REFIS` = S o ano todo, **Y680 dos 12 meses** e **204 linhas de Y681 (12 × 17), todas com valor 0,00**, embora o arquivo tenha receita. O Refis, sozinho, **não** trouxe P130, P230 nem `IND_RED_ISEN` = S.
- **Q127-6 respondida:** o adiantamento de clientes, em caixa, **não entra na apuração do IRPJ e da CSLL ao ser recebido**, só **no primeiro faturamento**, quando é baixado contra o adiantamento e tributado **nessa data**. Para IBS e CBS, **é tributado pelas alíquotas da empresa**. Isso confirma a regra do **art. 223, § 2º, da IN RFB 1.700/2017** (e do P&R 035) e **derruba a linha do adiantamento do documento 127** (seção 3).
- **A IN RFB 1.700/2017:** li o **texto original de 16/03/2017** (as 32 páginas do Diário Oficial que você enviou). O art. 223, § 2º, **confirma a sua resposta da Q127-6** e traz um ponto a mais (**a entrega ou a conclusão antes do faturamento**, Q128-7); o art. 224 prende a CSLL em caixa ao IRPJ em caixa. O **art. 223-A** e as **alterações posteriores a 2017 não estão** nesse texto (seção 4).

## 2. Resposta recebida e como li

| Pergunta | Sua resposta | Como li | O que entra |
|------|------------------------------|----------------------------------------|---------------------------|
| **Q127-6** | "O adiantamento de clientes no regime de caixa para imposto de renda e CSLL ele não entra na apuração do imposto, somente no momento do primeiro faturamento, que será baixado contra o adiantamento nesta data que é tributado. Mas no caso do IBS e CBS ele será tributado pelas alíquotas da empresa" | **IRPJ e CSLL (caixa):** o recebimento do adiantamento **não é receita**; a receita nasce na **aplicação** do adiantamento contra a nota (o "primeiro faturamento"), **na data da aplicação**. Cada aplicação é um fato com data própria (o adiantamento pode cobrir mais de uma nota). **IBS e CBS:** o adiantamento **é tributado**, e a alíquota é a **da empresa**, porque não há item. "Primeiro faturamento" lido como **cada faturamento contra o qual o adiantamento é aplicado**, não só o primeiro | Texto da regra da apuração por caixa (seção 3). **Nenhum campo novo.** O IBS e a CBS do adiantamento: **Q128-6** |

**Ambiguidades que deixo à vista:** (a) "alíquotas da empresa" pode ser a **alíquota padrão do perfil fiscal** ou a **alíquota do local da operação** (no dicionário, a alíquota do IBS e da CBS depende do local, não da empresa); (b) você não disse **quando** o IBS e a CBS incidem sobre o adiantamento (no recebimento, que é a leitura natural de "é tributado", ou na aplicação); (c) a resposta trata de **IRPJ e CSLL**; o **PIS e a Cofins** do adiantamento em caixa não foram tratados.

## 3. Correções do documento 127

| Onde | O que o 127 dizia | O que passa a valer |
|--------------|----------------------------------|---------------------------------------|
| Seção 4.2, linha **Adiantamento de cliente** | Recebido antes da nota, "não tem item, então não tem atividade"; avisa e o contador aloca a atividade (Q127-6, perguntar ao contador) | **O recebimento do adiantamento não conta como receita.** Conta a **aplicação** (`Mov_Credito_Aplicacao`, data em `Data_Aplicacao`) contra o título da nota; a nota **tem itens**, então a atividade vem dos itens, **sem aviso e sem alocação manual**. Fecha a Q127-6 |
| Seção 4.2, linha **Tipo da baixa** | Contam as baixas que extinguem o crédito (dinheiro, encontro de contas, aplicação de crédito) | **Dinheiro** entra na data do recebimento; **aplicação de adiantamento** entra na data da aplicação; o **recebimento do adiantamento** (`Mov_Credito.Data_Credito`) **não** entra. O adiantamento **devolvido** ao cliente nunca foi receita |
| Seção 4.1, regra 2 | "Artigo de portal; não li a norma" | O **art. 214, §§ 1º e 2º**, confirma que a opção pelo **presumido** vale para todo o período de atividade do ano e se manifesta com o pagamento da primeira quota ou da quota única. **O texto não diz** que a escolha entre caixa e competência é anual; isso vem da Solução de Consulta Cosit 88/2019 (citada por um artigo de portal). O ERP mantém o **aviso**, sem bloquear |
| Seção 4.3, caixa para competência | "o artigo que li diz que isso ocorre em dezembro do ano anterior; não li a norma" (e, na regra 3, a coerência com PIS e Cofins) | O **P&R oficial** (pergunta 036, normativo art. 223-A) diz que a pessoa jurídica que passa do caixa para a competência reconhece, **em dezembro do ano-calendário anterior à mudança**, as receitas auferidas e não recebidas. Vale **só entre anos**. A transição por obrigatoriedade do lucro real **no meio do ano** tem regra própria (seção 4). O **art. 223-A não está** no texto de 2017 que li |
| Seção 4.1, regra 3 | "Se caixa, o `Criterio_Escrituracao_Cumulativo` deve ser caixa... o ERP avisa quando divergem" (fonte: portal) | **Art. 224:** a CSLL só pode ficar em caixa se o IRPJ também estiver; o ERP **bloqueia** essa combinação. A ligação com **PIS e Cofins** continua vindo de portal (o texto de 2017 não a traz): **aviso** |
| Seção 4.2, linha **Moeda** | Variação cambial segue o `Criterio_Variacao_Monetaria` | **Art. 215, §§ 27 e 28, e arts. 152 a 155:** liquidação (caixa) como regra; competência por opção, para o ano inteiro; no lucro real a opção é só em janeiro, com DCTF. O campo já existe; se a regra de janeiro vale no presumido: contador |
| Seção 7, limites | "Não li as normas" | **Li o texto original da IN RFB 1.700/2017** (DOU de 16/03/2017); a seção 4 diz o que ele cobre e o que não cobre (art. 223-A e alterações posteriores) |
| Seção 8, **Q127-1** | Recomendação "sim ao último dia" | **Substituída** pela Q128-1 e Q128-2 |
| Seção 8, **Q127-6** | Perguntar ao contador | **Respondida** (seção 2) |

## 4. A IN RFB 1.700/2017: o texto lido

**O que li:** as **32 páginas do Diário Oficial de 16/03/2017** (a publicação original da norma, que você enviou em dois lotes), com os arts. 59, 119, 152 a 155, 214 a 225 e 236. **O que isso não cobre:** as alterações **posteriores** a 2017. O **art. 223-A**, por exemplo, **não está** nesse texto; o que sei dele vem do P&R oficial (pergunta 036). Se algum dispositivo abaixo foi alterado depois, a versão consolidada decide.

| Dispositivo (texto de 2017) | O que diz | Efeito no desenho |
|------------------|------------------------------------|--------------------------|
| **Art. 215, § 9º** | O lucro presumido e o resultado presumido são determinados **pelo regime de competência ou de caixa** | Base do `Criterio_Reconhecimento_Receita` (Q126-3) |
| **Art. 214, §§ 1º a 3º** | A opção pelo **presumido** vale para **todo o período de atividade do ano-calendário**; manifesta-se com o pagamento da **primeira quota ou da quota única** do primeiro período (quem inicia a atividade a partir do 2º trimestre, a do período do início) | Vale para o **regime**; o texto que li **não diz** que a escolha entre caixa e competência é anual (isso vem de uma Solução de Consulta citada por um artigo de portal) |
| **Art. 214, §§ 4º e 5º** | A pessoa jurídica resultante de incorporação ou fusão obrigada ao lucro real não opta pelo presumido, **salvo** se a incorporadora estava no Refis antes do evento | É a única menção ao Refis na norma; o resto vem da Lei 9.964/2000 (via manual da ECF) |
| **Art. 223, caput e § 1º** | Quem adota o caixa e mantém o **Livro Caixa** indica nele, em registro individual, a **nota fiscal de cada recebimento**; quem tem escrituração contábil controla os recebimentos em **conta específica**, com a nota em cada lançamento | **Demonstrativo de recebimentos** do documento 127, seção 4.2 |
| **Art. 223, § 2º** | Valores recebidos **adiantadamente**, por venda de bens ou direitos ou prestação de serviços, são receita **do mês em que se der o faturamento, a entrega do bem ou do direito ou a conclusão dos serviços, o que primeiro ocorrer** | Base da Q127-6. **Entrega ou conclusão antes do faturamento: Q128-7** |
| **Art. 223, § 3º** | Os valores recebidos, **a qualquer título**, do adquirente ou contratante contam como recebimento do preço, **até o limite** do preço | O que passa do preço (juros, multa) não é receita do preço; o contador diz onde entra (127, seção 4.2) |
| **Art. 223, § 4º** | Computar a receita em **período posterior** ao devido sujeita ao IRPJ e à CSLL com **juros de mora e multa** (de mora ou de ofício) | Justifica o **aviso** do ERP quando uma baixa cai no período errado |
| **Art. 224** | A CSLL por resultado presumido **só pode usar o regime de caixa se o IRPJ também usar** | Regra de coerência **IRPJ e CSLL** (127, regra 3): o ERP **bloqueia** CSLL em caixa com IRPJ em competência. A ligação com PIS e Cofins **não está** neste artigo (vem de portal) |
| **Art. 215, §§ 27 e 28; arts. 152 a 155** | A variação cambial dos direitos e obrigações entra na base **na liquidação** (caixa); **à opção**, pela **competência**, **para o ano-calendário inteiro**. No texto do lucro real (art. 153), a opção vale para IRPJ, CSLL, PIS e Cofins juntos, só em **janeiro** (ou no mês do início da atividade) e é **comunicada na DCTF**; voltar ao caixa no meio do ano só com **elevada oscilação cambial** (arts. 155 e 156) | O dicionário **já** tem `Criterio_Variacao_Monetaria` (caixa, competência, caixa por oscilação cambial). Se a regra de janeiro e da DCTF vale também no presumido (o § 28 só diz "todo o ano-calendário"): **contador** |
| **Art. 221, parágrafo único** e **art. 222, parágrafo único** | O IRPJ e a CSLL **retidos na fonte** sobre receitas que integraram a base são **deduzidos** do devido | Apoia a leitura de que a retenção **conta como recebida** (a receita da base é o valor cheio) |
| **Art. 216** | Rendimentos de renda fixa e ganhos de renda variável entram **na alienação, resgate ou cessão** | Não passam pela receita por caixa do documento 127 |
| **Arts. 219 e 220 (com o art. 119)** | Mudança do **real para o presumido**: soma-se o que estava diferido; do **presumido para o real**: o valor justo entra na base do presumido | Fora do desenho; contador |
| **Art. 223-A** | **Não está** no texto de 2017. Pelo P&R oficial (pergunta 036): caixa para competência = reconhece-se em **dezembro do ano anterior** a receita auferida e não recebida; mudança **no meio do ano** por obrigação do lucro real tem regra própria (recalcula o período anterior, paga a diferença sem multa e sem juros) | Seção 4.3 do documento 127 |

**Posição:** com o texto de 2017, o desenho do caixa (documento 127, seção 4) passa a ter **base na norma** para o livro Caixa, o adiantamento, o limite do preço, a coerência IRPJ e CSLL e a variação cambial. **Continuam sem o texto da norma:** o art. 223-A e **qualquer alteração posterior a 2017**; para esses, vale o P&R oficial e a versão consolidada, que o contador confere.

## 5. O Refis na ECF: o que o manual diz

### 5.1 O campo `OPT_REFIS` (registro 0010, campo 3)

Valores `S` ou `N`. O manual manda assinalar o campo quando a empresa é optante pelo Refis (Lei 9.964/2000) **"e que dele não tenha sido excluída"**; quem só tem o Paes (Lei 10.684/2003) ou outros reparcelamentos **não assinala**. O campo é **um valor por arquivo** (um ano-calendário).

### 5.2 A exclusão e o trimestre

No capítulo sobre optantes pelo Refis, o manual diz que as empresas que só podiam ser tributadas pelo lucro real (receita acima do limite, lucros do exterior, benefício fiscal de isenção ou redução, estimativa mensal e outras) puderam optar pelo presumido **durante o período em que submetidas ao Refis**. Na **exclusão**, o IRPJ e a CSLL passam a ser apurados pelo lucro real **a partir do trimestre-calendário seguinte ao da exclusão**. A regra vale para essas empresas; para a empresa que **poderia** ficar no presumido de qualquer forma, o manual não diz que a exclusão muda o regime.

### 5.3 `FORMA_TRIB` e `FORMA_TRIB_PER`

- `FORMA_TRIB` = **3** (Presumido/Real) descreve, entre outros casos, a empresa que **optou pelo presumido por força do ingresso no Refis e foi excluída durante o ano**, passando ao lucro real.
- A observação de `FORMA_TRIB_PER` trata do caso "**houver opção pelo Refis**" com `FORMA_TRIB` 3 ou 4: o período no real deve ser **só trimestral** (`R`) ou **só anual/estimativa** (`E`).

As regras de validação do `FORMA_TRIB_PER` que dependem do `OPT_REFIS`:

| `FORMA_TRIB` | `OPT_REFIS` | `FORMA_APUR` | Letras aceitas por trimestre |
|----------|----------|----------|----------------------|
| 3 | N | qualquer | 0, P, R |
| 3 | S | A (anual) | 0, E, P |
| 3 | S | T (trimestral) | 0, R, P |
| 4 | N | qualquer | 0, A, P, R |
| 4 | S | A | 0, A, E, P |
| 4 | S | T | 0, A, R, P |
| 5 | qualquer | qualquer | 0, P |

**Leitura:** no **trimestral** o `OPT_REFIS` **não muda** as letras aceitas; só no **anual** (`E` no lugar de `R`). O PVA, portanto, **não obriga** `OPT_REFIS` = N no ano da exclusão, e a descrição do `FORMA_TRIB` 3 **pressupõe** `OPT_REFIS` = S nesse ano.

### 5.4 O que o `OPT_REFIS` libera no registro 0020

- **`IND_RED_ISEN` = S** só é aceito com `OPT_REFIS` = S, qualificação 01 (PJ em geral) e `FORMA_TRIB` **5 ou 7**. No ano da exclusão (`FORMA_TRIB` 3) o `IND_RED_ISEN` **tem de ser N**.
- **`IND_PART_EXT` = S** com presumido (`FORMA_TRIB` 5 ou 7) **só é aceito com `OPT_REFIS` = S**. O manual explica: quem tem lucros, rendimentos ou ganhos de capital do exterior só pode ficar no presumido durante o Refis.
- **Y680 e Y681** são exigidos com `OPT_REFIS` = S para quem **não** é imune nem isento; o **Y682** é o equivalente da imune ou isenta (`FORMA_TRIB` 8 ou 9). A empresa do ERP é do presumido, então o **Y682 fica fora**.

### 5.5 Y680 e Y681

- **Y680:** um registro por **mês** (`MES` 01 a 12, até 12 ocorrências), "o mês das informações de optantes pelo Refis". O `MES` tem de cair no período da escrituração (`0000.DT_INI` a `DT_FIN`).
- **Y681 (filho do Y680):** 17 linhas por mês, da tabela dinâmica (códigos 1 a 17: receita de venda de produtos, de revenda, de unidades imobiliárias, da atividade rural, total de vendas, serviços, devoluções, **receita bruta** (linha de cálculo), as linhas 9 e 10 do lucro real, receitas financeiras, participações societárias, SCP, **locação**, outras operacionais, alienações e não operacionais). Quase todas são **editáveis**; só as linhas 5 e 8 são cálculo. O manual diz que o registro vale **"para os meses em que esteve submetida ao programa (indicados no Y680)"**.

## 6. Proposta

### 6.1 Os dois grãos

| Grão | Para quê | Data que decide |
|--------|------------------------------|--------------------------|
| **Período no programa** (datas exatas) | Os meses do Y680/Y681 | Ingresso e exclusão, como entram em `Cad_Empresa_Perfil_Fiscal.Optante_Refis` com vigência |
| **Trimestre** | Regime e validações do 0010 e do 0020 | Regra da seção 6.2 |

`Optante_Refis` (Q126-2, já aprovado, **+1 campo**) fica com **vigência de datas exatas**: `Vigencia_Inicio` = ingresso, `Vigencia_Fim` = exclusão (ou 31/12/9999). **Sem campo novo**: o `Motivo_Vigencia` guarda o ato.

### 6.2 Regra do trimestre

**O trimestre é "de Refis" quando houve Refis em algum dia dele.** Isso cumpre o manual na exclusão (o trimestre da exclusão ainda é do Refis; o seguinte não). **No ingresso no meio do trimestre**, o manual **não diz** nada; a regra acima é leitura minha (**Q128-1**).

### 6.3 O `0010.OPT_REFIS`

- **S** se houve Refis em **algum trimestre do ano-calendário** do arquivo; **N** se não houve nenhum.
- **Apoio:** a descrição do `FORMA_TRIB` 3 e a observação do `FORMA_TRIB_PER` tratam o ano da exclusão com `OPT_REFIS` = S.
- **Contra:** a frase do campo ("e que dele não tenha sido excluída"), lida ao pé da letra, daria **N** no ano da exclusão. Leio essa frase como **"quem nunca esteve no Refis ou já saiu em anos anteriores, não assinala"**, mas **não está escrito assim**. Ponto do contador (**Q128-2**).
- **Efeito no ERP:** o ERP preenche `S` e **avisa** quando o ano é partido (parte dos trimestres com Refis e parte sem), até o contador responder.

### 6.4 As conferências (só aviso, como na Q99-3 e no documento 88)

Com `Optante_Refis` no perfil, entram na tabela da seção 7 do documento 88 (que deixou o Refis fora por falta do campo):

| Conferência | Aviso quando |
|--------------------------|---------------------------------|
| `IND_RED_ISEN` | o indicador é sim e o ano **não** tem Refis, ou a forma de tributação do ano **não** é presumido puro (5 ou 7) |
| `IND_PART_EXT` | o indicador é sim, o regime é presumido e **nenhum** trimestre tem Refis |
| **Y680 e Y681** | o arquivo importado traz meses de Y680 **diferentes dos meses do período no programa**, ou **não traz** Y680 com `OPT_REFIS` = S, ou traz Y680 sem Refis |
| **Exclusão** | a empresa foi excluída e o regime aplicado do **trimestre seguinte** não é o real (**só** quando o contador marcar que ela só podia estar no presumido por causa do Refis; **Q128-5**) |

**Custo:** nenhuma entidade e nenhum campo (texto da regra).

### 6.5 Y680 e Y681 (mensais)

**Y680:** os meses **do período no programa** (`Optante_Refis` = sim em algum dia do mês; leitura, **Q128-3**). Sem armazenar: o ERP gera.

**Y681:** o valor de cada linha, **por mês**. O ERP já tem `Mov_Ecf_Apuracao_Linha_Valor`, mas por **apuração**, e a apuração do presumido é **trimestral**. Duas saídas:

- **A (recomendada):** `Mes_Competencia` (**número 1 a 12, opcional**) em `Mov_Ecf_Apuracao_Linha_Valor`, preenchido **só** nas linhas do Y681; entra na identidade da linha (apuração, linha e mês). **+1 campo.** O contador altera uma linha como já altera as outras (`Eh_Alterado` e `Motivo_Alteracao`).
- **B:** gerar o Y681 sem guardar. O contador **não** consegue corrigir uma linha editável, e o manual a classifica como editável. Não recomendo.

**De onde sai o valor:** do mesmo mecanismo do P130 e do P230 (documento 125), as **contas mapeadas** (`Cad_Ecf_Linha_Mapeamento`, Q125-1, ainda sem resposta), com o movimento do **mês** em vez do trimestre. **Competência ou caixa** segue o critério da empresa (documento 127, seção 4). **Dependência:** se a Q125-1 não for aprovada, o Y681 fica **sem fonte** e o contador digita.

**Observação do arquivo de teste:** o Y681 dos 12 meses está **zerado** apesar da receita do P200. Não sei se é omissão do contador, se o PVA aceita, ou se há outra regra; **Q128-4**.

## 7. O que muda no dicionário (se tudo for aprovado)

| Item | Entidades | Campos |
|--------------------------------------|-----------|--------|
| Revisão 25 prevista (documento 127, sem as propostas pendentes) | 929 | 10.099 |
| Propostas pendentes do documento 127 (Q127-2, Q127-3, Q127-5) | +1 | +15 |
| **`Mes_Competencia` em `Mov_Ecf_Apuracao_Linha_Valor` (Q128-3)** | 0 | **+1** |
| **Total** | **930** | **10.115** |
| Com a entidade de mapeamento do documento 125 (Q125-1) | 931 | 10.125 |

As demais propostas deste documento (regra do trimestre, `OPT_REFIS`, conferências) **não têm campo**.

## 8. Perguntas

| # | Pergunta | Recomendação |
|-----|--------------------------------------------------|---------------------------|
| **Q128-1** | **Regra do trimestre (6.2):** o trimestre é "de Refis" quando a empresa foi optante em **algum dia** dele, com `Optante_Refis` de **datas exatas**? Substitui a recomendação "último dia" da Q127-1 | **Sim.** Cumpre o manual na exclusão. No ingresso no meio do trimestre a regra é leitura minha; o contador confirma |
| **Q128-2** | **`0010.OPT_REFIS` (6.3):** vai **S** se houve Refis em algum trimestre do ano, inclusive no ano da exclusão? | **Sim, com aviso no ano partido,** até o contador responder (**contador**) |
| **Q128-3** | **Y680 e Y681 mensais (6.5):** aprova o `Mes_Competencia` em `Mov_Ecf_Apuracao_Linha_Valor` (**+1 campo**, opção A) e o Y680 gerado com os meses em que a empresa foi optante em algum dia? | **Sim.** O mês da adesão e da exclusão conta como mês no programa (leitura; **contador**) |
| **Q128-4** | **Y681 zerado no arquivo de teste:** o contador sabe se zero é aceito e se é o preenchimento correto? | **Contador.** Enquanto isso o ERP gera os valores das contas mapeadas e **avisa** se o Y681 importado diverge |
| **Q128-5** | **Exclusão e lucro real (6.4):** o ERP avisa quando o regime do trimestre seguinte à exclusão não é o real **apenas** para a empresa que só podia estar no presumido por causa do Refis? Como o ERP sabe disso (um indicador no perfil, ou o contador marca na hora)? | **Contador marca na hora** (sem campo) |
| **Q128-6** | **IBS e CBS do adiantamento (seção 2):** confirma a leitura de que o adiantamento **é tributado no recebimento**, com a **alíquota padrão da empresa**? Ou vale a alíquota do local da operação, como no resto do dicionário? E o PIS e a Cofins do adiantamento em caixa? | **Perguntar** (leituras em aberto). Quando você confirmar, desenho o tratamento em documento próprio; hoje `Mov_Credito` **não tem imposto** |
| **Q128-7** | **Entrega antes do faturamento (seção 4):** o **art. 223, § 2º**, diz que o adiantamento é receita do mês do faturamento, da entrega do bem ou do direito ou da conclusão do serviço, **o que primeiro ocorrer**. Você respondeu "primeiro faturamento". O ERP segue **só a aplicação no faturamento** (sua resposta) ou também a **entrega ou conclusão** quando vier antes (texto da norma)? | **Seguir a norma, se houver evento de entrega ou conclusão no ERP;** sem o evento, o ERP **avisa** quando o faturamento vier depois da entrega. O contador confirma. Hoje o ERP não tem um evento de entrega para essa finalidade |

**Para o contador** (entram no documento 38, seção 2.2): a versão consolidada da IN RFB 1.700/2017 (art. 223-A e alterações posteriores a 2017), a regra de janeiro e da DCTF na variação cambial do presumido, o ingresso no meio do trimestre, o `OPT_REFIS` no ano da exclusão, o mês da adesão e da exclusão no Y680, o Y681 zerado e a entrega antes do faturamento.

## 9. Limites do que li

- **Li o texto original da IN RFB 1.700/2017** (DOU de 16/03/2017), **não** as alterações posteriores nem o **art. 223-A**; para eles, o P&R oficial e a versão consolidada.
- **Não li a Lei 9.964/2000** nem as regras de ingresso e exclusão; só o que o manual diz delas.
- **Não li** as regras da tabela dinâmica do Y681 (arquivo `SPEDECF_DINAMICA_Y681_REGRAS` do programa da Receita); vi só a planilha das tabelas dinâmicas, que dá os códigos e o tipo das linhas.
- **O arquivo de teste é um só** (um ano, uma empresa); o que ele mostra do Refis **não é regra**.
- **Não desenhei** o IBS e a CBS do adiantamento (Q128-6) nem o Y682 (empresa imune ou isenta).
- **Não conferi** na ferramenta da Receita o comportamento do PVA com `OPT_REFIS` = S e Y681 zerado.

## 10. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| Revisão 24 | 925 | 10.033 |
| Revisão 25 prevista (itens já aprovados) | 929 | 10.099 |
| Propostas pendentes (Q127-2, Q127-3, Q127-5, Q128-3) | +1 | +16 |
| **Se tudo for aprovado** | **930** | **10.115** |
| Com a Q125-1 | 931 | 10.125 |

# Origem: documento 131

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Conferência da Q125-1 a Q125-7 com o manual da ECF e a planilha das tabelas dinâmicas — Documento 131

> **Documento de conferência (27/10/2026). Nada foi aplicado ao dicionário.** Ele continua na **revisão 24** (925 entidades e 10.033 campos); a revisão 25 prevista não muda (**929 entidades e 10.102 campos**; 930 e 10.118 com as pendentes dos documentos 127 e 128; 931 e 10.128 com a Q125-1). Este documento **corrige duas recomendações do documento 125** (Q125-5 e Q125-7) e traz **uma pergunta nova** (Q131-1).

*Pedido pela sua pergunta de 27/10/2026: “estas dúvidas, com o manual da Receita, não são respondidas?”. Reli, para cada pergunta da Q125, o **Manual de Orientação do Leiaute 12** (quadro de relação de registros e regras do X280) e as orientações das linhas na **planilha das tabelas dinâmicas** (versão de 24/09/2026, carga do ERP).*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Em parte, sim.** O manual e a planilha respondem **duas** perguntas (e **mudam** a minha recomendação nas duas): a **Q125-5** (quando o P130 e o P230 existem) e a **Q125-7** (o X280 não pode ficar de fora). Eles **apoiam** a Q125-2 e a Q125-4, e **não dizem nada** sobre a Q125-1, a Q125-3 e a Q125-6, que são decisões de desenho do ERP ou valor que só o contador sabe.
- **Erro meu no documento 125:** eu escrevi que o desenho “não exige o Refis, só o indicador”. O **quadro de relação de registros do manual** diz que o P130 e o P230 são **obrigatórios condicionados** a `0020.IND_RED_ISEN` = “S” **e** `0010.OPT_REFIS` = “S”. A condição certa tem **os dois**.
- **O X280 não pode ficar de fora** (muda a Q125-7). Com `IND_RED_ISEN` = “S”, o manual exige X280 de tipo 01 a 08 e confere o X280 com o P230 linha 6, e a regra gera **erro** no PVA (seção 3). A minha recomendação de deixá-lo fora fazia o ERP gerar um arquivo que a Receita rejeitaria.
- **Não decido nada.** A Q125-5 e a Q125-7 voltam como perguntas com a redação corrigida (seção 5).

## 2. Pergunta por pergunta

| \#                                                                                     | O que o manual e a planilha dizem                                                                                                                                                                                                                                                                                                                                                                                                                                                 | O que sobra para decidir                                                                                                                                                                          | Situação                                                             |
|----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Q125-1** (mapeamento numa entidade só; o P130 por conta)                             | **Nada** sobre como o ERP liga contas às linhas. A planilha só diz **quais** linhas são editáveis (54 das 82 do P130) e que elas recebem “receita bruta sujeita ao percentual … beneficiado com \[o benefício\]”                                                                                                                                                                                                                                                                  | Se a ligação é por conta contábil ou por código do plano referencial (P150). O P150 é a **DRE** referencial e não traz o benefício, por isso o P130 precisa de conta (argumento do documento 125) | **Desenho nosso**, segue aberta                                      |
| **Q125-2** (as 4 linhas de “demais atividades” = total menos os 8 blocos incentivados) | A orientação das linhas P130 6, 15, 24, 33, 42, 51, 60, 69 e 78 diz que a **soma dos nove lucros presumidos deve coincidir com o P200 linha 10**. Isso **apoia** a conta “demais = total − incentivados” (fecha por construção). Atenção: o P200 linha 10 inclui **o percentual de 38,4%** (`P200(9)*0,384`) e o P130 **não tem** linha de 38,4%; para quem tem essa receita a coincidência **não fecha** (já estava na seção 6 do documento 125)                                 | Se o ERP deriva as quatro linhas ou o contador as digita                                                                                                                                          | **Apoiada pela planilha**, segue aberta                              |
| **Q125-3** (P230 linha 38, redução por reinvestimento, digitada com motivo)            | A linha 38 é **editável**, vale **desde 2020** e **não tem orientação**. A linha P300 9 (que a lê) traz um texto sobre depósitos nos bancos regionais **até 31/12/2013**. O manual **não explica** como a linha 38 é preenchida                                                                                                                                                                                                                                                   | O contador diz se a redução ainda existe e como se informa                                                                                                                                        | **Manual silencia**, segue aberta                                    |
| **Q125-4** (P300 linha 8 preenchida com o P230 linha 37, alterável)                    | A P300 linha 8 é **editável** e a orientação diz: “informar o valor de isenção e redução do imposto” e que **não pode ser maior que a soma das linhas 3, 4 e 5**. A P230 linha 37 se chama “total da isenção e redução”. **Nenhum texto manda copiar uma na outra**; a Receita só confere o **resultado** (seção 3)                                                                                                                                                               | Se o ERP pré-preenche a 8 com a 37                                                                                                                                                                | **Coerente com o manual** (preencher e deixar alterar); segue aberta |
| **Q125-5** (P130 e P230 só com presumido e `IND_RED_ISEN` = sim)                       | **Responde.** Quadro de relação de registros: P130 e P230 são **OC** “Se `0020.IND_RED_ISEN` = S **E** `0010.OPT_REFIS` = S”. E a regra do campo `IND_RED_ISEN` exige, para ser “S”, `OPT_REFIS` = S, qualificação 01 (PJ em geral) e forma de tributação 5 ou 7 (presumido)                                                                                                                                                                                                      | **Nada**: a condição é do manual. Falta só ligar ao Refis **por período** (documentos 127 e 128: `OPT_REFIS` = S se o Refis valeu em algum período do ano)                                        | **Respondida pelo manual; minha recomendação corrigida**             |
| **Q125-6** (P200 26 e P400 21 em duas linhas de vigência)                              | A planilha traz as duas fórmulas **no mesmo texto**, separadas por “Até 31/12/2025” e “A partir de 01/01/2026” (P200 26, visto na carga). O manual não diz como **guardar**                                                                                                                                                                                                                                                                                                       | Só aplicar o método que você já aprovou na Q93-1 (alternativa A)                                                                                                                                  | **Mesmo método da Q93-1**; peço só a confirmação                     |
| **Q125-7** (X280 fica de fora agora)                                                   | **Responde.** Manual, regras do X280: `REGRA_ISENCAO_PRESUMIDO` (erro): a soma de `X280.VL_INCENTIVO` com `IND_ATIV` = “01” tem de ser **igual à soma do P230 linha 6** nos quatro trimestres; `REGRA_ISENCAO_REDUCAO` (erro): com `IND_RED_ISEN` = “S” tem de existir X280 de tipo 01 a 08 com o benefício (N630 17 mais P300 8) maior que zero; há ainda uma regra por tipo de redução (75%, 70%, 50%, 33,33%, 25%, 12,5%, reinvestimento) ligando o X280 ao N610 do lucro real | Só como o X280 entra (Q131-1)                                                                                                                                                                     | **Respondida pelo manual; minha recomendação corrigida**             |

## 3. O que o X280 faz

O X280 (atividades incentivadas, PJ em geral) é **obrigatório condicionado** a `0020.IND_LUC_EXP` = “S” **ou** `0020.IND_RED_ISEN` = “S”. Para a empresa do presumido com `IND_RED_ISEN` = “S”, o manual gera **erro** se:

## 1. a soma do incentivo de isenção (“01”) no X280 **não for igual** à soma do P230 linha 6 nos quatro trimestres (`REGRA_ISENCAO_PRESUMIDO`; para o presumido misto, `REGRA_ISENCAO_MISTA` soma também o N610 do lucro real); 2. **não existir** X280 de tipo 01 a 08, ou o benefício (N630 17 mais P300 8) **não for maior que zero** (`REGRA_ISENCAO_REDUCAO`). **Leitura minha**, porque a frase mistura “se existe” com a soma: com o indicador em “S”, é preciso haver X280 e benefício positivo; 3. a receita líquida e o incentivo do X280 **não baterem** com os blocos de redução do lucro real (N610 e N600), quando a empresa também tem lucro real.

**Consequência:** com o P130 e o P230 no desenho (Q99-1, que você aprovou), o ERP **não pode** gerar o presumido com isenção ou redução sem o X280. Já a conferência “P230 linha 6 contra o X280” do documento 125, que eu tinha tirado de uma página de software, **é regra de erro da Receita**, e não só dica.

O que o X280 guarda (documento 125, Q125-7): ato concessório, órgão concedente, projeto, vigência e receita líquida por benefício. O dicionário **não tem** essa entidade; o desenho **não está feito** e você **ainda não viu** nenhuma lista de campos dele. O X280 vale também para o lucro real com `IND_LUC_EXP` = “S”, o que alarga o assunto além do presumido.

## 4. Correções ao documento 125

| Onde                                                                                   | O que estava                                                                                                | Fica                                                                                             |
|----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Seção 4.3 e Q125-5                                                                     | “O P130 e o P230 são gerados **só quando** a forma de tributação é lucro presumido **e** o indicador é sim” | **… e** `OPT_REFIS` **= S** (quadro de relação de registros do manual)                           |
| Seção 6, primeiro item                                                                 | “O desenho **não exige o Refis**: só o indicador”                                                           | O **manual exige** o Refis; o contador só confirma o direito                                     |
| Q125-7 e seção 5 (conferência P230 6 × X280)                                           | X280 “fica de fora agora”; a conferência “não existe hoje”                                                  | **Não pode ficar de fora** (seção 3); a conferência é **erro do PVA**                            |
| Seção 6, último item (benefício de 75% da Sudam e da Sudene excluído para o presumido) | Dúvida de consultoria sobre quem tem o direito                                                              | Segue para o contador; o ERP **não decide** o direito, só gera o que o indicador e o Refis dizem |

## 5. Perguntas (as de hoje)

| \#                              | Pergunta                                                                                                                                                                                                                                                                                                                                                                                                                              | Recomendação                                                                                                                                                   |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Q125-5 (redação corrigida)**  | O P130 e o P230 só são gerados com **lucro presumido (forma 5 ou 7), qualificação 01,** `OPT_REFIS` **= S e** `IND_RED_ISEN` **= S** (regra do manual)? O `OPT_REFIS` vem do Refis por período (documentos 127 e 128)?                                                                                                                                                                                                                | **Sim**, é a regra do manual                                                                                                                                   |
| **Q131-1 (substitui a Q125-7)** | Como entra o **X280** (obrigatório com `IND_RED_ISEN` = S)? **A.** Entra **agora**, com desenho próprio (nova entidade; lista de campos para você ver antes) e a conferência de erro com o P230 linha 6. **B.** Entra depois, e até lá o ERP **bloqueia** `IND_RED_ISEN` = S no presumido e **avisa** que o arquivo seria rejeitado. **C.** Entra depois, e o ERP gera o P130 e o P230 **sem o X280**, avisando que o PVA vai recusar | **A**, porque o P130 e o P230 já entram agora (Q99-1) e o X280 é parte do mesmo benefício. Se preferir esperar, **B** (não gera arquivo que a Receita rejeita) |
| **Q125-6**                      | O mesmo método da Q93-1 (alternativa A, duas linhas de vigência) vale para o P200 26 e o P400 21?                                                                                                                                                                                                                                                                                                                                     | **Sim**, é a mesma regra                                                                                                                                       |

As **Q125-1 a Q125-4** seguem como estavam (desenho do ERP ou valor do contador); a **Q125-2** e a **Q125-4** ganham o apoio da planilha descrito na seção 2.

## 6. Limites do que li

- Li o manual **no texto extraído** (quadro de relação de registros e regras do X280) e a **carga da planilha de 24/09/2026**. **Não li** os arquivos de regras de validação da tabela dinâmica (“SPEDECF_DINAMICA_P130_REGRAS” e “P230_REGRAS”), que o manual cita mas não reproduz; neles pode haver regra que a planilha de fórmulas não mostra.
- A frase da `REGRA_ISENCAO_REDUCAO` é ambígua (seção 3, item 2); li como exigência de X280 e de benefício positivo com o indicador em “S”.
- **Não testei** nenhuma dessas regras contra um arquivo real com `IND_RED_ISEN` = “S”: o arquivo do documento 126 tem `IND_RED_ISEN` = “N”.
- A contagem **não** inclui o X280, porque o desenho não existe.

# Origem: documento 132

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Respostas da Q125, Q128-1 e Q128-2, e o desenho do X280 (atividades incentivadas) — Documento 132

> **Versão 2 (27/10/2026): Q132-1 a Q132-4 respondidas; nada foi aplicado ao dicionário.** Ele continua na **revisão 24** (925 entidades e 10.033 campos). Com o que você aprovou (as duas entidades do X280, com 17 campos, e a entidade de mapeamento, com 10), a revisão 25 prevê **932 entidades e 10.129 campos**; com as propostas pendentes dos documentos 127 e 128, **933 e 10.145**. A única pergunta aberta deste documento é a **Q132-5**.

*Versão 2: respostas à Q132-1 a Q132-4 (seção 2.1). Versão 1, resposta ao que você escreveu em 27/10/2026 depois do documento 131: Q125-5 sim; Q131-1 opção A (X280 entra agora); Q125-4 “deixar alterar”; Q125-1 e Q125-3 com comentários; Q128-1 “já está respondida”; Q128-2 sim; Q128-5 sobre a opção de regime no ano.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Respondidas e registradas:** Q125-5 (sim, com a condição do manual), Q125-4, Q125-1, Q125-3, Q128-1, Q128-2 e Q128-5 (a opção de regime é do início do ano). Duas delas têm **leitura minha** (Q125-1 e Q125-3); a Q128-1 e a Q128-5 têm ressalva (seção 2).
- **O X280 entra agora (Q131-1, opção A).** O desenho está na seção 4: **2 entidades, 17 campos**, a regra de quando existe e as conferências que o manual pede (a de isenção, com a P230 linha 6, é **erro** no PVA).
- **Dois pontos do próprio manual** que não fecham e que só a Receita resolve (seção 5): o P130 não tem linha de 38,4% e as linhas 74 a 77 aparecem como “redução” numa regra do X280. Proponho incluí-los na consulta (Q132-5).
- **Versão 2:** você aprovou as duas entidades do X280 e a de mapeamento (Q132-1), a origem dos valores (Q132-2), os 11 tipos de benefício (Q132-3) e o X280 também para o lucro real (Q132-4). **Pendente de você:** Q125-2, Q125-6 e a Q132-5.

## 2. Suas respostas e como as li

| Pergunta                        | Sua resposta                                                                                                                                                                                                                           | Como li                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | O que entra                                                      |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| **Q125-5**                      | “sim”                                                                                                                                                                                                                                  | Redação do documento 131: P130 e P230 só são gerados com lucro presumido (forma 5 ou 7), qualificação 01, `OPT_REFIS` = S e `IND_RED_ISEN` = S. O `OPT_REFIS` vem do Refis por período (Q128-2)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Texto de regra; sem campo                                        |
| **Q131-1 (no lugar da Q125-7)** | “Opção A”                                                                                                                                                                                                                              | O X280 **entra agora**, com desenho próprio e a conferência com o P230 linha 6                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Seção 4 (propostas, você ainda não viu)                          |
| **Q125-4**                      | “Deixar alterar”                                                                                                                                                                                                                       | O ERP **preenche** a P300 linha 8 com a P230 linha 37 e o contador **pode alterar**, com motivo. Aviso se passar do limite (P300 3 + 4 + 5) ou se divergir da 37                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | `Eh_Alterado` e `Motivo_Alteracao` já existem; sem campo         |
| **Q125-1**                      | “eu posso ter mais de uma linha do plano de contas mapeado para linha do P130, P200 em diante”                                                                                                                                         | **Ambíguo.** Leitura adotada: **várias contas (ou códigos do plano) somam numa mesma linha** da ECF, no P130, no P200 e nas demais abas, e é a entidade `Cad_Ecf_Linha_Mapeamento` (documento 125, seção 4.1) que faz isso, com conta contábil **ou** código do plano. Isso responde “entidade única” e fecha a pergunta. **Não li** como “uma conta em várias linhas”: a regra de a conta não entrar em duas linhas da mesma aba **continua**. Você não disse “sim” à entidade com todas as palavras; li o comentário como aprovação                                                                                                                                                                                              | **+1 entidade, +10 campos** (aprovação lida; confirmo na Q132-1) |
| **Q125-3**                      | “Sim digitável, com conferência, mas pode permitir o mapeamento se esta informação tiver separada na contabilidade”                                                                                                                    | P230 linha 38 (redução por reinvestimento) é **digitada pelo contador, com motivo**. **Conferência** (leitura minha, você não disse contra o quê): aviso se o valor passar do limite da fórmula da P300 9 e, havendo contas mapeadas, se divergir do saldo delas. Se a contabilidade tem o valor separado, a linha **também aceita mapeamento** (ela é “editável”, então a entidade já permite)                                                                                                                                                                                                                                                                                                                                    | Sem campo; texto de regra                                        |
| **Q128-1**                      | “Esta já está respondida”                                                                                                                                                                                                              | **Ressalva.** Li que vale o que você disse na Q126-2 (o Refis é **por período**, um período optante e outro não). A regra do documento 128 (“trimestre de Refis” = optante em **algum dia** dele, com datas exatas) **não** foi decidida com essas palavras; fica como **leitura minha para o contador confirmar** (item do contador), principalmente o ingresso no meio do trimestre                                                                                                                                                                                                                                                                                                                                              | `Optante_Refis` por período (já previsto); sem campo novo        |
| **Q128-2**                      | “Sim”                                                                                                                                                                                                                                  | `0010.OPT_REFIS` vai **S** se houve Refis em algum trimestre do ano, inclusive no ano da exclusão. A recomendação trazia um **aviso no ano partido**; li o “sim” como incluindo esse aviso, até o contador responder                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Texto de regra                                                   |
| **Q128-5**                      | “A opção de lucro presumido ou lucro real é no começo do ano; no momento do preenchimento da ECF não é mais possível mudar. Pode orientar para o ano seguinte mudar a tributação, mas para o preenchimento do ano não é mais possível” | **Ressalva.** Li que o ERP **não muda o regime no meio do ano** nem na ECF daquele ano: a forma de tributação do ano é a escolhida no início. Quando a empresa é excluída do Refis, o ERP **avisa e orienta** a trocar a tributação **no ano seguinte**. **Tensão com o manual:** o manual prevê o efeito da exclusão do Refis **a partir do trimestre seguinte** para a PJ obrigada ao lucro real, e tem a forma `FORMA_TRIB` = 3 (presumido pelo Refis e depois real) para isso. Sigo a sua regra; o **contador confirma** se a ECF do ano da exclusão pode ficar toda no presumido. **Não respondeu** como o ERP sabe que a empresa só podia estar no presumido por causa do Refis (contador marca na hora, minha recomendação) | Texto de regra; sem campo                                        |

### 2.1 Respostas da versão 2

| Pergunta   | Sua resposta                        | Como li                                                                                                                                                                                                                                          | O que entra                  |
|------------|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| **Q132-1** | “sim”                               | Aprovadas as duas entidades do X280, `Cad_Incentivo_Fiscal_Ir` (12 campos) e `Mov_Ecf_Incentivo_Ano` (5 campos), como nas seções 4.1 e 4.2, e a `Cad_Ecf_Linha_Mapeamento` (+1 entidade, +10 campos), como li na Q125-1                          | **+3 entidades, +27 campos** |
| **Q132-2** | “Sim”                               | Os valores do X280 nascem **sugeridos** pela apuração (um projeto por tipo), o contador **reparte** quando há mais de um, e as conferências **só avisam**, mesmo as que são erro no PVA                                                          | Texto de regra               |
| **Q132-3** | “Fazer a recomendação”              | O `Tipo_Beneficio` tem **as 11 opções do manual**, incluindo PERSE e subvenção para investimento (Lei 14.789/2023)                                                                                                                               | Já nos 12 campos             |
| **Q132-4** | “Sim também vale para o lucro real” | O X280 vale também para o lucro real com `IND_LUC_EXP` = S, nas mesmas entidades. **Conferido:** o perfil fiscal já tem os indicadores `lucro_exploracao` (`IND_LUC_EXP`) e `isencao_reducao` (`IND_RED_ISEN`) no domínio `indicador_perfil_ecf` | Texto de regra; sem campo    |

## 3. Quando o X280 existe

Pelo manual, o X280 é **obrigatório condicionado** a `0020.IND_LUC_EXP` = “S” **ou** `0020.IND_RED_ISEN` = “S”. Fora disso o registro não existe para a empresa. O ERP gera o X280 **só** nessas condições (`IND_RED_ISEN` = “S” exige, pelas regras do campo, Refis, qualificação 01 e presumido; documento 131).

## 4. Proposta: duas entidades

### 4.1 `Cad_Incentivo_Fiscal_Ir` (nova, 12 campos; com vigência)

O cadastro de **cada benefício, projeto e estabelecimento** (o manual manda informar “individualizadamente todos os benefícios fiscais e o respectivo projeto”).

| **Campo**                                                  | **Tipo lógico**                  | **Campo do X280** | **Descrição / regra**                                                                                                                                                                                                                                      |
|------------------------------------------------------------|----------------------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ID_Incentivo_Fiscal_Ir**                                 | *identificador*                  | —                 | —                                                                                                                                                                                                                                                          |
| **ID_Filial**                                              | *referência (Cad_Filial)*        | `CNPJ_INCENTIVO`  | O estabelecimento com o benefício; o CNPJ completo sai do cadastro da filial. **Obrigatório.** A empresa vem da filial                                                                                                                                     |
| **Tipo_Beneficio**                                         | *enumeração*                     | `IND_ATIV`        | `isencao`, `reducao_100`, `reducao_75`, `reducao_70`, `reducao_50`, `reducao_33_33`, `reducao_25`, `reducao_12_5`, `reducao_reinvestimento`, `perse`, `subvencao_investimento` (as 11 do manual; o “00 não preenchido” fica de fora). **Obrigatório**      |
| **Orgao_Concedente**                                       | *enumeração*                     | `IND_CONCEDENTE`  | `sudam`, `sudene`, `outros`. **Obrigatório**                                                                                                                                                                                                               |
| **Tipo_Projeto**                                           | *enumeração*                     | `IND_PROJ`        | `novo_empreendimento`, `modernizacao`, `ampliacao`, `diversificacao`, `manutencao_empreendimento`, `prouni`, `padis`, `evento_fifa`, `servico_fifa_spe`, `evento_cio`, `servico_cio_spe`, `outros` (as 12 do manual; o “00” fica de fora). **Obrigatório** |
| **Ato_Concessorio**                                        | *texto (30), opcional*           | `ATO_CONC`        | Natureza e número do ato; nos projetos da Sudam e da Sudene, o número do ato da unidade da RFB que reconheceu o direito. **Vazio sai como “Outros”**, como o manual manda                                                                                  |
| **Inicio_Fruicao**                                         | *data*                           | `VIG_INI`         | Início da fruição, como no ato. **Obrigatório.** (Não se chama `Vigencia_Inicio`: esse nome é da versão do registro)                                                                                                                                       |
| **Fim_Fruicao**                                            | *data*                           | `VIG_FIM`         | Fim da fruição, como no ato. **Obrigatório**                                                                                                                                                                                                               |
| **ID_Ncm**                                                 | *referência (Cad_NCM), opcional* | `NCM_INCENTIVO`   | O produto sujeito ao benefício                                                                                                                                                                                                                             |
| **Vigencia_Inicio**, **Vigencia_Fim**, **Motivo_Vigencia** | *data, data, texto opcional*     | —                 | A vigência da **versão do cadastro**, no padrão do dicionário (31/12/9999 quando em aberto)                                                                                                                                                                |

### 4.2 `Mov_Ecf_Incentivo_Ano` (nova, 5 campos)

O valor de **cada projeto em cada ano-calendário**.

| **Campo**                     | **Tipo lógico**                        | **Campo do X280**   | **Descrição / regra**                                                                                         |
|-------------------------------|----------------------------------------|---------------------|---------------------------------------------------------------------------------------------------------------|
| **ID_Incentivo_Ano**          | *identificador*                        | —                   | —                                                                                                             |
| **ID_Incentivo_Fiscal_Ir**    | *referência (Cad_Incentivo_Fiscal_Ir)* | —                   | O projeto                                                                                                     |
| **Ano_Calendario**            | *inteiro*                              | —                   | O ano da ECF. Único por projeto                                                                               |
| **Receita_Liquida_Incentivo** | *número*                               | `REC_LIQ_INCENTIVO` | Receita líquida do benefício no ano. **Obrigatório**                                                          |
| **Valor_Incentivo**           | *número, opcional*                     | `VL_INCENTIVO`      | Valor da isenção, redução ou subvenção. É opcional no manual; nas conferências abaixo entra **zero** se vazio |

**Como os valores nascem (proposta, Q132-2):** quando o ano tem **um só projeto** do tipo, o ERP **sugere** o `Valor_Incentivo` pela apuração (P230 linha 6 no presumido; as linhas do N610 no lucro real) e a receita pela soma das linhas do P130 ou do N600; quando há **mais de um projeto do mesmo tipo**, o contador **reparte** o total entre eles. Em qualquer caso o contador pode alterar. As conferências **só avisam** (como na Q99-3), mesmo as que são **erro no PVA**; o aviso diz qual é a regra da Receita.

### 4.3 Conferências do manual (o que o ERP compara)

| Tipo do benefício                                                                | O X280 (soma no ano) tem de ser igual a                                                     | Resultado no PVA                        |
|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|-----------------------------------------|
| Isenção, presumido (forma 5 ou 7)                                                | **P230 linha 6** somada nos quatro trimestres                                               | **Erro**                                |
| Isenção, presumido/real (forma 3 ou 4)                                           | N610 linhas 5, 20, 25, 30, 35 e 40 mais P230 linha 6                                        | **Erro**                                |
| Isenção, lucro real (forma 1 ou 2), concedente Sudam ou Sudene                   | N610 linhas 10 e 15                                                                         | **Erro**                                |
| Isenção, lucro real, concedente Outros                                           | N610 linhas 5, 20, 25, 30, 35 e 40                                                          | **Erro**                                |
| Redução de 100%, 75%, 70%, 50%, 33,33%, 25%, 12,5% e reinvestimento (lucro real) | N610 linhas 45, 50, 55, 60, 65, 70, 75 e 77, nessa ordem                                    | **Erro**                                |
| Receita líquida, isenção                                                         | N600 linhas 2 a 9 e (presumido) P130 linhas 2 a 5                                           | **Aviso**                               |
| Receita líquida, reduções                                                        | N600 linhas 10 a 17 e (presumido) as linhas de receita dos blocos de redução do P130        | **Aviso**                               |
| Com `IND_LUC_EXP` = S ou `IND_RED_ISEN` = S                                      | Existir X280 de tipo 01 a 08 e o benefício (N630 linha 17 mais P300 linha 8) maior que zero | **Erro** (frase ambígua; documento 131) |

Para as **reduções do presumido** o manual **não traz** conferência do X280 com o P230 (só a isenção). O ERP **não inventa** uma.

## 5. O que não fecha no manual (para a Receita)

## 1. **A regra** `REGRA_RECEITA_REDUCOES` soma, no P130, as linhas de receita **74 a 77** como receita de “reduções”. Mas a fórmula da P130 linha 78 chama essas mesmas linhas de **“demais atividades”** (sem benefício). Uma das duas está errada; a regra é só aviso. 2. **O P130 não tem linha de 38,4%**, e o P200 linha 10 inclui `P200(9)*0,384`. A orientação do P130 diz que a soma dos nove lucros deve coincidir com o P200 linha 10: para quem tem receita a 38,4% **não fecha**.

Proponho **incluir os dois na consulta à Receita (documento 98) como pergunta 8** (Q132-5). O envio continua sendo seu.

## 6. O que muda no dicionário (se aprovado)

| Item                                                                       | Entidades | Campos     |
|----------------------------------------------------------------------------|-----------|------------|
| Revisão 25 prevista antes deste documento                                  | 929       | 10.102     |
| `Cad_Ecf_Linha_Mapeamento` (Q125-1; Q132-1, sim)                           | +1        | +10        |
| `Cad_Incentivo_Fiscal_Ir` (12) e `Mov_Ecf_Incentivo_Ano` (5) (Q132-1, sim) | +2        | +17        |
| **Revisão 25 prevista agora**                                              | **932**   | **10.129** |
| Propostas pendentes dos documentos 127 e 128                               | +1        | +16        |
| **Total se tudo for aprovado**                                             | **933**   | **10.145** |

O `Mes_Competencia` da Q128-3 está nas pendentes dos documentos 127 e 128.

## 7. Perguntas

**Respondidas em 27/10/2026:** Q132-1, Q132-2, Q132-3 e Q132-4 (seção 2.1). **Aberta:**

| \#         | Pergunta                                                                                                                                       | Recomendação |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **Q132-5** | Incluir os **dois pontos da seção 5** na consulta à Receita (documento 98) como **pergunta 8** (eu escrevo o texto num arquivo, como as sete)? | **Sim**      |

**Não decidi nada** na Q132-5.

## 8. Para o contador

- **Regra do Refis no trimestre** (Q128-1): “algum dia no trimestre”, com o ingresso no meio do trimestre (o manual não diz).
- **Reduções do presumido no X280:** como a Receita confere, já que o manual só traz a regra da isenção.
- **Fundamento de quem tem direito** a cada benefício (o ERP guarda o que o contador cadastra; não decide o direito).

## 9. Limites do que li

- O desenho do X280 vem do **manual** (campos, valores válidos e regras) e do padrão do dicionário. **Não vi** um arquivo de ECF com X280.
- **Não li** os arquivos de regras de validação das tabelas dinâmicas.
- O `IND_LUC_EXP` **existe** no domínio `indicador_perfil_ecf` (conferido na versão 2).
- A frase da regra `REGRA_ISENCAO_REDUCAO` é ambígua (documento 131).
- As suas respostas à **Q125-1** e à **Q125-3** têm leitura minha (seção 2); a **Q128-1** ficou com ressalva.

# Origem: documento 134

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q125-2: as quatro linhas de “demais atividades” do P130 (linhas 74 a 77) — Documento 134

> **Versão 2 (28/10/2026): você respondeu as seis perguntas (Q134-1 a Q134-6, todas “sim”), e a Q125-2 está respondida.** A única diferença do meu texto é a Q134-3: você pediu que o ERP **só avise a diferença, para correção manual** (seção 5.1 e seção 8). **Nada foi aplicado ao dicionário.** Ele continua na **revisão 25** (932 entidades e 10.130 campos); a regra **não cria campo nem entidade** (só texto de regra) e entra na revisão 26 no seu próximo “consolidar”. A orientação da linha P130 6 passa a valer com **P130/78** (sua resposta à Q134-6); a pergunta 8 da consulta à Receita está no documento 98, seção 3.8.

*Documento pedido por você (“detalhar Q125-2”). Estende os documentos 125 e 131. As leituras de norma e de prática contábil são minhas e **não foram conferidas** com o contador nem na Receita.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A pergunta.** O P130 tem nove blocos, um por benefício. Oito são incentivados (isenta, reduções de 75%, 70%, 50%, 33,33%, 25% e 12,5%, e reinvestimento) e **um é “demais atividades”**, a receita sem benefício. Cada bloco tem **quatro linhas de receita** (por percentual de presunção: 1,6%, 8%, 16% e 32%). A Q125-2 pergunta se as quatro linhas das demais atividades (**74 a 77**) são **derivadas** (receita total do percentual menos o que está nos oito blocos incentivados) e se **só as contas incentivadas são mapeadas**.
- **A minha proposta (a mesma recomendação do documento 125, agora com as regras de borda):** a linha das demais atividades em cada percentual = **a receita total daquele percentual na apuração do IRPJ menos a soma das linhas incentivadas do mesmo percentual**. O valor nasce **calculado**, o contador pode **alterar com motivo** (como em qualquer linha editável), e o ERP **avisa** quando algo não fecha. Ninguém precisa mapear a receita comum.
- **Por que essa conta é a certa.** A orientação da planilha da Receita diz que a **soma dos nove lucros presumidos** do P130 (linhas 6, 15, 24, 33, 42, 51, 60, 69 e 78) **deve coincidir com a linha 10 do P200**. Se o P200 tem a receita total por percentual (linhas 2, 4, 6 e 8) e o P130 a reparte entre os blocos, “demais = total menos incentivadas” é exatamente o que faz as duas somas coincidirem.
- **Três pontos em que a conta não fecha sozinha** e que eu quero que você decida (seção 5): **(1)** o **arredondamento por linha** pode dar **R\$ 0,01** de diferença entre a soma dos blocos e o P200 10 (o ERP só avisa a diferença, para correção manual); **(2)** a receita mapeada como incentivada pode **passar** da receita total do percentual (a derivada ficaria **negativa**); **(3)** no **regime de caixa** a receita total vem das baixas e as contas mapeadas medem a competência.
- **Duas linhas que a Q125-2 não cobria:** as linhas **79 e 80** das demais atividades (ajustes de preços de transferência e recuperação de custos). Proponho a **mesma regra**, tomando como total o **P200 15 e o P200 14** (seção 6).
- **Dicionário:** **nenhum campo, nenhuma entidade**. O valor derivado usa o que já existe: `Mov_Ecf_Apuracao_Linha_Valor` com `Origem` = `calculo`, `Valor_Calculado_Com_Sinal` e `Eh_Alterado` (seção 7). A contagem segue 932 entidades e 10.130 campos.

## 2. O que o P130 pede nas linhas 74 a 80

Lido da carga da planilha da Receita (leiaute 12), aba P130, vigência de 01/01/2015 sem fim:

| Linha | Tipo na planilha      | Descrição                                                | Fórmula                                                          |
|-------|-----------------------|----------------------------------------------------------|------------------------------------------------------------------|
| 73    | rótulo                | DEMAIS ATIVIDADES                                        |                                                                  |
| 74    | editável              | Receita bruta sujeita ao percentual de 1,6%              |                                                                  |
| 75    | editável              | Receita bruta sujeita ao percentual de 8%                |                                                                  |
| 76    | editável              | Receita bruta sujeita ao percentual de 16%               |                                                                  |
| 77    | editável              | Receita bruta sujeita ao percentual de 32%               |                                                                  |
| 78    | cálculo alterável     | Lucro presumido das demais atividades                    | `P130(74)*0,016 + P130(75)*0,08 + P130(76)*0,16 + P130(77)*0,32` |
| 79    | editável              | Ajustes decorrentes de métodos (preços de transferência) |                                                                  |
| 80    | editável              | Recuperação de custos e despesas                         |                                                                  |
| 81    | cálculo não alterável | Lucro presumido ajustado das demais atividades           | `SOMA(P130(78:80))`                                              |
| 82    | cálculo não alterável | Total do lucro presumido ajustado                        | soma das linhas 9, 18, 27, 36, 45, 54, 63, 72 e 81               |

Duas observações da própria planilha:

- **A orientação da linha 78** diz: “O somatório dos valores informados nas linhas P130/6, P130/15, P130/24, P130/33, P130/42, P130/51, P130/60, P130/69 e P130/78 deve coincidir com o valor constante da linha P200/10.” É a regra que a seção 4 usa. (A orientação da linha 6 repete a lista, mas com **P130/68** no lugar de **P130/78**; a linha 68 não é um lucro presumido, então leio como **erro de digitação** do manual. Proponho incluir o ponto na consulta à Receita, **Q134-6**.)
- **A descrição das linhas 74 a 77** diz “beneficiado com a redução do imposto de renda”, texto copiado dos blocos incentivados, embora o bloco seja “demais atividades”, sem benefício. Já está registrado como o ponto 1 da pergunta 8 da consulta à Receita (Q132-5): a regra do X280 trata as linhas 74 a 77 como redução, e a fórmula da linha 78 as chama de demais atividades. **Leio as linhas 74 a 77 como a receita sem benefício**, que é o que o nome do bloco e a fórmula da linha 78 dizem.

A linha 78 é de **cálculo alterável**: o contador pode alterar o valor calculado com motivo. Isso será útil na seção 5.1.

## 3. De onde sai a “receita total por percentual”

O que o dicionário guarda (revisão 25), em `Mov_Apuracao_Presuncao_Atividade`: uma linha **por apuração, por imposto e por atividade de presunção**, com `Receita_Bruta_Atividade`, `Percentual_Presuncao_Padrao` e, para a LC 224/2025, a faixa padrão e a majorada. O documento 99 já usa essa entidade para preencher as linhas **2, 4, 6 e 8 do P200** (e a 9, de 38,4%, só para a Empresa Simples de Crédito).

**Leitura adotada:** a “receita total por percentual” do P130 é a **mesma** que alimenta o P200, tomada **só do IRPJ** (`ID_Imposto` = IRPJ, porque o P130 e o P200 são abas do IRPJ; os percentuais da CSLL são outros) e **somada por** `Percentual_Presuncao_Padrao`. A LC 224/2025 **não muda isso**: o acréscimo de 10% aparece nas linhas 25210 a 25250 do P200, e as linhas 2, 4, 6 e 8 continuam sendo a receita total do percentual padrão (a faixa majorada é só a repartição da mesma receita, na apuração).

Os percentuais das linhas do P130 (1,6%, 8%, 16% e 32%) são os da planilha, fixos na fórmula. Se a Receita mudar a lista de percentuais de uma atividade, o P130 muda junto com a planilha (carga com vigência), e a regra da seção 4 não precisa mudar.

## 4. A regra proposta

Para cada percentual *p* (1,6%, 8%, 16% e 32%), no período da apuração (o trimestre):

- **Receita total(*p*)** = soma de `Receita_Bruta_Atividade` das atividades do IRPJ com `Percentual_Presuncao_Padrao` = *p* (o que o P200 lê nas linhas 2, 4, 6 ou 8).
- **Incentivadas(*p*)** = soma das linhas de receita do percentual *p* dos **oito blocos incentivados** do P130 (as quatro linhas de receita de cada bloco: 2 a 5, 11 a 14, 20 a 23, 29 a 32, 38 a 41, 47 a 50, 56 a 59 e 65 a 68), que vêm das **contas mapeadas** (Q125-1) e das alterações do contador.
- **Demais atividades(*p*)** = Receita total(*p*) − Incentivadas(*p*), gravada na linha 74 (1,6%), 75 (8%), 76 (16%) ou 77 (32%).

Como o ERP guarda isso, com o que já existe: a linha 74 a 77 é uma linha **editável**; o valor derivado entra com `Origem` = `calculo`, e se o contador alterar, `Eh_Alterado` = sim, `Valor_Calculado_Com_Sinal` guarda o que o ERP derivou e `Motivo_Alteracao` é obrigatório (regra que já existe).

**Ordem de cálculo.** O ERP só calcula as demais atividades **depois** de ter as oito linhas incentivadas daquele percentual (mapeadas ou alteradas). Se o contador alterar depois uma linha incentivada, o ERP **recalcula as demais atividades** (a menos que o contador tenha alterado a linha das demais, caso em que o valor do contador fica e o aviso da seção 5.1 mostra a diferença).

**Quando existe.** Como na Q125-5 (sua resposta: sim, e a planilha confirma): o P130 só é gerado para o presumido com `IND_RED_ISEN` = S **e** `OPT_REFIS` = S. Fora disso nenhuma linha das demais atividades é calculada.

**O que isso evita.** Mapear **toda** a receita da empresa a linhas do P130 seria trabalho sem ganho: só a receita incentivada precisa de uma conta separada. Mapeada a incentivada, o restante sobra sozinho nas demais atividades.

## 5. Onde a conta não fecha sozinha

### 5.1 Arredondamento por linha: diferença de R\$ 0,01

O documento 126 mostrou, com um arquivo real, que a ECF arredonda **cada linha** de cálculo a centavos (sem isso, 106 de 108 linhas conferidas; com, 108 de 108). Pela mesma razão, “a soma dos nove lucros do P130 coincide com o P200 10” **pode diferir em R\$ 0,01** quando a receita de um percentual está repartida em mais de um bloco, porque a soma dos arredondamentos não é o arredondamento da soma.

Exemplo, só o percentual de 32%: receita total R\$ 600.000,01, dos quais R\$ 200.000,02 estão numa linha incentivada (redução de 75%) e R\$ 399.999,99 nas demais atividades.

| Cálculo                                         | Valor sem arredondar | Arredondado na linha |
|-------------------------------------------------|----------------------|----------------------|
| Lucro do bloco de 75% (200.000,02 × 0,32)       | 64.000,0064          | 64.000,01            |
| Lucro das demais atividades (399.999,99 × 0,32) | 127.999,9968         | 128.000,00           |
| **Soma do P130** (linhas 15 e 78)               |                      | **192.000,01**       |
| **P200 10** (600.000,01 × 0,32)                 | 192.000,0032         | **192.000,00**       |
| Diferença                                       |                      | **R\$ 0,01**         |

Não sei se o PVA da Receita tolera esses centavos (o manual diz só “deve coincidir”). **Sua resposta (Q134-3): “avisa a diferença para correção manual”.** O ERP calcula cada linha como a planilha manda, **mostra a diferença no aviso** e **não ajusta nada nem preenche sugestão**; a correção é manual, e o contador que quiser corrigir altera a **linha 78** (lucro presumido das demais atividades, que é de **cálculo alterável**) com motivo (`Eh_Alterado` e `Motivo_Alteracao`, que já existem). É a mesma ideia da Q99-3 (conferência só avisa). **Mudei o meu texto:** eu tinha proposto que o ERP sugerisse o valor com o motivo “arredondamento” já preenchido; li a sua resposta como **aviso sem sugestão**, a leitura mais restrita.

### 5.2 A receita incentivada passa da receita total do percentual

Se a soma das contas mapeadas como incentivadas em um percentual **passar** da receita total do mesmo percentual na apuração, a derivada ficaria **negativa**. Isso significa que há erro de origem: o percentual da conta mapeada está errado (a conta tem receita de mais de um percentual), a nota foi classificada em outra atividade, ou a competência da conta e a da apuração não batem.

**Proponho:** a linha das demais atividades vira **zero** (nunca negativa: receita não é negativa), o ERP mostra o excesso em um aviso (qual percentual, quanto, quais contas) e **não bloqueia** a geração; quem corrige é o contador (**Q134-2**). Com zero na linha, a soma dos lucros deixa de coincidir com o P200 10, e o aviso da seção 5.1 também aparece, o que dá ao contador duas pistas do mesmo problema.

**Limite do desenho:** a regra do documento 125 diz que **uma conta só entra em uma linha da mesma aba** na mesma vigência. Isso significa que **cada conta incentivada tem um só benefício e um só percentual**. Se a empresa lança numa mesma conta de receita incentivada serviços de percentuais diferentes, o contador precisa **separar a conta** (uma por percentual) ou **ajustar a linha** com motivo. Não proponho dividir uma conta por percentual no mapeamento: exigiria saber, lançamento a lançamento, a atividade da nota, e o dicionário não liga o lançamento da conta ao item da nota nesse nível.

### 5.3 Regime de caixa

Pela Q126-3 (sua resposta: sim), o presumido pode apurar a receita por **caixa** (`Criterio_Reconhecimento_Receita`), e o documento 127 desenha a receita de caixa como as **baixas repartidas pelos itens**. Nesse caso a **receita total do percentual** (P200 2, 4, 6 e 8) vem **das baixas**, mas as **contas mapeadas** à linha incentivada medem o **movimento contábil por competência**. A conta “demais = total − incentivadas” mistura os dois critérios e o resultado pode estar errado em qualquer direção.

**Proponho:** com o critério de caixa, o ERP **calcula do mesmo jeito**, **mostra um aviso fixo** de que a linha incentivada vem de conta por competência e **exige o ajuste do contador, com motivo**, antes de confirmar a geração do P130 (como o documento 125, seção 4.1, já dizia para o regime de caixa). Não desenho agora a identificação da receita incentivada pela baixa (**Q134-4**).

### 5.4 O que fica fora: receita de 38,4%

A linha 9 do P200 (38,4%) existe só para a **Empresa Simples de Crédito** (LC 167/2019) e entra no P200 10, mas o P130 **não tem linha de 38,4%** em nenhum bloco. Para quem tem essa receita, a soma do P130 **nunca** coincide com o P200 10, por ausência de linha, e não por erro do ERP. É o ponto 2 da pergunta 8 da consulta à Receita (Q132-5). **Proponho** não tratar: o ERP avisa que a receita de 38,4% não tem onde entrar no P130 e deixa o contador decidir.

## 6. As linhas 79 e 80 das demais atividades

A Q125-2 pergunta só sobre as linhas 74 a 77. As linhas **79** (ajustes decorrentes de métodos de preços de transferência) e **80** (recuperação de custos e despesas) das demais atividades têm o mesmo problema: o documento 125 (seção 4.2) diz que as duas linhas de **cada bloco** vêm de contas mapeadas, mas **para o bloco das demais** isso obrigaria a mapear toda conta de recuperação de custos e de ajuste da empresa.

O P200 já tem as duas coisas **no total**: **P200 14** (recuperação de custos e despesas) e **P200 15** (ajustes decorrentes de métodos, preços de transferência), preenchidas pela Q99-2 (contas mapeadas ao plano referencial). **Proponho** a mesma regra:

- **P130 79** = P200 15 − soma das linhas de ajustes dos oito blocos incentivados (linhas 7, 16, 25, 34, 43, 52, 61 e 70).
- **P130 80** = P200 14 − soma das linhas de recuperação dos oito blocos incentivados (linhas 8, 17, 26, 35, 44, 53, 62 e 71).

Isso é **leitura minha**: o manual **não** diz que o total dos ajustes do P130 coincide com o P200 14 ou 15 (a orientação só cita o lucro presumido, linhas 6, 15… e 78). A regra me parece a consequência natural, porque os dois valores são os **mesmos** ajustes que entram na base do imposto pelo P200 (**Q134-5**). Mesmo tratamento de negativo (zero e aviso) e de alteração com motivo.

## 7. O que muda no dicionário

| Item                                                 | Efeito                                                                                                                                                                                | Campos |
|------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| Linhas 74 a 77 (e 79 e 80, se a Q134-5 for aprovada) | Valor derivado: `Mov_Ecf_Apuracao_Linha_Valor` com `Origem` = `calculo`; alteração do contador com `Eh_Alterado`, `Motivo_Alteracao` e `Valor_Calculado_Com_Sinal` (todos já existem) | 0      |
| Conferências das seções 5.1, 5.2 e 5.3               | Avisos, sem bloqueio (padrão da Q99-3)                                                                                                                                                | 0      |
| Texto de regra                                       | Entra na descrição de `Mov_Ecf_Apuracao_Linha_Valor.Origem` e de `Cad_Ecf_Linha_Mapeamento` (revisão 26)                                                                              | 0      |
| Carga                                                | As linhas 74 a 80 já estão na carga da planilha; nada muda                                                                                                                            | 0      |

**Contagem:** inalterada, **932 entidades e 10.130 campos**.

## 8. Perguntas (respondidas em 28/10/2026)

| Nº         | Pergunta                                                                                                                                                                          | Sua resposta                                          | Como li                                                                                                                                                                                                                                                                                                                                              |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Q134-1** | Regra da seção 4 (demais atividades = receita total do IRPJ no percentual menos as incentivadas; calculado, alterável com motivo; só as contas incentivadas mapeadas; é a Q125-2) | “Sim correto”                                         | Sim à regra e **às duas leituras** pedidas no fim da seção: as linhas 74 a 77 são receita **sem benefício**, e a receita total do percentual é só a do **IRPJ** (a LC 224/2025 não muda as linhas 2, 4, 6 e 8 do P200). **Q125-2 respondida: sim**                                                                                                   |
| **Q134-2** | Receita incentivada acima da total: demais vira zero e o ERP avisa, sem bloquear                                                                                                  | “Sim”                                                 | Como proposto                                                                                                                                                                                                                                                                                                                                        |
| **Q134-3** | Diferença contra o P200 10: o ERP mostra a diferença e sugere alterar a linha 78                                                                                                  | “Sim avisa a diferença para correção manual”          | **Só aviso com a diferença, sem sugestão preenchida; a correção é manual** (seção 5.1)                                                                                                                                                                                                                                                               |
| **Q134-4** | Regime de caixa: aviso e ajuste do contador com motivo antes de confirmar o P130                                                                                                  | “Sim”                                                 | Como proposto; a identificação da receita incentivada pela baixa fica como gancho                                                                                                                                                                                                                                                                    |
| **Q134-5** | Linhas 79 e 80 das demais atividades = P200 15 e P200 14 menos os oito blocos incentivados                                                                                        | “sim”                                                 | Como proposto (leitura minha, o manual não diz; mesmo tratamento de negativo e de alteração)                                                                                                                                                                                                                                                         |
| **Q134-6** | Incluir na pergunta 8 da consulta à Receita o erro “P130/68”                                                                                                                      | “Sim tem este erro no manual considere com o p130/78” | Sim à inclusão (texto no documento 98, seção 3.8) **e**, enquanto a Receita não responder, a orientação da linha P130 6 vale com **P130/78**: a conferência da soma dos nove lucros usa 6, 15, 24, 33, 42, 51, 60, 69 e 78. A carga da planilha fica **como publicada** (com “P130/68” no texto da orientação), e a leitura entra como nota na carga |

**Não há pergunta aberta neste documento.** O que ainda depende de você, fora dele, é a **Q132-5** (pontos 1 e 2 da pergunta 8, que estão no mesmo texto de consulta).

## 9. Limites do que li

- Li a **carga** das abas P130 (linhas 1 a 82, com fórmulas e orientações) e P200 (linhas 1 a 26 e 25100 a 25250), o dicionário na revisão 25 (`Mov_Apuracao_Presuncao_Atividade`, `Mov_Ecf_Apuracao_Linha_Valor` e `Cad_Ecf_Linha_Mapeamento`) e os documentos 99, 125, 126, 127, 131 e 132.
- **Não provei** a regra contra um arquivo real com P130: o arquivo que você enviou (documento 126) é de 2025 e tem `IND_RED_ISEN` = N, **sem P130**. A regra “demais = total − incentivadas” fecha por construção na aritmética (exemplo da seção 10), mas não sei como o PVA trata os centavos.
- **Não conferi** com o contador a leitura das linhas 74 a 77 como receita sem benefício, a regra das linhas 79 e 80 (seção 6) nem o tratamento do caixa (seção 5.3).
- O exemplo com R\$ 0,01 usa arredondamento “meio para cima” por linha, como no documento 126; **não vi** o PVA arredondando assim em um P130.
- O que o P130 faz com as **empresas estrangeiras de transporte** (orientações das linhas 3 e 4) e com a receita de 38,4% **não foi desenhado**.

## 10. Exemplo completo (valores ilustrativos)

Trimestre com receita total de **R\$ 600.000** a 32% e de **R\$ 150.000** a 8%, tudo no IRPJ. Duas contas mapeadas: **R\$ 50.000** (8%) no bloco “atividade isenta” e **R\$ 200.000** (32%) no bloco “redução de 75%”. Sem ajustes nem recuperação de custos.

| Passo                                            | Cálculo                         | Resultado         |
|--------------------------------------------------|---------------------------------|-------------------|
| Receita total a 8% e a 32% (P200 4 e 8)          | apuração do IRPJ                | 150.000 e 600.000 |
| Linha incentivada, isenta, 8% (P130 3)           | conta mapeada                   | 50.000            |
| Linha incentivada, redução de 75%, 32% (P130 14) | conta mapeada                   | 200.000           |
| **Demais atividades, 8% (P130 75)**              | 150.000 − 50.000                | **100.000**       |
| **Demais atividades, 32% (P130 77)**             | 600.000 − 200.000               | **400.000**       |
| Lucro da atividade isenta (P130 6)               | 50.000 × 0,08                   | 4.000             |
| Lucro do bloco de 75% (P130 15)                  | 200.000 × 0,32                  | 64.000            |
| **Lucro das demais atividades (P130 78)**        | 100.000 × 0,08 + 400.000 × 0,32 | **136.000**       |
| Soma dos lucros (P130 6 + 15 + 78)               | 4.000 + 64.000 + 136.000        | 204.000           |
| P200 10                                          | 150.000 × 0,08 + 600.000 × 0,32 | **204.000**       |
| Diferença                                        |                                 | **0,00** (fecha)  |

# Origem: documento 135

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q125-6: divisão das fórmulas da base de cálculo do presumido (P200 26 e P400 21) — Documento 135

> **Versão 2 (28/10/2026): você respondeu as Q135-1 a Q135-5 (aprovado e sim), e a Q125-6 está respondida.** Para a **Q135-6** você pediu “detalhar a pergunta 9 aqui”: o texto está na **seção 8** e a Q135-6 fica **aberta** até você aprovar o texto. **Nada foi aplicado ao dicionário nem à carga.** O dicionário continua na **revisão 25** (932 entidades e 10.130 campos). A divisão **não cria campo nem entidade**: acontece na **carga** das tabelas dinâmicas (4.486 para 4.488 linhas) e entra na revisão 26 no seu próximo “consolidar”.

*Documento pedido por você (“detalhar Q125-6”). A Q125-6 só pergunta se o método que você aprovou na Q93-1 (alternativa A: uma linha por versão, cada uma com a sua vigência) vale também para duas linhas do lucro presumido. Estende os documentos 99, 118, 125 e 131. As leituras do texto das fórmulas são minhas e **não foram conferidas** com o contador nem com a Receita; **não executei as versões de 2026**.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A pergunta.** A planilha da Receita traz duas linhas do lucro presumido com **duas fórmulas no mesmo texto**: a **P200 linha 26** (base de cálculo do IRPJ) e a **P400 linha 21** (base de cálculo da CSLL), cada uma com um trecho “Até 31/12/2025” e outro “A partir de 01/01/2026”. São o mesmo caso das 11 linhas do lucro real que você mandou dividir na Q93-1 (já na carga da revisão 24).
- **A proposta:** o mesmo método, **sem campo novo**: cada linha vira **duas**, a primeira de 01/01/2015 a 31/12/2025 e a segunda de 01/01/2026 a 31/12/9999, com o texto da Receita sem os rótulos “Até …” e “A partir de …”. A carga passa de **4.486 para 4.488 linhas**.
- **Por que não pode ficar como está:** o motor executa o texto da fórmula vigente; com duas fórmulas no mesmo texto ele não sabe qual executar. O arquivo real de 2025 que você enviou (documento 126) prova a **versão de 2025** das duas linhas (base do IRPJ R\$ 221.911,24 e da CSLL R\$ 235.911,24 no 4º trimestre); a versão de 2026 **não tem prova**.
- **O que muda em 2026 (leitura minha):** nas duas linhas a versão de 2026 **soma o adicional da LC 224/2025** à base (as linhas 25.210 a 25.250 do P200 e 20.210 a 20.230 do P400) e, na CSLL, **passa a zerar a base negativa**.
- **Cinco pontos que a divisão não resolve sozinha** (seção 5): a versão de 2026 da P400 21 cita linhas que só valem a partir de **01/04/2026**; a base da CSLL de 2025 **pode ser negativa**; o texto da P200 26 de 2025 usa **aspas tipográficas**; a versão de 2026 da P200 26 depende de cinco linhas cujas fórmulas **têm parêntese a mais** (pergunta 2 da consulta à Receita); e as duas versões de 2026 **testam a base antes de somar o adicional**.

## 2. A pergunta e a resposta que já existe

**Q93-1 (documento 93, seção 4.1), respondida por você em 22/10/2026: alternativa A.** Duas linhas separadas, cada uma com a sua vigência, sem campo novo. Aplicada na revisão 24 às 11 linhas da cadeia do lucro real (documento 118, seção 4). A única alteração que a carga faz no que a Receita publicou é essa divisão, registrada no `Motivo_Vigencia`.

**Q125-6 (documento 125, seção 8).** Valem as mesmas regras para a **P200 26** e a **P400 21**, que o documento 99 (seção 2) já tinha apontado e o documento 118 (seção 5) deixou “se você aprovar”? Minha recomendação era sim, e a conferência com o manual (documento 131) disse que o manual **não** diz como guardar duas versões: é decisão de desenho do ERP, e a sua decisão da Q93-1 já tem a resposta.

## 3. As duas linhas, como a Receita publicou

Aba P200 e aba P400, linhas calculadas e não alteráveis, vigência de 01/01/2015 sem fim (as duas linhas da carga hoje):

| Linha                      | Versão “Até 31/12/2025”                                                                                                 | Versão “A partir de 01/01/2026”                                                                                                                                                                                                                                   |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **P200 26** (base do IRPJ) | `SE (SOMA(P200(10:21)) - SOMA(P200(22:"25.99")) > 0) ENTAO (SOMA(P200(10:21)) - SOMA(P200(22:"25.99"))) SENAO 0 FIM_SE` | `SE (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) > 0) ENTAO (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) + SOMA(P200("25.210":"25.250"))) SENAO 0 FIM_SE` |
| **P400 21** (base da CSLL) | `SOMA(P400(6:17)) - SOMA(P400(18:20))`                                                                                  | `SE (SOMA(P400(6:17)) - SOMA(P400(18:20)) > 0) ENTAO (SOMA(P400(6:17)) + SOMA(P400("20.210":"20.230")) - SOMA(P400(18:20))) SENAO 0 FIM_SE`                                                                                                                       |

(Na carga, a versão de 2025 da P200 26 traz `"25.99"` com aspas tipográficas; aqui está com aspas retas, e o ponto é a seção 5.3.) Conferi os parênteses e os `SE`/`FIM_SE` das quatro versões: **todas fecham**.

**O que muda em 2026, leitura minha:**

- **P200 26:** (a) a dedução deixa de ser a soma do intervalo `22` a `"25.99"` e passa a ser a soma das **seis linhas nomeadas** (22, 23, 24, 25, 25.01 e 25.02). Leio isso como necessário porque, na tabela, as linhas novas da LC 224/2025 (25.100 a 25.250) ficam **entre** a 25.02 e a 26, e o intervalo as deduziria por engano; (b) **soma o adicional** da LC 224/2025 (linhas 25.210 a 25.250, a parte de 10% sobre a faixa excedente) à base.
- **P400 21:** (a) a base **deixa de poder ser negativa** (a versão de 2025 não tem o `SE`); (b) **soma o adicional** da LC 224/2025 (linhas 20.210 a 20.230).

## 4. O que a divisão produz

Para cada linha, a carga grava **duas linhas** com o mesmo código (`Codigo`), o mesmo `Codigo_Referencia`, o mesmo tipo, formato e descrição, mudando só a fórmula e a vigência (o padrão do documento 118, seção 4):

|                   | Versão 1                                                                                                                                                                        | Versão 2                                           |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| `Vigencia_Inicio` | 01/01/2015                                                                                                                                                                      | 01/01/2026                                         |
| `Vigencia_Fim`    | 31/12/2025                                                                                                                                                                      | 31/12/9999                                         |
| `Formula`         | o texto sob “Até 31/12/2025”, sem o rótulo                                                                                                                                      | o texto sob “A partir de 01/01/2026”, sem o rótulo |
| `Motivo_Vigencia` | “Linha dividida na carga: a fórmula publicada trazia duas versões (até 31/12/2025 e a partir de 01/01/2026); cada versão ficou em uma linha com a sua vigência (Q93-1, Q125-6)” | o mesmo texto                                      |

- **Carga:** 4.486 − 2 + 4 = **4.488** linhas (4.489 se a S200 90 também for dividida, Q118-1).
- `Codigo_Referencia`**:** igual nas duas versões, porque o código da linha é único **por aba e vigência** (Q99-5): as duas versões não se sobrepõem.
- **Dicionário:** nenhuma entidade, campo ou domínio muda. `Mov_Ecf_Apuracao_Linha_Valor.ID_Tabela_Linha` já é a linha “na versão vigente no período”; o valor calculado de um trimestre de 2025 aponta para a versão 1 e o de um trimestre de 2026 para a versão 2.
- **O que prova a divisão:** o arquivo de 2025 (documento 126) conferiu o **4º trimestre de 2025** com a versão 1: base do IRPJ = 169.281,51 + 52.629,73 = **221.911,24**, e base da CSLL = 183.281,51 + 52.629,73 = **235.911,24**. Esses valores batem com o arquivo. A versão 2 **não foi executada**.
- **Como o motor escolhe a versão:** pela **data de início do período apurado** (o trimestre), como no documento 118, seção 7. Os trimestres começam e terminam dentro do ano; **T01/2026 já usa a versão 2**.

**Exemplo da diferença entre as versões** (valores ilustrativos):

| Caso                                                                                                | P200 26 em 2025      | P200 26 em 2026               | P400 21 em 2025 | P400 21 em 2026               |
|-----------------------------------------------------------------------------------------------------|----------------------|-------------------------------|-----------------|-------------------------------|
| P200 10:21 (ou P400 6:17) = 221.911,24 (235.911,24), sem dedução e **adicional R\$ 3.000,00**       | 221.911,24           | **224.911,24**                | 235.911,24      | **238.911,24**                |
| Base sem o adicional igual a **−2.000** (deduções de 12.000 sobre 10.000) e adicional de R\$ 500,00 | 0 (`SE ... SENAO 0`) | **0** (o adicional não entra) | **−2.000**      | **0** (o adicional não entra) |

## 5. Pontos que a divisão não resolve sozinha

### 5.1 A versão de 2026 da P400 21 cita linhas que só valem a partir de 01/04/2026

As linhas 20.210, 20.220 e 20.230 do P400 (o adicional da CSLL, bloco LC 224/2025) têm vigência a partir de **01/04/2026** na carga (as do P200, 25.210 a 25.250, valem desde 01/01/2026). A P400 21 diz “a partir de **01/01/2026**”. Em **T01/2026** (janeiro a março), a versão 2 cita linhas que **ainda não existem**.

**Proponho** manter a vigência **como a Receita publicou** (01/01/2026) e tratar, **na execução**, a referência a linha fora de vigência no período como **zero**, com um registro informativo no rastro do cálculo; assim, em T01/2026 a versão 2 dá a base sem adicional (e sem base negativa). **Não proponho uma terceira linha** (01/01 a 31/03/2026) porque a carga não deve inventar o que a planilha não publica; é o mesmo critério da vigência inicial de 2015 no documento 118. O contador confirma que T01/2026 da CSLL é de fato sem adicional (**Q135-2**).

### 5.2 A base da CSLL de 2025 pode ser negativa

A versão de 2025 da P400 21 **não tem o** `SE`: `SOMA(P400(6:17)) - SOMA(P400(18:20))` devolve valor negativo se as deduções (excedente de variação cambial, variações ativas, receitas financeiras de variação monetária e cooperativas) passarem do total. A P200 26 de 2025 zera o negativo. O que acontece depois está resolvido na própria planilha: a P500 linha 2 (CSLL apurada) começa com `SE (P500(1) < 0) ENTAO 0`, então imposto negativo não há.

**Proponho** guardar **como publicado**: o ERP calcula a versão 1 sem zerar e grava o valor negativo na linha (a entidade `Mov_Ecf_Apuracao_Linha_Valor` já aceita sinal), com **aviso** ao contador na geração da ECF de 2025 quando a base da CSLL for negativa. Zerar seria corrigir a Receita, e o arquivo de teste não cobre esse caso (**Q135-3**).

### 5.3 Aspas tipográficas na versão de 2025 da P200 26

A carga traz a P200 26 (e 22 outras fórmulas, de modo que são 23 em 11 abas) com **aspas tipográficas** (`”25.99”`) onde o resto da planilha usa aspas retas (`"25.99"`). Um leitor de fórmulas que só entende a aspa reta quebra nessa linha.

**Proponho** que o leitor do motor **aceite as duas aspas** (tipográficas e retas) e que a carga **mantenha o texto como publicado**, sem trocar caractere: seria uma segunda alteração à publicação da Receita, além da divisão (**Q135-4**). Vale para as 23 fórmulas, não só para a P200 26.

### 5.4 A versão de 2026 da P200 26 depende de cinco linhas com parêntese a mais

A versão 2 da P200 26 soma `SOMA(P200("25.210":"25.250"))`. As linhas **25.210 a 25.250** têm um `)` a mais na fórmula publicada: é a **pergunta 2 da consulta à Receita** (documento 98, seção 3.2), e a leitura adotada lá é que **o ERP não carrega a fórmula sozinho** e pede revisão do contador até a resposta. Consequência: **a base do IRPJ do presumido de 2026 só fica calculável depois dessa revisão**.

**Proponho** que, enquanto isso, o ERP **pare e avise** na P200 26 de 2026 (como na Q93-5b para as alíquotas 7 e 8 da CSLL), em vez de calcular a base **sem** o adicional, que seria um valor a menor sem o contador saber (**Q135-5**). As três linhas do adicional da CSLL (20.210 a 20.230, parênteses certos) **não têm** esse problema.

### 5.5 As duas versões de 2026 testam a base antes de somar o adicional

Nas duas versões de 2026 a condição do `SE` compara a base **sem** o adicional com zero (`SOMA(10:21) − deduções > 0`), e **só depois** soma o adicional dentro do `ENTAO`. Se a base sem adicional for zero ou negativa, o adicional **é descartado** (a segunda linha da tabela da seção 4). Pode ser intencional (o adicional só incide com base positiva) ou descuido; o texto da planilha não diz e a orientação da linha só fala “resultado aritmético”.

**Proponho** guardar como publicado e incluir o ponto na consulta à Receita como **pergunta 9**, com a leitura adotada “como publicado” (**Q135-6**). É um caso raro: base de presumido não costuma ficar abaixo das deduções.

## 6. O que muda no dicionário e na carga

| Item                                     | Efeito                                                                                                                                                           | Campos                   |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Carga de `Cad_Ecf_Tabela_Dinamica_Linha` | P200 26 e P400 21 passam de 1 para 2 linhas cada                                                                                                                 | 0 (4.486 → 4.488 linhas) |
| Motor                                    | Escolhe a versão pela data de início do período; referência a linha fora de vigência = 0, com registro (seção 5.1); leitor aceita aspas tipográficas (seção 5.3) | 0                        |
| Rastro do cálculo                        | Registra que a versão escolhida foi a 1 ou a 2                                                                                                                   | 0                        |

**Contagem:** inalterada, **932 entidades e 10.130 campos**.

## 7. Perguntas (respondidas em 28/10/2026, menos a Q135-6)

| Nº         | Pergunta                                                                                                                                                  | Sua resposta                 | Como li                                                                                                                                                                                    |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Q135-1** | Dividir a P200 26 e a P400 21 em duas linhas cada, como na Q93-1 (é a Q125-6)                                                                             | “aprovado”                   | Sim, como proposto: 01/01/2015 a 31/12/2025 e 01/01/2026 a 31/12/9999, texto da Receita sem os rótulos, mesmo `Codigo_Referencia`; carga de 4.486 para 4.488 linhas. **Q125-6 respondida** |
| **Q135-2** | P400 21 versão 2 começa em 01/01/2026; referência às linhas 20.210 a 20.230 (vigência 01/04/2026) vale zero em T01/2026, com registro; sem terceira linha | “Sim”                        | Como proposto                                                                                                                                                                              |
| **Q135-3** | Base da CSLL de 2025 como publicada (pode ser negativa, com aviso)                                                                                        | “Sim”                        | Como proposto                                                                                                                                                                              |
| **Q135-4** | Leitor aceita aspas tipográficas e retas; carga mantém o texto                                                                                            | “sim”                        | Como proposto                                                                                                                                                                              |
| **Q135-5** | Enquanto as linhas 25.210 a 25.250 do P200 estiverem com parêntese a mais, o ERP para e avisa na P200 26 de 2026                                          | “sim”                        | Como proposto                                                                                                                                                                              |
| **Q135-6** | Incluir na consulta à Receita uma pergunta 9 sobre o `SE` das versões de 2026                                                                             | “Detalhar a pergunta 9 aqui” | **Ainda não é um sim**: li como pedido para ver o texto antes de decidir. O texto proposto está na seção 8; o arquivo da consulta só é gerado depois da sua aprovação                      |

**Aberta neste documento:** só a Q135-6 (aprovar o texto da seção 8).

## 8. Pergunta 9 da consulta à Receita (texto proposto, Q135-6)

**Assunto sugerido:** Leiautes (tabelas dinâmicas) e LC 224/2025.

**Onde está:** planilha das tabelas dinâmicas (leiaute 12, versão de 24/09/2026), P200 linha 26 e P400 linha 21, na parte “a partir de 01/01/2026”.

**O que observamos.** Nas duas linhas, a versão de 2026 faz o teste do `SE` com a base **sem** o adicional da LC 224/2025 e só **depois** soma o adicional dentro do `ENTAO`:

| Linha   | Fórmula de 2026 (resumida)                                                                                                                                                                         |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P200 26 | `SE (SOMA(P200(10:21)) - (deduções) > 0) ENTAO (SOMA(P200(10:21)) - (deduções) + SOMA(P200("25.210":"25.250"))) SENAO 0 FIM_SE`, com as deduções P200(22), (23), (24), (25), (“25.01”) e (“25.02”) |
| P400 21 | `SE (SOMA(P400(6:17)) - SOMA(P400(18:20)) > 0) ENTAO (SOMA(P400(6:17)) + SOMA(P400("20.210":"20.230")) - SOMA(P400(18:20))) SENAO 0 FIM_SE`                                                        |

**Consequência:** se a base sem o adicional for **zero ou negativa**, o resultado é **0** e o adicional, mesmo positivo, **não é somado**. Exemplo da P200 26 (valores ilustrativos): `SOMA(P200(10:21))` = 10.000,00, deduções = 10.500,00 e `SOMA(P200("25.210":"25.250"))` = 800,00. Pela fórmula, o teste dá −500,00 e a base é **0**. Se o teste incluísse o adicional, a base seria **300,00**. O mesmo vale para a P400 21 com as linhas 20.210 a 20.230. A versão de 2025 da P200 26 também zera a base negativa, mas não tem adicional; a versão de 2025 da P400 21 nem tem o `SE`.

**Por que perguntamos:** pode ser intencional (o adicional só incide com base positiva) ou um descuido de posição do parêntese. O manual e as orientações das linhas dizem só “resultado aritmético dos valores informados”. É um caso **raro** (as deduções teriam de superar o lucro presumido), mas o ERP precisa saber qual das duas leituras o PVA aplica, porque a diferença é imposto a menor ou a maior.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), as versões “a partir de 01/01/2026” das linhas P200 26 (base de cálculo do imposto sobre o lucro presumido) e P400 21 (base de cálculo da CSLL) testam, no `SE`, a base sem o adicional da LC 224/2025 e somam o adicional só dentro do `ENTAO`. P200 26: `SE (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) > 0) ENTAO (SOMA(P200(10:21)) - (P200(22) + P200(23) + P200(24) + P200(25) + P200("25.01") + P200("25.02")) + SOMA(P200("25.210":"25.250"))) SENAO 0 FIM_SE`. P400 21: `SE (SOMA(P400(6:17)) - SOMA(P400(18:20)) > 0) ENTAO (SOMA(P400(6:17)) + SOMA(P400("20.210":"20.230")) - SOMA(P400(18:20))) SENAO 0 FIM_SE`. Com isso, se a base sem o adicional for zero ou negativa, o resultado é 0 e o adicional positivo não é somado (por exemplo, na P200 26: soma das linhas 10 a 21 = 10.000,00, deduções = 10.500,00 e adicional = 800,00 dão 0; se o teste incluísse o adicional, a base seria 300,00). Pergunto: (1) o teste do `SE` sem o adicional é intencional, de modo que o adicional só entra quando a base sem ele é positiva? (2) Se for intencional, qual o fundamento (artigo da LC 224/2025 ou da regulamentação)? Se não for, a planilha será corrigida e em qual versão? (3) Qual dessas leituras o PVA da ECF aplica hoje na validação da P200 26 e da P400 21?

**Resposta pedida:** se o teste é intencional, o fundamento, e como o PVA valida a linha; ou a previsão de correção da planilha, com a versão.

**Leitura adotada enquanto isso:** a fórmula **como publicada** (o adicional é descartado quando a base sem ele não é positiva), com aviso ao contador quando o caso ocorrer. Nada muda no dicionário: o motor executa o texto da versão vigente.

## 9. Limites do que li

- Li o **texto** das duas linhas (as duas versões), suas vizinhas (P200 10 a 26 e 25.100 a 25.250; P400 6 a 21 e 20.100 a 20.230; P500 1 e 2), os documentos 99, 118, 125, 126 e 131 e o dicionário na revisão 25.
- **Não executei a versão de 2026** de nenhuma das duas linhas: o arquivo que você enviou (documento 126) é de 2025. O **4º trimestre de 2025** prova a versão 1; **nenhum caso com base negativa** foi testado.
- A razão que dou para a lista de seis linhas na versão 2 da P200 26 (seção 3) é **leitura minha**; a planilha não a explica.
- **Não sei** se o PVA da Receita aceita uma base negativa na P400 21 de 2025 (seção 5.2) nem como ele trata a referência a uma linha fora de vigência (seção 5.1).
- As vigências das linhas 20.100 a 20.230 (01/04/2026) são as **da carga**, lidas da planilha; a data de 01/04/2026 para a CSLL é a que o documento 98 já registra como **a confirmar**.
- Nada foi validado pelo contador.

# Origem: documento 136

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Validação das fórmulas que não mudaram de 2025 para 2026, com o manual do leiaute 11 — Documento 136

> **Documento pedido por você (29/10/2026): “usar o manual de 2025 para validar as formulas que não mudaram de um ano para o outro”.** **Nada foi aplicado ao dicionário nem à carga.** O dicionário continua na **revisão 25** (932 entidades e 10.130 campos). O documento **não cria campo nem entidade**; as quatro perguntas (seção 8) e a pergunta 10 da consulta (seção 7) esperam a sua resposta.

*Fontes: manual de orientação do leiaute 11 da ECF (600 páginas, atualização de janeiro/2025, que você enviou), manual do leiaute 12 (622 páginas), planilha das tabelas dinâmicas do leiaute 12 de 24/09/2026 (a da carga) e os documentos 93, 118, 98, 126 e 135. As leituras são minhas e **não foram conferidas** com o contador nem com a Receita. **Não executei nenhuma fórmula.***

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **O manual de 2025 não traz o texto de nenhuma fórmula.** Ele manda ver a planilha das tabelas dinâmicas, que você não enviou (a do leiaute 11). Por isso o manual **não valida fórmula célula a célula**: valida **regras** (alíquotas, limites, percentuais, rateio, quais linhas somam quais) e **regras de validação** do PVA que citam linhas.
- **Separei 308 fórmulas “estáveis”** das 495 linhas de cálculo da carga: as que existem desde antes de 2026, têm uma só versão e não aparecem entre as mudanças do leiaute 12. As outras 187 são linhas criadas em 2026 (125), linhas divididas ou encerradas (31), as que são do bloco S ou citam linhas novas (24), as do quadro de mudanças (3) e quatro que ainda têm duas versões no texto ou não têm fórmula (4).
- **Resultado das 308:** **143 têm a regra confirmada por texto do manual 11**, com página; **74 são coerentes por estrutura** (conferi eu: o total soma as linhas certas, a linha copia a linha certa com a mesma descrição), sem texto do manual; **84 o manual não permite validar** (M300, M350, L210, V100, X360, Y681, N500, N650, contas do N600 e somas sem texto); e **7 têm divergência** (seção 5).
- **Achei 8 pontos que não estavam nos documentos** (seção 5): o ramo `SENÃO` das linhas N660 5 a 9 cita `N660(50..57)` em vez de `N600(50..57)`; a condição da N610 3 usa `N500(1)` e as outras 14 linhas de adicional usam `M300(175)+M300(349)`; a N670 21 tem o intervalo `"20:99"`; a **N660 12.01 é linha de cálculo sem fórmula** (e a N660 12 depende dela); a N670 12 é do tipo editável com fórmula; a N610 75.60 tem `N600(51.4Y00)`; a M350R 267 começa em `181.01` e a M300R 267 em `182`; e o **quadro de mudanças do manual 12 está incompleto** (não lista linhas novas do N600, do N610 e da M350C).
- **O manual de 2025 e o de 2026 têm três erros no mesmo exemplo do N610** (seção 6), que não mudam nenhuma fórmula, mas não devem ser usados para conferir número de linha.
- **O que falta para fechar:** a planilha do **leiaute 11**. Com ela a comparação com a de 2026 é direta e as 84 sem prova viram fato (Q136-1).

## 2. O que o manual de 2025 pode e não pode validar

**Não traz fórmula.** Procurei em todas as 600 páginas: no lugar das fórmulas há a frase “conforme tabela dinâmica do Sped” e a indicação do diretório do programa da ECF. As fórmulas moram só na planilha.

**Traz, e eu usei:** (a) o texto de cálculo dos registros (alíquotas, limites, percentuais, rateio e exemplos numéricos); (b) as regras de validação que citam linhas (por exemplo as do X280, que ligam o N610 e o P230); (c) o domínio do campo `IND_ALIQ_CSLL` (valores 1, 3 e 4, página 76).

**O que não consegue:** dizer se o texto de uma fórmula **mudou** de 2025 para 2026. O quadro de mudanças do manual 12 (Anexo II, páginas 620 a 622) é a única lista oficial, e **está incompleta**: não cita as linhas novas do N600 (51.100 a 52.200), do N610 (75.10 a 75.74) nem a M350C 137.03, que existem na planilha de 2026; e cita três fórmulas alteradas (N670 2, P500 2 e T181 6) cujo texto, na planilha de 24/09/2026, **ainda não tem ramo para as alíquotas 7 e 8** (já está na pergunta 3 da consulta). Conclusão: “não consta do quadro” não prova “não mudou”.

## 3. Como separei as fórmulas estáveis

Parti das **495 linhas de cálculo** da carga (4.486 linhas). Ficam **308** as que atendem a todos os critérios: vigência de 2015 a 9999, uma só versão do texto, fora do quadro de mudanças do manual 12, fora do bloco S (criado no leiaute 12) e **sem citar linha criada em 2026** (inclusive em intervalo `SOMA(x:y)`; por isso saíram as somas da M300 e da M350 que passam a incluir as linhas 8.1101, 6.1101, 183.1101 e a 137.03, a N610 76 e a N620 20.01). O critério por vigência é o mesmo da carga; **não é prova** de que o texto é igual ao de 2025.

| Por que ficou fora                                                                                              | Linhas  |
|-----------------------------------------------------------------------------------------------------------------|---------|
| Linha criada em 2026 (não existia no leiaute 11)                                                                | 125     |
| Linha dividida ou encerrada (as 13 divididas, a N620 18 e 26, N660 9.20 e outras)                               | 31      |
| Bloco S (criado no leiaute 12)                                                                                  | 13      |
| Cita linha criada em 2026 (somas da M300 e da M350, N610 76, N620 20.01)                                        | 11      |
| Quadro de mudanças do manual 12                                                                                 | 3       |
| Ainda com duas versões no texto (P200 26, P400 21 e S200 90, aguardando a divisão) e a N660 12.01 (sem fórmula) | 4       |
| **Total fora**                                                                                                  | **187** |

## 4. Resultado por registro

**T** = regra confirmada por texto do manual 11; **E** = coerente por estrutura (conferido por mim, sem texto); **S** = o manual não permite validar; **D** = divergência (seção 5).

| Registro                            | Estáveis | T       | E      | S      | D     |
|-------------------------------------|----------|---------|--------|--------|-------|
| N600                                | 34       | 18      | 0      | 16     | 0     |
| N610                                | 72       | 41      | 30     | 0      | 1     |
| N620                                | 4        | 2       | 0      | 2      | 0     |
| N630 A, B e C                       | 12       | 6       | 3      | 3      | 0     |
| N660                                | 9        | 1       | 0      | 3      | 5     |
| N670                                | 7        | 4       | 2      | 0      | 1     |
| P130                                | 19       | 19      | 0      | 0      | 0     |
| P200                                | 1        | 1       | 0      | 0      | 0     |
| P230                                | 36       | 35      | 1      | 0      | 0     |
| P300                                | 5        | 2       | 2      | 1      | 0     |
| P400                                | 11       | 1       | 10     | 0      | 0     |
| P500                                | 4        | 0       | 4      | 0      | 0     |
| T120, T150, T170 e T181             | 25       | 4       | 21     | 0      | 0     |
| U180 e U182                         | 5        | 2       | 1      | 2      | 0     |
| X390 e X400                         | 7        | 7       | 0      | 0      | 0     |
| M300 e M350 (A, B, C e R)           | 43       | 0       | 0      | 43     | 0     |
| L210, N500, N650, V100, X360 e Y681 | 14       | 0       | 0      | 14     | 0     |
| **Total**                           | **308**  | **143** | **74** | **84** | **7** |

## 5. O que o manual confirma, e as divergências

### 5.1 Confirmado por texto do manual 11 (143 fórmulas)

| Regra                                                                                                                                                                                                               | Onde está no manual 11                                         | Linhas que confirma                                                                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| IRPJ de 15%; adicional de 10% sobre o que passar de R\$ 20.000 por mês do período (e, na estimativa, sobre a base mensal acima de R\$ 20.000)                                                                       | p. 164 (I.6.1 e I.6.2); p. 313 (presumido); p. 351 (arbitrado) | N620 3 e 4; N630 A, B e C, linhas 3 e 4; P300 3 e 4; T150 7 e 8; U180 3 e 4; imposto de 15% e adicional do N610           |
| Percentuais do presumido: 1,6%, 8%, 16%, 32% e 38,4% (empresa simples de crédito)                                                                                                                                   | p. 307 e 308                                                   | P200 10; P130 (grupos de quatro linhas); P230                                                                             |
| Percentuais do arbitrado: 1,92%, 9,6%, 19,2%, 38,4% e 45%                                                                                                                                                           | p. 347                                                         | T120 12                                                                                                                   |
| Base da CSLL: 12%, 32% e 38,4% da receita bruta, no presumido e no arbitrado                                                                                                                                        | p. 298 (N660) e p. 315                                         | P400 6; T170 6                                                                                                            |
| `IND_ALIQ_CSLL`: 1 é 9%, 3 é 20%, 4 é 15% (o `SENÃO` de 15% bate com o 4)                                                                                                                                           | p. 76                                                          | N660 3; N670 8 a 11                                                                                                       |
| Rateio por proporção da receita líquida (N600/2 a N600/18) sobre o lucro da exploração; N600/50 a 66 são calculadas pela ECF                                                                                        | p. 277 e 278                                                   | N600 19 e 50 a 66 (o par N600(2+k) com N600(50+k) está certo nas 17 linhas)                                               |
| Regras de validação do X280: isenção N600/2 a 9 e reduções N600/10 a 17 (com P130 em grupos de quatro linhas); N610/45, 50, 55, 60, 65, 70 e 75 e P230/6, 11, 16, 21, 26, 31 e 36; reinvestimento N610/77 e P230/38 | p. 448                                                         | Linhas de redução e isenção do N610 e do P230 (percentuais 100%, 75%, 70%, 50%, 33,33%, 25% e 12,5% batem com os rótulos) |
| Adicional do N610: se o lucro real é menor que o da exploração, rateio pela receita líquida; se é igual ou maior, pelo lucro da exploração sobre o lucro real (M300/175 + M300/349)                                 | p. 282 e 283                                                   | N610 8, 13 a 73 (a 3 tem divergência, D2)                                                                                 |
| Agrupamentos do X390 (linhas 7 e 15 são “Outros”) e do X400 (2 a 5, 8 a 11, 14 a 21, 24 e 25)                                                                                                                       | p. 490 e 492                                                   | X390 8, 16 e 17; X400 6, 12, 22 e 26                                                                                      |

### 5.2 Coerência por estrutura (74 fórmulas, sem texto do manual)

As **29 fórmulas de cópia** (uma linha que só repete outra, como P400 7 = P200 11 e T170 7 = T120 13) têm **a mesma descrição** nas duas pontas. Também conferi o N610 inteiro: cada grupo de cinco linhas é lucro, imposto de 15%, adicional, subtotal (imposto mais adicional) e isenção ou redução, com `N600(50+k)` no lucro e `N600(2+k)` no adicional, nos 15 grupos; e o P230: os sete grupos usam `P130(9)`, 18, 27, 36, 45, 54 e 63 com os multiplicadores certos.

### 5.3 Divergências (7 das 308 e 3 fora delas; todas “leitura minha”)

| Nº  | Linha                 | O que vi                                                                                                                                                                                                                      | Leitura que adotei (a confirmar)                                                                                                                                  |
|-----|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D1  | **N660 5 a 9**        | O `SENÃO` final é `N660(50)`, `N660(54)`, `N660(55)`, `N660(56)` e `N660(57)`; os ramos de 9% e de 20% usam `N600(...)`. `N660(50)` não existe. É a mesma situação da N660 9.20 (encerrada em 31/03/2025, cita `N660(65.10)`) | O número da linha é do N600 (`N600(50)` etc.), pela simetria dos outros dois ramos                                                                                |
| D2  | **N610 3**            | A condição do adicional é `N500(1) < N600(48)`; nas outras 14 linhas de adicional (8, 13 … 73) é `M300(175) + M300(349) < N600(48)`. O manual (p. 282 e 283) diz “lucro real” e cita `M300/175 + M300/349`                    | Deixar como publicado e **avisar** quando `N500(1)` for diferente de `M300(175)+M300(349)` (compensação de prejuízo), que é quando as duas condições divergem     |
| D3  | **N670 21**           | `SOMA(N670(6:"20:99"))`: o intervalo traz `:` dentro das aspas; as outras somas usam `"17.99"` ou `"25.99"`                                                                                                                   | `"20.99"`                                                                                                                                                         |
| D4  | **N660 12.01**        | Linha de cálculo (“CSLL devida no mês antes de retenções e pagamentos”) **sem fórmula**. A N660 12 soma essa linha nos meses anteriores nos meses de balancete; a linha equivalente do IRPJ (N620 20.01) tem fórmula          | **Sem leitura:** o ERP para e avisa na N660 12 nos meses de balancete até a resposta. A simetria com a N620 20.01 seria leitura minha, e eu não escrevo a fórmula |
| D5  | **N670 12**           | Tipo “editável” com fórmula igual à das linhas 8 a 11 (isenção do lucro da exploração da SPE do CIO). As outras quatro são de cálculo                                                                                         | Tratar como as linhas 8 a 11 (cálculo alterável), com aviso                                                                                                       |
| D6  | **N610 75.60** (2026) | Condição `N600(51.4Y00)` e valor `N600(51.400)`; nas linhas 75.20 a 75.70 a condição repete o valor                                                                                                                           | `N600(51.400)`                                                                                                                                                    |
| D7  | **M350R 267**         | `SOMA(M350("181.01":"266.99"))`; a M300R 267 é `SOMA(M300(182:"266.01"))`. A linha 181.01 não existe no M350R (há 181 e 181.02)                                                                                               | Só observação: pode ser legítimo (a CSLL tem a 181.02). Não mexo                                                                                                  |

**Já conhecidos e que não repito na pergunta 10:** o `FIM_SE` da N660 3, os parênteses das linhas N600 24 e 36, P200 25210 a 25250 e P300 9, as alíquotas 7 e 8, a linha 16.001 da N630A 18, o `M(344)` e as aspas tipográficas (Q135-4, o leitor aceita). **A linha “5” da T181 6 e da U182 2** (20% e 25%) testa um valor que **não está no domínio de 2025** (1, 3 e 4): já está na pergunta 3 (3).

## 6. Erros do manual 11 (e do 12) no exemplo do N610

O exemplo das p. 282 e 283 do manual 11 (p. 288 e 289 no 12) **continua igual nos dois**. Conferi as contas:

| Trecho do manual                                                                                             | Problema                                                                                                                                                                    |
|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exemplo (b): `Adicional da Linha N610/63 = (R$ 200.000,00 + R$ 201.600,00)/(R$ 2.256.000,00) = R$ 17.872,34` | O resultado só fecha com **multiplicação**: 200.000 x 201.600 / 2.256.000 = 17.872,34. O `+` é erro de digitação. As outras contas (60.480,00, 30.240,00 e 8.936,17) fecham |
| Exemplo (a): `N600/11` rotulada “redução de 50%” e a linha `N610/58` “redução de 75%”                        | Na planilha, **N600/11 é a de 75%** e a de 50% é a N600/13; o adicional da redução de 75% é a **N610/48**, e a N610/58 é a de 50%                                           |
| Exemplo (b): `N600/04` “Isenção Sudam e Sudene” e `N610/63`                                                  | Na planilha, N600/3 é Sudam e Sudene (adicional na N610/8); a N600/4 é projeto de tecnologia digital; a N610/63 é o adicional da redução de 33,33%                          |

**Uso:** o exemplo vale para a **lógica** do rateio (que a fórmula segue), **não** para o número da linha. Os rótulos do exemplo vêm de uma numeração mais antiga.

## 7. Pergunta 10 da consulta à Receita (texto proposto, Q136-3)

**Assunto sugerido:** Leiautes (tabelas dinâmicas).

**Onde está:** planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), registros N660, N670 e N610.

**Texto para colar:**

> Prezados, na planilha das tabelas dinâmicas da ECF (leiaute 12, versão de 24/09/2026), conferindo as fórmulas com o manual de orientação (leiaute 11, atualização de janeiro/2025), encontramos: (1) **N660 linhas 5 a 9**: o ramo final do `SE` é `N660(50)`, `N660(54)`, `N660(55)`, `N660(56)` e `N660(57)`, enquanto os outros dois ramos usam `N600(50)` etc.; a linha N660(50) não existe. O correto é `N600(50)` etc.? (2) **N660 linha 12.01** (“CSLL Devida no Mês Antes de Retenções e Pagamentos”): tem tipo de cálculo e **nenhuma fórmula**, e a linha 12 soma essa linha nos meses anteriores. Qual é a fórmula? (3) **N670 linha 21**: `SOMA(N670(6:"20:99"))`; o intervalo é `"20.99"`? (4) **N670 linha 12**: tipo editável com fórmula igual à das linhas 8 a 11; o tipo correto é cálculo? (5) **N610 linha 3**: a condição do adicional é `N500(1) < N600(48)` e nas linhas 8, 13 a 73 é `M300(175) + M300(349) < N600(48)`; a diferença é intencional? (6) **N610 linha 75.60**: a condição traz `N600(51.4Y00)`; o correto é `N600(51.400)`? (7) **Manual (p. 282 e 283 do leiaute 11 e p. 288 e 289 do leiaute 12)**: no exemplo do adicional da linha N610/63 o sinal é de multiplicação, e não de soma; e os números de linha do exemplo (N600/11, N600/04, N610/58, N610/63) não correspondem à tabela atual. Podem corrigir o manual? As fórmulas serão corrigidas e em qual versão da planilha?

**Resposta pedida:** a fórmula correta de cada item (ou a previsão de correção).

**Por que importa:** o ERP lê a fórmula da planilha como parâmetro; sem a resposta, o motor para e avisa nas linhas N660 12, N670 12 e N670 21 e usa a leitura de menor risco nas demais.

## 8. Perguntas para você

| Nº         | Pergunta                                                                                                                                                                                                                                                            | Recomendação                                                                                                 |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **Q136-1** | Você consegue enviar a planilha do **leiaute 11** (`Tabelas_Dinamicas_ECF_Leiaute_11_AC2024_SIT_ESP_2025.xlsx`, do site do Sped)? Com ela comparo as 495 linhas de cálculo uma a uma com a de 2026 e as 84 sem prova viram fato. Não baixo arquivo sem o seu pedido | **Sim, mandar.** Sem ela, “estável” fica sendo só o critério da vigência                                     |
| **Q136-2** | Para o motor, adoto as leituras D1, D3, D5 e D6 (e para D2 deixo como publicado com aviso, e para D4 paro e aviso)?                                                                                                                                                 | **Sim.** Nenhuma altera a carga, que fica como publicada; as leituras valem enquanto a Receita não responder |
| **Q136-3** | Incluo o texto da seção 7 como **pergunta 10** da consulta (doc 98, seção 3.10) e gero o arquivo 10 para você enviar? Você manda; eu não envio nada                                                                                                                 | **Sim.** Pode ir junto com as perguntas 8 e 9                                                                |
| **Q136-4** | Os 84 “S” (M300, M350, L210, V100, X360, Y681, N500, N650 e contas do N600) ficam para o contador conferir, com o teste dos dois arquivos de ECF reais (doc 93, seção 9, que já cobriu 52 fórmulas da variante A de 2025)?                                          | **Sim.** Eu não consigo listar quais das 84 o teste já cobriu, porque não tenho a lista das 52               |

## 9. Limites do que li

- O manual de 2025 não traz fórmulas: **143 confirmações são de regra, não de texto de fórmula**.
- As 308 “estáveis” vêm do critério da vigência e do quadro do manual 12, que **está incompleto**; só a planilha do leiaute 11 fecha isso.
- Não executei nenhuma fórmula e não conferi as contas do plano referencial (L300) do N600, que o manual 11 não traz.
- O decreto 13.075/2026 que você mandou o link **não foi lido** (o Planalto bloqueou a minha requisição); não entrou aqui.
- Entra na revisão 26 só o que for decidido; hoje nada deste documento muda o dicionário.

# Origem: documento 139

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Comparação das fórmulas da carga de 2026 com a planilha do leiaute 11 — Documento 139

> **Documento pedido pela Q136-1, que você respondeu enviando a planilha das tabelas dinâmicas do leiaute 11** (`Tabelas_Dinamicas_ECF_Leiaute_11_09_11_2025_AC_2024_SIT_ESP_2025.xlsx`, 09/11/2025, anocalendário 2024). **Nada foi aplicado ao dicionário nem à carga.** O dicionário continua na **revisão 25** (932 entidades e 10.130 campos). O documento **não cria campo nem entidade**. A Q136-4 muda de forma (seção 5) e a Q136-2 e a pergunta 10 da consulta à Receita precisam de ajuste (seção 4).

*Fontes: a planilha do leiaute 11 (73 abas, 372 linhas com fórmula), a carga* `Cad_Ecf_Tabela_Dinamica_Linha.csv` *da revisão 25 (leiaute 12, planilha de 24/09/2026), os documentos 135 e 136. Comparei o **texto** das fórmulas, sem espaços e sem diferença de aspas. Igualdade de texto prova que a fórmula **não mudou**; **não prova** que a regra esteja certa. Não executei nenhuma fórmula.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A planilha do leiaute 11 traz 372 fórmulas.** A carga de 2026 tem **513** linhas com fórmula (contando cada linha uma vez, mesmo com duas versões de vigência). Das 372 da planilha, **364 são iguais** a alguma versão da carga que vale em 2025, **8 diferem** e **nenhuma está na planilha e falta na carga**.
- **Das 308 fórmulas “estáveis” do documento 136, 306 são idênticas às de 2025 e 2 diferem** (M350A 171 e N670 21). As 84 que o manual de 2025 não permitia validar **entram na conta**: nenhuma delas mudou.
- **As 141 fórmulas só da carga** são 125 de linhas criadas em 2026, 15 do bloco S (a planilha do leiaute 11 não tem tabelas S) e a P200 24, que era editável até 2025 e vira cálculo em 2026.
- **Das sete divergências do documento 136, cinco já estavam na planilha de 2025.** N660 5 a 9, N610 3, N670 12 e M350R 267 **são iguais às de 2025**, então não são erros novos de 2026: são herança. A N660 12.01 também já existia sem fórmula (tipo “cálculo não alterável”, sem texto) desde 2015. Só duas são de 2026: **N670 21** (mudou) e **N610 75.60** (linha criada em 2026).

## 2. Resultado da comparação

| Grupo                                             | Linhas  | O que significa                          |
|---------------------------------------------------|---------|------------------------------------------|
| Fórmulas da planilha do leiaute 11                | 372     | Base da conferência                      |
| Iguais a alguma versão da carga que vale em 2025  | 364     | Não mudaram                              |
| Diferentes                                        | 8       | Seção 3                                  |
| Na planilha de 2025 e sem correspondente na carga | 0       | Nada se perdeu                           |
| Só na carga de 2026 (linhas criadas em 2026)      | 125     | Sem prova possível pela planilha de 2025 |
| Só na carga, do bloco S                           | 15      | O bloco S nasce no leiaute 12            |
| Só na carga, P200 24                              | 1       | Editável até 2025; fórmula nova em 2026  |
| **Total da carga com fórmula**                    | **513** | 364 + 8 + 141                            |

## 3. As oito diferenças

| Linha         | Em 2025 (planilha do leiaute 11)           | Na carga                                                                                                                                            | Leitura                                                                                                                                                                                                                                                     |
|---------------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **M350A 171** | `M350(169) - M350(170) + M(344)`           | `M350(169) - M350(170) + M350(344)`                                                                                                                 | A Receita **corrigiu** a falta do número da tabela. A irmã **M350R 345 continua com** `M(170)` nas duas planilhas, o que reforça a leitura por simetria da Q122-1 (`M350(170)`), mas **não é prova**                                                        |
| **N670 21**   | `N670(4) - SOMA(N670(6:20))`               | `N670(4) - SOMA(N670(6:"20:99"))`                                                                                                                   | Em 2025 era `6:20`; em 2026 virou `"20:99"`, com dois-pontos no lugar do ponto. As faixas parecidas da planilha usam `"16.99"` e `"17.99"`: o `"20:99"` parece **erro de digitação de** `"20.99"`. A comparação com 2025 reforça a leitura, mas não a prova |
| **N610 76**   | soma até `N610(75.14)`                     | soma também `75.24`, `75.34` e `75.44`                                                                                                              | **Esperado**: as linhas 75.2x a 75.7x foram criadas em 2026                                                                                                                                                                                                 |
| **N620 18**   | `SE ... SENAO N610(76)` sem teste de sinal | com o teste `>= 0` na versão até 31/12/2025; versão 2026 soma as linhas 7, 9, 11 a 17                                                               | A fórmula “até 31/12/2025” da planilha de 2026 **não é a mesma** da planilha de 2025 (anocalendário 2024)                                                                                                                                                   |
| **N620 19**   | idem, sem `N620(18)` e sem teste de sinal  | com `N620(18)` e teste `>= 0`                                                                                                                       | Mesmo caso                                                                                                                                                                                                                                                  |
| **N630A 18**  | `SOMA(N630(6:"16.99"))` e teste `> 0`      | `SOMA(N630(6:17))` e teste `>= 0` na versão até 2025                                                                                                | Mesmo caso; troca `"16.99"` por `17`                                                                                                                                                                                                                        |
| **P200 26**   | só a versão sem a lista de linhas          | as duas versões em **uma só linha** (até 31/12/2025 e a partir de 01/01/2026); a divisão em duas linhas foi aprovada (D-N401) e entra na revisão 26 | A versão **até 2025 é igual à de 2025**: confirma o documento 135                                                                                                                                                                                           |
| **P400 21**   | `SOMA(P400(6:17)) - SOMA(P400(18:20))`     | as duas versões em uma só linha; a de 2026 soma `P400("20.210":"20.230")` e testa o sinal                                                           | Idem: a versão até 2025 é igual                                                                                                                                                                                                                             |

**Sobre N620 18, N620 19 e N630A 18.** A versão “até 31/12/2025” da carga muda em relação à planilha de 2025. Como o leiaute 12 atende o anocalendário 2025, a leitura mais simples é uma **mudança de regra do anocalendário 2024 para o 2025**, que a Receita registrou na planilha de 2026 sob a vigência “até 2025”. Isso é leitura minha, sem prova. **Consequência:** o ERP precisa de **uma versão por anocalendário** (o dicionário já tem), e quem emitir ECF de 2024 usa a regra da planilha de 2025.

## 4. O que muda nas divergências do documento 136

| Divergência                                                  | O que o documento 136 disse      | Com a planilha de 2025                                         |
|--------------------------------------------------------------|----------------------------------|----------------------------------------------------------------|
| D1: N660 5 a 9 com `N660(50..57)` no lugar de `N600(50..57)` | Erro possível de 2026            | **Igual em 2025**: publicado assim há pelo menos dois anos     |
| D2: N610 3 com `N500(1)` na condição                         | Divergência das outras 14 linhas | **Igual em 2025**                                              |
| D3: N670 21 com `"20:99"`                                    | Erro de digitação                | **Mudou em 2026** (era `6:20`); a leitura `"20.99"` ganha peso |
| D4: N660 12.01 de cálculo sem fórmula                        | Sem fórmula                      | **Já era assim em 2025** (existe desde 2015)                   |
| D5: N670 12 editável com fórmula                             | Estranho                         | **Igual em 2025**                                              |
| D6: N610 75.60 com `N600(51.4Y00)`                           | Erro de digitação                | **Linha criada em 2026**: sem como comparar                    |
| D7: M350R 267 começando em `181.01`                          | Conferir                         | **Igual em 2025**                                              |

**Efeito na pergunta 10 da consulta à Receita (documento 136, seção 7).** O texto propunha perguntar sobre as sete divergências como se fossem de 2026. Pela planilha, **cinco são de 2025 ou antes** (D1, D2, D4, D5, D7), uma mudou em 2026 (D3) e uma é linha nova (D6). A pergunta deve **dizer isso** e perguntar, para as de 2025, se a fórmula publicada vale mesmo ou é erro da planilha repetido. **Não regravei a pergunta 10 nem gerei o arquivo 10**: espero a sua resposta à Q139-1.

## 5. O que muda na Q136-4

A Q136-4 dizia que as **84 fórmulas “sem prova no manual”** ficavam para o contador. Agora: **as 84 são idênticas às de 2025**. O que o contador ainda precisa conferir é menor:

## 1. As **141 fórmulas só de 2026** (125 de linhas novas, 15 do bloco S e a P200 24), que não têm correspondente em 2025. 2. As **cinco diferenças reais** (M350A 171, N670 21, N620 18 e 19 e N630A 18). A N610 76 é esperada (linhas novas) e a P200 26 e a P400 21 já estão no documento 135. 3. As fórmulas que são **iguais mas erradas** (D1, D2, D4, D5 e D7), se a Receita disser que são erro.

## 6. Perguntas

| Id         | Pergunta                                                                                                                                                                                                             | Recomendação                            |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **Q139-1** | Reescrevo a **pergunta 10** da consulta à Receita (documento 98, seção 3.10) com as divergências na forma da seção 4 (cinco herdadas de 2025, uma mudada em 2026, uma linha nova) e gero o arquivo 10? O envio é seu | Sim; a Q136-3 fica substituída por esta |
| **Q139-2** | Das divergências herdadas (D1, D2, D4, D5, D7), o motor segue a **fórmula como publicada** e avisa o contador, como na Q136-2?                                                                                       | Sim, como publicada, com aviso          |
| **Q139-3** | Na N670 21, o motor lê `"20.99"` (e não `"20:99"`) e avisa? É a leitura D3 do documento 136, agora com apoio da planilha de 2025                                                                                     | Sim, com aviso                          |
| **Q139-4** | A **versão “até 31/12/2025”** das N620 18 e 19 e da N630A 18 diverge da planilha de 2025: o ERP guarda uma versão por anocalendário e o contador confere qual vale para o ano de 2024?                               | Sim                                     |
| **Q139-5** | Posso transformar a **Q136-4 nas três listas da seção 5** (141 só de 2026, cinco diferenças e as iguais-mas-erradas) para o contador?                                                                                | Sim                                     |

## 7. Limites

- Comparei **texto de fórmula**; não conferi descrição, tipo da linha, formato ou orientação (só as fórmulas que a planilha de 2025 traz).
- A planilha de 2025 é a do **leiaute 11, anocalendário 2024**; o manual de 2025 não traz fórmulas, então igualdade com ela é a **melhor prova de estabilidade** que existe, e não de correção.
- A leitura de “mudança do anocalendário 2024 para o 2025” (seção 3) e a de `"20.99"` são minhas.

# Origem: documento 180

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Detalhamento da Q140-5 e da Q140-6: Bônus de Adimplência da CSLL — Documento 180

*Abre as duas perguntas que ficaram pendentes do documento 140 (LC 225/2026, art. 41) em perguntas menores, cada uma com opções, o efeito no dicionário e uma recomendação. **Nada foi aplicado ao dicionário.** A Q140-5 é do mecanismo (quais recolhimentos, como o desconto chega ao pagamento). A Q140-6 é da contabilidade e da ECF, e a resposta final é do contador; deixo a leitura que recomendo para você levar a ele.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **As duas perguntas não travam nada.** O primeiro bônus só pode existir a partir de abril de 2027 (arts. 40 a 47 em vigor desde 09/04/2026, mais 12 meses de selo; é conta minha do documento 140). Até lá o ERP calcula o bônus, **provisório e sem lançamento contábil automático**, e nada se perde se a resposta demorar.
- **Q140-5** vira cinco perguntas (Q140-5a a Q140-5e). A mais pesada é a **5d**: se o desconto vale para as estimativas mensais, o valor que a estimativa abate no ajuste anual é o valor **extinto** ou o **pago**? Dependendo da resposta, o benefício das estimativas some no ajuste (exemplo na seção 4).
- **Q140-6** vira cinco perguntas (Q140-6a a Q140-6e). A mais pesada é a **6a**: a conta onde o bônus entra. A escolha define se o lucro real precisa de **exclusão na Parte A do e-LALUR** (e na EFD-Contribuições) ou se **nada precisa**, porque o bônus fica abaixo da linha do lucro antes do IRPJ e da CSLL.
- **Minha recomendação em uma frase:** manter o que já está (calcular em toda linha de CSLL paga à vista, provisório, sem lançamento automático), acrescentar **1 campo** ao parâmetro para a regra "quais recolhimentos" deixar de ficar escondida no código, e levar ao contador a leitura de **redução da despesa de CSLL**.
- **O que vai para a Receita:** as perguntas 5a a 5e, mais uma pergunta sobre linha da ECF (6e), estão no texto da **pergunta 26 do documento 179**, que atualizei junto com este documento.

## 2. O que o dicionário já tem sobre o bônus

| Peça | O que está desenhado | Onde |
|---|---|---|
| `Cad_Parametro_Bonus_Adimplencia` | 16 campos, com vigência: 1% inicial, 12 meses mínimos de selo, 1 ponto por período de 12 meses, teto de 3%, limites anuais de R$ 250 mil, R$ 500 mil e R$ 1 milhão, não vale no Simples Nacional. Provisório até o contador validar. **Não tem campo** que diga **quais recolhimentos** valem. | Documento 10, seção 43.4 (revisão 29) |
| `Mov_Bonus_Adimplencia_Csll` | 18 campos. Liga-se à **linha de CSLL** da apuração (`ID_Apuracao_Item`) e ao selo. Calcula percentual, bônus teórico, limite e valor concedido; `Pago_A_Vista_Ate_Vencimento` vem da baixa do título; `Situacao` {calculado, confirmado, perdido}. **Não tem campo** de conta contábil nem de lançamento. | Documento 10, seção 43.4 |
| Linha de CSLL da apuração | `Mov_Apuracao_Irpj_Csll_Item` tem uma linha por tributo; a apuração (`Mov_Apuracao_Irpj_Csll`) pode ser trimestral, **estimativa mensal** ou anual. `Valor_Deducoes` inclui "estimativas já pagas". | Documento 10, apuração de IRPJ e CSLL |
| Provisão contábil | O lançamento da provisão do IRPJ e da CSLL usa o **valor da apuração** (soma das linhas já arredondadas), para a contabilidade e a ECF não divergirem (D-N373). | Documento 10 |
| DARF | O DARF da DCTFWeb entra por `Mov_Dctfweb_Darf` (número, vencimento, valor); se um DARF pago precisa de ajuste, o SISTAD gera outro no mesmo valor. A Tesouraria paga o DARF e a baixa fecha os títulos ligados a ele. | Documento 10, seção 22 |
| Desconto na baixa | `Mov_Baixa_Titulo.Valor_Desconto` já registra "desconto obtido" na baixa de um título a pagar, sem mexer no valor do título; o contador confirma a conta. `Cad_Tipo_Baixa` é cadastro: um tipo novo cabe sem campo novo. | Documento 8 |
| O que a lei diz (leitura do documento 140) | Art. 41: bônus **só para Confia e Sintonia**, **1% de desconto no pagamento à vista** da CSLL até o vencimento, depois de 12 meses de selo, mais 1 ponto por período de 12 meses até 3%; teto por ano do benefício; a parte não aproveitada não passa para outro período (§ 4º); **não entra na base de tributo algum** (§ 5º); não vale no Simples Nacional (§ 6º). | Documento 140, seção 5 |

**Limite desta leitura:** o texto da LC 225 **não está no meu ambiente agora**; trabalho com a leitura do documento 140 (feita sobre o texto colado) e não reli o artigo para este documento. Também não li o ato da Receita que regulamenta o bônus, se já existir.

## 3. Q140-5: o mecanismo do desconto

### Q140-5a. Quais recolhimentos de CSLL dão direito ao bônus?

A lei diz "desconto no pagamento à vista" da CSLL. Em uma empresa no lucro real anual, a CSLL é recolhida em **estimativas mensais** e no **ajuste anual**; no lucro real trimestral e no presumido, em **cada trimestre**.

| Opção | O que significa | Efeito no dicionário |
|---|---|---|
| **A. Todo recolhimento pago à vista (recomendo)** | Estimativa mensal, trimestre e ajuste anual dão bônus, cada um sobre o seu `Valor_A_Pagar`. | Como está hoje; **1 campo novo** no parâmetro (booleano `Vale_Estimativa_Mensal`) para a regra deixar de ficar escondida no código. Se você preferir não criar o campo, fica como regra de texto. |
| B. Só o recolhimento final | Trimestre e ajuste anual; a estimativa mensal não dá bônus. | O mesmo campo, com valor falso; ou regra de texto. |
| C. Esperar a regra da Receita | O ERP não calcula nada; o bônus fica só como lançamento manual do contador. | Nenhum campo; a rotina de cálculo (seção 5.7 do documento 140) sai da carga. |

**Por que recomendo A:** a lei não limita o desconto à apuração final, e o ERP já tem uma linha de CSLL por apuração. Como a regra "quais recolhimentos" é uma **suposição**, ela deve ser **dado com vigência** (regra do projeto: sem padrão escondido). O custo é 1 campo; se a Receita responder B, basta uma versão nova do parâmetro.

### Q140-5b. O que é "à vista"?

No lucro real trimestral e no presumido, a CSLL do trimestre pode ser paga em **cota única** ou em até **três quotas** mensais (leitura minha da Lei 9.430/1996, art. 5º; **não está nos documentos do projeto e não conferi o texto**). Não sei se a **primeira quota** ou a **cota única** conta como "à vista", nem se o pagamento **depois do vencimento** perde o bônus inteiro (hoje o ERP faz isso: `Valor_Bonus_Concedido` zero e situação `perdido`).

| Opção | O que significa |
|---|---|
| **A. Só a cota única, até o vencimento (recomendo)** | O pagamento em quotas não dá bônus; o ERP avisa quando o título vem de quota. |
| B. Cota única e primeira quota | O bônus vale sobre a quota paga no vencimento. |
| C. Qualquer pagamento integral até o vencimento | Pagar as três quotas de uma vez antes do primeiro vencimento também conta. |

**Efeito no dicionário:** nenhum campo. É regra de texto sobre `Pago_A_Vista_Ate_Vencimento`, que já vem da baixa do título. **Por que recomendo A:** é a leitura mais próxima da letra "à vista" e a mais conservadora (o ERP não promete desconto que a Receita pode negar); o aviso em quota deixa o contador decidir.

### Q140-5c. Como o desconto chega ao pagamento?

A lei só diz "desconto no pagamento à vista". Há três caminhos possíveis, e o ERP depende de qual é o real:

| Opção | O que significa | Como o ERP trata |
|---|---|---|
| **A. DARF com valor menor (recomendo como hipótese)** | O DARF (ou o débito na DCTFWeb) já sai com o desconto. | O título a pagar nasce do débito pelo valor do DARF; o ERP compara o valor do DARF com o `Valor_A_Pagar` da linha e marca a diferença como bônus. A baixa fica com valor pago menor e `Valor_Desconto` com a diferença. |
| B. Pagamento do valor cheio e crédito depois | O contribuinte paga o valor integral e recebe um crédito. | O bônus fica `calculado` até o crédito aparecer; entra o fluxo do PER/DCOMP, que o ERP já tem. |
| C. Outro (por exemplo, abatimento na DCTFWeb sem mudar o DARF) | A Receita define o mecanismo. | Sem desenho até haver ato. |

**Efeito no dicionário:** nenhum campo novo. Na opção A, convém **um tipo de baixa novo** em `Cad_Tipo_Baixa` ("bônus de adimplência"; não movimenta dinheiro além do pago) se o contador quiser separá-lo do desconto comum; é carga, não campo. **Por que A é só hipótese:** não achei o mecanismo em nenhum documento do projeto. Vale a pergunta à Receita (pergunta 26 do documento 179).

### Q140-5d. Valor extinto e o efeito nas estimativas do ajuste anual

Se a estimativa mensal dá bônus (opção A da 5a), o ajuste anual abate **"estimativas já pagas"** (`Valor_Deducoes`). A dúvida: abate o valor que **extinguiu o débito** (o integral, com o bônus) ou o **que saiu do caixa** (o integral menos o bônus)?

| Opção | O que significa | Efeito |
|---|---|---|
| **A. Valor extinto, o integral (recomendo)** | O débito foi quitado pelo valor integral; o bônus é um desconto concedido pela União. | O benefício das estimativas fica de fato com a empresa. |
| B. Valor pago | O ajuste anual abate só o que saiu do caixa. | O bônus das estimativas é devolvido no ajuste anual; o benefício real fica só no ajuste. |

**Efeito no dicionário:** nenhum campo; é regra de texto sobre como `Valor_Deducoes` soma as estimativas (hoje a regra não distingue). O exemplo da seção 4 mostra a diferença em reais. **Por que recomendo A:** é a leitura em que o bônus da estimativa tem efeito prático; se for B, o ERP deve **avisar** que o bônus das estimativas é devolvido no ajuste (para o contador não projetar um ganho que não existe). **Pergunta à Receita.**

### Q140-5e. Data de referência e consumo do limite anual

Dois pontos de data, com a mesma causa: a lei fala em desconto "no pagamento", mas o documento 140 conta os 12 meses de selo e o percentual até o **vencimento** (`Meses_Selo_Mantido`). Como o pagamento à vista é feito até o vencimento, a diferença só aparece na virada dos 12 ou 24 meses. E, com vários recolhimentos no mesmo ano do benefício, a **ordem** em que eles consomem o limite (R$ 250 mil no primeiro ano, por exemplo) muda o valor de cada um.

| Ponto | Opção A (recomendo) | Opção B |
|---|---|---|
| **Data para contar os meses de selo** | Vencimento do tributo (como está). | Data do pagamento. |
| **Ordem de consumo do limite** | Data do pagamento, e a mais antiga consome primeiro. | Data do vencimento. |

**Efeito no dicionário:** nenhum campo. `Meses_Selo_Mantido` e `Valor_Bonus_Ja_Concedido_No_Ano` já existem; só muda a regra que os preenche. **Por que recomendo:** o vencimento é a data que o ERP conhece antes do pagamento (permite mostrar o bônus previsto no título); a ordem de pagamento é a que a lei descreve ("desconto no pagamento"). Se a Receita responder outra coisa, ajusto a regra e o texto da descrição, sem mudar campos. **Pergunta à Receita, de baixa prioridade.**

## 4. Exemplos numéricos

**Exemplo 1: bônus de um trimestre (lucro real trimestral).** Selo desde 01/06/2026; vencimento em 30/06/2028 (25 meses de selo: 2%). CSLL a pagar R$ 500.000,00. Bônus teórico: R$ 10.000,00 (dentro do limite do ano 2, R$ 500 mil). A empresa paga R$ 490.000,00 à vista e o débito de R$ 500.000,00 é extinto (opção A da 5d).

**Exemplo 2: estimativas mensais e ajuste anual (a diferença da Q140-5d).** Empresa com selo há mais de 12 e menos de 24 meses (1%). Doze estimativas de CSLL de R$ 100.000,00 cada, todas pagas à vista (bônus de R$ 1.000,00, pagas R$ 99.000,00): R$ 1.200.000,00 de CSLL das estimativas, R$ 1.188.000,00 de caixa. CSLL anual apurada: R$ 1.500.000,00.

| | Leitura A (abate o valor extinto) | Leitura B (abate o valor pago) |
|---|---|---|
| Estimativas abatidas no ajuste | R$ 1.200.000,00 | R$ 1.188.000,00 |
| CSLL a pagar no ajuste | R$ 300.000,00 | R$ 312.000,00 |
| Bônus no ajuste (1%) | R$ 3.000,00 | R$ 3.120,00 |
| Caixa no ajuste | R$ 297.000,00 | R$ 308.880,00 |
| **Caixa total do ano** | **R$ 1.485.000,00** | **R$ 1.496.880,00** |
| **Bônus efetivo no ano** | **R$ 15.000,00 (1% de R$ 1,5 milhão)** | **R$ 3.120,00 (só o do ajuste)** |

Na leitura B os R$ 12.000,00 de bônus das estimativas voltam no ajuste. (Os números são de exemplo; o percentual e os limites vêm do parâmetro.)

## 5. Q140-6: tratamento contábil e na ECF

**Aviso:** esta é uma pergunta de **contabilidade**; a resposta é do contador. As leituras abaixo são minhas, para você levar a ele com argumentos. O ERP, até a resposta, **não faz lançamento contábil do bônus**.

**Ponto de partida (art. 41, § 5º):** o bônus **não entra na base de tributo algum**. Isso inclui IRPJ e CSLL (lucro real, presumido e arbitrado) e, pela letra, também PIS e Cofins.

### Q140-6a. Em que conta o bônus entra?

No pagamento com bônus, o lançamento é: **débito** na CSLL a pagar (valor integral), **crédito** no banco (valor pago) e **crédito** na conta do bônus (a diferença).

| Opção | Conta do crédito | Efeito na DRE |
|---|---|---|
| **A. Redução da despesa de CSLL (recomendo levar ao contador)** | A mesma conta da despesa (ou provisão) da CSLL. | O bônus reduz a despesa com a CSLL, **abaixo** do resultado antes do IRPJ e da CSLL. |
| B. Outras receitas operacionais | Uma conta de receita. | Entra **acima** do resultado antes do IRPJ e da CSLL. |
| C. Conta própria (por exemplo, "bônus de adimplência fiscal"), de resultado | Uma conta nova, no resultado. | Depende de onde o contador a posicionar (acima ou abaixo do resultado antes dos tributos sobre o lucro). |

**Por que levo A:** (1) o bônus é um desconto sobre a própria CSLL, e a provisão da CSLL já está na despesa de tributos sobre o lucro; (2) em A ele fica **abaixo** da linha em que a ECF do lucro real começa (leitura minha: o lucro líquido antes do IRPJ e da CSLL), logo **não exige exclusão** na Parte A; (3) não toca a receita da EFD-Contribuições, e o § 5º é cumprido sem ajuste. As opções B e C **exigem** os ajustes da 6b e da 6c. Se o contador preferir B ou C por transparência, o ERP aceita (a conta é dado), mas então os ajustes passam a ser obrigatórios.

### Q140-6b. Lucro real: exclusão na Parte A do e-LALUR e do e-LACS

| Se a conta for | Parte A do e-LALUR (IRPJ) e e-LACS (CSLL) |
|---|---|
| A (redução da despesa de CSLL) | Nada: o bônus não está no lucro antes dos tributos sobre o lucro. |
| B ou C (acima da linha) | **Exclusão** do valor do bônus no e-LALUR **e** no e-LACS, no período em que o bônus foi reconhecido, em linha própria de exclusão (a tabela dinâmica do M300 e a do M350). Não conferi a planilha: ela não está no meu ambiente. |

**Efeito no dicionário:** `Mov_Lalur_Lancamento_Parte_A` já aceita exclusão com sinal; ficaria só a regra "o ERP **sugere** a exclusão quando a conta do bônus está acima da linha". Sem campo novo.

### Q140-6c. Lucro presumido, arbitrado e PIS/Cofins

No **lucro presumido** e no **arbitrado** não há e-LALUR: a base é a receita bruta com o percentual de presunção. O bônus **não é receita** do período (§ 5º, "não entra na base"); logo, quando for lançado como receita (B ou C), ele precisa ficar **fora da receita bruta** da apuração. Na **EFD-Contribuições** vale o mesmo, para a receita não entrar na base de PIS e Cofins (o § 5º diz "tributo algum"; a letra é do documento 140).

**Efeito no dicionário:** na opção A, nenhum. Em B e C, o contador teria de cadastrar a conta do bônus como **fora da receita bruta**; o dicionário já tem esse tipo de marca nas contas de receita? Não verifiquei neste documento; entra como ponto de conferência se você escolher B ou C.

### Q140-6d. Quando reconhecer

| Opção | O que significa |
|---|---|
| **A. No pagamento, depois da aprovação do bônus (recomendo)** | O lançamento acontece quando o bônus passa de `calculado` a `confirmado` (o contador aprova, e o título foi pago à vista). |
| B. Na provisão | Reconhecer o bônus esperado quando a CSLL é provisionada. |

**Por que recomendo A:** o bônus só existe se o pagamento for à vista no prazo (art. 41, I); reconhecer antes é antecipar um ganho que a empresa ainda pode perder. Isso é coerente com a decisão D-N373 (a provisão usa o valor da apuração, **sem** o bônus).

### Q140-6e. O que o ERP faz hoje, e o que a ECF pede

| Ponto | Opção A (recomendo) | Opção B | Opção C |
|---|---|---|---|
| **Lançamento contábil** | Nenhum automático; o contador lança à mão (como está). | O ERP **sugere** o lançamento (débito na CSLL a pagar, crédito no banco e na conta do bônus) e o contador confirma. | O ERP lança sozinho. |
| **Campos novos** | Nenhum até o contador responder a 6a. | 2 campos opcionais em `Mov_Bonus_Adimplencia_Csll`: `ID_Conta_Contabil_Bonus` e `ID_Lancamento`. | Os mesmos 2, mais uma regra no motor. |
| **Linha da ECF** | Não sei se o leiaute 12 tem linha para o bônus; **pergunta à Receita** (pergunta 26 do documento 179). | — | — |

**Por que recomendo A:** o primeiro bônus só vem em abril de 2027, a conta depende da resposta do contador (6a), e o projeto já decidiu que o ERP só registra (D-N284). Os 2 campos da opção B custam pouco depois. O texto da pergunta 26 pergunta à Receita se a ECF tem linha própria; se tiver, a regra "o ERP mapeia o bônus" entra com a resposta.

## 6. Quadro-resumo e recomendações

| Nº | Pergunta | Recomendo | Muda o dicionário? | Quem responde |
|---|---|---|---|---|
| **Q140-5a** | Quais recolhimentos dão bônus | A: todo recolhimento pago à vista | +1 campo no parâmetro (ou regra de texto) | Você, depois a Receita |
| **Q140-5b** | O que é "à vista" | A: só a cota única, até o vencimento | Não (regra de texto) | Receita |
| **Q140-5c** | Como o desconto chega ao pagamento | A como hipótese: DARF com valor menor | Não (um tipo de baixa, se quiser) | Receita |
| **Q140-5d** | Valor das estimativas no ajuste anual | A: o valor extinto, o integral | Não (regra de texto) | Receita |
| **Q140-5e** | Data de referência e ordem do limite | A: vencimento para os meses; pagamento para a ordem | Não | Receita (baixa prioridade) |
| **Q140-6a** | Conta do bônus | A: redução da despesa de CSLL | Não | **Contador** |
| **Q140-6b** | Exclusão na Parte A | Nada, se a conta for A | Não | Contador |
| **Q140-6c** | Presumido, arbitrado e PIS/Cofins | Nada, se a conta for A | Não | Contador |
| **Q140-6d** | Quando reconhecer | A: no pagamento, depois da aprovação | Não | Contador |
| **Q140-6e** | Lançamento do ERP e linha da ECF | A: nenhum até o contador responder; perguntar à Receita sobre a linha | Não (2 campos, se for B) | Você e o contador |

**Se você responder "seguir as recomendações":** entra na próxima consolidação **1 campo** em `Cad_Parametro_Bonus_Adimplencia` (`Vale_Estimativa_Mensal`, booleano, valor inicial verdadeiro e `Situacao_Dado` provisória), as regras de texto das 5b, 5d e 5e, e as perguntas à Receita (5a a 5e e a linha da ECF) seguem pela pergunta 26 do documento 179. A contagem passa de 12.404 para 12.405 campos, com as mesmas 1.107 entidades.

## 7. Perguntas para você

**Q180-1.** Aprova as recomendações da Q140-5a a Q140-5e, incluindo o **1 campo novo** (`Vale_Estimativa_Mensal`) em `Cad_Parametro_Bonus_Adimplencia`? Recomendo **sim**. Se preferir **sem campo novo**, a regra da 5a fica só como texto.

**Q180-2.** A Q140-6 fica **com o contador**, e o ERP **não lança** o bônus até ele responder (opção A da 6e)? Recomendo **sim**. Você quer que eu escreva um **resumo de uma página** das opções 6a a 6e para você enviar ao contador?

**Q180-3.** Você tem o **ato da Receita** que regulamenta o bônus (se já saiu) ou o **texto do art. 41 da LC 225**? Com eles releio as hipóteses 5a a 5e; sem eles, as respostas vêm só da Receita.

## 8. Limites

- O texto da LC 225 **não está no meu ambiente**; este documento parte da leitura do documento 140. Não li o ato da Receita que regulamenta o bônus.
- A referência à Lei 9.430/1996, art. 5º (cota única e quotas, Q140-5b) é **conhecimento meu**, sem texto conferido nesta sessão.
- A leitura de que a ECF do lucro real começa no lucro **antes** do IRPJ e da CSLL, e de que a linha de exclusão existe nas tabelas do M300 e do M350, **não foi conferida na planilha** (ela não está no meu ambiente). As opções da Q140-6 são argumentos para o contador, não conclusão contábil.
- Nada foi aplicado ao dicionário (continua na revisão 32: 1.107 entidades e 12.404 campos).

# Origem: documento 181

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Bônus da CSLL na Baixa do Título: Respostas da Q140-5 e Desenho — Documento 181

*Registra a resposta de Alberto de 06/11/2026 ao documento 180 e propõe o desenho que ela pede: o bônus é calculado por apuração, a guia entra pelo valor total, a baixa registra o valor pago e o desconto, e o desconto fica guardado para a ECF. **Nada foi aplicado ao dicionário**; entra na próxima consolidação, depois do seu "sim".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. O que você respondeu

> "O cálculo tem que ser feito normalmente pelo período de cada apuração. Vai entrar a guia de pagamento pelo valor total; na baixa tem que fazer a baixa pelo valor pago e indicar o desconto da CSLL; este desconto tem que ser registrado para usar na ECF."

| Pergunta do documento 180 | Como leio a sua resposta | Estado |
|---|---|---|
| **Q140-5a** (quais recolhimentos) | Cada apuração de CSLL calcula o seu bônus, pelo próprio período: estimativa mensal, trimestre e ajuste anual, como na opção A. | **Respondida** |
| **Q140-5c** (como o desconto chega ao pagamento) | Para o ERP, a guia (DARF) entra pelo **valor total**; o desconto aparece **na baixa**. É o desenho do ERP; o que a Receita faz na prática continua na pergunta 26 do documento 179. | **Respondida para o ERP** |
| **Q140-5d** (estimativas no ajuste anual) | Não foi dita. Como a guia e o título ficam pelo valor total, a leitura que segue do seu desenho é a do **valor extinto, o integral** (opção A): a estimativa abate no ajuste o valor total da guia. | **Consequência, a confirmar (Q181-3)** |
| **Q140-6e** (lançamento e ECF) | O desconto **tem que ser registrado para usar na ECF**; o lançamento contábil e a linha da ECF seguem abertos. | **Parcial** |
| Q140-5b, Q140-5e e Q140-6a a Q140-6d | Sem resposta. | Abertas |

## 2. O desenho que a resposta pede

**O que já existe e serve.** O título a pagar da guia nasce pelo valor total (via DCTFWeb, o dicionário já faz assim). A baixa do título (`Mov_Titulo_Baixa`) já tem `Valor_Desconto` ("desconto obtido"), `Valor_Pago_Reais` (o valor pago em reais) e `Valor_Financeiro` (o dinheiro que saiu). O saldo do título é o `Valor_Titulo` menos a soma de `Valor_Baixado`. O bônus (`Mov_Bonus_Adimplencia_Csll`) já liga ao título pago à vista pelo campo `Pago_A_Vista_Ate_Vencimento`.

**O que falta:** ligar o bônus à baixa que deu o desconto, e guardar o valor do desconto realmente dado, para a ECF ler de um lugar só.

**Fluxo proposto, com o exemplo do documento 180** (CSLL a pagar R$ 500.000,00; bônus de 2%, R$ 10.000,00):

1. A apuração confirma a linha de CSLL em R$ 500.000,00 (`Valor_A_Pagar`).
2. O ERP calcula o bônus da **linha** (`Mov_Bonus_Adimplencia_Csll`, situação `calculado`, provisório) e **mostra o valor previsto** na tela do título.
3. A guia entra pelo **valor total**: título de R$ 500.000,00.
4. Na baixa, a Tesouraria paga R$ 490.000,00. A baixa leva **`Valor_Baixado` de R$ 500.000,00** (extingue o título), **`Valor_Desconto` de R$ 10.000,00** e dinheiro de R$ 490.000,00 (`Valor_Financeiro`).
5. O ERP liga a baixa ao bônus, copia o desconto, **confirma** o bônus (situação `confirmado`, quando o contador aprova) e o deixa disponível para a ECF.
6. Se o título foi pago sem desconto (ou depois do vencimento), o bônus vira `perdido`.

**Campos previstos (+2):**

| Entidade | Campo novo | Tipo | Regra |
|---|---|---|---|
| `Mov_Bonus_Adimplencia_Csll` | `ID_Baixa` | referência (`Mov_Titulo_Baixa`), opcional | A baixa em que o desconto foi dado. Vazio até a baixa. Valida: a baixa é de título cuja origem é a guia da CSLL da apuração do bônus. |
| `Mov_Bonus_Adimplencia_Csll` | `Valor_Desconto_Na_Baixa` | número, opcional | Cópia do `Valor_Desconto` da baixa. **É o valor que a ECF usa.** Diferente de `Valor_Bonus_Concedido` (o calculado), gera aviso, não bloqueio: o desconto real é o do pagamento. |

Sem tipo de baixa novo e sem mudança em `Mov_Titulo_Baixa`. O contador pode, se quiser, separar a conta do desconto da CSLL das demais (Q140-6a): a regra seria "a baixa ligada a um bônus usa a conta do bônus".

**Regras do Motor (avisos, nunca bloqueio):**
- Baixa de título de CSLL com `Valor_Desconto` e sem bônus calculado (empresa sem selo, Simples Nacional, menos de 12 meses): aviso "desconto sem bônus previsto".
- Bônus calculado e baixa sem desconto até o vencimento: aviso e situação `perdido`.
- Desconto da baixa diferente do bônus calculado (limite anual, arredondamento): aviso com a diferença.

## 3. O que a ECF vai usar

Você disse que o desconto tem que ser registrado "para usar na ECF". O dicionário passa a ter o valor em `Valor_Desconto_Na_Baixa`, por apuração e por período. **Como a ECF o usa**, hoje não sei: não conferi o leiaute 12 (a planilha não está no meu ambiente). Os caminhos possíveis, que dependem da Q140-6:

| Se o contador escolher | A ECF usa o desconto para |
|---|---|
| Redução da despesa de CSLL (6a, opção A) | Nada no e-LALUR: o bônus fica abaixo do lucro antes dos tributos. O valor serve de conferência (a CSLL contabilizada líquida do bônus contra a CSLL devida). |
| Receita ou conta própria acima da linha (6a, B ou C) | A **exclusão** no e-LALUR e no e-LACS pelo valor do desconto, no período. |
| Linha própria no leiaute, se existir | A linha que a Receita responder (ponto 6 da pergunta 26 do documento 179). |

Nos três casos o **dado de partida é o mesmo** (`Valor_Desconto_Na_Baixa`), por isso o desenho não espera a resposta do contador.

## 4. Quadro de decisões e perguntas

| Item | Decisão |
|---|---|
| Cálculo por apuração | Registrada (Q140-5a). |
| Guia pelo valor total; desconto na baixa | Registrada (Q140-5c, no ERP). |
| +2 campos em `Mov_Bonus_Adimplencia_Csll` | **Proposta**; entra na consolidação depois do seu "sim" (Q181-2). |
| O campo `Vale_Estimativa_Mensal` do documento 180 | **Não é mais necessário** pela sua resposta (todo período calcula). Fica fora, salvo se você quiser a chave (Q181-4). |

## 5. Perguntas para você

**Q181-1.** Na baixa, o **`Valor_Baixado` é o valor total do título (R$ 500.000,00), com o desconto de R$ 10.000,00 e o dinheiro de R$ 490.000,00** (recomendo)? Se "baixar pelo valor pago" quer dizer **`Valor_Baixado` de R$ 490.000,00**, o título fica com **R$ 10.000,00 de saldo** (o saldo é o valor do título menos o valor baixado) e o desconto exigiria uma **segunda baixa**, de tipo próprio, sem dinheiro. As duas leituras guardam o desconto; a primeira é uma operação só, e a Tesouraria e a conciliação bancária leem o dinheiro (`Valor_Financeiro`) igual nas duas.

**Q181-2.** Aprova os **2 campos novos** (`ID_Baixa` e `Valor_Desconto_Na_Baixa`) e as três regras de aviso da seção 2, para a próxima consolidação? Recomendo **sim**.

**Q181-3.** Confirma que, no **ajuste anual**, as estimativas pagas com bônus abatem o **valor total da guia** (e não o valor pago)? Recomendo **sim**; é a consequência do seu desenho. Pergunta à Receita no ponto 4 da pergunta 26 do documento 179.

**Q181-4.** Quer ainda a chave `Vale_Estimativa_Mensal` no parâmetro (para desligar o bônus nas estimativas se a Receita disser que não valem)? Recomendo **não criar agora**: se a Receita disser que não, uma versão nova do parâmetro com o campo entra então.

## 6. Limites

- O texto da LC 225 e a planilha da ECF não estão no meu ambiente; o uso do desconto na ECF depende da Q140-6 e da resposta da Receita.
- A leitura de que a guia da CSLL entra pelo valor total "como o dicionário já faz" é a da seção de DCTFWeb do documento 10 (título nascido do débito e do DARF); não reabri o texto.
- Nada foi aplicado (continua a revisão 32: 1.107 entidades e 12.404 campos; com os 2 campos, previstos 12.406).

# Origem: documento 183

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência do Dicionário com o Manual da ECD (Leiaute 9): Documento 183

*Cruza os 71 registros do Manual de Orientação do Leiaute 9 da ECD (Ato Declaratório Executivo Cofis nº 01/2026, atualização de janeiro de 2026) e as regras do capítulo 1 com o dicionário da revisão 33. Mostra o que está coberto, o que se deriva, o que está parcial e o que falta, e propõe o desenho das lacunas. **Nada foi aplicado ao dicionário**; entra na próxima consolidação, depois das suas respostas.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. O que fiz e o resultado

Li o seu envio, "Manual do ECD que faltava", como um **pedido de conferência** do dicionário contra o manual, no mesmo molde dos documentos 167 e 176 para a EFD. Se você queria outra coisa, me diga. Li o capítulo 1 (regras gerais), a tabela de registros e o leiaute campo a campo dos blocos 0, I, J, K e 9. As regras de validação por registro li por amostra (0000, I051, J005, J801 e as do capítulo 4 só pelo título).

**Resultado em uma frase.** O núcleo contábil da ECD já está no dicionário: plano de contas, lançamentos, saldos, plano referencial, estrutura das demonstrações, signatários, e o arquivo com recibo, hash e retificação (a lacuna G-11 do documento 32, fechada pelos documentos 33 e 46, D-N104). O que falta é a **identificação do livro** (termo de abertura, forma, situação do período, grande porte), o **termo de verificação e as outras informações do bloco J**, o **código CVM do auditor**, o **centro de custo no plano referencial** e, dependendo de respostas suas, **subcontas da Lei 12.973 (RAS)**, **moeda funcional**, **mudança de plano**, **relacionamento com participantes** e o **bloco K**.

| Situação | Registros | O que significa |
|---|---|---|
| Coberto | 12 | Já tem entidade e campo. |
| Derivado | 17 | Sai de dados que existem na hora de gerar o arquivo (aberturas, encerramentos, contagens, termos). |
| Parcial | 18 | Existe a maior parte; faltam campos ou valores de domínio. |
| Ausente | 13 | Não existe no dicionário. |
| Fora do escopo | 11 | Bloco C (o PGE da Receita preenche) e o livro de balancetes diários, só de instituição financeira. |
| **Total** | **71** | Os registros da tabela 3.2 do manual. |

**O que proponho aplicar sem depender de informação sua** (seção 4.1): 2 entidades novas, 3 campos novos e 5 valores novos no domínio de `Tipo_Inscricao`. O restante (seção 4.2) espera as suas respostas, porque depende de fatos do grupo que eu não tenho.

## 2. Conferência registro a registro

| Registro | O que é | Situação | Onde está no dicionário e o que falta |
|---|---|---|---|
| **0000** | Abertura e identificação | Parcial | Cobertos: período, nome, CNPJ, UF, IE, município, IM (cadastro e `Mov_Escrituracao_Arquivo`), finalidade (`Finalidade`), hash da substituída (`Hash_Escrituracao_Anterior`), SCP (`ID_Entidade_Ligada`), versão (`Versao_Leiaute`). **Faltam:** situação no início do período, grande porte, tipo da ECD, moeda funcional, descentralizada, código do plano referencial (1 a 10). Entram em `Mov_Ecd_Periodo` (seção 4.1). |
| **0001** | Abertura do bloco 0 | Derivado | Indicador de movimento sai da existência de dados. |
| **0007** | Outras inscrições cadastrais | Parcial | `Cad_Participante_Inscricao` tem estadual, municipal, Suframa e NIRE; **faltam** as instituições da tabela do manual (Banco Central, Susep, CVM, ANTT e TSE). Cinco valores novos no domínio de `Tipo_Inscricao`, sem campo novo. |
| **0020** | Escrituração descentralizada | Ausente | Só vale se a sede e as filiais escrituram separado. Pergunta Q183-8. |
| **0035** | Identificação das SCP | Coberto | `Cad_Entidade_Ligada_Reinf` (a SCP) e `ID_Entidade_Ligada` no arquivo. |
| **0150** | Cadastro do participante | Coberto | `Cad_Participante` (país, CNPJ ou CPF, IE, município, Suframa). |
| **0180** | Relacionamento com o participante | Parcial | Coligada e controlada saem de `Cad_Participacao_Societaria`; **faltam** matriz e filial no exterior, controlada em conjunto, EPE, participante do conglomerado, vinculada (art. 23 da Lei 9.430) e país de tributação favorecida (art. 24). Pergunta Q183-7. |
| **0990** | Encerramento do bloco 0 | Derivado | Contagem de linhas na geração. |
| **C001 a C990** | Bloco C: ECD recuperada (9 registros) | Fora do escopo | O PGE da Receita preenche; o ERP gera o arquivo da própria contabilidade (seção 3, item 1.32). |
| **I001** | Abertura do bloco I | Derivado | Existência de dados. |
| **I010** | Identificação da escrituração | Parcial | Versão do leiaute coberta (`Versao_Leiaute`); **falta** a forma (G, R, A, B, Z): `Forma_Escrituracao`. |
| **I012** | Livros auxiliares e hash | Ausente | Só existe com diário resumido (R) e livros auxiliares. Pergunta Q183-2. |
| **I015** | Contas da escrituração resumida | Ausente | Idem. |
| **I020** | Campos adicionais | Ausente | Só serve à moeda funcional. Pergunta Q183-3. |
| **I030** | Termo de abertura | Parcial | NIRE coberto (`Cad_Participante_Inscricao`). **Faltam:** número de ordem, natureza do livro, data de arquivamento e de conversão dos atos, data de encerramento do exercício social. Entram em `Mov_Ecd_Periodo`. |
| **I050** | Plano de contas | Coberto | `Cad_Conta_Contabil` (código, natureza, sintética ou analítica, conta superior, descrição); a data da alteração é o início da vigência da versão; o nível sai da árvore; as naturezas receita, despesa e custo valem 04 (resultado). |
| **I051** | Plano referencial | Parcial | `Cad_Conta_Contabil_Referencial` liga a conta ao código por empresa e vigência. **Falta** o centro de custo, que desde o leiaute 9 é a chave do registro e é obrigatório na incorporação com RET e centro de custo por obra. `ID_Valor_Centro_Custo` opcional. |
| **I052** | Códigos de aglutinação | Coberto | `Cad_Estrutura_Demonstrativo_Linha_Conta` (a conta e a linha da demonstração). |
| **I053** | Subcontas correlatas | Ausente | Lei 12.973: AVJ, AVP, ágio desdobrado, adoção inicial e TBU. Pergunta Q183-4. |
| **I075** | Histórico padronizado | Ausente | Facultativo; hoje só o texto livre `Mov_Lancamento.Historico`. Pergunta Q183-6. |
| **I100** | Centro de custos | Coberto | `Cad_Dimensao_Contabil` com `Eh_Centro_Custo` e `Cad_Dimensao_Contabil_Valor`. |
| **I150 e I155** | Saldos periódicos | Coberto | `Mov_Saldo_Contabil` e `Mov_Saldo_Contabil_Dimensao` (inicial, débitos, créditos e final por conta e centro de custo); o indicador D ou C sai do sinal. |
| **I157** | Transferência de saldos do plano anterior | Ausente | Só quando o plano muda no meio do período. Pergunta Q183-5. |
| **I200** | Lançamento contábil | Coberto | O lote (`Mov_Lote_Lancamento`); o tipo N, E ou X é `ID_Tipo_Lancamento` (normal, encerramento, extemporâneo); a data do extemporâneo sai de `ID_Periodo_Referencia`. |
| **I250** | Partidas do lançamento | Parcial | Conta, centro de custo, valor, débito ou crédito, histórico e documento de origem (`Origem_Tipo` e `ID_Origem` do lote) cobertos. **Faltam** o código do histórico padronizado (Q183-6) e o participante da partida (Q183-7). |
| **I300 e I310** | Balancetes diários (livro B) | Fora do escopo | O livro B é só de instituições financeiras (manual, item 1.7). |
| **I350 e I355** | Contas de resultado antes do encerramento | Coberto | `Saldo_Final_Antes_Encerramento`. |
| **I500, I510, I550 e I555** | Razão auxiliar de leiaute parametrizável (RAS) | Ausente | Livro Z das subcontas. Pergunta Q183-4. |
| **I990** | Encerramento do bloco I | Derivado | Contagem de linhas. |
| **J001** | Abertura do bloco J | Derivado | Existência de dados. |
| **J005** | Demonstrações contábeis (período) | Coberto | Período e escopo: `Cad_Estrutura_Demonstrativo` (escopo empresa é ID_DEM 1; escopo grupo societário é ID_DEM 2, consolidadas). |
| **J100 e J150** | Balanço e DRE | Parcial | `Cad_Estrutura_Demonstrativo_Linha` (código de aglutinação, nível, superior, total ou detalhe, sinal). **Falta** a referência à nota explicativa (`NOTA_EXP_REF`): `Referencia_Nota_Explicativa`. |
| **J210 e J215** | DLPA e DMPL, fatos contábeis | Derivado | Estrutura pelo tipo `dmpl`; os fatos do J215 saem dos lançamentos nas contas ligadas à linha. |
| **J800** | Outras informações (RTF) | Ausente | Notas explicativas, relatório da administração, parecer, DFC, DVA, DRA. `Mov_Ecd_Documento_Complementar`. |
| **J801** | Termo de verificação para substituição | Ausente | Motivo e arquivo do termo, em `Mov_Ecd_Periodo`. |
| **J900** | Termo de encerramento | Derivado | Número de ordem, natureza, linhas e período saem de `Mov_Ecd_Periodo` e do arquivo. |
| **J930** | Signatários da escrituração | Coberto | `Cad_Empresa_Responsavel` (qualificação do assinante, CRC, indicador do responsável); e-mail e telefone vêm do cadastro do participante. |
| **J932** | Signatários do termo de verificação | Derivado | O contador do período e, se há auditoria, o auditor (`Cad_Empresa_Responsavel`). |
| **J935** | Auditores independentes | Parcial | `Tipo_Papel = auditor_independente` existe; **falta** o código CVM: `Codigo_Cvm_Auditor`. |
| **J990** | Encerramento do bloco J | Derivado | Contagem de linhas. |
| **K001 e K030** | Abertura e período do bloco K | Derivado | Só existe com escrituração consolidada. |
| **K100, K110 e K115** | Empresas e eventos societários da consolidação | Parcial | `Cad_Participacao_Societaria` (percentual, vigência) e `Mov_Ato_Societario`; faltam o percentual consolidado e a participação por evento. Pergunta Q183-8. |
| **K200 e K210** | Plano consolidado e mapeamento | Parcial | `Cad_Estrutura_Demonstrativo` com escopo grupo societário e `Cad_Estrutura_Demonstrativo_Linha`; falta o plano de contas consolidado por natureza e o mapeamento das contas das empresas. Pergunta Q183-8. |
| **K300, K310 e K315** | Saldos consolidados e eliminações | Parcial | `Mov_Lancamento_Consolidacao` (eliminações por tipo); falta o saldo agregado, eliminado e consolidado por conta, com a empresa detentora e a contraparte. Pergunta Q183-8. |
| **K990** | Encerramento do bloco K | Derivado | Contagem de linhas. |
| **9001 a 9999** | Bloco 9 (4 registros) | Derivado | Controle do arquivo: totais por registro e fim. |

## 3. Regras do capítulo 1 e onde cada uma vive

| Item do manual | Regra | Como o dicionário trata |
|---|---|---|
| 1.3 | Quem entrega: exclui Simples Nacional, inativas, órgãos públicos, imunes e isentas com receita abaixo de R$ 4,8 milhões e lucro presumido que adote livro caixa (com exceções, como distribuição acima da base). | Obrigação por empresa e regime já existe (`Cad_Obrigacao_Acessoria`, prazo por empresa); a decisão de entregar é do contador. Sem campo novo. |
| 1.5 | Prazo: último dia útil de junho do ano seguinte; extinção, cisão, fusão e incorporação até junho (evento de janeiro a maio) ou o último dia útil do mês seguinte ao evento (junho a dezembro). | `Cad_Obrigacao_Prazo_Entrega` e `Finalidade = evento_especial` com `Data_Evento_Especial` (documento 33, seção 6.2). Coberto. |
| 1.6 e 1.7 | Formas G, R, A, Z e B; só G sem auxiliares; R convive com A e Z; auxiliares vão antes e o hash entra no I012. | Falta a forma e o hash dos auxiliares: `Forma_Escrituracao` em `Mov_Ecd_Periodo`; I012 só se a Q183-2 pedir. |
| 1.8 | Hash do livro calculado pelo PGE (40 posições hexadecimais). | `Hash` e `Hash_Escrituracao` (D-N104). Coberto. |
| 1.10 e 1.11 | Um livro por arquivo; mais de um só com auxiliares; acima de 5 GB, só mensal; meses completos, mesmo ano, sem buracos; cisão parcial e incorporadora geram duas escriturações. | `Numero_Versao`, `Periodo_Inicio` e `Periodo_Fim` por arquivo; as regras viram avisos do Motor (seção 5). |
| 1.12 | Substituição: só com erro que lançamento extemporâneo não corrige; termo de verificação (J801) assinado pelo contador e, se auditada, pelo auditor; só até o fim do prazo da ECD do ano seguinte; mesmo CNPJ; hash do substituído. | `ID_Arquivo_Substituido`, `Hash_Escrituracao_Anterior`, `Numero_Recibo_Anterior` existem. Faltam o motivo e o arquivo do termo (`Mov_Ecd_Periodo`); o prazo e o CNPJ viram aviso. |
| 1.13 | Assinatura: no mínimo duas (contador, código 900, e um responsável pela assinatura, só um, que não seja o contador); e-CNPJ do declarante é o recomendado. | `Cad_Empresa_Responsavel` com qualificação e `Indicador_Responsavel_Legal`; as contagens viram aviso. |
| 1.16 | Plano com no mínimo 4 níveis; quarta fórmula só para um fato contábil. | Aviso do Motor. |
| 1.17 e 1.34 | Plano referencial facultativo; é o mesmo da ECF; desde o leiaute 9 a chave do I051 é o centro de custo e conta de natureza diferente é erro. | `Cad_Plano_Referencial*` já é o da ECF (documento 91). Falta o centro de custo (`ID_Valor_Centro_Custo`); a natureza vira aviso. |
| 1.18 | Multa por atraso: Lei 8.218, art. 12 (0,02% ao dia sobre a receita bruta, limite 1%, com redução); DARF código 1438, calculado no Sicalcweb. | O ERP não calcula multa (o PGE também não). Fica como informação; sem campo. |
| 1.21 | Período societário diferente do fiscal: ECD pelo societário, ajuste na ECF. | `Data_Encerramento_Exercicio_Social` em `Mov_Ecd_Periodo`; o bloco J só é obrigatório se o encerramento cai no período (aviso). |
| 1.22 | RAS: livro Z das subcontas (27 colunas por item), a manter e apresentar se intimada. | Ausente. Q183-4. |
| 1.23 | Moeda funcional: valores em reais nos campos normais e em moeda funcional (convertida) nos campos adicionais do I020. | Parcial: `Valor_Moeda_Funcional` existe no lançamento; falta o par reais e moeda funcional nos saldos e partidas. Q183-3. |
| 1.24 | SCP entrega ECD própria, com o CNPJ do sócio ostensivo e o da SCP no `COD_SCP`. | `ID_Entidade_Ligada`; falta `Tipo_Ecd`. |
| 1.25 | Livro auxiliar da investida no exterior, em arquivo digital padrão. | Não conferi o restante do item (seção 8). Sem desenho. |
| 1.26 e 1.28 | Autenticação é o próprio recibo; recuperar o recibo perdido. | `Numero_Recibo`, `ID_Documento_Recibo`, `Data_Hora_Recibo`. Coberto. |
| 1.30 | RET: escrituração segregada por incorporação, em livros próprios ou nos da incorporadora, por centro de custo. | O módulo imobiliário já trata o RET; o centro de custo no I051 é o campo que falta (Q183-C1). |
| 1.32, 1.39 e 1.40 | Recuperar a ECD anterior; saldo final anterior igual ao saldo inicial; correção por lançamento extemporâneo tipo X. | O ERP é a fonte dos próprios saldos (`Saldo_Inicial` = `Saldo_Final` anterior) e tem o tipo extemporâneo. Aviso quando o saldo inicial difere da ECD aceita. |
| 1.36, 1.43 e 1.44 | Mesmo código mantém a natureza; só entram no plano as contas com saldo ou movimento; plano único no ano. | Avisos do Motor. |
| 1.38 | Número do livro: a base não aceita repetido; não precisa ser sequencial. | `Numero_Ordem_Livro`; aviso se repetir no ERP. |

## 4. Lacunas e desenho proposto

### 4.1 O que proponho aplicar já

**Mov_Ecd_Periodo** (nova): identificação da ECD de um arquivo. É para a ECD o que `Mov_Efd_Contribuicoes_Periodo` é para a EFD-Contribuições: guarda os dados de abertura que o arquivo precisa e não pertencem ao cadastro. Uma linha por linha de `Mov_Escrituracao_Arquivo` com `ID_Obrigacao = ECD`. *Vigência: não.*

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Ecd_Periodo` | identificador | — |
| `ID_Escrituracao_Arquivo` | referência (`Mov_Escrituracao_Arquivo`) | Um por arquivo; só arquivo da ECD. |
| `Forma_Escrituracao` | enumeração {diario_geral, diario_resumido, diario_auxiliar, balancetes_balancos, razao_auxiliar} | I010 (G, R, A, B, Z). Sem valor oculto: o usuário escolhe. |
| `Numero_Ordem_Livro` | número | I030 e J900. Aviso se já existe outro arquivo da empresa com o mesmo número. |
| `Natureza_Livro` | texto (até 80) | I030 e J900 (por exemplo, "Livro Diário"). |
| `Situacao_Inicio_Periodo` | enumeração {normal, abertura, resultante_cisao_fusao_ou_incorporadora, inicio_obrigatoriedade} | 0000, campo 12. A situação especial (cisão, fusão, incorporação e extinção) fica em `Mov_Escrituracao_Arquivo.Situacao_Especial`; "abertura" ali é da EFD e na ECD vale aqui. |
| `Data_Encerramento_Exercicio_Social` | data | I030. Decide se o bloco J é obrigatório (aviso). Informada na ECD, sem valor sugerido escondido (Q183-9). |
| `Data_Arquivamento_Atos_Constitutivos` | data, opcional | I030, `DT_ARQ`. |
| `Data_Arquivamento_Conversao` | data, opcional | I030, `DT_ARQ_CONV`: conversão de sociedade simples em empresária. |
| `Indicador_Grande_Porte` | booleano | 0000: ativo total acima de R$ 240 milhões ou receita bruta anual acima de R$ 300 milhões. Informado; aviso quando difere do que os saldos mostram (Q183-9). |
| `Tipo_Ecd` | enumeração {empresa_sem_scp, socio_ostensivo_de_scp, scp} | 0000, `TIP_ECD`. |
| `Indicador_Moeda_Funcional` | booleano | 0000, `IDENT_MF`. Falso até a Q183-3. |
| `Indicador_Escrituracao_Descentralizada` | booleano | 0000, `IND_CENTRALIZADA`. Falso até a Q183-8. |
| `ID_Tipo_Plano_Referencial` | referência (`Cad_Classe_Sistema`, domínio = plano_referencial_ecd, opcional) | 0000, `COD_PLAN_REF` (1 a 10: PJ em geral lucro real e presumido, financeiras, seguradoras, imunes e isentas, previdência, partidos). Não é `Cad_Plano_Referencial` (essa é a edição publicada por leiaute). |
| `ID_Motivo_Substituicao` | referência (`Cad_Classe_Sistema`, domínio = motivo_substituicao_ecd, opcional) | J801, `COD_MOT_SUBS` (001, 002, 003, 004, 005 e 099). Obrigatório quando `Finalidade` é substituta. |
| `ID_Documento_Termo_Verificacao` | referência (`Cad_Documento`, opcional) | J801: o termo em RTF, no GED. Obrigatório com o motivo. |

Os campos "mudança de plano" (`IND_MUDANC_PC`) e "escrituração consolidada" (`IND_ESC_CONS`) **não** viram campo: saem da vigência de `Cad_Plano_de_Contas_Empresa` dentro do período e da existência do bloco K.

**Mov_Ecd_Documento_Complementar** (nova): os arquivos do J800, um por documento. *Vigência: não.*

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Documento_Complementar` | identificador | — |
| `ID_Escrituracao_Arquivo` | referência (`Mov_Escrituracao_Arquivo`) | O arquivo da ECD. |
| `ID_Tipo_Documento` | referência (`Cad_Classe_Sistema`, domínio = tipo_documento_ecd) | 001 resultado abrangente, 002 fluxos de caixa, 003 valor adicionado, 010 notas explicativas, 011 relatório da administração, 012 parecer dos auditores, 099 outros. |
| `Descricao` | texto, opcional | `DESC_RTF`. |
| `ID_Documento` | referência (`Cad_Documento`) | O RTF no GED (até 30 MB). O hash do RTF é calculado na geração, não é digitado. |

**Três campos em entidades que existem:**

| Entidade | Campo novo | Tipo | Regra |
|---|---|---|---|
| `Cad_Empresa_Responsavel` | `Codigo_Cvm_Auditor` | código (até 20), opcional | J935. Só com `Tipo_Papel = auditor_independente`. |
| `Cad_Conta_Contabil_Referencial` | `ID_Valor_Centro_Custo` | referência (`Cad_Dimensao_Contabil_Valor`, opcional) | I051: a chave desde o leiaute 9. Conta e centro de custo mapeiam para um só código referencial. Vazio: o código vale para a conta em qualquer centro de custo. |
| `Cad_Estrutura_Demonstrativo_Linha` | `Referencia_Nota_Explicativa` | código (até 12), opcional | `NOTA_EXP_REF` do J100, J150 e J210. |

Mais **cinco valores** no domínio de `Cad_Participante_Inscricao.Tipo_Inscricao` (`bacen`, `susep`, `cvm`, `antt`, `tse`), para o registro 0007, sem campo novo.

**Contas previstas se aprovado:** 1.109 entidades (+2), 12.430 campos (+24: 16 e 5 nas entidades novas e 3 nas existentes) e 3.250 campos de referência (+8).

### 4.2 O que depende da sua resposta

Cada item abaixo precisa de um fato do grupo, que o manual não responde. Só desenho depois do seu "sim".

| Tema | O que o manual exige | O que eu proponho se a resposta for "sim" |
|---|---|---|
| **Subcontas e RAS** (Q183-4) | I053 liga a subconta à conta principal, com a natureza da tabela (TBU, ágio em goodwill, mais valia e menos valia, AVJ, AVP, adoção inicial: 25 naturezas). O RAS (livro Z) guarda, por item, saldo inicial e final do bem e da subconta, realização, lançamento e adoção inicial (27 colunas). | 3 campos em `Cad_Conta_Contabil` (natureza da subconta, conta principal, código do grupo) e uma entidade de item do RAS. O `Mov_Agio` de hoje só tem o valor do ágio; o desdobramento em mais valia e goodwill precisaria entrar. |
| **Moeda funcional** (Q183-3) | Campos normais em reais; campos adicionais (I020) com a moeda funcional convertida em reais, em I155, I157, I200, I250, I310 e I355. | Um segundo conjunto de valores em `Mov_Lancamento` e `Mov_Saldo_Contabil`, ligado ao `Indicador_Moeda_Funcional`. |
| **Mudança de plano** (Q183-5) | I157 lista, para cada conta nova, as contas do plano antigo e o saldo transferido. | Uma entidade de sucessão (conta anterior, conta nova, vigência); os saldos saem de `Mov_Saldo_Contabil`. |
| **Histórico padronizado** (Q183-6) | I075 e `COD_HIST_PAD` do I250 (facultativos). | `Cad_Historico_Padrao` e `ID_Historico_Padrao` opcional em `Mov_Lancamento`. |
| **Participante e relacionamento** (Q183-7) | `COD_PART` na partida (facultativo) e 0180 com 11 tipos de relacionamento. | `ID_Participante` opcional em `Mov_Lancamento`; entidade `Cad_Participante_Relacionamento` (participante, empresa, tipo, vigência). |
| **Bloco K e escrituração descentralizada** (Q183-8) | K: empresas consolidadas, eventos, plano e saldos consolidados, eliminações; 0020: sede e filiais com livros separados. | Entidades do K (plano consolidado, mapeamento, saldo por conta com agregado, eliminado e consolidado, detentora e contraparte). |

## 5. Avisos do Motor que o manual traz

Registrados como **aviso**, nunca bloqueio, e **não programados** (regra D-N284: o ERP só registra; quem barra é o validador da Receita):

1. Período: meses completos, no mesmo ano e sem buracos, salvo situação especial ou início de atividade (0000 e item 1.11).
2. Arquivo acima de 5 GB só pode ser mensal (item 1.10; o texto da regra do registro 0000 fala em "um gigabyte (5 GB)", e o manual se contradiz).
3. Plano de contas com no mínimo 4 níveis, só contas com saldo ou movimento no período e um plano único para todos os arquivos do ano (itens 1.16 e 1.43).
4. Plano referencial: só conta analítica, mesma natureza da conta contábil, código vigente no período e uma referência por conta e centro de custo (item 1.34).
5. Saldo inicial igual ao saldo final do período anterior; total devedor igual ao credor; mesmo código mantém a natureza (item 1.36).
6. Número do livro repetido para a mesma empresa (item 1.38).
7. Substituição: só até o fim do prazo da ECD do ano-calendário seguinte, mesmo CNPJ, hash do substituído e termo de verificação presentes (item 1.12).
8. Assinaturas: no mínimo duas, um contador (900), um só responsável pela assinatura e esse responsável não é o contador (item 1.13).
9. Bloco J obrigatório quando o encerramento do exercício cai no período; em substituição, o termo e os signatários dele (itens 1.21 e 1.35).
10. Cisão parcial ou incorporadora: duas escriturações; situação especial em 31 de dezembro: uma só (item 1.11).
11. Grande porte: ativo total acima de R$ 240 milhões ou receita bruta acima de R$ 300 milhões pede auditor independente (J935); aviso quando o indicador difere (registro 0000).
12. Lançamento extemporâneo só em período fechado ou já entregue, e quarta fórmula só para um fato contábil (itens 1.16 e 1.32).

## 6. Quadro de decisões

| Item | Decisão |
|---|---|
| ECD no dicionário: núcleo coberto, G-11 fechada | **Registrado** nesta conferência. |
| `Mov_Ecd_Periodo`, `Mov_Ecd_Documento_Complementar`, 3 campos e 5 valores de domínio | **Proposta**; entra na consolidação depois do seu "sim" (Q183-1). |
| Subcontas e RAS, moeda funcional, mudança de plano, histórico padronizado, participante, bloco K e 0020 | **Pendentes** das suas respostas (Q183-3 a Q183-8). |
| 12 avisos do Motor | **Proposta** (Q183-10). |

## 7. Perguntas para você

**Q183-1.** Aprova o **núcleo da seção 4.1**: `Mov_Ecd_Periodo` (16 campos), `Mov_Ecd_Documento_Complementar` (5 campos), os 3 campos novos e os 5 valores de `Tipo_Inscricao`? Recomendo **sim**.

**Q183-2.** A Mlegate entrega a ECD como **diário geral (G)**, sem livros auxiliares? Se sim, o I012 e o I015 não entram e o hash dos auxiliares fica de fora. Recomendo **sim**; `Forma_Escrituracao` guarda os cinco valores do manual.

**Q183-3.** Alguma empresa do grupo escritura em **moeda funcional diferente do real** e precisa informar `IDENT_MF = S`? Recomendo **responder**: sem empresa nesse caso, o `Indicador_Moeda_Funcional` fica falso e o segundo conjunto de valores não é desenhado.

**Q183-4.** Alguma empresa do grupo tem **subconta da Lei 12.973**: ágio desdobrado em mais valia e goodwill, ajuste a valor justo (AVJ) ou a valor presente (AVP), adoção inicial ou controlada no exterior (TBU)? Se sim, desenho o I053 e o RAS (livro Z, que o manual manda manter e apresentar se houver intimação). Se não, deixo só a natureza da subconta na conta (3 campos), sem o RAS.

**Q183-5.** O plano de contas pode **mudar no meio do ano** (I157)? Recomendo **só na virada do período da ECD**: assim o I157 não é necessário. Se mudar no meio, desenho a sucessão de contas.

**Q183-6.** Quer o **histórico padronizado** (I075)? Recomendo **não agora**: o registro é facultativo e o texto livre do lançamento basta.

**Q183-7.** Quer (a) o **participante em cada partida** (`COD_PART`, facultativo) e (b) a tabela de **relacionamento com o participante** (0180: coligada, controlada, vinculada, país de tributação favorecida e outros)? Recomendo **(a) não** e **(b) sim**: o relacionamento tende a servir também às partes vinculadas da ECF (a conferir no leiaute 12).

**Q183-8.** O grupo faz **escrituração consolidada** na ECD (bloco K, só de conglomerado econômico) ou **escritura sede e filiais em separado** (registro 0020)? Recomendo **não** nos dois, que valem para casos regulados; `Indicador_Escrituracao_Descentralizada` fica falso.

**Q183-9.** A **data de encerramento do exercício social** e o **grande porte** entram **informados na ECD** (recomendo), sem parâmetro na empresa, com aviso quando o grande porte diverge dos saldos?

**Q183-10.** Aprova registrar os **12 avisos** da seção 5 sem programá-los? Recomendo **sim**.

**Q183-C1 (contador).** Na incorporação com RET e centro de custo por obra, o plano referencial é mapeado **por centro de custo** no I051? Isso decide se o `ID_Valor_Centro_Custo` fica em uso ou só previsto.

## 8. Limites

- O manual é o de **janeiro de 2026** (leiaute 9). Não conferi se há edição posterior nem as tabelas externas que ele cita (naturezas das contas, qualificação do assinante e plano referencial por segmento).
- As regras de validação por registro li **por amostra**; o capítulo 4 (níveis 1 e 2) não li. Os itens 1.25 (restante), 1.31 e 1.32 (detalhe) também não.
- A conferência olha o **dicionário** (revisão 33), não o que o programa ainda vai gerar. A geração do arquivo, em leiaute `Cad_Obrigacao_Leiaute_Registro` e `Cad_Obrigacao_Leiaute_Campo`, carrega os registros do leiaute 9 como dado; essa carga não está feita.
- Nada foi aplicado: continua a revisão 33 (1.107 entidades e 12.406 campos).

# Origem: documento 184

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Respostas da Q183 e o Desenho que Elas Pedem: Documento 184

*Registra as respostas de Alberto ao documento 183 (09/11/2026) e desenha o que elas exigem: segundo conjunto de valores da moeda funcional, subcontas da Lei 12.973 com o razão auxiliar (RAS), sucessão do plano de contas com o I157, histórico padronizado, relacionamento com o participante e o bloco K da ECD consolidada. Nada foi aplicado ao dicionário (revisão 33); entra no próximo "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. As suas respostas e como as li

Todas as dez perguntas foram respondidas. As leituras abaixo são minhas e ficam como **leituras a confirmar** (perguntas Q184-1 a Q184-14 na seção 10).

| Pergunta | Sua resposta | Como li | Efeito |
|---|---|---|---|
| **Q183-1** | "Sim" | O núcleo da seção 4.1 do documento 183 está aprovado: `Mov_Ecd_Periodo`, `Mov_Ecd_Documento_Complementar`, três campos novos e cinco valores em `Tipo_Inscricao` | Entra no próximo "consolidar" (previstos 1.109 entidades e 12.430 campos) |
| **Q183-2** | "Sim" | A Mlegate entrega o **diário geral (G)**, sem I012 e I015 no arquivo G | Ver a seção 3.5: o arquivo do razão auxiliar (livro Z) leva I012 e I015, derivados |
| **Q183-3** | "Sim a empresas que usam outra moeda" | Há empresa com moeda funcional diferente do real: desenho o segundo conjunto de valores | Seção 2 |
| **Q183-4** | "Sim tem empresa que tem goodwill e aVP" | Desenho o I053 e o RAS com a tabela completa de naturezas | Seção 3 |
| **Q183-5** | "Sim pode mas o I157 é para quando muda o plano de contas até de um ano para outro, e no caso da mudança no meio de um período são enviados 2 sped's..." | A mudança de plano vale entre anos e no meio do período; no meio do período saem **duas ECD**: a do plano antigo e a do plano novo, que começa na data da implantação e leva o de-para do I157 | Seção 4 |
| **Q183-6** | "Sim pode ter histórico padrão" | Histórico padronizado (I075 e `COD_HIST_PAD` do I250) | Seção 5 |
| **Q183-7** | "Tem que ter um local para cadastro destas informações com vigência" | Cadastro do relacionamento com o participante (0180) com vigência. **Não falou do `COD_PART` por partida**: mantive a minha recomendação, **não** | Seção 6 |
| **Q183-8** | "Pode ter bloco K" | O grupo pode fazer escrituração consolidada: desenho o bloco K. **Não falou do 0020**: a escrituração descentralizada continua desligada (`Indicador_Escrituracao_Descentralizada` falso) | Seção 7 |
| **Q183-9** | "Sim" | Mantido: data de encerramento do exercício social e grande porte informados na ECD, com aviso | Valia o campo já proposto no documento 183 |
| **Q183-10** | "sim" | Os 12 avisos do Motor da seção 5 do documento 183 ficam **registrados, sem programar** | Mais os avisos da seção 9 deste documento |

## 2. Moeda funcional: o segundo conjunto de valores (Q183-3)

### 2.1 O que a ECD exige

Com `IDENT_MF = S` (manual, item 1.23), os campos de sempre dos registros I155, I157, I200, I250, I310 e I355 levam os valores **em moeda nacional**, a base que a ECF usa. Os valores da contabilidade em **moeda funcional, convertida para reais**, vão em campos adicionais declarados no I020 (sete campos nomeados pelo manual: `VL_SLD_INI_MF`, `VL_DEB_MF`, `VL_CRED_MF`, `VL_SLD_FIN_MF`, `VL_LCTO_MF`, `VL_DC_MF`, `VL_CTA_MF`, com os indicadores D e C). Os dois conjuntos são em reais e **podem ser diferentes**: no exemplo do manual, o empréstimo em dólar gera variação cambial passiva na contabilidade nacional e nenhum lançamento na funcional, e a máquina fica ao custo histórico na nacional e é convertida pela taxa de fechamento na funcional. Por isso **não basta um segundo saldo**: o lançamento tem dois valores.

### 2.2 O que o dicionário tem hoje

`Mov_Lancamento.Valor_Moeda_Funcional` está **na moeda funcional da empresa** (dólar, no exemplo), e `Mov_Saldo_Contabil` e `Mov_Saldo_Contabil_Dimensao` também. O CTA (`Cad_Conta_Contabil.ID_Tipo_Movimento_CTA` e `ID_Tipo_Saldo_CTA`, `Mov_Lancamento_CTA`) converte a investida para a investidora. Nada guarda o valor em reais pela regra nacional nem o valor funcional já convertido para reais. Em empresa de moeda funcional real, `Valor_Moeda_Funcional` já é o valor em reais e a ECD usa só ele.

### 2.3 Desenho proposto

**Campos novos em `Mov_Lancamento`** (todos opcionais; só empresa com moeda funcional diferente do real):

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **Valor_Moeda_Nacional** | número, opcional | Valor da partida **reconhecido e mensurado em reais** (IN RFB 1.700, arts. 286 e 287). Vai para `VL_DC` do I250. Pode ser zero onde só a contabilidade funcional tem o fato |
| **Valor_Funcional_Em_Reais** | número, opcional | `Valor_Moeda_Funcional` convertido para reais pela regra societária. Vai para `VL_DC_MF` do I250 |
| **Taxa_Conversao_Reais** | número, opcional | A taxa usada na conversão para reais, para a auditoria do valor. Origem: `Cad_Serie_Cotacao` e `Mov_Serie_Cotacao_Valor` |

Regra do Motor (aviso, nunca bloqueio): em cada lote, débitos e créditos fecham **em cada base** (moeda funcional, valor nacional e valor funcional em reais). `VL_LCTO_MF` do I200 é derivado da soma dos débitos da base funcional em reais.

**Entidade nova `Mov_Saldo_Contabil_Base`** (9 campos): o retrato do saldo da conta, e da abertura por centro de custo, em cada base de mensuração. Não mexo em `Mov_Saldo_Contabil`, que continua na moeda funcional da empresa.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Saldo_Contabil_Base** | identificador | --- |
| **ID_Saldo_Contabil** | referência (Mov_Saldo_Contabil) | A conta, a filial e a competência |
| **ID_Saldo_Contabil_Dimensao** | referência (Mov_Saldo_Contabil_Dimensao), opcional | Preenchido quando o saldo é da abertura por centro de custo (I155 com `COD_CCUS`); vazio quando é da conta |
| **Base_Mensuracao** | enumeração {nacional, funcional_em_reais} | Qual conjunto. **Único por (ID_Saldo_Contabil, ID_Saldo_Contabil_Dimensao, Base_Mensuracao)** |
| **Saldo_Inicial** | número | Com sinal, como `Mov_Saldo_Contabil` (positivo é devedor) |
| **Total_Debitos** | número | --- |
| **Total_Creditos** | número | --- |
| **Saldo_Final** | número | `Saldo_Inicial + Total_Debitos − Total_Creditos` |
| **Saldo_Final_Antes_Encerramento** | número, opcional | Para o I355 (`VL_CTA` e `VL_CTA_MF`) |

**Derivados na geração** (sem entidade): os sete campos do I020, o `IDENT_MF` do 0000 (de `Mov_Ecd_Periodo.Indicador_Moeda_Funcional`), a natureza do livro `RAZAO_AUXILIAR_DAS_SUBCONTAS_MF` quando o RAS é da base funcional, e os campos `_MF` do I157 (seção 4).

**Aviso do Motor:** `Cad_Empresa.ID_Moeda_Funcional` diferente do real e `Indicador_Moeda_Funcional` falso na ECD, ou o contrário.

## 3. Subcontas da Lei 12.973, ágio e AVP, e o razão auxiliar (Q183-4)

### 3.1 O que a ECD pede

O **I053** agrupa a conta principal e as subcontas correlatas (`COD_IDT`, de 6 posições, `COD_CNT_CORR` e `NAT_SUB_CNT`, da tabela de 25 naturezas). A subconta é uma **conta analítica do próprio plano**, ligada a uma única conta principal. O **razão auxiliar das subcontas (RAS)** é o livro **Z** (registros I500 a I555), obrigatório só se a empresa for intimada; o G continua como livro principal. No RAS, cada item (bem, direito, obrigação, ou o item da investida no AVJ reflexo) tem o seu razão, com os saldos do item, da subconta e o lançamento.

### 3.2 Naturezas da subconta: domínio, não entidade

As 25 naturezas entram como **domínio novo** `natureza_subconta_ecd` em `Cad_Classe_Sistema`, com o número do manual como código: **2 e 3** (TBU, controlada direta e indireta no exterior), **10** goodwill, **11** mais valia, **12** menos valia, **60** AVJ reflexo, **65** AVJ subscrição de capital, **70 a 73** AVJ (vinculada ao ativo ou passivo, depreciação, amortização e exaustão acumuladas), **75 a 78** AVP (os mesmos quatro papéis), **80, 81, 82, 84, 85 e 86** (mais valia, menos valia e goodwill, e as variações, dos estágios anteriores) e **90 a 93** (adoção inicial). A conta principal de cada natureza (participação societária, ativo, depreciação acumulada) é a coluna do manual e entra como regra de validação do Motor, em aviso.

### 3.3 `Cad_Subconta_Contabil` (mestre com vigência, 9 campos)

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Subconta** | identificador | --- |
| **ID_Subconta_Versao** | identificador da versão | Chave da versão (tabela física `Cad_Subconta_Contabil_Versao`) |
| **ID_Conta_Principal** | referência (Cad_Conta_Contabil) | A conta analítica principal do grupo (a conta controlada pelo RAS) |
| **ID_Conta_Subconta** | referência (Cad_Conta_Contabil) | A conta analítica que é a subconta (`COD_CNT_CORR`). **Uma subconta só pertence a um grupo** |
| **Codigo_Grupo** | código (até 6) | `COD_IDT`: identifica o grupo conta e subcontas; único por conta principal |
| **ID_Natureza_Subconta** | referência (Cad_Classe_Sistema, domínio = natureza_subconta_ecd) | A natureza da tabela do manual |
| **Vigencia_Inicio**, **Vigencia_Fim**, **Motivo_Vigencia** | --- | O trio de sempre |

### 3.4 Ágio: mais valia e goodwill (`Mov_Agio_Composicao`, 7 campos)

`Mov_Agio` guarda só `Valor_Agio` e `Data_Apuracao`. Pela Lei 12.973 e o Decreto-Lei 1.598 (art. 20), o ágio se divide em **mais valia** (e menos valia) dos ativos líquidos e **goodwill**, cada parte com a sua subconta. A entidade nova abre o ágio nessas partes:

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Agio_Composicao** | identificador | --- |
| **ID_Agio** | referência (Mov_Agio) | O ágio apurado |
| **ID_Natureza_Subconta** | referência (Cad_Classe_Sistema, domínio = natureza_subconta_ecd) | Só 10, 11, 12 e, nos estágios anteriores, 80 a 86 |
| **ID_Item_Subconta** | referência (Mov_Item_Subconta), opcional | O item (bem ou direito) a que a mais ou menos valia se refere; vazio no goodwill |
| **Valor_Composicao** | número | Com sinal: mais valia positiva, menos valia negativa |
| **Data_Laudo** | data, opcional | Data do laudo que sustenta a divisão |
| **ID_Documento_Laudo** | referência (Cad_Documento), opcional | O laudo no GED |

Aviso do Motor: a soma da composição difere de `Valor_Agio`.

### 3.5 RAS: item e movimento

**`Mov_Item_Subconta`** (11 campos) é o item do I510, uma linha por item de uma subconta:

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Item_Subconta** | identificador | --- |
| **ID_Subconta** | referência (Cad_Subconta_Contabil) | A subconta (identidade) |
| **ID_Conta_Item** | referência (Cad_Conta_Contabil), opcional | A conta que registra o item (ativo ou passivo), de onde saem `SLD_ITEM_INI` e `SLD_ITEM_FIN` |
| **ID_Valor_Centro_Custo** | referência (Cad_Dimensao_Contabil_Valor), opcional | `COD_CCUS`, quando aplicável |
| **ID_Investida_Detentora** | referência (Cad_Investida), opcional | `CNPJ_INVTD`; só nas naturezas 60 e 65, e diferente do declarante |
| **Codigo_Item_Patrimonial** | código (até 10) | `COD_PATR_ITEM` |
| **Quantidade** | número, opcional | `QTD` |
| **Identificacao_Item** | texto (até 30), opcional | `IDENT_ITEM`: placa, matrícula, série |
| **Descricao_Item** | texto (até 50) | `DESCR_ITEM` |
| **Data_Reconhecimento** | data | `DATA_RECT_INI`; admite 31/12 do ano quando não se sabe a data |
| **Observacao** | texto, opcional | Livre |

**`Mov_Subconta_Movimento`** (12 campos) é o I550, uma linha por lançamento que mexe no item:

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Movimento_Subconta** | identificador | --- |
| **ID_Item_Subconta** | referência (Mov_Item_Subconta) | O item |
| **ID_Lancamento** | referência (Mov_Lancamento) | A partida da subconta: dela saem `DATA_LCTO`, `NR_LCTO`, `VLR_LCTO` e o indicador |
| **Base_Mensuracao** | enumeração {nacional, funcional_em_reais} | Só importa com moeda funcional (livro `_MF`); sem ela, sempre `nacional` |
| **Saldo_Conta_Inicial** | número | `SLD_ITEM_INI` com sinal (positivo é devedor) |
| **Realizacao_Item** | número, opcional | `REAL_ITEM`: depreciação, alienação, integralização |
| **Saldo_Conta_Final** | número | `SLD_ITEM_FIN` |
| **Saldo_Subconta_Inicial** | número | `SLD_SCNT_INI`: a parcela atribuível ao item |
| **Debito_Subconta** | número | `DEB_SCNT` |
| **Credito_Subconta** | número | `CRED_SCNT` |
| **Saldo_Subconta_Final** | número | `SLD_SCNT_FIN` |
| **Indicador_Adocao_Inicial** | booleano | `IND_ADOC_INI` |

**Derivados na geração:** I500 e I510 (leiaute fixo de 27 colunas, definido pelo manual), I555 (totais), o I030 do livro Z (natureza `RAZAO_AUXILIAR_DAS_SUBCONTAS` ou `_MF`) e o I053 (de `Cad_Subconta_Contabil`).

**A tensão com a Q183-2.** O manual manda o arquivo do livro Z levar o **I012** (livro diário com escrituração resumida) e o **I015** (as contas sintéticas controladas pelo razão) e valida a subconta do I550 contra o I015. Isso **não é o diário auxiliar** que você dispensou na Q183-2: no G continuam fora o I012 e o I015; no Z eles saem **derivados** de `Cad_Subconta_Contabil.ID_Conta_Principal`, sem entidade (pergunta Q184-4).

### 3.6 AVP

O dicionário **não tem** cálculo de ajuste a valor presente (só aparece como valor no retrato da EFD-Contribuições, doc. 44, e como parte do Valor_Titulo em reais do doc. 101). Para o ECD, o AVP entra **como subconta** (naturezas 75 a 78: vinculada ao ativo e as acumuladas) e como lançamento comum. Como "o ERP só registra" (D-N284), **não desenho o cálculo**: a taxa de desconto, o prazo e a apropriação mensal ficam com o contador (Q184-6).

## 4. Mudança do plano de contas e duas ECD (Q183-5)

**Como funciona hoje.** `Cad_Plano_de_Contas_Empresa` tem vigência: um plano novo para a empresa é uma linha nova, em qualquer data. Falta (a) o **de-para** entre as contas do plano antigo e as do novo, que é o I157, e (b) amarrar a ECD ao plano vigente no período dela.

**`Cad_Plano_Contas_De_Para`** (10 campos): uma linha por conta nova que recebe saldo de conta antiga na implantação. Mesmo código no plano antigo e no novo: **sem linha** (e sem I157; a natureza se mantém).

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Conta_De_Para** | identificador | --- |
| **ID_Empresa** | referência (Cad_Empresa) | --- |
| **ID_Plano_Empresa** | referência (Cad_Plano_de_Contas_Empresa) | O plano novo, na empresa (a vigência dele dá a data) |
| **ID_Plano_Empresa_Anterior** | referência (Cad_Plano_de_Contas_Empresa) | O plano antigo |
| **ID_Conta_Anterior** | referência (Cad_Conta_Contabil) | A conta do plano antigo que cede o saldo (`COD_CTA` antiga fica no I157 como origem) |
| **ID_Conta_Nova** | referência (Cad_Conta_Contabil) | A conta do plano novo que recebe |
| **ID_Valor_Centro_Custo** | referência (Cad_Dimensao_Contabil_Valor), opcional | `COD_CCUS` |
| **Data_Implantacao** | data | Primeiro dia do plano novo |
| **Valor_Saldo_Transferido** | número | `VL_SLD_INI` e `IND_DC_INI` (positivo é devedor); em uma conta antiga dividida em várias novas, a parcela de cada |
| **Valor_Saldo_Transferido_Funcional_Em_Reais** | número, opcional | `VL_SLD_INI_MF` e `IND_DC_INI_MF`, só com moeda funcional |

**Campos novos em `Mov_Ecd_Periodo`** (a entidade do documento 183): `ID_Plano_Empresa` (o plano usado no arquivo), `Indicador_Mudanca_Plano_Contas` (`IND_MUDANC_PC`) e `ID_Ecd_Periodo_Anterior` (autorreferência, opcional, para ligar as duas ECD do mesmo exercício). Com mudança no meio do período: a **primeira ECD** vai do início até a **véspera** da implantação, com o plano antigo; a **segunda** começa na `Data_Implantacao`, com o plano novo e o I157. Aviso do Motor: o período do arquivo não coincide com a vigência do plano; I157 faltando onde o código mudou; o saldo inicial do plano novo não fecha com o final do antigo.

## 5. Histórico padronizado (Q183-6)

**`Cad_Historico_Padrao`** (mestre com vigência, 8 campos): `ID_Historico_Padrao`, `ID_Historico_Padrao_Versao`, `ID_Empresa`, `Codigo` (até 60, `COD_HIST`), `Descricao` (texto, `DESCR_HIST`) e o trio de vigência. **Campo novo em `Mov_Lancamento`:** `ID_Historico_Padrao` (referência, opcional, `COD_HIST_PAD` do I250). O `Mov_Lancamento.Historico` passa a ser o **complemento** (`TXT_COMPL_HIST`). O I075 é derivado dos históricos usados no arquivo.

## 6. Relacionamento com o participante (Q183-7)

**`Cad_Participante_Relacionamento`** (mestre com vigência, 8 campos): `ID_Relacionamento`, `ID_Relacionamento_Versao`, `ID_Empresa` (a declarante), `ID_Participante`, `ID_Tipo_Relacionamento` (referência a `Cad_Classe_Sistema`, domínio novo `relacionamento_ecd` com os 11 códigos do 0180: 01 matriz no exterior, 02 filial no exterior, 03 coligada, 04 controladora, 05 controlada, 06 subsidiária integral, 07 controlada em conjunto, 08 entidade de propósito específico, 09 participante do conglomerado, 10 vinculadas do art. 23 da Lei 9.430, 11 localizada em país de tributação favorecida do art. 24) e o trio de vigência. **A vigência da versão é o período do relacionamento**: `Vigencia_Inicio` vira `DT_INI_REL` e `Vigencia_Fim` (31/12/9999 quando em aberto) vira `DT_FIN_REL` vazio. Mudou a relação, nasce versão nova. O 0150 já sai de `Cad_Participante`; o 0180 sai desta tabela. Aviso do Motor: há `Cad_Participacao_Societaria` e não há relacionamento correspondente.

**O `COD_PART` por partida (I250)** não foi respondido; fica **não** (Q184-9): o participante da partida continua pela origem (lote, nota, título), sem campo em `Mov_Lancamento`.

## 7. Bloco K: escrituração consolidada (Q183-8)

### 7.1 O que o manual pede

O bloco K existe quando `0000.IND_ESC_CONS = S`. Traz o **período consolidado** (K030), as **empresas** do conglomerado (K100, com país, código interno de 4 dígitos, CNPJ básico, nome, percentuais de participação e de consolidação, e as datas de entrada e saída), os **eventos societários** do período (K110: 1 aquisição, 2 alienação, 3 fusão, 4 cisão parcial, 5 cisão total, 6 incorporação, 7 extinção, 8 constituição) e as **empresas envolvidas** (K115, condição 1 sucessora, 2 adquirente, 3 alienante, com o percentual do evento), o **plano de contas consolidado** (K200), o **mapa** das contas de cada empresa para ele (K210) e os **saldos consolidados** (K300: agregado, eliminações e consolidado; K310: parcela de cada empresa; K315: parcela de cada eliminação, com a empresa e a conta de contrapartida).

### 7.2 O que reaproveito

Plano consolidado: **`Cad_Plano_de_Contas` e `Cad_Conta_Contabil`**, com um campo novo **`Finalidade`** em `Cad_Plano_de_Contas` (enumeração {individual, consolidado}). A hierarquia, a natureza e o nível já existem. Empresas e percentuais: `Cad_Investida` e `Cad_Participacao_Societaria`. Eventos: `Mov_Ato_Societario`. Eliminações: `Mov_Lancamento_Consolidacao`. O que **não** existe e é preciso gravar: a empresa do conglomerado **sem plano no ERP** (investida no exterior, p. ex.) tem saldos que só entram por lançamento manual, por isso o K310 é gravado e não calculado.

### 7.3 Entidades novas (7)

**`Cad_Conta_Consolidada_Mapa`** (mestre com vigência, 9 campos; o K210): `ID_Mapa`, `ID_Mapa_Versao`, `ID_Conta_Consolidada` (referência a `Cad_Conta_Contabil`, do plano consolidado), `ID_Investida` (referência a `Cad_Investida`), `Codigo_Conta_Empresa` (texto: o código da conta na empresa, que pode não estar no ERP), `ID_Conta_Empresa` (referência a `Cad_Conta_Contabil`, opcional) e o trio de vigência.

**`Mov_Ecd_Consolidacao_Empresa`** (9 campos; o K100): `ID_Ecd_Consolidacao_Empresa`, `ID_Ecd_Periodo` (o arquivo), `Codigo_Empresa` (até 4 dígitos, `EMP_COD`, único no arquivo), `ID_Investida`, `ID_Participacao` (opcional), `Percentual_Participacao` (`PER_PART`), `Percentual_Consolidado` (`PER_CONS`), `Data_Inicio_Empresa` e `Data_Fim_Empresa`. País, CNPJ básico e nome saem de `Cad_Investida`; o indicador `EVENTO` (S ou N) é derivado da existência de evento.

**`Mov_Ecd_Consolidacao_Evento`** (5 campos; o K110): `ID_Evento`, `ID_Ecd_Consolidacao_Empresa`, `Evento` (enumeração {aquisicao, alienacao, fusao, cisao_parcial, cisao_total, incorporacao, extincao, constituicao}), `Data_Evento` (no ano do período) e `ID_Ato_Societario` (opcional).

**`Mov_Ecd_Consolidacao_Evento_Participante`** (5 campos; o K115): `ID_Evento_Participante`, `ID_Evento`, `ID_Ecd_Consolidacao_Empresa` (a envolvida), `Condicao_Participacao` (enumeração {sucessora, adquirente, alienante}) e `Percentual_Evento`. Só para os eventos 1 a 6; a soma dos percentuais do evento não passa de 100.

**`Mov_Ecd_Consolidacao_Saldo`** (6 campos; o K300): `ID_Consolidacao_Saldo`, `ID_Ecd_Periodo`, `ID_Conta_Consolidada`, `Valor_Agregado` (`VAL_AG`), `Valor_Eliminacoes` (`VAL_EL`) e `Valor_Consolidado` (`VAL_CS`), todos com sinal (positivo é devedor).

**`Mov_Ecd_Consolidacao_Saldo_Parte`** (4 campos; o K310): `ID_Saldo_Parte`, `ID_Consolidacao_Saldo`, `ID_Ecd_Consolidacao_Empresa` e `Valor`. A soma das partes é o `Valor_Agregado`.

**`Mov_Ecd_Consolidacao_Eliminacao`** (6 campos; o K315): `ID_Eliminacao`, `ID_Consolidacao_Saldo`, `ID_Ecd_Consolidacao_Empresa` (a empresa da eliminação), `Codigo_Conta_Contrapartida` (texto, `COD_CONTRA`), `Valor` e `ID_Lancamento_Consolidacao` (referência a `Mov_Lancamento_Consolidacao`, opcional, para rastrear a origem). A soma das eliminações é o `Valor_Eliminacoes`.

O K030 sai do período do arquivo, e o K200 do plano consolidado.

**Campo novo em `Mov_Ecd_Periodo`:** `Indicador_Escrituracao_Consolidada` (booleano, `IND_ESC_CONS`). **Avisos do Motor:** o conglomerado no mês 12 (`REGRA_CONGLOMERADO_MES_12`), K115 faltando em evento 1 a 6, evento 7 ou 8 com K115, empresa do K115 fora do K100, conta do K210 fora do K200, agregado diferente da soma das partes.

## 8. Quadro e contagens

| Item | Entidades novas | Campos novos | Campos de referência novos |
|---|---|---|---|
| Moeda funcional: `Mov_Saldo_Contabil_Base` | 1 | 9 | 2 |
| Moeda funcional: 3 campos em `Mov_Lancamento` | 0 | 3 | 0 |
| Subcontas: `Cad_Subconta_Contabil` (mestre) | 1 | 9 | 3 |
| Ágio: `Mov_Agio_Composicao` | 1 | 7 | 4 |
| RAS: `Mov_Item_Subconta` | 1 | 11 | 4 |
| RAS: `Mov_Subconta_Movimento` | 1 | 12 | 2 |
| Plano: `Cad_Plano_Contas_De_Para` | 1 | 10 | 6 |
| Plano: 3 campos em `Mov_Ecd_Periodo` | 0 | 3 | 2 |
| Histórico: `Cad_Historico_Padrao` (mestre) | 1 | 8 | 1 |
| Histórico: 1 campo em `Mov_Lancamento` | 0 | 1 | 1 |
| Relacionamento: `Cad_Participante_Relacionamento` (mestre) | 1 | 8 | 3 |
| Bloco K: `Cad_Conta_Consolidada_Mapa` (mestre) | 1 | 9 | 3 |
| Bloco K: `Mov_Ecd_Consolidacao_Empresa` | 1 | 9 | 3 |
| Bloco K: `_Evento` | 1 | 5 | 2 |
| Bloco K: `_Evento_Participante` | 1 | 5 | 2 |
| Bloco K: `_Saldo` | 1 | 6 | 2 |
| Bloco K: `_Saldo_Parte` | 1 | 4 | 2 |
| Bloco K: `_Eliminacao` | 1 | 6 | 3 |
| Bloco K: `Finalidade` em `Cad_Plano_de_Contas` e `Indicador_Escrituracao_Consolidada` em `Mov_Ecd_Periodo` | 0 | 2 | 0 |
| **Total deste documento** | **15** | **127** | **45** |

**Mestres:** +4 (`Cad_Subconta_Contabil`, `Cad_Historico_Padrao`, `Cad_Participante_Relacionamento` e `Cad_Conta_Consolidada_Mapa`). **Domínios novos em `Cad_Classe_Sistema`:** `natureza_subconta_ecd` (25 valores) e `relacionamento_ecd` (11 valores). **Cargas:** 36 linhas de domínio.

**Previsão com o núcleo do documento 183** (+2 entidades, +24 campos, +8 campos de referência) **e este documento** (+15 entidades, +127 campos, +45 campos de referência), a partir da revisão 33 (1.107 entidades, 12.406 campos, 3.242 campos de referência, 217 mestres): **1.124 entidades, 12.557 campos, 3.295 campos de referência e 221 mestres**. Referências genéricas continuam 61.

## 9. Avisos novos do Motor (registrados, sem programar)

Os avisos já citados nas seções 2 a 7, mais: (1) subconta sem conta principal, ou principal que não é analítica; (2) natureza da subconta incompatível com a conta principal (coluna "conta principal" do manual); (3) item de subconta sem data de reconhecimento; (4) AVJ reflexo sem investida, ou com investida igual à declarante; (5) RAS pedido sem I015 derivado; (6) histórico padrão fora de vigência no lançamento; (7) o relacionamento do 0180 ainda não tem vigência de fim quando a participação acabou; (8) saldo funcional em reais sem taxa de conversão registrada.

## 10. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q184-1** | Aprova as duas bases (`Valor_Moeda_Nacional`, `Valor_Funcional_Em_Reais` e `Taxa_Conversao_Reais` em `Mov_Lancamento`) e a entidade `Mov_Saldo_Contabil_Base` (seção 2)? | **Sim** |
| **Q184-2** | Quem calcula o valor funcional em reais: o ERP sugere pela série de cotação (taxa do dia para resultado, de fechamento para saldos) e o contador confirma, ou o contador lança o valor? | **O ERP sugere e guarda a taxa; o contador confirma** (aviso, nunca bloqueio) |
| **Q184-3** | Quais empresas do grupo têm moeda funcional diferente do real, e qual moeda cada uma? | **Responder** (a lista habilita e confere `Cad_Empresa.ID_Moeda_Funcional`) |
| **Q184-4** | Aprova `Cad_Subconta_Contabil`, o domínio das 25 naturezas, `Mov_Agio_Composicao`, `Mov_Item_Subconta` e `Mov_Subconta_Movimento` (seção 3), com o I012 e o I015 **só no arquivo do livro Z**, derivados, e o G sem eles? | **Sim** |
| **Q184-5** | Quais subcontas as empresas têm hoje: ágio (mais valia, goodwill), AVJ, AVP, adoção inicial, TBU? Há ágio de antes de 2015 (estágios anteriores, naturezas 80 a 86)? | **Responder**; todas as 25 naturezas entram no domínio |
| **Q184-6** | O AVP: só registrar a subconta e o lançamento (o contador calcula), como na regra "o ERP só registra"? | **Sim, sem cálculo** |
| **Q184-7** | Aprova `Cad_Plano_Contas_De_Para` e os três campos novos de `Mov_Ecd_Periodo`; na mudança no meio do período, a primeira ECD termina na **véspera** da implantação e a segunda começa **na data** com o I157? | **Sim** |
| **Q184-8** | Aprova `Cad_Historico_Padrao` por empresa, com vigência, e `ID_Historico_Padrao` em `Mov_Lancamento` (o texto do lançamento vira complemento)? | **Sim** |
| **Q184-9** | Aprova `Cad_Participante_Relacionamento` (a vigência é o período do relacionamento) e confirma que o `COD_PART` por partida **não** entra? | **Sim, e não ao `COD_PART`** |
| **Q184-10** | Aprova as 7 entidades do bloco K, o `Finalidade` do plano e o `Indicador_Escrituracao_Consolidada` (seção 7)? | **Sim** |
| **Q184-11** | Qual empresa é a declarante da escrituração consolidada (a controladora do grupo)? O grupo tem uma só? | **Responder**; uma por `Cad_Grupo_Societario` |
| **Q184-12** | As empresas do conglomerado que não têm plano no ERP (investida no exterior) têm os saldos digitados no K310 por competência? | **Sim** |
| **Q184-13** | O 0020 (escrituração descentralizada) continua desligado, como li? | **Sim, desligado** |
| **Q184-14** | A tabela de cClass da NFGás (seção 11): aprova a carga dos 46 códigos e dos 2 campos novos? | **Sim** |
| **Q184-C1** | (contador) Regra de conversão da moeda funcional para reais na ECD (CPC 02: taxa da data do fato para o resultado, de fechamento para ativo e passivo, e o patrimônio líquido ao histórico)? | Registrar a regra e deixar o contador validar |
| **Q184-C2** | (contador) Em que naturezas o AVP entra como subconta do I053 (75 a 78 só para ativo imobilizado e intangível, ou também para contas a receber e a pagar)? | A confirmar |
| **Q184-C3** | (contador) O mapa provisório dos grupos da NFGás para os campos do C500 (seção 11)? | Provisório até a validação |

## 11. As outras respostas e o material recebido na mesma data

**Q177-1 a Q177-5 ("Sim para todas", 09/11/2026).** A transação de cartão do documento 177 está aprovada: `Mov_Transacao_Cartao` com os **14 campos** (incluindo `Data_Fatura_Cliente`), `ID_Transacao_Cartao` no pagamento da nota e na baixa, `Data_Venda` só sem nota, data de crédito pela regra do Y520 e repasse como o vencimento do título, e o 1601 de cartão com `Data_Autorizacao` e `Valor_Bruto`. **Entra no próximo "consolidar"** (+1 entidade, +16 campos).

**Q158-1 a Q158-13 ("Sim para todas", 09/11/2026).** O documento 158 (B3: compras governamentais, Zona Franca de Manaus e áreas de livre comércio) está aprovado inteiro: 10 entidades novas (155 campos), 5 existentes alteradas (9 campos novos) e 20 valores de domínio; o lado comprador do ente público fica fora (D-N68) e o crédito de IBS da produção fica **provisório** (Q158-9). Pela **Q158-13**, aplica-se **no próximo "consolidar"**.

**Tabela-cClass.xlsx (09/11/2026).** Li como a tabela de cClass da NFGás, que faltava na Q175-9. Tem **46 códigos de 7 dígitos em 11 grupos**: 010 consumo de gás natural (7 códigos), 011 consumo de biometano (7), 020 serviço de distribuição (5), 021 serviços cobráveis (6), 030 cobranças contratuais (5), 060 fatura agregadora (1), 070 demais cobranças (3), 071 acréscimos por mora (3), 072 acréscimos por parcelamento (3), 073 parcelamentos com o principal já tributado (1) e 500 deduções (5). Atributos que **não têm campo**: por grupo, as marcas "valor deduzido" (só o 500), "CBS zero ZFM e ALC" (grupos 021, 070, 073 e 500) e "fatura agregada" (só o 060); por código, o **indicador de continuidade** (0 não se aplica, 1 continuada, 2 não continuada, 3 ambos). No arquivo as colunas de código e de grupo trazem cabeçalhos trocados: usei o conteúdo, e não o rótulo.

**Proposta (Q184-14 e Q184-C3):** (a) carregar os 46 códigos no domínio `classificacao_item_nfgas`; (b) dois campos novos em `Cad_Utilidade_Classificacao_Efd` (`Cbs_Zero_Zfm_Alc` e `Fatura_Agregadora`, booleanos, opcionais) e o indicador de continuidade como atributo do código; (c) o mapa do grupo para o campo do C500, **provisório**: 010, 011 e 020 em fornecimento; 021 e 070 a 072 em despesas acessórias; 500 em outras deduções (dedução); 030, 060 e 073 sem linha, com aviso do Motor. A tabela não diz para qual campo da EFD cada grupo vai: o mapa é **inferência minha**, e o contador valida.

## 12. Limites

O registro I550 e as regras de validação do capítulo 4 do manual foram lidos por amostra; a tabela de eventos e a de condições do K115 estão completas. Não li o texto da IN RFB 1.700 (arts. 286 e 287, 295 a 299): o que digo sobre moeda funcional e adoção inicial vem do manual. A tabela cClass não traz a fonte do arquivo (ato ou nota técnica); a numeração dos grupos e dos códigos é a do arquivo. O cálculo do AVP e a conversão cambial **não** foram desenhados (Q184-6, Q184-C1 e Q184-C2).

# Origem: documento 185

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## IN RFB nº 2.316/2026 (Sintonia) e o Bônus de Adimplência da CSLL: Documento 185

*Confere a Instrução Normativa RFB nº 2.316, de 25/03/2026 (visão multivigente, com as alterações da IN RFB nº 2.339, de 21/08/2026), contra o desenho do selo e do bônus de adimplência da CSLL (documentos 140, 180 e 181). Nada foi aplicado ao dicionário (revisão 33).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. O que recebi e como li

Você enviou o PDF da IN RFB 2.316/2026 sem mensagem. Li como a resposta à **Q180-3** ("o ato da Receita que regulamenta o bônus ou o texto do art. 41 da LC 225"). Se era outra coisa, me diga. A norma regulamenta o **Sintonia** (arts. 30 a 32, 40 a 47 e 58 da LC 225) e traz, nos arts. 12 e 13, o bônus de adimplência fiscal do **detentor do Selo Sintonia**. Ela **não** regulamenta o Confia nem o OEA, que também dão o selo e o bônus pelo art. 41 da lei. Na sequência você colou uma **tabela-resumo do art. 41 da LC 225** (desconto inicial de 1% no pagamento à vista da CSLL até o vencimento; carência de 12 meses de detenção do selo; mais 1 ponto a cada 12 meses, até 3%; limite anual de R$ 250 mil, R$ 500 mil e R$ 1 milhão; parcela não aproveitada não passa ao período seguinte), com links para o Planalto. As cinco regras **conferem** com a IN e com o dicionário. **É um resumo, e não o texto da lei**: não consegui abrir a página do Planalto daqui, e o resumo não traz os parágrafos sobre estimativa, Simples Nacional e base de cálculo. O texto do art. 41 continua fora do Project; a IN o repete nos pontos abaixo.

## 2. O que a IN confirma no desenho

| Regra da IN | Onde está no dicionário | Situação |
|---|---|---|
| Art. 12, I: desconto de 1% no pagamento à vista da CSLL devida, até o vencimento | `Cad_Parametro_Bonus_Adimplencia.Percentual_Inicial`; `Mov_Bonus_Adimplencia_Csll.Pago_A_Vista_Ate_Vencimento` | Confere |
| Art. 12, § 1º, IV: só depois de 12 meses de detenção do selo | `Meses_Minimos_Selo` (12); `Meses_Selo_Mantido` | Confere |
| Art. 12, § 1º, III: não vale para o Simples Nacional | `Aplica_Simples_Nacional` (falso) | Confere |
| Art. 13: +1 ponto a cada 12 meses, até 3% | `Incremento_Percentual`, `Meses_Por_Periodo`, `Percentual_Maximo` | Confere |
| Art. 13, § 1º: limites anuais de R$ 250 mil, R$ 500 mil e R$ 1 milhão | `Limite_Anual_Ano_1`, `_Ano_2`, `_Ano_3_Em_Diante` | Confere |
| Art. 13, § 2º: a parcela não aproveitada não passa ao período seguinte | `Valor_Bonus_Nao_Aproveitado` | Confere |
| Art. 10, § 2º e § 3º: selo de 1 ano a partir do mês seguinte ao da divulgação, renovado sem pedido se o contribuinte for "A+" no mês seguinte ao da expiração | `Mov_Selo_Conformidade.Data_Validade` e nova linha por renovação | Confere |
| Art. 15: cancelamento de ofício em 5 hipóteses (medida cautelar fiscal; inadimplência após intimação; falência ou extinção; cadastro irregular não regularizado em 30 dias; devedor contumaz) | Domínio `motivo_cancelamento_selo`, com os mesmos cinco valores | Confere |
| Art. 4º, parágrafo único, II: MEI e Simei fora; art. 4º, III: Simples Nacional dentro do programa | Habilitação do programa por empresa | Confere |

Com isso, os valores da lei do `Cad_Parametro_Bonus_Adimplencia` têm agora **uma segunda fonte** (a IN, arts. 12 e 13), além do art. 41 da LC 225. Continuam provisórios até o contador validar.

## 3. O que a IN muda ou acrescenta

1. **O bônus não vale para estimativa mensal (art. 12, § 1º, I).** Responde, em parte, ao que a Q140-5d perguntava. `Mov_Apuracao_Irpj_Csll.Tipo_Apuracao` já distingue `estimativa_mensal`. **Regra nova do Motor** (aviso, não bloqueio): não calcular o bônus quando o `Tipo_Apuracao` da apuração é `estimativa_mensal`. Sem campo novo.
2. **O bônus não entra na base de cálculo de nenhum tributo (art. 12, § 1º, II).** Responde, em parte, à Q140-6b (exclusão na Parte A, presumido e PIS/Cofins). Para a **ECF**, isso reforça o seu pedido de registrar o desconto na baixa: o valor de `Valor_Desconto_Na_Baixa` é o que o contador precisa para **excluir** da base. A conta contábil, o momento e a linha da ECF continuam com o contador (Q140-6a, 6c, 6d e 6e). **Minha leitura anterior** ("redução da despesa de CSLL") fica **mantida, mas sujeita à exclusão**: o lucro contábil sobe pelo bônus e a base fiscal não.
3. **A perda do selo corta o bônus a partir do mês seguinte (art. 12, § 2º).** O cancelamento ou a expiração tem efeito a partir do **mês seguinte**, salvo renovação. **Regra nova do Motor:** o selo conta para o bônus até o fim do mês do cancelamento ou da expiração. Sem campo novo (`Data_Cancelamento` e `Data_Validade` bastam).
4. **A escala do Sintonia (art. 8º):** "A+" nota final de 0,995 (99,5%) ou mais; "A" de 0,970 a 0,994; "B" de 0,900 a 0,969; "C" de 0,700 a 0,899; "D" abaixo de 0,700. Só o "A+" dá o selo (art. 10). **Proposta de carga:** cinco valores do domínio `classificacao_programa_conformidade` (hoje "sem carga") para o Sintonia, com a faixa da nota no texto, provisórios. As faixas do Confia e do OEA continuam sem fonte.
5. **Aviso prévio de inconformidade (art. 14).** O detentor do selo recebe antes informação sobre indício de infração e pode **regularizar em 60 dias, contados da ciência**, sem a multa de mora do art. 61 da Lei 9.430; vencido o prazo, a multa corre desde o vencimento original (§ 2º). Não vale nos indícios de sonegação, fraude ou conluio nem nos pedidos de restituição ou compensação com indício de falsidade (§ 3º). **O dicionário não tem lugar para registrar essa ciência e o prazo** (pergunta Q185-2).
6. **Os indicadores do Sintonia (Anexo Único)** são todos calculáveis com dados que o ERP já tem: entrega de DCTF, PGDAS-D, ECF, EFD-Contribuições e DCTFWeb (assiduidade e pontualidade); divergência entre DCTF e ECF, e entre DCTF e EFD-Contribuições; receita declarada contra documentos fiscais (a receita declarada vezes 1,05 dividida pela dos documentos, limitada a 1); estabilidade das retificadoras (5% no PGDAS-D e 20% nas demais, 180 dias); pagamento com juros e multa até 20% da arrecadação; adimplência de IRPJ, CSLL, PIS e Cofins. **Proposta:** registrar como **avisos do Motor, sem programar** (nota estimada por mês e domínio, nunca bloqueio), pelo padrão da Q183-10 (pergunta Q185-3). Os redutores da nota de consistência (0,05 por procedimento fiscal encerrado com crédito ou com multa isolada, e 0,2 por representação penal) vêm de dados que o ERP não tem; ficam fora.
7. **Prioridades do selo (art. 11) e benefícios não tributários (art. 12, II a IV)**, como a vedação ao arrolamento de bens e a preferência de contratação em licitação: ficam fora do dicionário (benefícios administrativos, não calculados).

## 4. O que continua aberto

| Pergunta | Situação |
|---|---|
| **Q180-3** (o texto do ato) | Respondida pela IN para o **Sintonia**, e o resumo do art. 41 que você colou confere; falta o ato do **Confia** e o texto da lei, se você tiver |
| **Q140-5b** ("à vista" é só a cota única?) | Não respondida: a IN diz só "pagamento à vista... até a data de vencimento". Segue para a Receita (pergunta 26 do documento 179) |
| **Q140-5d** (estimativas abatem o valor total da guia ou o pago?) | A IN resolve que o bônus **não incide nas estimativas**, mas não diz se o ajuste anual abate o valor da guia ou o pago. Segue para a Receita |
| **Q140-5e** (meses de selo até o vencimento ou o pagamento; ordem do limite) | Não respondida pela IN (o art. 12 usa "o pagamento à vista até a data de vencimento"). Segue para a Receita |
| **Q140-6a a 6e** | Fica com o contador, com o dado novo do item 3.2 |

## 5. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q185-1** | Aprova as regras novas do Motor (sem estimativa mensal; selo vale até o fim do mês do cancelamento) e a carga das cinco classificações do Sintonia, provisória? | **Sim** |
| **Q185-2** | Quer registrar a **ciência do indício de infração** e o prazo de 60 dias do art. 14 (entidade nova de poucos campos: empresa, programa, data da ciência, data limite digitada, situação, número do processo)? O ERP só registra, sem contar o prazo | **Sim**, pelo padrão da contumácia (`Mov_Condicao_Devedor_Contumaz`) |
| **Q185-3** | Registra os avisos do Sintonia (item 3.6), sem programar? | **Sim** |
| **Q185-4** | Você tem o ato do **Confia** e o **texto** do art. 41 da LC 225 (a tabela que você colou é resumo)? | Enviar o ato do Confia e o PDF ou texto da LC 225, se tiver |
| **Q185-C1** | (contador) Com o bônus fora da base de qualquer tributo (art. 12, § 1º, II), qual é a conta do bônus, o momento do reconhecimento e a linha da ECF da exclusão? | Reduzir a despesa de CSLL e excluir na Parte A; o contador confirma |

## 6. Limites

O PDF é a visão multivigente de 09/11/2026 e traz o aviso de que não substitui o texto publicado. Não li a IN RFB 2.339/2026 em separado: usei as alterações marcadas nesta visão (arts. 6º, § 5º, 9º, 10, 14 e itens 4.1.6 e 4.1.7). Não tenho o texto da LC 225 (arts. 30 a 47); a conferência é entre a IN e o desenho que já existe. As faixas do domínio de classificação do Confia e do OEA seguem sem fonte.

# Origem: documento 187

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## LC 225/2026, arts. 40 a 47 (texto oficial), e o que ele muda no desenho do bônus e dos selos: Documento 187

*Confere o texto da Lei Complementar nº 225, de 8 de janeiro de 2026 (PDF do Planalto, 23 páginas, impresso em 09/11/2026) contra o desenho dos selos e do bônus de adimplência da CSLL (documentos 140, 180, 181 e 185). Registra a aprovação das Q185-1 a Q185-3. Nada foi aplicado ao dicionário (revisão 34).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. O que recebi e como li

Você enviou o PDF da LC 225 sem mensagem e, em seguida, respondeu **"Q185-1 a Q185-3 Sim para todas"**. Li o PDF como resposta à **Q185-4** (o texto do art. 41) e à parte do texto da lei da **Q180-3**. O texto que recebi é o do Planalto, com a ressalva de que não substitui o publicado no DOU de 09/01/2026. Li inteiros os arts. 27 a 29 (adesão e exclusão do Confia), 40 a 47 (selos) e 58 (vigência), e passei os olhos nos arts. 30 a 32 (Sintonia). **O ato da Receita que regulamenta o Confia continua sem ser enviado**: o art. 29 manda a RFB disciplinar a adesão e a exclusão, e não encontrei esse ato no que você enviou.

## 2. O texto do art. 41 confere com o dicionário

Com o texto da lei na mão, as regras do bônus que antes só tinham a IN e o resumo que você colou têm agora a fonte primária. **Todas conferem**:

| Regra do art. 41 | Onde está no dicionário | Situação |
|---|---|---|
| Caput e inciso I: selos Confia e Sintonia dão o bônus de 1% no pagamento à vista da CSLL até o vencimento (o OEA não dá) | `Mov_Bonus_Adimplencia_Csll.ID_Selo` (o selo OEA não dá o bônus); `Pago_A_Vista_Ate_Vencimento` | Confere |
| § 1º: só depois de 12 meses de detenção do selo | `Meses_Minimos_Selo`; `Meses_Selo_Mantido` | Confere |
| § 2º: +1 ponto por período adicional de 12 meses, até 3% | `Incremento_Percentual`, `Meses_Por_Periodo`, `Percentual_Maximo` | Confere |
| § 3º: R$ 250 mil, R$ 500 mil e R$ 1 milhão por ano | `Limite_Anual_Ano_1`, `_Ano_2`, `_Ano_3_Em_Diante` | Confere |
| § 4º: a parcela não aproveitada não passa ao período seguinte | `Valor_Bonus_Nao_Aproveitado` | Confere |
| **§ 5º: o bônus não entra na base de cálculo de nenhum tributo** | Sem campo; vale para a ECF (`Valor_Desconto_Na_Baixa`, Q185-C1) | Confere com o documento 185, item 3.2; agora é **a lei**, e não só a IN |
| § 6º: não vale para o Simples Nacional | `Aplica_Simples_Nacional` (falso) | Confere |
| Art. 40, § 1º: selos Confia e Sintonia valem 1 ano e são renovados sem pedido enquanto as condições durarem | `Mov_Selo_Conformidade.Data_Validade` e nova linha por renovação | Confere |
| Art. 44: cinco hipóteses de cancelamento do Selo Sintonia; art. 43: Confia cancelado pela exclusão (art. 28) | Domínio `motivo_cancelamento_selo` | Confere |
| Art. 28, I a III: três motivos de exclusão do Confia | Domínio `motivo_exclusao_programa` | Confere |

**Vigência (art. 58, I).** Os programas Confia e Sintonia e os selos (arts. 19 a 32 e 40 a 47) entram em vigor **90 dias depois da publicação** (DOU de 09/01/2026), ou seja, em **09/04/2026**. A carga do `Cad_Parametro_Bonus_Adimplencia` tem vigência desde 09/04/2026, que na revisão 29 foi "conta minha". **Agora é a data da lei**: ao consolidar, tiro a ressalva.

## 3. O que o texto da lei acrescenta ou ajusta

1. **A ciência prévia de indício de infração (art. 42) vale para os dois selos, Confia e Sintonia.** O documento 185 tratou só do Sintonia (art. 14 da IN). O art. 42, I, dá o direito a **todo detentor de selo Confia ou Sintonia**; o § 1º dá 60 dias da ciência para regularizar sem a multa de mora do art. 61 da Lei 9.430; o § 2º diz que, vencido o prazo, as multas correm desde o vencimento original, **"ressalvadas as disposições específicas do Confia"**. A entidade da Q185-2, que você aprovou, deve ligar-se a `Cad_Empresa_Programa_Conformidade` (que já diz se é Confia ou Sintonia), e não só ao Sintonia. **Sem campo novo além dos já propostos.**
2. **O art. 42, II, dá "informação para fins de renovação das certidões de regularidade fiscal"** ao detentor do selo. É informação que a Receita presta; o ERP **não registra** (fica fora, como as prioridades do art. 41, II a IV, e do art. 31).
3. **O Confia dá os benefícios do maior grau do Sintonia e tem preferência (art. 46).** Não precisa de classificação do Sintonia: o `Cad_Empresa_Programa_Conformidade` do Confia dá o selo por si. A preferência nas prioridades do art. 31 e do art. 41, III e IV, é benefício administrativo, **fora do dicionário**.
4. **A estimativa mensal não aparece no texto da lei.** A exclusão do bônus nas estimativas vem **só da IN 2.316 (art. 12, § 1º, I), que regulamenta o Sintonia**. Para o detentor do **Confia** não há ato. A regra do Motor aprovada na Q185-1 vale como **aviso** para os dois selos até o ato do Confia chegar (leitura minha, Q187-1).
5. **Readmissão no Confia (art. 28, § 7º).** O excluído pode ser readmitido **após 2 anos da publicação do ato declaratório de exclusão**, cumpridos os requisitos de adesão. O dicionário já tem `Data_Ato_Exclusao` e `Cad_Empresa_Programa_Conformidade` com vigência: a readmissão é uma **nova versão do programa da empresa**. Proposta: aviso do Motor (sem bloqueio) quando a data da nova admissão for menor que 2 anos depois da `Data_Ato_Exclusao` (Q187-2).
6. **A exclusão do Confia tem termo inicial na data do fato (art. 28, § 3º)** e volta a majoração da multa do art. 44 da Lei 9.430 (§ 5º). O `Data_Ato_Exclusao` e a `Vigencia_Fim` já distinguem as duas datas; a multa é do lado do contador, e o ERP não calcula.

## 4. Aprovação das Q185-1 a Q185-3

Você aprovou as três (D-N500). O que entra no **próximo "consolidar"**, com os ajustes dos itens 3.1, 3.4 e 3.5:

| Nº | O que entra |
|---|---|
| **Q185-1** | Duas regras novas do Motor, como **aviso** (sem estimativa mensal; o selo conta até o fim do mês do cancelamento ou da expiração) e a carga provisória dos cinco valores do Sintonia (A+ a D, art. 8º da IN) em `classificacao_programa_conformidade`, com a faixa da nota no texto |
| **Q185-2** | Entidade nova para a **ciência do indício de infração**: empresa, programa (Confia ou Sintonia, por `ID_Empresa_Programa`), data da ciência, data limite digitada, situação, número do processo. O ERP só registra, sem contar o prazo (padrão `Mov_Condicao_Devedor_Contumaz`) |
| **Q185-3** | Avisos do Motor com os indicadores do Sintonia (Anexo da IN), por nota estimada e por domínio, sem programar e sem bloquear |

## 5. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q187-1** | As duas regras da Q185-1 (sem bônus em estimativa mensal; selo vale até o fim do mês do cancelamento) valem como aviso também para o selo **Confia**, até haver ato próprio? | **Sim**, só aviso |
| **Q187-2** | Aviso do Motor quando a readmissão no Confia for anterior a 2 anos da exclusão (art. 28, § 7º)? | **Sim**, só aviso, sem campo novo |
| **Q187-3** | Você tem o **ato da Receita que regulamenta o Confia** (art. 29)? Sem ele o Confia fica com a lei e o que a IN do Sintonia permite aproveitar | Enviar, se existir |

## 6. Limites

O PDF é o texto do Planalto e traz a ressalva de que não substitui o DOU. Li com atenção só os arts. 27 a 29, 40 a 47 e 58 (adesão e exclusão do Confia, selos e vigência); os arts. 30 a 32 (Sintonia) só de relance, porque a IN 2.316 já os regulamenta; os demais (devedor contumaz, OEA e a parte do código de defesa) já estavam desenhados e não foram relidos. O Confia segue sem ato da Receita; o Sintonia tem a IN 2.316/2026.

# Origem: documento 192

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Registro 0000 da ECF: Situação de Início de Período, Situação Especial e Eventos da SCP — Documento 192

*Você enviou em 09/11/2026 o Manual de Orientação do Leiaute 12 da ECF (atualização de 23/07/2026, 622 páginas) sem mensagem e escolheu **"Desenhar o registro 0000"**. O manual é a mesma edição que o projeto já usa (documentos 98, 136 e 179). Ao conferir o registro 0000 contra o modelo, achei que o dicionário **não tem** os campos da ECF para a situação de início do período, a situação especial, a data do evento, o patrimônio remanescente de cisão, o tipo da ECF e o evento da SCP. Este documento é **proposta**: **nada foi alterado no dicionário** (revisão 34: 1.135 entidades e 12.739 campos; com os documentos 189 a 191 aprovados: 1.136 entidades e 12.749 campos).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O manual não traz o texto das fórmulas** das tabelas dinâmicas, então **não fecha a Q179-3**. Ele diz **onde está a planilha**: o arquivo "Tabelas_Dinamicas_ECF_Leiaute_12_AC2025_SIT_ESP_2026.xlsx", no endereço http://sped.rfb.gov.br/pasta/show/1644 (Anexo I, página 620). As regras de validação ficam na pasta do programa da ECF (`C:\Arquivos de Programas RFB\Programas SPED\ECF\recursos\tabelas`, capítulo 3, seção 3.2). A Q179-3 segue **aberta** (seção 2).
- **Lacuna encontrada:** o registro 0000 da ECF tem 16 campos. O dicionário cobre 9 deles pelos campos genéricos de `Mov_Escrituracao_Arquivo` e de `Cad_Empresa`. **Faltam 7**: `IND_SIT_INI_PER` (9 valores, de 0 a 8), `SIT_ESPECIAL` (10 valores, de 0 a 9), `PAT_REMAN_CIS`, `DT_SIT_ESP`, `TIP_ECF`, `EVENTO_SCP` (**novo em 23/07/2026**) e a marca "F" do campo `RETIFICADORA` (original com mudança de forma de tributação). Mais um campo do 0010, o `HASH_ECF_ANTERIOR`, que o manual liga à situação de início do período.
- **Proposta (Q192-1 a Q192-6):** **1 entidade nova**, `Mov_Ecf_Periodo` (**10 campos**), no mesmo padrão de `Mov_Ecd_Periodo`; **3 domínios novos** com 21 valores em `Cad_Classe_Sistema`; **11 avisos do Motor**; nenhuma regra bloqueia.
- **O manual tem inconsistências** que o ERP não pode resolver sozinho (seção 6): a tabela das situações especiais manda usar o indicador 2 e o 4 para a segunda ECF da incorporadora e do desenquadramento, mas a lista do campo 6 e o texto da seção 1.31 trazem o 6 e o 5; e a regra do `DT_FIN` chama o valor 7 de "Transformação", enquanto a tabela chama de "Mudança de Qualificação". Proponho levar à Receita (Q192-7) e ao contador (C223).
- **Contagem:** este documento propõe **+1 entidade e +10 campos**. Aprovados os documentos 189 a 192: **1.137 entidades e 12.759 campos**.

## 2. O que o manual trouxe e o que ele não resolve

| Ponto | O que o manual diz | Efeito no projeto |
|---|---|---|
| Planilha das tabelas dinâmicas | Arquivo único para todos os anos-calendário de 2021 em diante: "Tabelas_Dinamicas_ECF_Leiaute_12_AC2025_SIT_ESP_2026.xlsx", em sped.rfb.gov.br/pasta/show/1644 | **É a planilha da Q179-3 (1).** Ainda preciso do arquivo; o manual só dá o nome e o endereço |
| Regras de validação das tabelas | Arquivos "SPEDECF_DINAMICO_AAAA$SPEDECF_DINAMICA_..._REGRAS" na pasta do programa da ECF | Não estão no manual; saem da instalação do programa da ECF |
| Texto das fórmulas | O manual do leiaute 12 não traz | A pergunta 10 do documento 179 continua rascunho |
| Alterações de 23/07/2026 (Anexo II, item II.4) | Campo `EVENTOS_SCP` no 0000; opção 8 no `IND_SIT_INI_PER`; regras novas; ajuste na regra do `DT_FIN`; texto novo na seção 1.31 | **É a lacuna deste documento** |

A planilha do **leiaute 11** (2025), que traz o texto de 2024 das fórmulas N620 18, N620 19 e N630A 18 (Q152-4), **não aparece** no manual. A Q179-3 fica assim: faltam as **duas planilhas**, como registrei na D-N516.

## 3. O registro 0000 contra o dicionário

O 0000 identifica a escrituração por CNPJ básico, `COD_SCP` e `DT_FIN`, e tem ocorrência 1 para 1 (manual, páginas 61 a 67). Conferi os 16 campos.

| Nº | Campo do manual | O que é | Hoje no dicionário |
|---|---|---|---|
| 3 | `COD_VER` | Versão do leiaute (0012 para o AC 2025 e as situações especiais de 2026) | **Coberto:** `Mov_Escrituracao_Arquivo.Versao_Leiaute` |
| 4 e 5 | `CNPJ`, `NOME` | Declarante (na SCP, o CNPJ do sócio ostensivo) | **Coberto:** `Cad_Empresa` |
| 6 | `IND_SIT_INI_PER` | Situação no início do período: **9 valores (0 a 8)** | **Falta na ECF.** Existem `Mov_Ecd_Periodo.Situacao_Inicio_Periodo` (4 valores, da ECD) e `Mov_Lcdpr_Periodo.Situacao_Inicial` (3 valores, do LCDPR) |
| 7 | `SIT_ESPECIAL` | Situação especial e outros eventos: **10 valores (0 a 9)** | **Parcial:** `Mov_Escrituracao_Arquivo.Situacao_Especial` (5 valores, com o nome de campo da EFD) e `ID_Tipo_Evento_Especial` não distinguem incorporada e incorporadora, cisão parcial, mudança de qualificação, desenquadramento de imune ou isenta e inclusão no Simples |
| 8 | `PAT_REMAN_CIS` | Percentual do patrimônio remanescente na cisão parcial (0 a 100); "necessário para o controle de saldos na conta da parte B do Lalur" | **Falta** |
| 9 | `DT_SIT_ESP` | Data do evento (deliberação) ou, na extinção, a da conclusão da liquidação | **Parcial:** `Data_Evento_Especial` é genérico e hoje serve ao cálculo do prazo |
| 10 e 11 | `DT_INI`, `DT_FIN` | Período da escrituração | **Coberto:** `Periodo_Inicio` e `Periodo_Fim` |
| 12 | `RETIFICADORA` | S retificadora, N original, **F original com mudança de forma de tributação** (IN RFB 2.004/2021, art. 7º, § 2º) | **Parcial:** `Finalidade` cobre S e N; **falta o F** |
| 13 | `NUM_REC` | Recibo da ECF anterior (obrigatório com S ou F) | **Coberto:** `Numero_Recibo_Anterior` |
| 14 | `TIP_ECF` | 0 empresa sem SCP, 1 sócio ostensivo de SCP, 2 ECF da SCP | **Falta na ECF** (a ECD tem `Tipo_Ecd`) |
| 15 | `COD_SCP` | CNPJ da SCP, só na ECF da própria SCP | **Coberto:** `ID_Entidade_Ligada`, que leva ao CNPJ da SCP |
| 16 | `EVENTO_SCP` | 0 normal, 1 alteração do sócio ostensivo (**novo em 23/07/2026**) | **Falta** |
| 0010, campo 2 | `HASH_ECF_ANTERIOR` | Hashcode da ECF do período anterior, que o programa **recupera** para os saldos iniciais da parte B (lucro real) | **Não achei campo com esse nome** (seção 8) |

A quantidade de SCP do sócio ostensivo (`IND_QTE_SCP`) **já está** em `Mov_Ecf_Escolha_Contador_Ano.Quantidade_Scp` (D-N365).

## 4. Proposta (Q192-1 a Q192-6): `Mov_Ecf_Periodo` e três domínios

### 4.1 A entidade

`Mov_Ecf_Periodo`, módulo Contabilidade & Fiscal, **sem vigência** (é movimento), **uma linha por arquivo da ECF**, no padrão de `Mov_Ecd_Periodo`. Como o arquivo fechado é um retrato congelado, os campos do 0000 ficam gravados aqui e o arquivo sai sempre igual ao que foi fechado.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Ecf_Periodo` | identificador | Chave da linha |
| `ID_Escrituracao_Arquivo` | referência (`Mov_Escrituracao_Arquivo`), única | O arquivo da ECF a que o período pertence |
| `ID_Situacao_Inicio_Periodo` | referência (`Cad_Classe_Sistema`, domínio `ecf_situacao_inicio_periodo`) | 0000, campo 6 |
| `ID_Situacao_Especial` | referência (`Cad_Classe_Sistema`, domínio `ecf_situacao_especial`) | 0000, campo 7 |
| `Data_Situacao_Especial` | data, opcional | 0000, campo 9 (`DT_SIT_ESP`); vazia quando a situação é normal |
| `Percentual_Patrimonio_Remanescente_Cisao` | número com 4 casas decimais, opcional | 0000, campo 8 (`PAT_REMAN_CIS`), de 0 a 100; só na cisão parcial; alimenta o controle de saldos da parte B |
| `Tipo_Ecf` | enumeração {empresa_sem_scp, socio_ostensivo_de_scp, scp} | 0000, campo 14; o ERP sugere a partir das entidades ligadas e o contador confirma |
| `ID_Evento_Scp` | referência (`Cad_Classe_Sistema`, domínio `ecf_evento_scp`), opcional | 0000, campo 16 (`EVENTO_SCP`); só na ECF da SCP |
| `Mudanca_Forma_Tributacao` | booleano | `RETIFICADORA` = "F": ECF original com mudança de forma de tributação; exige o recibo anterior |
| `Hash_Ecf_Anterior` | código (até 40), opcional | 0010, campo 2 (`HASH_ECF_ANTERIOR`) |

### 4.2 Os três domínios (21 valores, carga provisória)

Os valores ficam em `Cad_Classe_Sistema`, como os outros domínios abertos: a Receita já acrescentou valores a estas listas em 2026, e valor novo é linha nova, sem mudar o dicionário. Todos entram como **provisório** até o contador validar (Q192-2).

- **`ecf_situacao_inicio_periodo` (9):** 0 Regular (início no primeiro dia do ano); 1 Abertura (início de atividades no ano-calendário); 2 Resultante de fusão ou cisão total; 3 Resultante de mudança de qualificação da pessoa jurídica; 4 Início de obrigatoriedade no curso do ano-calendário (exclusão do Simples); 5 Resultante de desenquadramento como imune ou isenta do IRPJ; 6 Realizou incorporação ou remanescente de cisão parcial; 7 Retorno às atividades de empresas inativas; 8 Alteração do sócio ostensivo.
- **`ecf_situacao_especial` (10):** 0 Normal; 1 Extinção; 2 Fusão; 3 Incorporação (incorporada); 4 Incorporação (incorporadora); 5 Cisão total; 6 Cisão parcial; 7 Mudança de qualificação da pessoa jurídica; 8 Desenquadramento de imune ou isenta; 9 Inclusão no Simples Nacional.
- **`ecf_evento_scp` (2):** 0 Normal; 1 Alteração do sócio ostensivo.

O código de cada valor é o número do manual.

### 4.3 A relação com os campos genéricos (Q192-4)

Para a ECF, `Mov_Escrituracao_Arquivo.Situacao_Especial`, `ID_Tipo_Evento_Especial` e `Data_Evento_Especial` **ficam vazios** e a `Finalidade` é `original` ou `substituta`; a situação especial da ECF mora só em `Mov_Ecf_Periodo`, para não haver duas verdades. O **prazo de entrega** da situação especial passa a ler `Data_Situacao_Especial`, pela regra de vencimento com vigência (`Cad_Regra_Vencimento`, que já existe), sem campo novo. As regras do manual são:

- **Situações 1 a 6 (extinção, fusão, incorporada, incorporadora, cisão total e cisão parcial):** a ECF vai até o **último dia útil do 3º mês** depois do evento; se o evento foi de janeiro a abril, até o **último dia útil de julho**.
- **Incorporadora e cisão parcial:** são **duas ECFs**; a segunda, do dia seguinte ao evento até 31/12, vai no **prazo normal**.
- **Situações 7 e 8 (duas ECFs) e 9 (uma ECF):** todas no **prazo normal**.

## 5. Como cada situação preenche o 0000

O quadro junta a tabela do manual (página 61 e seguintes) com a regra de validação do `DT_FIN`.

| Situação (`SIT_ESPECIAL`) | ECFs | `DT_FIN` da 1ª ECF | `IND_SIT_INI_PER` da 2ª ECF, pela tabela | Pela lista do campo 6 |
|---|---|---|---|---|
| 1 Extinção | 1 | `DT_SIT_ESP` | não há | não se aplica |
| 2 Fusão | 1 | `DT_SIT_ESP` | não há | a empresa nova usa 2 |
| 3 Incorporada | 1 | `DT_SIT_ESP` | não há | não se aplica |
| 4 Incorporadora | 2 | `DT_SIT_ESP` | **2** | **6** (realizou incorporação) |
| 5 Cisão total | 1 | `DT_SIT_ESP` | não há | as empresas novas usam 2 |
| 6 Cisão parcial | 2 | `DT_SIT_ESP` | 6 | 6 |
| 7 Mudança de qualificação | 2 | `DT_SIT_ESP` menos 1 dia | 3 | 3 |
| 8 Desenquadramento de imune ou isenta | 2 | `DT_SIT_ESP` menos 1 dia | **4** | **5** |
| 9 Inclusão no Simples | 1 | `DT_SIT_ESP` menos 1 dia | não há | não se aplica |

Em todas, a segunda ECF leva `SIT_ESPECIAL` = 0. Nas duas linhas em negrito a tabela e a lista **divergem** (seção 6).

**Alteração do sócio ostensivo (novo em 23/07/2026, seção 1.31).** Quando o sócio ostensivo muda sem ser situação especial da SCP (por exemplo, o sócio é incorporado por outra empresa), a SCP entrega **duas ECFs e pelo menos duas ECDs**. A primeira, de janeiro até a data da troca, leva `IND_SIT_INI_PER` = 0, `SIT_ESPECIAL` = 0, `TIP_ECF` = 2, o CNPJ da SCP e `EVENTO_SCP` = 1 (o `DT_FIN` fica editável para a data da troca). A segunda, da troca até 31/12, leva `IND_SIT_INI_PER` = 8 e `EVENTO_SCP` = 0. O exemplo do manual usa as empresas Alfa (até 30/06) e Beta (de 01/07 a 31/12).

## 6. Inconsistências do manual

1. **Segunda ECF da incorporadora:** a tabela da página 61 manda usar o indicador **2** ("resultante de cisão/fusão ou remanescente de cisão, ou realizou incorporação"); a lista do campo 6 e a seção 1.3 (recuperação da ECF anterior, a partir do leiaute 11) usam o **6** ("realizou incorporação ou remanescente de cisão parcial"). Leitura minha: a tabela ficou com o texto do leiaute 10.
2. **Segunda ECF do desenquadramento de imune ou isenta:** a tabela manda o **4** (exclusão do Simples); a lista traz o **5**, específico para o desenquadramento, e a seção 1.31 também. Leitura minha: vale o 5.
3. **Valor 7 do `SIT_ESPECIAL`:** a regra do `DT_FIN` o chama de "Transformação"; a tabela e a lista, de "Mudança de Qualificação da Pessoa Jurídica". Leitura minha: é o mesmo evento.

O que o PVA aceita de fato não está no manual; é pergunta à Receita (Q192-7) e confirmação do contador (C223). **Até a resposta, o ERP segue a lista do campo 6** (6, 5 e 7 acima) **e avisa o contador**.

## 7. Avisos do Motor (Q192-5)

O ERP só registra e avisa; o PVA é que rejeita. Cada aviso vem das regras de validação do manual (páginas 66 e 67):

1. `DT_INI` anterior a 01/01/2014.
2. Situação de início 0 com `DT_INI` diferente de 01/01 do ano.
3. Situação especial 0 e `EVENTO_SCP` 0 (ou vazio) com `DT_FIN` diferente de 31/12.
4. Situações 1 a 6 com `DT_FIN` diferente de `DT_SIT_ESP`; situações 7 a 9 com `DT_FIN` diferente de `DT_SIT_ESP` menos 1 dia.
5. `DT_INI` e `DT_FIN` de anos diferentes.
6. `DT_SIT_ESP` vazia com situação especial diferente de 0, ou preenchida com situação 0.
7. `PAT_REMAN_CIS` vazio na cisão parcial (situação 6) ou preenchido nas outras situações.
8. `EVENTO_SCP` vazio na ECF da SCP com situação especial 0, ou preenchido fora da ECF da SCP ou com situação especial diferente de 0.
9. Retificadora (S) ou "F" sem o recibo anterior; original (N) com recibo anterior.
10. Abertura (situação de início 1) com `DT_INI` diferente da data de abertura do CNPJ (`Cad_Empresa.Data_Inicio_Atividade`); retorno às atividades (situação de início 7) sem lembrar que a inatividade precisa estar informada à Receita (DCTF Inativa ou equivalente, seção 1.31).
11. Lucro real com situação de início 0, 3 ou 6 e `DT_INI` diferente de 01/01/2014, **sem o hash da ECF anterior**: o programa exige recuperar a ECF do período anterior (seção 1.3, a partir do leiaute 11).

## 8. O `HASH_ECF_ANTERIOR` (Q192-6)

O manual diz que, no lucro real, o programa da ECF **exige recuperar a ECF do período imediatamente anterior** quando a situação de início é 0, 3 ou 6, e que a falta é verificada na **transmissão**. O hash dessa ECF vai no 0010 (campo 2), e os saldos iniciais da parte B e das contas referenciais dependem dele (por exemplo, `L100.VAL_CTA_REF_INI`). Procurei campo com esse nome ou com essa descrição em todas as entidades do modelo e **não achei**. `Mov_Ecf_Importacao_Bloco` guarda a importação de um arquivo de fora, e a ligação entre uma ECF e a anterior não está registrada. Proponho o campo `Hash_Ecf_Anterior` em `Mov_Ecf_Periodo`, preenchido com o `Hash_Escrituracao` da ECF aceita do período anterior, por ele já existir em `Mov_Escrituracao_Arquivo`. Se você preferir tratar a recuperação em documento próprio (ela mexe nos saldos da parte B), diga na Q192-6.

## 9. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Revisão 34 (documento 186) | 1.135 | 12.739 |
| Documentos 189 a 191, aprovados (D-N513 e D-N515) | +1 | +10 |
| **Subtotal aprovado** | **1.136** | **12.749** |
| Este documento: `Mov_Ecf_Periodo` | +1 | +10 |
| **Total se você aprovar este documento** | **1.137** | **12.759** |

Sem a Q192-6, o total de campos é 12.758. Domínios: 3 novos, com 21 linhas de carga provisória.

## 10. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q192-1** | Criar `Mov_Ecf_Periodo` (10 campos), uma linha por arquivo da ECF, no padrão de `Mov_Ecd_Periodo`? | **Sim** |
| **Q192-2** | Os 3 domínios (`ecf_situacao_inicio_periodo`, `ecf_situacao_especial` e `ecf_evento_scp`, 21 valores) entram em `Cad_Classe_Sistema`, com carga provisória até o contador validar? | **Sim** |
| **Q192-3** | `Tipo_Ecf` fica gravado (como `Tipo_Ecd` na ECD), sugerido pelo ERP a partir das entidades ligadas e confirmado pelo contador? | **Sim** |
| **Q192-4** | Na ECF, os campos genéricos de situação especial de `Mov_Escrituracao_Arquivo` ficam vazios, a `Finalidade` é original ou substituta e o prazo da situação especial lê `Data_Situacao_Especial` pela regra de vencimento? | **Sim** |
| **Q192-5** | Os 11 avisos do Motor da seção 7, só como aviso? | **Sim** |
| **Q192-6** | O campo `Hash_Ecf_Anterior` entra agora, junto do 0000? Ou a recuperação da ECF anterior fica em documento próprio? | **Entrar agora**, e o documento próprio só se houver mais campos |
| **Q192-7** | Levar as três inconsistências da seção 6 à Receita, como **pergunta 27 do documento 179** (você envia pelo Fale Conosco)? | **Sim** |

**Texto para a pergunta 27 (se aprovada):** *Prezados, no Manual de Orientação do Leiaute 12 da ECF (atualização de 23/07/2026), registro 0000, a tabela das situações especiais (p. 61 e 62) manda preencher o `IND_SIT_INI_PER` da segunda ECF com 2 na incorporadora e com 4 no desenquadramento de imune ou isenta, mas a lista do campo 6 (p. 63) e a seção 1.31 trazem o 6 (realizou incorporação) e o 5 (desenquadramento de imune ou isenta). Além disso, a regra do `DT_FIN` (p. 67) chama o valor 7 do `SIT_ESPECIAL` de "Transformação", e a tabela e a lista o chamam de "Mudança de Qualificação da Pessoa Jurídica". Pergunto: (1) quais indicadores o PVA aceita na segunda ECF da incorporadora e do desenquadramento; (2) se o valor 7 é o mesmo evento da mudança de qualificação; (3) se o manual será corrigido e em que versão.* Pedido: o fundamento e a data da correção do manual.

## 11. Perguntas para o contador

Entram no **documento 188**, na Parte 6, e não aqui (D-N501): **C223**, sobre as inconsistências do manual e o que o PVA aceita; **C224**, sobre a alteração do sócio ostensivo de uma SCP (o ERP só gera as duas ECFs se o sócio incorporado e o sucessor existirem como empresas no cadastro).

## 12. Limites do que eu li

- Conferi o registro **0000** (páginas 61 a 67), a seção 1.31 (páginas 28 e 29), a seção 1.3 (recuperação da ECF anterior), o Anexo I (página 620) e a lista de alterações (página 622). O campo `HASH_ECF_ANTERIOR` é do 0010; **não conferi o 0010 inteiro**.
- **Não li** o manual inteiro e **não conferi** as demais alterações do Anexo II: o TEF e a SAF de 20/05/2026, a obrigatoriedade do Y600 de 09/07/2026 e as linhas novas das tabelas dinâmicas.
- Os prazos da seção 4.3 são os da tabela do manual; **não conferi** com a IN RFB 2.004/2021.
- As leituras das inconsistências (seção 6) são minhas, e o PVA pode aceitar o que o manual não explica.
- O `Tipo_Ecf` sugerido pelas entidades ligadas e o `Hash_Ecf_Anterior` preenchido pela ECF aceita anterior são **desenho meu**; nenhuma recomendação foi confirmada pelo contador.

# Origem: documento 193

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Planilha das Tabelas Dinâmicas do Leiaute 12 (24/09/2026): Conferência da Carga e a Pergunta 10 — Documento 193

*Você enviou, sem mensagem, a planilha "Tabelas_Dinamicas_ECF_Leiaute_12_24_09_2026_AC_2025_SIT_ESP_2026.xlsx". Ela é a parte (1) da **Q179-3**. Li as 77 abas de tabelas (27.844 linhas), comparei com a carga de tabelas dinâmicas do ERP, reconferi as fórmulas das perguntas 1 a 9 do documento 179 e **fechei a pergunta 10**, que era rascunho. É **proposta**: **nada foi alterado no dicionário nem na carga** (revisão 34: 1.135 entidades e 12.739 campos; com os documentos 189 a 192 aprovados, 1.137 e 12.759).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **A carga do ERP confere com a planilha.** As 55 tabelas de cálculo da carga têm 4.477 linhas na planilha e 4.488 na carga; a diferença se explica por três fatos: **13 fórmulas com duas versões** divididas em duas linhas (4.475 mais 13), **1 linha de cabeçalho repetida** na aba `ParteB_Padrao` e **1 linha duplicada** na `P400` linha 20 (seção 3). As fórmulas de todas as linhas conferem, salvo as 13 divisões e a M350A 171, que corrigi de propósito (D-N365).
- **As perguntas 1 a 9 do documento 179 estão certas.** Cada fórmula transcrita nelas aparece na planilha com o mesmo texto, e as contagens (1 `FIM_SE` a menos no N660 3; parênteses a mais ou a menos em 8 linhas) **batem exatamente**. Só a **pergunta 5 cresce**: a planilha usa mais quatro funções que o manual não define (`PERIODO_PRIMEIRO`, `PERIODO_ULTIMO`, `ARRED` e `ANO`).
- **Pergunta 10 fechada, com sete pontos** (seção 5). Ela corrige duas leituras antigas (D-N402): o N610 3 **não é a única** linha com `N500(1)` na condição (são 5 de 22), e as linhas `N660(50)` a `N660(57)` **não existem** no N660.
- **Achado novo (pergunta 28 proposta):** a `P400` linha 20 aparece **duas vezes** na planilha, as duas desde 01/01/2015 e sem fim, uma editável e outra de cálculo, **as duas sem fórmula**. A irmã `P200` linha 24 está certa: editável até 31/12/2025 e de cálculo, com fórmula, desde 01/01/2026.
- **Falta ainda a planilha do leiaute 11** (2025): é ela que traz o texto de 2024 das N620 18, N620 19 e N630A 18 (Q152-4), que **seguem provisórias**. A Q179-3 fica com a parte (2).
- **Perguntas para você:** Q193-1 a Q193-3 (seção 7). Os textos prontos para colar estão no .zip que acompanha este documento.

## 2. O que a planilha trouxe

| Item | Valor |
|---|---|
| Abas | 78: o índice e 77 tabelas |
| Linhas (sem o cabeçalho de cada aba) | 27.844 |
| Abas que são tabelas de cálculo e estão na carga | 55 (4.477 linhas na planilha) |
| Abas fora da carga de linhas | 23: os planos referenciais (`L100A`, `L100B`, `L100C`, `L300A`, `L300B`, `L300C`, `P100A`, `P100B`, `P150A`, `P150B`, `S100`, `S150`, `U100A` a `U100E`, `U150A` a `U150E`) e `PARTEB_PARTEA` |

Os 23 itens fora da carga **não têm fórmula de cálculo**; são listas de contas referenciais e o relacionamento da Parte B. **Não os conferi aqui.**

## 3. A carga contra a planilha

| Ponto | Resultado |
|---|---|
| Linhas só na planilha, entre as 55 tabelas da carga | **Nenhuma** |
| Linhas só na carga | **Nenhuma** (as 126 da `ParteB_Padrao` estão na planilha como 127 linhas, e a 127ª é o cabeçalho repetido) |
| Fórmulas com texto idêntico | **4.333** |
| Fórmulas com duas versões ("Até 31/12/2025" e "A partir de 01/01/2026") divididas na carga | **13** (26 linhas): N610 10, 15 e 50; N620 18, 19 e 26; N630A 17, 18 e 26; N630B 23; N630C 23; P200 26; P400 21 |
| Fórmula corrigida de propósito | M350A 171: `M(344)` virou `M350(344)` (D-N365) |
| Contagem | 4.477 menos 1 (cabeçalho repetido) menos 1 (P400 20 duplicada) mais 13 = **4.488** |

**Linha duplicada na P400 linha 20.** A planilha tem duas linhas com o código 20, as duas com o nome "(-) Resultados Não Tributáveis de Sociedades Cooperativas", as duas com início em 01/01/2015, **sem data final** e **sem fórmula**; uma é do tipo "E" (editável) e a outra "CNA" (cálculo não alterável). A P200 linha 24, equivalente, tem o tipo "E" até 31/12/2025 e o "CNA" desde 01/01/2026 com a fórmula `SE (0030.COD_NAT() = "2143") ENTAO (...)`. **A carga ficou com uma linha só** (editável, de 2015 a 9999), que é a leitura segura. Proponho levar à Receita (pergunta 28).

## 4. As perguntas 1 a 9 do documento 179, reconferidas

| Nº | Assunto | Resultado da conferência |
|---|---|---|
| 1 | M350A 171 e M350R 345 | **Confere:** `M350(169) - M350(170) + M(344)` e `M350(343) - M350(344) + M(170)` |
| 2 | N660 3 e parênteses | **Confere exatamente:** o N660 3 tem 3 `SE` e 2 `FIM_SE`, e é o único; os parênteses não fecham em 8 linhas (N600 24 e 36 com um `)` a mais; P200 25210 a 25250 com um `)` a mais; P300 9 com 25 `(` e 23 `)`) |
| 3 | CSLL só com 1, 3 e 5 | **Confere:** N660 3, N670 2 e P500 2 tratam o 1 e o 3 e põem 15% no resto; T181 6 e U182 2 tratam o 1 e o 5 (e o 3 no ramo anterior a 2021). **As orientações do N670 2 citam 7 e 8**, que a fórmula não trata |
| 4 | 0020, campo 2 | É do manual, não da planilha (documento 192, seção 2) |
| 5 | Funções não definidas | **Confere e cresce:** as sete funções do texto aparecem na planilha; **mais quatro** não estão no manual: `PERIODO_PRIMEIRO` (P200, P300, P400, P500), `PERIODO_ULTIMO` (as mesmas quatro), `ARRED` (P300, P500) e `ANO` (P500) |
| 6 | Y520 | É do manual |
| 7 | P500 18.200 | **Confere:** o terceiro termo usa `0,348`; P200 25250 e P400 20230 usam `0,384` |
| 8 | P130 | **Confere:** o rótulo 73 é "DEMAIS ATIVIDADES"; as linhas 74 a 77 dizem "beneficiado com a redução"; a linha 78 as soma; a orientação da linha 6 cita `P130/68` e as outras oito (15, 24, 33, 42, 51, 60, 69 e 78) citam `P130/78` |
| 9 | P200 26 e P400 21 de 2026 | **Confere:** o `SE` testa a base sem o adicional e o adicional só entra no `ENTAO` |

## 5. Pergunta 10 fechada (substitui o rascunho do documento 179)

**Assunto sugerido:** Leiautes (tabelas dinâmicas). Sete pontos, todos na planilha de 24/09/2026. O que mudou desde o rascunho: a planilha do leiaute 11 não é necessária para estes sete (as N620 18 e 19 e a N630A 18 ficam de fora, seção 6).

| Nº | Linha | Fórmula ou situação na planilha | O que observamos |
|---|---|---|---|
| 1 | N660 5 a 9 | `SE (N600(50) <= 0) ENTAO 0 SENAO SE (0020.IND_ALIQ_CSLL() = "1") ENTAO N600(50) * 0,09 SENAO SE (0020.IND_ALIQ_CSLL() = "3") ENTAO N600(50) * 0,20 SENAO N660(50) * 0,15 FIM_SE FIM_SE FIM_SE` (a linha 5; as 6 a 9 usam 54, 55, 56 e 57) | A condição e os dois primeiros ramos usam o N600; o **último usa o N660**, que **não tem as linhas 50 e 54 a 57**. Na linha 9, a orientação cita `N600/10`, e a fórmula usa `N600(57)` |
| 2 | N610 3, 75.12, 75.52, 75.62 e 75.72 ("Adicional") | A condição é `SE (N500(1) < N600(48))` | As outras **17** linhas "Adicional" (8, 13, 18 ... 73, 75.22, 75.32 e 75.42) usam `M300(175) + M300(349) < N600(48)` |
| 3 | N660 12.01 | Tipo "CNA", **sem fórmula** | O N660 12 soma `N660("12.01";"A01":PERIODO_ANTERIOR())`, então nada alimenta a linha 12 |
| 4 | N670 12 | Tipo "E" (editável), **com fórmula** (`N610(36) * 0,09`, 0,20 ou 0,15) | É a única das **25 linhas editáveis** do N670 com fórmula |
| 5 | N670 21 | `N670(4) - SOMA(N670(6:"20:99"))` | O limite vem com dois-pontos; as outras linhas usam ponto (`"17.99"`, `"20.99"`) |
| 6 | M350R 267 | `SOMA (M350(“181.01”:”266.99”))` | A soma começa em **181.01**, código que **não existe** no M350R (a 181 é rótulo e a primeira linha é a 181.02); o M300R 267 usa `SOMA(M300(182:"266.01"))` e o M350A e o M300A somam de 6 a `"92.99"` |
| 7 | N610 75.60 | `SE (N600(51.4Y00) > 0) ENTAO N600(51.400) SENAO 0 FIM_SE` | O código tem um **Y** e a segunda referência vem sem aspas; a linha existe como 51400 |

**Texto para colar:** está no arquivo `Pergunta-10.txt` do .zip. Ele pergunta, para cada um dos sete pontos, a fórmula correta ou a intenção e, se for erro, a versão em que a planilha será corrigida.

**Leitura adotada enquanto não houver resposta:** o motor segue a fórmula **como publicada** e avisa o contador (Q139-2). Para o ponto 5, o ERP lê `"20.99"` com aviso, como já fazia.

## 6. O que ainda falta da Q179-3

- **Planilha do leiaute 11 (2025):** traz o texto de 2024 das **N620 18, N620 19 e N630A 18** (Q152-4; `PENDENTE_Formulas_2024.csv` continua com as três linhas provisórias). A planilha de 24/09/2026 só traz a versão "até 31/12/2025", que o ERP já usa para 2025. Sem a do leiaute 11, **não consigo dizer o que mudou entre 2024 e 2025** nessas três linhas, e por isso elas **não entram** na pergunta 10.
- **Tabelas do leiaute 11:** a planilha de 2024 tem as 372 fórmulas que o documento 139 usou; se você tiver o arquivo, basta enviá-lo.

## 7. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q193-1** | Aprovar o texto fechado da **pergunta 10** (sete pontos, seção 5) para enviar à Receita no lugar do rascunho do documento 179? | **Sim** |
| **Q193-2** | Acrescentar as quatro funções (`PERIODO_PRIMEIRO`, `PERIODO_ULTIMO`, `ARRED` e `ANO`) à **pergunta 5**? | **Sim** |
| **Q193-3** | Incluir a **pergunta 28** (P400 linha 20 duplicada, sem fórmula)? | **Sim** |

Com a Q192-7 aprovada, as perguntas novas ao conjunto do documento 179 são a **27** (registro 0000, documento 192) e a **28** (P400 20, aqui). O envio é seu; nada foi enviado.

## 8. Perguntas para o contador

Nenhuma nova. A confirmação das leituras do motor para as sete linhas da pergunta 10 já está na Q139-2 (documento 188).

## 9. Contagem

**Nenhuma entidade nem campo novo**: este documento só confere a carga e fecha texto de pergunta à Receita. Contagem aprovada inalterada: **1.137 entidades e 12.759 campos** (documentos 189 a 192).

## 10. Limites do que eu li

- Comparei as fórmulas por **texto normalizado** (espaços iguais); não executei nenhuma fórmula. A conferência cobre as **55 tabelas de cálculo**; as 23 abas de planos referenciais e a `PARTEB_PARTEA` **não foram conferidas**.
- As contagens de `SE`, `FIM_SE` e parênteses foram feitas por programa, em **todas** as fórmulas das 55 tabelas; os parênteses dentro de textos com aspas tipográficas contam como estão.
- **Não sei** qual fórmula o PVA aplica de fato, nem se a planilha publicada no Portal já foi corrigida depois de 24/09/2026.
- As leituras "o último ramo do N660 5 a 9 é erro de digitação" e "o código `51.4Y00` é erro de digitação" são **minhas**; a pergunta à Receita as trata como dúvida.
- Nenhuma recomendação foi confirmada pelo contador.

