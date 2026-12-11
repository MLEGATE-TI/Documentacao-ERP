# MO-08 Motor de Apuração de CBS, IBS e Imposto Seletivo, volume 4: documentos 198, 200, 216

*Mlegate · ERP · 07/12/2026 · versão 2*

*Volume 4 de 4 do **destino MO-08** (motor nº 22). O volume 1 traz o resumo do desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e os limites. Aqui estão, **inteiros e sem alteração**, os documentos 198, 200, 216.*

# Origem: documento 198

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Regimes específicos de serviços financeiros, seguro e plano de saúde: o desenho do B4 — Documento 198

> **O que este documento faz.** Você escolheu desenhar o **B4**, o bloco do documento 94 onde nasce a **apuração completa da DeRE** para quem está em regime específico: instituição financeira, seguradora, previdência, capitalização, consórcio, arranjo de pagamento, plano de saúde e os planos funerário e de animais. O documento 96 aprovou só o **valor que o usuário informa** por conta (`Mov_Dere_Linha_Mes`); faltava o que a lei manda calcular: a **aferição mensal da base**, a **base negativa**, as **deduções de cada seção**, a **alíquota fixada em lei**, a **individualização** por segurado, participante, titular e dependente, e o **crédito de quem compra** esses serviços. Eu li as seções I a XVII do Capítulo dos serviços financeiros da LC 214 (arts. 181 a 246, inclusive os artigos novos da LC 227) e o texto correspondente do Decreto 12.955 (arts. 269 a 346), propus onze entidades novas e um catálogo de **92 componentes legais** da base, e anotei três pontos em que o decreto e as decisões que você já tomou **não coincidem**.
>
> **Nada foi aplicado ao dicionário.** Ele continua na revisão 36 (1.144 entidades, 12.860 campos, 3.365 chaves estrangeiras e 353 domínios). A revisão 37, que está em espera pelo seu "consolidar", **não muda** estes números (o documento 160 não cria entidade nem campo). Este documento só entra no dicionário depois das suas respostas à seção 7 e de você mandar "consolidar".

*Fontes: a LC 214/2025 com as alterações da LC 227/2026 (texto consolidado do Planalto, arts. 181 a 246, lidos inteiros) e o Decreto 12.955/2026 (arts. 13, 269 a 346 e 584, lidos inteiros nos trechos citados); o dicionário na revisão 36; os documentos 70, 94, 96 e 116 e as decisões D-N267, D-N272, D-N273, D-N282, D-N284, D-N323 e D-N326. **O leiaute da DeRE (eventos, prazos e pacotes) eu só conheci por fontes secundárias, não oficiais:** não li o manual oficial nem a Tabela 12. Tudo o que vem dessas fontes está marcado como tal.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O que achei.** O dicionário tem o **cadastro** (`Cad_Participante_Regime_Especifico`), o **código da Tabela 11** (`Cad_Cod_Trib_Dere`), o **mapeamento de conta** e a **linha mensal informada** (`Mov_Dere_Linha_Mes`), mas **nenhum lugar que diga o que entra na base de cada seção, o que se deduz, qual é a alíquota, nem onde o saldo negativo fica esperando**. O decreto exige tudo isso em lei: a aferição é **mensal** (art. 274), a base negativa pode ser abatida em até **cinco anos** (art. 278), a perda que passa do valor tributável fica de saldo (securitização, faturização e recebíveis), e a seguradora, a entidade de previdência, a sociedade de capitalização e a operadora de saúde têm de **individualizar o valor por pessoa** (arts. 324 e 339).
- **Proposta: 11 entidades novas e 2 campos novos em entidades que já existem.** São **4 cadastros com vigência** (`Cad_Participante_Regime_Base`, `Cad_Componente_Base_Regime`, `Cad_Regime_Aliquota_Soma` e `Cad_Coeficiente_Rateio_Plano_Saude`) e **7 movimentos** (a aferição, o saldo e a sua utilização, a individualização e os dependentes dela, o ativo garantidor e a dedução por documento). Dos oito nomes que o documento 94 listou para o B4, sete viram entidade; `Cad_Regime_Especifico_Parametro` **não é preciso** (o prazo da base negativa vai para `Cad_Parametro_Legal_Ibs_Cbs` e a alíquota para `Cad_Regime_Aliquota_Soma`). O nome `Cad_Deducao_Regime_Especifico`, do documento 70, vira `Cad_Componente_Base_Regime`, porque o catálogo guarda **receitas, deduções e o que não integra a base**, não só deduções.
- **Dois domínios novos** em `Cad_Classe_Sistema`: **`base_regime_especifico`**, com 23 bases de cálculo (as espécies de serviço do art. 182 da LC e do art. 269 do decreto, com o arrendamento dividido em quatro bases, mais o funerário e o de animais), e **`tipo_relacao_dere`**, com 11 papéis de pessoa na DeRE. O domínio de domínios passa de 353 para 355.
- **O catálogo de 92 componentes** (34 receitas, 50 deduções e 8 itens que a lei tira da base) nasce **provisório**, com o artigo da LC e o do decreto em cada linha. Quatro componentes **só o decreto traz** (a LC 214 não os tem) e vão para o contador (C234).
- **Três pontos em que o decreto e o que você decidiu não coincidem** (seção 4, e Q198-3): (a) a **fórmula da base** do art. 274, § 2º, é "por dentro" e não tem redutor, enquanto o dicionário guarda a fórmula da revisão 8 (`(receita − deduções) × redutor`, mantida pela D-N273); (b) em **2026** o art. 584 ainda subtrai o **PIS e a COFINS** da base aferida; (c) na **exportação do seguro** a reversão das deduções é direta, e não proporcional (art. 329, § 1º, II).
- **Perguntas:** Q198-1 a Q198-12 (seção 7), cada uma com recomendação. **Para o contador:** seis perguntas novas, **C233 a C238** (Anexo C), que entram no documento 188.
- **Se você aprovar:** 1.155 entidades (+11), 13.017 campos (+157), 3.404 chaves estrangeiras (+39), 355 domínios (+2), 92 + 14 + 10 linhas de carga e 1 linha de `Cad_Obrigacao_Acessoria` (`DERE`). Os documentos 14 (D-N529) e 38 (seção 1.29) acompanham.

## 2. O que o dicionário já tem para o B4

| Entidade | O que guarda hoje | O que falta para o B4 |
|---|---|---|
| `Cad_Participante_Regime_Especifico` (D-1001) | O regime do participante, com papel principal ou secundário e vigência. O tipo tem `instituicao_financeira`, `plano_saude`, `plano_funerario`, `plano_pet`, `concurso_prognostico`, `emissor_cartao_credito`, `turismo_hotelaria` e outros. | Não tem **seguradora, previdência nem capitalização** (leio como `instituicao_financeira`, seção 5.3) e não diz **em qual base** de cálculo o participante atua. |
| `Cad_Cod_Trib_Dere` (Tabela 11) | O código hierárquico da DeRE (6 a 12 dígitos), com `Tratamento` (tributável, dedutível ou fora do escopo). | Não liga o código ao **componente legal** (qual dedução de qual seção). |
| `Cad_Conta_Contabil_Cod_Trib_Dere` (D-1011) | O mapeamento de conta para `codTrib`, com `Papel_Estimativa` (receita bruta ou dedução) e o tipo de dedução em domínio aberto. | O papel é da **Estimativa da revisão 8**; não diz a base nem o componente da lei. |
| `Cad_Redutor_Base_Dere` | O percentual do redutor por regime, por `codTrib` e por vigência (D-N273). | O decreto **não tem redutor** na aferição (seção 4.2). |
| `Mov_Dere_Linha_Mes` (rev. 24, D-N366) | O valor que o usuário informa por empresa, mês, conta, tipo (base ou dedução) e `codTrib`, com a conferência contra a conta, que **só avisa**. | A **aferição** (a soma por base, a fórmula, o saldo negativo, o débito) e a **individualização**. |
| `Cad_Aliquota` | Alíquotas de CBS e IBS com `Eh_Aliquota_Referencia`, `Eh_Suspensao`, natureza e `Situacao_Dado`. | A **regra da soma** do art. 233 (a lei fixa a **soma**, não cada alíquota) e a **redução sobre a referência** da saúde. |
| `Cad_Parametro_Legal_Ibs_Cbs` | Parâmetros numéricos com vigência e situação do dado. | O prazo de **cinco anos** da base negativa (um parâmetro novo, na carga). |
| `Mov_Escrituracao_Arquivo` | O arquivo de escrituração, o recibo, o hash e o fechamento, por obrigação. | Uma linha de obrigação **DERE** em `Cad_Obrigacao_Acessoria` (hoje não existe). |
| `Cad_Participante_Dependente` e `Mov_Reinf_Rendimento_Plano_Saude` (e as tabelas de dependente e de reembolso) | O lado da **REINF**: titular, dependentes e reembolsos de plano de saúde. | O **valor por pessoa na DeRE** (seção 5.2, `Mov_Dere_Individualizacao`); reaproveito o cadastro de dependente. |
| `Mov_Documento_Fiscal` (`Situacao_Idoneidade_Federal`, D-N272) | O documento fiscal e a situação de idoneidade. | Ligar o documento à **dedução** que ele comprova. |
| `Cad_Participante_Qualificacao_Cbs` (B2) | A qualificação do participante perante a CBS, com `Indicador_Contribuinte_Cbs`. | Nada: é a fonte do campo "o adquirente é do regime regular". |
| `Mov_Apuracao_Tef`, `Mov_Cbs_Apuracao_Espelho` | Precedente de regime específico com apuração própria, e o espelho da apuração mensal da CBS. | Nada: a aferição entrega o débito, e a compensação e o pagamento continuam nesses. |

## 3. O que a lei e o decreto exigem

### 3.1 O que vale para todas as seções

**A aferição é mensal** (Decreto, art. 274, LC 214, art. 300). Nos fornecimentos em que o regulamento **não prevê dedução**, vale a regra geral (art. 13, § 2º: o IBS e a CBS não integram a base). Nos que **preveem dedução**, o art. 274, § 2º, dá a fórmula:

**Base da CBS = [(Faturamento bruto − Deduções previstas) − ISS devido] ÷ (1 + alíquota do IBS + alíquota da CBS)**

O **faturamento bruto** é a receita tributável do período **mais** a CBS e o IBS (o que o fornecedor cobrou do adquirente), e as **deduções previstas** são só as que o regulamento lista. Em **2026**, o art. 584 acrescenta o PIS e a COFINS apurados no período para a seção com dedução como **outra subtração** do numerador. Sem dedução prevista na base, a mesma conta dá o resultado do art. 13, § 2º, então a fórmula serve a todas as bases.

**As deduções valem só para a receita a que estão ligadas** (art. 273, § 3º), só para **operações autorizadas** pelo órgão regulador e dentro dos limites operacionais da legislação própria, e **nunca para despesa administrativa** (art. 276). O que entra na base também inclui, quando a provisão ou a baixa foi deduzida antes, a **reversão de provisões** e a **recuperação de créditos baixados como prejuízo** (art. 273, § 1º). A **despesa de captação** é rateada entre as naturezas de receita das seções III e V, na proporção da receita de cada uma (art. 277).

**Base negativa.** Se a base do mês fica negativa, o contribuinte "poderá deduzir" o valor negativo, **sem atualização**, das bases **positivas** dos períodos seguintes, em até **cinco anos** do último dia útil do período (art. 278 e parágrafo único; no decreto o art. 333 repete a regra para o plano de saúde). A lei diz "poderá": o uso é **opção**, e não automático. Na **securitização, faturização e liquidação antecipada de recebíveis de arranjos** existe outro mecanismo: a **perda no recebimento** que passa do valor tributável do período fica de saldo para os períodos seguintes (LC 214, arts. 193, § 3º, e 219, § 3º), **sem prazo** que eu tenha achado. São dois saldos diferentes, e a seção 4.5 explica por que o dicionário guarda os dois no mesmo lugar.

**Crédito.** Quem está no regime específico apropria crédito nas suas aquisições, **salvo** quando há dedução para o bem ou serviço comprado (art. 279); a apuração do regime não estorna crédito (parágrafo único). É **vedada a dupla dedução e o duplo crédito** (arts. 280 e 335). Do **outro lado**, o adquirente do serviço financeiro toma crédito com base no que o fornecedor informou à Receita e ao CGIBS (LC 214, art. 190; Decreto, art. 275): nas operações remuneradas por **margem**, a "CBS equivalente" ao crédito é calculada por operação e **informada na DeRE**.

**Obrigação acessória.** A entidade presta informação "sobre as operações realizadas, sem prejuízo de um conjunto mínimo" previsto em lei (LC 214, art. 191). O mínimo está nos arts. 324 (seguro, previdência e capitalização) e 339 (saúde), descritos abaixo.

### 3.2 As bases de cálculo, uma a uma

O decreto divide o capítulo em seções por serviço. O quadro resume **quais componentes cada base tem no catálogo** (o detalhe de cada linha, com a condição e o artigo, está no Anexo A). "Sem componente" quer dizer que a base existe no domínio, mas a lei não lista receita nem dedução própria para ela, ou eu não li a seção por inteiro.

| Base (domínio `base_regime_especifico`) | Componentes | O que a lei diz de mais importante |
|---|---|---|
| `credito_cambio_tvm` | 10 | Receita das operações, **sem o principal** no crédito e pela **diferença entre venda e custo** nos títulos. Deduções: captação, despesa de câmbio, perda em títulos, encargo de dívida emitida, perda no recebimento de crédito (a valor de mercado, com as regras do imposto de renda) e assessores e correspondentes (com documento fiscal). Não é receita a operação de crédito entre cooperativa e associado. |
| `securitizacao_faturizacao` | 4 | Deságio e desconto na liquidação antecipada. Deduções: captação, despesa da securitização e **perda no recebimento, com saldo excedente**. |
| `arrend_oper_locacao`, `arrend_oper_alienacao` | 3 e 2 | **Duas bases**, cada uma pela **alíquota do bem** (locação ou venda; imóvel pelo regime específico). Dedução de despesas com documento fiscal, **só na proporção das receitas que não geram crédito ao arrendatário** (art. 295, §§ 1º e 2º). |
| `arrend_fin_parcelas`, `arrend_fin_residual` | 2 e 1 | Parcelas a **valor presente** pela taxa dos encargos financeiros; valor residual garantido pela alíquota da venda do bem, **nunca abaixo do custo** (art. 297, § 3º). A captação só deduz das parcelas. |
| `consorcio` | 2 | Receita **no regime de caixa**; dedução da intermediação com documento fiscal e **individualização do consorciado** quando ele é do regime regular (art. 299, §§ 1º a 3º). |
| `gestao_recursos` | 1 | Totalidade das receitas de gestão e de administração de recursos, **sem dedução prevista** (arts. 302 e 303); o cotista é identificado quando o decreto manda (art. 306). |
| `arranjo_pagamento` | 3 | Remuneração bruta do arranjo e rendimento das contas de pagamento; deduz o **rendimento pago aos titulares das contas** (art. 310, § 5º). |
| `antecipacao_recebivel_arranjo` | 3 | Desconto da antecipação; deduz a **curva DI** pelo prazo e a perda no recebimento, com **saldo excedente** (art. 314). |
| `programa_fidelizacao` | 4 | Art. 219-A da LC 214 (LC 227): os pontos emitidos são a receita; deduz os valores pagos no resgate, o ressarcimento de pontos não utilizados e os pontos usados no fornecimento do próprio emissor (art. 315). |
| `mercado_organizado` | 1 | Valor da operação de fornecimento dos serviços, **sem dedução prevista** (art. 316); o adquirente é identificado conforme o art. 318. |
| `seguro` | 8 | Prêmios e cosseguro aceito **no regime de caixa**; deduz indenização paga (só quando o segurado **não** é do regime regular), restituição, intermediação, cosseguro cedido e a provisão do seguro resgatável (em **base agregada**). |
| `previdencia_complementar` | 11 | Contribuições no regime de caixa, com os rendimentos das aplicações que pagam benefícios **fora da base**, limitados às provisões técnicas (art. 320, § 3º). |
| `capitalizacao` | 9 | Arrecadação em caixa, mais a prescrição e as penalidades; deduz a provisão, os cancelamentos e a intermediação. |
| `plano_saude`, `plano_funerario`, `plano_pet` | 9 cada | A mesma estrutura (o funerário e o pet **remetem** aos arts. 330 a 343): contraprestação em caixa, receita financeira dos ativos garantidores **só na liquidação e na redução das provisões**, e as deduções de custo assistencial, reembolso, restituição, intermediação e administradora. |
| `ativo_virtual` | 1 | Valor do serviço, **sem dedução** (art. 326). |
| `resseguro` | sem componente | **Alíquota zero**, inclusive nos prêmios cedidos ao exterior (LC 214, art. 223, § 4º). |
| `intermediacao_financeira` | sem componente | O valor da operação, pela **mesma alíquota** do serviço intermediado (arts. 325 e 340); o crédito vai para o adquirente que a lei identificar. |
| `fgts`, `protecao_mutualista` | sem componente | Li só em parte o regime do FGTS (art. 308) e **não li** a proteção patrimonial mutualista (LC 227). Entram no domínio para a empresa poder dizer onde atua; o catálogo espera a leitura. |

### 3.3 Seguro, previdência e capitalização

A seguradora, a entidade de previdência (aberta e fechada) e a sociedade de capitalização entregam na DeRE, **no mínimo** (art. 324): a **identificação do segurado**, ou do **estipulante** quando os segurados não são identificados, com o valor do prêmio de cada um; a identificação do **participante** com a contribuição de cada um; e a do **titular, subscritor ou distribuidor** do título com a arrecadação. No **cosseguro** a obrigação é da **seguradora líder**, e no seguro de **apólice coletiva** é do **estipulante** (§ 1º).

A **receita financeira dos ativos garantidores** das provisões técnicas só entra na base **quando o ativo é liquidado ou resgatado** (o rendimento periódico conta como resgate parcial), considerando só o que foi recebido **a partir de 01/01/2027** (art. 319, I, b, e §§ 4º e 5º). No **seguro** ela entra **na proporção** dos prêmios de operações que não geram crédito ao segurado sobre o total dos prêmios. O ativo garantidor é o que está em conta individualizada, junto ao órgão regulador, para o registro de ativos garantidores (§ 4º).

A **indenização** de sinistro só é dedutível quando o segurado **não é contribuinte do regime regular**, só quando **efetivamente paga** no mês (sem provisão nem estimativa), líquida de salvados e ressarcimentos (art. 319, II, a, e § 6º). No cosseguro, o valor recuperado de sinistro entra na proporção do risco assumido por cada seguradora (§ 9º). A **intermediação** só deduz com documento fiscal do intermediário e, quando o segurado é do regime regular, **com a individualização dele na DeRE** (§ 7º); sem ela, a seguradora toma o crédito na parte não deduzida (§ 8º). O seguro **resgatável** deduz a parcela de prêmio que vira provisão, em **base agregada** (§ 10).

### 3.4 Plano de saúde, funerário e de animais

A base (art. 332) tem a contraprestação em caixa e a receita financeira dos ativos garantidores, que só entra quando há, **juntas**, a liquidação ou o resgate **e** a **redução das provisões técnicas** (o total do período contra o do período anterior, na forma da ANS). A dedução é do **custo assistencial** pago no mês: bens e serviços que a operadora adquire direto, **mais os reembolsos** a segurados e beneficiários (§ 5º), com documento fiscal; ficam de fora o fornecimento a alíquota zero (§ 8º) e o reembolso como receita de quem o recebe (§ 7º). A **corresponsabilidade cedida** conta como custo assistencial (§§ 9º e 10).

A operadora entrega na DeRE a **identificação do titular** pessoa física (o detentor principal do vínculo) e os valores de prêmios e contraprestações, **incluindo os dependentes** (art. 339). Nos **planos coletivos em que não há valor por titular**, informa o valor total do contrato, os titulares, a **data de nascimento** deles e dos dependentes, e a alocação segue os **coeficientes de faixa etária** do § 2º, II (0 a 18 anos: 0,17; 19 a 23: 0,21; 24 a 28: 0,25; 29 a 33: 0,29; 34 a 38: 0,33; 39 a 43: 0,38; 44 a 48: 0,42; 49 a 53: 0,50; 54 a 58: 0,67; 59 anos ou mais: 1,00). Nos planos coletivos **por adesão** com administradora de benefícios, a **administradora** responde pela informação (§ 3º). A **autogestão** sem fins lucrativos também entrega a DeRE, e um ato da RFB e do CGIBS pode **dispensá-la**, total ou parcialmente (art. 344, §§ 1º e 2º).

O **crédito do contratante** de plano de saúde para empregados (art. 238, parágrafo único; Decreto, art. 337) é do **lado do tomador** e fica no B0b-2; o B4 só **fornece** a informação que ele precisa (a individualização por titular, com o contratante).

### 3.5 Importação e exportação

**Importação** (LC 214, art. 231; Decreto, art. 328): o serviço financeiro importado paga a mesma alíquota do nacional, com **alíquota zero** quando o importador é do regime regular e teria crédito, e quando é instituição das seções I a V, mantida a dedução da despesa (§ 1º, II e III). Nos serviços **remunerados por margem**, a base leva um **fator de redução** que o ato conjunto da RFB e do CGIBS fixa por espécie de serviço: a **razão entre as deduções e as receitas** das operações no País cujo adquirente **não** é do regime regular nem pessoa jurídica de direito público, medida pela DeRE (§ 5º). Algumas deduções **não entram** nessa conta (as listadas no § 5º, I; no catálogo, é o campo `Considerada_No_Fator_Importacao`). Se a DeRE não estiver disponível, o fator usa outras informações (§ 6º). Para o plano de saúde, o art. 341 repete a ideia, "caso venha a ser permitida a importação".

**Exportação** (LC 214, art. 232; Decreto, art. 329): o serviço prestado a residente no exterior é exportação e fica **imune**. A entidade calcula a **proporção** da receita exportada sobre a receita total da seção e **reverte o efeito das deduções na mesma proporção** (§ 1º, I e III). **No seguro** (art. 269, XI) a reversão é **direta**: reverte-se a dedução das prestações a residentes no exterior (§ 1º, II). As deduções que correspondem à **aquisição de bens e serviços** geram **crédito** no período seguinte, na proporção do que foi revertido (§ 2º). Para o **plano de saúde**, a exportação, se vier a existir, **não é tributável** e as despesas ligadas ao contrato **não são dedutíveis** (art. 342).

### 3.6 A alíquota

Em **2026** a CBS dos serviços financeiros é de **0,9%** (Decreto, art. 480, I; é a alíquota de teste que `Cad_Aliquota` já guarda), e a regra da soma só vale de 2027 em diante. De 2027 a 2033, a lei fixa a **soma** das alíquotas de IBS e CBS dos serviços financeiros: **10,85% em 2027 e 2028; 11,00% em 2029; 11,15% em 2030; 11,30% em 2031; 11,50% em 2032; 12,50% em 2033**, e de **2034 em diante a de 2033** (LC 214, arts. 189 e 233, redação da LC 227). A soma incide sobre o valor **sem IBS, CBS e ISS** (§ 9º), e a CBS e o IBS são divulgados depois (§ 6º), na **proporção das referências** (art. 189, § 2º). Quando o serviço também sofre **ISS**, a soma cai: **2,0 p.p. em 2027 e 2028; 1,8 em 2029; 1,6 em 2030; 1,4 em 2031; 1,2 em 2032** (§ 10; de 2033 em diante a lei não prevê redução). O **resseguro** tem alíquota zero (art. 223, § 4º). O **plano de saúde** e o **funerário** pagam a alíquota de referência de cada ente **reduzida em 60%** (art. 237), e o de **animais domésticos reduzida em 30%** e **sem crédito para o adquirente** (art. 243). No **arrendamento operacional** e no **valor residual** do financeiro, a alíquota é a **do bem** (locação ou venda).

### 3.7 O que sei da DeRE por fonte secundária

O decreto trata a DeRE como obrigação própria (Título II, Capítulo II) mas **não traz o leiaute**. Por fontes **secundárias, não oficiais**, o leiaute tem eventos de **tabelas** (cadastro do participante, mapeamento de conta, ativos garantidores: os D-1001, D-1011 e D-1106 que o dicionário já cita), eventos **periódicos** (aferição e fechamento do mês, com prazo no dia 15 do mês seguinte, segundo essas fontes) e eventos **transacionais** (a partir de 01/01/2027), e um pacote que já passou pelas versões 1.1.0, 1.2.0 e 1.3.0 (esta com o Ato Técnico 6, de 28/09/2026). **Não li o manual oficial nem a Tabela 12.** Por isso as entidades de movimento desta proposta guardam **o que a lei manda saber**, não o formato exato do arquivo; quando você mandar o manual (Q198-12), eu confiro campo a campo e ajusto.

## 4. Achados

**4.1 A fórmula do decreto serve para todas as bases, mas só vale por inteiro para as que têm dedução.** O art. 274, § 1º, separa os fornecimentos **sem** dedução (regra geral do art. 13, § 2º) e **com** dedução (a fórmula "por dentro"). Como a fórmula com dedução igual a zero dá o mesmo resultado da regra geral, o dicionário usa **uma conta só**, e a base sem dedução (ativos virtuais) é um caso particular.

**4.2 O decreto não tem o redutor que o dicionário guarda.** A revisão 8 registrou que a base nos regimes específicos é "flutuante, por margem", com a fórmula `(receita bruta agregada − deduções permitidas acumuladas) × redutor`, e a D-N273 (20/10/2026) **manteve o redutor** como percentual que reduz a base, variável por `codTrib` e por período, e disse que ele "não é trocado pela fórmula por dentro". O decreto (arts. 274, § 2º, e 584) calcula a base **por dentro, sem redutor**; o único **fator de redução** que ele conhece nos serviços financeiros é o da **importação**, por margem presumida, fixado em ato conjunto (art. 328, § 5º; art. 341 para a saúde). **Não mexo no que você decidiu.** A proposta calcula a aferição pelo decreto **ao lado** do redutor, que fica como está, e pergunto duas coisas: a você (Q198-3) se é isso mesmo, e ao contador (C233) se o redutor tem **contrapartida legal** que eu não achei.

**4.3 Em 2026 o PIS e a COFINS saem da base aferida.** O art. 584 (só para 2026, seção com dedução) acrescenta `− PIS − COFINS` ao numerador da fórmula. A D-N273 já tratava a fórmula do art. 584 como "parâmetro anual". Na aferição isso é **um campo** (`Valor_Pis_Cofins_Periodo`), preenchido só em 2026 e zero depois.

**4.4 Na exportação do seguro a reversão é direta.** Nas bases de crédito, câmbio, valores mobiliários, securitização, faturização e nas demais, a reversão é **proporcional** (receita exportada sobre a receita total). No **seguro** o art. 329, § 1º, II, manda reverter **a dedução das prestações a residentes no exterior**, sem proporção. A aferição ganha o campo `Valor_Deducao_Direta_Exportacao`, que só o seguro usa.

**4.5 Base negativa e perda excedente são saldos diferentes e cabem na mesma entidade.** A base negativa (art. 278) dura **cinco anos**, vale para **toda** base e se abate só da **mesma base** (art. 273, § 3º, lido com o art. 278). A perda excedente (LC 214, arts. 193, § 3º, e 219, § 3º) vale **só** para securitização, faturização e recebíveis de arranjos, **sem prazo na lei**. Têm em comum o fato de nascerem de uma aferição e serem abatidos em outra, por valor, sem atualização. Por isso a proposta tem **uma entidade de saldo** com `Tipo_Saldo`, e a data limite só vale para a base negativa.

**4.6 A alíquota de duas bases não é a soma.** O arrendamento operacional e o valor residual do financeiro usam a **alíquota do bem** (art. 201, I, a, b e d). Por isso o arrendamento tem **quatro bases** e `Cad_Regime_Aliquota_Soma` tem a forma `aliquota_do_bem`, em que o Motor lê a alíquota da locação ou da venda do bem e a linha não leva número.

**4.7 O decreto traz quatro componentes que a LC 214 não tem, e a LC revogou um que o decreto ainda cita.** Só o decreto traz: o **fornecimento acessório** das operações de crédito (art. 286, §§ 9º e 10), a **captação** do arrendamento financeiro limitada às parcelas (art. 297, § 4º), e o **excedente de receita financeira sobre as provisões** na previdência (art. 320, § 5º) e na capitalização (art. 323, § 11). Em sentido inverso, a LC 227 **revogou** a dedução da **depreciação** do bem arrendado (art. 201, II, c), mas o decreto ainda diz, no art. 295, § 3º, que ela "implica vedação" do crédito. Vão ao contador (C234).

**4.8 O B4 depende de ligar o `codTrib` ao componente.** A linha mensal que o usuário informa (`Mov_Dere_Linha_Mes`) tem o `codTrib` da Tabela 11, que diz em qual **rubrica da DeRE** o valor entra, mas o dicionário não diz **a qual componente legal** a rubrica corresponde. Sem isso a aferição não sabe se um valor informado é receita, dedução ou item fora da base. A proposta cria o campo opcional `ID_Componente_Base_Regime` em `Cad_Cod_Trib_Dere`; a carga da Tabela 11 é que o preenche.

**4.9 Seguradora e previdência não têm tipo próprio de regime.** `Tipo_Regime_Especifico` tem instituição financeira, saúde, funerário, pet, prognóstico, cartão, turismo e outros, e **não tem seguro, previdência nem capitalização**. A LC 214 trata a seguradora como serviço financeiro (art. 182, XI a XIV). Por **leitura minha**, entram como `instituicao_financeira`, e o que distingue cada uma é a **base** (`Cad_Participante_Regime_Base`). Não acrescento valor ao tipo. Se você preferir um valor por segmento, é uma linha na carga e um texto de campo (Q198-11).

## 5. Proposta

### 5.1 Dois domínios novos

Os dois entram em `Cad_Classe_Sistema` (domínio aberto: valor novo é carga, nunca mudança de estrutura; `Codigo` com até 30 caracteres).

**`base_regime_especifico`** tem **23 valores**, um por base de cálculo da lei: crédito, câmbio e títulos; securitização e faturização; arrendamento operacional (contraprestações e alienação, duas bases); arrendamento financeiro (parcelas e valor residual, duas bases); consórcio; gestão de recursos; arranjos de pagamento; antecipação de recebíveis de arranjos; programas de fidelização; mercados organizados; seguro; resseguro; previdência complementar; capitalização; intermediação; ativos virtuais; FGTS; proteção mutualista; plano de saúde; plano funerário; plano de animais. A lista com o fundamento de cada um está no Anexo B.1. Quando a lei criar outra base, é uma linha de carga.

**`tipo_relacao_dere`** tem **11 valores**, os papéis da pessoa identificada na DeRE: segurado, estipulante, participante de previdência, titular, subscritor e distribuidor de capitalização, titular de plano de saúde, consorciado, cotista de fundo, adquirente de serviço de mercado e tomador de outro serviço financeiro (Anexo B.2).

### 5.2 As onze entidades

| Entidade | Para quê | Vigência | Campos |
|---|---|---|---|
| `Cad_Participante_Regime_Base` | Em quais bases de cálculo do regime o participante atua, com vigência. Uma linha por regime do participante e base. | sim | 9 |
| `Cad_Componente_Base_Regime` | Catálogo legal do que entra na base de cada regime (receita), do que se deduz e do que não integra a base, com as condições de cada item. Substitui o nome Cad_Deducao_Regime_Especifico do documento 70. | sim | 23 |
| `Cad_Regime_Aliquota_Soma` | A regra legal de alíquota do regime, com vigência: a soma de IBS e CBS (art. 233), a redução sobre a referência (saúde, funerário e pet) ou a alíquota zero. | sim | 12 |
| `Cad_Coeficiente_Rateio_Plano_Saude` | Os dez coeficientes por faixa etária que o decreto manda usar para repartir o valor de um plano coletivo sem valor por titular (art. 339, § 2º, II). | sim | 10 |
| `Mov_Regime_Especifico_Afericao` | A aferição mensal de uma base do regime: receitas contra deduções, base negativa, base final e débito de CBS e IBS. Uma linha por empresa, mês e base. | não | 33 |
| `Mov_Regime_Especifico_Saldo_Dedutivel` | O saldo que uma aferição deixa para os meses seguintes: a base negativa (cinco anos, sem atualização) e a perda que passou do valor tributável. | não | 10 |
| `Mov_Regime_Especifico_Saldo_Utilizacao` | O uso de um saldo numa aferição posterior. | não | 7 |
| `Mov_Dere_Individualizacao` | O valor da operação por pessoa que a lei manda informar na DeRE: segurado, participante, titular, cotista, consorciado e outros. Uma linha por empresa, mês, base, pessoa e relação. | não | 20 |
| `Mov_Dere_Individualizacao_Dependente` | Os dependentes do titular na alocação por coeficiente de um plano coletivo. | não | 6 |
| `Mov_Dere_Ativo_Garantidor_Mes` | O ativo que garante a provisão técnica e o que ele rendeu no mês, para a receita financeira tributada na liquidação ou no resgate (evento D-1106, só por fonte secundária). | não | 14 |
| `Mov_Dere_Deducao_Documento` | O documento fiscal que comprova uma dedução do regime, com a pessoa individualizada quando a lei exige. | não | 11 |

Nas quatro com vigência valem as convenções da Fase 0: `ID_X` é a identidade, `ID_X_Versao` a chave da versão, e `Vigencia_Inicio`, `Vigencia_Fim` (31/12/9999 quando em aberto) e `Motivo_Vigencia` fecham cada linha. Nos sete movimentos o que for **calculado** é gravado na própria linha (Q96-17), e o que muda de significado com o tempo (alíquota, o adquirente ser do regime regular) é **gravado no momento**.

#### `Cad_Participante_Regime_Base` (Contabilidade & Fiscal, com vigência, 9 campos)

Em quais bases de cálculo do regime o participante atua, com vigência. Uma linha por regime do participante e base.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante_Regime_Base` | identificador | Chave. |
| `ID_Participante_Regime_Base_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Participante_Regime_Base_Versao). Fase 0, seção 2. |
| `ID_Regime_Especifico` | referência (Cad_Participante_Regime_Especifico) | O regime do participante (D-1001). Identidade, junto com a base. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) | A base de cálculo em que atua. Identidade. Uma seguradora de saúde e vida, por exemplo, tem linhas em seguro, previdência e plano de saúde. |
| `Dispensa_Dere` | enumeração {nenhuma, parcial, total} | Dispensa de entrega da DeRE por ato da RFB e do CGIBS (art. 344, § 2º, para autogestão; outras por ato). Padrão nenhuma. O ERP só avisa. |
| `Fundamento_Dispensa` | texto, opcional | O ato que dispensa. Obrigatório quando a dispensa não é nenhuma (aviso). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Componente_Base_Regime` (Contabilidade & Fiscal, com vigência, 23 campos)

Catálogo legal do que entra na base de cada regime (receita), do que se deduz e do que não integra a base, com as condições de cada item. Substitui o nome Cad_Deducao_Regime_Especifico do documento 70.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Componente_Base_Regime` | identificador | Chave. |
| `ID_Componente_Base_Regime_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Componente_Base_Regime_Versao). Fase 0, seção 2. |
| `Codigo` | código (até 30) --- identidade | Estável, em minúsculas, com o prefixo da base (por exemplo, seg_indenizacao). |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) | A base em que o componente vale. |
| `Descricao` | texto | O que a lei diz, em palavras do dicionário. |
| `Natureza` | enumeração {receita, deducao, nao_integra_base} | Receita compõe a base; dedução a reduz; nao_integra_base é o que a lei tira expressamente da base (rendimentos de aplicações, por exemplo). |
| `Regime_Caixa` | booleano | Entra ou sai só no efetivo recebimento ou pagamento. |
| `Exige_Documento_Fiscal_Idoneo` | booleano | A dedução só vale com documento fiscal idôneo (D-N272). O ERP avisa quando a linha não tem documento. |
| `Exige_Individualizacao_Destinatario` | booleano | Quando o adquirente é contribuinte do regime regular, a dedução depende de ele estar individualizado na DeRE (Decreto, arts. 299, § 2º, 319, § 7º, 323, § 5º, e 325, §§ 2º e 3º). |
| `Limitada_A_Receita_Vinculada` | booleano | A dedução só vale para a receita a que está ligada (Decreto, art. 273, § 3º); vale para todas as deduções, e o campo existe para a carga marcar a exceção, se houver. |
| `Rateio_Por_Natureza_Receita` | booleano | Despesa de captação rateada entre as naturezas de receita (LC 214, art. 202; Decreto, art. 277). |
| `Admite_Saldo_Excedente` | booleano | O que passa do valor tributável do período fica como saldo para os períodos seguintes (LC 214, arts. 193, § 3º, e 219, § 3º). |
| `Base_Agregada` | booleano | Dedução calculada sobre o conjunto da carteira (provisões de seguro resgatável e de previdência). |
| `Restringe_Adquirente_Nao_Regular` | booleano | Vale só para operações cujo adquirente não é contribuinte do regime regular (indenização de seguro; captação e despesa do arrendamento operacional). |
| `Considerada_No_Fator_Importacao` | booleano, opcional | Só nas deduções: se entra no fator de redução da importação de serviço financeiro (Decreto, art. 328, § 5º). Falso nas listadas no inciso I; vazio nas receitas. |
| `Condicao_Texto` | texto, opcional | A condição que o Motor mostra ao usuário (por exemplo, a reversão de provisão só entra se a provisão foi deduzida antes). |
| `Origem_Regra` | enumeração {lei, decreto, ato_conjunto} | De onde vem o componente. O que só o Decreto traz vai para o contador. |
| `Fundamento_Legal` | texto | Os artigos, da LC e do Decreto. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Regime_Aliquota_Soma` (Contabilidade & Fiscal, com vigência, 12 campos)

A regra legal de alíquota do regime, com vigência: a soma de IBS e CBS (art. 233), a redução sobre a referência (saúde, funerário e pet) ou a alíquota zero.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regime_Aliquota_Soma` | identificador | Chave. |
| `ID_Regime_Aliquota_Soma_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Regime_Aliquota_Soma_Versao). Fase 0, seção 2. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico), opcional | Vazio: a linha vale para todas as bases de serviço financeiro sem regra própria (art. 189). Preenchido: regra própria da base, que vence a linha geral. |
| `Forma_Fixacao` | enumeração {soma_fixa, reducao_sobre_referencia, aliquota_do_bem} | soma_fixa: a lei fixa a soma de IBS e CBS. reducao_sobre_referencia: a alíquota é a de referência de cada ente menos um percentual. aliquota_do_bem: a base usa a alíquota da locação ou da venda do bem (arrendamento operacional e valor residual); o Motor lê a alíquota do bem, e os números desta linha ficam vazios. |
| `Soma_Aliquotas` | número, opcional | A soma de IBS e CBS, em pontos percentuais, sobre o valor sem IBS, CBS e ISS (art. 233, § 9º). Só em soma_fixa. |
| `Percentual_Reducao_Referencia` | número, opcional | 60 na saúde e no funerário, 30 no pet. Só em reducao_sobre_referencia. |
| `Reducao_Soma_Com_Iss_Pontos` | número, opcional | Pontos percentuais tirados da soma quando o serviço também sofre ISS (art. 233, § 10). Vazio onde a lei não reduz. |
| `Fundamento_Legal` | texto | O artigo que fixa o número. |
| `Situacao_Dado` | enumeração {provisorio, validado} | Provisória até o contador validar; a CBS e o IBS publicados podem diferir (art. 233, § 6º). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Coeficiente_Rateio_Plano_Saude` (Contabilidade & Fiscal, com vigência, 10 campos)

Os dez coeficientes por faixa etária que o decreto manda usar para repartir o valor de um plano coletivo sem valor por titular (art. 339, § 2º, II).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Coeficiente_Rateio` | identificador | Chave. |
| `ID_Coeficiente_Rateio_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Coeficiente_Rateio_Versao). Fase 0, seção 2. |
| `Idade_Inicial` | número | Primeira idade da faixa, em anos completos. |
| `Idade_Final` | número, opcional | Última idade da faixa; vazia na faixa de 59 anos ou mais. |
| `Coeficiente` | número | O coeficiente de alocação (0,17 a 1). |
| `Fundamento_Legal` | texto | Decreto 12.955, art. 339, § 2º, II, alíneas a a j. |
| `Situacao_Dado` | enumeração {provisorio, validado} | Provisório até o contador validar. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Mov_Regime_Especifico_Afericao` (Contabilidade & Fiscal, sem vigência, 33 campos)

A aferição mensal de uma base do regime: receitas contra deduções, base negativa, base final e débito de CBS e IBS. Uma linha por empresa, mês e base.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Afericao` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | Identidade. |
| `ID_Periodo_Referencia` | referência (Cad_Periodo_Fechamento, ID_Bloco = contabilidade) --- identidade | Identidade. O mês da aferição. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) --- identidade | Identidade. A base de cálculo aferida. |
| `Valor_Faturamento_Bruto` | número | Calculado: soma dos valores base das linhas de receita da base (Mov_Dere_Linha_Mes), como o usuário informou, já com IBS e CBS (Decreto, art. 274, § 2º). |
| `Valor_Deducoes_Previstas` | número | Calculado: soma das deduções da base. Só as deduções do catálogo; a diferença com a conta aparece na conferência da linha. |
| `Valor_Iss_Operacao` | número | O ISS devido no fornecimento, informado pelo usuário. Zero quando a base não sofre ISS. |
| `Valor_Pis_Cofins_Periodo` | número | Só em 2026 (Decreto, art. 584): o PIS e a COFINS apurados no período para a base, que saem do valor aferido. Zero de 2027 em diante. Parâmetro anual (D-N273). |
| `Aliquota_Ibs_Aplicada` | número | Gravada na aferição: a alíquota do IBS do mês (Cad_Aliquota da base, ou a soma do art. 233 repartida pela proporção das referências). |
| `Aliquota_Cbs_Aplicada` | número | Idem, para a CBS. |
| `Valor_Base_Calculo` | número | Calculado: [(Faturamento bruto − receita de exportação) − (deduções − reversão) − ISS − PIS e COFINS (só 2026)] ÷ (1 + alíquota do IBS + alíquota da CBS) (Decreto, arts. 274, § 2º, e 584). Sem dedução prevista na base, o resultado é o do art. 13, § 2º. Pode ficar negativo; não leva Com_Sinal (o sufixo vale só para a ECF, D-N326). Leitura minha da exportação: contador, C233. |
| `Valor_Base_Negativa_Gerada` | número | Calculado: o valor negativo da base do mês, que vira saldo (Mov_Regime_Especifico_Saldo_Dedutivel). Zero quando a base é positiva. |
| `Valor_Saldo_Base_Negativa_Utilizado` | número | Calculado: soma das utilizações de base negativa neste mês. Não passa da base positiva (aviso). |
| `Valor_Perda_Excedente_Gerada` | número | Calculado: a perda de crédito que passou do valor tributável do mês, nas bases que admitem saldo (securitização, faturização e recebíveis de arranjos). |
| `Valor_Saldo_Perda_Utilizado` | número | Calculado: soma das utilizações de perda excedente neste mês. |
| `Valor_Base_Final` | número | Calculado: base do mês menos as utilizações de base negativa e de perda excedente; nunca abaixo de zero. |
| `Valor_Cbs_Debito` | número | Calculado: base final vezes a alíquota da CBS. |
| `Valor_Ibs_Debito` | número | Calculado: base final vezes a alíquota do IBS. |
| `Valor_Receita_Exportacao` | número | Parte da receita que é exportação de serviço financeiro (imune; LC 214, art. 232). |
| `Proporcao_Exportacao` | número | Calculado: receita de exportação sobre a receita total da base. |
| `Valor_Deducao_Direta_Exportacao` | número, opcional | Só na base de seguro: a dedução ligada às prestações a residentes no exterior, informada pelo usuário (Decreto, art. 329, § 1º, II). Vazio nas demais bases, que usam a proporção. |
| `Valor_Reversao_Deducoes_Exportacao` | número | Calculado: nas bases de crédito, câmbio, valores mobiliários, securitização, faturização, arrendamento e demais, as deduções vezes a proporção de exportação; no seguro, a dedução direta. O efeito dessa parte das deduções é revertido (LC 214, art. 232, § 1º; Decreto, art. 329, § 1º). |
| `Valor_Provisoes_Tecnicas_Periodo` | número, opcional | Total das provisões técnicas no fim do período; só nos planos de saúde, para a regra da receita financeira liquidada. |
| `Valor_Provisoes_Tecnicas_Anterior` | número, opcional | Total das provisões técnicas no período imediatamente anterior. |
| `Valor_Total_Individualizado` | número | Calculado: soma de Valor_Operacao das individualizações da base no mês. |
| `Valor_Diferenca_Individualizacao` | número | Calculado: total individualizado menos a receita da base. Só avisa. |
| `Possui_Diferenca_Individualizacao` | booleano | Ligado quando a diferença não é zero e a base exige individualização. |
| `Tem_Parametro_Provisorio` | booleano | Verdadeiro se algum componente ou alíquota usado está provisório. |
| `Situacao` | enumeração {em_elaboracao, calculada, fechada} | fechada é a confissão do valor do débito no fechamento mensal da DeRE. |
| `Data_Hora_Calculo` | data/hora, opcional | Quando o ERP calculou. |
| `ID_Escrituracao_Arquivo` | referência (Mov_Escrituracao_Arquivo), opcional | O arquivo da DeRE que levou esta aferição, com o recibo. |
| `ID_Usuario_Fechamento` | referência (Cad_Usuario), opcional | Quem fechou. |
| `Data_Hora_Fechamento` | data/hora, opcional | Quando fechou. |

#### `Mov_Regime_Especifico_Saldo_Dedutivel` (Contabilidade & Fiscal, sem vigência, 10 campos)

O saldo que uma aferição deixa para os meses seguintes: a base negativa (cinco anos, sem atualização) e a perda que passou do valor tributável.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Saldo` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) | A base do saldo; o saldo só abate a mesma base (Decreto, art. 273, § 3º, lido com o art. 278). |
| `Tipo_Saldo` | enumeração {base_negativa, perda_excedente} | base_negativa: Decreto, arts. 278 e 333. perda_excedente: LC 214, arts. 193, § 3º, e 219, § 3º. |
| `ID_Afericao_Origem` | referência (Mov_Regime_Especifico_Afericao) | A aferição que gerou o saldo. |
| `Valor_Original` | número | O valor gerado, sem atualização. |
| `Valor_Utilizado` | número | Calculado: soma das utilizações. |
| `Valor_Saldo` | número | Calculado: original menos utilizado. |
| `Data_Limite_Aproveitamento` | data, opcional | Base negativa: cinco anos a partir do último dia útil do período (parâmetro com vigência). Vazia na perda excedente, que a lei não limita. |
| `Situacao` | enumeração {aberto, esgotado, expirado} | expirado: passou a data limite com saldo. |

#### `Mov_Regime_Especifico_Saldo_Utilizacao` (Contabilidade & Fiscal, sem vigência, 7 campos)

O uso de um saldo numa aferição posterior.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Saldo_Utilizacao` | identificador | Chave. |
| `ID_Saldo` | referência (Mov_Regime_Especifico_Saldo_Dedutivel) | O saldo usado. |
| `ID_Afericao_Destino` | referência (Mov_Regime_Especifico_Afericao) | A aferição que abateu o saldo. |
| `Valor_Utilizado` | número | Quanto abateu. Não passa do saldo nem da base positiva (aviso). |
| `Origem_Alocacao` | enumeração {sugerida_mais_antiga, manual} | A lei diz "poderá deduzir"; o ERP sugere o saldo mais antigo primeiro e o usuário pode trocar. |
| `ID_Usuario_Informacao` | referência (Cad_Usuario) | Quem confirmou. |
| `Data_Hora_Informacao` | data/hora | Quando confirmou. |

#### `Mov_Dere_Individualizacao` (Contabilidade & Fiscal, sem vigência, 20 campos)

O valor da operação por pessoa que a lei manda informar na DeRE: segurado, participante, titular, cotista, consorciado e outros. Uma linha por empresa, mês, base, pessoa e relação.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Dere_Individualizacao` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | Identidade. |
| `ID_Periodo_Referencia` | referência (Cad_Periodo_Fechamento, ID_Bloco = contabilidade) --- identidade | Identidade. O mês. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) --- identidade | Identidade. |
| `ID_Participante` | referência (Cad_Participante) --- identidade | A pessoa identificada. |
| `ID_Tipo_Relacao` | referência (Cad_Classe_Sistema, domínio = tipo_relacao_dere) --- identidade | O papel da pessoa (segurado, titular de plano de saúde e os demais do domínio). |
| `ID_Participante_Contratante` | referência (Cad_Participante), opcional | O estipulante da apólice coletiva ou o contratante do plano coletivo. É por ele que o empregador identifica o crédito do plano de saúde dos empregados (B0b-2). |
| `Numero_Contrato` | código (até 60), opcional | Apólice, contrato, título ou plano. |
| `Papel_Cosseguro` | enumeração {lider, aceitante}, opcional | No cosseguro, quem individualiza é a seguradora líder (Decreto, art. 324, § 1º). Vazio fora do cosseguro. |
| `Valor_Operacao` | número | O prêmio, a contribuição, a arrecadação ou a contraprestação da pessoa no mês. |
| `Valor_Deducao_Vinculada` | número, opcional | A dedução (intermediação) ligada a esta pessoa, quando o componente exige individualização. |
| `Valor_Cbs_Equivalente` | número, opcional | A CBS que corresponde à operação, para o crédito do adquirente (LC 214, art. 190). Vazio quando o adquirente não toma crédito. |
| `Valor_Ibs_Equivalente` | número, opcional | Idem, para o IBS. |
| `Adquirente_Regime_Regular` | booleano | Gravado no momento: o adquirente é contribuinte do regime regular (lido de Cad_Participante_Qualificacao_Cbs e do perfil fiscal). Decide a dedução da intermediação e a indenização do seguro. |
| `Adquirente_Direito_Publico` | booleano | Gravado no momento: pessoa jurídica de direito público (entra na conta do fator de redução da importação, art. 328, § 5º). |
| `Origem_Valor` | enumeração {individual, alocado_por_coeficiente, alocado_proporcional} | Plano coletivo sem valor por titular: alocado_por_coeficiente (faixa etária). Contrato sem individualização: alocado_proporcional. |
| `Data_Nascimento_Considerada` | data, opcional | Gravada na alocação por coeficiente, para a conta poder ser refeita. |
| `ID_Coeficiente_Rateio` | referência (Cad_Coeficiente_Rateio_Plano_Saude), opcional | A faixa usada no titular. |
| `ID_Usuario_Informacao` | referência (Cad_Usuario) | Quem informou. |
| `Data_Hora_Informacao` | data/hora | Quando informou. |

#### `Mov_Dere_Individualizacao_Dependente` (Contabilidade & Fiscal, sem vigência, 6 campos)

Os dependentes do titular na alocação por coeficiente de um plano coletivo.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Individualizacao_Dependente` | identificador | Chave. |
| `ID_Dere_Individualizacao` | referência (Mov_Dere_Individualizacao) | A linha do titular. |
| `ID_Dependente` | referência (Cad_Participante_Dependente) | O dependente. A mesma entidade do REINF (Mov_Reinf_Rendimento_Plano_Saude_Dependente). |
| `Data_Nascimento_Considerada` | data | Gravada na alocação. |
| `ID_Coeficiente_Rateio` | referência (Cad_Coeficiente_Rateio_Plano_Saude) | A faixa do dependente. |
| `Valor_Alocado` | número | A parte do valor do contrato que cabe ao dependente. |

#### `Mov_Dere_Ativo_Garantidor_Mes` (Contabilidade & Fiscal, sem vigência, 14 campos)

O ativo que garante a provisão técnica e o que ele rendeu no mês, para a receita financeira tributada na liquidação ou no resgate (evento D-1106, só por fonte secundária).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Ativo_Garantidor_Mes` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | Identidade. |
| `ID_Periodo_Referencia` | referência (Cad_Periodo_Fechamento, ID_Bloco = contabilidade) --- identidade | Identidade. |
| `ID_Conta_Contabil` | referência (Cad_Conta_Contabil) --- identidade | A conta do ativo. |
| `Identificacao_Ativo` | texto (60) --- identidade | O código do título, do fundo ou da aplicação, como a empresa o identifica. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) | A base cuja provisão o ativo garante (seguro, previdência, capitalização ou plano de saúde). |
| `Valor_Saldo_Inicial` | número | Saldo no começo do mês. |
| `Valor_Rendimento_Periodico` | número | Rendimentos periódicos recebidos; contam como resgate parcial. |
| `Valor_Variacao_Mensal` | número | Variação do valor no mês. |
| `Valor_Principal_Liquidado` | número | Principal liquidado ou resgatado. |
| `Valor_Rendimento_Liquidacao` | número | Rendimento na liquidação ou no resgate. |
| `Valor_Saldo_Final` | número | Calculado: saldo inicial mais variação menos principal liquidado. |
| `Proporcao_Premios_Sem_Credito` | número, opcional | Só na base de seguro: prêmios de operações que não geram crédito ao segurado sobre o total dos prêmios do período (Decreto, art. 319, I, b). Vazio nas demais bases. |
| `Valor_Apurado` | número | Calculado: rendimentos periódicos mais rendimento na liquidação, vezes a proporção no seguro. O usuário leva este valor à linha da DeRE da receita financeira; só avisa se diferente. |

#### `Mov_Dere_Deducao_Documento` (Contabilidade & Fiscal, sem vigência, 11 campos)

O documento fiscal que comprova uma dedução do regime, com a pessoa individualizada quando a lei exige.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Dere_Deducao_Documento` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa. |
| `ID_Periodo_Referencia` | referência (Cad_Periodo_Fechamento, ID_Bloco = contabilidade) | O mês. |
| `ID_Componente_Base_Regime` | referência (Cad_Componente_Base_Regime) | A dedução do catálogo. |
| `ID_Documento_Fiscal` | referência (Mov_Documento_Fiscal), opcional | O documento que comprova. Vazio quando o comprovante não está no ERP (reembolso a beneficiário); nesse caso vale a descrição. |
| `Descricao_Comprovante` | texto, opcional | O comprovante, quando não há documento no ERP. Obrigatória sem documento (aviso). |
| `Valor_Deduzido` | número | A parte do documento que entra como dedução. |
| `ID_Participante_Destinatario` | referência (Cad_Participante), opcional | Quando o componente exige individualização, o adquirente a quem a dedução se liga. |
| `Documento_Idoneo_No_Registro` | booleano, opcional | Gravado no momento: a situação de idoneidade do documento (Situacao_Idoneidade_Federal). Vazio sem documento. |
| `ID_Usuario_Informacao` | referência (Cad_Usuario) | Quem informou. |
| `Data_Hora_Informacao` | data/hora | Quando informou. |

### 5.3 O que muda em entidades que já existem

| Entidade | Mudança |
|---|---|
| `Cad_Cod_Trib_Dere` | **+ `ID_Componente_Base_Regime`** (opcional): o componente do catálogo a que o `codTrib` pertence. É assim que a linha mensal informada entra na base certa da aferição. |
| `Cad_Aliquota` | **+ `ID_Base_Regime`** (opcional): a base a que a CBS ou o IBS publicado para o regime se aplica. |
| `Cad_Classe_Sistema` | O campo `Dominio` ganha os valores **`base_regime_especifico` e `tipo_relacao_dere`** (texto do campo, sem campo novo). |
| `Cad_Participante_Regime_Especifico.Tipo_Regime_Especifico` | **Só texto:** seguradora, entidade de previdência e sociedade de capitalização entram como `instituicao_financeira` (leitura minha, seção 4.9); a base distingue. |
| `Cad_Redutor_Base_Dere` | **Só texto:** o redutor continua como está (D-N273); o decreto só conhece "fator de redução" na importação (art. 328, § 5º), e a aferição do B4 não usa o redutor (Q198-3). |
| `Cad_Obrigacao_Acessoria` e `Cad_Parametro_Legal_Ibs_Cbs` | **Só carga:** a obrigação `DERE` e o parâmetro `prazo_base_negativa_regime_anos` (cinco anos). |

### 5.4 Como a aferição é calculada

O Motor faz a aferição de uma base, em um mês, nesta ordem. O ERP **calcula, grava e avisa; não bloqueia**.

1. **Junta as linhas do mês.** Lê `Mov_Dere_Linha_Mes` da empresa e do mês (o valor que o usuário informou, Q96-1), chega ao componente pelo `codTrib` (`Cad_Cod_Trib_Dere.ID_Componente_Base_Regime`) e soma as linhas de **receita** em `Valor_Faturamento_Bruto` e as de **dedução** em `Valor_Deducoes_Previstas`. Linha sem componente fica fora da conta e **gera aviso**. As deduções por documento (`Mov_Dere_Deducao_Documento`) entram na mesma soma.
2. **Grava a alíquota.** Lê `Cad_Regime_Aliquota_Soma` da base e do mês (a base própria vence a regra geral) e as alíquotas publicadas em `Cad_Aliquota` (com `ID_Base_Regime`), e grava `Aliquota_Ibs_Aplicada` e `Aliquota_Cbs_Aplicada`. Se a soma das duas não bate com a soma legal, **avisa**. Nas bases `aliquota_do_bem`, lê a alíquota da locação ou da venda do bem. **Em 2026** não há linha de soma: vale a alíquota de teste de `Cad_Aliquota` (CBS 0,9%, Decreto, art. 480, I).
3. **Separa a exportação.** Com `Valor_Receita_Exportacao`, calcula `Proporcao_Exportacao` e `Valor_Reversao_Deducoes_Exportacao` (proporcional; no seguro, a dedução direta informada).
4. **Calcula a base**: `[(faturamento bruto − receita de exportação) − (deduções − reversão) − ISS − PIS e COFINS (só 2026)] ÷ (1 + alíquota do IBS + alíquota da CBS)`. O resultado **pode ser negativo**.
5. **Gera ou usa saldo.** Base negativa vira linha de saldo `base_negativa` com data limite de cinco anos; perda que passa do valor tributável, nas bases que admitem saldo, vira `perda_excedente`. Utilizações de saldo anteriores são abatidas e gravadas em `Mov_Regime_Especifico_Saldo_Utilizacao` (a sugestão é o saldo mais antigo, e o usuário troca).
6. **Fecha a base final** (nunca abaixo de zero) e calcula `Valor_Cbs_Debito` e `Valor_Ibs_Debito`.
7. **Confere a individualização.** Soma `Mov_Dere_Individualizacao` da base e do mês, compara com a receita e liga `Possui_Diferenca_Individualizacao` se houver diferença onde a lei exige individualizar.
8. **Marca o que é provisório.** `Tem_Parametro_Provisorio` fica ligado se algum componente ou alíquota usado ainda não foi validado pelo contador.
9. **Fecha.** `Situacao` passa de `em_elaboracao` a `calculada` e a `fechada`; `fechada` é a **confissão do débito** no fechamento mensal da DeRE, ligada ao arquivo (`ID_Escrituracao_Arquivo`).

### 5.5 Aferição, apuração e pagamento

O B4 entrega o **débito de CBS e de IBS por base e mês**. O que acontece depois **não é do B4**: a compensação com créditos e o pagamento seguem no espelho da apuração (`Mov_Cbs_Apuracao_Espelho`) e na Plataforma, e o split payment só começa em 2028 (D-N282). O ERP **não gera guia própria** de regime específico até um ato dizer como (Q198-10).

## 6. Regras de texto: o que o Motor avisa

Nenhuma regra bloqueia; todas gravam o aviso na linha e mostram a mensagem ao usuário (D-N284 e a decisão de 21/10/2026: "o ERP avisa, não bloqueia").

| # | Regra | Onde avisa |
|---|---|---|
| 1 | Linha mensal da DeRE com `codTrib` sem componente | `Mov_Dere_Linha_Mes` |
| 2 | Dedução que **exige documento fiscal idôneo** sem documento e sem descrição do comprovante | `Mov_Dere_Deducao_Documento` |
| 3 | Dedução de **intermediação** cujo adquirente é do regime regular e não está individualizado (a dedução não vale e o crédito do fornecedor segue a parte não deduzida) | `Mov_Dere_Deducao_Documento` |
| 4 | **Indenização de seguro** dedutível com segurado do regime regular (art. 319, II, a) | `Mov_Dere_Individualizacao` e aferição |
| 5 | Dedução acima da receita **vinculada** (art. 273, § 3º) ou de despesa administrativa (art. 276, texto do componente) | `Cad_Componente_Base_Regime.Condicao_Texto` |
| 6 | Utilização de saldo **maior que o saldo** ou que a base positiva | `Mov_Regime_Especifico_Saldo_Utilizacao` |
| 7 | Saldo de base negativa **passou da data limite** (marca `expirado`) | `Mov_Regime_Especifico_Saldo_Dedutivel` |
| 8 | Soma individualizada **diferente** da receita da base (onde a lei exige individualizar) | aferição |
| 9 | Componente ou alíquota **provisório** usado na aferição | aferição (`Tem_Parametro_Provisorio`) |
| 10 | Participante com regime específico **sem base** em `Cad_Participante_Regime_Base` | cadastro |
| 11 | Dispensa de DeRE **sem fundamento** (ato da RFB e do CGIBS) | `Cad_Participante_Regime_Base` |
| 12 | Mês **de 2027 em diante** sem linha de `Cad_Regime_Aliquota_Soma` para a base | aferição |
| 13 | Soma de `Cad_Aliquota` (IBS e CBS) diferente da soma legal | aferição |
| 14 | Valor residual do arrendamento financeiro **abaixo do custo** de aquisição (art. 297, § 3º) | componente `af_valor_residual` |
| 15 | Reembolso de plano de saúde tratado como **receita** do beneficiário ou com crédito (art. 332, § 7º) | componente `sau_reembolso` |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| Q198-1 | Aprova o **escopo**: desenhar as 23 bases do domínio `base_regime_especifico` (as espécies de serviço do art. 182 e o funerário e o de animais, com o arrendamento em quatro bases), com catálogo de componentes nas 19 que a lei lista e **sem componente** em resseguro (alíquota zero), intermediação (valor da operação), FGTS e proteção mutualista, e **deixando de fora** os concursos de prognósticos e os demais regimes do documento 94? | Sim |
| Q198-2 | A **unidade da aferição** é uma linha por **empresa, mês e base de cálculo** (`Mov_Regime_Especifico_Afericao`), com o plano funerário e o de animais em bases próprias, e não por regime inteiro? | Sim |
| Q198-3 | Calcula a aferição **pelo decreto** (fórmula "por dentro" do art. 274, § 2º, com PIS e COFINS só em 2026, art. 584, e **sem redutor**), **mantendo** `Cad_Redutor_Base_Dere`, `Papel_Estimativa` e a Estimativa da revisão 8 como a D-N273 os deixou, com um texto novo no redutor dizendo que o decreto só tem fator de redução na importação? Se o redutor deve entrar na aferição, em qual passo (seção 5.4)? | Sim; o redutor não entra na aferição até o contador responder a C233 |
| Q198-4 | Aprova o **catálogo** `Cad_Componente_Base_Regime` (23 campos, com vigência, nome que **substitui** o `Cad_Deducao_Regime_Especifico` do documento 70), as **92 linhas provisórias** do Anexo A e o campo `ID_Componente_Base_Regime` em `Cad_Cod_Trib_Dere`? | Sim |
| Q198-5 | Aprova `Cad_Regime_Aliquota_Soma` (as 14 linhas do Anexo B.3, com vigência a partir de **01/01/2027**, que é a data da lei, e não 01/01/2026 como nos parâmetros da ECF) e o campo `ID_Base_Regime` em `Cad_Aliquota`? | Sim |
| Q198-6 | Aprova o **saldo** da seção 4.5: uma entidade (`Mov_Regime_Especifico_Saldo_Dedutivel`) para base negativa e perda excedente, a utilização separada, a **sugestão do saldo mais antigo** com troca manual, e o prazo de **cinco anos** como parâmetro com vigência? | Sim |
| Q198-7 | Aprova a **individualização** (`Mov_Dere_Individualizacao` e a tabela de dependentes), o domínio `tipo_relacao_dere`, os **10 coeficientes** de faixa etária com vigência (`Cad_Coeficiente_Rateio_Plano_Saude`) e o **reaproveitamento** de `Cad_Participante_Dependente`? | Sim |
| Q198-8 | Aprova o **ativo garantidor** por mês (`Mov_Dere_Ativo_Garantidor_Mes`, 14 campos), nascido do evento D-1106, **que só conheço por fonte secundária**? | Sim, e conferir com o manual (Q198-12) |
| Q198-9 | Aprova a **dedução por documento** (`Mov_Dere_Deducao_Documento`), com o documento fiscal ligado quando existe e a **descrição do comprovante** quando não existe no ERP (reembolso de plano de saúde)? | Sim |
| Q198-10 | A **aferição entrega o débito** de CBS e de IBS por base e mês; a compensação, o pagamento e o split ficam no espelho e na Plataforma, e o ERP **não gera guia própria** até um ato mandar? | Sim |
| Q198-11 | Aprova `Cad_Participante_Regime_Base` (em quais bases o participante atua, com a dispensa de DeRE), a leitura de seguradora, previdência e capitalização como `instituicao_financeira` **sem valor novo** no tipo, a linha **`DERE`** em `Cad_Obrigacao_Acessoria` e a ligação aferição → arquivo (`ID_Escrituracao_Arquivo`)? | Sim |
| Q198-12 | Você pode **mandar o manual oficial da DeRE** (pacote 1.3.0, com o Anexo I e as Tabelas 11 e 12) e o **ato conjunto do fator de redução** da importação, para eu conferir o que só conheço por fonte secundária? | Sim, mande; até lá o leiaute fica marcado como secundário |

## 8. O que acontece se você aprovar

| Item | Efeito |
|---|---|
| Entidades | **1.144 → 1.155** (+11, todas em Contabilidade & Fiscal) |
| Campos | **12.860 → 13.017** (+157: 155 nas onze entidades novas e 2 em `Cad_Cod_Trib_Dere` e `Cad_Aliquota`) |
| Chaves estrangeiras | **3.365 → 3.404** (+39) |
| Domínios | **353 → 355** (+2: `base_regime_especifico` e `tipo_relacao_dere`) |
| Valores de domínio | **+34** (23 bases e 11 relações), todos provisórios |
| Carga | **92** componentes, **14** linhas de alíquota, **10** coeficientes, **1** linha de `Cad_Obrigacao_Acessoria` (`DERE`) e **1** de `Cad_Parametro_Legal_Ibs_Cbs` (Anexo B), mais os 34 valores de domínio |
| Textos de campo | `Tipo_Regime_Especifico`, `Cad_Redutor_Base_Dere` e `Cad_Classe_Sistema.Dominio` |
| Ondas, DDL e ER | As onze entidades entram na onda de Contabilidade & Fiscal; as quatro com vigência geram também a tabela `_Versao`; regerados na consolidação |
| Documentos | 14 (D-N529), 38 (seção 1.29) e 188 (C233 a C238, total 238) |

## 9. Limites

- **Li a LC 214 dos arts. 181 a 246 e o decreto dos arts. 269 a 346, mais os arts. 13 e 584.** Li **só em parte** o regime do FGTS (art. 308) e **não li** a proteção patrimonial mutualista; **não li** o regime dos concursos de prognósticos (arts. 347 a 358) nem os anexos do decreto. As quatro bases sem componente esperam essa leitura ou a decisão de que não precisam de catálogo.
- **O leiaute da DeRE é fonte secundária, não oficial** (seção 3.7). Eventos, prazos e pacotes podem mudar. As entidades de movimento guardam o que a lei manda saber, e não o formato exato do arquivo.
- **As marcas dos 92 componentes** (caixa, documento, individualização, rateio, saldo, agregada, adquirente fora do regime regular e fator da importação) **são leitura minha** do texto de cada artigo. O contador valida linha a linha (C234). Nenhuma linha nasce `validado`.
- **A fórmula da exportação é leitura minha.** O art. 329 manda reverter o efeito das deduções na proporção da receita exportada (e no seguro, diretamente), mas **não escreve a fórmula completa** com o ISS e o faturamento bruto (C233).
- **A "sugestão do saldo mais antigo primeiro"** vem de **fonte secundária**, e não do decreto; a lei diz só "poderá deduzir". Por isso a utilização é sempre confirmada pelo usuário.
- **O ERP não recalcula os valores de "caixa" a partir da contabilidade.** Por Q96-1, o usuário informa o valor da receita e da dedução de cada linha, e a aferição **soma o que foi informado**; a conferência contra a conta só avisa.
- **A alíquota é única por base e por mês.** No arrendamento, em que a alíquota é a do bem, bens com alíquotas diferentes exigiriam uma chave a mais (C234, item d).
- **O crédito de quem compra o serviço financeiro** (o B0b-2) e o **cálculo do fator de redução da importação**, que depende de ato conjunto ainda não publicado, **não estão neste desenho**; o B4 só fornece a individualização de que eles dependem.
- **A vigência a partir de 01/01/2027** das alíquotas é leitura minha (a data da lei); os demais parâmetros do dicionário começam em 01/01/2026 por D-N323.
- **As contagens** vêm de um programa sobre o modelo da revisão 36 (1.144 entidades, 12.860 campos, 3.365 chaves, 353 domínios), conferido contra os nomes e os destinos de cada chave; o texto dos artigos eu conferi à mão nos trechos citados.
- **Nada passou por validação do contador.** As seis perguntas C233 a C238 estão no documento 188.

## Anexo A. Os 92 componentes propostos

O arquivo `Cad_Componente_Base_Regime.csv` traz as 20 colunas da carga (condição em texto, as oito marcas em verdadeiro e falso, origem, fundamento, situação provisória e vigência de 01/01/2026 a 31/12/9999). A tabela abaixo traz o essencial. **Origem:** `lei` quando a LC 214 e o decreto dizem o mesmo; `decreto` quando só o decreto traz. As marcas são leitura minha (seção 9).

| Base | Código | Natureza | Descrição | Marcas | Origem | Fundamento |
|---|---|---|---|---|---|---|
| credito_cambio_tvm | `cct_receita_operacao` | receita | Receitas das operações de crédito, câmbio e títulos e valores mobiliários |  | lei | LC 214, arts. 185 e 192, caput e §§ 1º, 5º e 7º; Decreto, arts. 273 e 286, caput e §§ 1º, 5º e 7º |
| credito_cambio_tvm | `cct_receita_acessoria` | receita | Fornecimentos acessórios às operações, inclusive tarifas e comissões previstas em contrato |  | decreto | Decreto, art. 286, §§ 9º e 10 (só o Decreto traz) |
| credito_cambio_tvm | `cct_reversao_provisao` | receita | Reversão de provisões e recuperação de créditos baixados como prejuízo |  | lei | LC 214, art. 186; Decreto, art. 273, § 1º |
| credito_cambio_tvm | `cct_captacao` | deducao | Despesas financeiras com a captação de recursos | rateio, entra no fator | lei | LC 214, arts. 192, I, e 202; Decreto, arts. 286, I e § 2º, e 277 |
| credito_cambio_tvm | `cct_despesa_cambio` | deducao | Despesas de câmbio das operações de câmbio | entra no fator | lei | LC 214, art. 192, II; Decreto, art. 286, II |
| credito_cambio_tvm | `cct_perda_tvm` | deducao | Perdas nas operações com títulos e valores mobiliários | fora do fator | lei | LC 214, art. 192, III; Decreto, art. 286, III |
| credito_cambio_tvm | `cct_encargo_divida` | deducao | Encargos financeiros de instrumentos de dívida emitidos, ainda que no patrimônio líquido | entra no fator | lei | LC 214, art. 192, IV, §§ 3º e 4º; Decreto, art. 286, IV, §§ 3º e 4º |
| credito_cambio_tvm | `cct_perda_credito` | deducao | Perdas no recebimento de créditos, na cessão e em descontos | entra no fator | lei | LC 214, art. 192, V; Decreto, art. 286, V |
| credito_cambio_tvm | `cct_assessor_correspondente` | deducao | Despesas com assessores de investimento, consultores de valores mobiliários e correspondentes do Banco Central | doc. fiscal, fora do fator | lei | LC 214, art. 192, VI; Decreto, art. 286, VI e § 11 |
| credito_cambio_tvm | `cct_cooperativa_associado` | nao_integra_base | Operações de crédito entre cooperativa e associado com recursos próprios ou públicos |  | lei | LC 214, art. 192, § 8º; Decreto, art. 286, § 8º |
| securitizacao_faturizacao | `sf_desconto_liquidacao` | receita | Desconto aplicado na liquidação antecipada |  | lei | LC 214, art. 193, § 1º; Decreto, art. 287, § 1º |
| securitizacao_faturizacao | `sf_captacao` | deducao | Despesas financeiras com a captação de recursos | rateio, entra no fator | lei | LC 214, arts. 193, § 1º, I, e 202; Decreto, arts. 287, § 1º, I, e 277 |
| securitizacao_faturizacao | `sf_despesa_securitizacao` | deducao | Despesas da securitização (emissão, custódia, escrituração, agentes fiduciários, de cobrança e de classificação de risco) | fora do fator | lei | LC 214, art. 193, § 1º, II; Decreto, art. 287, § 1º, II |
| securitizacao_faturizacao | `sf_perda_credito` | deducao | Perdas no recebimento de créditos, na cessão e em descontos | saldo, entra no fator | lei | LC 214, art. 193, §§ 2º e 3º; Decreto, art. 287, §§ 2º e 3º |
| arrend_oper_locacao | `ao_contraprestacao` | receita | Parcelas das contraprestações do arrendamento operacional, com tarifas e comissões | caixa | lei | LC 214, art. 201, I, a; Decreto, art. 295, I |
| arrend_oper_alienacao | `ao_alienacao_bem` | receita | Alienação do bem arrendado | caixa | lei | LC 214, art. 201, I, b; Decreto, art. 295, II |
| arrend_oper_locacao | `ao_captacao` | deducao | Despesas financeiras com a captação usada no arrendamento | adq. fora do regular, entra no fator | lei | LC 214, art. 201, II, a; Decreto, art. 295, § 2º |
| arrend_oper_locacao | `ao_despesa_arrendamento` | deducao | Despesas de arrendamento mercantil operacional, exceto as ligadas diretamente à alienação do bem | doc. fiscal, adq. fora do regular, fora do fator | lei | LC 214, art. 201, II, b; Decreto, art. 295, §§ 1º e 2º |
| arrend_oper_alienacao | `ao_despesa_alienacao` | deducao | Despesas de arrendamento diretamente relacionadas à alienação do bem | doc. fiscal, adq. fora do regular, fora do fator | lei | LC 214, art. 201, II, b; Decreto, art. 295, §§ 1º e 2º |
| arrend_fin_parcelas | `af_contraprestacao` | receita | Parcelas das contraprestações do arrendamento financeiro (receita financeira a valor presente, tarifas e comissões) | caixa | lei | LC 214, art. 201, I, c e parágrafo único, I; Decreto, art. 297, I e § 1º |
| arrend_fin_residual | `af_valor_residual` | receita | Valor residual do bem arrendado (garantido, parcelado ou pago no exercício da opção de compra) | caixa | lei | LC 214, art. 201, I, d e parágrafo único, II e III; Decreto, art. 297, II, §§ 2º e 3º |
| arrend_fin_parcelas | `af_captacao` | deducao | Despesas financeiras com a captação de recursos | rateio, adq. fora do regular, entra no fator | decreto | Decreto, arts. 297, § 4º, e 277, parágrafo único |
| consorcio | `con_receita_administracao` | receita | Tarifas, comissões, taxas, encargos, multas e juros do contrato de consórcio | caixa | lei | LC 214, art. 204; Decreto, art. 299 |
| consorcio | `con_intermediacao` | deducao | Serviços de intermediação de consórcio | doc. fiscal, individ., fora do fator | lei | LC 214, art. 204, § 1º; Decreto, art. 299, §§ 1º a 3º |
| gestao_recursos | `gr_receita_gestao` | receita | Totalidade das receitas de gestão e administração de recursos, inclusive de fundos |  | lei | LC 214, art. 185; Decreto, art. 303 |
| arranjo_pagamento | `arr_remuneracao_bruta` | receita | Valor bruto da remuneração recebida do credenciado, do instituidor ou de outros participantes |  | lei | LC 214, art. 214, § 3º; Decreto, art. 310, § 3º |
| arranjo_pagamento | `arr_rendimento_conta` | receita | Rendimentos da aplicação de recursos disponíveis em contas de pagamento |  | lei | LC 214, art. 214, § 5º; Decreto, art. 310, § 5º |
| arranjo_pagamento | `arr_rendimento_pago_titular` | deducao | Rendimentos pagos aos titulares das contas de pagamento | entra no fator | lei | LC 214, art. 214, § 5º; Decreto, art. 310, § 5º |
| antecipacao_recebivel_arranjo | `ara_desconto` | receita | Desconto aplicado na liquidação antecipada de recebíveis |  | lei | LC 214, art. 219, § 1º; Decreto, art. 314 |
| antecipacao_recebivel_arranjo | `ara_curva_di` | deducao | Valor correspondente à curva de juros futuros da taxa DI, pelo prazo da antecipação | entra no fator | lei | LC 214, art. 219, § 1º; Decreto, art. 314 |
| antecipacao_recebivel_arranjo | `ara_perda_credito` | deducao | Perdas no recebimento de créditos, na cessão e em descontos | saldo, entra no fator | lei | LC 214, art. 219, §§ 2º e 3º; Decreto, art. 314 |
| programa_fidelizacao | `pf_pontos_emitidos` | receita | Valor dos pontos emitidos no período |  | lei | LC 214, art. 219-A, I (LC 227); Decreto, art. 315, I |
| programa_fidelizacao | `pf_pontos_resgatados` | deducao | Valores pagos no resgate dos pontos | entra no fator | lei | LC 214, art. 219-A, I (LC 227); Decreto, art. 315, I |
| programa_fidelizacao | `pf_pontos_nao_utilizados` | deducao | Valores ressarcidos por pontos não utilizados, computados como receita | entra no fator | lei | LC 214, art. 219-A, I (LC 227); Decreto, art. 315, I |
| programa_fidelizacao | `pf_pontos_uso_proprio` | deducao | Pontos usados como contraprestação no fornecimento do próprio emissor | entra no fator | lei | LC 214, art. 219-A, parágrafo único (LC 227); Decreto, art. 315, § 1º |
| mercado_organizado | `mo_valor_operacao` | receita | Valor da operação de fornecimento dos serviços |  | lei | LC 214, art. 220; Decreto, art. 316 |
| seguro | `seg_premio` | receita | Prêmios de seguros e de cosseguros aceitos | caixa | lei | LC 214, art. 223, I, a; Decreto, art. 319, I, a |
| seguro | `seg_receita_garantidor` | receita | Receitas financeiras dos ativos garantidores de provisões técnicas | caixa | lei | LC 214, art. 223, I, b; Decreto, art. 319, I, b e §§ 4º e 5º |
| seguro | `seg_reversao_retida` | receita | Reversão de provisões ou reservas técnicas retida como receita própria |  | lei | LC 214, art. 223, § 3º; Decreto, art. 319, § 3º |
| seguro | `seg_indenizacao` | deducao | Indenizações de sinistros efetivamente pagos, líquidas de salvados e ressarcimentos | caixa, adq. fora do regular, entra no fator | lei | LC 214, art. 223, II, a e § 2º; Decreto, art. 319, II, a e §§ 6º e 9º |
| seguro | `seg_restituicao` | deducao | Restituição de prêmios computados como receita, inclusive por cancelamento | caixa, entra no fator | lei | LC 214, art. 223, II, b; Decreto, art. 319, II, b |
| seguro | `seg_intermediacao` | deducao | Serviços de intermediação de seguros e resseguros | doc. fiscal, individ., fora do fator | lei | LC 214, art. 223, II, c; Decreto, art. 319, II, c e §§ 7º e 8º |
| seguro | `seg_cosseguro_cedido` | deducao | Prêmio das operações de cosseguro cedido | entra no fator | lei | LC 214, art. 223, II, d; Decreto, art. 319, II, d |
| seguro | `seg_provisao_resgatavel` | deducao | Parcelas dos prêmios destinadas à provisão ou reserva técnica de seguro resgatável | agregada, entra no fator | lei | LC 214, art. 223, II, e; Decreto, art. 319, II, e e § 10 |
| previdencia_complementar | `prev_contribuicao` | receita | Contribuições para planos de previdência complementar | caixa | lei | LC 214, art. 224, I, a; Decreto, art. 320, I, a |
| previdencia_complementar | `prev_premio_sobrevivencia` | receita | Prêmios de seguro de pessoas com cobertura por sobrevivência | caixa | lei | LC 214, art. 224, I, b; Decreto, art. 320, I, b |
| previdencia_complementar | `prev_encargo_fundo` | receita | Encargo do fundo pela estruturação e manutenção dos planos | caixa | lei | LC 214, art. 224, I, c; Decreto, art. 320, I, c |
| previdencia_complementar | `prev_reversao_retida` | receita | Reversão de provisões ou reservas técnicas retida como receita própria |  | lei | LC 214, art. 224, § 1º; Decreto, art. 320, § 1º |
| previdencia_complementar | `prev_excedente_ativo` | receita | Receita financeira que passa do limite das provisões, na liquidação ou no resgate |  | decreto | Decreto, art. 320, § 5º (só o Decreto traz) |
| previdencia_complementar | `prev_provisao` | deducao | Parcelas das contribuições e prêmios destinadas à provisão ou reserva técnica | agregada, entra no fator | lei | LC 214, art. 224, II, a; Decreto, art. 320, II, a e § 6º |
| previdencia_complementar | `prev_restituicao` | deducao | Restituição de contribuições e prêmios computados como receita, inclusive cancelamento | entra no fator | lei | LC 214, art. 224, II, b; Decreto, art. 320, II, b |
| previdencia_complementar | `prev_intermediacao` | deducao | Serviços de intermediação de previdência complementar e de seguro de vida com sobrevivência | doc. fiscal, fora do fator | lei | LC 214, art. 224, II, c; Decreto, art. 320, II, c |
| previdencia_complementar | `prev_indenizacao_risco` | deducao | Indenizações das coberturas de risco, nos benefícios efetivamente pagos | entra no fator | lei | LC 214, art. 224, II, d; Decreto, art. 320, II, d |
| previdencia_complementar | `prev_nao_integra_beneficios` | nao_integra_base | Rendimentos das aplicações que pagam aposentadoria, pensão, pecúlio e resgates |  | lei | LC 214, art. 224, §§ 2º e 3º; Decreto, art. 320, §§ 2º e 3º |
| previdencia_complementar | `prev_nao_integra_demais` | nao_integra_base | Demais rendimentos de aplicações financeiras da entidade |  | lei | LC 214, art. 224, § 4º; Decreto, art. 320, § 4º |
| capitalizacao | `cap_arrecadacao` | receita | Arrecadação com os títulos de capitalização | caixa | lei | LC 214, art. 225, I, a; Decreto, art. 323, I, a |
| capitalizacao | `cap_prescricao_penalidade` | receita | Receitas com prescrição e penalidades | caixa | lei | LC 214, art. 225, I, b; Decreto, art. 323, I, b e §§ 9º e 10 |
| capitalizacao | `cap_reversao_retida` | receita | Reversão de provisões ou reservas técnicas retida como receita própria |  | lei | LC 214, art. 225, § 1º; Decreto, art. 323, § 1º |
| capitalizacao | `cap_excedente_ativo` | receita | Receita financeira que passa do limite das provisões, na liquidação ou no resgate |  | decreto | Decreto, art. 323, § 11 (só o Decreto traz) |
| capitalizacao | `cap_provisao` | deducao | Parcelas destinadas à provisão ou reserva técnica, inclusive sorteios a pagar | entra no fator | lei | LC 214, art. 225, II, a; Decreto, art. 323, II, a |
| capitalizacao | `cap_cancelamento` | deducao | Cancelamentos e restituições de títulos computados como receita | entra no fator | lei | LC 214, art. 225, II, b; Decreto, art. 323, II, b |
| capitalizacao | `cap_intermediacao` | deducao | Serviços de intermediação de capitalização | doc. fiscal, individ., fora do fator | lei | LC 214, art. 225, II, c; Decreto, art. 323, II, c e §§ 5º e 6º |
| capitalizacao | `cap_nao_integra_resgate` | nao_integra_base | Rendimentos das aplicações destinadas ao resgate de títulos e aos sorteios |  | lei | LC 214, art. 225, §§ 2º e 3º; Decreto, art. 323, §§ 2º e 3º |
| capitalizacao | `cap_nao_integra_demais` | nao_integra_base | Demais rendimentos de aplicações financeiras da entidade |  | lei | LC 214, art. 225, § 4º; Decreto, art. 323, § 4º |
| ativo_virtual | `av_valor_servico` | receita | Valor da prestação do serviço de ativos virtuais |  | lei | LC 214, art. 229; Decreto, art. 326 |
| plano_saude | `sau_contraprestacao` | receita | Prêmios e contraprestações efetivamente recebidos, com coparticipações, corresponsabilidade assumida, taxas de administração e comissões | caixa | lei | LC 214, art. 235, I, a; Decreto, art. 332, I, a |
| plano_saude | `sau_receita_garantidor` | receita | Receitas financeiras dos ativos garantidores das reservas técnicas, efetivamente liquidadas | caixa | lei | LC 214, art. 235, I, b e § 4º; Decreto, art. 332, I, b e §§ 1º a 3º |
| plano_saude | `sau_custo_direto` | deducao | Custos assistenciais de bens e serviços adquiridos diretamente pela entidade | caixa, doc. fiscal, entra no fator | lei | LC 214, art. 235, II, a e § 1º, I; Decreto, art. 332, II, a e §§ 5º, I, 6º e 8º |
| plano_saude | `sau_reembolso` | deducao | Reembolsos a segurados e beneficiários por bens e serviços que eles adquiriram | caixa, doc. fiscal, entra no fator | lei | LC 214, art. 235, II, a, § 1º, II e § 5º; Decreto, art. 332, II, a e §§ 5º, II, 6º e 7º |
| plano_saude | `sau_corresponsabilidade_cedida` | deducao | Corresponsabilidade cedida a outra operadora (serviços a beneficiários de outra, com a assunção do risco) | entra no fator | lei | LC 214, art. 235, §§ 2º e 3º; Decreto, art. 332, §§ 9º e 10 |
| plano_saude | `sau_restituicao` | deducao | Cancelamentos e restituições de prêmios e contraprestações computados como receita | caixa, entra no fator | lei | LC 214, art. 235, II, b; Decreto, art. 332, II, b |
| plano_saude | `sau_intermediacao` | deducao | Serviços de intermediação de planos de saúde | doc. fiscal, fora do fator | lei | LC 214, art. 235, II, c; Decreto, art. 332, II, c |
| plano_saude | `sau_administradora_outras` | deducao | Taxa de administração paga a administradoras de benefícios e valores pagos a outras entidades do art. 234 | fora do fator | lei | LC 214, art. 235, II, d; Decreto, art. 332, II, d |
| plano_saude | `sau_nao_integra_financeira` | nao_integra_base | Receitas financeiras sem vínculo com a alocação de prêmios e contraprestações |  | lei | LC 214, art. 235, § 6º; Decreto, art. 332, § 4º |
| plano_funerario | `fun_contraprestacao` | receita | Prêmios e contraprestações efetivamente recebidos, com coparticipações, corresponsabilidade assumida, taxas de administração e comissões | caixa | lei | LC 214, art. 235, I, a; Decreto, art. 332, I, a (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_receita_garantidor` | receita | Receitas financeiras dos ativos garantidores das reservas técnicas, efetivamente liquidadas | caixa | lei | LC 214, art. 235, I, b e § 4º; Decreto, art. 332, I, b e §§ 1º a 3º (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_custo_direto` | deducao | Custos assistenciais de bens e serviços adquiridos diretamente pela entidade | caixa, doc. fiscal, entra no fator | lei | LC 214, art. 235, II, a e § 1º, I; Decreto, art. 332, II, a e §§ 5º, I, 6º e 8º (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_reembolso` | deducao | Reembolsos a segurados e beneficiários por bens e serviços que eles adquiriram | caixa, doc. fiscal, entra no fator | lei | LC 214, art. 235, II, a, § 1º, II e § 5º; Decreto, art. 332, II, a e §§ 5º, II, 6º e 7º (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_corresponsabilidade_cedida` | deducao | Corresponsabilidade cedida a outra operadora (serviços a beneficiários de outra, com a assunção do risco) | entra no fator | lei | LC 214, art. 235, §§ 2º e 3º; Decreto, art. 332, §§ 9º e 10 (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_restituicao` | deducao | Cancelamentos e restituições de prêmios e contraprestações computados como receita | caixa, entra no fator | lei | LC 214, art. 235, II, b; Decreto, art. 332, II, b (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_intermediacao` | deducao | Serviços de intermediação de planos de saúde | doc. fiscal, fora do fator | lei | LC 214, art. 235, II, c; Decreto, art. 332, II, c (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_administradora_outras` | deducao | Taxa de administração paga a administradoras de benefícios e valores pagos a outras entidades do art. 234 | fora do fator | lei | LC 214, art. 235, II, d; Decreto, art. 332, II, d (art. 236, que remete aos arts. 234 a 242) |
| plano_funerario | `fun_nao_integra_financeira` | nao_integra_base | Receitas financeiras sem vínculo com a alocação de prêmios e contraprestações |  | lei | LC 214, art. 235, § 6º; Decreto, art. 332, § 4º (art. 236, que remete aos arts. 234 a 242) |
| plano_pet | `pet_contraprestacao` | receita | Prêmios e contraprestações efetivamente recebidos, com coparticipações, corresponsabilidade assumida, taxas de administração e comissões | caixa | lei | LC 214, art. 235, I, a; Decreto, art. 332, I, a (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_receita_garantidor` | receita | Receitas financeiras dos ativos garantidores das reservas técnicas, efetivamente liquidadas | caixa | lei | LC 214, art. 235, I, b e § 4º; Decreto, art. 332, I, b e §§ 1º a 3º (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_custo_direto` | deducao | Custos assistenciais de bens e serviços adquiridos diretamente pela entidade | caixa, doc. fiscal, entra no fator | lei | LC 214, art. 235, II, a e § 1º, I; Decreto, art. 332, II, a e §§ 5º, I, 6º e 8º (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_reembolso` | deducao | Reembolsos a segurados e beneficiários por bens e serviços que eles adquiriram | caixa, doc. fiscal, entra no fator | lei | LC 214, art. 235, II, a, § 1º, II e § 5º; Decreto, art. 332, II, a e §§ 5º, II, 6º e 7º (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_corresponsabilidade_cedida` | deducao | Corresponsabilidade cedida a outra operadora (serviços a beneficiários de outra, com a assunção do risco) | entra no fator | lei | LC 214, art. 235, §§ 2º e 3º; Decreto, art. 332, §§ 9º e 10 (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_restituicao` | deducao | Cancelamentos e restituições de prêmios e contraprestações computados como receita | caixa, entra no fator | lei | LC 214, art. 235, II, b; Decreto, art. 332, II, b (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_intermediacao` | deducao | Serviços de intermediação de planos de saúde | doc. fiscal, fora do fator | lei | LC 214, art. 235, II, c; Decreto, art. 332, II, c (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_administradora_outras` | deducao | Taxa de administração paga a administradoras de benefícios e valores pagos a outras entidades do art. 234 | fora do fator | lei | LC 214, art. 235, II, d; Decreto, art. 332, II, d (art. 243, que remete aos arts. 234 a 242) |
| plano_pet | `pet_nao_integra_financeira` | nao_integra_base | Receitas financeiras sem vínculo com a alocação de prêmios e contraprestações |  | lei | LC 214, art. 235, § 6º; Decreto, art. 332, § 4º (art. 243, que remete aos arts. 234 a 242) |

## Anexo B. As cargas

### B.1 Valores novos do domínio `base_regime_especifico` (23)

| Código | Descrição | Fundamento |
|---|---|---|
| `credito_cambio_tvm` | Operações de crédito, de câmbio e com títulos e valores mobiliários | LC 214, art. 182, I a III e art. 192; Decreto 12.955, art. 269, I a III e art. 286 |
| `securitizacao_faturizacao` | Securitização e faturização (factoring) | LC 214, art. 182, IV e V e art. 193; Decreto, art. 269, IV e V e art. 287 |
| `arrend_oper_locacao` | Arrendamento mercantil operacional: contraprestações (alíquota da locação do bem) | LC 214, art. 182, VI e art. 201, I, a; Decreto, art. 295, I |
| `arrend_oper_alienacao` | Arrendamento mercantil operacional: alienação do bem arrendado (alíquota da venda do bem) | LC 214, art. 182, VI e art. 201, I, b; Decreto, art. 295, II |
| `arrend_fin_parcelas` | Arrendamento mercantil financeiro: parcelas das contraprestações | LC 214, art. 182, VI e art. 201, I, c; Decreto, art. 297, I |
| `arrend_fin_residual` | Arrendamento mercantil financeiro: valor residual (alíquota da venda do bem) | LC 214, art. 182, VI e art. 201, I, d; Decreto, art. 297, II |
| `consorcio` | Administração de consórcio | LC 214, art. 182, VII e art. 204; Decreto, art. 299 |
| `gestao_recursos` | Gestão e administração de recursos, inclusive de fundos de investimento | LC 214, art. 182, VIII e art. 207; Decreto, arts. 302 e 303 |
| `arranjo_pagamento` | Arranjos de pagamento | LC 214, art. 182, IX e art. 214; Decreto, art. 310 |
| `antecipacao_recebivel_arranjo` | Liquidação antecipada de recebíveis de arranjos de pagamento | LC 214, art. 219; Decreto, art. 314 |
| `programa_fidelizacao` | Administração de programas de fidelização | LC 214, art. 219-A (LC 227/2026); Decreto, art. 315 |
| `mercado_organizado` | Mercados organizados, infraestruturas de mercado e depositárias centrais | LC 214, art. 182, X e art. 220; Decreto, art. 316 |
| `seguro` | Seguros e cosseguros (ramos elementares e pessoas sem sobrevivência) | LC 214, art. 182, XI e art. 223; Decreto, art. 319 |
| `resseguro` | Resseguros e retrocessão (alíquota zero) | LC 214, art. 182, XII e art. 223, § 4º; Decreto, art. 322 |
| `previdencia_complementar` | Previdência complementar, aberta e fechada, e seguro de pessoas com sobrevivência | LC 214, art. 182, XIII e art. 224; Decreto, art. 320 |
| `capitalizacao` | Capitalização | LC 214, art. 182, XIV e art. 225; Decreto, art. 323 |
| `intermediacao_financeira` | Intermediação de consórcios, seguros, resseguros, previdência e capitalização | LC 214, art. 182, XV, arts. 206, 228 e 240; Decreto, arts. 301, 325 e 340 |
| `ativo_virtual` | Serviços de ativos virtuais | LC 214, art. 182, XVI e art. 229; Decreto, art. 326 |
| `fgts` | Operações relacionadas ao FGTS | LC 214, art. 212; Decreto, art. 308 (lido só em parte) |
| `protecao_mutualista` | Proteção patrimonial mutualista | LC 214, art. 182, XVII (LC 227/2026); regime não lido neste documento |
| `plano_saude` | Planos de assistência à saúde | LC 214, arts. 234 a 242; Decreto, arts. 330 a 343 |
| `plano_funerario` | Planos de assistência funerária | LC 214, art. 236; Decreto, art. 345 |
| `plano_pet` | Planos de assistência à saúde de animais domésticos | LC 214, art. 243; Decreto, art. 346 |

### B.2 Valores novos do domínio `tipo_relacao_dere` (11)

| Código | Descrição | Fundamento |
|---|---|---|
| `segurado` | Segurado identificado na apólice | LC 214, art. 227, I; Decreto, art. 324, I |
| `estipulante` | Estipulante de apólice coletiva, quando os segurados não são identificados | LC 214, art. 227, I; Decreto, art. 324, I e § 1º |
| `participante_previdencia` | Participante de plano de previdência complementar | LC 214, art. 227, II; Decreto, art. 324, II |
| `titular_capitalizacao` | Titular de título de capitalização | LC 214, art. 227, III; Decreto, art. 324, III |
| `subscritor_capitalizacao` | Subscritor de título de capitalização | LC 214, art. 227, III; Decreto, art. 324, III |
| `distribuidor_capitalizacao` | Distribuidor de título de capitalização | LC 214, art. 227, III; Decreto, art. 324, III |
| `titular_plano_saude` | Titular pessoa física de plano de assistência à saúde | LC 214, art. 239; Decreto, art. 339 |
| `consorciado` | Consorciado destinatário da intermediação | Decreto, art. 299, § 2º |
| `cotista_fundo` | Cotista de fundo de investimento (ou distribuidor por conta e ordem) | LC 214, art. 210; Decreto, art. 306 |
| `adquirente_servico_mercado` | Adquirente de serviço de mercado organizado ou infraestrutura | LC 214, art. 222; Decreto, art. 318 |
| `tomador_servico_financeiro` | Tomador de outro serviço financeiro, para o crédito dele | LC 214, art. 190; Decreto, art. 275 |

### B.3 `Cad_Regime_Aliquota_Soma` (14 linhas)

A regra geral (base vazia) vale para toda base de serviço financeiro sem regra própria, de 2027 em diante, com a soma do art. 233. As linhas `aliquota_do_bem` não levam número: o Motor lê a alíquota do bem. Tudo provisório.

| Base | Forma | Soma (p.p.) | Redução sobre a referência (%) | Redução com ISS (p.p.) | Fundamento | Início | Fim |
|---|---|---|---|---|---|---|---|
| (regra geral) | soma_fixa | 10.85 |  | 2.0 | LC 214, art. 233, I e § 10, I | 2027-01-01 | 2028-12-31 |
| (regra geral) | soma_fixa | 11.00 |  | 1.8 | LC 214, art. 233, II e § 10, II | 2029-01-01 | 2029-12-31 |
| (regra geral) | soma_fixa | 11.15 |  | 1.6 | LC 214, art. 233, III e § 10, III | 2030-01-01 | 2030-12-31 |
| (regra geral) | soma_fixa | 11.30 |  | 1.4 | LC 214, art. 233, IV e § 10, IV | 2031-01-01 | 2031-12-31 |
| (regra geral) | soma_fixa | 11.50 |  | 1.2 | LC 214, art. 233, V e § 10, V | 2032-01-01 | 2032-12-31 |
| (regra geral) | soma_fixa | 12.50 |  |  | LC 214, art. 233, VI | 2033-01-01 | 2033-12-31 |
| (regra geral) | soma_fixa | 12.50 |  |  | LC 214, art. 189, II (a partir de 2034, as fixadas para 2033) | 2034-01-01 | 9999-12-31 |
| `arrend_oper_locacao` | aliquota_do_bem |  |  |  | LC 214, art. 201, I, a (alíquota aplicável à locação do bem; imóvel: regime específico da locação) | 2027-01-01 | 9999-12-31 |
| `arrend_oper_alienacao` | aliquota_do_bem |  |  |  | LC 214, art. 201, I, b (alíquota aplicável à venda do bem; imóvel: regime específico da venda) | 2027-01-01 | 9999-12-31 |
| `arrend_fin_residual` | aliquota_do_bem |  |  |  | LC 214, art. 201, I, d (alíquota da venda do bem, imóvel pelo regime específico) | 2027-01-01 | 9999-12-31 |
| `resseguro` | soma_fixa | 0.00 |  |  | LC 214, art. 223, § 4º (alíquota zero, inclusive nos prêmios cedidos ao exterior) | 2027-01-01 | 9999-12-31 |
| `plano_saude` | reducao_sobre_referencia |  | 60.00 |  | LC 214, art. 237; Decreto, art. 336 | 2027-01-01 | 9999-12-31 |
| `plano_funerario` | reducao_sobre_referencia |  | 60.00 |  | LC 214, arts. 236 e 237; Decreto, arts. 336 e 345 | 2027-01-01 | 9999-12-31 |
| `plano_pet` | reducao_sobre_referencia |  | 30.00 |  | LC 214, art. 243; Decreto, art. 346 (sem direito a crédito do adquirente) | 2027-01-01 | 9999-12-31 |

### B.4 `Cad_Coeficiente_Rateio_Plano_Saude` (10 linhas)

Decreto 12.955, art. 339, § 2º, II, alíneas a a j. Vigência a partir de 01/01/2026 (D-N323), provisório.

| Idade inicial | Idade final | Coeficiente |
|---|---|---|
| 0 | 18 | 0.17 |
| 19 | 23 | 0.21 |
| 24 | 28 | 0.25 |
| 29 | 33 | 0.29 |
| 34 | 38 | 0.33 |
| 39 | 43 | 0.38 |
| 44 | 48 | 0.42 |
| 49 | 53 | 0.50 |
| 54 | 58 | 0.67 |
| 59 |  | 1.00 |

### B.5 Outras linhas de carga

| Entidade | Linha |
|---|---|
| `Cad_Obrigacao_Acessoria` | `DERE`: DeRE, declaração de regimes específicos de IBS e CBS; início 01/01/2026 (uso no ERP, não a data legal) |
| `Cad_Parametro_Legal_Ibs_Cbs` | `prazo_base_negativa_regime_anos` = 5 anos; Decreto, arts. 278 e 333, parágrafo único (LC 214, art. 301, por nota do decreto); provisório |

## Anexo C. Perguntas ao contador (C233 a C238)

Estão também no documento 188, que passa a ter 238 perguntas.

**C233 · Decreto 12.955, arts. 274, § 2º, e 584, e LC 214, art. 232 · Aferição mensal: faturamento bruto, ISS, PIS e COFINS de 2026, exportação e o redutor**

*Documento 198, seção 4 (Q198-3)*

O art. 274, § 2º, dá a base da CBS dos serviços com dedução prevista como [(faturamento bruto − deduções previstas) − ISS devido] ÷ (1 + alíquota do IBS + alíquota da CBS), com faturamento bruto igual às receitas tributáveis do período mais a CBS e o IBS. Em 2026 o art. 584 subtrai também o PIS e a COFINS apurados no período para a seção com dedução. O dicionário guarda, desde a revisão 8, a base estimada por outra fórmula, (receita bruta − deduções permitidas) × redutor, e a D-N273 manteve o redutor como percentual que reduz a base.

Pergunta: (a) nas seções em regime de caixa, o "faturamento bruto" é o valor efetivamente recebido, e o ISS e o PIS e a COFINS subtraídos são os do mesmo período? (b) em 2026, quais contribuições entram no "PIS" e na "COFINS" do art. 584 (as apuradas no regime cumulativo, no não cumulativo, ou as duas)? (c) com exportação, a leitura do documento 198 é base = [(faturamento bruto − receita de exportação) − (deduções − deduções revertidas) − ISS] ÷ (1 + alíquota do IBS + alíquota da CBS), com a reversão proporcional à receita exportada (no seguro, direta); confirma? (d) o redutor da DeRE tem contrapartida em lei na aferição que o decreto não mostra, ou ele serve só à estimativa e ao fator de redução da importação do art. 328, § 5º?

Proposta do documento 198 (Q198-3): o ERP calcula a aferição pelo decreto, mantém o redutor e a Estimativa como estão (D-N273) e marca a leitura como provisória; nada aplicado ao dicionário.

**C234 · LC 214, arts. 185 a 233, e Decreto 12.955, arts. 269 a 346 · Catálogo de 92 componentes da base: confirmação e quatro itens que só o decreto traz**

*Documento 198, seção 3.2 e Anexo A (Q198-4)*

O documento 198 propõe um catálogo de 92 componentes (34 receitas, 50 deduções e 8 itens que a lei tira da base), todos provisórios, com as marcas que a lei dá a cada um: regime de caixa, documento fiscal idôneo, individualização do adquirente, rateio por natureza de receita, saldo excedente, base agregada, restrição ao adquirente fora do regime regular e participação no fator de redução da importação. Quatro componentes só o decreto traz, e a LC 214 não: o fornecimento acessório das operações de crédito (art. 286, §§ 9º e 10), a captação do arrendamento financeiro limitada às parcelas (art. 297, § 4º), e o excedente de receita financeira sobre as provisões técnicas na previdência (art. 320, § 5º) e na capitalização (art. 323, § 11). A LC 227 revogou a dedução da depreciação do bem arrendado (art. 201, II, c), mas o decreto ainda diz, no art. 295, § 3º, que a dedução da depreciação implica a vedação do crédito do bem.

Pergunta: (a) o catálogo do Anexo A está completo e correto para as seções que o seu cliente usa? Marque o que falta e o que está errado. (b) os quatro itens que só o decreto traz devem entrar na base e na dedução como o decreto escreve? (c) a depreciação do bem arrendado deixou de ser dedutível ou o decreto ainda a permite? (d) no arrendamento, a alíquota depende do bem; se a empresa arrenda bens com alíquotas diferentes no mesmo mês, a aferição deve ser feita por alíquota (uma linha por classificação do bem) e não por base?

Proposta do documento 198 (Q198-4): a carga sai provisória e a validação do contador troca Situacao_Dado para validado, linha a linha; a divisão por alíquota do bem só entra se você pedir; nada aplicado ao dicionário.

**C235 · LC 214, arts. 223, 235 e 237, e Decreto 12.955, arts. 319 e 332 · Receita financeira dos ativos garantidores: quando entra e em que proporção**

*Documento 198, seção 3.3 e 3.4 (Q198-8)*

No seguro, a receita financeira dos ativos garantidores entra na base na liquidação ou no resgate (o rendimento periódico conta como resgate parcial), só a recebida a partir de 01/01/2027, na proporção dos prêmios de operações que não geram crédito ao segurado sobre o total dos prêmios (art. 319, I, b, e § 5º). No plano de saúde, entra quando há, juntas, a liquidação ou o resgate do ativo e a redução das provisões técnicas, pela diferença entre o total de provisões técnicas do período e o do período anterior, na forma da ANS (art. 332, § 1º). O dicionário guarda o ativo e o rendimento por mês, e o valor que o usuário leva à linha da DeRE.

Pergunta: (a) na proporção do seguro, o "total dos prêmios" é o do mês da liquidação ou o acumulado? (b) o rendimento periódico, que conta como resgate parcial, entra inteiro no mês em que é recebido, mesmo que o ativo continue na carteira? (c) no plano de saúde, qual é o total de provisões técnicas a comparar (as provisões lastreadas por ativo garantidor, na regra da ANS) e o rendimento sobe inteiro quando a diferença é negativa? (d) a receita financeira recebida antes de 01/01/2027 e ainda não resgatada entra quando o ativo for liquidado, ou fica de fora para sempre?

Proposta do documento 198 (Q198-8): o ERP guarda o que o usuário informa e calcula só a proporção do seguro e o saldo do ativo; a regra da liquidação e da redução das provisões fica como aviso até a sua leitura; nada aplicado ao dicionário.

**C236 · Decreto 12.955, arts. 278 e 333, e LC 214, art. 301 · Base negativa: por base ou por empresa, e prazo**

*Documento 198, seção 3.1 e 4.5 (Q198-6)*

O art. 278 diz que a base negativa de um período de aferição pode ser deduzida, sem atualização, das bases positivas dos períodos seguintes, observado o art. 273, § 3º (as deduções só valem para a receita a que estão ligadas), em até cinco anos, contados do último dia útil do período de apuração (parágrafo único). O documento 198 lê que o saldo é de cada base de cálculo e só abate a mesma base.

Pergunta: (a) a empresa que atua em mais de uma base (por exemplo, seguro e previdência) abate o saldo de uma base contra a outra, ou só contra a mesma? (b) o "poderá deduzir" faz do uso uma opção, ou o contribuinte deve abater sempre que houver base positiva? (c) a regra dos cinco anos conta do último dia útil do mês da base negativa? (d) o saldo expirado vira perda definitiva, sem tratamento tributário?

Proposta do documento 198 (Q198-6): o saldo é por empresa e base, o uso é sugerido do mais antigo para o mais novo e o usuário pode trocar, e o prazo de cinco anos é parâmetro com vigência; nada aplicado ao dicionário.

**C237 · LC 214, arts. 193, § 3º, e 219, § 3º · Perda excedente na securitização, na faturização e nos recebíveis de arranjos**

*Documento 198, seção 3.1 e 4.5 (Q198-6)*

A perda no recebimento de créditos, na cessão e em descontos é dedutível a valor de mercado, e a que passa do valor tributável do período fica para os períodos seguintes. A lei não fixa prazo para esse saldo, e o decreto repete o texto sem dizer como o saldo convive com a base negativa do art. 278.

Pergunta: (a) a perda que passa do valor tributável gera base negativa (com os cinco anos) ou é um saldo próprio, sem prazo? (b) o saldo da perda excedente e a base negativa podem existir ao mesmo tempo na mesma base, e qual se abate primeiro? (c) a perda excedente da antecipação de recebíveis de arranjos (art. 219, § 3º) se soma à da securitização, ou são saldos separados?

Proposta do documento 198 (Q198-6): os dois são saldos separados na mesma entidade, com Tipo_Saldo; só a base negativa tem data limite; nada aplicado ao dicionário.

**C238 · LC 214, arts. 235 e 239, e Decreto 12.955, arts. 332 e 339 · Plano de saúde: documento do custo assistencial, reembolso e individualização**

*Documento 198, seção 3.4 (Q198-9)*

A dedução do custo assistencial exige documento fiscal idôneo, inclusive nos reembolsos a segurados e beneficiários (art. 332, § 5º), e o reembolso não é receita de quem o recebe nem dá crédito (§ 7º). O documento do reembolso é do prestador que atendeu o beneficiário, e pode não estar no ERP da operadora. Na DeRE, a operadora individualiza o titular e os dependentes e, nos planos coletivos sem valor por titular, aloca o valor do contrato pelos coeficientes de faixa etária (art. 339, § 2º).

Pergunta: (a) para deduzir o reembolso, a operadora precisa guardar o documento fiscal do prestador (e em que forma), ou basta o comprovante de pagamento ao beneficiário com a descrição do atendimento? (b) a corresponsabilidade cedida e a assumida entram na DeRE por titular ou só no total da operadora? (c) na alocação por coeficientes, o titular que é dependente de outro plano da mesma operadora entra duas vezes? (d) a individualização é por mês de competência ou por mês de recebimento?

Proposta do documento 198 (Q198-7 e Q198-9): o ERP aceita a dedução sem documento no ERP quando o usuário descreve o comprovante, e só avisa; a alocação por coeficiente grava a data de nascimento usada; nada aplicado ao dicionário.

# Origem: documento 200

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Crédito de quem compra o serviço financeiro, o arrendamento, a antecipação de recebíveis e o plano de saúde dos empregados: o desenho do B0b-2 — Documento 200

> **O que este documento faz.** Você escolheu desenhar o **B0b-2**, o lado do **tomador** dos serviços financeiros: o crédito de IBS e de CBS de qualquer cliente que tem empréstimo, leasing de frota, antecipação de cartão ou desconto de duplicatas, e de quem paga plano de saúde aos empregados. O B4 (documento 198, aprovado) desenhou o lado de quem **presta** o serviço e calcula o débito; este documento desenha o lado de quem **toma** e calcula o crédito. Li os artigos da LC 214 e do Decreto 12.955 que dão crédito ao tomador (e os que o vedam), conferi as entidades que o dicionário já tem e propus **oito entidades novas, cinco campos novos em entidades existentes e 28 regras de carga**, sem domínio novo.
>
> **Nada foi aplicado ao dicionário.** Ele continua na revisão 37 (1.155 entidades, 13.017 campos, 3.404 chaves estrangeiras, 61 referências genéricas e 355 domínios). Este documento só entra no dicionário depois das suas respostas à seção 7 e de você mandar "consolidar".

*Fontes: a LC 214/2025 com as alterações da LC 227/2026 (texto consolidado do Planalto, arts. 188 a 238, lidos nos trechos que tratam do tomador) e o Decreto 12.955/2026 consolidado (arts. 62 a 64, 275, 284 a 300, 301, 305, 307, 310 a 318, 319 a 328, 337, 345 e 346, lidos nos trechos citados); o dicionário na revisão 37; os documentos 10, 94, 115, 198 e a D-N529 a D-N532; as decisões D-N273, D-N282, D-N284 e D-N323. **Não li** o ato conjunto da RFB e do CGIBS que diz como o fornecedor informa o crédito, nem o leiaute da DeRE (o manual oficial ainda não chegou, Q198-12).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O que achei.** O dicionário já guarda o **empréstimo e as parcelas** (`Mov_Emprestimo`), o **título e a baixa** (o pagamento, que é o regime de caixa que a lei pede), o **crédito escriturável** com os estados da Plataforma (`Mov_Credito_Fiscal`: a apropriar, apropriado, inapropriável) e a **aba de créditos do espelho** (`Mov_Cbs_Apuracao_Espelho_Conta`). Falta o que está **entre o pagamento e o crédito**: a regra que diz se o serviço dá crédito e como se calcula, o **arrendamento**, a **antecipação de recebíveis**, o **registro do cálculo** e o **plano de saúde dos empregados**.
- **O crédito do tomador não é uma conta só; são três mecânicas.** (a) **Cálculo próprio do tomador:** no empréstimo, o crédito incide sobre a despesa financeira paga menos o principal e a Selic sobre o principal (LC 214, art. 194); no desconto, na cessão, na securitização, na faturização e na antecipação de cartão, sobre a parte do deságio que passa da **curva DI** (arts. 196 e 219, § 5º); no arrendamento, sobre a **parcela paga** pela alíquota da receita do arrendador (art. 203). (b) **Valor pago pelo fornecedor:** tarifas, comissões, consórcio, mercado organizado, arranjo de pagamento, ativos virtuais, intermediação e seguro; o crédito é o tributo que o fornecedor informou ter pago, e o ERP **só registra** (art. 190). (c) **Proporção do débito do fornecedor:** o plano de saúde dos empregados (art. 238, parágrafo único) e a capitalização.
- **Proposta: 8 entidades novas e 5 campos novos em entidades que já existem.** São **1 cadastro com vigência** (`Cad_Regra_Credito_Tomador`, o catálogo de 28 regras), **1 cadastro** do contrato (`Cad_Arrendamento_Mercantil`), **6 movimentos** (a parcela do arrendamento, a antecipação e os itens dela, o registro do crédito, o acordo coletivo do benefício e o crédito do plano de saúde). Dos cinco nomes que o documento 94 listou para o B0b-2, todos viram entidade; **três nomes novos** são necessários (o catálogo, os itens da antecipação e o acordo coletivo).
- **Nenhum domínio novo.** O catálogo usa o domínio `base_regime_especifico` do B4 (23 bases) e o valor `tomador_servico_financeiro` de `tipo_relacao_dere`, que o B4 já criou. Entram dois valores em `tipo_emprestimo` (debênture e nota comercial), por carga.
- **O crédito nasce em `Mov_Credito_Fiscal`**, com duas origens novas (`servico_financeiro_tomador` e `beneficio_empregado`) e o mesmo ciclo de estados que o dicionário já usa. O novo `Mov_Credito_Servico_Regime_Especifico` guarda a **memória de cálculo** (o que foi pago, as deduções, a base, as alíquotas gravadas, a proporção do art. 291 e as vedações aplicadas) e liga as duas pontas: o pagamento e o crédito.
- **Seis pontos em que a lei não fecha a conta** e que eu li de um jeito (seção 4): a Selic incide sobre o saldo devedor ou só sobre o principal da parcela; a fórmula da curva DI; a base do crédito do arrendamento financeiro (a parcela inteira ou só os encargos); como o emissor de título sabe quem o detém; a regra de empate da taxa de DI, que o decreto escreve de dois jeitos; e se o crédito existe em 2026. Cada um virou pergunta ao contador, **C239 a C245**.
- **Perguntas:** Q200-1 a Q200-11 (seção 7), cada uma com recomendação. **Para o contador:** sete perguntas novas, **C239 a C245** (Anexo C), que entram no documento 188.
- **Se você aprovar:** 1.163 entidades (+8), 13.169 campos (+152), 3.440 chaves estrangeiras (+36), 28 regras de carga, 2 valores em `tipo_emprestimo` e 1 série de Selic. Os documentos 14 (D-N533) e 38 (seção 1.30) acompanham.

## 2. O que o dicionário já tem para o B0b-2

| Entidade | O que guarda hoje | O que falta para o B0b-2 |
|---------------------------------|---------------------------------|---------------------------------|
| `Mov_Emprestimo` e `Mov_Emprestimo_Parcela` | O contrato (valor, taxa, sistema de amortização, indexador) e cada parcela com **principal e juros previstos**. O título a pagar da parcela nasce com `Origem_Tipo = emprestimo`. | Quem emprestou, se é operação de crédito ou título de dívida (com ou sem oferta pública) e se é referenciado em moeda estrangeira. |
| `Mov_Titulo` e `Mov_Titulo_Baixa` | O título e o **pagamento efetivo** (`Data_Baixa`, `Valor_Baixado`, `Valor_Desconto`). É o regime de caixa da lei. | A origem `arrendamento_parcela`. O deságio da antecipação cabe em `Valor_Desconto`. |
| `Mov_Credito_Fiscal`, `_Aplicacao` e `_Parcela` | O crédito escriturável (`ID_Imposto`), com `Origem`, `Status` (a apropriar, apropriado, inapropriável, utilizado) e `Modalidade_Extincao_Debito`. | Duas origens: o serviço financeiro do tomador e o benefício do empregado. |
| `Mov_Cbs_Apuracao_Espelho_Conta` | A aba de **créditos** da Plataforma, com o estado de apropriação, `Valor_Apurado_Erp` e `Divergencia_Valor`. | Nada novo: é onde o crédito calculado se confere. |
| `Cad_Serie_Cotacao` e `Mov_Serie_Cotacao_Valor` | Séries de índice e de câmbio, com 8 casas decimais. | Marcar a série da **Selic** e os contratos de **DI futuro** (com o vencimento). |
| `Mov_Transacao_Cartao` | A transação de cartão, com as parcelas e a credenciadora. | É o recebível que a antecipação de cartão antecipa. |
| `Cad_Gestao_Contrato` | O contrato geral, com aditivos, garantias e penalidades. | O arrendamento fica ligado a ele, sem repetir o que ele já guarda. |
| `Cad_Rh_Beneficio`, `Mov_Rh_Beneficio_Adesao` e `_Contribuicao` | O benefício (tipo `plano_saude`, `vale_transporte` e outros), a adesão do empregado e a contribuição dele. | O acordo ou a convenção coletiva e o crédito mensal. |
| `Cad_Criterio_Uso_Preponderante` | O critério do uso e consumo pessoal, com `Credito_Igual_Debito_Fornecedor`, `Exige_Acordo_Ou_Convencao_Coletiva` e `Meses_Apos_Fim_Acordo` (6). | É o que liga o benefício ao crédito; o B0b-2 só aponta para ele. |
| B4: `Mov_Dere_Individualizacao`, `Cad_Participante_Regime_Base`, `Cad_Regime_Aliquota_Soma` | A individualização do titular e do contratante (`ID_Participante_Contratante`, `Valor_Cbs_Equivalente`), as bases em que o fornecedor atua e as alíquotas de 2027 em diante. | Nada: o B0b-2 lê o B4. |
| `Cad_Participante_Qualificacao_Cbs` (B2) | A condição do participante na CBS (regime regular, optante) e a qualificação de cooperativa. | Nada: é a fonte da vedação do associado de cooperativa. |

**Nenhuma das cinco entidades que o documento 94 listou existe ainda.** O dicionário não tem `Mov_Credito_Servico_Regime_Especifico`, `Cad_Arrendamento_Mercantil`, `Mov_Arrendamento_Parcela`, `Mov_Antecipacao_Recebivel` nem `Mov_Rh_Beneficio_Credito_Cbs`.

## 3. O que a lei e o decreto exigem

### 3.1 A regra geral

O crédito dos serviços financeiros só existe **nos casos que a lei lista**: é apropriado com base nas **informações que o fornecedor prestou** ao Comitê Gestor e à RFB, na DeRE no decreto, e fica sujeito às regras gerais de crédito (LC 214, arts. 190 e 47 a 56; Decreto, arts. 285 e 47 a 61). Fora das hipóteses expressas dos arts. 194 a 198 da LC (288 a 292 do decreto), **é vedado** (art. 199; Decreto, art. 293). O ERP do tomador, portanto, **não inventa crédito**: para cada serviço, a regra do Anexo A diz se ele existe.

### 3.2 Empréstimo (mecânica a)

O **tomador de operação de crédito** no regime regular, que não esteja ele mesmo no regime específico da seção, toma crédito **pela mesma alíquota** que o fornecedor paga, **sobre as despesas financeiras efetivamente pagas**, no regime de caixa, calculadas assim, **para cada parcela paga**: do valor da parcela tira-se (I) o principal contido nela, conforme a amortização do contrato, e (II) a **Selic** aplicada sobre o principal (a taxa média das compromissadas de um dia útil) (LC 214, art. 194; Decreto, art. 288). Não toma o crédito o **associado de cooperativa de crédito** que exerceu a opção do art. 271, nem o tomador de operação **referenciada em moeda estrangeira** (art. 197; Decreto, art. 284).

### 3.3 Título de dívida (mecânica a)

O **emissor de título de dívida** (debênture, nota comercial) toma o crédito como no empréstimo, **só no período em que o título é detido por contribuinte do regime específico** (LC 214, art. 195; Decreto, art. 289). Se o título é de **oferta pública** regulada pela CVM, o credor tira da base dele o que passa da Selic e o **devedor não toma crédito** (§ 1º). O mesmo vale quando o credor detém o título por fundo exclusivo com 95% de carteira nesses títulos (§ 2º).

### 3.4 Desconto, cessão, securitização, faturização e antecipação (mecânica a)

O **tomador** da cessão de recebíveis, antecipação, desconto, securitização e faturização, no regime regular, toma crédito **sobre a parte do deságio, no momento da liquidação antecipada, no regime de caixa, que passa da curva de juros futuros da taxa DI pelo prazo da antecipação** (LC 214, art. 196; Decreto, art. 290). O decreto manda usar o **contrato de DI futuro de vencimento mais próximo** do vencimento do recebível e, **no empate, a menor taxa** (art. 290, parágrafo único). A antecipação de recebíveis de **arranjos de pagamento** (cartão) tem a mesma conta no art. 219, § 5º, da LC (Decreto, art. 314, § 6º), e o FIDC e os fundos que antecipam são contribuintes quando não são entidade de investimento (§ 6º).

### 3.5 Arrendamento mercantil (mecânica a)

O **arrendatário** no regime regular, fora do regime específico, toma crédito **sobre o valor das parcelas** e do valor residual do bem, **na medida do efetivo pagamento**, pela **mesma alíquota** da receita de arrendamento correspondente (LC 214, art. 203). O decreto separa os dois tipos: no **operacional**, crédito sobre as parcelas e sobre o **valor de alienação do bem**, pela alíquota da locação e da venda (art. 296); no **financeiro**, sobre as parcelas (alíquota dos serviços financeiros) e sobre o valor residual (alíquota da venda do bem) (art. 298). A alíquota do bem imóvel segue o regime específico imobiliário.

### 3.6 Tarifas, comissões e demais serviços (mecânica b)

**Tarifas e comissões** das operações de crédito, câmbio, títulos, securitização e faturização dão crédito **com base nos valores pagos pelo fornecedor**, também para o tomador que está em regime específico, desde que a despesa não seja deduzida da base dele (LC 214, art. 198; Decreto, art. 292). O crédito também existe, sempre com base no tributo que o fornecedor pagou, para quem compra **administração de consórcio** (art. 205), **serviços de mercados organizados** (art. 221), **serviços de arranjo de pagamento** como credenciado (art. 218), **ativos virtuais** (art. 230), **intermediação** de consórcio, seguro e capitalização, quando o fornecedor identifica o adquirente (arts. 206 e 228) e **seguro**, sobre o tributo pago sobre o prêmio (art. 223, § 1º).

### 3.7 Plano de saúde dos empregados e vales (mecânica c)

O adquirente de plano de assistência à saúde **não tem crédito** (LC 214, art. 238; Decreto, art. 337, caput). A exceção é o plano dado aos **empregados e dependentes por cláusula compulsória de acordo ou convenção coletiva**, e vale até **seis meses depois** do fim do instrumento (Decreto, art. 63, § 1º, VI, e § 5º). O crédito é igual ao **débito de CBS que a operadora pagou no período, vezes a proporção entre o prêmio dos empregados titulares e dependentes e o total arrecadado pela operadora**, e **não alcança a parte repassada aos empregados**: com desconto na folha, o crédito é proporcional ao valor que a empresa suporta (art. 337, I, II e § 1º). A empresa **declara à RFB** a condição e o prazo do instrumento (§ 2º); os descontos vêm do **e-Social** (§ 3º) e, se ele não estiver disponível, a RFB informa o crédito máximo pela DeRE da operadora e a empresa **emite documento fiscal** com o desconto de cada empregado (§§ 4º e 5º). O **vale-transporte, o vale-refeição e o vale-alimentação** dão crédito **igual ao débito do fornecedor** apurado e extinto no regime financeiro, observada a disciplina dos arranjos (Decreto, art. 63, § 1º, VII); o decreto não escreve a fórmula.

### 3.8 O que a lei veda

Não dão crédito: o adquirente de **previdência complementar** (LC 214, art. 226; Decreto, art. 321), de **programas de fidelização** (art. 219-A, II), de **gestão de recursos prestada ao investidor** (art. 211), de **plano funerário** (art. 236, que manda aplicar o art. 238) e de **plano de animais domésticos** (art. 243), o emissor de **título de dívida de oferta pública**, e quem **importa** o serviço financeiro que teria crédito no País (alíquota zero, art. 231; Decreto, art. 328, § 1º, II). O **fundo** de investimento e os cotistas não aproveitam crédito dos fornecedores do fundo, salvo o fundo contribuinte do regime regular (art. 209).

### 3.9 A proporção do que o fornecedor pagou

Nos créditos dos arts. 288 a 290 do decreto (empréstimo, título e desconto), o crédito acompanha o que o fornecedor **extinguiu** da CBS dele: **integral** se ele extinguiu tudo ou se a base dele foi zero ou negativa, **proporcional** se extinguiu em parte, **nenhum** se não pagou (art. 291). A informação vem da Plataforma, e o crédito fica **a apropriar** até lá.

## 4. Achados

**4.1 O documento 94 listava cinco nomes; o desenho pede oito.** Faltam o catálogo das regras (sem ele, cada rotina decide sozinha quem tem crédito), os itens da antecipação (o DI e o prazo são por recebível) e o acordo coletivo do plano de saúde (a lei exige o instrumento e a declaração). O `Cad_Arrendamento_Mercantil` ficou com o nome do documento 94 e liga o contrato geral a um tipo e a um bem.

**4.2 A lei não dá crédito de um jeito só.** São três mecânicas (seção 3): a que o tomador **calcula**, a que ele **recebe do fornecedor** e a que sai da **proporção do débito**. Um registro único (`Mov_Credito_Servico_Regime_Especifico`) serve às três, e o catálogo diz qual vale em cada caso (`Forma_Calculo`). Assim, o cliente que só compra seguro e consórcio tem crédito registrado sem cálculo próprio, e o que toma empréstimo tem o cálculo completo.

**4.3 A proporção do art. 291 não tinha onde ficar.** O crédito de empréstimo, título e desconto depende do quanto o fornecedor extinguiu, e essa informação chega **depois** do pagamento. O dicionário já tem o estado "a apropriar" em `Mov_Credito_Fiscal`, mas não o **percentual extinto**. O campo nasce no registro novo. Leitura minha: o art. 291 vale só para os arts. 288 a 290 do decreto, e **não** para o arrendamento (art. 296 e 298) nem para a antecipação de cartão (art. 314, § 6º); o contador confirma (C243).

**4.4 O decreto não diz sobre qual principal a Selic incide.** O art. 194 da LC e o art. 288 do decreto mandam tirar "o montante correspondente à aplicação da taxa Selic sobre o principal", sem dizer se o principal é o **saldo devedor do período** ou só o **principal contido na parcela**, nem de qual data a Selic corre. Li como a **Selic acumulada entre o pagamento anterior (ou a contratação) e este pagamento, aplicada sobre o saldo do principal no início do período**, que é o que dá sentido econômico à dedução (o juro "livre de risco" sobre o que se deve). É leitura minha, marcada provisória (C239). Ligada a ela: a alíquota se aplica **sobre a base** como a lei escreve (literal), e não "por dentro" (C239, item d).

**4.5 A curva DI não tem fórmula e o empate é escrito de dois jeitos.** Os arts. 196 e 219, § 5º, da LC mandam deduzir "o valor correspondente à curva de juros futuros da taxa DI, pelo prazo da antecipação", e o decreto só diz qual contrato usar. Li como o **valor líquido antecipado capitalizado pela taxa DI até o vencimento** (`Valor_Liquido × ((1 + taxa)^(dias úteis ÷ 252) − 1)`), provisório (C242). E o empate de vencimentos é resolvido com a **menor** taxa para o crédito do tomador (art. 290, parágrafo único) e com a **maior** para a dedução do fornecedor (art. 314, § 2º): se o mesmo recebível fosse antecipado por um arranjo, o crédito do tomador e o débito do fornecedor usariam taxas diferentes. É raro, mas vai ao contador (C242, item c).

**4.6 A LC e o decreto não dizem o mesmo no arrendamento.** A LC 214 (art. 203) dá crédito sobre "as parcelas das contraprestações e o valor residual"; o decreto, no **operacional**, acrescenta o **valor de alienação do bem** (art. 296), que a LC não cita. A regra de alienação nasce com `Origem_Regra = decreto` (C241). E há uma diferença de base: o fornecedor do arrendamento **financeiro** tributa só os **encargos financeiros** da parcela, a valor presente (art. 297, § 1º), mas o crédito do tomador fala em "valor das parcelas". Pela leitura literal o crédito incide na parcela inteira, e o crédito passaria do tributo que o fornecedor pagou. Por isso `Mov_Arrendamento_Parcela` guarda os **dois valores** (a parcela e os encargos, quando o arrendador informa) e a pergunta vai ao contador (C241).

**4.7 O emissor de título não sabe quem o detém.** Para o crédito do art. 195 o título precisa estar com contribuinte do regime específico, e para a oferta pública o devedor perde o crédito. O ERP do emissor não vê o detentor (o título circula). O campo `Detentor_Regime_Especifico` vem da Plataforma ou o usuário **confirma**; sem a confirmação, o crédito fica a apropriar (C240).

**4.8 A moeda estrangeira não tira o crédito das tarifas.** O art. 197, II, da LC veda o crédito de juros do empréstimo referenciado em moeda estrangeira, "observado o art. 198", e o decreto diz o mesmo com o art. 292: **tarifas e comissões continuam com crédito** (a regra `cred_tarifa_comissao` não tem a marca de moeda). Hoje `Mov_Emprestimo` **não tem credor nem marca de moeda**, e sem eles o Motor não aplica a vedação; por isso entram dois campos.

**4.9 Plano de saúde: três fontes de dado e uma declaração.** O crédito mistura o **débito da operadora** (vem da RFB), a **proporção dos empregados** (vem da operadora) e o **desconto da folha** (vem do e-Social, da folha do ERP ou de documento fiscal da empresa). O `Mov_Rh_Beneficio_Credito_Cbs` guarda os três, com a origem de cada um, e o `Mov_Rh_Beneficio_Acordo_Coletivo` guarda o instrumento e a declaração à RFB. O ato conjunto que regulamenta a declaração e o documento fiscal do § 5º **não foi publicado**: os campos existem, a emissão espera o ato. O prêmio que cobre **sócios e administradores** fica fora do crédito (o art. 63 só trata de empregados).

**4.10 Os vales não têm fórmula.** O decreto diz "créditos equivalentes aos débitos do fornecedor" e remete aos arranjos, sem dizer como repartir o débito entre as empresas que usam o mesmo emissor. A regra `cred_vale_beneficio` **registra** o que o fornecedor informar, sem cálculo (C244).

**4.11 Em 2026 o fornecedor paga CBS de 0,9%, e a regra de soma só vale de 2027.** O art. 480, I, do decreto fixa a CBS dos serviços financeiros em 0,9% em 2026, mas o crédito do tomador é descrito sem data, e as alíquotas do art. 233 da LC começam em 2027. As regras do catálogo nascem com vigência a partir de **01/01/2027**, como as alíquotas do B4 (Q198-5), e o contador diz se há crédito do tomador em 2026 (C245).

**4.12 Nenhuma decisão anterior muda.** A D-N273 (redutor), a D-N282 (split de 2028) e a D-N323 (parâmetros desde 01/01/2026) ficam como estão: o B0b-2 não lê o redutor, não depende do split e usa 2027 só porque a soma das alíquotas do B4 já usa. O princípio "o ERP avisa e não bloqueia" (D-N284) vale em todas as regras da seção 6.

## 5. Proposta

### 5.1 Nenhum domínio novo

O B0b-2 **usa os domínios que o B4 já criou**: `base_regime_especifico` (23 bases, a base do fornecedor a que cada regra se liga) e `tipo_relacao_dere` (o valor `tomador_servico_financeiro`, que o B4 já tem). Dois valores entram em `tipo_emprestimo`, domínio aberto de `Cad_Classe_Sistema` (valor novo é carga, nunca mudança de estrutura): **`debenture`** e **`nota_comercial`** (Anexo B.2). As novas enumerações são **campos de lista fechada pela lei** (por exemplo, `Forma_Calculo`, `Tipo_Arrendamento`, `Origem_Tipo`) e ficam no texto do campo.

### 5.2 As oito entidades

| Entidade | Módulo | Para quê | Vigência | Campos |
|--------------------------|-----------------|-------------------------------------------|--------|------|
| `Cad_Regra_Credito_Tomador` | Contabilidade & Fiscal | O catálogo legal do crédito de quem compra o serviço do regime específico: para cada situação (empréstimo, título de dívida, desconto, arrendamento, tarifa, plano de saúde dos empregados e as demais), se há crédito, como se calcula e quais vedações valem. Com vigência. | sim | 21 |
| `Cad_Arrendamento_Mercantil` | Contabilidade & Fiscal | O contrato de arrendamento mercantil em que a empresa é a arrendatária (leasing de frota, de equipamentos ou de imóvel): o tipo, o bem, os prazos e o valor residual. Especializa o contrato de Gestão de Contratos. | não | 19 |
| `Mov_Arrendamento_Parcela` | Contabilidade & Fiscal | Cada pagamento do arrendamento: contraprestação, valor residual ou alienação do bem, com o título a pagar. É o que o crédito do arrendatário usa, no regime de caixa. | não | 8 |
| `Mov_Antecipacao_Recebivel` | Contabilidade & Fiscal | A operação em que a empresa recebe antes o que tem a receber (desconto de duplicatas, cessão, factoring, securitização ou antecipação de recebíveis de cartão e outros arranjos): o cessionário, o deságio e as tarifas. | não | 14 |
| `Mov_Antecipacao_Recebivel_Item` | Contabilidade & Fiscal | Cada recebível antecipado: o título ou a parcela de cartão, o valor de face, o líquido, o contrato de DI usado e a parte do deságio que passa da curva DI. O prazo e a taxa ficam gravados para a conta poder ser refeita. | não | 15 |
| `Mov_Credito_Servico_Regime_Especifico` | Contabilidade & Fiscal | O registro único do crédito de quem compra o serviço: a regra usada, o que foi pago, as deduções, a base, as alíquotas gravadas, a proporção do art. 291, as marcas das vedações e o crédito escriturável que nasce em Mov_Credito_Fiscal. | não | 38 |
| `Mov_Rh_Beneficio_Acordo_Coletivo` | Folha & RH | O acordo ou a convenção coletiva que obriga a empresa a dar o benefício (plano de saúde), com a vigência e a declaração à RFB. A janela de seis meses depois do fim do acordo sai do parâmetro, e não de um campo. | não | 11 |
| `Mov_Rh_Beneficio_Credito_Cbs` | Folha & RH | O crédito mensal da empresa que paga plano de saúde aos empregados: o que ela pagou, o que descontou da folha, o que a operadora informou e a proporção dos empregados. O valor do crédito sai em Mov_Credito_Servico_Regime_Especifico. | não | 21 |

Em `Cad_Regra_Credito_Tomador` valem as convenções da Fase 0: `ID_X` é a identidade, `ID_X_Versao` a chave da versão, e `Vigencia_Inicio`, `Vigencia_Fim` (31/12/9999 quando em aberto) e `Motivo_Vigencia` fecham cada linha. Nos sete movimentos e cadastros sem vigência, o que é **calculado** é gravado na própria linha (Q96-17), e o que muda de significado com o tempo (alíquota, o credor estar no regime específico, a condição de cooperativa) é **gravado no momento**.

#### `Cad_Regra_Credito_Tomador` (Contabilidade & Fiscal, com vigência, 21 campos)

O catálogo legal do crédito de quem compra o serviço do regime específico: para cada situação (empréstimo, título de dívida, desconto, arrendamento, tarifa, plano de saúde dos empregados e as demais), se há crédito, como se calcula e quais vedações valem. Com vigência.

| Campo | Tipo | Descrição |
|----------------------|---------------------------------------|---------------------------------------|
| `ID_Regra_Credito_Tomador` | identificador | Chave. |
| `ID_Regra_Credito_Tomador_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Regra_Credito_Tomador_Versao). Fase 0, seção 2. |
| `Codigo` | código (até 30) --- identidade | Estável, em minúsculas, com o prefixo cred_ (por exemplo, cred_operacao_credito). |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) | A base de cálculo do fornecedor a que a regra se liga (a mesma lista do B4). |
| `Descricao` | texto | A situação do tomador em palavras do dicionário. |
| `Forma_Calculo` | enumeração {excedente_principal_selic, excedente_curva_di, parcela_pela_aliquota, valor_pago_pelo_fornecedor, proporcao_debito_fornecedor, sem_credito} | Como o crédito nasce. excedente_principal_selic: despesa financeira paga menos o principal e a Selic sobre o principal (LC 214, art. 194). excedente_curva_di: parcela do deságio que passa da curva DI (arts. 196 e 219, § 5º). parcela_pela_aliquota: a parcela paga vezes a alíquota da receita do fornecedor (art. 203). valor_pago_pelo_fornecedor: o crédito é o tributo que o fornecedor informou ter pago (arts. 190, 198, 205, 218, 221 e outros). proporcao_debito_fornecedor: o débito do fornecedor vezes uma proporção (plano de saúde e capitalização). sem_credito: a lei veda. |
| `Regime_Caixa` | booleano | O crédito nasce no efetivo pagamento. |
| `Aplica_Proporcao_Extincao` | booleano | O crédito segue a parte da CBS que o fornecedor extinguiu: integral se a base dele foi zero ou negativa, proporcional se a extinção foi parcial, nenhum se não pagou (Decreto, art. 291). Vale só para empréstimo, título de dívida e desconto. |
| `Veda_Associado_Cooperativa` | booleano | Não dá crédito ao associado de cooperativa de crédito que exerceu a opção do art. 271 (LC 214, art. 197, I; Decreto, art. 284, I). |
| `Veda_Referenciado_Moeda_Estrangeira` | booleano | Não dá crédito a operação de crédito nem a título de dívida referenciados em moeda estrangeira (LC 214, art. 197, II; Decreto, art. 284, II). Tarifas e comissões continuam com crédito (art. 198). |
| `Admite_Tomador_Regime_Especifico` | booleano | O tomador que também está em regime específico pode tomar o crédito (tarifas e comissões, desde que a despesa não seja deduzida da base dele: LC 214, art. 198, parágrafo único). Falso: só quem está fora do regime específico da seção toma o crédito. |
| `Exige_Acordo_Coletivo` | booleano | O crédito depende de acordo ou convenção coletiva com cláusula compulsória (plano de saúde dos empregados: Decreto, art. 63, § 1º, VI). |
| `Exige_Declaracao_Rfb` | booleano | O tomador deve declarar à RFB a condição e o prazo do acordo ou da convenção (Decreto, art. 337, § 2º). |
| `Condicao_Texto` | texto, opcional | A condição que o Motor mostra ao usuário. |
| `Origem_Regra` | enumeração {lei, decreto, ato_conjunto} | De onde vem a regra. O que só o Decreto traz vai para o contador. |
| `Fundamento_Legal` | texto | Os artigos, da LC e do Decreto. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Arrendamento_Mercantil` (Contabilidade & Fiscal, sem vigência, 19 campos)

O contrato de arrendamento mercantil em que a empresa é a arrendatária (leasing de frota, de equipamentos ou de imóvel): o tipo, o bem, os prazos e o valor residual. Especializa o contrato de Gestão de Contratos.

| Campo | Tipo | Descrição |
|----------------------|--------------------------------|-----------------------------------------------|
| `ID_Arrendamento_Mercantil` | identificador | Chave. |
| `ID_Filial` | referência (Cad_Filial) | A filial arrendatária. |
| `ID_Participante_Arrendador` | referência (Cad_Participante) | A arrendadora. Se ela está em regime específico (Cad_Participante_Regime_Base) é o Motor que lê; o campo não repete isso. |
| `ID_Contrato` | referência (Cad_Gestao_Contrato), opcional | O contrato geral, quando a empresa o controla em Gestão de Contratos (aditivos, garantias, penalidades). |
| `Numero_Contrato` | código (até 60) | O número do contrato de arrendamento. |
| `Tipo_Arrendamento` | enumeração {operacional, financeiro} | Decide as bases do fornecedor (quatro, no B4) e a regra de crédito do arrendatário (Decreto, arts. 296 e 298). |
| `Natureza_Bem` | enumeração {movel, imovel} | O imóvel tem alíquota própria de locação e de venda, no regime específico imobiliário (LC 214, art. 201, I, a, 1, b, 1 e d, 1). |
| `Descricao_Bem` | texto | O bem arrendado. |
| `ID_Cclasstrib_Bem` | referência (Cad_Cclasstrib), opcional | A classificação tributária do bem, de onde o Motor lê a alíquota de locação e de venda quando o bem não é imóvel (arrendamento operacional e valor residual). |
| `Data_Assinatura` | data | Quando o contrato foi assinado. |
| `Data_Inicio` | data | Início do arrendamento. |
| `Data_Fim_Prevista` | data, opcional | Fim previsto, quando há. |
| `Numero_Parcelas_Contratadas` | número | Quantidade de contraprestações pactuadas. |
| `Valor_Bem_Arrendado` | número, opcional | O custo de aquisição do bem pela arrendadora, quando o contrato o diz (o valor residual tributado não pode ficar abaixo dele, Decreto, art. 297, § 2º, II). |
| `Valor_Residual_Garantido` | número, opcional | O valor residual garantido pactuado no arrendamento financeiro, ainda que parcelado (art. 297, II). |
| `Taxa_Encargos_Financeiros` | número, opcional | A taxa de encargos financeiros do contrato (informativa; o ajuste a valor presente é do arrendador, art. 297, § 1º, I). |
| `Opcao_Compra_Exercida` | booleano | Verdadeiro quando a empresa exerceu a opção de compra (o valor residual pago no exercício é parcela com crédito). |
| `Data_Opcao_Compra` | data, opcional | Quando exerceu a opção de compra. |
| `Situacao` | enumeração {vigente, encerrado, rescindido} | A situação do contrato. |

#### `Mov_Arrendamento_Parcela` (Contabilidade & Fiscal, sem vigência, 8 campos)

Cada pagamento do arrendamento: contraprestação, valor residual ou alienação do bem, com o título a pagar. É o que o crédito do arrendatário usa, no regime de caixa.

| Campo | Tipo | Descrição |
|-------------------|--------------------------------------|-------------------------------------------|
| `ID_Arrendamento_Parcela` | identificador | Chave. |
| `ID_Arrendamento_Mercantil` | referência (Cad_Arrendamento_Mercantil) | O contrato. |
| `Numero_Parcela` | número | A ordem do pagamento dentro do contrato (única por contrato e tipo). |
| `Tipo_Pagamento` | enumeração {contraprestacao, valor_residual, alienacao_bem} | contraprestacao: parcela periódica. valor_residual: o pago no exercício da opção de compra (financeiro). alienacao_bem: o valor de alienação do bem no arrendamento operacional (Decreto, art. 296). |
| `Data_Vencimento` | data | O vencimento. |
| `Valor_Parcela` | número | O valor total da parcela, com tarifas e comissões incluídas. |
| `Valor_Encargos_Financeiros` | número, opcional | A parte de encargos financeiros da parcela, quando o arrendador a informa. Serve à leitura alternativa do crédito (C241): o fornecedor tributa só essa parte no arrendamento financeiro (Decreto, art. 297, § 1º). |
| `ID_Titulo` | referência (Mov_Titulo), opcional | O título a pagar da parcela (Origem_Tipo = arrendamento_parcela). O pagamento é a baixa dele. |

#### `Mov_Antecipacao_Recebivel` (Contabilidade & Fiscal, sem vigência, 14 campos)

A operação em que a empresa recebe antes o que tem a receber (desconto de duplicatas, cessão, factoring, securitização ou antecipação de recebíveis de cartão e outros arranjos): o cessionário, o deságio e as tarifas.

| Campo | Tipo | Descrição |
|-------------------|-----------------------------------------|-----------------------------------------|
| `ID_Antecipacao_Recebivel` | identificador | Chave. |
| `ID_Filial` | referência (Cad_Filial) | A filial que antecipou (a tomadora do serviço). |
| `ID_Participante_Cessionario` | referência (Cad_Participante) | O banco, o factoring, o fundo, a credenciadora ou a instituição de pagamento que antecipou. |
| `ID_Base_Regime` | referência (Cad_Classe_Sistema, domínio = base_regime_especifico) | A base do fornecedor: credito_cambio_tvm (desconto, cessão e antecipação de crédito), securitizacao_faturizacao ou antecipacao_recebivel_arranjo. |
| `Modalidade` | enumeração {desconto_duplicata, cessao_recebivel, factoring, securitizacao, antecipacao_arranjo, outra} | Como a operação é chamada. A base é a que decide a regra de crédito; a modalidade serve à tela e ao relatório. |
| `Numero_Bordero` | código (até 60), opcional | O borderô ou o número da operação no cessionário. |
| `Data_Operacao` | data | A data da liquidação antecipada: é a do crédito, no regime de caixa (LC 214, arts. 196 e 219, § 5º). |
| `Valor_Face_Total` | número | Calculado: a soma do valor de face dos itens. |
| `Valor_Liquido_Recebido` | número | Calculado: a soma do valor líquido dos itens, sem as tarifas. |
| `Valor_Desagio_Total` | número | Calculado: face menos líquido (o deságio ou desconto da operação). |
| `Valor_Tarifas_Comissoes` | número, opcional | Tarifas e comissões cobradas à parte. Dão crédito pela regra cred_tarifa_comissao, com base no que o fornecedor pagou (LC 214, art. 198). |
| `ID_Conta_Contabil` | referência (Cad_Conta_Contabil, ID_Tipo_Conta = Banco/Caixa/Aplicação) | Onde o dinheiro entrou. |
| `ID_Documento` | referência (Cad_Documento), opcional | O borderô ou o contrato, guardado no GED. |
| `Situacao` | enumeração {efetivada, estornada} | estornada quando a operação foi desfeita; o crédito é estornado junto. |

#### `Mov_Antecipacao_Recebivel_Item` (Contabilidade & Fiscal, sem vigência, 15 campos)

Cada recebível antecipado: o título ou a parcela de cartão, o valor de face, o líquido, o contrato de DI usado e a parte do deságio que passa da curva DI. O prazo e a taxa ficam gravados para a conta poder ser refeita.

| Campo | Tipo | Descrição |
|---------------------|--------------------------------|-----------------------------------------------|
| `ID_Antecipacao_Item` | identificador | Chave. |
| `ID_Antecipacao_Recebivel` | referência (Mov_Antecipacao_Recebivel) | A operação. |
| `ID_Titulo` | referência (Mov_Titulo), opcional | O título a receber antecipado (duplicata, boleto). Um dos dois, este ou a transação de cartão. |
| `ID_Transacao_Cartao` | referência (Mov_Transacao_Cartao), opcional | A transação de cartão cuja parcela foi antecipada. |
| `Numero_Parcela_Cartao` | número, opcional | A parcela da transação antecipada, quando o item é de cartão. |
| `ID_Baixa` | referência (Mov_Titulo_Baixa), opcional | A baixa do recebível pela antecipação (tipo de baixa cadastrado pelo usuário; o deságio vai em Valor_Desconto). Vazia até a baixa. |
| `Data_Vencimento_Recebivel` | data | O vencimento original do recebível. |
| `Valor_Face` | número | O valor do recebível. |
| `Valor_Liquido_Antecipado` | número | O valor recebido na antecipação. |
| `Valor_Desagio` | número | Calculado: face menos líquido. |
| `ID_Serie_Di` | referência (Cad_Serie_Cotacao), opcional | A série do contrato de DI futuro cujo vencimento é o mais próximo do vencimento do recebível (Decreto, art. 290, parágrafo único, e art. 314, § 2º). |
| `Taxa_Di_Aplicada` | número, opcional | A taxa do contrato na data da operação, gravada. |
| `Prazo_Dias_Uteis` | número, opcional | O prazo da antecipação, da data da operação ao vencimento. |
| `Valor_Curva_Di` | número, opcional | Calculado: o valor correspondente à curva DI pelo prazo (leitura do documento 200, seção 5.4; C242). Gravado, porque a taxa muda. |
| `Valor_Desagio_Excedente` | número, opcional | Calculado: o deságio menos a curva DI, nunca negativo. É a base do crédito. |

#### `Mov_Credito_Servico_Regime_Especifico` (Contabilidade & Fiscal, sem vigência, 38 campos)

O registro único do crédito de quem compra o serviço: a regra usada, o que foi pago, as deduções, a base, as alíquotas gravadas, a proporção do art. 291, as marcas das vedações e o crédito escriturável que nasce em Mov_Credito_Fiscal.

| Campo | Tipo | Descrição |
|--------------------|----------------------------------------|----------------------------------------|
| `ID_Credito_Servico` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa tomadora, titular do crédito. |
| `ID_Regra_Credito_Tomador` | referência (Cad_Regra_Credito_Tomador) | A regra usada; a versão vigente na data do pagamento fica gravada pela data. |
| `Competencia_Apuracao` | competência | A competência do pagamento (regime de caixa). |
| `Origem_Tipo` | enumeração {emprestimo_parcela, arrendamento_parcela, antecipacao_recebivel, titulo_baixa, informacao_fornecedor, beneficio_empregado} | O que gerou o registro. titulo_baixa: a baixa de um título de tarifa, comissão ou serviço. informacao_fornecedor: o crédito veio da Plataforma, sem cálculo próprio. beneficio_empregado: o registro de Mov_Rh_Beneficio_Credito_Cbs. |
| `ID_Origem` | referência genérica | A parcela do empréstimo, a parcela do arrendamento, a antecipação, a baixa ou o crédito do benefício, conforme Origem_Tipo. |
| `ID_Participante_Fornecedor` | referência (Cad_Participante) | O prestador do serviço financeiro, a operadora do plano ou a arrendadora. |
| `ID_Titulo_Baixa` | referência (Mov_Titulo_Baixa), opcional | O pagamento que gerou o crédito. |
| `Data_Pagamento` | data | O dia do efetivo pagamento. |
| `Valor_Pago` | número | O que foi pago: a parcela, o deságio ou a tarifa. Na proporção de débito, o débito do fornecedor. |
| `Valor_Principal_Deduzido` | número, opcional | Calculado, só no empréstimo: o principal contido na parcela paga (LC 214, art. 194, I). |
| `ID_Serie_Selic` | referência (Cad_Serie_Cotacao), opcional | A série da Selic usada na dedução do art. 194, II. |
| `Saldo_Principal_Periodo` | número, opcional | Calculado: o saldo do principal sobre o qual a Selic foi aplicada (leitura do documento 200, seção 5.4; C239). |
| `Percentual_Selic_Periodo` | número, opcional | Calculado: a Selic acumulada no período, em percentual, com 8 casas. |
| `Valor_Selic_Deduzido` | número, opcional | Calculado: a Selic aplicada sobre o principal (art. 194, II). |
| `Valor_Curva_Di_Deduzido` | número, opcional | Só na antecipação: a soma da curva DI dos itens (arts. 196 e 219, § 5º). |
| `Fator_Proporcional` | número, opcional | Só na proporção de débito (plano de saúde): a proporção dos empregados vezes a parte que a empresa custeia. |
| `Valor_Base_Credito` | número | Calculado: a base sobre a qual a alíquota incide, ou o débito do fornecedor na proporção de débito. Zero quando não há crédito. |
| `Aliquota_Cbs_Aplicada` | número, opcional | Gravada no momento: a alíquota da CBS do fornecedor (a mesma devida por ele). |
| `Aliquota_Ibs_Aplicada` | número, opcional | Gravada no momento: a alíquota do IBS do fornecedor. |
| `Valor_Credito_Cbs_Calculado` | número | Calculado: o crédito de CBS antes da proporção do art. 291. |
| `Valor_Credito_Ibs_Calculado` | número | Calculado: o crédito de IBS antes da proporção do art. 291. |
| `Proporcao_Extincao_Debito` | número, opcional | A parte da CBS do fornecedor que foi extinta, em percentual (Decreto, art. 291). Vazia até a Plataforma informar; vazia também onde a regra não aplica a proporção. |
| `Valor_Credito_Cbs_Apropriavel` | número, opcional | Calculado: o crédito de CBS depois da proporção. |
| `Valor_Credito_Ibs_Apropriavel` | número, opcional | Calculado: o crédito de IBS depois da proporção. |
| `Detentor_Regime_Especifico` | booleano, opcional | Só no título de dívida: o detentor do título, no período, é contribuinte do regime específico (LC 214, art. 195). Informado pela Plataforma ou confirmado pelo usuário. |
| `Associado_Cooperativa_Opcao` | booleano | Gravado no momento: o tomador é associado de cooperativa de crédito que exerceu a opção do art. 271 (art. 197, I). |
| `Referenciado_Moeda_Estrangeira` | booleano | Gravado no momento: a operação ou o título é referenciado em moeda estrangeira (art. 197, II). |
| `Tomador_Regime_Especifico` | booleano | Gravado no momento: a empresa está em regime específico da seção (Cad_Participante_Regime_Base). |
| `Motivo_Sem_Credito` | enumeração {regra_veda, cooperativa, moeda_estrangeira, oferta_publica, tomador_regime_especifico, fornecedor_inadimplente, fornecedor_sem_informacao, fornecedor_fora_regime, sem_excedente, fora_vigencia}, opcional | Por que o crédito é zero. fornecedor_fora_regime: o credor ou o prestador não está em regime específico na data, e não há débito do qual nasça crédito. |
| `Origem_Valor` | enumeração {calculado_pelo_erp, informado_pelo_fornecedor, ajustado_pelo_usuario} | Quem fixou o valor. O usuário pode ajustar com motivo; o ERP avisa e não bloqueia. |
| `ID_Espelho_Conta` | referência (Mov_Cbs_Apuracao_Espelho_Conta), opcional | A linha da aba de créditos da Plataforma que corresponde a este registro, para a conferência. |
| `ID_Credito_Fiscal_Cbs` | referência (Mov_Credito_Fiscal), opcional | O crédito de CBS escriturado (Origem = servico_financeiro_tomador ou beneficio_empregado). |
| `ID_Credito_Fiscal_Ibs` | referência (Mov_Credito_Fiscal), opcional | O crédito de IBS escriturado. |
| `Regra_Provisoria` | booleano | Gravado no momento: a regra usada ainda não tinha sido validada pelo contador. |
| `ID_Usuario_Ajuste` | referência (Cad_Usuario), opcional | Quem ajustou o valor. |
| `Motivo_Ajuste` | texto, opcional | Obrigatório quando Origem_Valor = ajustado_pelo_usuario (aviso). |
| `Data_Hora_Calculo` | data/hora | Quando o Motor calculou ou recebeu o valor. |

#### `Mov_Rh_Beneficio_Acordo_Coletivo` (Folha & RH, sem vigência, 11 campos)

O acordo ou a convenção coletiva que obriga a empresa a dar o benefício (plano de saúde), com a vigência e a declaração à RFB. A janela de seis meses depois do fim do acordo sai do parâmetro, e não de um campo.

| Campo | Tipo | Descrição |
|---------------------|----------------------------------|---------------------------------------------|
| `ID_Acordo_Coletivo` | identificador | Chave. |
| `ID_Beneficio` | referência (Cad_Rh_Beneficio) | O benefício, do tipo plano_saude. |
| `Tipo_Instrumento` | enumeração {acordo_coletivo, convencao_coletiva} | O instrumento. |
| `Numero_Registro` | código (até 60), opcional | O número do registro do instrumento. |
| `Clausula_Compulsoria` | booleano | O instrumento traz cláusula compulsória para o plano (Decreto, art. 63, § 1º, VI). Falso: o benefício não dá crédito. |
| `Data_Inicio_Vigencia` | data | O primeiro dia de vigência do instrumento. |
| `Data_Fim_Vigencia` | data, opcional | O último dia; vazio enquanto vigente. O crédito vale até seis meses depois dele (art. 63, § 5º). |
| `ID_Documento` | referência (Cad_Documento), opcional | O instrumento, guardado no GED. |
| `Situacao_Declaracao` | enumeração {nao_declarado, declarado, rejeitado} | A declaração à RFB do art. 337, § 2º. O ERP só registra, porque o ato conjunto que a regulamenta não foi publicado. |
| `Data_Declaracao` | data, opcional | Quando declarou. |
| `Numero_Protocolo_Declaracao` | código (até 60), opcional | O protocolo da declaração. |

#### `Mov_Rh_Beneficio_Credito_Cbs` (Folha & RH, sem vigência, 21 campos)

O crédito mensal da empresa que paga plano de saúde aos empregados: o que ela pagou, o que descontou da folha, o que a operadora informou e a proporção dos empregados. O valor do crédito sai em Mov_Credito_Servico_Regime_Especifico.

| Campo | Tipo | Descrição |
|--------------------|-------------------------------------|------------------------------------------|
| `ID_Beneficio_Credito` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa contratante. |
| `ID_Beneficio` | referência (Cad_Rh_Beneficio) | O benefício (plano_saude). |
| `Competencia` | competência | O mês. |
| `ID_Acordo_Coletivo` | referência (Mov_Rh_Beneficio_Acordo_Coletivo), opcional | O instrumento que dá a cláusula compulsória. Sem ele, o ERP avisa que não há crédito. |
| `ID_Participante_Operadora` | referência (Cad_Participante) | A operadora ou a administradora de benefícios. |
| `Valor_Premio_Pago_Total` | número | O que a empresa pagou à operadora no mês pelo contrato (prêmio e contraprestação). |
| `Valor_Premio_Empregados` | número | A parte do pagamento que cobre os empregados titulares e os dependentes deles. O que cobre sócios ou outros fica fora (art. 63, § 1º, VI). |
| `Valor_Descontado_Empregados` | número | O que a folha descontou dos empregados no mês (art. 337, I, II e § 1º). |
| `Origem_Desconto` | enumeração {folha_erp, esocial, documento_fiscal} | De onde vem o desconto: da folha do ERP, do e-Social por convênio (art. 337, § 3º) ou do documento fiscal da empresa (§ 5º). |
| `Valor_Premios_Entidade_Total` | número, opcional | O total de prêmios e contraprestações arrecadados pela operadora no período, informado por ela na DeRE. |
| `Valor_Debito_Cbs_Entidade` | número, opcional | O débito de CBS pago pela operadora no período (base do crédito). |
| `Valor_Debito_Ibs_Entidade` | número, opcional | O débito de IBS pago pela operadora no período. |
| `Fonte_Informacao_Operadora` | enumeração {dere_rfb, informado_usuario} | Se o dado da operadora veio da RFB (§ 4º) ou foi digitado. |
| `Proporcao_Empregados` | número, opcional | Calculado: Valor_Premio_Empregados dividido por Valor_Premios_Entidade_Total (art. 337, I, b). |
| `Percentual_Custeio_Empresa` | número, opcional | Calculado: o que a empresa suportou (pago menos descontado) sobre o pago (art. 337, II e § 1º). |
| `Dentro_Janela_Acordo` | booleano | Calculado: o mês está dentro da vigência do instrumento ou até seis meses depois (art. 63, § 5º). |
| `ID_Documento_Fiscal` | referência (Mov_Documento_Fiscal), opcional | O documento fiscal do art. 337, § 5º, com o desconto de cada empregado, quando o e-Social não está disponível. O ato conjunto não saiu; o campo só guarda a referência. |
| `ID_Credito_Servico` | referência (Mov_Credito_Servico_Regime_Especifico), opcional | O registro de crédito que o Motor gerou. |
| `Situacao` | enumeração {calculado, sem_credito} | sem_credito quando falta acordo com cláusula compulsória, o mês está fora da janela ou a operadora não informou. |
| `Motivo_Sem_Credito` | texto, opcional | Por que o crédito é zero. |

### 5.3 O que muda em entidades que já existem

**Cinco campos novos:**

| Entidade | Campo | Tipo | Para quê |
|-----------|------------------|-----------------------------------|-----------------------------------|
| `Mov_Emprestimo` | `ID_Participante_Credor` | referência (Cad_Participante), opcional | O banco, o fundo ou o investidor que emprestou. É por ele que o Motor sabe se o credor está em regime específico. Aviso quando vazio num empréstimo com parcela paga. |
| `Mov_Emprestimo` | `Forma_Captacao` | enumeração {operacao_credito, titulo_divida, titulo_divida_oferta_publica} | Operação de crédito (padrão), título de dívida (debênture, nota comercial) ou título de dívida com oferta pública regulada pela CVM, caso em que o emissor não toma crédito (LC 214, art. 195, § 1º, II). Novos tipos de título entram em ID_Tipo_Emprestimo (domínio aberto). |
| `Mov_Emprestimo` | `Referenciado_Moeda_Estrangeira` | booleano | Operação ou título referenciado em moeda estrangeira: não dá crédito de juros (LC 214, art. 197, II). Padrão falso. |
| `Cad_Serie_Cotacao` | `Uso_Legal_Cbs` | enumeração {selic_diaria, di_futuro}, opcional | Marca a série usada pela lei: a Selic média das compromissadas de um dia (LC 214, art. 194, II) ou um contrato de DI futuro (arts. 196 e 219, § 5º). Vazio nas demais. |
| `Cad_Serie_Cotacao` | `Data_Vencimento_Contrato` | data, opcional | O vencimento do contrato de DI futuro; só quando Uso_Legal_Cbs = di_futuro. O Motor escolhe a série de vencimento mais próximo do recebível. |

**Textos e enumerações** (sem campo novo):

| Entidade | Mudança |
|------------------------------------------------|----------------------------------------------------|
| `Mov_Credito_Fiscal.Origem` | Dois valores novos: **`servico_financeiro_tomador`** e **`beneficio_empregado`**. O crédito nasce na mesma entidade e usa o mesmo ciclo de estados (a apropriar, apropriado, inapropriável, utilizado). |
| `Mov_Titulo.Origem_Tipo` | Valor novo **`arrendamento_parcela`**: a parcela do arrendamento gera título a pagar como a parcela do empréstimo. |
| `Cad_Criterio_Uso_Preponderante.Credito_Igual_Debito_Fornecedor` | **Só texto:** o campo passa a dizer que o cálculo do crédito do plano de saúde está em `Mov_Rh_Beneficio_Credito_Cbs`. |
| `Cad_Classe_Sistema` | **Só carga:** `tipo_emprestimo` ganha `debenture` e `nota_comercial`. |
| `Cad_Arrendamento_Mercantil.ID_Contrato` | **Chave opcional adiada:** o contrato geral é de `Cad_Gestao_Contrato`, da onda de Gestão de Contratos (onda 5); a chave entra quando a onda for gerada. Ela **não** está na contagem da seção 8. |

### 5.4 Como o crédito é calculado

O Motor calcula **por pagamento efetivo** (regime de caixa): o gatilho é a baixa em `Mov_Titulo_Baixa` ou o fechamento do mês do plano de saúde. O ERP **calcula, grava e avisa; não bloqueia**. O passo comum a todas as formas:

- **Passo 1. Acha a regra.** Pelo tipo da origem (empréstimo, título, arrendamento, antecipação, informação do fornecedor, benefício), lê `Cad_Regra_Credito_Tomador` com vigência na data do pagamento. Sem regra, **avisa** e não calcula.
- **Passo 2. Confere as vedações.** Aplica as marcas da regra: tomador **no regime específico** (marca `Admite_Tomador_Regime_Especifico`), associado de **cooperativa** que fez a opção (`Veda_Associado_Cooperativa`, lida de `Cad_Participante_Qualificacao_Cbs`), operação **referenciada em moeda estrangeira** (`Veda_Referenciado_Moeda_Estrangeira`) e **fornecedor fora do regime específico**. Se uma vale, o registro sai com a base zero e `Motivo_Sem_Credito`, que fica visível.
- **Passo 3. Calcula pela forma da regra** (`Forma_Calculo`), como a seguir.
- **Passo 4. Grava as alíquotas** em `Aliquota_Cbs_Aplicada` e `Aliquota_Ibs_Aplicada`, lidas de `Cad_Regime_Aliquota_Soma` do B4 (ou da alíquota do bem), com vigência de 01/01/2027.
- **Passo 5. Aplica a proporção do art. 291**, quando a regra marca `Aplica_Proporcao_Extincao`: o crédito apropriável é o calculado vezes `Proporcao_Extincao_Debito`; enquanto a Plataforma não informa, a proporção fica vazia, o apropriável é zero e o crédito fica **a apropriar**.
- **Passo 6. Grava** o registro em `Mov_Credito_Servico_Regime_Especifico`, cria ou atualiza o crédito em `Mov_Credito_Fiscal` (CBS e IBS, cada um com seu `ID_Imposto`) e liga as duas pontas (`ID_Credito_Fiscal_Cbs` e `ID_Credito_Fiscal_Ibs`).

**Excedente sobre o principal e a Selic** (`excedente_principal_selic`, empréstimo e título de dívida). Na baixa da parcela, lê `Mov_Emprestimo` e `Mov_Emprestimo_Parcela` e o credor (`ID_Participante_Credor`) em `Cad_Participante_Regime_Base`. `Valor_Principal_Deduzido` é o principal da parcela, na proporção do que foi pago. A Selic vem da série marcada `selic_diaria` em `Cad_Serie_Cotacao`: `Saldo_Principal_Periodo` é o saldo do principal no início do período (pagamento anterior ou contratação), `Percentual_Selic_Periodo` a Selic acumulada no período, e `Valor_Selic_Deduzido` é o produto dos dois. **Base** = `máximo(0, (valor pago − principal deduzido) − Selic deduzida)`; **crédito** = base × alíquota. Leitura minha, provisória (C239).

**Excedente sobre a curva DI** (`excedente_curva_di`, desconto, cessão, securitização, factoring e antecipação de cartão). Em cada item da antecipação, o Motor escolhe a série `di_futuro` de **vencimento mais próximo** do recebível e, no empate, a de **menor taxa** (Decreto, art. 290, parágrafo único). `Valor_Curva_Di` = `Valor_Liquido_Antecipado × ((1 + Taxa_Di_Aplicada) ^ (Prazo_Dias_Uteis ÷ 252) − 1)` e `Valor_Desagio_Excedente` = `máximo(0, Valor_Desagio − Valor_Curva_Di)`. O crédito é a **soma dos excedentes** da operação vezes a alíquota. Leitura minha (C242).

**Parcela pela alíquota** (`parcela_pela_aliquota`, arrendamento). Em cada parcela paga (`Mov_Arrendamento_Parcela`), a regra sai de `Tipo_Arrendamento` e `Tipo_Pagamento` (contraprestação, valor residual ou alienação do bem). A alíquota é a da locação, da venda ou dos serviços financeiros, conforme a regra, e o **bem** (`ID_Cclasstrib_Bem`) define a alíquota quando é a do bem. `Valor_Base_Credito` = `Valor_Pago`; o campo `Valor_Encargos_Financeiros` fica gravado e o Motor **avisa** quando o crédito passa da proporção de encargos (C241).

**Valor pago pelo fornecedor** (`valor_pago_pelo_fornecedor`, tarifas, consórcio, mercado organizado, arranjo, ativos virtuais, intermediação, seguro, vales). O ERP **não calcula**: grava o que o fornecedor informou (`Origem_Valor = informacao_fornecedor`, vindo da Plataforma, da DeRE do fornecedor ou do documento fiscal) e o crédito é o valor informado. Sem a informação, o crédito não nasce e há aviso.

**Proporção do débito do fornecedor** (`proporcao_debito_fornecedor`, plano de saúde dos empregados e capitalização). Para o plano de saúde, o cálculo está em `Mov_Rh_Beneficio_Credito_Cbs`: **crédito CBS** = `Valor_Debito_Cbs_Entidade × Proporcao_Empregados × Percentual_Custeio_Empresa`, onde `Proporcao_Empregados` = `Valor_Premio_Empregados ÷ Valor_Premios_Entidade_Total` e `Percentual_Custeio_Empresa` = `(Valor_Premio_Empregados − Valor_Descontado_Empregados) ÷ Valor_Premio_Empregados`. O Motor confere o acordo (`Mov_Rh_Beneficio_Acordo_Coletivo` com `Clausula_Compulsoria`), a **janela** (vigência do instrumento mais seis meses, parâmetro de `Cad_Criterio_Uso_Preponderante`) e o estado da declaração à RFB (**só registrado**, Q200-11). O IBS segue a mesma conta com `Valor_Debito_Ibs_Entidade`.

### 5.5 Crédito, conferência e apropriação

O crédito do B0b-2 **não tem apropriação própria**. Quem aprova, apropria e usa o crédito é `Mov_Credito_Fiscal` e, na Plataforma, a aba de créditos do espelho. O registro novo faz três coisas que o dicionário não fazia: (1) guarda a **memória de cálculo** (o que foi pago, as deduções, a base, as alíquotas, a proporção), que o auditor pede; (2) separa o **calculado** (`Valor_Credito_Cbs_Calculado`) do **apropriável** (`Valor_Credito_Cbs_Apropriavel`, depois da proporção do art. 291); e (3) liga cada crédito ao **pagamento** que o originou. A conferência contra a Plataforma usa `Mov_Cbs_Apuracao_Espelho_Conta` (`ID_Espelho_Conta`): se `Valor_Apurado_Erp` diverge do que a Plataforma apurou, o espelho já grava `Divergencia_Valor`, e o ERP avisa.

## 6. Regras de texto: o que o Motor avisa

Nenhuma regra bloqueia; todas gravam o aviso na linha e mostram a mensagem ao usuário (D-N284: "o ERP avisa, não bloqueia").

| # | Regra | Onde avisa |
|-------|----------------------------------------------------------|-----------------------------------|
| 1 | Baixa de parcela de empréstimo **sem credor** (`ID_Participante_Credor` vazio) | `Mov_Emprestimo` |
| 2 | Crédito de empréstimo ou título **com credor fora de `Cad_Participante_Regime_Base`** (o crédito só existe se o fornecedor está no regime específico) | `Mov_Credito_Servico_Regime_Especifico` |
| 3 | Operação **referenciada em moeda estrangeira** com crédito de juros calculado (art. 197, II) | `Mov_Emprestimo` |
| 4 | Título de dívida **sem confirmação do detentor** | `Mov_Credito_Servico_Regime_Especifico` |
| 5 | Título de **oferta pública** com crédito calculado | `Mov_Emprestimo` |
| 6 | Item da antecipação **sem série de DI** de vencimento próximo | `Mov_Antecipacao_Recebivel_Item` |
| 7 | Empate de vencimentos de DI resolvido pela **menor taxa** (a dedução do fornecedor usaria a maior, C242) | `Mov_Antecipacao_Recebivel_Item` |
| 8 | Crédito de arrendamento **acima da proporção de encargos** informada pelo arrendador | `Mov_Arrendamento_Parcela` |
| 9 | Valor residual do arrendamento financeiro **abaixo do custo** de aquisição (Decreto, art. 297, § 2º, II) | `Cad_Arrendamento_Mercantil` |
| 10 | Crédito de plano de saúde **sem acordo coletivo** registrado, com cláusula não compulsória ou fora da janela de seis meses | `Mov_Rh_Beneficio_Credito_Cbs` |
| 11 | Plano de saúde **sem declaração** à RFB do acordo (o art. 337, § 2º, exige) | `Mov_Rh_Beneficio_Acordo_Coletivo` |
| 12 | Crédito calculado **sem proporção** do art. 291 informada pela Plataforma (fica a apropriar) | `Mov_Credito_Servico_Regime_Especifico` |
| 13 | **Divergência** entre o crédito calculado e o apurado no espelho da Plataforma | `Mov_Credito_Servico_Regime_Especifico` |
| 14 | Regra **provisória** usada no cálculo (nenhuma regra nasce `validado`) | `Regra_Provisoria` |
| 15 | Pagamento com data **anterior a 01/01/2027** em regra que só vale a partir de 2027 (C245) | `Mov_Credito_Servico_Regime_Especifico` |
| 16 | Tomador **em regime específico** com crédito em regra que não o admite | `Mov_Credito_Servico_Regime_Especifico` |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|-----------|-----------------------------------------------------------------------|-----------------|
| Q200-1 | Aprova o **escopo** do B0b-2: as três mecânicas (cálculo próprio, valor pago pelo fornecedor e proporção do débito), as **oito entidades** e os cinco campos novos em entidades existentes, sem domínio novo (usando os do B4), para **qualquer cliente** e não só para quem está no regime específico? | Sim |
| Q200-2 | Aprova o **catálogo** `Cad_Regra_Credito_Tomador` (21 campos, com vigência) e as **28 regras provisórias** do Anexo A, das quais nove são **vedações** (`sem_credito`), que nascem com `Situacao_Dado = provisorio`? | Sim |
| Q200-3 | No **empréstimo**, aprova os três campos novos em `Mov_Emprestimo` (credor, forma de captação e marca de moeda estrangeira), a série **Selic diária** em `Cad_Serie_Cotacao` e o cálculo da seção 5.4 (Selic sobre o saldo do principal no início do período, base zero se negativa, alíquota sobre a base), com os juros de mora **fora** até o contador responder (C239)? | Sim |
| Q200-4 | No **título de dívida**, aprova os dois valores novos em `tipo_emprestimo` (`debenture` e `nota_comercial`), a regra de **oferta pública sem crédito** e o crédito **a apropriar** até a Plataforma ou o usuário confirmar o detentor (C240)? | Sim |
| Q200-5 | No **arrendamento**, aprova `Cad_Arrendamento_Mercantil` e `Mov_Arrendamento_Parcela`, o crédito pela **parcela inteira** (leitura literal da LC 214, art. 203), **com `Valor_Encargos_Financeiros` gravado** e o aviso de excesso, a regra da **alienação** com origem decreto e o valor novo `arrendamento_parcela` em `Mov_Titulo.Origem_Tipo`? | Sim |
| Q200-6 | Na **antecipação de recebíveis**, aprova `Mov_Antecipacao_Recebivel` e os itens, a baixa pelo `ID_Tipo_Baixa` que o usuário escolhe, as séries de **DI futuro** em `Cad_Serie_Cotacao`, a escolha do vencimento mais próximo e da **menor taxa no empate** no crédito do tomador, e a fórmula da curva DI da seção 5.4 como provisória (C242)? | Sim |
| Q200-7 | Aprova o **registro do crédito** `Mov_Credito_Servico_Regime_Especifico` (38 campos): a memória de cálculo, a proporção do art. 291 **só nas regras de empréstimo, título e desconto**, as duas origens novas em `Mov_Credito_Fiscal.Origem` e a conferência pelo espelho da Plataforma (C243)? | Sim |
| Q200-8 | No **plano de saúde dos empregados**, aprova `Mov_Rh_Beneficio_Acordo_Coletivo` e `Mov_Rh_Beneficio_Credito_Cbs`, o cálculo pelo art. 337 com o **desconto da folha do ERP como fonte** (e-Social e documento fiscal como alternativas), o crédito só com acordo compulsório registrado e a janela de seis meses (C244)? | Sim |
| Q200-9 | Os **vales** (transporte, refeição e alimentação) **só registram** o crédito que o fornecedor informar, sem fórmula própria, até o decreto ou o ato dizer como (C244)? | Sim |
| Q200-10 | As 28 regras nascem com vigência a partir de **01/01/2027**, como as alíquotas do B4 (Q198-5), com **aviso** para pagamento anterior, até o contador dizer se há crédito do tomador em 2026 (C245)? | Sim |
| Q200-11 | A **declaração à RFB** e o **documento fiscal da empresa** do art. 337, §§ 2º e 5º, ficam **só registrados** (situação, data, protocolo, ligação ao documento) e a emissão espera o ato conjunto que ainda não foi publicado? | Sim |

## 8. O que acontece se você aprovar

| Item | Efeito |
|---------------------------|-------------------------------------------------------------------------|
| Entidades | **1.155 → 1.163** (+8: seis em Contabilidade & Fiscal e duas em Folha & RH) |
| Campos | **13.017 → 13.169** (+152: 147 nas oito entidades novas e 5 em `Mov_Emprestimo` e `Cad_Serie_Cotacao`) |
| Chaves estrangeiras | **3.404 → 3.440** (+36, uma delas genérica: o `ID_Origem` do registro do crédito, de 61 para 62 referências genéricas) |
| Domínios | **355 → 355** (nenhum novo) |
| Valores de domínio | **+2** em `tipo_emprestimo` (`debenture` e `nota_comercial`) |
| Carga | **28** regras de crédito (nove vedações, 26 de lei e 2 de decreto) e **1** série de Selic, mais os 2 valores de domínio (Anexo B) |
| Textos e enumerações | `Mov_Credito_Fiscal.Origem` (+2), `Mov_Titulo.Origem_Tipo` (+1) e `Cad_Criterio_Uso_Preponderante.Credito_Igual_Debito_Fornecedor` (texto) |
| Ondas, DDL e ER | As oito entidades entram nas ondas de Contabilidade & Fiscal (seis) e Folha & RH (duas); `Cad_Regra_Credito_Tomador` gera também a tabela `_Versao`; regerados na consolidação |
| Documentos | 14 (D-N533), 38 (seção 1.30) e 188 (C239 a C245, total 245) |

## 9. Limites

- **Li a LC 214 nos artigos de crédito do tomador (188 a 243, nos trechos citados) e o decreto nos arts. 62 a 64, 284 a 300, 305 a 328, 337, 345 e 346.** Não li os anexos do decreto nem o regime de crédito presumido, que não trata dos serviços financeiros.
- **O ato conjunto da RFB e do CGIBS** que regulamenta a declaração do acordo coletivo, o documento fiscal da empresa e a informação do crédito pelo fornecedor **não foi publicado**; as entidades guardam o que a lei manda saber, e não o formato do arquivo.
- **Cinco leituras são minhas**: a Selic sobre o saldo do principal (C239), a fórmula da curva DI (C242), a base do arrendamento financeiro (C241), o detentor do título (C240) e o crédito em 2026 (C245). **Todas as 28 regras nascem provisórias**; o contador valida linha a linha.
- **A letra do art. 57, § 3º, IV, da LC 214**, a que o decreto remete nos vales, **não foi conferida** (regra `cred_vale_beneficio`).
- **A alíquota usada no crédito é a do B4** (`Cad_Regime_Aliquota_Soma`, desde 01/01/2027). Se o fornecedor do tomador é um participante cujo regime o ERP não conhece, o crédito não é calculado: vale o que o fornecedor informar.
- **O ERP não calcula o débito do fornecedor.** O plano de saúde e os créditos de valor pago dependem do que a operadora e os demais fornecedores informarem, e o B0b-2 só guarda e confere.
- **A baixa da antecipação** usa o `ID_Tipo_Baixa` que o usuário escolhe; o ERP não decide sozinho se o deságio é perda ou despesa financeira (isso é da contabilidade, Q113-3).
- **Fora deste desenho:** o crédito de **importação** do serviço financeiro, o **fator de redução** (depende de ato conjunto) e os regimes do documento 94 que não são de serviço financeiro.
- **As contagens** vêm de um programa sobre o modelo da revisão 37 (1.155 entidades, 13.017 campos, 3.404 chaves, 355 domínios), conferido contra os nomes e os destinos de cada chave; o texto dos artigos eu conferi à mão nos trechos citados.
- **Nada passou por validação do contador.** As sete perguntas C239 a C245 estão no documento 188.

## Anexo A. As 28 regras propostas

O arquivo `Cad_Regra_Credito_Tomador.csv` traz as colunas da carga (condição em texto, as marcas em verdadeiro e falso, origem, fundamento, situação provisória e vigência de 01/01/2027 a 31/12/9999). A tabela abaixo traz o essencial. **Origem:** `lei` quando a LC 214 e o decreto dizem o mesmo; `decreto` quando só o decreto traz. As marcas são leitura minha (seção 9).

| Base | Código | Descrição | Forma de cálculo | Marcas | Origem | Fundamento |
|-----------|-----------|----------------------|----------|---------------------|---|----------------------|
| credito_cambio_tvm | `cred_operacao_credito` | Tomador de operação de crédito: crédito sobre a despesa financeira efetivamente paga, depois de tirar o principal e a Selic sobre o principal | excedente_principal_selic | caixa, proporção art. 291, veda cooperativa, veda moeda estrangeira | lei | LC 214, arts. 194, 197 e 199; Decreto 12.955, arts. 284, 288 e 291 |
| credito_cambio_tvm | `cred_titulo_divida` | Emissor de título de dívida (debênture, nota comercial) sem oferta pública: crédito como na operação de crédito, só no período em que o título é detido por contribuinte do regime específico | excedente_principal_selic | caixa, proporção art. 291, veda cooperativa, veda moeda estrangeira | lei | LC 214, art. 195, caput; Decreto, art. 289, caput |
| credito_cambio_tvm | `cred_titulo_oferta_publica` | Emissor de título de dívida com oferta pública regulada pela CVM: sem crédito | sem_credito |  | lei | LC 214, art. 195, § 1º, II; Decreto, art. 289, § 1º, II |
| credito_cambio_tvm | `cred_desconto_cessao` | Tomador de desconto, cessão de recebíveis ou antecipação de crédito: crédito sobre a parte do deságio que passa da curva DI pelo prazo da antecipação | excedente_curva_di | caixa, proporção art. 291, veda cooperativa, veda moeda estrangeira | lei | LC 214, arts. 196, 197 e 199; Decreto, arts. 284, 290 e 291 |
| securitizacao_faturizacao | `cred_securitizacao_faturiz` | Tomador de securitização ou de faturização (factoring): crédito sobre a parte do deságio que passa da curva DI | excedente_curva_di | caixa, proporção art. 291, veda cooperativa, veda moeda estrangeira | lei | LC 214, arts. 196, 197 e 199; Decreto, arts. 284, 290 e 291 |
| credito_cambio_tvm | `cred_tarifa_comissao` | Tarifas e comissões das operações de crédito, câmbio, títulos, securitização e faturização: crédito pelo tributo que o fornecedor pagou | valor_pago_pelo_fornecedor | admite regime específico | lei | LC 214, art. 198 e parágrafo único; Decreto, art. 292 e §§ 1º e 2º |
| credito_cambio_tvm | `cred_demais_financeiros_veda` | Demais serviços financeiros dos incisos I a V do art. 182 que a lei não permite expressamente: sem crédito | sem_credito |  | lei | LC 214, art. 199; Decreto, art. 293 |
| credito_cambio_tvm | `cred_importacao_servico` | Serviço financeiro importado: alíquota zero na importação quando o importador teria crédito no País, e sem crédito | sem_credito |  | lei | LC 214, art. 231; Decreto, art. 328, § 1º, II |
| arrend_oper_locacao | `cred_arrend_oper_parcela` | Arrendatário de arrendamento operacional: crédito sobre a parcela da contraprestação paga, pela alíquota da locação do bem | parcela_pela_aliquota | caixa | lei | LC 214, art. 203; Decreto, art. 296 |
| arrend_oper_alienacao | `cred_arrend_oper_alienacao` | Arrendatário de arrendamento operacional: crédito sobre o valor de alienação do bem, pela alíquota da venda | parcela_pela_aliquota | caixa | decreto | Decreto, art. 296 (só o Decreto traz); LC 214, art. 203 |
| arrend_fin_parcelas | `cred_arrend_fin_parcela` | Arrendatário de arrendamento financeiro: crédito sobre a parcela da contraprestação paga, pela alíquota dos serviços financeiros | parcela_pela_aliquota | caixa | lei | LC 214, art. 203; Decreto, art. 298 |
| arrend_fin_residual | `cred_arrend_fin_residual` | Arrendatário de arrendamento financeiro: crédito sobre o valor residual pago, pela alíquota da venda do bem | parcela_pela_aliquota | caixa | lei | LC 214, art. 203; Decreto, art. 298 |
| consorcio | `cred_consorcio_administracao` | Consorciado que compra a administração do consórcio: crédito pelo tributo que a administradora pagou | valor_pago_pelo_fornecedor |  | lei | LC 214, art. 205; Decreto, art. 300 |
| intermediacao_financeira | `cred_intermediacao` | Segurado, titular de capitalização ou consorciado que compra a intermediação: crédito se o fornecedor identificar o adquirente | valor_pago_pelo_fornecedor |  | lei | LC 214, arts. 206 e 228; Decreto, arts. 301, § 2º, e 325, §§ 2º a 4º |
| arranjo_pagamento | `cred_arranjo_credenciado` | Credenciado ou outro destinatário de arranjo de pagamento: crédito sobre a remuneração bruta devida à credenciadora ou a outro participante | valor_pago_pelo_fornecedor |  | lei | LC 214, art. 218; Decreto, arts. 311 a 313 |
| antecipacao_recebivel_arranjo | `cred_antecipacao_arranjo` | Tomador da liquidação antecipada de recebíveis de arranjos (cartão): crédito sobre a parte do desconto que passa da curva DI | excedente_curva_di | caixa | lei | LC 214, art. 219, § 5º; Decreto, art. 314, § 6º |
| programa_fidelizacao | `cred_fidelizacao_veda` | Adquirente de pontos de programa de fidelização: sem crédito | sem_credito |  | lei | LC 214, art. 219-A, II; Decreto, art. 315, II |
| mercado_organizado | `cred_mercado_organizado` | Adquirente de serviços de mercado organizado, infraestrutura de mercado e depositária central: crédito pelo valor pago pelo fornecedor | valor_pago_pelo_fornecedor |  | lei | LC 214, art. 221; Decreto, art. 317 |
| seguro | `cred_seguro_segurado` | Segurado do regime regular: crédito pelo tributo pago sobre o prêmio, depois das deduções identificáveis ao contrato | valor_pago_pelo_fornecedor |  | lei | LC 214, art. 223, §§ 1º e 2º; Decreto, art. 319, §§ 1º e 2º |
| previdencia_complementar | `cred_previdencia_veda` | Adquirente de previdência complementar: sem crédito | sem_credito |  | lei | LC 214, art. 226; Decreto, art. 321 |
| capitalizacao | `cred_capitalizacao` | Adquirente de título de capitalização do regime regular: crédito pela proporção do prêmio pago sobre os débitos extintos pela entidade | proporcao_debito_fornecedor |  | lei | LC 214, art. 225, § 5º; Decreto, art. 323, § 7º |
| gestao_recursos | `cred_gestao_investidor_veda` | Adquirente de gestão e administração de recursos prestada ao investidor (carteira administrada): sem crédito | sem_credito |  | lei | LC 214, art. 211; Decreto, art. 307 |
| ativo_virtual | `cred_ativo_virtual` | Adquirente de serviços de ativos virtuais do regime regular: crédito pelo valor pago pelo fornecedor | valor_pago_pelo_fornecedor |  | lei | LC 214, art. 230; Decreto, art. 327 |
| plano_saude | `cred_plano_saude_empregado` | Empresa que paga plano de saúde aos empregados e dependentes por cláusula compulsória de acordo ou convenção coletiva: crédito igual ao débito da operadora vezes a proporção dos empregados, sobre a parte que a empresa suporta | proporcao_debito_fornecedor | exige acordo, exige declaração | lei | LC 214, art. 238, parágrafo único (com o art. 57, § 3º, IV, f); Decreto, arts. 63, § 1º, VI, e 337 |
| plano_saude | `cred_plano_saude_veda` | Demais adquirentes de plano de assistência à saúde: sem crédito | sem_credito |  | lei | LC 214, art. 238, caput; Decreto, art. 337, caput |
| plano_funerario | `cred_plano_funerario_veda` | Adquirente de plano de assistência funerária: sem crédito (o art. 236 manda aplicar a saúde) | sem_credito |  | lei | LC 214, arts. 236 e 238; Decreto, art. 345 |
| plano_pet | `cred_plano_pet_veda` | Adquirente de plano de saúde de animais domésticos: sem crédito | sem_credito |  | lei | LC 214, art. 243; Decreto, art. 346 |
| arranjo_pagamento | `cred_vale_beneficio` | Empresa que fornece vale-transporte, vale-refeição ou vale-alimentação aos empregados: crédito igual ao débito do fornecedor apurado e extinto no regime financeiro | valor_pago_pelo_fornecedor |  | decreto | Decreto, art. 63, § 1º, VII (a letra do art. 57, § 3º, IV, da LC não conferida) |

## Anexo B. As cargas

### B.1 `Cad_Regra_Credito_Tomador` (28 linhas)

As 28 linhas do Anexo A, todas com `Situacao_Dado = provisorio` e vigência de 01/01/2027 a 31/12/9999. Por forma de cálculo: excedente_principal_selic (2), sem_credito (9), excedente_curva_di (3), valor_pago_pelo_fornecedor (8), parcela_pela_aliquota (4), proporcao_debito_fornecedor (2).

### B.2 Valores novos de `tipo_emprestimo` (2)

| Código | Descrição | Fundamento |
|-------------------|----------------------------------------|----------------------------------------|
| `debenture` | Debênture emitida pela empresa | LC 214, art. 195; Decreto, art. 289 |
| `nota_comercial` | Nota comercial emitida pela empresa | LC 214, art. 195; Decreto, art. 289 |

### B.3 Série nova em `Cad_Serie_Cotacao` (1)

| Nome | Tipo | Fonte | Uso legal | Observação |
|--------------------------|-------------|-----------|----------|-----------------------------------------|
| Selic diária (compromissadas de um dia) | indice_financeiro | banco_central | selic_diaria | LC 214, art. 194, II; Decreto, art. 288, II: taxa média das compromissadas com títulos públicos federais de um dia útil. Criar só se a série ainda não existir. |

As séries de **DI futuro** (`Uso_Legal_Cbs = di_futuro`, com `Data_Vencimento_Contrato`) não vêm na carga: entram pelo cadastro da empresa ou pela fonte de cotação que ela usar.

## Anexo C. Perguntas ao contador (C239 a C245)

Estão também no documento 188, que passa a ter 245 perguntas.

**C239 · LC 214, art. 194, e Decreto 12.955, art. 288 · Crédito do tomador de operação de crédito: principal, Selic e a conta da alíquota**

*Documento 200, seção 4.4 (Q200-3)*

A lei dá ao tomador crédito sobre as despesas financeiras pagas, depois de tirar (I) o principal e (II) o montante da Selic aplicada sobre o principal. O texto não diz sobre qual principal a Selic incide (o saldo devedor do período ou só o principal contido na parcela), de que data a Selic corre, nem se a alíquota se aplica à base como está escrito (o crédito é a base vezes a alíquota) ou "por dentro". O dicionário não tinha como guardar essas escolhas.

Pergunta: (a) a Selic incide sobre o saldo do principal no início do período entre o pagamento anterior (ou a contratação) e este pagamento, acumulada pelos dias úteis do período? (b) o principal da parcela é o que o contrato de amortização (Price, SAC, bullet) separa, e nos contratos sem tabela, o que o banco informar? (c) se a parcela paga menos o principal menos a Selic der negativo, a base é zero, sem aproveitar a diferença nas parcelas seguintes? (d) o crédito é a base vezes a alíquota da CBS e do IBS que o fornecedor paga, sem cálculo por dentro? (e) quando a parcela é paga com atraso, os juros de mora entram na despesa financeira?

Proposta do documento 200 (Q200-3): o ERP calcula como em (a) a (d), grava o saldo, o percentual da Selic e cada dedução na linha, marca a regra como provisória e só avisa; os juros de mora ficam de fora até a sua resposta; nada aplicado ao dicionário.

**C240 · LC 214, art. 195, e Decreto 12.955, art. 289 · Título de dívida: quem o detém e a oferta pública**

*Documento 200, seção 4.7 (Q200-4)*

O emissor de debênture ou de nota comercial só toma o crédito no período em que o título é detido por contribuinte do regime específico, e não toma se o título é de oferta pública regulada pela CVM. O título circula, e o emissor não vê o detentor. O decreto não diz como o emissor prova a condição do detentor, nem se a mudança de detentor no meio do mês divide o crédito do mês.

Pergunta: (a) o emissor depende da informação que a Plataforma der sobre o detentor de cada pagamento, ou pode usar a declaração do agente fiduciário ou do escriturador? (b) se não houver informação, o crédito fica retido, ou o emissor pode tomar por estimativa? (c) se o título muda de mãos entre o fim do período de juros e o pagamento, vale o detentor na data do pagamento? (d) a oferta pública com esforços restritos (CVM 160) conta como oferta pública para o § 1º?

Proposta do documento 200 (Q200-4): o crédito fica a apropriar até a Plataforma ou o usuário confirmar o detentor, vale o detentor na data do pagamento e a oferta de esforços restritos é tratada como oferta pública, só com aviso; nada aplicado ao dicionário.

**C241 · LC 214, art. 203, e Decreto 12.955, arts. 296 a 298 · Arrendamento mercantil: parcela inteira ou encargos, valor residual e alienação**

*Documento 200, seção 4.6 (Q200-5)*

A lei dá ao arrendatário crédito sobre o valor das parcelas e do valor residual, na medida do pagamento, pela alíquota da receita correspondente. O decreto, no arrendamento operacional, acrescenta o valor de alienação do bem (art. 296), e, no financeiro, separa as parcelas (alíquota dos serviços financeiros) do valor residual (alíquota da venda) (art. 298). Mas o fornecedor do arrendamento financeiro tributa só os encargos financeiros da parcela (art. 297, § 1º). Se o crédito do arrendatário incidir na parcela inteira, ele passa do tributo que o fornecedor pagou.

Pergunta: (a) no arrendamento financeiro, o crédito incide sobre a parcela inteira (leitura literal) ou só sobre os encargos financeiros embutidos? (b) o crédito do valor residual usa a alíquota da venda do bem mesmo quando o arrendatário exerce a opção de compra antes do fim do contrato? (c) a alienação do bem no arrendamento operacional, que só o decreto traz, vale para o arrendatário que compra o bem no fim do contrato? (d) para o arrendatário em regime específico ou optante do Simples, o crédito é sempre vedado?

Proposta do documento 200 (Q200-5): o crédito segue a leitura literal (parcela inteira), `Mov_Arrendamento_Parcela` guarda também os encargos informados pelo arrendador e o ERP avisa quando o crédito passa da proporção de encargos; a regra de alienação nasce com origem decreto; nada aplicado ao dicionário.

**C242 · LC 214, arts. 196 e 219, § 5º, e Decreto 12.955, arts. 290 e 314 · Curva DI: fórmula, prazo e empate de vencimentos**

*Documento 200, seção 4.5 (Q200-6)*

O crédito do tomador da cessão, do desconto, da antecipação de recebíveis e da factoring incide sobre o deságio que passa da curva de juros futuros da taxa DI pelo prazo da antecipação. O decreto manda usar o contrato de DI futuro de vencimento mais próximo e, no empate, a menor taxa (art. 290, parágrafo único); para a antecipação de arranjos, a dedução do fornecedor usa a maior (art. 314, § 2º). Nem a lei nem o decreto escrevem a fórmula da curva, a contagem dos dias, nem de qual dia vem a taxa.

Pergunta: (a) o valor da curva DI é o valor líquido antecipado capitalizado pela taxa DI do contrato escolhido, em dias úteis sobre 252 (Valor_Liquido × ((1 + taxa)^(dias úteis ÷ 252) − 1))? (b) a taxa é a de fechamento do dia da operação? (c) no empate, o crédito do tomador usa a menor taxa e o débito do fornecedor a maior, mesmo no mesmo recebível, ou deve haver uma só taxa? (d) quando o prazo é maior que o último vencimento do DI negociado, vale o último contrato? (e) o deságio que passa da curva pode ser negativo (deságio menor que a curva), caso em que o crédito é zero?

Proposta do documento 200 (Q200-6): o ERP aplica (a), (b) e (e), usa a menor taxa no crédito do tomador e a maior na dedução do fornecedor, como cada artigo escreve, e grava a taxa, a série e o prazo em cada recebível; nada aplicado ao dicionário.

**C243 · Decreto 12.955, art. 291 · Proporção do débito que o fornecedor extinguiu: onde vale**

*Documento 200, seção 4.3 (Q200-7)*

O art. 291 diz que o crédito dos arts. 288 a 290 do decreto (empréstimo, título de dívida, desconto e cessão) é integral se o fornecedor extinguiu todo o débito ou se a base dele foi zero ou negativa, proporcional se extinguiu em parte, e nenhum se não pagou. O texto não cita os créditos do arrendamento (arts. 296 e 298) nem o da antecipação de recebíveis de arranjos (art. 314, § 6º).

Pergunta: (a) a proporção do art. 291 vale só para os arts. 288 a 290, como está escrito? (b) o crédito do arrendamento e o da antecipação de cartão não dependem do que o fornecedor extinguiu? (c) quando o fornecedor extingue o débito depois, o tomador apropria a diferença no mês em que a Plataforma informar, sem refazer os meses anteriores? (d) a proporção é por pagamento, por fornecedor ou por mês?

Proposta do documento 200 (Q200-7): a proporção vale só para as regras de empréstimo, título e desconto (Aplica_Proporcao_Extincao), é por pagamento, e a diferença entra no mês da informação; nada aplicado ao dicionário.

**C244 · Decreto 12.955, arts. 63 e 337 · Plano de saúde dos empregados e vales: acordo coletivo, proporção e fórmula**

*Documento 200, seções 4.9 e 4.10 (Q200-8 e Q200-9)*

O plano de saúde dos empregados dá crédito igual ao débito de CBS da operadora vezes a proporção dos empregados, sobre a parte que a empresa suporta, e só enquanto o acordo ou a convenção coletiva vigora e até seis meses depois (art. 63, §§ 1º, VI, e 5º; art. 337). O art. 337 trata da declaração à RFB, dos descontos do e-Social e do documento fiscal da empresa, e remete a ato conjunto não publicado. Para os vales (art. 63, § 1º, VII), o decreto diz apenas que o crédito é equivalente ao débito do fornecedor.

Pergunta: (a) o plano que cobre também sócios e administradores, ou dependentes além do que o acordo prevê, fica fora do crédito pelo prêmio proporcional? (b) quando o acordo coletivo dá o plano mas deixa a escolha da operadora com o empregado (reembolso), há crédito? (c) o prazo de seis meses conta do fim da vigência do instrumento ou da última renovação? (d) a proporção dos empregados é a do mês do crédito ou a do mês de competência do prêmio? (e) para os vales, como o crédito se reparte entre as empresas que compram do mesmo emissor, e há crédito sobre a taxa de administração além do valor carregado?

Proposta do documento 200 (Q200-8 e Q200-9): o plano de saúde é calculado como o art. 337 escreve, só com acordo registrado; sócios e administradores ficam fora; os vales só registram o que o fornecedor informar; nada aplicado ao dicionário.

**C245 · Decreto 12.955, arts. 197, 284 e 480, e LC 214, arts. 271 e 233 · Crédito do tomador em 2026, cooperativa de crédito e moeda estrangeira**

*Documento 200, seções 4.8 e 4.11 (Q200-10)*

Em 2026 a CBS dos serviços financeiros é de 0,9% (art. 480, I), mas a descrição do crédito do tomador não traz data, e a soma de alíquotas do art. 233 começa em 2027. A lei veda o crédito do associado de cooperativa de crédito que exerceu a opção do art. 271 e do tomador de operação referenciada em moeda estrangeira, mas mantém o crédito das tarifas e comissões (art. 198).

Pergunta: (a) o tomador tem crédito de CBS pelos serviços financeiros em 2026, e em qual regra de cálculo? (b) se não tem, o crédito começa em 01/01/2027 mesmo para parcelas de contratos antigos pagas em 2027? (c) o que é "referenciada em moeda estrangeira": a operação em moeda estrangeira, a indexada ao câmbio, ou as duas? (d) o associado de cooperativa que não exerceu a opção do art. 271 tem crédito normal?

Proposta do documento 200 (Q200-10): as regras nascem com vigência a partir de 01/01/2027, a vedação de moeda estrangeira vale para as duas hipóteses de (c), e o ERP avisa; nada aplicado ao dicionário.

# Origem: documento 216

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Imposto Seletivo de bebidas, fumígenos, minerais e prognósticos: o que a MP 1.399/2026 e a LC 214 pedem do modelo — Documento 216

> **O que este documento faz.** Você escolheu desenhar o **Imposto Seletivo (IS)** dos grupos que o dicionário ainda não calcula: **bebidas alcoólicas, bebidas açucaradas, fumígenos, bens minerais (com o gás natural) e concursos de prognósticos**. Os veículos, as aeronaves e as embarcações já estão no documento 204. Li o texto da **Medida Provisória 1.399/2026** (arts. 1º a 19 e Anexos IV a VI), os **arts. 409 a 438 e 244 a 250 da LC 214**, com a LC 227, e cruzei o Anexo IV com a **Tipi** que você enviou. Agora você acrescentou que **"qualquer NCM no futuro pode ter IS"**. Por isso o desenho **não trava o IS em grupos**: quem manda é a linha de `Cad_NCM_Imposto_Seletivo`, de qualquer NCM, e o Motor não tem lista fixa de grupos. Resultado: **7 entidades novas, 7 campos novos em `Cad_NCM_Imposto_Seletivo`, 5 domínios abertos novos, 17 regras e 18 avisos** do Motor, e **11 perguntas ao contador** (C324 a C334).
>
> **Nada foi aplicado ao dicionário.** Ele está na revisão 42 (1.206 entidades e 13.895 campos). O documento 215 também espera o "consolidar". A carga das alíquotas (Anexo B) é **provisória** e só entra quando você aprovar.

> **Atualização de 12/11/2026 (D-N575).** Você respondeu "Q216-1 a Q216-6 - Seguir com as recomendações": o documento está **aprovado inteiro** (7 entidades, 7 campos novos, 5 domínios abertos, carga provisória do Anexo B, 17 regras, 18 avisos, o texto literal da MP onde diverge da Tipi e o valor informado quando o valor de referência não sair da regra). **Nada foi aplicado ao dicionário:** entra no próximo "consolidar" (não pedido). Não há pergunta aberta com você neste documento; ficam as perguntas ao contador C324 a C334.

*Fontes: Medida Provisória 1.399, de 4 de novembro de 2026 (Planalto), arts. 1º a 19 e Anexos I a VI, com efeitos a partir de 2 de fevereiro de 2027; LC 214/2025 compilada com a LC 227/2026 (Planalto, texto de 10/11/2026), Livro II (arts. 409 a 438), arts. 244 a 250 e Anexo XVII; Tipi enviada por você (70 linhas de NCM e Ex nas posições envolvidas). Dicionário: revisão 42; documentos 196 e 204 (veículos); documento 215 aguardando consolidação.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O que a lei fixa.** O IS é monofásico e sem crédito (art. 410). Os grupos do art. 409, § 1º, são sete: veículos, embarcações e aeronaves, fumígenos, bebidas alcoólicas, bebidas açucaradas, bens minerais e concursos de prognósticos e *fantasy sport*. A lista de NCM está no **Anexo XVII**. A MP 1.399 deu os **números provisórios** de 2027: o Anexo IV (alíquotas ad valorem e específicas de bebidas e fumígenos), o Anexo VI (redução do pequeno produtor de bebida alcoólica), 0,5% para os prognósticos (art. 7º) e as regras transitórias do art. 6º, **até 31/12/2027**. A lei ordinária das alíquotas de 2028 em diante ainda não existe (art. 15: projeto até 31/05/2027).
- **O dicionário já cobre a espinha.** `Cad_NCM_Imposto_Seletivo` (NCM, alíquota, grupo, fator), `Cad_Is_Hipotese_Base` (contribuinte e base por hipótese do art. 412) e `Mov_Apuracao_Tributo_Item` (quantidade, valor específico, valor de referência informado) já existem. Falta o que o texto pede para **bebida, fumígeno, mineral e prognóstico**: o teor alcoólico e a vintena do produto, a metodologia do valor de referência, a faixa de pequeno produtor e o volume do ano anterior, a memória do cálculo por item, a declaração do gás natural e a receita própria dos concursos.
- **A regra nova: qualquer NCM pode ter IS.** Nenhuma entidade nova fixa grupo ou NCM. A **linha da NCM** diz se há IS, qual é o grupo, o tipo (ad valorem, específica ou mista) e se exige ficha do produto (`Exige_Ficha_Produto`). A **ficha do produto** vale para qualquer NCM. O **cálculo por item** (`Mov_Is_Produto_Apuracao`) lê a linha e não conhece produto. Quando o legislador pôr IS em outra NCM, basta nova linha com vigência; o escalonamento de 2029 a 2033 do art. 422, § 5º, também entra só como novas versões da linha.
- **O que a MP tem de estranho em relação à Tipi** (seção 5): o Anexo IV "Inicial" é igual à Tipi em todas as linhas, mas põe **toda a 24.01 e toda a 24.04 a 30%**, enquanto a Tipi tem NT em parte; **não exclui o álcool etílico** (Tipi 5,2%) da linha de 24%; e trata o "pequeno produtor" por **produção** no Anexo VI e por **fornecimento** no art. 6º, IV.
- **Proposta:** 7 entidades novas (`Cad_Is_Produto_Ficha`, `Cad_Is_Valor_Referencia_Regra`, `Cad_Is_Pequeno_Produtor_Faixa`, `Mov_Is_Pequeno_Produtor_Volume`, `Mov_Is_Produto_Apuracao`, `Mov_Is_Gas_Natural_Declaracao` e `Mov_Prognostico_Receita_Periodo`), 7 campos em `Cad_NCM_Imposto_Seletivo`, 5 domínios abertos, 17 regras e 18 avisos. **Carga provisória** de 25 linhas de NCM, 3 faixas de pequeno produtor, 4 regras de valor de referência e a alíquota de prognósticos (Anexo B).
- **O que não li e pesa:** o **ato do chefe do Poder Executivo do art. 414, § 2º** (metodologia do valor de referência; ainda não publicado), o **Decreto 7.212** (arts. 212-B e 220-A, que a MP cita para o cigarro), a **lei ordinária de 2028**, o **regulamento** do art. 18 da MP e a **forma da declaração do gás natural**. Nada disso trava o desenho; trava a carga de 2028 em diante.

## 2. O que li

| Fonte | O que li | Observação |
|---|---|---|
| MP 1.399/2026 (Planalto) | Arts. 1º a 19 e Anexos IV, V e VI; os Anexos I a III já tinham sido lidos no documento 204 | Texto oficial. Efeitos a partir de 02/02/2027; vale até a lei do art. 15 produzir efeitos |
| LC 214/2025 compilada (com a LC 227/2026) | Arts. 409 a 438 (Livro II) e 244 a 250 (prognósticos); Anexo XVII | Texto compilado de 10/11/2026 |
| Tipi (planilha enviada por você) | As posições 2202.10, 2203, 2204, 2205, 2206, 2208, 2401 a 2404, 2601, 2709.00.10, 2711.11 e 2711.21: 70 linhas | Comparei cada linha com o Anexo IV |
| Dicionário, revisão 42 | `Cad_NCM_Imposto_Seletivo`, `Cad_Is_Hipotese_Base`, `Mov_Is_Veiculo_Apuracao`, `Mov_Apuracao_Tributo_Item`, documentos 196 e 204 | Para não duplicar o que já existe |

Não li: o Decreto 7.212 (arts. 212-B e 220-A), o ato do art. 414, § 2º, a lei ordinária de 2028 e o regulamento do art. 18 da MP, porque não existem ou não foram enviados.

## 3. O que o dicionário já tem

| Peça | O que faz | O que falta para este grupo |
|---|---|---|
| `Cad_NCM_Imposto_Seletivo` | Por NCM (qualquer nível) e Ex: tipo de alíquota, alíquota ad valorem, valor específico, unidade, grupo, modo (fixa ou composta), alíquota inicial, fatores, tabela de ajuste, piso; com vigência | Faixa de teor alcoólico, condição do produto, teto da alíquota (minerais), atualização pelo IPCA, e se exige ficha (7 campos novos) |
| `Cad_Is_Hipotese_Base` | Por hipótese do art. 412 e grupo: contribuinte e base (valor de venda, de referência, aduaneiro mais II, receita própria etc.) | Nada: já tem as 11 linhas de partida, inclusive a regra da maior base dos fumígenos importados |
| `Mov_Is_Veiculo_Apuracao` | Memória do cálculo do IS do veículo | Serve só ao veículo. Bebida, fumígeno e mineral precisam de memória própria (`Mov_Is_Produto_Apuracao`) |
| `Mov_Apuracao_Tributo_Item` | Linha de apuração do item, com quantidade tributada, valor específico por unidade, hipótese de base e valor de referência informado | Recebe o resultado do IS; já tem os campos, sem mudança |
| `Cad_Classe_Sistema` | Domínios abertos, entre eles `grupo_produto_is`, `hipotese_fato_gerador_is`, `tipo_base_calculo_is` | 5 domínios novos (6.3) |
| `Cad_Serie_Cotacao` | Séries de cotação e índices | Guarda o IPCA e as cotações de bolsa dos minerais |
| `Mov_Processo_Prognostico` | **Não tem relação:** é o prognóstico de risco do processo judicial (Fase 8) | O nome é parecido, o assunto é outro; a entidade nova usa `Mov_Prognostico_Receita_Periodo` |

**Regras que já valem (suas decisões):** a NCM dá o grupo e a alíquota; o valor de referência é informado por item até o ato do art. 414, § 2º (Q196-9); embalagem primária é aviso, sem campo próprio (Q196-11); o Motor nunca bloqueia (D-N284).

## 4. O que o texto diz

### 4.1 Grupos, incidência e não incidência

- **Grupos do art. 409, § 1º:** I veículos; II embarcações e aeronaves; III fumígenos; IV bebidas alcoólicas; V bebidas açucaradas; VI bens minerais; VII concursos de prognósticos e *fantasy sport*. O § 2º limita **fumígenos e bebidas alcoólicas à embalagem primária**.
- **Incidência única, sem crédito** (art. 410). **Fatos geradores** (art. 412, I a VIII): primeiro fornecimento, arrematação, transferência não onerosa, incorporação ao ativo, extração, consumo pelo fabricante, fornecimento ou pagamento do serviço, importação.
- **Não incide** (art. 413): energia elétrica e telecomunicações, e bens e serviços com alíquota reduzida pelo art. 9º, § 1º, da EC 132. A MP, art. 5º, acrescenta caminhões e o uso operacional das Forças Armadas e da segurança pública (já no documento 204). Exportação: arts. 426 e 427 (empresa comercial exportadora).
- **Contribuinte e responsável** (arts. 424 e 425): fabricante, importador, arrematante, extrator, fornecedor do serviço; o adquirente do gás natural responde se o destino é diverso.

### 4.2 Base de cálculo

- **Art. 414:** valor de venda; valor de arremate; **valor de referência** na transação não onerosa, no consumo, na extração de mineral e na **comercialização e importação de fumígenos** (LC 227); valor contábil na incorporação ao ativo; **receita própria** dos prognósticos; valor de mercado nas demais hipóteses. O § 2º remete a **metodologia do valor de referência a ato do chefe do Poder Executivo** (não publicado). O § 3º usa o preço de varejo dos fumígenos.
- **Art. 417:** não integram a base a CBS, o IBS e o próprio IS, e os descontos incondicionais e a bonificação nas mesmas condições; **na alíquota específica a bonificação conta na quantidade** (§ 3º); **até 31/12/2032 o ICMS e o ISS também ficam de fora** (§ 4º). **Art. 418:** devolução gera abatimento.
- **Importação (art. 434):** base ad valorem = valor aduaneiro mais o Imposto de Importação; nos **fumígenos, a maior** entre o valor de referência e essa soma; pagamento no registro da declaração; suspensão em regime aduaneiro; loja franca.

### 4.3 Alíquotas: Anexo IV da MP 1.399

A alíquota ad valorem é **Inicial × Fator de conversão = Final**. A Inicial é a da Tipi (art. 3º, § 1º, III); o fator compensa a exclusão dos tributos da base (art. 3º, § 3º). Na importação entra ainda o **fator de ajuste do art. 8º** (1,45 nas bebidas; 1,17 em veículos, aeronaves e embarcações; 1,00 nos demais, e 1,00 nos fumígenos de base "a maior"), cumulativo com o de conversão.

| Produto | Inicial | Fator | Final | Específica |
|---|---|---|---|---|
| Bebidas açucaradas, 2202.10.00 | 2,6 | 1,00 | 2,6 | - |
| Cervejas de malte, 22.03 | 3,9 | 1,07 | 4,2 | - |
| 22.04 (exceto vinhos da madeira, do porto e de xerez) e 22.06 (exceto mais de 14%) | 6,5 | 1,23 | 8,0 | - |
| 22.05 | 9,75 | 1,23 | 12,0 | - |
| Vinhos da madeira, do porto e de xerez (4 códigos), 2206.00.90 com mais de 14%, 2208.90.00 refrescante com menos de 8% | 13 | 1,23 | 16,0 | - |
| 2208.40.00 exceto melaço | 16,25 | 1,23 | 20,0 | - |
| Demais da 22.08 (inclui melaço) | 19,5 | 1,23 | 24,0 | - |
| Cigarros (2402.20.00 exceto Ex 01) e cigarrilhas (2402.10.00 Ex 01) | 66,7 | 1,00 | 66,7 | R$ 3,50 por vintena |
| Demais fumígenos, 24.01 a 24.04 | 30,0 | 1,25 | 37,5 | - |

**Transição de 2027 (MP, art. 6º, até 31/12/2027):** o valor de referência dos fumígenos é **15% do preço de venda a varejo tabelado**, ou o **valor líquido da primeira operação entre partes não relacionadas** quando não há preço tabelado; as **alíquotas específicas de bebidas e fumígenos ficam em zero, salvo cigarros e cigarrilhas**; os **bens minerais extraídos têm alíquota zero**; as notas complementares da Tipi dos veículos (documento 204) seguem. **Art. 7º:** prognósticos a **0,5%**.

### 4.4 Pequeno produtor de bebida alcoólica

O art. 6º, IV, reduz a alíquota **ad valorem** das bebidas alcoólicas quando o volume de fornecimento de álcool não passa de **250.000 litros**: volume = soma, em litros de álcool, do **teor alcoólico × volume de cada bebida**. O § 1º define o pequeno produtor (cervejaria, vinícola, produtor de licores, destilaria, associação ou cooperativa integrada só por pequenos produtores) e soma todos os estabelecimentos e as partes relacionadas. **Anexo VI:** até 50.000 litros, 40%; acima de 50.000 até 125.000, 20%; acima de 125.000 até 250.000, 10%. O volume é o do **ano-calendário anterior**.

### 4.5 Fumígenos

O art. 422, § 1º, I, exige **ad valorem cumulada com específica** para **todo o código 24.02**. A MP só traz a específica (R$ 3,50 por vintena) dos cigarros e das cigarrilhas do art. 3º, § 1º, II (valores do art. 212-B do Decreto 7.212 vigentes na publicação). O art. 436 manda **atualizar as alíquotas específicas pelo IPCA uma vez por ano**. A MP, art. 17, mantém o **preço mínimo de venda a varejo de cigarros** do art. 220-A do Decreto 7.212.

### 4.6 Bens minerais e gás natural

Alíquota **máxima de 0,25%** sobre bens minerais extraídos (art. 422, § 2º, LC 227); a MP põe **zero em 2027**. Anexo XVII: 2601 (minérios de ferro), 2709.00.10 (petróleo), 2711.11.00 e 2711.21.00 (gás natural). **Art. 423:** o gás natural destinado a insumo industrial e a combustível para transporte tem alíquota **zero**, mediante **declaração do adquirente ou do importador**; destino diverso obriga a recolher pela alíquota do art. 422, § 2º, com multa e juros do art. 29, § 2º (adquirente como responsável, importador como contribuinte).

### 4.7 Concursos de prognósticos e *fantasy sport*

O regime dos arts. 244 a 250 trata a **receita própria** como base: arrecadação menos as **premiações** e as **destinações obrigatórias por lei** (art. 245). O art. 414, V, usa a mesma base para o IS, com alíquota de **0,5%** (MP, art. 7º). No meio virtual o apostador é identificado na obrigação acessória (art. 248); o serviço virtual prestado a residente no exterior é exportação e fica imune ao IBS e à CBS (art. 250); quanto ao IS, é a C328.

### 4.8 Apuração, pagamento e vigência

- **Apuração mensal** que consolida os estabelecimentos, com pagamento centralizado e *split payment* (arts. 430 a 433). **Extinção do débito** (MP, art. 14): pagamento, *split payment*, pagamento pelo responsável, abatimento da devolução e compensação (Lei 9.430, arts. 73 e 74). **Apuração assistida** (MP, art. 12) e cancelamento de documento (art. 11).
- **Vigência da MP:** efeitos de 02/02/2027 até a lei de 2028 (arts. 15 e 19). O projeto da lei é para 31/05/2027. **Escalonamento do art. 422, § 5º:** de 2029 a 2033 as alíquotas de fumígenos, bebidas alcoólicas e bebidas açucaradas incorporam, aos poucos, o diferencial do ICMS.

## 5. Achados e leituras minhas

1. **O Anexo IV "Inicial" é igual à Tipi em todas as linhas que conferi.** A MP copiou a Tipi (art. 3º, § 1º, III) e multiplicou pelo fator.
2. **Álcool etílico (2208.90.00 Ex 01):** a Tipi tem 5,2%, mas a MP **não o exclui** da linha "demais da 22.08" (24%). Lido ao pé da letra, o álcool etílico pagaria 24%. É a **C324**.
3. **Fumo (24.01) e desperdícios:** a Tipi tem **NT** em 2401.10.xx e 2401.30.00 (fumo não manufaturado e desperdícios), mas o Anexo IV põe **30 × 1,25 = 37,5% em toda a 24.01**. É a **C325**.
4. **24.04:** a Tipi tem 0%, 10% e 30%, e o Anexo IV põe 37,5% em todos. Também **C325**.
5. **Cigarro sem tabaco (2402.90.00 Ex 01):** a Tipi tem 300%, a MP o põe na linha dos "demais fumígenos" (37,5%), mas o art. 422, § 1º, I, da LC 214 exige ad valorem **e** específica para toda a 24.02. Também **C325**.
6. **Cigarros feitos à mão (2402.20.00 Ex 01):** a MP os tira da linha mista; caem nos 37,5%.
7. **Mostos de uva** (2204.22.20, 2204.29.20, 2204.30.00) ficam na linha da 22.04 (8,0%), embora não sejam bebida pronta. Sem exceção no texto; **C324**.
8. **Pequeno produtor:** o art. 6º, IV, fala em volume de **fornecimento**; o cabeçalho do Anexo VI, em volume de **produção acumulada**. O art. 422, § 8º, I, da LC 214 fala em "volume de produção". O modelo guarda o critério usado (`Criterio_Volume`). **C329.**
9. **A coluna "Final" é arredondada** (3,9 × 1,07 = 4,173, e a tabela diz 4,2). Nas linhas fixas o Motor usa a Final da tabela; na importação multiplica os três fatores, com o arredondamento do parâmetro da empresa (C256).
10. **A específica das bebidas é zero na MP.** O art. 422, § 1º, II, manda considerar teor × volume, mas a tabela traz "-" e o art. 6º, II, zera. O modelo calcula em litros de álcool puro, para quando a lei der o valor.
11. **O valor de referência dos fumígenos é regra transitória** (até 31/12/2027); a regra definitiva depende do ato do art. 414, § 2º. Por isso `Cad_Is_Valor_Referencia_Regra` tem vigência e o campo `Ato_Metodologia_Publicado`.
12. **A alíquota dos minerais em 2028** depende da lei ordinária; o teto é 0,25%. A MP põe zero até 31/12/2027. **C331.**
13. **Gás natural:** o art. 423 faz a alíquota zero depender de **declaração**; a forma é do regulamento. O modelo guarda a declaração, a destinação efetiva e o recolhimento no destino diverso. **C330.**
14. **Bebidas açucaradas:** só o código 2202.10.00 (Anexo XVII), fator 1,00. A **Nota Complementar 22-1 da Tipi** entra no cálculo das **estimativas** dos fatores (art. 3º, § 4º, V, b), e não na alíquota. **C333.**
15. **Não incide:** energia, telecomunicações e bens com alíquota reduzida pela EC 132 (art. 413). O item grava o motivo em `Hipotese_Excecao`.
16. **Qualquer NCM pode ter IS:** o desenho já aceita. A linha de `Cad_NCM_Imposto_Seletivo` aceita qualquer NCM, em qualquer nível, o grupo vem do domínio aberto e o campo novo `Exige_Ficha_Produto` diz se há dado extra. `Mov_Is_Produto_Apuracao` e `Cad_Is_Valor_Referencia_Regra` não citam produto.

## 6. Proposta

### 6.1 Como as peças se encaixam

1. O item da nota (ou da Duimp) traz a **NCM e o Ex da Tipi** (`ID_Ex_Tipi`).
2. O Motor procura a linha vigente de `Cad_NCM_Imposto_Seletivo` na data do fato gerador: o **Ex vence o código** e o **código mais longo vence o mais curto**. Sem linha, não há IS e o Motor não avisa. A linha dá o grupo, o tipo, a alíquota inicial, o fator, a unidade da específica, o teto e se exige ficha.
3. Se `Exige_Ficha_Produto`, o Motor lê a ficha vigente (`Cad_Is_Produto_Ficha`): teor, volume, vintena, condição, preço tabelado.
4. O grupo e a operação escolhem a linha de `Cad_Is_Hipotese_Base` (contribuinte e base).
5. Se a base é o valor de referência, `Cad_Is_Valor_Referencia_Regra` diz como calcular; sem regra, vale o `Valor_Referencia_Informado` do item (Q196-9).
6. Nas bebidas alcoólicas, o Motor confere o volume do ano anterior em `Mov_Is_Pequeno_Produtor_Volume` e aplica a redução da faixa.
7. O resultado vai para `Mov_Is_Produto_Apuracao` (a memória) e para `Mov_Apuracao_Tributo_Item` (o valor). Gás natural com alíquota zero guarda a declaração; prognósticos usam `Mov_Prognostico_Receita_Periodo`, sem item de nota.

### 6.2 As entidades novas

#### `Cad_Is_Produto_Ficha` (Contabilidade & Fiscal, com vigência, 18 campos)

A ficha do produto sujeito ao Imposto Seletivo quando a linha da NCM pede dados que a NCM sozinha não traz (`Exige_Ficha_Produto`). Hoje serve às bebidas e aos fumígenos: o teor alcoólico, o volume da embalagem, as unidades por embalagem (a vintena do cigarro), a condição que escolhe a linha de alíquota, o preço de venda a varejo tabelado e a marca da embalagem primária. É o dado do produto que a NCM sozinha não traz.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Is_Produto_Ficha` | identificador | Chave. |
| `ID_Is_Produto_Ficha_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Is_Produto_Ficha_Versao). ID_Is_Produto_Ficha é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico) --- identidade | O produto da ficha. Vale para qualquer produto cuja NCM tenha linha vigente em `Cad_NCM_Imposto_Seletivo`, de qualquer grupo: a ficha não é exclusiva de bebida e fumígeno. |
| `Teor_Alcoolico_Percentual` | número, opcional | Teor alcoólico em % v/v a 20 °C (MP 1.399, art. 6º, § 1º, IV). Obrigatório nas bebidas alcoólicas: escolhe a linha (acima de 14%, abaixo de 8%) e calcula o litro de álcool. |
| `Volume_Liquido_Litros` | número, opcional | Volume líquido da embalagem primária, em litros. |
| `Litros_Alcool_Puro_Por_Embalagem` | número, opcional | Teor × volume ÷ 100. A LC 214, art. 422, § 1º, II, manda a alíquota específica considerar o produto do teor alcoólico pelo volume. Calculado e gravado. |
| `Unidades_Por_Embalagem` | número, opcional | Unidades da embalagem primária. No cigarro, 20 é a vintena (o maço); a alíquota específica é por vintena. |
| `ID_Condicao_Produto_Is` | referência (Cad_Classe_Sistema, domínio = condicao_produto_is), opcional | A condição do produto: vinho da madeira, do porto ou de xerez; aguardente de cana de melaço ou não; bebida refrescante; cigarro feito à mão. O Ex da Tipi do item (`ID_Ex_Tipi`) é que escolhe a linha da NCM; a condição serve de conferência (aviso 4). Domínio aberto. |
| `Embalagem_Primaria` | booleano | Verdadeiro se a unidade vendida é a embalagem em contato direto com o produto e destinada ao consumidor final (LC 214, art. 409, § 2º). Falso gera o aviso 5. |
| `Preco_Venda_Varejo_Tabelado` | número, opcional | Preço de venda a varejo tabelado do fumígeno, base do valor de referência de 15% (MP 1.399, art. 6º, I, a). Vazio quando não há preço tabelado. |
| `Data_Preco_Varejo` | data, opcional | A data do preço tabelado. |
| `Fonte_Preco_Varejo` | texto, opcional | O ato ou a lista que tabela o preço (por exemplo, o preço mínimo de venda de cigarros do art. 220-A do Decreto 7.212, que o art. 17 da MP mantém). |
| `Atributos_Complementares` | texto, opcional | Atributos que uma lei futura venha a exigir de qualquer NCM (por exemplo, teor de açúcar de bebida), em pares nome=valor, até que viram campo próprio. O Motor ignora; o aviso 17 lembra de propor o campo. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A ficha nasce provisória até o responsável fiscal validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Is_Valor_Referencia_Regra` (Contabilidade & Fiscal, com vigência, 18 campos)

A metodologia do valor de referência do Imposto Seletivo por grupo de produto e por hipótese: o percentual de 15% sobre o preço de varejo dos fumígenos, o valor líquido da primeira operação entre partes não relacionadas, a cotação de bolsa ou de agência dos minerais. Guarda se o ato do art. 414, § 2º, já foi publicado.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Is_Valor_Referencia_Regra` | identificador | Chave. |
| `ID_Is_Valor_Referencia_Regra_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Is_Valor_Referencia_Regra_Versao). ID_Is_Valor_Referencia_Regra é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Grupo_Produto_Is` | referência (Cad_Classe_Sistema, domínio = grupo_produto_is) --- identidade | O grupo do art. 409, § 1º, ou o grupo que lei futura acrescentar ao domínio aberto (fumígenos, bens minerais, e qualquer outro quando o ato do art. 414, § 2º, os alcançar). |
| `ID_Hipotese_Fato_Gerador_Is` | referência (Cad_Classe_Sistema, domínio = hipotese_fato_gerador_is) --- identidade | A hipótese do art. 412 a que a regra vale: comercialização, importação, extração, transferência não onerosa, consumo pelo fabricante. |
| `ID_Metodologia_Valor_Referencia` | referência (Cad_Classe_Sistema, domínio = metodologia_valor_referencia_is) --- identidade | A metodologia: percentual do preço de varejo, valor líquido da primeira operação, cotação ou índice de bolsa ou agência, valor de mercado, valor informado. Domínio aberto. |
| `Condicao_Preco_Tabelado` | enumeração {com_preco_tabelado, sem_preco_tabelado, indiferente} --- identidade | Se o produto tem preço de venda tabelado no varejo (MP 1.399, art. 6º, I, a) ou não (alínea b). |
| `Percentual_Sobre_Base` | número, opcional | O percentual aplicado à base da metodologia: 15 sobre o preço de varejo (MP, art. 6º, I, a). |
| `ID_Serie_Cotacao` | referência (Cad_Serie_Cotacao), opcional | A série de cotação, índice ou preço quando a metodologia é de bolsa ou de agência (LC 214, art. 414, § 2º). |
| `Exclui_Tributos_Do_Valor` | booleano | Verdadeiro quando o valor líquido exclui o ICMS, a CBS e o IBS (MP, art. 6º, I, b). |
| `Exige_Parte_Nao_Relacionada` | booleano | Verdadeiro quando só vale a primeira operação entre partes não relacionadas (LC 214, art. 5º, §§ 2º a 5º, por remissão da MP). |
| `Base_Importacao_Maior_Valor` | booleano | Verdadeiro nos fumígenos importados com alíquota ad valorem: a base é a maior entre o valor de referência e o valor aduaneiro mais o Imposto de Importação (LC 214, art. 434, § 2º-A). |
| `Ato_Metodologia_Publicado` | booleano | Falso enquanto o ato do chefe do Poder Executivo do art. 414, § 2º, não foi publicado: a linha é a regra transitória da MP e vale até 31/12/2027 (art. 6º). |
| `Fundamento_Legal` | texto | MP 1.399/2026, art. 6º, I; LC 214, arts. 414 e 434. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Is_Pequeno_Produtor_Faixa` (Contabilidade & Fiscal, com vigência, 12 campos)

A tabela do Anexo VI da MP 1.399: a redução da alíquota ad valorem das bebidas alcoólicas por faixa de volume de álcool do pequeno produtor, e o limite de 250 mil litros.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Is_Pequeno_Produtor_Faixa` | identificador | Chave. |
| `ID_Is_Pequeno_Produtor_Faixa_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Is_Pequeno_Produtor_Faixa_Versao). ID_Is_Pequeno_Produtor_Faixa é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `Volume_Alcool_Litros_Minimo` | número --- identidade | Início da faixa, em litros de álcool, exclusivo (0 na primeira faixa). |
| `Volume_Alcool_Litros_Maximo` | número --- identidade | Fim da faixa, em litros de álcool, inclusive (50.000, 125.000 e 250.000). |
| `Percentual_Reducao` | número | A redução da alíquota ad valorem: 40, 20 ou 10 (MP, Anexo VI). |
| `Volume_Limite_Pequeno_Produtor` | número | O teto do conceito de pequeno produtor: 250.000 litros de álcool (MP, art. 6º, IV). |
| `Fundamento_Legal` | texto | MP 1.399/2026, art. 6º, IV e § 1º, e Anexo VI. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Mov_Is_Pequeno_Produtor_Volume` (Contabilidade & Fiscal, sem vigência, 16 campos)

O volume do ano-calendário anterior que enquadra a empresa como pequeno produtor de bebida alcoólica, somando todos os estabelecimentos e as partes relacionadas, e a faixa de redução que daí resulta.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Is_Pequeno_Produtor_Volume` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | O contribuinte. O volume soma todos os seus estabelecimentos (MP, art. 6º, § 1º, II, a). |
| `Ano_Calendario_Base` | número | O ano-calendário anterior ao da apuração, que é o que a MP manda considerar. |
| `ID_Tipo_Pequeno_Produtor` | referência (Cad_Classe_Sistema, domínio = tipo_pequeno_produtor_is) | Cervejaria, vinícola, produtor de licores, destilaria, ou associação ou cooperativa (MP, art. 6º, § 1º, III). |
| `Associacao_Integrada_So_Por_Pequenos` | booleano | Verdadeiro na associação ou cooperativa integrada exclusivamente por pequenos produtores (alínea b do inciso III). |
| `Criterio_Volume` | enumeração {fornecimento_art_6_iv, producao_anexo_vi} | O texto da MP fala em volume de **fornecimento** no art. 6º, IV, e em volume de **produção acumulada** no cabeçalho do Anexo VI. Enquanto a Receita não esclarece (C329), o ERP guarda qual critério foi usado. |
| `Volume_Proprio_Litros` | número | Litros de bebida fornecidos (ou produzidos, conforme o critério) pelos estabelecimentos do contribuinte no ano-calendário anterior. |
| `Volume_Partes_Relacionadas_Litros` | número | Litros fornecidos pelas partes relacionadas (LC 214, art. 5º, §§ 2º a 5º). |
| `Volume_Total_Litros_Alcool` | número | Soma, em litros de álcool, do produto do teor alcoólico pelo volume de cada bebida (MP, art. 6º, § 1º, I). Calculado pelas fichas. |
| `Enquadra_Pequeno_Produtor` | booleano | Verdadeiro quando o volume total de álcool é inferior a 250.000 litros (alínea a do inciso III). |
| `ID_Is_Pequeno_Produtor_Faixa` | referência (Cad_Is_Pequeno_Produtor_Faixa), opcional | A faixa do Anexo VI que vale para o volume. Vazio quando não enquadra. |
| `Percentual_Reducao_Aplicado` | número | A redução da faixa, copiada para o cálculo. Zero quando não enquadra. |
| `Origem_Volume` | enumeração {calculado_pelo_erp, informado_pelo_contador} | Se o volume saiu das notas e das fichas ou foi digitado. |
| `Data_Calculo` | data | Quando o volume foi calculado. |
| `Memoria_Calculo` | texto | A conta, para auditoria. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do enquadramento. |

#### `Mov_Is_Produto_Apuracao` (Contabilidade & Fiscal, sem vigência, 27 campos)

A memória do cálculo do Imposto Seletivo de um item de **qualquer NCM** que tenha linha em `Cad_NCM_Imposto_Seletivo` (hoje bebidas, fumígenos e minerais): a quantidade da alíquota específica, o valor de referência, as alíquotas inicial e final, os fatores, a redução do pequeno produtor, a parte ad valorem e a parte específica. Faz para esses bens o que `Mov_Is_Veiculo_Apuracao` faz para os veículos.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Is_Produto_Apuracao` | identificador | Chave. |
| `ID_Apuracao` | referência (Mov_Apuracao_Tributo_Item) | A linha de apuração do item que recebeu o resultado. |
| `ID_NCM_Imposto_Seletivo` | referência (Cad_NCM_Imposto_Seletivo) | A linha da NCM que deu a alíquota inicial, o fator e a condição. |
| `ID_Is_Produto_Ficha` | referência (Cad_Is_Produto_Ficha), opcional | A ficha usada (bebidas e fumígenos). |
| `ID_Is_Valor_Referencia_Regra` | referência (Cad_Is_Valor_Referencia_Regra), opcional | A metodologia do valor de referência usada, quando a base é esse valor. |
| `ID_Is_Pequeno_Produtor_Volume` | referência (Mov_Is_Pequeno_Produtor_Volume), opcional | O enquadramento de pequeno produtor usado. |
| `ID_Is_Gas_Natural_Declaracao` | referência (Mov_Is_Gas_Natural_Declaracao), opcional | A declaração de destinação do gás natural, quando a alíquota é zero por ela. |
| `Data_Fato_Gerador` | data | A data que escolhe as linhas vigentes. |
| `Operacao` | enumeração {saida_fabricante, importacao, extracao, transferencia_nao_onerosa, consumo_pelo_fabricante, incorporacao_ativo, arrematacao} | A hipótese do art. 412. Na importação entra o fator de ajuste. |
| `Quantidade_Base_Especifica` | número, opcional | A quantidade da alíquota específica: litros de álcool puro nas bebidas, vintenas nos cigarros. Inclui os bens dados em bonificação (LC 214, art. 417, § 3º). |
| `ID_Unidade_Medida_Base` | referência (Cad_Unidade_Medida), opcional | A unidade da quantidade acima. |
| `Valor_Base_Ad_Valorem` | número, opcional | A base da parte ad valorem: valor de venda, valor de referência, valor aduaneiro mais o Imposto de Importação, ou a maior entre as duas nos fumígenos importados. |
| `Valor_Referencia_Calculado` | número, opcional | O valor de referência calculado pela regra, quando a base é esse valor. |
| `Exclusao_Icms_Iss_Ate_2032` | número, opcional | O ICMS e o ISS que não integram a base até 31/12/2032 (LC 214, art. 417, § 4º). |
| `Aliquota_Inicial_Ad_Valorem` | número, opcional | A alíquota inicial do Anexo IV, vinda da linha da NCM. |
| `Fator_Conversao` | número, opcional | O fator de conversão do Anexo IV (1,00 a 1,25), vindo da linha da NCM. |
| `Fator_Ajuste_Importacao` | número, opcional | O fator do art. 8º da MP (1,45 nas bebidas, 1,00 nos fumígenos e nos demais), cumulativo com o de conversão. Vazio fora da importação. |
| `Aliquota_Final_Ad_Valorem` | número, opcional | Inicial × conversão × ajuste, com o arredondamento do parâmetro da empresa. |
| `Reducao_Pequeno_Produtor_Percentual` | número, opcional | A redução do Anexo VI aplicada à alíquota ad valorem da bebida alcoólica. |
| `Valor_Especifico_Unitario` | número, opcional | O valor específico por unidade, já atualizado pelo IPCA (R$ 3,50 por vintena; zero nas bebidas até 31/12/2027). |
| `Valor_Ad_Valorem` | número | Base × alíquota final, depois da redução. |
| `Valor_Especifico` | número | Quantidade × valor específico unitário. |
| `Valor_Is_Apurado` | número | Soma das duas partes. É o valor gravado em `Mov_Apuracao_Tributo_Item`. |
| `Hipotese_Excecao` | enumeração {nenhuma, aliquota_zero_especifica_transitoria, aliquota_zero_mineral_transitoria, aliquota_zero_gas_natural, suspensao_regime_aduaneiro, suspensao_loja_franca, aliquota_zero_ou_reducao_por_lei_futura, nao_incide_exportacao, nao_incide_energia_telecom, nao_incide_aliquota_reduzida_ec_132} | Quando diferente de `nenhuma`, o valor ou parte dele é zero, ou o imposto não incide, e o item guarda o motivo. |
| `Fator_Reduzido_Por_Decreto` | booleano | Verdadeiro se o fator usado é o reduzido por decreto (MP, art. 3º, § 3º, e art. 8º, § 3º). O aviso 12 lembra que a redução só vale depois do art. 156-A, § 9º, da Constituição. |
| `Dados_Provisorios` | booleano | Verdadeiro se alguma linha usada está `provisorio`: o relatório avisa. |
| `Memoria_Calculo` | texto | O texto da conta, para auditoria. |

#### `Mov_Is_Gas_Natural_Declaracao` (Contabilidade & Fiscal, sem vigência, 15 campos)

A declaração do adquirente ou do importador de que o gás natural será usado como insumo em processo industrial ou como combustível para transporte (LC 214, art. 423), que leva a alíquota a zero, e o recolhimento quando o destino efetivo é outro.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Is_Gas_Natural_Declaracao` | identificador | Chave. |
| `Origem_Tipo` | enumeração {nota_fiscal_entrada, nota_fiscal_saida, duimp} | O documento a que a declaração se refere. |
| `ID_Item_Origem` | referência genérica | O item do documento (`Mov_Nota_Fiscal_Entrada_Item`, `Mov_Nota_Fiscal_Saida_Item` ou item da Duimp). |
| `ID_Participante_Declarante` | referência (Cad_Participante) | O adquirente ou o importador que declara. |
| `Papel_Declarante` | enumeração {adquirente_responsavel, importador_contribuinte} | O art. 423, § 2º: o adquirente responde como responsável e o importador como contribuinte. |
| `ID_Destinacao_Gas_Natural` | referência (Cad_Classe_Sistema, domínio = destinacao_gas_natural_is) | Insumo em processo industrial, combustível para transporte ou outra destinação. |
| `Data_Declaracao` | data | Quando a declaração foi feita (forma do regulamento, ainda não publicada). |
| `Quantidade_Declarada` | número | A quantidade de gás natural declarada. |
| `ID_Unidade_Medida` | referência (Cad_Unidade_Medida) | A unidade da quantidade. |
| `Destinacao_Efetiva_Confirmada` | booleano | Verdadeiro quando o uso real confere com a declaração. |
| `Data_Constatacao_Destino_Diverso` | data, opcional | Quando se constatou destino diferente do declarado. |
| `Valor_Is_A_Recolher` | número, opcional | O imposto da alíquota do art. 422, § 2º, que passa a ser devido no destino diverso. |
| `Valor_Multa_Juros` | número, opcional | Multa e juros de mora do art. 29, § 2º, da LC 214. |
| `ID_Documento_Declaracao` | referência (Cad_Documento), opcional | O documento da declaração no GED. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A aprovação do tratamento do destino diverso. |

#### `Mov_Prognostico_Receita_Periodo` (Contabilidade & Fiscal, sem vigência, 16 campos)

A receita própria da entidade que opera concursos de prognósticos e fantasy sport em um período: arrecadação, premiações pagas e destinações obrigatórias. É a base do Imposto Seletivo (LC 214, art. 414, V) e também a do IBS e da CBS (art. 245). Fica previsto; nenhum cliente opera hoje.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Prognostico_Receita_Periodo` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A entidade que promove a atividade e é a contribuinte (art. 424, V). |
| `Competencia` | data | O mês de apuração (LC 214, art. 430). |
| `ID_Modalidade_Prognostico` | referência (Cad_Classe_Sistema, domínio = modalidade_prognostico_is) | Modalidade lotérica, aposta de quota fixa, sweepstake, aposta de turfe, demais apostas ou fantasy sport (art. 244). |
| `Meio_Aposta` | enumeração {fisico, virtual} | Em meio físico ou virtual. No virtual o apostador é identificado na obrigação acessória (art. 248, parágrafo único). |
| `Valor_Arrecadacao` | número | O produto da arrecadação do período. |
| `Valor_Premiacoes_Pagas` | número | As premiações pagas, que saem da base e não sofrem incidência (art. 245, I e parágrafo único). |
| `Valor_Destinacoes_Obrigatorias` | número | As destinações obrigatórias por lei a órgão ou fundo público e a outros beneficiários (art. 245, II). |
| `Valor_Receita_Propria` | número | Arrecadação menos premiações e destinações. Calculado e gravado. |
| `Aliquota_Is_Percentual` | número | A alíquota do Imposto Seletivo: 0,5% (MP, art. 7º). |
| `Valor_Is_Apurado` | número | Receita própria × alíquota. |
| `Local_Aposta_Informado` | booleano | Verdadeiro quando o local da aposta consta da obrigação acessória (art. 248). |
| `Prestado_A_Residente_Exterior` | booleano | Verdadeiro quando o serviço virtual foi prestado a residente no exterior: exportado e imune ao IBS e à CBS (art. 250), a conferir quanto ao IS (C328). |
| `Dados_Provisorios` | booleano | Verdadeiro se a alíquota usada está `provisorio`. |
| `ID_Apuracao` | referência (Mov_Apuracao_Tributo_Item), opcional | A linha de apuração que recebeu o Imposto Seletivo. |
| `Memoria_Calculo` | texto | A conta, para auditoria. |

### 6.3 Campos novos em entidades existentes

| Entidade | Campo | Tipo | Para quê |
|---|---|---|---|
| `Cad_NCM_Imposto_Seletivo` | `Exige_Ficha_Produto` | booleano | Verdadeiro quando a linha só calcula com os dados de `Cad_Is_Produto_Ficha` (teor alcoólico, vintena, preço tabelado). Qualquer NCM que ganhe linha no futuro diz aqui se precisa de ficha; falso = a NCM e o valor da operação bastam. |
| `Cad_NCM_Imposto_Seletivo` | `Teor_Alcoolico_Minimo_Percentual` | número, opcional | Teor alcoólico mínimo (exclusivo) da linha: 14 na bebida do código 2206.00.90 com teor acima de 14% (MP 1.399, Anexo IV). |
| `Cad_NCM_Imposto_Seletivo` | `Teor_Alcoolico_Maximo_Percentual` | número, opcional | Teor alcoólico máximo (exclusivo) da linha: 8 na bebida refrescante do código 2208.90.00 (Anexo IV). |
| `Cad_NCM_Imposto_Seletivo` | `ID_Condicao_Produto_Is` | referência (Cad_Classe_Sistema, domínio = condicao_produto_is), opcional | A condição do produto que esta linha trata (vinho da madeira, aguardente de melaço, cigarro feito à mão). O Ex da Tipi escolhe a linha; a condição e o teor da ficha são conferência. |
| `Cad_NCM_Imposto_Seletivo` | `Aliquota_Maxima_Percentual` | número, opcional | O teto que a lei impõe à linha: 0,25% nos bens minerais extraídos (LC 214, art. 422, § 2º). |
| `Cad_NCM_Imposto_Seletivo` | `Atualiza_Pelo_Ipca` | booleano | Verdadeiro nas linhas com valor específico, que a lei manda atualizar pelo IPCA uma vez por ano (LC 214, art. 436). |
| `Cad_NCM_Imposto_Seletivo` | `ID_Serie_Cotacao_Atualizacao` | referência (Cad_Serie_Cotacao), opcional | A série do IPCA usada na atualização do valor específico. A data-base vem da lei ordinária (C327). |

**Domínios e valores** (sem campo novo):

| Entidade | Mudança |
|---|---|
| `Cad_Classe_Sistema` | **5 domínios abertos novos:** `condicao_produto_is` (vinho_madeira_porto_xerez, aguardente_cana_nao_melaco, aguardente_melaco, bebida_refrescante_menos_8, cigarro_feito_a_mao), `metodologia_valor_referencia_is` (percentual_preco_varejo, valor_liquido_primeira_operacao, cotacao_bolsa_ou_agencia, valor_mercado, valor_informado), `tipo_pequeno_produtor_is` (cervejaria, vinicola, produtor_licores, destilaria, associacao_ou_cooperativa), `destinacao_gas_natural_is` (insumo_processo_industrial, combustivel_transporte, outra) e `modalidade_prognostico_is` (modalidade_loterica, aposta_quota_fixa, sweepstake, aposta_turfe, demais_apostas, fantasy_sport). Valores provisórios; **domínios abertos** |
| `Cad_Classe_Sistema` (domínio `grupo_produto_is`) | **Sem valor novo:** os sete valores cobrem o art. 409. Grupo novo de lei futura entra por carga |
| `Cad_Motor_Regra` e filhas | **Carga:** 17 regras (Anexo A), provisórias |
| `Cad_Is_Hipotese_Base` | **Sem mudança:** a linha padrão vale para qualquer grupo; a linha com grupo vale sobre ela |
| `Mov_Apuracao_Tributo_Item` | **Nenhum campo novo:** `Quantidade_Tributada`, `Valor_Especifico_Unidade`, `ID_Is_Hipotese_Base` e `Valor_Referencia_Informado` já recebem o resultado |

### 6.4 Exemplos numéricos

| N | Caso | Conta | Resultado |
|---|---|---|---|
| 1 | Cerveja de malte (2203), saída do fabricante, base já líquida das exclusões do art. 417 de R$ 80.000,00 | Alíquota final da tabela, 4,2%; específica zero (MP, art. 6º, II) | **R$ 3.360,00** |
| 2 | Aguardente de cana que não é de melaço (2208.40.00), pequeno produtor com 100.000 litros de álcool no ano anterior (faixa de 20%), base de R$ 50.000,00 | 20,0% × (1 − 20%) = 16,0%; específica zero | **R$ 8.000,00** |
| 3 | Cigarro (2402.20.00, sem o Ex 01), 10,000 maços de vintena com preço de venda a varejo tabelado de R$ 8,00 | Valor de referência = 15% × R$ 8,00 = R$ 1,20 por maço, base R$ 12.000,00; ad valorem 66,7% = R$ 8.004,00; específica 10,000 × R$ 3,50 = R$ 35.000,00 | **R$ 43.004,00** |
| 4 | Importação de aguardente de vinho (2208.20.00): valor aduaneiro R$ 50.000,00 e Imposto de Importação R$ 10.000,00 | Base R$ 60.000,00; alíquota = 19,5 × 1,23 × 1,45 = 34,778% (sem arredondar; o arredondamento é a C256) | **R$ 20.866,95** |
| 5 | Concurso de prognósticos: arrecadação R$ 1.000.000,00, premiações R$ 600.000,00 e destinações obrigatórias R$ 100.000,00 | Receita própria R$ 300.000,00 × 0,5% | **R$ 1.500,00** |
| 6 | Minério de ferro (2601) extraído: valor de referência R$ 1.000.000,00 | Em 2027 a alíquota é zero (MP, art. 6º, III, a, 3); a partir de 2028 o teto é 0,25% (LC 214, art. 422, § 2º) | **R$ 0,00** em 2027; no máximo **R$ 2.500,00** em 2028 |

Os valores são hipotéticos, só para conferir a conta do Motor. O exemplo 3 usa um preço de varejo inventado.

## 7. Regras de texto: o que o Motor avisa

| N | Aviso | Quando |
|---|---|---|
| 1 | Produto sem ficha | A linha da NCM tem `Exige_Ficha_Produto` e o produto não tem linha vigente em `Cad_Is_Produto_Ficha` |
| 2 | NCM do IS sem alíquota carregada | A NCM tem linha de IS, mas a alíquota inicial, o valor específico ou o fator está vazio na data do fato gerador (por exemplo, 2028 em diante, até a lei) |
| 3 | Teor alcoólico ou volume ausente | Bebida alcoólica sem teor ou sem volume na ficha: a específica e o enquadramento do pequeno produtor não calculam |
| 4 | Ficha contradiz o Ex da Tipi | O teor ou a condição da ficha está fora da faixa da linha que o Ex escolheu (por exemplo, Ex "mais de 14%" com 12%) |
| 5 | Fora da embalagem primária | `Embalagem_Primaria` falso em bebida alcoólica ou fumígeno: o IS só incide na embalagem primária (art. 409, § 2º) |
| 6 | Valor de referência não informado | A base é o valor de referência, não há regra aplicável (sem preço tabelado ou primeira operação) e `Valor_Referencia_Informado` está vazio |
| 7 | Regra transitória do valor de referência | `Ato_Metodologia_Publicado` falso: vale a regra do art. 6º da MP até 31/12/2027 |
| 8 | Específica zerada pela MP | Bebida ou fumígeno (exceto cigarro e cigarrilha) com específica em zero por força do art. 6º, II |
| 9 | Mineral com alíquota zero transitória | Bem mineral em 2027: alíquota zero; a partir de 2028 depende da lei ordinária e o teto é 0,25% |
| 10 | Pequeno produtor sem volume do ano anterior | Bebida alcoólica sem `Mov_Is_Pequeno_Produtor_Volume`: o Motor não aplicou a redução |
| 11 | Critério do volume | O volume foi calculado por `fornecimento_art_6_iv` e o Anexo VI fala em produção (C329) |
| 12 | Fator reduzido por decreto | `Fator_Reduzido_Por_Decreto` verdadeiro: a redução só vale depois do art. 156-A, § 9º, da Constituição (MP, art. 3º, § 6º) |
| 13 | Importação com fator de ajuste | O Motor multiplicou conversão e ajuste (1,45 nas bebidas) ou usou 1,00 por ser fumígeno de base "a maior" |
| 14 | Gás natural sem declaração | NCM 2711.11.00 ou 2711.21.00 com alíquota zero e sem `Mov_Is_Gas_Natural_Declaracao` |
| 15 | Destino diverso do gás natural | A declaração tem `Data_Constatacao_Destino_Diverso`: recolher com a alíquota do art. 422, § 2º, multa e juros |
| 16 | Dado provisório | A linha, a faixa, a regra ou a ficha usada está `provisorio` |
| 17 | Variação fora de campo | `Atributos_Complementares` preenchido: a lei futura pediu um atributo que ainda não tem campo; propor o campo |
| 18 | Bonificação na específica | Há bens dados em bonificação em item com alíquota específica: entram na quantidade (art. 417, § 3º) |

## 8. Perguntas

Todas aprovadas em 12/11/2026 ("seguir com as recomendações", D-N575).

| Id | Pergunta | Recomendação |
|---|---|---|
| Q216-1 | Aprova as **7 entidades novas** como no 6.2: `Cad_Is_Produto_Ficha` (18 campos), `Cad_Is_Valor_Referencia_Regra` (18), `Cad_Is_Pequeno_Produtor_Faixa` (12), `Mov_Is_Pequeno_Produtor_Volume` (16), `Mov_Is_Produto_Apuracao` (27), `Mov_Is_Gas_Natural_Declaracao` (15) e `Mov_Prognostico_Receita_Periodo` (16)? | Sim |
| Q216-2 | Aprova os **7 campos novos** em `Cad_NCM_Imposto_Seletivo` e os **5 domínios abertos** (6.3), com a regra de que **qualquer NCM pode ter IS** (linha com vigência, grupo do domínio aberto, `Exige_Ficha_Produto`)? | Sim |
| Q216-3 | Aprova a **carga provisória** do Anexo B: 25 linhas de NCM e Ex (Anexo IV e minerais), com vigência de **02/02/2027 a 31/12/2027**, 3 faixas do Anexo VI, 4 regras de valor de referência e 0,5% para prognósticos, **sem linha para 2028** até a lei do art. 15? | Sim, tudo provisório |
| Q216-4 | Aprova as **17 regras** (Anexo A) e os **18 avisos** (seção 7) como texto do Motor, sempre sem bloquear (D-N284)? | Sim |
| Q216-5 | Onde o Anexo IV diverge da Tipi (24.01 e 24.04 inteiros a 37,5%, álcool etílico a 24%, cigarro sem tabaco a 37,5%), o ERP segue o **texto literal da MP** e avisa, até a Receita esclarecer (C324 e C325)? | Sim, literal com aviso |
| Q216-6 | Quando o valor de referência não puder sair da regra (sem preço tabelado ou primeira operação), o ERP usa o **valor informado no item** e avisa (como na Q196-9), em vez de bloquear? | Sim |

## 9. O que acontece se você aprovar

- **Tudo (Q216-1 a Q216-6):** 7 entidades novas e **129 campos** (122 nas entidades novas e 7 em `Cad_NCM_Imposto_Seletivo`), **30 campos de referência novos** (28 nas entidades novas e 2 na NCM) e **5 domínios abertos novos**. No ensaio sobre a revisão 42 (1.206 entidades, 13.895 campos, 3.586 campos de referência, 360 domínios e 247 mestres): **1.213 entidades, 14.024 campos, 3.616 campos de referência, 365 domínios e 250 mestres** (as três entidades com vigência viram mestres). No ensaio com o gerador de DDL: **1.463 tabelas físicas** (+10, com as três tabelas de versão), 3.866 chaves estrangeiras (+33), 3.957 índices (+33) e 11.790 comentários (+122); a auditoria fecha com **0 achados em aberto**. Se o documento 215 for consolidado junto, os totais somam: **1.220 entidades, 14.154 campos, 3.645 campos de referência, 369 domínios e 256 mestres**. São somas do ensaio, a conferir no "consolidar".
- **Carga:** 5 domínios abertos com 24 valores, 17 regras e 18 avisos do Motor, **25 linhas de NCM** (Anexo B), 3 faixas, 4 regras de valor de referência e 1 alíquota de prognóstico, tudo provisório.
- **Ao contador:** onze perguntas novas, C324 a C334 (documento 188, Parte 21).
- **Se a Q216-1 vier "não":** o IS de bebida e fumígeno fica sem memória do cálculo, e o usuário digita a base e o valor em `Mov_Apuracao_Tributo_Item`, sem teor, vintena, pequeno produtor nem declaração do gás natural.

## 10. Limites

- **Li o texto oficial da MP e da LC 214, mas a MP é provisória.** Ela vale até a lei de 2028 (art. 19); o Congresso pode mudá-la e o ERP guarda tudo com vigência.
- **O ato do art. 414, § 2º** (valor de referência) **não existe**; a regra do art. 6º vale até 31/12/2027.
- **Decreto 7.212, arts. 212-B e 220-A:** a MP remete a eles os valores do cigarro (R$ 3,50 por vintena) e o preço mínimo; **não li o Decreto**. O R$ 3,50 vem da tabela da MP.
- **Tipi:** conferi as 70 linhas das posições envolvidas; posições de **qualquer outro NCM** só entram com carga futura.
- **Prognósticos:** o ERP **prevê** a receita própria e a alíquota, mas **nenhum cliente opera** hoje; sem tela nem rotina até haver cliente.
- **Escalonamento de 2029 a 2033** (art. 422, § 5º) e a **atualização pelo IPCA** (art. 436) dependem de lei ordinária: entram como novas versões da linha (C327).
- **Importação de fumígenos:** o fator de ajuste 1,00 vale quando a base é a maior entre o valor de referência e o valor aduaneiro mais o II (MP, art. 3º, § 4º, IV); o modelo segue o texto e não projeta o que acontece se essa regra de base mudar (aviso 13).

## Anexo A. As 17 regras provisórias do Motor

| Regra | Se | Resultado | Fundamento | Vigência |
|---|---|---|---|---|
| R1 | O item tem NCM com linha vigente em `Cad_NCM_Imposto_Seletivo` na data do fato gerador, **de qualquer grupo** | O IS incide. O Ex vence o código, e o código mais longo vence o mais curto. Sem linha, o IS não incide. O Motor não tem lista fixa de grupos nem de NCM | LC 214, art. 409; Anexo XVII; regra de Alberto, 12/11/2026 | sem fim fixado |
| R2 | O item tem grupo e operação | A linha de `Cad_Is_Hipotese_Base` com grupo vale sobre a linha padrão e dá contribuinte e base | LC 214, arts. 412, 414 e 424 | sem fim fixado |
| R3 | A base é o valor de venda | Valor da operação menos descontos incondicionais, CBS, IBS e o próprio IS; até 31/12/2032, menos também o ICMS e o ISS | LC 214, art. 417 | ICMS e ISS até 31/12/2032 |
| R4 | A base é o valor de referência e a regra exige | Aplica `Percentual_Sobre_Base` ao preço de varejo tabelado (15%), ou usa o valor líquido da primeira operação entre partes não relacionadas | MP 1.399, art. 6º, I | até 31/12/2027 |
| R5 | A linha é de modo fixo | Alíquota ad valorem = `Aliquota_Ad_Valorem` (a coluna Final). Na importação: inicial × conversão × ajuste, com o arredondamento do parâmetro (C256) | MP, arts. 3º e 8º; Anexo IV | conforme a linha |
| R6 | Bebida alcoólica de pequeno produtor | Redução da faixa do Anexo VI sobre a alíquota ad valorem, só com volume do ano anterior abaixo de 250.000 litros de álcool | MP, art. 6º, IV, e Anexo VI | até 31/12/2027 |
| R7 | A linha tem valor específico | IS específico = quantidade (litros de álcool puro ou vintenas, com a bonificação) × valor unitário atualizado pelo IPCA; zero nas bebidas e nos fumígenos (exceto cigarro e cigarrilha) até 31/12/2027 | LC 214, arts. 417, § 3º, 422 e 436; MP, art. 6º, II | até 31/12/2027 (zero) |
| R8 | A linha é mista (cigarro) | IS = parte ad valorem + parte específica | LC 214, art. 422, § 1º; MP, Anexo IV | conforme a linha |
| R9 | Bem mineral extraído | Alíquota zero em 2027; depois, o teto de 0,25% da linha; base = valor de referência | MP, art. 6º, III, a, 3; LC 214, arts. 414 e 422, § 2º | zero até 31/12/2027 |
| R10 | Gás natural com declaração | Alíquota zero; se o destino efetivo for outro, recolhe pela alíquota do art. 422, § 2º, com multa e juros | LC 214, art. 423 | sem fim fixado |
| R11 | Concurso de prognóstico | Base = arrecadação menos premiações e destinações obrigatórias; alíquota 0,5% | LC 214, arts. 245 e 414, V; MP, art. 7º | conforme a MP |
| R12 | Operação com energia, telecomunicações ou bem com alíquota reduzida pela EC 132, ou exportação | O IS não incide; o item grava o motivo | LC 214, arts. 413, 426 e 427 | sem fim fixado |
| R13 | Importação | Base = valor aduaneiro + II (fumígeno: a maior com o valor de referência); fator de ajuste cumulativo; pago no registro da declaração; suspensão em regime aduaneiro e loja franca | LC 214, art. 434; MP, art. 8º | conforme a MP |
| R14 | Fator reduzido por decreto | Mínimo 1,00 e só depois do art. 156-A, § 9º, da Constituição | MP, art. 3º, §§ 3º, 6º e 7º; art. 8º, § 3º | sem fim fixado |
| R15 | Há IS apurado no mês | Apuração mensal consolidando os estabelecimentos; pagamento, *split payment*, abatimento de devolução e compensação | LC 214, arts. 418 e 430 a 433; MP, art. 14 | sem fim fixado |
| R16 | O valor específico venceu um ano | Atualiza pelo IPCA, em nova versão da linha | LC 214, art. 436 | anual |
| R17 | A linha tem `Exige_Ficha_Produto` | O Motor lê a ficha vigente; sem ficha, calcula com o que tem e avisa | Regra de Alberto, 12/11/2026 | sem fim fixado |

## Anexo B. Carga provisória proposta (não aplicada)

| NCM / Ex | Descrição | Tipo | Inicial (%) | Fator | Final (%) | Específica (R$) | Condições |
|---|---|---|---|---|---|---|---|
| 2202.10.00 | Bebidas açucaradas | ad_valorem | 2,6 | 1,00 | 2,6 | - | Só o código 2202.10.00 (Anexo XVII da LC 214) |
| 2203 | Cervejas de malte (posição) | ad_valorem | 3,9 | 1,07 | 4,2 | - |  |
| 2204 | Vinhos e mostos (posição), regra geral | ad_valorem | 6,5 | 1,23 | 8,0 | - | Exceto os quatro códigos de vinho da madeira, do porto e de xerez, abaixo |
| 2204.21.00 Ex 01 | Vinhos da madeira, do porto e de xerez | ad_valorem | 13 | 1,23 | 16,0 | - | Condição `vinho_madeira_porto_xerez` |
| 2204.22.11 Ex 01 | Idem | ad_valorem | 13 | 1,23 | 16,0 | - | Idem |
| 2204.22.19 Ex 01 | Idem | ad_valorem | 13 | 1,23 | 16,0 | - | Idem |
| 2204.29.10 Ex 01 | Idem | ad_valorem | 13 | 1,23 | 16,0 | - | Idem |
| 2205 | Vermutes e demais da posição 22.05 | ad_valorem | 9,75 | 1,23 | 12,0 | - |  |
| 2206 | Sidra e demais da posição 22.06, regra geral | ad_valorem | 6,5 | 1,23 | 8,0 | - | Exceto o 2206.00.90 com mais de 14% |
| 2206.00.90 Ex 01 | Bebida com teor alcoólico superior a 14% | ad_valorem | 13 | 1,23 | 16,0 | - | `Teor_Alcoolico_Minimo_Percentual` = 14 |
| 2208 | Demais bebidas da posição 22.08 | ad_valorem | 19,5 | 1,23 | 24,0 | - | Inclui rum e aguardente de melaço |
| 2208.40.00 | Rum e aguardente de cana, exceto melaço | ad_valorem | 16,25 | 1,23 | 20,0 | - | Condição `aguardente_cana_nao_melaco` |
| 2208.40.00 Ex 01 | Rum e aguardente obtidos do melaço da cana | ad_valorem | 19,5 | 1,23 | 24,0 | - | Condição `aguardente_melaco` |
| 2208.90.00 Ex 02 | Bebida refrescante com menos de 8% de álcool | ad_valorem | 13 | 1,23 | 16,0 | - | `Teor_Alcoolico_Maximo_Percentual` = 8 |
| 2402.20.00 | Cigarros que contêm tabaco | mista | 66,7 | 1,00 | 66,7 | 3,50 por vintena | Exceto o Ex 01 (feitos à mão); `Atualiza_Pelo_Ipca` |
| 2402.10.00 Ex 01 | Cigarrilhas | mista | 66,7 | 1,00 | 66,7 | 3,50 por vintena | Idem |
| 2402.20.00 Ex 01 | Cigarros feitos à mão | ad_valorem | 30,0 | 1,25 | 37,5 | - | Cai na linha dos demais fumígenos (MP, Anexo IV, última linha) |
| 2401 | Fumo e desperdícios (posição) | ad_valorem | 30,0 | 1,25 | 37,5 | - | Literal do Anexo IV; a Tipi tem NT em parte (C325) |
| 2402 | Charutos e demais da posição 24.02 | ad_valorem | 30,0 | 1,25 | 37,5 | - | O Ex 01 do 2402.90.00 (cigarro sem tabaco) cai aqui por ora (C325) |
| 2403 | Fumo para narguilé, homogeneizado e outros | ad_valorem | 30,0 | 1,25 | 37,5 | - |  |
| 2404 | Nicotina e produtos sem tabaco | ad_valorem | 30,0 | 1,25 | 37,5 | - | A Tipi tem 0, 10 e 30 (C325) |
| 2601 | Minérios de ferro e concentrados | ad_valorem | 0 | - | 0 | - | Alíquota zero em 2027; `Aliquota_Maxima_Percentual` = 0,25 |
| 2709.00.10 | Petróleo | ad_valorem | 0 | - | 0 | - | Idem |
| 2711.11.00 | Gás natural liquefeito | ad_valorem | 0 | - | 0 | - | Idem; declaração do art. 423 |
| 2711.21.00 | Gás natural no estado gasoso | ad_valorem | 0 | - | 0 | - | Idem; declaração do art. 423 |

**Vigência de todas as linhas acima:** de **02/02/2027** (art. 19 da MP) a **31/12/2027**; **sem linha para 2028** até a lei do art. 15. Os fatores e alíquotas dos Anexos IV e V seguem a MP; `Situacao_Dado` = `provisorio`.

**Anexo VI (`Cad_Is_Pequeno_Produtor_Faixa`):**

| De (litros de álcool, exclusivo) | Até (inclusive) | Redução | Limite |
|---|---|---|---|
| 0 | 50.000 | 40% | 250.000 |
| 50.000 | 125.000 | 20% | 250.000 |
| 125.000 | 250.000 | 10% | 250.000 |

**Valor de referência (`Cad_Is_Valor_Referencia_Regra`):**

| Grupo | Hipótese | Metodologia | Condição | Percentual | Observação |
|---|---|---|---|---|---|
| fumigeno | primeiro_fornecimento | percentual_preco_varejo | com_preco_tabelado | 15 | MP, art. 6º, I, a |
| fumigeno | primeiro_fornecimento | valor_liquido_primeira_operacao | sem_preco_tabelado | - | Exclui ICMS, CBS e IBS; parte não relacionada |
| fumigeno | importacao | percentual_preco_varejo | com_preco_tabelado | 15 | Base é a maior com o valor aduaneiro mais II (`Base_Importacao_Maior_Valor`) |
| bem_mineral | extracao_bem_mineral | valor_informado | indiferente | - | Até o ato do art. 414, § 2º |

**Prognósticos:** alíquota de 0,5% do IS sobre a receita própria (MP, art. 7º), em `Mov_Prognostico_Receita_Periodo.Aliquota_Is_Percentual`.

## Anexo C. Perguntas ao contador (C324 a C334, documento 188, Parte 21)

| Id | Assunto |
|---|---|
| C324 | Álcool etílico (2208.90.00 Ex 01, Tipi 5,2%) e mostos de uva (2204.22.20, 2204.29.20 e 2204.30.00): o Anexo IV os alcança nas linhas de 24% e de 8%? |
| C325 | Fumígenos: o Anexo IV põe 37,5% em toda a 24.01, em toda a 24.04 e no cigarro sem tabaco (2402.90.00 Ex 01, Tipi 300%), onde a Tipi tem NT, 0%, 10% e 300%, e o art. 422, § 1º, I, exige específica em toda a 24.02. Vale o texto literal? |
| C326 | Valor de referência dos fumígenos: qual é o preço de venda a varejo tabelado (o preço mínimo do art. 220-A do Decreto 7.212?) e como achar a primeira operação entre partes não relacionadas quando não há preço tabelado? |
| C327 | Atualização pelo IPCA (art. 436): índice, data-base, data de vigência e se o R$ 3,50 por vintena é valor de 2026 |
| C328 | Prognósticos e *fantasy sport*: o serviço virtual prestado a residente no exterior (art. 250) também está fora do IS? Como se aplica o IS ao *fantasy sport* e ao apostador não identificado? |
| C329 | Pequeno produtor: volume de **fornecimento** (art. 6º, IV) ou de **produção** (cabeçalho do Anexo VI e art. 422, § 8º)? Como somar partes relacionadas, associações e cooperativas? |
| C330 | Gás natural (art. 423): forma, prazo e quem faz a declaração; como o ERP prova a destinação efetiva; multa e juros do destino diverso |
| C331 | Bens minerais: alíquota de 2028 em diante (teto de 0,25%), valor de referência por mineral (cotação de bolsa ou agência) e o IS na extração exportada |
| C332 | Importação: IS pago no registro da declaração, suspensão em regime aduaneiro, loja franca e a combinação dos fatores 1,23 e 1,45; e a base "a maior" dos fumígenos com fator 1,00 |
| C333 | Bebidas açucaradas: o conceito legal além do código 2202.10.00, e o papel da Nota Complementar 22-1 da Tipi (só nas estimativas ou também na alíquota?) |
| C334 | Embalagem primária (art. 409, § 2º): como tratar bebida a granel, cigarro avulso e fornecimento fora da embalagem primária |

