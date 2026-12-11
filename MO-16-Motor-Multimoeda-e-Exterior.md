# MO-16 Motor Multimoeda e Operações com o Exterior (título, crédito e baixa em moeda estrangeira, taxa de fechamento, reavaliação, banco e conta no exterior, remessa internacional): destino MO-16

*Mlegate · ERP · 07/12/2026 · versão 5*

*Este destino tem **1 volume**: as seções 1 a 5 e o texto inteiro dos **12 documentos** (cerca de 210 KB das origens, abaixo do limite de 300 KB por volume, Q289-9).*

*Versão 5 (07/12/2026): você respondeu à **Q-N16-6**: «pode calcular parcela a parcela em moeda sem problemas, para deixar tudo uniforme» (D-N794). **Registrei na seção 2.10, item 4:** o empréstimo em moeda **segue a regra de todo título**: a parcela que já é título é **reavaliada no fim do mês** e a variação é **realizada na baixa**, como nos demais; **não há exclusão do empréstimo** nem marca por origem. A sua frase anterior («só na baixa», Q-N16-5) **foi lida como «não precisa», não como proibição**, e o que vale é a **uniformidade**. **O dicionário já é assim; nada muda e nada foi aplicado.** **Sem pergunta aberta para você.** **Ponto meu a verificar, sem bloqueio:** a reavaliação do mês só alcança a parcela **que já nasceu como título**, e o dicionário diz que a parcela pode nascer aos poucos (`Numero_Parcelas_Contratadas`: «antes de todas as parcelas nascerem»); **não li** quando isso ocorre (documento 200, seção 2).*

*Versão 4 (07/12/2026): você respondeu à **Q-N16-5** («a variação cambial calculamos pelo saldo, só na baixa, e calculada sobre a parcela que foi paga; não precisa calcular variação cambial parcela a parcela») (D-N793). **Registrei na seção 2.10, item 4:** no **empréstimo em outra moeda** a variação é **realizada, só na baixa, sobre a parcela paga** (o valor baixado em moeda, pela taxa da baixa contra a taxa em que estava contabilizado), **sem reavaliar as parcelas futuras uma a uma**; isso **encerra** a dúvida de quando a parcela vira título. **Conflito que não resolvi, Q-N16-6 (nova):** a regra do motor já é **reavaliar todo mês** o saldo em aberto de **todo título em moeda** (Q101-4, Q101-10 e D-N396, decididas por você); não sei se «só na baixa» vale **só para o empréstimo** (leitura que adotei) ou **para tudo**. **Nada foi aplicado ao dicionário.***

*Versão 3 (07/12/2026): você respondeu à **Q-N16-3** («seguir caminho A») e à **Q-N16-4** («a variação cambial também vale para os empréstimos, se tiver em outra moeda»). **Q-N16-3, opção A:** o corpo dos documentos de origem **continua sem alteração** e a situação de cada pergunta e de cada regra fica **no quadro da seção 2.11 e no documento 14** (D-N792); **nada mudou nos documentos de origem**. **Q-N16-4:** a variação cambial **vale para o empréstimo em outra moeda**; **mantive a leitura de que ela incide nos títulos das parcelas** (seção 2.10, item 4), **sem moeda no contrato**, e **registrei um ponto novo** (**Q-N16-5**: o título da parcela futura só nasce quando a parcela o gera; **não verifiquei quando**). **Nada foi aplicado ao dicionário.***

*Versão 2 (07/12/2026): você respondeu à **Q-N16-1** («todo título em outra moeda que não é a funcional tem a variação cambial calculada como a do dólar; só mudam as cotações; para o euro, as cotações do euro entram no sistema»). Registrei na **nova seção 2.10** (D-N791): **o dicionário já é assim**, sem entidade nem campo novo; o que falta é **dado** (a moeda, a série e as cotações de cada moeda). Você pediu também o **detalhamento da Q-N16-3** (**nova seção 2.11**: o quadro do que cada documento diz e do que vale hoje, e as opções A, B e C). Você respondeu também à **Q-N16-2** («a moeda vale tanto nos títulos do contas a pagar quanto do contas a receber»; seção 2.10, item 5). Li ainda que o **contrato de empréstimo** não ganha moeda, porque a variação incide no título; isso virou a **Q-N16-4**, para você confirmar. **Os doze documentos continuam inteiros e sem alteração.***

*Os **doze documentos** deste destino são os que o plano (documento 289, versão 13) deu ao MO-16: **101, 103, 104, 105, 106, 107, 112, 119, 120, 121, 124 e 129**. Entram **inteiros e sem alteração** (os títulos descem um nível; a linha de autoria com a data de cada um vem antes do texto). Onze vieram da pasta `arquivo-project`; o **129** só existe em Word (pasta `ERP-Revisao25`) e eu o **converti para texto** (o «# Sumário» vazio do início, resto da conversão, foi retirado; as tabelas ficam com o espaçamento da conversão). **Nenhum dos doze foi reescrito.** Eles são de **outubro de 2026** e trazem no topo, em nota, o que entrou no dicionário depois (revisões 21, 22, 24 e 25); **várias perguntas que o corpo de um documento ainda mostra como «abertas» já foram respondidas** (a seção 4 diz quais).*

# 1. O que o motor faz

É o **motor que guarda e calcula tudo o que depende de uma moeda que não é o real**: o **título a pagar e a receber em moeda estrangeira**, o **adiantamento e o crédito em moeda**, a **baixa pela taxa do contrato de câmbio**, a **reavaliação mensal (variação cambial não realizada)** de títulos e de créditos, a **taxa de fechamento do mês** lida da série de cotações, o **banco e a conta no exterior** (ISPB ou BIC/SWIFT, IBAN) e a **ordem de pagamento ao exterior** com o banco intermediário. Dos doze documentos: **(1)** o **título em moeda e a variação cambial** (101, com os detalhes 119 e 121); **(2)** os **dados do exterior na entrada do título** (103, e o registro da faixa retirada, 104); **(3)** a **conta e o banco no exterior** (105, 106 e 129); **(4)** a **remessa internacional** (107 e 124); **(5)** a **taxa de fechamento** (112) e a **reavaliação do adiantamento** (120). O que **não** é deste destino: o **cálculo da base e dos tributos** em moeda (CBS, IBS e IS no MO-08, com a regra de conversão da base, `Cad_Regra_Conversao_Cambial_Base`), o **Y520 e a ECF** (MO-09), a **geração e o retorno do arquivo bancário** (MO-02) e o **título, a baixa e o encontro de contas** como módulo (MD-01), de que este motor usa só os campos de moeda.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 38 (multimoeda: conversão, variação cambial, CTA e reavaliação): **completo, 90%** (desenho 90, regras 90, código 80), segundo o documento 246. O 246 dizia «nada de desenho em aberto»; a **Q-N16-1** (variação cambial de outros débitos em moeda) **foi respondida** em 07/12/2026 (seção 2.10) e a **Q-N16-3** (opção A) e a **Q-N16-4** (a variação vale para o empréstimo em moeda) também foram **respondidas** em 07/12/2026; não resta pergunta de desenho: a **Q-N16-6** (o empréstimo em moeda segue a regra de todo título, parcela a parcela) foi **respondida** em 07/12/2026 (D-N794), **sem campo novo**. Os percentuais **não foram recalculados** por esta reunião |
| **No dicionário** | **Aplicado.** Os doze documentos entraram nas **revisões 21, 22, 24 e 25** (seção 3.2). O que os documentos ainda chamam de proposta **já entrou**, salvo o que a seção 3.3 lista |
| **Entidades ligadas ao motor** | **20**, com **244 campos** e **65 chaves estrangeiras** (medido na revisão 73; seção 3.1). **Nove delas são compartilhadas** com outros destinos: o motor só responde pelos campos de moeda (a seção 3.1 diz quais) |
| **Perguntas em aberto para você** | **nenhuma pergunta nova** (as **Q-N16-1 a Q-N16-6 foram respondidas**), e os **três pontos da carga das instituições financeiras** (38, seção 3.3). Todas as perguntas dos doze documentos foram **respondidas** |
| **Perguntas à equipe** | O índice único que ignora vazios (Q129-3), a unicidade e o formato de IBAN, SWIFT e roteamento, e o canal da ordem ao exterior de cada banco (38, seção 3.3), **sem bloqueio** |
| **Perguntas para o contador** | Só no documento 188, **Parte 3** (**C43 a C99**: ECF, presumido, caixa, encontro de contas, **moeda estrangeira e adiantamento**). Os pontos são: a **taxa** (PTAX de venda única? é a «taxa à vista» do CPC 02? qual vale para a variação tributada), o **tratamento contábil do adiantamento em moeda**, a **neutralização da variação não realizada no regime de caixa**, a **conta do resultado de arredondamento**, o **tratamento da tarifa e do IOF** do câmbio e a **lista de naturezas** do banco contra a do Y520. **Não conferi o número de cada pergunta** no 188 (ele é do destino CT-02, ainda não entregue, e não está entre os documentos do projeto) |
| **Decisões** | Documento 14: **D-N346 a D-N350** (revisão 21: título em moeda, natureza na entrada, faixa retirada, conta no exterior), **D-N358** (taxa única nas baixas do encontro), **D-N360 a D-N364** (revisão 24: os quatro campos, a baixa em moeda e o arredondamento), **D-N368, D-N370, D-N371** (reavaliação do crédito, moeda de paridade e «sim aprovo» da remessa), **D-N374** (natureza do royalty), **D-N376 a D-N381 e D-N397** (indicador do identificador e país na regra), **D-N396** (débito também tem variação cambial), **D-N791** (a variação cambial vale para toda moeda, só mudam as cotações; a moeda vale no contas a pagar e no contas a receber) |
| **O que não está pronto** | O **tratamento contábil** que o contador ainda confirma (a taxa e o adiantamento); a **conferência de quando a parcela do empréstimo em moeda nasce como título** (ponto meu, sem pergunta a você; seção 2.10, item 4); a **carga das cotações de cada moeda além do dólar** (seção 2.10); o **canal da ordem ao exterior** de cada banco (plugin); a **validação de formato** do IBAN, do SWIFT e do roteamento; a **carga** das instituições financeiras (provisória, 1.061 linhas); e a **série da Selic** em `Cad_Serie_Cotacao` (Q157-E4, sem fonte) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo, das regras e das respostas registradas no documento 14. **Vale o texto das origens** (volume 1) e, onde houve resposta sua depois, o documento 14.*

## 2.1 O princípio que liga os doze documentos

**Tudo que abate um título em moeda estrangeira é lançado na moeda do título**: a baixa, a renegociação, o crédito aplicado e o encontro de contas. O **real entra no fechamento do câmbio**, pela taxa que quem paga ou recebe **digita** (a taxa do contrato de câmbio; sem contrato, a que o operador do financeiro digita do pagamento). A estimativa em reais do título é só referência. **A variação cambial vem em duas etapas:** a **reavaliação do fim do mês** dos títulos e dos créditos em moeda com saldo, e o **ajuste final na quitação**, que é a diferença entre a última taxa em que o saldo ficou contabilizado e a taxa do fechamento do câmbio. A **moeda funcional é o real**; título que já existia fica sem moeda, sem carga.

## 2.2 O título em moeda estrangeira e a variação cambial (documento 101)

Nasce da sua resposta à Q100-18 («tem que ter o que tem que pagar em moeda; pode ter uma coluna do valor convertido em reais para referência»). Propôs **1 entidade nova e 22 campos** (4 em `Mov_Titulo`, 2 em `Mov_Titulo_Baixa`, 3 em `Mov_Credito` e 13 em `Mov_Titulo_Reavaliacao`). **As regras:** o saldo é **na moeda do título e continua derivado, nunca armazenado**; o título está quitado quando o saldo na moeda zera (o valor em reais pago não decide); o **valor em aberto em reais é sempre estimativa**, marcada assim nos relatórios, no fluxo de caixa e na carteira (**em outra cor, Q101-6**); a **reavaliação do fim do mês** grava `Mov_Titulo_Reavaliacao` e gera lote de `variacao_cambial` para o título com saldo; o **ajuste final** na baixa vai para `Mov_Lote_Lancamento` com `Origem_Tipo` = `variacao_cambial`, de modo que a soma das reavaliações e do ajuste é a variação total, **sem contar duas vezes**; o **estorno** de baixa devolve o saldo na moeda e estorna a variação do lote; a **renegociação** é sempre na moeda de origem (Q101-7); o **Y520** usa o `Valor_Pago_Reais` menos as retenções. **O que mudou depois:** a regra 5 (desconto e juros) e a regra 6 (adiantamento) **foram trocadas**, a regra 7 (crédito e encontro só na mesma moeda) foi **superada** pela moeda de paridade (Q101-3b e Q123-1, revisão 25), e a regra 6 virou a reavaliação mensal do adiantamento (2.8).

## 2.3 Dados do exterior na entrada do título (documentos 103 e 104)

Move para **a entrada do título** o que antes nascia só na baixa: **a natureza da operação cambial** (`ID_Natureza_Operacao_Cambial`, **obrigatória** quando o participante é não residente, **em qualquer moeda**, Q103-2 e Q103-10), a **forma de pagamento prevista** (`Forma_Pagamento_Exterior_Prevista`, ponto de partida) e a **referência** (`Referencia_Operacao`: contrato, fatura ou documento do exterior; também o número do contrato de câmbio, Q101-8a). A **forma real** é **obrigatória na baixa e confirmada no momento do pagamento** (Q103-8); a baixa **herda** os dados do título (Q103-1). O **royalty** do exterior sem nota entra como título **avulso**, e com nota entra pela nota (Q103-3); a natureza do royalty vem **da origem**, indicada pelo contador no cadastro de cálculo (Q103-6, D-N374). No adiantamento, que não passa por título, a natureza e a forma são obrigatórias **no próprio lançamento do crédito** (Q103-9). O **documento 104** é só **registro**: a faixa de US\$ 50.000 saiu em 22/10/2026, e **na baixa vale sempre o contrato de câmbio** (o valor que cai na conta); sem campo.

## 2.4 O banco e a conta no exterior (documentos 105, 106 e 129)

O **105** descobriu dois problemas na proposta do documento 100: o campo estava no lugar errado e o cadastro de bancos **não aceitava banco estrangeiro** (a identidade era o ISPB). Com a sua resposta (**Q105-1: há cliente com conta da empresa no exterior**), o **106** desenhou o **cadastro de banco e conta no exterior**: país (`ID_Pais`) e `Codigo_Swift` na instituição; **IBAN** e **código de roteamento** na conta da empresa e no dado bancário do fornecedor; `Codigo_Ispb`, `Agencia` e `Numero_Conta` deixam de ser obrigatórios e passam a **regra por país**. O ERP **deduz sozinho** que a baixa saiu de, ou entrou em, conta no exterior (**formas 4 e 5 do Y520**), pelo país da instituição, **sem indicador** (Q105-2). O **129** responde à Q108-1 («no caso de não ter o ISPB usar o BIC/SWIFT, só precisa ter um indicador»): **`Tipo_Identificador`** (`ispb` ou `bic_swift`) na instituição e **`Tipo_Identificador_Conta`** na conta e no dado bancário do fornecedor; **os dois códigos continuam em campos diferentes** e podem coexistir (Q129-5); **a obrigatoriedade depende do país e do indicador juntos** (Q129-2, esclarecida em 28/10/2026, D-N397: o país fica sempre na regra); fora do Brasil não há ISPB (Q129-7a); a **unicidade** vale para o código que o indicador aponta (Q129-3), por ora pela camada de integração. **Custo:** 3 campos, nenhuma entidade.

## 2.5 A remessa internacional e o banco intermediário (documentos 107 e 124)

O **107** nasce da sua resposta «incluir» à Q106-5 e o **124** o detalha; **onde divergem, vale o 124**. Você aprovou tudo com «**sim aprovo**» em 27/10/2026 (**D-N371**): as seis perguntas do 107 e os sete pontos do 124. **O desenho:** **`Mov_Remessa_Bancaria_Item_Exterior`** (entidade nova, **16 campos**) guarda a **ordem ao exterior**, uma linha por item de remessa, só quando o **banco do favorecido está no exterior** (Q107-3a); a remessa com ordem ao exterior **só tem itens ao exterior** e sai de conta em banco brasileiro (Q107-1b); a **natureza** é sempre a do título e não muda depois de a ordem sair (Q107-6, Q107-6a); `Responsavel_Tarifas` é **obrigatório e sem valor padrão** (o ERP sugere pelo histórico do participante e o operador confirma, Q107-4 e Q107-4a); o **banco intermediário** fica só no dado bancário do **fornecedor** e na ordem (Q107-5); `Taxa_Cambio_Contrato_Previo` guarda a taxa de contrato fechado **antes** da ordem (Q107-1a). **O retorno** traz **contrato, taxa e valor em reais** (3 campos em `Mov_Retorno_Bancario_Item`), mas **só a taxa é copiada** para a baixa: o `Valor_Pago_Reais` é **calculado** (um só arredondamento) e o valor em reais do retorno é **conferência contra o extrato**, com tolerância de **R$ 0,04** (Q107-2a); **só o câmbio**, sem IOF nem tarifas (Q107-2b). **A forma do Y520** é deduzida pela precedência: conta da empresa no exterior, ordem, forma prevista, histórico; e confirmada na tela ao gerar a remessa. **Fora do desenho:** o ERP **não envia SWIFT** nem cadastra contrato de câmbio (só a referência), **não há** instrução de recebimento, limite e fracionamento, campo de tarifa de câmbio nem mais de um intermediário.

## 2.6 A taxa de fechamento do mês (documento 112)

Responde à Q101-9. **Taxa única: a PTAX de venda** do Banco Central, para título a pagar e a receber (Q112-1); em dia sem cotação vale **a última cotação até a data**, isto é, a do **último dia útil do mês** (Q112-2; com 31/10/2026 em sábado, vale a de sexta, 30/10). A série vem de `Cad_Serie_Cotacao` com a marca **`Uso_Fechamento`**; a reavaliação guarda **`ID_Serie`** e **`Data_Referencia_Taxa`** (Q112-3). **Sem cotação no fechamento:** o ERP **avisa a pendência**, pode **carregar automaticamente a PTAX** do Banco Central, e o **fechamento da contabilidade espera** até a cotação existir (Q112-4 e Q112-6); para moeda que o Banco Central não divulga, o usuário **digita a cotação ou indica a fonte**, em **`Referencia_Fonte`** (Q112-5 e Q112-7). **Os pontos do contador** (a PTAX de venda única, a PTAX como «taxa à vista» do CPC 02 e a taxa da variação tributada pelo regime de competência) **seguem abertos** no documento 188.

## 2.7 O título e a baixa em moeda: detalhamentos (documentos 119 e 121)

**Documento 119 (Q101-1).** Os **quatro campos** do título (moeda, valor na moeda, taxa estimada e data da taxa) e o `Valor_Titulo` passam a ser, nesses títulos, o **valor estimado em reais**. Você respondeu «seguir com todas as sugestões e a precisão de 8 casas» (D-N360): título com parcela de origem em reais **vale a moeda informada, com aviso** (Q101-1a); a `Data_Taxa_Estimada` guarda **o dia da cotação usada** (Q101-1b); a taxa estimada é **editável até o primeiro movimento** do título (Q101-1c); o título novo da renegociação **herda a taxa** em que o saldo antigo estava contabilizado (Q101-1d); e **`Mov_Serie_Cotacao_Valor.Valor` tem 8 casas** (`numeric(19,8)` por exceção no gerador do DDL, Q101-1e). **Documento 121 (Q101-8).** **Quem baixa lança a taxa da moeda, com o contrato de câmbio** (D-N361), e o número do contrato fica em `Referencia_Operacao` (Q101-8a). A conferência é do valor em reais contra o extrato, com **tolerância de R$ 0,04** (parâmetro; Q101-8b); na **baixa sem dinheiro** a taxa continua **obrigatória**, como **taxa de referência** (Q101-8c), e a diferença para o valor contabilizado é **variação cambial** (Q101-8g); **sem aprovação do banco o item fica pendente, sem baixa** (Q101-8d); **desconto e juros** ficam na moeda do título, são **convertidos pela taxa da baixa e ficam fora da variação cambial**, que incide só sobre o valor baixado (Q101-8e); a diferença de centavos vai para **`Valor_Arredondamento_Com_Sinal`** (campo novo), acima da tolerância a baixa **não é confirmada** até corrigir a taxa, e o valor é lançado **no lote da baixa** numa conta de resultado parametrizada, que é do contador (Q101-8f1 a f3, D-N364).

## 2.8 A reavaliação do adiantamento e do crédito (documento 120)

Você respondeu à Q101-10: «**Sim, é calculada a variação cambial**», esclarecido como **reavaliar o adiantamento em moeda todo mês** (D-N361), o que **trocou a regra 6 do documento 101**. A **Q101-10a (sim)** criou a entidade **`Mov_Credito_Reavaliacao`** (15 campos) em vez de generalizar a do título; a **Q101-10b** e a correção de 28/10/2026 (**D-N396**) fixam que **todo crédito em moeda estrangeira**, financeiro ou não, é reavaliado, **nos dois sentidos** (o dado a fornecedor é um valor a receber; o recebido de cliente, um valor a pagar), **contra a minha recomendação**, que era só o adiantamento financeiro; a **Q101-10c (sim)** faz valer, na aplicação contra o título, o **valor contabilizado** do crédito (o da última reavaliação), e a diferença para o título é a variação realizada. **A Q123-2 (sim)** torna a `Taxa_Cambio` do crédito **obrigatória em todo crédito em moeda estrangeira** (no não financeiro é a taxa de partida). **O fechamento espera a cotação** e o crédito totalmente aplicado não é reavaliado. **Moeda de paridade** (Q101-3b e Q123-1, revisão 25): na aplicação do crédito e no encontro de contas entre moedas diferentes, o usuário escolhe **uma das duas moedas** como paridade e informa a **cotação de equivalência** (quantidade da outra moeda por uma unidade da moeda de paridade; dólar a R$ 5,00: paridade dólar = 5,00, paridade real = 0,2).

## 2.9 Regras que valem para o motor inteiro

1. **Moeda só no título e no crédito.** O pedido, a parcela, o empréstimo e a nota **não ganham moeda** (Q101-5); a moeda é informada por quem lança o título, em qualquer origem.
2. **A taxa é digitada**, nunca tirada da série à força: a série só **sugere** na tela (exceção à regra da revisão 35, Q100-17). Nas baixas de tipo **encontro** de título em moeda, as duas baixas levam **a mesma taxa**, a do encontro (D-N358).
3. **Série de cotação com 8 casas**; a precisão por moeda a equipe confere (Q101-1e).
4. **Fechamento espera** a cotação de cada moeda com saldo; a pendência vai à **área de inconsistências** (`Mov_Processo_Inconsistencia`, Q113-11), que também recebe o item de retorno bancário sem taxa ou não aprovado, a carga da cotação do Banco Central e o Y520.
5. **O Y520 não muda** pelo adiantamento reavaliado: vale o `Valor_Pago_Reais` da data em que o dinheiro saiu.
6. **Valor em aberto em reais** é sempre estimativa, nunca gravada, em outra cor nos relatórios.
7. **Natureza do câmbio** obrigatória para qualquer pagamento ou recebimento com não residente, inclusive em reais (Q103-10).
8. **A variação cambial vale para o que a empresa deve e para o que tem a receber** (D-N396); o **título** (`Mov_Titulo_Reavaliacao`) e o **crédito** (`Mov_Credito_Reavaliacao`) cobrem os dois lados. **Outros débitos em moeda** são títulos como os demais (2.10); o **contrato de empréstimo** em si não tem moeda; **a variação do empréstimo em moeda segue a regra de todo título** (reavaliação do mês na parcela que já é título e variação realizada na baixa; Q-N16-4 a Q-N16-6, respondidas).

## 2.10 Atualização de 07/12/2026: a variação cambial vale para toda moeda (resposta à Q-N16-1, D-N791)

Você respondeu à Q-N16-1: «com relação ao câmbio, todo título que tiver em outra moeda que não é a funcional da empresa tem que se calcular a variação cambial da mesma forma que é feito com o dólar; a única coisa que muda são as cotações; no caso de um documento lançado em outra moeda, por exemplo euro, tem que colocar as cotações do euro no sistema para serem calculadas as variações cambiais». **Como li:**

1. **Uma regra só, para qualquer moeda.** O dicionário **já é assim**: a moeda do título é qualquer linha de `Cad_Moeda` (`ID_Moeda_Titulo`); a série de cotação é **por par de moedas** (`Cad_Serie_Cotacao`, `ID_Moeda_Origem` e `ID_Moeda_Destino`: «qualquer par de moedas é um par válido»); a marca `Uso_Fechamento` vale **no máximo uma série ativa por par**; e a reavaliação (`Mov_Titulo_Reavaliacao` e `Mov_Credito_Reavaliacao`) lê a série marcada **da moeda do título ou do crédito**. **Não há entidade nem campo novo.** O adiantamento e o crédito em qualquer moeda também são reavaliados (D-N396); a baixa usa a taxa do contrato de qualquer moeda.
2. **O que cada moeda nova exige, de dados:** a moeda em `Cad_Moeda` (por exemplo EUR, com as casas decimais da ISO 4217), **uma série de taxa de câmbio** (EUR para BRL) com `Uso_Fechamento`, e as **cotações** em `Mov_Serie_Cotacao_Valor` (8 casas). **Sem a cotação no fechamento**, o ERP avisa a pendência e **o fechamento espera** (Q112-4 e Q112-6); se o Banco Central não divulga a moeda, o usuário digita a cotação ou indica a fonte em `Referencia_Fonte` (Q112-5 e Q112-7). **Vale a conferência da carga automática do Banco Central** (Q112-4): o documento 112 a prevê «para as moedas que ele divulga».
3. **Ponto de critério que continua com o contador:** o documento 112 e a Q112-1 falam em **«PTAX de venda»** como taxa única. **Para o euro e para as outras moedas eu não verifiquei qual taxa do Banco Central corresponde** (a página de dados abertos «Taxas de câmbio, todos os boletins diários» existe, mas eu não li o conjunto de dados). A pergunta é a mesma da Q101-9, no documento 188, e agora vale por moeda.
4. **Empréstimo (Q-N16-4, respondida em 07/12/2026).** Você respondeu: «variação cambial também vale para os empréstimos, se tiver em outra moeda». **Vale, então, para o empréstimo em outra moeda.** **Como li, e mantenho:** `Mov_Emprestimo` **não tem moeda**: só a marca `Referenciado_Moeda_Estrangeira` (revisão 38, sobre o crédito de juros, sem câmbio). Como você falou em **«todo título»**, li que a variação cambial incide **sobre o título**; a parcela de um empréstimo em moeda é um título, e a moeda do título é informada por quem lança, **inclusive na origem empréstimo** (Q101-5). Portanto **não desenhei moeda no contrato do empréstimo** nem saldo devedor reavaliado fora dos títulos. **Q-N16-5 e Q-N16-6, respondidas em 07/12/2026 (D-N793 e D-N794).** Primeiro você disse: «a variação cambial calculamos pelo saldo, só na baixa e calculado a variação da parcela que foi paga, não precisa calcular variação cambial parcela a parcela» (D-N793). Eu vi um conflito com a reavaliação do mês e perguntei (Q-N16-6); você respondeu: «**pode calcular parcela a parcela em moeda sem problemas, para deixar tudo uniforme**» (D-N794). **Como li, e vale:** (a) o empréstimo em moeda **segue a mesma regra de todo título**: a parcela que é título em moeda é **reavaliada no fim do mês** pela taxa de fechamento (`Mov_Titulo_Reavaliacao`, Q101-4) e a variação é **realizada na baixa**, pelo valor baixado (documentos 101 e 121); (b) **não há exclusão do empréstimo** nem marca por origem; (c) o «só na baixa» da D-N793 fica como **«não precisa»**, não como proibição, e **vale a uniformidade**. **Nada muda no dicionário** (a regra já é essa) **e nada foi aplicado.** **Ponto meu a verificar, sem pergunta a você:** a reavaliação só alcança a parcela **que já é título**; `Mov_Emprestimo_Parcela` guarda só valores previstos e a parcela vira título quando «gera o título a pagar», e o campo `Numero_Parcelas_Contratadas` admite que nem todas tenham nascido («antes de todas as parcelas nascerem»). **Não li quando a parcela nasce como título** (documento 200, seção 2); se for só perto do vencimento, a variação do mês **não alcança as parcelas futuras**, e isso volta a você como pergunta só se for o caso.

5. **A moeda vale nos dois lados (Q-N16-2).** Você respondeu: «a moeda vale tanto nos títulos do contas a pagar quanto do contas a receber». **O dicionário já é assim**: `Mov_Titulo` é uma entidade só, com `Tipo` pagar ou receber, e os campos de moeda, a baixa pela taxa do contrato e a reavaliação valem para os dois; o crédito também (`Mov_Credito.Tipo`). **Leitura minha:** a pergunta era se o pedido, a parcela e a nota continuam em reais, com a moeda só no título (Q101-5); como você **não pediu moeda no pedido, na parcela nem na nota**, li que **continuam em reais** e que a moeda nasce no título. **Se você queria a moeda também no pedido, na parcela ou na nota, diga**: é desenho novo, e a importação e a exportação (DUIMP, nota de exportação) eu **não verifiquei**.

## 2.11 Detalhamento da Q-N16-3: o que o corpo dos documentos diz e o que vale hoje

**Decidido em 07/12/2026 (D-N792): você escolheu a opção A** («seguir caminho A»). **Vale, portanto, o quadro abaixo e o documento 14**; o corpo dos documentos 101, 103, 105, 106, 107, 120 e 124 **não foi alterado e não ganhou aviso**. As opções B e C ficam registradas só como alternativas **não escolhidas**.

Você pediu «Q-N16-3 detalhar». A pergunta era: aceita que a **situação** de cada pergunta e de cada regra fique **neste quadro e no documento 14**, e que o corpo das origens **não seja reescrito**? Abaixo está o quadro inteiro, em duas partes, e depois as três opções (a **A** foi a escolhida). **Fonte de cada linha:** o aviso no topo de cada documento, o documento 14 (D-N346 a D-N397) e o dicionário na revisão 73; **onde o corpo e o aviso divergem, vale o aviso**, e onde o aviso é anterior à resposta, vale o documento 14.

**A. Perguntas que o corpo ainda mostra como abertas ou sem resposta**

| Onde | Pergunta (como o corpo a mostra) | Situação real | Decisão e revisão |
|---|---|---|---|
| 101, seção 9 | **Q101-1**: os quatro campos do título e a nova descrição de `Valor_Titulo` | **Respondida, sim** (26/10/2026); saiu a marca «confirmar» | D-N360; revisão 24 |
| 101, seção 9 | **Q101-3b**: crédito aplicado e encontro de contas **só entre itens da mesma moeda** | **Respondida em sentido contrário** (27/10/2026): **moedas diferentes aceitas**, com **moeda de paridade e cotação de equivalência** informadas pelo usuário | D-N368, D-N370 (Q123-1); revisão 25 |
| 101, seção 9 | **Q101-5**: a moeda é informada por quem lança, em qualquer origem | **Respondida, sim** (27/10/2026) | D-N368 |
| 101, seção 9 | **Q101-6**: o valor em aberto em reais aparece como estimativa | **Respondida, sim** (27/10/2026): grifado ou em outra cor; regra de tela e de relatório, sem campo | D-N368 |
| 101, seção 9 | **Q101-8**: a baixa na moeda do título, com a taxa digitada | **Respondida, sim** (26/10/2026), com Q101-8a a 8g | D-N361 a D-N364; revisão 24 |
| 101, seção 9 | **Q101-9**: qual taxa de fechamento e de qual série | **Respondida pelo documento 112** (Q112-1 a Q112-7, 26/10/2026); **o critério segue com o contador** | D-N355 (revisão 22); documento 188 |
| 101, seção 9 | **Q101-10**: o adiantamento em moeda **não é reavaliado** (recomendação: sim, a confirmar com o contador) | **Respondida no sentido contrário** (26/10/2026): **é reavaliado todo mês**; e a Q101-10a a 10c (27/10/2026): entidade `Mov_Credito_Reavaliacao`, **todo crédito em moeda**, valor contabilizado na aplicação; **nos dois sentidos** (28/10/2026) | D-N361, D-N368, D-N396; revisões 24 e 25 |
| 103, seção 8 | **Q103-6**: o contador indica a natureza do royalty | **Respondida, sim** (27/10/2026): fica **na origem**, no cadastro de cálculo do royalty | D-N374 (documento 127, Q127-5) |
| 107, seção 9 | **Q107-1 a Q107-6**: a ordem ao exterior e o banco intermediário | **Respondidas, «sim aprovo»** (27/10/2026), com os sete pontos do 124 | D-N371; revisão 25 |
| 120, seção 9 | **Q101-10a, 10b e 10c** (a 10b como «só o adiantamento financeiro»: recomendação sim) | **Respondidas** (27/10/2026): a 10a e a 10c, sim; a **10b, no sentido contrário** (todo crédito em moeda) | D-N368, D-N396 |
| 124, seção 7 | **Q107-1 a Q107-6, Q107-1a, 1b, 2a, 2b, 3a, 4a e 6a** («minha recomendação: sim») | **Respondidas, «sim aprovo»** (27/10/2026) | D-N371; revisão 25 |
| 129, seção 7 | **Q129-1 a Q129-8** | Já aparecem **respondidas** no próprio documento (versão 5, 28/10/2026) | D-N376 a D-N381, D-N397 |
| 112, 119, 121 | Todas as perguntas | Já aparecem **respondidas** no próprio documento | D-N355, D-N360 a D-N364 |
| 104, 105, 106 | Perguntas sem efeito ou respondidas | **Nenhuma aberta** (a faixa saiu; Q105-1 a 105-4 e Q106-1 a 106-5, 22/10/2026) | D-N349, D-N350 |

**B. Regras e frases do corpo que mudaram depois**

| Onde | O que o corpo diz | O que vale hoje | De onde vem |
|---|---|---|---|
| 101, regra 5 | O aviso no topo do 101 diz que a regra 5 (desconto e juros na baixa em moeda) **mudou** | Desconto e juros ficam **na moeda do título**, são **convertidos pela taxa da baixa** e **não são variação cambial** | Q101-8e, D-N362 |
| 101, regra 6 | O adiantamento **não é reavaliado** (item não monetário do CPC 02, a confirmar) | O adiantamento é **reavaliado todo mês**; vale para **todo crédito em moeda** e **nos dois sentidos**; o contador confirma o tratamento | D-N361, D-N368, D-N396 |
| 101, regra 7 e seção 4.3 | Crédito e encontro **só entre itens da mesma moeda**; entre moedas diferentes o ERP **bloqueia com aviso** | **Moedas diferentes aceitas**, com `ID_Moeda_Paridade` e `Cotacao_Equivalencia` em `Mov_Credito_Aplicacao` e em `Mov_Titulo_Encontro_Contas` | Q101-3b e Q123-1, D-N368 e D-N370 |
| 101, seção 4.4 | `Taxa_Cambio` do crédito **obrigatória só** no adiantamento financeiro | **Obrigatória em todo crédito em moeda estrangeira** (no não financeiro é a taxa de partida da reavaliação) | Q123-2, D-N370 |
| 101, seções 4.5 e 10 | `Mov_Titulo_Reavaliacao` com **13 campos** (22 no total do documento) | **15 campos** (entraram `ID_Serie` e `Data_Referencia_Taxa`) | Q112-3, revisão 22 |
| 119, Q101-1e | Precisão da cotação como pergunta | **8 casas decimais** (`numeric(19,8)` por exceção no gerador do DDL) | D-N360 |
| 120, regra 1 | Só o adiantamento **financeiro** é reavaliado | **Todo crédito em moeda**, financeiro ou não | Q101-10b, D-N368 e D-N396 |
| 120, seção 9 (linha «Contador») | O contador é consultado na «seção 2.2 do documento 38» | A seção **já não existe**; tudo do contador está no **documento 188** | D-N501 (09/11/2026) |
| 106, seção 4.1 | `Codigo_Ispb` **obrigatório quando o país é o Brasil**; identidade = ISPB (Brasil) **ou** SWIFT (exterior) | O ISPB **deixa de ser identidade**; a regra combina **país e indicador** (`Tipo_Identificador`); a **unicidade** vale para o código que o indicador aponta | Q108-1, Q129-2, D-N376 a D-N381 e D-N397 |
| 105, opção B | Campo **`Eh_Conta_Exterior`** na conta contábil | **Superada**: o ERP **deduz** a conta do exterior pelo **país da instituição**, sem indicador | Q105-2 e Q105-4, D-N350 |
| 103 e 104 | A faixa de US\$ 50.000 e a conversão para a moeda do limite | **Retiradas**; na baixa **vale sempre o contrato de câmbio**; sem campo | D-N349 |
| 107, regra 1 | A ordem existe quando o favorecido é **participante não residente** | A ordem só existe quando o **banco do favorecido está no exterior** | Q107-3a, D-N371 |
| 107, regra 4 | A baixa copia `Taxa_Cambio_Ocorrencia` **e** `Valor_Reais_Ocorrencia` para `Taxa_Cambio` e `Valor_Pago_Reais` | **Só a taxa é copiada**; `Valor_Pago_Reais` é **calculado**; o valor em reais do retorno **confere** com o extrato (tolerância de R\$ 0,04) | Q107-2a, D-N371 |
| 107, regra 5 | Retorno sem a taxa: a baixa fica «pendente de taxa» e **nada trava o retorno** | O item **fica pendente e não gera baixa**, na área de inconsistências | Q101-8d, D-N362 |
| 107, seção 8 | `Mov_Remessa_Bancaria_Item_Exterior` com **15 campos** (21 no total do documento) | **16 campos** (entrou `Taxa_Cambio_Contrato_Previo`; 22 no total) | Q107-1a, D-N371 |
| 101, 103, 104, 105, 106, 107 e 124 | «**Nada foi alterado no dicionário**» e contagens da **revisão 20 a 24** | **Aplicado** nas revisões 21, 22, 24 e 25; as contagens valem para a data de cada documento | Seção 3.2 |

**As três opções para a Q-N16-3 (escolhida: A)**

| Opção | O que é | Prós e contras |
|---|---|---|
| **A (escolhida em 07/12/2026)** | Manter o corpo das origens **sem alteração** e deixar a situação **neste quadro** (seção 2.11) e na seção 4 | Segue a regra do plano 289 («inteiros e sem alteração»); o quadro cabe numa página; **contra:** quem abrir só o documento 101 vê a pergunta aberta sem ver o quadro (o aviso no topo do 101 já aponta as mudanças de regra 5 e 6, **não** as respostas à Q101-3b, Q101-5, Q101-6 e Q101-10a a 10c) |
| **B** | A) mais um **aviso no topo** de cada um dos documentos 101, 103, 107, 120 e 124, apontando o quadro | **Corrige** o contra da opção A; **muda os documentos de origem** (cinco textos), e o plano 289 passaria a ter uma exceção |
| **C** | **Reescrever** o corpo dos documentos 101, 107 e 120 com o que vale | Deixa cada documento certo sozinho; **contraria** «inteiros e sem alteração», **perde o texto da época** e tem o maior risco de erro |

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades **que os doze documentos criam ou alteram para a moeda, a cotação, o exterior e a remessa ao exterior**, **inclusive entidades do mesmo assunto que os documentos não citam pelo nome** (`Cad_Moeda_Sucessao`, `Cad_Pais_Sucessao` e `Mov_Lancamento_CTA` vêm do inventário, documento 246, e do dicionário; cada uma está marcada «não citada» abaixo). **Fora da contagem:** as entidades que os documentos citam **e que são de outro destino**: `Cad_Regra_Conversao_Cambial_Base` (MO-08), `Mov_Ecf_Operacao_Exterior` (MO-09), `Mov_Remessa_Bancaria`, `Mov_Remessa_Bancaria_Item` e `Mov_Retorno_Bancario_Item` (MO-02), `Mov_Titulo_Encontro_Contas` e `Mov_Titulo_Retencao` (MD-01), e as de uso comum `Cad_Conta_Contabil`, `Cad_Ecf_Parametro`, `Cad_Empresa`, `Cad_Periodo_Fechamento`, `Cad_Usuario`, `Mov_Lancamento`, `Mov_Lote_Lancamento`, `Mov_Pedido_Venda_Item` e `Mov_Processo_Inconsistencia`. Os campos que os documentos acrescentam a elas (por exemplo os 3 de `Mov_Retorno_Bancario_Item`) não estão no total.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Moeda, cotação, país e natureza cambial: a moeda e as sucessões, a série de cotação e os valores, a natureza da operação cambial e o país | 7 | 58 | 7 |
| B. Título, crédito, baixa e reavaliação em moeda: o título, a baixa, a reavaliação do título, a renegociação, o crédito, a aplicação, a reavaliação do crédito e o ajuste de conversão (CTA) | 9 | 115 | 43 |
| C. Banco, conta e remessa ao exterior: instituição financeira, conta bancária, dado bancário do participante e a ordem de pagamento ao exterior | 4 | 71 | 15 |
| **Total** | **20** | **244** | **65** |

**Entidades por grupo.** **A.** `Cad_Moeda`, `Cad_Moeda_Sucessao` (não citada), `Cad_Serie_Cotacao`, `Mov_Serie_Cotacao_Valor`, `Cad_Natureza_Operacao_Cambial`, `Cad_Pais`, `Cad_Pais_Sucessao` (não citada). **B.** `Mov_Titulo`, `Mov_Titulo_Baixa`, `Mov_Titulo_Reavaliacao`, `Mov_Titulo_Reprogramacao`, `Mov_Titulo_Reprogramacao_Item`, `Mov_Credito`, `Mov_Credito_Aplicacao`, `Mov_Credito_Reavaliacao`, `Mov_Lancamento_CTA` (não citada). **C.** `Cad_Instituicao_Financeira`, `Cad_Conta_Bancaria`, `Cad_Participante_Dados_Bancarios`, `Mov_Remessa_Bancaria_Item_Exterior`.

**Entidades compartilhadas, contadas por inteiro** (o motor responde só pelos campos de moeda e de exterior; o resto é de outro destino): `Mov_Titulo` (`ID_Moeda_Titulo`, `Valor_Titulo_Moeda`, `Taxa_Estimada`, `Data_Taxa_Estimada`, `ID_Natureza_Operacao_Cambial`, `Forma_Pagamento_Exterior_Prevista`, `Referencia_Operacao`), `Mov_Titulo_Baixa` (`Taxa_Cambio`, `Valor_Pago_Reais`, `Valor_Arredondamento_Com_Sinal`, mais a semântica em moeda de `Valor_Baixado`, `Valor_Desconto`, `Valor_Juros_Multa` e `Valor_Financeiro`), `Mov_Credito` (`ID_Moeda_Credito`, `Taxa_Cambio`, `Valor_Pago_Reais`), `Mov_Credito_Aplicacao` (`ID_Moeda_Paridade`, `Cotacao_Equivalencia`), `Mov_Titulo_Reprogramacao` e `Mov_Titulo_Reprogramacao_Item` (a renegociação na moeda de origem), `Cad_Instituicao_Financeira` (`ID_Pais`, `Codigo_Swift`, `Tipo_Identificador`), `Cad_Conta_Bancaria` (`Iban`, `Tipo_Identificador_Conta`, `Codigo_Roteamento`, `ID_Moeda_Conta`) e `Cad_Participante_Dados_Bancarios` (`Iban`, `Codigo_Roteamento`, `Tipo_Identificador_Conta` e o banco intermediário). **Os campos que os documentos acrescentam a entidades que ficaram fora da contagem** (por exemplo `Mov_Retorno_Bancario_Item`, com `Numero_Contrato_Cambio`, `Taxa_Cambio_Ocorrencia` e `Valor_Reais_Ocorrencia`, e `Mov_Titulo_Encontro_Contas`, com a moeda de paridade) **não estão contados**.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| Título e crédito em moeda, baixa pela taxa digitada, reavaliação do título (4 + 2 + 3 campos e `Mov_Titulo_Reavaliacao`), natureza, forma prevista e referência na entrada (3 campos), faixa retirada, banco e conta no exterior (6 campos, 7 com a moeda da conta) (101, 103, 104, 105 e 106) | 21 (23/10/2026; documento 108). O `Codigo_Ispb` deixa de ser identidade (Q108-1). **Os quatro campos de moeda do título entraram com a marca «confirmar»** | D-N346, D-N348, D-N349, D-N350; Q105-3 (taxa digitada também sem contrato de câmbio) |
| Taxa de fechamento: `Uso_Fechamento` e `Referencia_Fonte` em `Cad_Serie_Cotacao`, `ID_Serie` e `Data_Referencia_Taxa` em `Mov_Titulo_Reavaliacao`, e a regra de que o fechamento espera a cotação (112) | 22 (26/10/2026; documento 113). **922 entidades e 9.998 campos** | Q112-1 a Q112-7 |
| Título em moeda sem a marca «confirmar», 8 casas na cotação, `Valor_Arredondamento_Com_Sinal`, desconto e juros convertidos pela taxa da baixa, baixa sem dinheiro (119 e 121) | 24 (26/10/2026; documento 122) | D-N360 a D-N364 |
| `Mov_Credito_Reavaliacao` (15 campos), `Taxa_Cambio` obrigatória em todo crédito em moeda, moeda de paridade (4 campos); `Mov_Remessa_Bancaria_Item_Exterior`, 3 campos em `Cad_Participante_Dados_Bancarios`, 3 em `Mov_Retorno_Bancario_Item`, valor novo em `Forma_Lancamento`; `Tipo_Identificador` e `Tipo_Identificador_Conta` (120, 107, 124 e 129) | 25 (27/10/2026; documento 133) | D-N368, D-N370 e D-N371; D-N376 a D-N381 (indicador e unicidade) |
| Correção do texto de `Mov_Credito` e de `Mov_Credito_Reavaliacao` (os dois sentidos) e o país sempre na regra (Q129-2) | Sem mudança de estrutura (**932 entidades e 10.130 campos** em 28/10/2026) | D-N396 e D-N397 |

*Leitura minha:* a coluna das revisões vem do registro das consolidações no documento 14 e dos avisos no topo de cada documento; **não conferi entidade por entidade** contra os relatórios de cada revisão. **O documento 123** (Q101-3b, Q123-1 a Q123-3) **não é um dos doze**, mas aplica-se aqui; ele está no **registro de revisões (R2)**, e eu só li o que o documento 14 diz dele.

## 3.3 O que não está no dicionário

- **A moeda do contrato de empréstimo** (`Mov_Emprestimo` não tem moeda nem câmbio; só `Referenciado_Moeda_Estrangeira`): em 07/12/2026 você disse que a variação cambial vale para **todo título em outra moeda** e **também para os empréstimos em outra moeda** (2.10); **a variação do empréstimo segue a regra de todo título, parcela a parcela** (Q-N16-4 a Q-N16-6) e o contrato fica sem moeda.
- **Pedido, parcela, empréstimo e nota em moeda** (Q101-5: só o título e o crédito têm moeda; em 07/12/2026 você não pediu moeda nesses, leitura da Q-N16-2 na seção 2.10).
- **A faixa de US\$ 50.000 e a paridade do contrato** (`Paridade_Contrato`): **retiradas** (documento 104).
- **Instrução de recebimento do exterior, limite e fracionamento, campo de tarifa de câmbio, mais de um banco intermediário, envio de mensagem SWIFT e cadastro de contrato de câmbio** (só a referência): **fora do desenho** (124, seção 8).
- **Conta de resultado do arredondamento, da variação cambial, do desconto e dos juros** em moeda: são **parâmetro do contador**; não há carga.
- **Validação de formato e dígito** do IBAN, do SWIFT e do roteamento (38, seção 3.3): o dicionário só guarda o valor (limites 34, 11 e 20; o de 20 é meu).
- **O canal da ordem ao exterior** de cada banco (arquivo, API ou portal): o **plugin do banco** trata; não verifiquei nenhum (documentos 107 e 124).
- **A carga das instituições financeiras atuais**: **provisória**, gerada em 28/10/2026 (**1.061 instituições ativas**, com `ID_Pais` = Brasil, ISPB e código de compensação). **Faltam três pontos seus** (seção 4).
- **A série da Selic** (acumulada no mês) em `Cad_Serie_Cotacao`: **sem fonte** (Q157-E4).
- **O DDL:** `Mov_Remessa_Bancaria_Item_Exterior` vai para a **onda 3**; `Cotacao_Equivalencia` e `Mov_Serie_Cotacao_Valor.Valor` saem como `numeric(19,8)`; o banco e o gerador aceitarem **índice único que ignora vazios** é pergunta à TI (Q129-3).
- **O que depende do contador e já está no dicionário só como texto:** o tratamento do adiantamento como item não monetário (**foi superado pela sua decisão de reavaliar**; o contador confirma), a **neutralização da variação não realizada no regime de caixa** (e-Lalur; **não verifiquei** se o desenho do lucro real do documento 93 cobre) e a **variação realizada do encontro com paridade**.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Respondidas (07/12/2026, D-N791 a D-N794):** **Q-N16-1** (a variação cambial vale para todo título em moeda que não a funcional, como a do dólar, e só mudam as cotações), **Q-N16-2** (a moeda vale nos títulos do contas a pagar e do contas a receber; seção 2.10, item 5), **Q-N16-3** (opção A: origens sem alteração, situação no quadro da seção 2.11 e no documento 14), **Q-N16-4** (a variação cambial vale também para os empréstimos em outra moeda) **Q-N16-5** (o «só na baixa» do empréstimo, depois lido como «não precisa») e **Q-N16-6** (o empréstimo em moeda segue a regra de todo título, parcela a parcela, para ficar uniforme; seção 2.10, item 4). **Nenhuma chegou a ir para o documento 38 como pergunta aberta; o 38 registra só que foram respondidas.**

**Com você (desta reunião):** **nenhuma pergunta aberta.** A **Q-N16-6** foi respondida («parcela a parcela, para deixar tudo uniforme», D-N794).

**Da carga (38, seção 3.3; já estavam abertas):**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Carga das instituições financeiras, ponto 1** | `Vigencia_Inicio` das 1.061 instituições: usei 2000-01-01, **as fontes não informam** | Manter 2000-01-01 como data de partida, marcada como provisória |
| **Carga das instituições financeiras, ponto 2** | A chave de `Cad_Pais` no lugar do texto `BRA` | Trocar pela chave do Brasil em `Cad_Pais` na carga final |
| **Carga das instituições financeiras, ponto 3** | As **cooperativas** entram (ISPB pela raiz do CNPJ, só nas que o Pix ou o STR confirmam)? | Só as que o Pix ou o STR confirmam |

**À equipe, sem bloqueio (38, seção 3.3):** **Q129-3** (índice único que ignora vazios); canal da ordem ao exterior por banco (plugin); formato e dígito de IBAN, SWIFT e roteamento; **código do CNAB e do Pix** com `Codigo_Ispb`, `Agencia` e `Numero_Conta` opcionais, obrigatórios só para instituição brasileira; **Q157-E4** (fonte da série da Selic).

**Do contador, no documento 188 (Parte 3, C43 a C99):** a **taxa de fechamento** (Q101-9, documento 112, seção 7), o **tratamento do adiantamento em moeda** (Q101-10b), a **neutralização da variação não realizada** no regime de caixa, a **conta de resultado do arredondamento**, a **variação realizada do encontro com paridade**, o **tratamento contábil da tarifa e do IOF do câmbio**, a **lista de naturezas** do banco contra a do Y520 (`Cad_Natureza_Operacao_Cambial`) e a **forma 2 para ordem em reais ao exterior**. **A numeração exata de cada uma eu não conferi.** **A mencionada «seção 2.2 do documento 38»** (documento 120, seção 9) **já não existe**: o 38 hoje manda tudo do contador para o 188.

**Perguntas dos documentos que já foram respondidas e aplicadas** (não estão abertas, embora o corpo de alguns ainda as mostre assim): **Q101-1, Q101-1a a 1e, Q101-2 a Q101-8g, Q101-9** (pelo 112: Q112-1 a Q112-7), **Q101-10, 10a a 10c, Q103-1 a Q103-10, Q104-1 a Q104-8** (sem efeito), **Q105-1 a Q105-4, Q106-1 a Q106-5, Q107-1 a Q107-6 e os sete pontos do 124** (D-N371), **Q108-1 e Q129-1 a Q129-8** (D-N376 a D-N381 e D-N397) e **Q123-1 a Q123-3** (D-N370).

*Seis perguntas nasceram desta reunião (Q-N16-1 a Q-N16-6); **todas foram respondidas** (a Q-N16-3 pela opção A). **Nada foi aplicado ao dicionário.***

# 5. Fontes oficiais lidas e limites

**Lidas nos documentos de origem** (por quem os escreveu): o **CPC 02 (R2)**, pela cópia da CVM, por extração de texto, **sem os apêndices**; a **IN RFB 1.079/2010**, em página de legislação; a **Resolução BCB 277**, por resumo (Legisweb e Okai; a página do Okai está marcada como desatualizada); os **dados abertos do Banco Central** sobre taxas de câmbio (cortados em partes); a **Wikipedia** sobre IBAN e ISO 9362; um **formulário de universidade americana** (só como exemplo de campos); o **blog da Ebury** e a **documentação da Modern Treasury** sobre o responsável pelas tarifas (OUR, SHA e BEN contra DEBT, SHAR e CRED); as páginas do **Bradesco** e do **Santander** sobre ordem de pagamento ao exterior; o **manual da ECF** (quadro do campo `FORMA` do Y520, leiaute 12, pelo documento 88) e um **artigo de blog** sobre o cálculo da PTAX.

**Limites que valem para tudo acima:**

1. **As leituras de norma, de prática bancária e de contabilidade são minhas e não foram conferidas** com o contador, com o texto oficial nem com o banco do cliente, salvo onde o documento de origem diz o contrário. O CPC 02 foi lido **sem os apêndices**, a IN RFB 1.079 **por resumo de página**, a Resolução BCB 277 **por resumo**, o IBAN e o BIC **pela Wikipedia** (não a ISO 13616 nem a ISO 9362), e o funcionamento da PTAX **por artigo de blog** (conferir no site do Banco Central). **Não verifiquei** se a PTAX de **venda** é a prática dominante do mercado.
2. **Este resumo vem do início de cada documento, das tabelas-resumo, das regras e das respostas registradas.** Eu **não reli os cerca de 200 KB de texto** das origens para esta página; vale sempre o texto das origens.
3. **Os doze documentos são de outubro de 2026**, de quando o dicionário tinha de **915 a 929 entidades** (revisões 20 a 25); as contagens deles valem para essa data e as de hoje estão na seção 3.1. **Vários trazem no corpo o que ainda era proposta**; o aviso no topo diz o que entrou e **vale sobre o corpo** (por exemplo, o 107 diz «não consolidado», e o 124 e a revisão 25 o aprovam).
4. **O documento 129 é conversão do Word** (versão 5, de 28/10/2026): o «# Sumário» vazio foi retirado e as tabelas ficam com o espaçamento do conversor. **Se algo não bate com o Word original, vale o Word.**
5. **A lista de entidades da seção 3.1 é medida por citação** nos doze documentos, **completada por mim** com `Cad_Moeda_Sucessao`, `Cad_Pais_Sucessao` e `Mov_Lancamento_CTA`, que **não são citadas por eles** (a sucessão de moeda e de país e o ajuste de conversão vêm do inventário, documento 246, e do dicionário), e **pode estar incompleta** ou incluir entidade que outro destino também reivindica. **As entidades compartilhadas** (título, baixa, crédito, aplicação, instituição, conta e dado bancário) estão **contadas por inteiro**, o que **infla** os campos do motor; a lista de campos de moeda de cada uma está na seção 3.1. **Outras entidades do mesmo assunto ficam em outros destinos** e **não** estão contadas: `Cad_Regra_Conversao_Cambial_Base` (MO-08), `Mov_Ecf_Operacao_Exterior` (MO-09), `Mov_Remessa_Bancaria`, `Mov_Remessa_Bancaria_Item` e `Mov_Retorno_Bancario_Item` (MO-02), `Mov_Titulo_Encontro_Contas` e `Mov_Titulo_Retencao` (MD-01), e as de importação e exportação (`Mov_Duimp_Item_Cambio`, `Mov_Nfse_Comercio_Exterior`, `Mov_Agencia_Turismo_Repasse`, `Mov_Reinf_Rendimento_Exterior`, `Cad_Operador_Estrangeiro`, `Cad_Participante_Estrangeiro`).
6. **O percentual do documento 246 (90%) não foi recalculado.** A frase «nada de desenho em aberto» **volta a valer em estrutura** (a Q-N16-1 foi respondida sem campo novo); a linha do 246 diz o que resta.
7. **O número de cada pergunta do contador** (C43 a C99) **não foi conferido**: o documento 188 (CT-02) não está entre os documentos do projeto e eu só tenho o resumo da Parte 3 que o documento 38 traz.
8. **Nada foi validado pelo contador nem testado com banco ou com dados.** Os exemplos dos documentos são aritméticos e ilustrativos.
9. **A leitura da Q-N16-5 e da Q-N16-6 é minha** (as frases são curtas): li o «só na baixa» como «não precisa» e a Q-N16-6 como **uniformidade com os demais títulos**, sem exclusão do empréstimo. **Não li quando a parcela do empréstimo nasce como título** (`Mov_Emprestimo_Parcela` diz só «quando esta parcela gera o título a pagar»; o documento 200, seção 2, não está entre os que li).

**Fontes (sem link: lidas nos documentos de origem):** **101**, seção 11; **103**, seção 10; **104**, seção 6; **105**, seção 8; **106**, seção 9; **107**, seção 10; **112**, seção 8; **119**, seção 9; **120**, seção 10; **121**, seção 9; **124**, seção 9; **129**, seção 8.

# Origem: documento 101

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Título em Moeda Estrangeira e Variação Cambial na Baixa — Documento 101 (versão 4)

> **Atualização da revisão 24 (26/10/2026, documento 122, D-N360 a D-N364).** As respostas às Q101-1, Q101-8 (e 8a a 8g) e Q101-10 entraram no dicionário **como texto** dos campos de `Mov_Titulo`, `Mov_Titulo_Baixa`, `Mov_Titulo_Reprogramacao_Item` e `Mov_Credito`, mais o campo novo `Mov_Titulo_Baixa.Valor_Arredondamento_Com_Sinal` e a precisão de 8 casas na cotação da série. **A regra 5 (desconto e juros) e a regra 6 (adiantamento) deste documento mudaram:** desconto e juros em moeda são convertidos pela taxa da baixa e ficam fora da variação cambial; o adiantamento em moeda é reavaliado todo mês. A entidade da reavaliação do adiantamento (documento 120) **não entrou**, porque as Q101-10a a Q101-10c estão sem resposta.

> **Consolidado na revisão 21 (23/10/2026, documento 108), exceto a seção 4.3 sobre crédito aplicado e encontro de contas (Q101-3b, sem resposta).** As contagens abaixo são as de quando o documento foi escrito. As Q101-1, Q101-5 e Q101-8 entraram no dicionário com a marca "confirmar".

*Proposta de desenho, que nasce da sua resposta à Q100-18 (documento 100): "tem que ter o que tem que pagar em moeda; pode ter uma coluna do valor convertido em reais para referência; a moeda no contas a pagar e receber tem que ser informada; o valor em reais é estimado e o efetivo só se sabe no fechamento do câmbio". A versão 2 incorporou as suas respostas às Q101-2, Q101-3 e Q101-4; a **versão 3** (22/10/2026) incorpora as respostas sobre o **adiantamento**, a **variação cambial no fim do mês** e a **renegociação na moeda de origem**; a **versão 4** (22/10/2026) incorpora a resposta Q105-3 (taxa digitada também nas formas sem contrato de câmbio). É um relatório e uma proposta: **nada foi alterado no dicionário**. Só entra depois das suas respostas e do seu "consolidar", com a lista de campos que você tiver visto.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Princípio que as suas respostas fixam:** **tudo que abate um título em moeda estrangeira é lançado na moeda do título**: a baixa, a renegociação, o adiantamento e a compensação. O real entra **no fechamento do câmbio**, pela taxa que quem paga digita. A estimativa em reais do título é só referência.
- **Variação cambial em duas etapas (Q101-4, respondida):** no **fim de cada mês**, o saldo dos títulos em moeda **não compensados** é reavaliado pela taxa de fechamento do mês, e a variação vai ao resultado. Na **quitação**, o ajuste final é a diferença entre a última taxa em que o saldo ficou contabilizado e a **taxa do fechamento do câmbio**, que é "o que saiu da empresa". Para isso proponho **uma entidade nova**, `Mov_Titulo_Reavaliacao` (13 campos).
- **Adiantamento em moeda:** o adiantamento (`Mov_Credito`, tipo `adiantamento_financeiro`) ganha moeda, taxa e o valor pago em reais, como a baixa. Ele é o **pagamento** que vai para o Y520 (documento 100); a aplicação dele contra o título **não é novo pagamento**.
- **Renegociação (Q101-7, respondida):** **sempre na moeda de origem**, sem mudar de moeda.
- **Total deste documento:** **1 entidade nova e 22 campos**: 4 em `Mov_Titulo`, 2 em `Mov_Titulo_Baixa`, 3 em `Mov_Credito` e 13 na entidade nova.
- **O Y520** depende destes campos só para títulos e adiantamentos em moeda estrangeira.
- **Perguntas:** 7 abertas (seção 9).

## 2. Suas respostas e como as li

| Pergunta | Sua resposta | Como leio | Efeito |
|------------------|---------------------------|---------------------------|---------------------------|
| **Q101-2** | "A baixa do título é feita na moeda do título, e nesta baixa você tem o câmbio para converter para real" | A baixa **não escolhe moeda**: é a do título. Quem baixa digita o valor **na moeda do título** e a **taxa**; o real sai da conta | `Taxa_Cambio` e `Valor_Pago_Reais` na baixa (seção 4.2) |
| **Q101-3** | "As renegociações têm que ser em moeda. Não posso converter uma renegociação com uma empresa do exterior em reais" | A reprogramação, o título novo e os valores reprogramados ficam na **moeda do título** | Só mudam as descrições (seção 4.3) |
| **Q101-7** | "A renegociação sempre em moeda de origem" | O título novo **nasce na mesma moeda**; não há mudança de moeda na renegociação | Resposta fechada; a taxa estimada do título novo é a do dia da renegociação |
| **Q101-4** | "A variação cambial tem que ser feita no final do mês para títulos não compensados, e só vai ser ajustada finalmente na quitação com o fechamento de câmbio, que é o pagamento efetivo e o que saiu da empresa" | **Reavaliação mensal adotada** para título em moeda **com saldo em aberto** no fim do mês; **ajuste final** na quitação pelo câmbio efetivo | Entidade `Mov_Titulo_Reavaliacao` (seção 4.5) e regras 4 a 6 |
| Adiantamento (resposta ao documento 100) | "O adiantamento entra como pagamento e tem que ir para o Bloco Y; quando for compensado, ele reduz o valor pago" | No Y520, o adiantamento conta **na data em que o dinheiro saiu**; quando ele é aplicado contra o título, o título **só leva ao Y520 o que sobrou a pagar em dinheiro** | `Mov_Credito` em moeda (seção 4.4); documento 100, seção 7, regra 14 |

## 3. O que o dicionário já tem e o que falta

| Peça | O que existe | Lacuna |
|-----------------------------|-----------------------------------|-----------------------------------|
| Moeda | `Cad_Moeda` (ISO 4217, casas decimais), `Cad_Empresa.ID_Moeda_Funcional` | Nenhuma |
| Taxa por data | `Cad_Serie_Cotacao` (tipo taxa de câmbio, par de moedas) e `Mov_Serie_Cotacao_Valor` (histórico por data), revisão 35 | Nenhuma |
| Lançamento contábil multimoeda | `Mov_Lancamento`: `ID_Moeda_Origem`, `Valor_Moeda_Origem` e `Valor_Moeda_Funcional` (snapshot) | Nenhuma |
| Variação cambial | Contabilidade, seção 15: `Mov_Lote_Lancamento` com `Origem_Tipo` = `variacao_cambial`, disparada **só na liquidação**, pela diferença entre o valor convertido na origem e na liquidação | Falta o **título** com moeda; falta a **reavaliação do mês**; a taxa de comparação na liquidação passa a ser a **última contabilizada** |
| Critério fiscal das variações | `Cad_Perfil_Empresa.Criterio_Variacao_Monetaria` {caixa, competencia, caixa_oscilacao_cambial} (revisão 19, MIT) | Nenhuma |
| Título | `Mov_Titulo.Valor_Titulo` (um número, sem moeda); saldo em reais | Moeda, valor na moeda e taxa estimada |
| Baixa | `Mov_Titulo_Baixa`: `Valor_Baixado`, `Valor_Desconto`, `Valor_Juros_Multa` em reais | Taxa do câmbio e total pago em reais |
| Adiantamento | `Mov_Credito`: `Origem_Tipo` = `adiantamento_financeiro`, `Data_Credito`, `Valor_Credito`, `ID_Conta_Contabil` (banco); a aplicação é `Mov_Credito_Aplicacao.Valor_Aplicado` | Moeda, taxa e valor pago em reais |
| Reprogramação, aplicação de crédito, encontro de contas | `Valor_Reprogramado`, `Valor_Aplicado` e `Valor_Encontro`, em reais | Só a descrição: passam a ser na moeda do título |
| Pedido, parcela e empréstimo | Nenhum tem moeda | Não proponho mexer agora (Q101-5) |

## 4. Proposta de campos

### 4.1 `Mov_Titulo` (4 campos novos)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|------------------|-----------------------------|-----------------------------------------------------|
| **ID_Moeda_Titulo** | *referência (Cad_Moeda, opcional)* | A moeda em que o título deve ser pago ou recebido. **Vazio = moeda funcional da empresa**, como todos os títulos de hoje, que não mudam. Informada por quem lança o título. |
| **Valor_Titulo_Moeda** | *número, opcional* | Quanto se deve **na moeda do título**. Obrigatório quando a moeda difere da funcional. É o valor **real** do título nesse caso. |
| **Taxa_Estimada** | *número, opcional* | A taxa usada para estimar o valor em reais e para contabilizar o título no nascimento. Obrigatória quando a moeda difere da funcional. Sugerida da série de cotações na `Data_Taxa_Estimada` e **editável**. |
| **Data_Taxa_Estimada** | *data, opcional* | O dia da taxa estimada (por padrão a `Data_Emissao`; Q101-1). Na renegociação, o dia da renegociação. |

**Alteração de descrição, sem campo novo:** `Valor_Titulo` continua em **reais**. Nos títulos em moeda estrangeira passa a ser o **valor estimado**: `Valor_Titulo_Moeda` × `Taxa_Estimada`, arredondado pelas casas da moeda funcional. É a "coluna em reais para referência" que você pediu.

### 4.2 `Mov_Titulo_Baixa` (2 campos novos)

*A baixa de título em moeda estrangeira é lançada **na moeda do título**: `Valor_Baixado`, `Valor_Desconto` e `Valor_Juros_Multa` passam a ser, nesse caso, **na moeda do título** (nos títulos em reais, nada muda).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|-------------------|-------------------|--------------------------------------------------------------|
| **Taxa_Cambio** | *número, opcional* | A taxa do **fechamento do câmbio**, **digitada** por quem paga ou recebe (Q100-17). **Sem contrato de câmbio** (cartão, depósito em conta no exterior, recursos mantidos no exterior, moeda), vale **a taxa que o operador do financeiro digita do pagamento** (Q105-3, 22/10/2026). Obrigatória quando o título é em moeda estrangeira; vazia nos demais. A série de cotações só serve de sugestão na tela. |
| **Valor_Pago_Reais** | *número, opcional* | O total pago ou recebido **em reais**: (`Valor_Baixado` − `Valor_Desconto` + `Valor_Juros_Multa`) × `Taxa_Cambio`, arredondado pelas casas da moeda funcional. Calculado pelo ERP e guardado como snapshot (como `Mov_Lancamento.Valor_Moeda_Funcional`). É **o que saiu da empresa**: o valor da conciliação bancária, da variação cambial final e do Y520 (antes das retenções). |

**A moeda da baixa é a do título**; não há campo de moeda na baixa. O lançamento contábil guarda a moeda e o valor de origem em `Mov_Lancamento`.

### 4.3 Sem campo novo, só nova descrição

| Entidade e campo | Nova descrição |
|-------------------------------------------|---------------------------------------------------------|
| `Mov_Titulo_Reprogramacao_Item.Valor_Reprogramado` | Na moeda do título de origem. O título novo nasce com a **mesma moeda**, `Valor_Titulo_Moeda` igual a este valor, e `Valor_Titulo` em reais é a estimativa pela `Taxa_Estimada` do dia da renegociação |
| `Mov_Credito_Aplicacao.Valor_Aplicado` | Na moeda do crédito, que tem de ser a do título (Q101-3b) |
| `Mov_Titulo_Encontro_Contas.Valor_Encontro` | Na moeda do título (Q101-3b) |
| `Mov_Titulo.Valor_Titulo` | Valor estimado em reais nos títulos em moeda estrangeira (seção 4.1) |

### 4.4 `Mov_Credito` (3 campos novos): o adiantamento em moeda

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|-----------------|-----------------------------|------------------------------------------------------|
| **ID_Moeda_Credito** | *referência (Cad_Moeda, opcional)* | A moeda do adiantamento. Vazio = moeda funcional. Em adiantamento em moeda, `Valor_Credito` passa a ser **na moeda do crédito**. |
| **Taxa_Cambio** | *número, opcional* | A taxa do fechamento do câmbio do adiantamento, **digitada** (sem contrato de câmbio, a que o operador do financeiro digita do pagamento, Q105-3). Obrigatória quando a moeda difere da funcional e `Origem_Tipo` = `adiantamento_financeiro`. |
| **Valor_Pago_Reais** | *número, opcional* | O que saiu (ou entrou) em reais: `Valor_Credito` × `Taxa_Cambio`. Snapshot, como na baixa. É o valor do Y520 do adiantamento (documento 100). |

### 4.5 `Mov_Titulo_Reavaliacao` (nova): a variação cambial do fim do mês

*Uma linha por título em moeda estrangeira e por mês fechado, enquanto o título tem saldo em aberto. Sem vigência (é um fato). O estorno segue o estorno de lote que já existe (revisão 47).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|-----------------|---------------------------------------|--------------------------------------------|
| **ID_Titulo_Reavaliacao** | *identificador* | --- |
| **ID_Titulo** | *referência (Mov_Titulo)* | O título reavaliado. Só título em moeda estrangeira, com saldo em aberto no fim do mês. |
| **ID_Periodo_Fechamento** | *referência (Cad_Periodo_Fechamento, ID_Bloco = contabilidade)* | O mês. Título e período são únicos (uma reavaliação por título por mês). |
| **Data_Reavaliacao** | *data* | O último dia do período. |
| **Saldo_Moeda** | *número* | O saldo em aberto **na moeda do título** na data (valor do título menos baixas, créditos, encontros, mais reprogramações). |
| **Taxa_Fechamento** | *número* | A taxa de fechamento do mês, lida da série de cotações na `Data_Reavaliacao` (Q101-9). |
| **Valor_Reais_Anterior** | *número* | O saldo em reais **antes**: `Saldo_Moeda` × a taxa em que estava contabilizado (a `Taxa_Estimada` ou a da reavaliação anterior). |
| **Valor_Reais_Novo** | *número* | O saldo em reais **depois**: `Saldo_Moeda` × `Taxa_Fechamento`. |
| **Variacao_Reais** | *número* | `Valor_Reais_Novo` − `Valor_Reais_Anterior`, com sinal: em título a pagar, positivo é **perda**; em título a receber, positivo é **ganho**. |
| **ID_Lote** | *referência (Mov_Lote_Lancamento)* | O lançamento contábil da variação, com `Origem_Tipo` = `variacao_cambial` (seção 15 da Contabilidade). |
| **Status** | *enumeração {efetivada, estornada}* | `estornada` quando o período é reaberto e o lote estornado. |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem executou a reavaliação do mês. |
| **Data_Hora** | *data/hora* | Quando. |

## 5. Regras propostas

- **1. Saldo na moeda do título.** O saldo continua a fórmula de hoje (valor do título menos baixas, créditos aplicados e encontros, mais reprogramações), mas **na moeda do título**. Continua **derivado, nunca armazenado**.
- **2. Quitado.** O título em moeda está quitado quando o saldo na moeda chega a zero. O valor em reais pago **não decide** a quitação.
- **3. Valor em aberto em reais (estimado).** Saldo na moeda × taxa do dia da série (ou a última). **Sempre estimativa**, marcada assim nos relatórios, no fluxo de caixa projetado e na carteira. Nunca gravada.
- **4. Reavaliação do fim do mês (variação cambial não realizada).** No fechamento do mês, para cada título em moeda **com saldo em aberto** ("não compensado"), o ERP grava a `Mov_Titulo_Reavaliacao` e gera o lote de `variacao_cambial`. A taxa de partida é a última contabilizada (a `Taxa_Estimada` ou a taxa da reavaliação anterior); **o saldo fica contabilizado na taxa de fechamento**. Título sem saldo (quitado ou todo compensado) **não é reavaliado**.
- **5. Ajuste final na quitação (variação realizada).** Na baixa, o valor contabilizado da parte quitada é `Valor_Baixado` (na moeda) × a **última taxa contabilizada**; o valor efetivo é `Valor_Pago_Reais`, **o que saiu da empresa** (com desconto e juros convertidos). A diferença é a variação cambial **ainda não reconhecida**, em `Mov_Lote_Lancamento` com `Origem_Tipo` = `variacao_cambial`. Assim a soma das reavaliações e do ajuste final é a variação total, **sem contar duas vezes**. Muda a seção 15 da Contabilidade só na **taxa de comparação** (a última contabilizada, no lugar da de emissão).
- **6. Quitação por adiantamento ou outra compensação.** O valor efetivo é o do que **saiu da empresa**: no adiantamento, o `Valor_Pago_Reais` do `Mov_Credito`, na taxa em que o dinheiro foi enviado, proporcional ao `Valor_Aplicado`. A diferença para a última taxa contabilizada do título é a variação realizada na aplicação. O **adiantamento em si não é reavaliado** (é pagamento antecipado de bens ou serviços, que o CPC 02 trata como item não monetário; **a confirmar com o contador**, Q101-10).
- **7. Reprogramação, crédito aplicado e encontro de contas.** Seguem o princípio: **valores na moeda do título**. A reprogramação cria o título novo **na mesma moeda**, com `Taxa_Estimada` do dia. O crédito e o encontro só se aplicam entre itens **da mesma moeda**; entre moedas diferentes, o ERP **bloqueia com aviso** (Q101-3b).
- **8. Estorno de baixa.** Devolve ao saldo o valor na moeda e **estorna a variação cambial** do lote (o estorno de lote já existe, revisão 47).
- **9. Títulos que já existem.** Ficam sem moeda (moeda funcional). Nenhuma carga.
- **10. Y520.** O valor do Y520 (documento 100) é o `Valor_Pago_Reais`, da baixa ou do adiantamento, menos as retenções (que são em reais). Em título em reais, a fórmula é a mesma sem conversão.

## 6. Exemplo: um título em dólar, do início ao fim

Título de US\$ 10.000, lançado com taxa estimada 5,00 (R\$ 50.000, contabilizado a 5,00). Houve um **adiantamento** de US\$ 3.000 pago antes, a 4,90 (saíram R\$ 14.700).

| Momento | O que acontece | Variação cambial |
|------------------|-----------------------------------------|-----------------------------------------|
| Adiantamento | Saem R\$ 14.700 (US\$ 3.000 × 4,90). **Vai para o Y520**. Não é reavaliado | Nenhuma |
| Fim do mês 1 | Saldo em aberto US\$ 10.000 (o adiantamento ainda não foi aplicado). Taxa de fechamento 5,20: R\$ 50.000 → R\$ 52.000 | **Não realizada**: perda de R\$ 2.000 |
| Aplicação do adiantamento | US\$ 3.000 do título compensados. Efetivo = R\$ 14.700. Contabilizado = US\$ 3.000 × 5,20 = R\$ 15.600. Saldo US\$ 7.000 | **Realizada**: ganho de R\$ 900 (a dívida de R\$ 15.600 foi quitada com R\$ 14.700) |
| Fim do mês 2 | Saldo US\$ 7.000, de 5,20 para 5,30: R\$ 36.400 → R\$ 37.100 | **Não realizada**: perda de R\$ 700 |
| Baixa do restante | Câmbio fechado a 5,25: saem R\$ 36.750 (US\$ 7.000 × 5,25). **Vai para o Y520** só este valor | **Realizada**: ganho de R\$ 350 (37.100 contabilizado contra 36.750 efetivo) |

Resultado total: o título custou R\$ 14.700 + R\$ 36.750 = **R\$ 51.450**, contra os R\$ 50.000 estimados. A soma das variações no resultado: perda de R\$ 2.000 + ganho de R\$ 900 + perda de R\$ 700 + ganho de R\$ 350 = perda de **R\$ 1.450**, igual à diferença. O Y520 recebe **R\$ 14.700 + R\$ 36.750** e nunca o valor do título em reais.

*Os números são ilustrativos, para conferir a mecânica.*

**Quanto ao imposto.** O regime de reconhecimento das variações cambiais para IRPJ, CSLL, PIS e Cofins é **caixa** (tributa na liquidação) ou **competência** (tributa no período). Pela [IN RFB 1.079/2010](https://www.normaslegais.com.br/legislacao/in_rfb_1079_2010.htm), a regra geral é o regime de caixa, a opção pela competência é da empresa, só em janeiro (ou no início das atividades), vale o ano todo para os quatro tributos, e a troca de competência para caixa no meio do ano só é admitida com oscilação do dólar acima de 10% no mês. O dicionário **já tem** esse critério no perfil da empresa (`Criterio_Variacao_Monetaria`). A reavaliação mensal é contábil; **no regime de caixa**, a parte não realizada precisa ser neutralizada na apuração do imposto (adição e exclusão, e o controle na parte B do e-Lalur). **Não verifiquei** se o desenho do lucro real (documento 93) já cobre isso; é assunto do contador.

## 7. O que isto toca em outros módulos

| Módulo | O que muda |
|------------------------------------|----------------------------------------------------------------|
| Contas a pagar e receber | Os campos do título, da baixa e do adiantamento; saldo, "vencido" e "quitado" leem a moeda; relatórios mostram a moeda e a estimativa em reais |
| Contabilidade | `variacao_cambial` (seção 15) passa a ter a **reavaliação do mês** e a taxa de comparação na liquidação; entidade `Mov_Titulo_Reavaliacao`; fechamento do mês passa a executar a reavaliação |
| Tesouraria | O fluxo de caixa projetado usa o **valor estimado em reais**, marcado como estimativa; a conciliação bancária compara `Valor_Pago_Reais` com o extrato |
| Pedidos, empréstimos, notas fiscais | **Nada muda agora.** O usuário informa a moeda ao lançar o título (Q101-5) |
| ECF (Y520) | Documento 100: usa `Valor_Pago_Reais` da baixa e do adiantamento |
| Lucro real (e-Lalur) | Possível ajuste da variação não realizada no regime de caixa; **não verificado** |

## 8. O que não proponho (para não decidir por você)

- **Moeda no pedido, na parcela, no empréstimo e na nota.** Ficam em reais; o título em moeda nasce de lançamento do usuário.
- **Reavaliação do adiantamento**: não proponho (ver regra 6, a confirmar).
- **Reavaliação do empréstimo em moeda** e demais obrigações: fora deste documento.
- **Contrato de câmbio** como cadastro (corretora, número). Só o campo de referência do documento 100.
- **Hedge, juros em moeda e títulos em duas moedas.** Fora deste documento.
- **O ajuste fiscal da variação não realizada** (documento 93): assunto do contador.

## 9. Perguntas

**Ainda abertas (7)**

| Nº | Pergunta | Minha recomendação |
|-------|----------------------------------------------|----------------------------------------------|
| **Q101-1** | Os 4 campos no título (moeda, valor na moeda, taxa estimada, data da taxa) e a nova descrição do `Valor_Titulo` (valor estimado em reais nos títulos em moeda)? A taxa estimada vem **da série** na data da emissão, editável? | Sim; data da emissão por padrão |
| **Q101-3b** | **Crédito aplicado e encontro de contas** em moeda do título, e só entre itens **da mesma moeda**? (O adiantamento em moeda tem 3 campos novos, seção 4.4.) | Sim, pelo mesmo princípio da renegociação |
| **Q101-5** | A moeda do título é informada **por quem lança**, em qualquer origem (avulso, nota fiscal, empréstimo), **sem** mexer em pedido, parcela, empréstimo e nota? | Sim |
| **Q101-6** | O "valor em aberto" do título em moeda aparece nos relatórios e no fluxo de caixa **em reais estimados, marcado como estimativa**, com a moeda ao lado? | Sim |
| **Q101-8** | Confirma a leitura da baixa: quem baixa digita **na moeda do título** o valor baixado, o desconto e os juros, e digita a **taxa**; o ERP calcula o total pago em reais (`Valor_Pago_Reais`); `Valor_Baixado`, `Valor_Desconto` e `Valor_Juros_Multa` passam a ser **na moeda do título** quando o título é em moeda? | Sim; toda leitura em reais desses campos passa a usar `Valor_Pago_Reais` |
| **Q101-9** | Qual **taxa de fechamento do mês** a reavaliação usa (por exemplo, a PTAX de venda do último dia útil) e de **qual série** de `Cad_Serie_Cotacao`? | **Pergunta ao contador**; a série é parâmetro por moeda |
| **Q101-10** | O **adiantamento em moeda não é reavaliado** (item não monetário) e a variação só aparece quando ele é aplicado contra o título? | Sim, **a confirmar com o contador** (CPC 02) |

**Respondidas por você (22/10/2026):** Q101-2 (a baixa é na moeda do título), Q101-3 (as renegociações são em moeda), Q101-4 (a reavaliação é feita no fim do mês para os títulos não compensados, com ajuste final na quitação pelo câmbio efetivo) e Q101-7 (a renegociação é sempre na moeda de origem). Sobre o adiantamento: entra como pagamento no Y520 e, quando compensado, o título só leva o que sobrou a pagar.

## 10. Contagem

| Item | Entidades | Campos |
|-------------------------------------------------------------------------|---------------|-----------|
| `Mov_Titulo`: moeda, valor na moeda, taxa estimada e data da taxa | 0 | 4 |
| `Mov_Titulo_Baixa`: taxa do câmbio e total pago em reais | 0 | 2 |
| `Mov_Credito`: moeda, taxa do câmbio e total pago em reais | 0 | 3 |
| `Mov_Titulo_Reavaliacao` | 1 | 13 |
| **Total** | **1** | **22** |

O documento 100 passa a ter **3 entidades e 51 campos** na proposta mínima (a classificação ganha o campo do adiantamento). Somados os dois: **4 entidades e 73 campos** (5 e 81 com os opcionais do documento 100). Sobre a revisão 20 (915 entidades e 9.878 campos): **919 entidades e 9.951 campos** (920 e 9.959 com os opcionais). Mudam, só no texto, as descrições dos campos da seção 4.3, de `Valor_Baixado`, `Valor_Desconto`, `Valor_Juros_Multa`, `Valor_Credito` e do saldo em aberto.

## 11. Limites deste documento

- Li a IN RFB 1.079/2010 por resumo da página, não o texto integral, e **não** li o CPC 02. A classificação do adiantamento como item não monetário é o que conheço da norma; **a decisão é do contador**.
- Não verifiquei se o desenho do lucro real (documento 93) já neutraliza a variação cambial não realizada no regime de caixa.
- Não verifiquei todos os relatórios que leem `Valor_Titulo`, `Valor_Baixado`, `Valor_Credito` ou o saldo em reais (carteira, aging, fluxo de caixa, DRE gerencial). A mudança de descrição dos campos **obriga** essas leituras a usar o valor em reais nos itens em moeda; a consolidação precisaria varrer todas.
- O exemplo da seção 6 é aritmético e ilustrativo; confira a contabilização das contas (fornecedores em moeda, variação ativa e passiva) com o contador.
- Nada foi alterado no dicionário. A revisão 21 só nasce depois do "consolidar".

# Origem: documento 103

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Dados do Exterior na Entrada do Título (Royalties e Demais Operações com Não Residente) — Documento 103 (versão 9)

> **Q103-6 respondida em 27/10/2026 (D-N374, documento 127): sim, o contador indica a natureza no cadastro de cálculo do royalty e ela fica na origem; a posição do campo é a Q127-5.**
>
> **Consolidado na revisão 21 (23/10/2026, documento 108).** As contagens abaixo são as de quando o documento foi escrito.

*Proposta de desenho, em resposta à sua mensagem de 22/10/2026 sobre royalties: o valor a pagar entra no contas a pagar ou a receber, e por isso **na hora da entrada** o usuário já tem de preencher as informações necessárias. Hoje (documentos 100 e 102) a classificação do Y520 nasce **na baixa**. Este documento move o essencial para a **entrada do título**. **Não altera o dicionário** (revisão 20: 915 entidades, 9.878 campos); as versões 2 e 3 (22/10/2026) incorporam as suas respostas **Q103-1 (sim)**, **Q103-2 (obrigatório)** e **Q103-3 (royalty sem nota entra como avulso; com nota entra pela nota)**, **Q103-5 (a faixa não fica presa ao dólar)**, **Q103-7 (os 3 campos entram)**, **Q103-8 (a forma é obrigatória na baixa, confirmada no momento do pagamento)**, **Q103-2a e Q103-9 ("sim para moeda estrangeira")**; a Q103-4 foi lida como respondida (previsão na entrada, forma definitiva na baixa) e você lembrou que a **data de vencimento é sempre obrigatória**. **Em 22/10/2026 você tirou a faixa de US\$ 50.000**, com o princípio de que **na baixa vale sempre o contrato de câmbio** (o valor efetivo que cai na conta); a regra 3 foi retirada e as perguntas Q103-5 e Q103-5a ficaram sem efeito. O resto segue como proposta.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Como li o que você disse:** o royalty (e qualquer outro pagamento ou recebimento com não residente) é lançado como **título** no contas a pagar ou a receber, **com o valor** (pelo documento 101, na **moeda do título**), e no mesmo momento o usuário informa o que o Y520 vai precisar. A baixa **herda** essas informações, em vez de o financeiro classificar tudo só na hora de pagar. Se eu li errado qual é "esse valor", a Q103-1 corrige.
- **O que muda no desenho:** a **natureza da operação** passa a ser informada **na entrada** do título (com a sugestão do documento 102 já aparecendo ali). A **forma de pagamento** (câmbio, cartão, depósito no exterior e assim por diante) continua sendo definida **na baixa**, porque só se sabe como se paga na hora de pagar; ela pode ser indicada antes, como previsão.
- **O que isso custa:** **3 campos opcionais em `Mov_Titulo`**, nenhuma entidade nova (seção 4).
- **Decidido por você (Q103-2):** a natureza é **obrigatória** na entrada do título de não residente. Isso troca a regra 10 do documento 100 ("nada bloqueia"): **sem natureza o título não é salvo**. Li "obrigatório" como valendo para **qualquer origem** de título, não só o lançamento manual; se for só o manual, a Q103-2a corrige.
- **A forma de pagamento (Q103-8):** é **obrigatória na baixa** e **confirmada no momento do pagamento**. Sem ela a baixa de título de não residente não é confirmada. Só o **restante** (referência, observação) segue sem bloquear.

## 2. O que o dicionário tem hoje sobre royalty

- Existe `Origem_Tipo = royalty_venda` em `Mov_Titulo`: o royalty **de venda**, que nasce de um item de pedido de venda (`ID_Item` de `Mov_Pedido_Venda_Item`), com valor lançado manualmente. É o royalty pago a um beneficiário por causa de uma venda.
- **Não há** origem própria para royalty de **licença de marca, patente, tecnologia ou programa** pago ou recebido do exterior, e **você decidiu que não precisa** (Q103-3): o royalty **normalmente não tem nota** e entra como **`avulso`**; nos **casos especiais em que há nota**, entra pelo contas a pagar da **nota** (`nota_fiscal_entrada`, ou `nota_fiscal_saida` no recebimento). `royalty_venda` continua só para o royalty de venda ligado a pedido.
- A tabela de naturezas da ECF tem os códigos próprios desse tipo de royalty (marcas e franquias `46112`, patentes e tecnologia `46129` e `46136`, direitos autorais e programas `47551` a `47582`), todos no grupo "Acima de US\$ 50.000,00 - Serviços diversos e outros". Os códigos resumidos de serviço (`46978`, `46992`) existem para o contrato de câmbio de valor menor; **quem decide é o contrato**, na escolha do financeiro. O contador confirma **qual código** vale para cada tipo de royalty (Q103-6).

## 3. Como fica o fluxo

| Momento | Hoje (documentos 100 e 102) | Proposto neste documento |
|----------------------|----------------------------------|----------------------------------|
| **Entrada do título** | Só moeda e valor (documento 101) | Moeda, valor, **natureza** (com sugestão do mapa) e, se quiser, **forma prevista** e **referência** (contrato ou fatura do exterior) |
| **Sugestão do mapa** | Aparece na baixa | Aparece **na entrada**; na baixa o financeiro **confirma ou troca** pelo que o contrato de câmbio classificou |
| **Baixa** | Nasce a classificação com tudo a preencher | Nasce a classificação (`Mov_Ecf_Operacao_Exterior`) **já preenchida** com os dados do título; a **forma é obrigatória e confirmada no momento do pagamento**; o financeiro pode trocar o resto |
| **Contador** | Corrige quando necessário (Q100-7) | Igual; vê também o que foi informado na entrada |
| **Adiantamento** | Classificado na data do crédito (documento 100, regra 14) | Não passa por título, então **natureza e forma são obrigatórias no próprio lançamento do crédito** (Q103-9) |

## 4. Campos propostos (3, opcionais, em `Mov_Titulo`)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial), opcional* | A natureza da operação, informada na entrada. **Obrigatória** (Q103-2) quando o participante é **não residente**. Tem de estar vigente na data da entrada; na baixa vale a vigente na data final da ECF. |
| **Forma_Pagamento_Exterior_Prevista** | *enumeração {as 6 formas do Y520}, opcional* | A forma que se espera usar. Serve só de ponto de partida para a baixa; a forma real fica na classificação da baixa. |
| **Referencia_Operacao** | *código (40), opcional* | Número do contrato, da fatura ou do documento do exterior. Copiado para a classificação da baixa (`Referencia_Operacao`). Não vai para a ECF. |

Contagem: **0 entidades, 3 campos**. O tipo (`recebido` ou `pago`) sai do `Tipo` do título e o país sai do cadastro do participante (Siscomex, 3 posições), então **não precisam de campo**.

## 5. Regras propostas

- **Regra 1. Quando se aplica (Q103-10).** Só quando o participante do título é **não residente** (`Condicao_Residencia`), **empresa ou pessoa**, e em **qualquer moeda, inclusive pagamento em reais**: o pagamento em reais a não residente também tem de ser classificado. Título de residente não mostra nem exige nada disso.
- **Regra 2. Sugestão na entrada.** Ao escolher o participante e, no caso de nota, os itens, o ERP aplica a regra 2 do documento 102 (histórico do participante primeiro, depois o mapa) e **preenche a natureza sugerida**. A pessoa confirma ou troca. Nunca grava sozinho. **Título avulso** (o caso normal do royalty, Q103-3) **não tem CFOP nem NBS**; a sugestão vem então só do **histórico do mesmo participante** ou de uma linha do mapa com `Origem_Tipo_Titulo = avulso` e o tipo. Para o **primeiro** royalty de cada participante, a pessoa escolhe a natureza na lista; as seguintes já vêm sugeridas.
- **Regra 3. Sem faixa de valor (decisão de 22/10/2026).** O ERP **não calcula faixa** de US\$ 50.000 nem converte moeda para sugerir a natureza. Na entrada vale a sugestão do mapa (código detalhado); **na baixa vale o contrato de câmbio**, e o financeiro confirma ou troca a natureza pelo que o banco classificou, resumido ou detalhado (documento 102, regra 4).
- **Regra 4. Herança na baixa.** A classificação da baixa nasce com `ID_Natureza_Operacao_Cambial` e `Referencia_Operacao` do título e a forma prevista como sugestão da forma. Trocar na baixa **não altera** o título; a classificação guarda o que valeu para o Y520.
- **Regra 5. Parcelas.** Título parcelado (royalty mensal, por exemplo): cada parcela é um título e **herda** a natureza do primeiro; a pessoa preenche uma vez. Cada baixa tem o seu contrato de câmbio e confirma ou troca a natureza.
- **Regra 6. Edição depois de baixado.** Mudar a natureza do título **depois** de haver baixa **não** muda as classificações já criadas; só o contador corrige a classificação, com motivo (documento 100, regra de correção).
- **Regra 7. Valor líquido.** O que vai para o Y520 continua sendo o **líquido pago** à empresa do exterior, depois do imposto retido na remessa (você decidiu em 22/10/2026). O título entra pelo valor contratado; as retenções continuam sendo registradas **na baixa** (`Mov_Titulo_Retencao`), como hoje.
- **Regra 8. Título automático (Q103-2 e Q103-2a).** Título que nasce de nota, pedido, comissão ou empréstimo com participante não residente **também exige a natureza**. Como o título não tem tela própria nesses casos, a **tela de origem** (a nota, o pedido, o empréstimo) pede a natureza antes de gerar o título, já com a sugestão preenchida; a pessoa só confirma. Sem natureza, a origem não gera o título. Você respondeu "sim para moeda estrangeira" (Q103-2a): vale para **qualquer origem**; **quando** a regra dispara foi decidido na Q103-10: participante não residente, em qualquer moeda.
- **Regra 9. Título que já existe.** Se o cadastro do participante **passa a não residente** depois de haver títulos em aberto dele, esses títulos **não são bloqueados**: entram numa lista de **pendências** até a natureza ser informada, e a baixa só é confirmada com ela.
- **Regra 10. Baixa e forma (Q103-8).** Com a natureza sempre presente, a classificação da baixa só falta a **forma**. A forma é **obrigatória**: o financeiro a **confirma na hora do pagamento** (partindo da forma prevista, se houver) e, sem ela, a baixa **não é confirmada**. As formas 4 e 5 respeitam o sentido (4 só no recebimento, 5 só no pagamento, documento 100). Confirmada a baixa, a classificação nasce **`classificada`**; o contador corrige depois, quando necessário.

## 6. Decisões afetadas

- **Documento 100 (versão 6, já ajustado):** a regra 1 (a classificação nasce na baixa) continua, mas **preenchida a partir do título**; a regra 4 (sugestão) passa a agir na entrada; a regra 10 deixa de dizer "nada bloqueia" para a natureza.
- **Documento 102 (versão 6, já ajustado):** a faixa de valor saiu; o mapa tem 10 campos e o parâmetro do limite foi retirado.
- **Documento 101, Q101-5:** a moeda já é informada por quem lança o título; agora a natureza também é.
- **Nenhum campo existente perde nada** e nenhum domínio muda. Nada na revisão 20 até você mandar "consolidar".

## 7. Não proponho

- Criar origem de título própria para royalty do exterior (`Origem_Tipo` novo): **não é preciso** (Q103-3).
- Pedir a forma de pagamento como **obrigatória** na entrada: ninguém sabe ainda como vai pagar.
- Criar contrato de royalty com cronograma e geração automática de títulos: é outro desenho (gestão de contratos) e você não pediu.
- Calcular o imposto retido do royalty (IRRF, CIDE, PIS e Cofins na importação, ISS): é do contador e já tem lugar na baixa.

## 8. Perguntas

**Respondidas por você (22/10/2026):** Q103-10 (a classificação é obrigatória para pagamento ou recebimento com **empresa ou pessoa não residente, inclusive em reais**), Q103-2a e Q103-9 ("sim para moeda estrangeira": a natureza obrigatória vale para qualquer origem do título e para o adiantamento; o gatilho exato ficou na Q103-10), Q103-8 (a forma de pagamento é obrigatória na baixa e confirmada no momento do pagamento; li também como resposta à Q103-4: a forma pode ser prevista na entrada, mas a que vale é a confirmada na baixa), Q103-1 (o título entra com moeda, valor na moeda e natureza, e a baixa herda), Q103-2 (natureza **obrigatória**) e Q103-3 (royalty sem nota entra como `avulso`; com nota, pela nota; sem origem nova), Q103-5 (a faixa é comparada na moeda do parâmetro, sem prender o título ao dólar) e Q103-7 (os 3 campos entram na próxima consolidação). Sobre a Q103-4, você disse que a **data de vencimento é sempre obrigatória** na entrada e na reprogramação; isso o dicionário já faz (`Data_Vencimento` de `Mov_Titulo`), e a pergunta da **forma prevista** segue aberta.

**Sem efeito (22/10/2026):** Q103-5 e Q103-5a, sobre faixa e conversão de moeda, porque você tirou a faixa. O documento 104 ficou como registro.

**Ainda abertas (1)**

| Nº | Pergunta | Minha recomendação |
|-----|----------------------------------------------------|----------------------------------|
| **Q103-6** | O contador indica qual **natureza** vale para royalties, resumido e detalhado, e quais para cada tipo (marca, patente, programa, direito autoral)? | Perguntar ao contador; entra no mapa do documento 102 |

## 9. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| `Mov_Titulo`: `ID_Natureza_Operacao_Cambial`, `Forma_Pagamento_Exterior_Prevista`, `Referencia_Operacao` | 0 | 3 |
| **Total do documento 103** | **0** | **3** |

Sobre a revisão 20 (915 entidades e 9.878 campos): os documentos 100, 101 e 102 com os opcionais somam **920 entidades e 9.962 campos**; com este documento, **920 e 9.965**. Se o `Codigo_Referencia` do documento 99 também for aprovado, some 1 campo.

## 10. Limites do que eu li

- **Não sei qual das suas frases se refere a "esse valor"**; li como "o valor na moeda do título" (documento 101). A Q103-1 confirma.
- Que o royalty do exterior sem nota entra como `avulso` é **decisão sua** (Q103-3). Não vi um fluxo de royalty do exterior nos documentos.
- Os códigos de natureza citados vêm do arquivo do programa da ECF (versão 9); **não validei** com o contador qual deles se aplica a cada tipo de royalty.

# Origem: documento 104

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Registro da Q103-5a: Conversão para a Moeda do Limite (Retirada) — Documento 104 (versão 3)

> **Registro, sem campo (documento 108, revisão 21).** As contagens abaixo são as de quando o documento foi escrito.

*Este documento nasceu para detalhar a Q103-5a (como converter um título em euro para a moeda do limite de US\$ 50.000: série direta ou por reais, compra ou venda, dia da operação ou dia anterior). **Em 22/10/2026 você tirou a faixa de US\$ 50.000** e fixou o princípio de que **na baixa vale sempre o contrato de câmbio**. A versão 3 fica só como **registro** do que foi pesquisado e do motivo da retirada. **Não altera o dicionário** (revisão 20: 915 entidades, 9.878 campos) e **não cria campo.***

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Princípio decidido por você:** na baixa vale **sempre o contrato de câmbio**, o **valor efetivo que cai na conta**, o que o banco cobra ou paga. As regras de cotação, paridade e de lado compra ou venda servem para **calcular o contrato de câmbio**, que é feito fora do ERP, e **não importam** no ERP.
- **Decisão:** **tirar a faixa de US\$ 50.000** da sugestão da natureza. Saem `Faixa_Valor` do mapa (documentos 100 e 102), o parâmetro do limite e o campo `ID_Moeda` em `Cad_Ecf_Parametro` (documento 102, seção 5A), os 2 campos `Paridade_Contrato` que este documento propunha na versão 2 e a regra 3 do documento 103.
- **Como fica a sugestão:** o ERP sugere pelo **histórico do participante** e pelo **mapa** (origem, tipo, CFOP, NBS), trazendo o código **detalhado**, que a norma aceita em qualquer valor. **O financeiro troca** pelo código **resumido** quando o contrato do banco assim classifica. **Qualquer natureza da lista é aceita** na baixa.
- **O que continua valendo, e já está no desenho:** `Taxa_Cambio` e `Valor_Pago_Reais` digitados **do contrato** (documento 101) e o Y520 com o **valor líquido que entrou na conta** (documento 100). Nada disso depende de série de cotação.
- **Custo no dicionário:** **0 campos** neste documento. A retirada **reduz** o total (seção 4).

## 2. O que foi pesquisado (registro)

- **Resolução BCB 277** (lida em resumo, na página do Legisweb): até US\$ 50.000 "ou equivalente" os códigos de finalidade são os do Anexo III; acima, os do Anexo IV. A **pedido do cliente**, e com a concordância da instituição, pode-se usar o Anexo IV mesmo **até** US\$ 50.000. Os artigos citados são os que a página trouxe e **podem ter mudado** com alterações posteriores (a busca trouxe também a Resolução BCB 337/2023, que **não li**).
- **Equivalente em dólares:** a norma pede "a informação sobre taxas de câmbio mais recentemente disponível para a data do evento". Isso é regra de **quem fecha o câmbio**, não do ERP.
- **Banco Central, dados abertos:** para o **euro**, o Banco Central publica a **paridade em dólares por unidade** e **deriva** a cotação em reais multiplicando pela cotação do dólar. Por isso a conversão por "série direta" e a "por reais" dão o mesmo número quando usam o mesmo boletim e o mesmo lado.
- **Fracionamento:** a norma proíbe fracionar operação de câmbio para usar a faixa menor. É controle do **banco** no fechamento; o ERP **não** o replica (a Q104-6, aviso de fracionamento, fica **sem efeito**).

## 3. Um ponto de linguagem

Na versão 1 eu usei compra e venda **do ponto de vista do banco** (o banco **vende** a moeda a quem paga no exterior, o banco **compra** de quem recebe). Na sua mensagem a mesma ideia aparece com os nomes **trocados**, provavelmente do ponto de vista da empresa. É um exemplo do que você apontou: **o rótulo confunde**, e por isso o ERP **não** guarda nem escolhe lado. Vale o **valor efetivo** do contrato.

## 4. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| Campos propostos na versão 2 (`Paridade_Contrato` em `Mov_Titulo_Baixa` e em `Mov_Credito`) | 0 | **retirados** |
| **Total do documento 104** | **0** | **0** |

**Efeito da retirada sobre os totais:** o mapa do documento 102 passa de 11 para **10 campos** (sai `Faixa_Valor`) e `Cad_Ecf_Parametro` **não ganha** o `ID_Moeda`. Os documentos 100 a 103, com os opcionais, somam **920 entidades e 9.965 campos** (eram 9.967). Se o `Codigo_Referencia` do documento 99 também for aprovado, some 1 campo. A revisão 20 segue intacta até a consolidação.

## 5. Perguntas

**Sem efeito (22/10/2026):** Q104-1 a Q104-8, porque a faixa saiu. Nenhuma pergunta aberta neste documento.

**Para o contador (opcional, fora do desenho):** a versão em vigor da Resolução BCB 277, caso você queira registrar a norma no dicionário como fundamento da natureza.

## 6. Limites do que eu li

- A **Resolução BCB 277** foi lida num resumo da página do Legisweb; os artigos podem ter mudado com alterações posteriores, e parte do texto não foi lida.
- A descrição dos dados abertos do Banco Central estava **cortada** em partes; usei só o que veio inteiro.
- Nenhuma conclusão foi validada pelo contador.

**Fontes:** [Resolução BCB 277 (Legisweb)](https://www.legisweb.com.br/legislacao/?id=440931) · [Taxas de câmbio, boletins diários (dados abertos do Banco Central)](https://dadosabertos.bcb.gov.br/dataset/taxas-de-cambio-todos-os-boletins-diarios)

# Origem: documento 105

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q100-9: Conta no Exterior e as Formas 4 e 5 do Y520 — Documento 105 (versão 2)

> **Registro, sem campo (documento 108, revisão 21); vale o documento 106.** As contagens abaixo são as de quando o documento foi escrito.

*Você pediu para detalhar a Q100-9 do documento 100: marcar a conta como "no exterior" para sugerir as formas 4 (depósito em conta no exterior) e 5 (recursos mantidos no exterior)? Ao reler o dicionário para responder, achei **dois problemas na minha própria proposta** (seção 3): o campo estava no lugar errado, e o cadastro de bancos não aceita banco estrangeiro. É uma proposta de desenho: **nada foi alterado no dicionário** (revisão 20: 915 entidades, 9.878 campos). Só entra depois das suas respostas e do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

## Atualização da versão 2 (22/10/2026): as suas respostas

- **Q105-1:** **sim**, há cliente com conta da empresa no exterior. Isso afasta a opção A (nada).
- **Q105-2 ("que indicador?"):** era o campo `Eh_Conta_Exterior` da opção B, uma marca na conta contábil. **Ele deixou de existir**: com o cadastro do banco estrangeiro (Q105-4), o ERP **deduz** que a conta é do exterior pelo país da instituição. A opção B fica **superada**.
- **Q105-3:** sem contrato de câmbio, **vale a taxa que o operador do financeiro digita do pagamento**. **Aplicado** nos documentos 100 (versão 13) e 101 (versão 4), sem campo novo.
- **Q105-4:** o cadastro de banco estrangeiro **entra agora** (opção C). Desenhado no **documento 106**, com as perguntas Q106-1 a Q106-5.
- **Contagem deste documento:** **0 campos** (o indicador saiu do documento 100 e não entrou em outro lugar). O texto abaixo, das seções 1 a 8, é o **registro do raciocínio da versão 1**; vale o documento 106.

## 1. Resumo

- **O que a Q100-9 decide:** só a **sugestão** da forma. A forma já é **obrigatória na baixa** e **confirmada no pagamento** (Q103-8), então o ERP nunca fica sem forma. O ganho de marcar a conta é o ERP **acertar sozinho** a forma 4 ou 5 quando o dinheiro entra ou sai por conta da empresa no exterior.
- **Problema 1 (lugar do campo):** o documento 100 propunha o campo em `Cad_Conta_Bancaria`. Mas a **baixa não aponta para a conta bancária**: aponta para a **conta contábil** (`Mov_Titulo_Baixa.ID_Conta_Contabil`, tipo Banco, Caixa ou Aplicação). Para achar a conta bancária a partir da baixa seria preciso o caminho inverso, e uma conta contábil pode nem ter conta bancária.
- **Problema 2 (banco estrangeiro):** `Cad_Conta_Bancaria` exige uma instituição de `Cad_Instituicao_Financeira`, cuja identidade é o **ISPB** (8 posições, "toda instituição participante do SPB tem"). **Banco estrangeiro não tem ISPB.** Agência (até 5) e conta (até 20) também são medidas brasileiras, e **não há IBAN nem SWIFT** em lugar nenhum do dicionário. Hoje a conta da empresa no exterior **não consegue ser cadastrada como conta bancária**.
- **Recomendação:** **opção B**, 1 campo opcional **na conta contábil** (`Eh_Conta_Exterior`), que **substitui** o campo proposto em `Cad_Conta_Bancaria` (o total do documento 100 não muda). Sem cadastro bancário completo do exterior por enquanto (opção C fica registrada como lacuna).
- **Pergunta que só você responde (Q105-1):** algum cliente da Mlegate tem ou terá conta no exterior? Se não, a opção A (nada) basta.

## 2. O que o manual pede (formas 4 e 5)

Pelo quadro do campo `FORMA` do Y520, que li no manual (leiaute 12, documento 88), a forma **4** é o **depósito em conta no exterior** e só vale para **recebido**; a forma **5** é **recursos mantidos no exterior** e só vale para **pago**. Nos dois casos o dinheiro **não passa pelo contrato de câmbio no Brasil**: o recebimento cai direto numa conta da empresa fora do país, ou o pagamento sai de recursos que a empresa já mantém lá.

**O que isso muda para o ERP:** a baixa de um título com participante não residente, quando o dinheiro entra ou sai por **uma conta da própria empresa no exterior**, é forma 4 (recebido) ou 5 (pago). Nas outras formas (câmbio, transferência em reais, cartão, moeda) a conta usada é brasileira.

## 3. O que o dicionário tem e o que eu errei

| Peça | O que o dicionário tem hoje | Efeito |
|-------------------------|-----------------------------------------|-----------------------------------|
| Conta usada na baixa | `Mov_Titulo_Baixa.ID_Conta_Contabil`: "de onde saiu (pagar) ou para onde entrou (receber) o valor", tipo **Banco, Caixa ou Aplicação** | A baixa conhece a **conta contábil**, não a conta bancária |
| Conta bancária | `Cad_Conta_Bancaria` estende a conta contábil com agência, número, banco, convênio e CNAB; liga **até três** contas contábeis (corrente, poupança, aplicação), todas opcionais | O vínculo vai da conta bancária **para** a contábil, e uma conta contábil pode existir **sem** conta bancária |
| Banco | `Cad_Instituicao_Financeira`: identidade = **ISPB (8)**; COMPE (3) opcional | **Não aceita banco estrangeiro** |
| Número da conta | `Agencia` (até 5), `Numero_Conta` (até 20) | Não comportam IBAN (até 34 posições, pelo padrão ISO 13616, que **não verifiquei** no dicionário nem em fonte nesta sessão: é o que eu conheço) |
| SWIFT / IBAN | Só aparecem como justificativa de campos em `Cad_Pais` e `Cad_Moeda` | **Não existem campos** |
| Dados bancários do participante | `Cad_Participante_Dados_Bancarios`: mesma estrutura (instituição, agência, conta, Pix) | O **fornecedor estrangeiro** também não tem onde guardar IBAN e SWIFT |
| Extrato, conciliação, remessa | Pensados para CNAB, API do banco e Open Finance, todos brasileiros | Uma conta no exterior não teria retorno automático; só extrato manual |

**O que eu errei no documento 100:** pus o indicador em `Cad_Conta_Bancaria` sem checar para onde a baixa aponta. Pelo desenho que está no dicionário, o lugar certo para o ERP **saber, na baixa**, que a conta é do exterior é a **conta contábil**.

**Achado fora do Y520:** a lacuna do banco estrangeiro também afeta o **pagamento** a fornecedor do exterior (o histórico de decisões lista "remessa internacional" entre as modalidades do contas a pagar e receber e da Tesouraria, mas os dados para ela, IBAN e SWIFT, não têm campo). Registro aqui para você decidir (Q105-4); não é do Y520.

## 4. Três opções

### Opção A: não marcar nada

- **Como funciona:** o financeiro escolhe a forma na baixa (obrigatória). A sugestão vem só do histórico do participante e do tipo, como já está na regra 4 do documento 100.
- **Conta no exterior:** se existir, é uma conta contábil de tipo Banco comum, sem cadastro bancário. A baixa funciona hoje.
- **Custo:** **0 campos.**
- **Perde:** o ERP não acerta a forma 4 ou 5 no primeiro lançamento com o participante; erra mais na primeira vez.

### Opção B (recomendada): marcar a conta contábil

- **Campo:** `Eh_Conta_Exterior` (booleano, opcional) em `Cad_Conta_Contabil`. Vazio vale "não". Substitui o campo proposto em `Cad_Conta_Bancaria`.
- **Como funciona:** na baixa, a conta escolhida já diz se é do exterior. Se for, o ERP sugere **forma 4** quando o título é a receber e **forma 5** quando é a pagar. Essa sugestão **vale mais** do que a do histórico do participante. O financeiro confirma no pagamento (Q103-8).
- **Avisos, sem bloquear:** forma 4 ou 5 escolhida com conta **não** marcada; conta marcada com forma 1, 2, 3 ou 6. O bloqueio que já existe (4 só em recebido, 5 só em pago, regra 6 do documento 100) continua.
- **Custo:** **1 campo.** Total do documento 100 com os opcionais não muda (o campo sai de `Cad_Conta_Bancaria` e entra em `Cad_Conta_Contabil`).
- **Limite:** não cadastra o banco estrangeiro; só marca a conta contábil.

### Opção C: cadastro completo da conta no exterior

- **O que seria:** `Cad_Conta_Bancaria` e `Cad_Instituicao_Financeira` passam a aceitar banco estrangeiro (ISPB deixa de ser obrigatório para estrangeiro, entram país, SWIFT, IBAN), e o mesmo para os dados bancários do participante.
- **Custo:** **mexe em campo existente** (`Codigo_Ispb` é identidade) e acrescenta campos novos; **não detalho a lista** até você dizer que há cliente que precisa, para não desenhar à toa.
- **Quando faz sentido:** cliente que tem **tesouraria** no exterior (extrato, conciliação, saldo) ou que faz **remessa internacional** pelo ERP.
- **Recomendação:** **não agora**; fica como lacuna registrada (Q105-4).

## 5. Um ponto que a conta no exterior revela: taxa sem contrato de câmbio

Pelo princípio que você fixou ("na baixa vale o contrato de câmbio, o valor efetivo"), o documento 101 diz que `Taxa_Cambio` é a taxa do **fechamento do câmbio**, digitada. Nas formas **4 e 5 não há contrato de câmbio** (o dinheiro não passa pelo câmbio no Brasil), e o mesmo vale para **cartão** (3) e **moeda** (6). Nesses casos o "valor efetivo" é o **que o extrato da conta no exterior ou a fatura do cartão mostra**.

**Proposta (Q105-3):** o mesmo campo `Taxa_Cambio` guarda a **taxa efetivamente usada**, digitada por quem paga ou recebe, vendo o extrato ou a fatura. O ERP **não calcula** nem lê série de cotações. Custo: **0 campos**, só a descrição de `Taxa_Cambio` no documento 101 e a seção 6.5 do documento 100 passam a dizer "do fechamento do câmbio **ou, sem câmbio, a efetiva**".

**O que não sei (para o contador, não para o desenho):** qual **valor em reais** o manual da ECF espera no Y520 para as formas 4 e 5 (o do dia da operação, o do extrato). Não encontrei essa regra no que li. Também **não vi** a forma 5 em nenhuma das duas listas da regra 7 do documento 100 (sem limite, e com limite de R\$ 120.000); é um ponto para conferir no manual e com o contador, junto da Q100-11.

## 6. Contagem

**Versão 2:** este documento fica com **0 campos**. A opção B (1 campo na conta contábil) foi **superada**, e o campo opcional do documento 100 em `Cad_Conta_Bancaria` **saiu**. O que entra no dicionário para a conta no exterior está no **documento 106** (6 campos, 7 com a moeda da conta).

## 7. Perguntas

**Respondidas (22/10/2026):** Q105-1 (sim, há cliente com conta no exterior), Q105-2 (sem efeito: o indicador não existe mais, o ERP deduz pelo país da instituição), Q105-3 (vale a taxa que o operador digita do pagamento) e Q105-4 (o cadastro de banco estrangeiro entra agora, documento 106). **Nenhuma pergunta aberta neste documento.**

## 8. Limites do que eu li

- Li o **dicionário** (Contas a Pagar e Receber, Tesouraria e Fase 0) e o **quadro do campo `FORMA`** do manual da ECF pelo documento 88. **Não reli o manual** nesta sessão e **não li** nenhuma norma sobre a declaração de capitais no exterior; não afirmo se a empresa com conta fora tem outras obrigações.
- O tamanho do **IBAN** é conhecimento geral, não verificado agora.
- Nada foi validado pelo contador.

# Origem: documento 106

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Banco e Conta no Exterior: País, SWIFT, IBAN e Moeda — Documento 106 (versão 2)

> **Consolidado na revisão 21 (23/10/2026, documento 108).** O `Codigo_Ispb` deixou de ser identidade e o banco perde a unicidade por ISPB (Q108-1, documento 38). **Q108-1 respondida em 27/10/2026** ("no caso de não ter o ISPB usar o BIC/SWIFT, só precisa ter um indicador"): proposta do campo `Tipo_Identificador` no documento 129. As contagens abaixo são as de quando o documento foi escrito.

*Nasce das suas respostas à Q105-1 (há cliente com conta da empresa no exterior: **sim**) e à Q105-4 (o cadastro de banco estrangeiro **entra agora**). Propõe como o dicionário passa a guardar o **banco e a conta no exterior**, para a conta da empresa e para o dado bancário do fornecedor, e como o ERP **descobre sozinho** que uma baixa saiu de, ou entrou em, conta no exterior (formas 4 e 5 do Y520). É uma proposta: **nada foi alterado no dicionário** (revisão 20: 915 entidades, 9.878 campos). Só entra depois das suas respostas e do seu "consolidar", com a lista de campos que você tiver visto.*

Mlegate · Alberto Beyeler · Outubro de 2026

## Atualização da versão 2 (22/10/2026): as suas respostas

- **Q106-1 a Q106-4: sim.** Ficam aprovados: identidade da instituição por ISPB (Brasil) ou SWIFT (exterior); instituição = banco ou agência no país da conta; IBAN e roteamento separados de agência e número, com agência e número opcionais e obrigatórios só no Brasil; e a moeda da conta.
- **Q106-5: "incluir".** A **remessa internacional** e o **banco intermediário** entram. Desenhados no **documento 107** (1 entidade e 21 campos), com as perguntas Q107-1 a Q107-6.
- **Contagem deste documento:** continua **6 campos, 7 com a moeda da conta**; agora **sem pergunta aberta**. O "Para o contador" da seção 8 segue valendo.

## 1. Resumo

- **Sobre a sua pergunta "que indicador?" (Q105-2):** era o campo `Eh_Conta_Exterior` que eu propunha na conta contábil, uma marca de "esta conta é do exterior". **Com o cadastro do banco estrangeiro, ele deixa de ser necessário**: o ERP deduz que a conta é do exterior pelo **país da instituição** (seção 5). Nada para o usuário marcar, e nada a mais para guardar.
- **O que entra:** **6 campos** em entidades que já existem (7 com a moeda da conta, opcional), **nenhuma entidade nova** e **3 campos existentes que passam a ser opcionais com regra** (`Codigo_Ispb`, `Agencia`, `Numero_Conta`), porque banco e conta estrangeiros não têm ISPB, agência de 5 posições nem número de 20.
- **Como o banco estrangeiro é identificado:** pelo **SWIFT (BIC)**, no lugar do ISPB, e pelo **país**.
- **Como a conta estrangeira é guardada:** pelo **IBAN** (quando o país usa) e por um **código de roteamento local** (quando não, como EUA, Canadá e Austrália), além da agência e do número que já existem.
- **Taxa sem contrato de câmbio (Q105-3, respondida):** vale a taxa que o operador do financeiro digita no pagamento. Já apliquei nos documentos 100 e 101 (seção 6).
- **Custo no dicionário:** com os opcionais, os documentos 100 a 103 e 106 somam **920 entidades e 9.971 campos** (seção 7; com o documento 107, 921 e 9.992).

## 2. As suas respostas e como as li

| Nº | Sua resposta | Como li |
|--------|----------------------------------------|-------------------------------------------|
| Q105-1 | Sim, algum cliente tem ou terá conta no exterior | O dicionário precisa cadastrar a conta no exterior, não só marcar uma conta contábil (opção B do documento 105) |
| Q105-2 | "Que indicador?" | Explicado na seção 1: o indicador some, porque o país da instituição já diz |
| Q105-3 | "Se não tem contrato de câmbio vale a taxa que o operador do financeiro colocar de pagamento" | A `Taxa_Cambio` digitada vale também sem câmbio; **aplicado** nos documentos 100 e 101 |
| Q105-4 | "Entra agora" | A opção C do documento 105 entra: país, SWIFT e IBAN, para a **conta da empresa** e para o **dado bancário do fornecedor**. **Não** li como incluindo a **remessa internacional** (envio do pagamento ao banco por arquivo ou API); pergunto na Q106-5 |

## 3. O que as fontes dizem (para o desenho dos campos)

- **IBAN:** "até 34 caracteres alfanuméricos": país (2 letras), dígitos verificadores (2) e a conta do país (até 30). **EUA, Canadá e Austrália não usam IBAN**: os EUA usam o número de roteamento (ABA), o Canadá o número de instituição e trânsito, a Austrália o BSB. ([Wikipedia, IBAN](https://en.wikipedia.org/wiki/International_Bank_Account_Number))
- **SWIFT ou BIC (ISO 9362):** **8 ou 11 caracteres**: banco (4 letras), **país** (2 letras, ISO 3166-1 alfa-2), localidade (2) e agência (3, opcional; "XXX" é a matriz). O país está embutido nas posições 5 e 6. ([Wikipedia, ISO 9362](https://en.wikipedia.org/wiki/ISO_9362))
- **Dados que um pagamento ao exterior costuma pedir** (num formulário de uma universidade americana, só como exemplo): nome, endereço e país do banco, SWIFT, o **identificador local** (BSB 6 dígitos na Austrália, sort code 6 dígitos no Reino Unido, BLZ 8 na Alemanha, IFSC 11 na Índia e outros) e o **IBAN ou número da conta**; o **banco intermediário** (correspondente) é opcional. ([formulário de exemplo](https://www.grant.sc.edu/about/offices_and_divisions/controller/documents/intl_wire_transfer_form_updated.pdf))

Isso explica os tipos escolhidos abaixo: IBAN 34, SWIFT 11, roteamento até 20 (cobre os exemplos acima; o limite é meu e é só de tamanho, não de formato).

## 4. Proposta de campos

### 4.1 `Cad_Instituicao_Financeira` (existente): 2 campos novos e 1 alteração

*Hoje a identidade é o ISPB ("toda instituição participante do SPB tem"). Banco estrangeiro não tem. Proposta: a instituição passa a ser **"o banco, ou a agência do banco, no país onde mantém a conta"**. O Banco do Brasil de Miami, por exemplo, é **um cadastro próprio**, com SWIFT e país EUA, sem ISPB (Q106-2).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Pais** *(novo)* | *referência (Cad_Pais)* | O país onde a instituição (ou a sua agência) opera. **Obrigatório.** Na carga das instituições atuais, Brasil. É o que o ERP usa para saber que a conta é do exterior. |
| **Codigo_Swift** *(novo)* | *código (11), opcional* | O SWIFT ou BIC, de 8 ou 11 posições, guardado como informado. **Obrigatório quando o país não é o Brasil**; opcional para banco brasileiro (útil para câmbio). Aviso quando as posições 5 e 6 não batem com o `Codigo_Iso_Alfa2` do país (a Kosovo é exceção, pois o SWIFT usa "XK", sem código ISO). |
| **Codigo_Ispb** *(alterado)* | *código (8), opcional* | Passa de obrigatório e identidade para **opcional**; **obrigatório quando o país é o Brasil**. A identidade da instituição passa a ser o ISPB (Brasil) **ou** o SWIFT (exterior). |

### 4.2 `Cad_Conta_Bancaria` (existente): 2 campos novos, 1 opcional e 2 alterações

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **Iban** *(novo)* | *código (34), opcional* | O IBAN da conta, quando o país usa. |
| **Codigo_Roteamento** *(novo)* | *código (20), opcional* | O identificador local do banco ou agência, quando o país usa: ABA nos EUA, BSB na Austrália, sort code no Reino Unido, entre outros. Um campo só, porque cada país usa um só tipo. |
| **ID_Moeda_Conta** *(novo, opcional)* | *referência (Cad_Moeda, opcional)* | A moeda da conta. Vazio vale a moeda funcional da empresa. Serve para avisar quando o título está em outra moeda (Q106-4). |
| **Agencia** *(alterado)* | *código (até 5), opcional* | Passa a **opcional**; **obrigatória quando a instituição é brasileira**. |
| **Numero_Conta** *(alterado)* | *código (até 20), opcional* | Passa a **opcional**; **obrigatório quando a instituição é brasileira**. No exterior vale o número **ou** o IBAN (um dos dois). |

### 4.3 `Cad_Participante_Dados_Bancarios` (existente): 2 campos novos

*O fornecedor ou cliente estrangeiro. `ID_Instituicao_Financeira` já existe (opcional) e agora aceita a instituição estrangeira; agência e conta já são opcionais.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **Iban** *(novo)* | *código (34), opcional* | O IBAN da conta do participante no exterior. |
| **Codigo_Roteamento** *(novo)* | *código (20), opcional* | Como em `Cad_Conta_Bancaria`. |

### 4.4 O que não proponho agora

- **Remessa internacional** (`Mov_Remessa_Bancaria_Item` com IBAN e SWIFT do favorecido, como cópia do que foi transmitido): o item de remessa é desenhado para CNAB e API brasileiros (banco de 3 posições, agência de 5). Pergunto na Q106-5.
- **Banco intermediário** (correspondente) e **endereço do banco**: o formulário de exemplo os pede, mas eles pertencem à ordem de pagamento, não ao cadastro.
- **Extrato automático** da conta no exterior: o extrato já aceita o lançamento manual (`Origem_Importacao` = manual); não há Open Finance nem CNAB fora do Brasil.
- **Obrigações da empresa que mantém conta no exterior** (por exemplo, declarar o saldo ao Banco Central): **não li a norma**; é ponto do contador, não do desenho.

## 5. Como o ERP sabe que a conta é do exterior (formas 4 e 5)

- **Caminho:** a baixa tem a **conta contábil** (`Mov_Titulo_Baixa.ID_Conta_Contabil`); a conta bancária que a liga (um dos três vínculos de `Cad_Conta_Bancaria`) tem a **instituição**; a instituição tem o **país**. **País diferente de Brasil: conta no exterior.** Nada é marcado à mão e nada é guardado de novo (o dicionário não guarda o que se deduz).
- **Sugestão da forma na baixa:** título a receber em conta no exterior: **forma 4**; título a pagar de conta no exterior: **forma 5**. Essa sugestão **vale mais** do que a do histórico do participante, e o financeiro confirma no pagamento (Q103-8).
- **Avisos, sem bloquear:** forma 4 ou 5 com conta que não é do exterior; conta no exterior com forma 1, 2, 3 ou 6. O bloqueio que já existe continua (4 só em recebido, 5 só em pago, regra 6 do documento 100).
- **Sem conta bancária cadastrada** para a conta contábil (por exemplo, um caixa): o ERP **não sugere**, o financeiro escolhe a forma. Por isso a conta contábil de um banco no exterior deve ter a sua conta bancária.

## 6. O que já apliquei nos documentos 100 e 101 (Q105-3)

- **Documento 101 (versão 4):** `Taxa_Cambio` da baixa e do adiantamento passam a dizer: do fechamento do câmbio **ou, sem contrato de câmbio** (cartão, depósito em conta no exterior, recursos mantidos no exterior, moeda), **a taxa que o operador do financeiro digita do pagamento**. Sem campo novo.
- **Documento 100 (versão 13):** seção 6.5 com a mesma frase; a Q100-9 sai das abertas; o campo opcional de indicador de conta no exterior sai da contagem (ficou no documento 106, deduzido).
- **Documento 105 (versão 2):** vira registro das respostas; a opção B (indicador na conta contábil) fica superada.

## 7. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| `Cad_Instituicao_Financeira`: `ID_Pais`, `Codigo_Swift` | 0 | 2 |
| `Cad_Conta_Bancaria`: `Iban`, `Codigo_Roteamento` | 0 | 2 |
| `Cad_Participante_Dados_Bancarios`: `Iban`, `Codigo_Roteamento` | 0 | 2 |
| **Subtotal (proposta mínima)** | **0** | **6** |
| `Cad_Conta_Bancaria`: `ID_Moeda_Conta` (opcional, Q106-4) | 0 | 1 |
| **Total com o opcional** | **0** | **7** |
| Alterações de campo existente (`Codigo_Ispb`, `Agencia`, `Numero_Conta`: obrigatório para opcional com regra) | 0 | 0 |

**Totais:** o documento 100 sem o indicador: **919 entidades e 9.939 campos** com os opcionais (eram 9.940); com o documento 101: **920 e 9.961**; com o 103 (3 campos): **920 e 9.964**; com o 106: **920 entidades e 9.970 campos** na proposta mínima e **9.971** com o `ID_Moeda_Conta`. Sobre a revisão 20, **+5 entidades e +93 campos**. O dicionário continua na **revisão 20**.

## 8. Perguntas

**Respondidas (22/10/2026):** Q106-1, Q106-2, Q106-3 e Q106-4 (sim) e Q106-5 (incluir; documento 107). **Nenhuma pergunta aberta neste documento.**

**Para o contador** (fora do desenho): o **valor em reais** do Y520 nas formas 4 e 5, a forma 5 que não aparece nas duas listas da regra 7 do documento 100, e as **obrigações da empresa com conta no exterior**.

## 9. Limites do que eu li

- **Fontes externas lidas hoje:** a página da Wikipedia sobre IBAN, a sobre o ISO 9362 e **um formulário de universidade americana**, usado só como exemplo de campos. **Não li as normas** do IBAN (ISO 13616) nem do BIC (ISO 9362), só o resumo da Wikipedia, nem norma brasileira sobre conta no exterior.
- Os limites de **tamanho** (IBAN 34, SWIFT 11, roteamento 20) cobrem o que li; o de 20 do roteamento é meu e não foi checado país a país.
- O dicionário foi lido nos documentos de Contas a Pagar e Receber, Tesouraria e Fase 0; **não** rodei checagem automática de impacto (por exemplo, quem mais lê `Codigo_Ispb`, `Agencia` e `Numero_Conta`, como a remessa CNAB). A consolidação precisa dessa varredura.
- Nada foi validado pelo contador.

# Origem: documento 107

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Remessa Internacional e Banco Intermediário — Documento 107 (versão 1)

> **Não consolidado na revisão 21 (documento 108): as perguntas Q107-1 a Q107-6 estão sem resposta.** A lista completa de pendências está no documento 38.

> **Aprovado em 27/10/2026 ("sim aprovo", D-N371), junto com os sete pontos do documento 124; entra na revisão 25.** Onde este documento e o 124 divergem, vale o 124.

> **Detalhado em 27/10/2026 no documento 124** (pedido "detalhar Q107-1 a Q107-6"): o documento 124 ajusta a regra 4 (o valor em reais do retorno confere, não vira `Valor_Pago_Reais`), a regra 1 (a ordem só existe com banco do favorecido no exterior) e a contagem (revisão 24 como base), e traz sete pontos novos (Q107-1a a Q107-6a). Onde divergem, vale o documento 124, se você aprovar. Nada foi aplicado.

*Nasce da sua resposta à Q106-5 ("incluir"): a **ordem de pagamento ao exterior** e o **banco intermediário** entram no dicionário. Propõe como o item de remessa de pagamento da Tesouraria passa a carregar a ordem ao exterior, como o retorno do banco devolve o **contrato de câmbio**, a **taxa** e o **valor em reais**, e como isso fecha com o Y520 e com a regra da baixa ("vale o contrato de câmbio"). É uma proposta: **nada foi alterado no dicionário** (revisão 20: 915 entidades, 9.878 campos). Só entra depois das suas respostas e do seu "consolidar", com a lista de campos que você tiver visto.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **O que entra:** 1 entidade nova (`Mov_Remessa_Bancaria_Item_Exterior`, **uma linha por item de remessa que vai ao exterior**, 15 campos), **3 campos** no dado bancário do participante (banco intermediário) e **3 campos** no retorno do banco (contrato de câmbio, taxa e valor em reais). Total **1 entidade e 21 campos**, mais **1 valor novo** na enumeração `Forma_Lancamento` do item (`transferencia_internacional`).
- **A natureza já está no título.** A natureza do câmbio é obrigatória na entrada do título de não residente (Q103-2). A ordem **copia** a natureza do título, e o Y520 usa a mesma.
- **A forma do Y520 fica deduzida e confirmada ao gerar a remessa.** Ordem em **moeda estrangeira**: forma 1 (câmbio). Ordem em **reais** para banco no exterior: forma 2 (transferência internacional em reais). Gerar a remessa é "o momento do pagamento" (Q103-8): a tela mostra forma e natureza, e a baixa não nasce sem elas.
- **O retorno do banco devolve o que vale:** o **número do contrato de câmbio**, a **taxa** e o **valor em reais debitado**. A baixa automática copia a taxa e o valor em reais; o operador só digita quando **não há retorno** (baixa manual), como você decidiu na Q100-17 e na Q105-3.
- **Custo no dicionário:** com os opcionais, os documentos 100 a 103, 106 e 107 somam **921 entidades e 9.992 campos** (seção 8).

## 2. As suas respostas e como as li

| Nº | Sua resposta | Como li |
|--------|----------------------------------------|-------------------------------------------|
| Q106-1 a Q106-4 | Sim | Aprovados: identidade da instituição por ISPB ou SWIFT; instituição = banco ou agência no país da conta; IBAN e roteamento separados de agência e número; moeda da conta (documento 106, versão 2) |
| Q106-5 | "incluir" | A **remessa internacional** e o **banco intermediário** entram agora. Li os dois juntos, porque a pergunta os juntava |

## 3. O que o dicionário tem e o que falta

| Peça | O que existe | Lacuna |
|----------------------|----------------------------------------|----------------------------------|
| Item de remessa de pagamento | `Mov_Remessa_Bancaria_Item`: banco do favorecido (3 posições), agência (até 5), conta (até 20), nome, finalidade DOC ou TED, forma (`credito_conta`, `doc`, `ted`, `pix`, `cartao_salario`, `codigo_barras`), data, retenções, aviso ao favorecido | Sem SWIFT, IBAN, país, moeda da ordem, natureza, tarifas nem banco intermediário |
| Canal | `Canal_Transmissao` {`arquivo_cnab`, `api`, `open_finance`} no cabeçalho | Nada impede a ordem ao exterior; o **canal real** de cada banco **não verifiquei** (seção 7) |
| Retorno do banco | `Mov_Retorno_Bancario_Item`: valor total, principal, desconto, multa, juros, IOF, `ID_Baixa_Gerada` | Sem contrato de câmbio, taxa nem valor em reais |
| Baixa automática | Nasce do retorno, com `Valor_Baixado` = `Valor_Total_Ocorrencia` | Em título em moeda estrangeira, falta a taxa e o total em reais (documento 101) |
| Dado bancário do fornecedor | `Cad_Participante_Dados_Bancarios` com IBAN e roteamento (documento 106) | Falta o banco intermediário |
| Natureza | `Mov_Titulo.ID_Natureza_Operacao_Cambial`, obrigatória para não residente (documento 103) | Nenhuma: a ordem **copia** |

## 4. Proposta de campos

### 4.1 `Mov_Remessa_Bancaria_Item_Exterior` (nova): a ordem ao exterior

*Uma linha por item de remessa de pagamento que vai ao exterior (`Forma_Lancamento` = `transferencia_internacional`). Sem vigência (é um fato). **Cópia do que foi transmitido**, no mesmo critério dos campos do favorecido do item: o que foi enviado fica registrado mesmo que o cadastro mude depois.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Item_Exterior** | *identificador* | --- |
| **ID_Item_Remessa** | *referência (Mov_Remessa_Bancaria_Item), única* | O item a que a ordem pertence. Um item, no máximo uma linha. |
| **ID_Moeda** | *referência (Cad_Moeda)* | A moeda da ordem: a do título. Quando existe esta linha, `Valor_Principal_Remessa` do item está **nesta moeda**. |
| **ID_Natureza_Operacao_Cambial** | *referência (Cad_Natureza_Operacao_Cambial)* | Copiada do título (documento 103). A mesma natureza vai ao Y520. |
| **Codigo_Swift_Favorecido** | *código (11)* | O SWIFT do banco do favorecido, copiado de `Cad_Instituicao_Financeira`. Obrigatório. |
| **Iban_Favorecido** | *código (34), opcional* | Copiado do dado bancário do participante. |
| **Codigo_Roteamento_Favorecido** | *código (20), opcional* | Copiado do dado bancário do participante. |
| **Nome_Banco_Favorecido** | *texto* | O nome do banco, como foi transmitido. |
| **ID_Pais_Banco_Favorecido** | *referência (Cad_Pais)* | O país do banco, copiado da instituição. |
| **Endereco_Favorecido** | *texto, opcional* | O endereço do favorecido, como foi transmitido (texto único, copiado do endereço do participante). |
| **Responsavel_Tarifas** | *enumeração {remetente, dividido, favorecido}* | Quem paga as tarifas dos bancos: **OUR** (remetente), **SHA** (dividido), **BEN** (favorecido), o campo "details of charges" da mensagem SWIFT. Escolhido por quem paga, **sem valor padrão do ERP**. |
| **Codigo_Swift_Intermediario** | *código (11), opcional* | O banco intermediário, copiado do dado bancário do participante. |
| **Codigo_Roteamento_Intermediario** | *código (20), opcional* | Idem. |
| **Conta_Intermediaria** | *código (34), opcional* | A conta do favorecido (ou do banco dele) no intermediário. |
| **Numero_Contrato_Cambio_Previo** | *código (40), opcional* | O contrato de câmbio **já fechado antes** da ordem, quando houver. Vazio quando o banco abre o contrato ao executar. |

### 4.2 `Cad_Participante_Dados_Bancarios` (existente): 3 campos novos

*O banco intermediário (correspondente) que o fornecedor do exterior informa para receber.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Instituicao_Intermediaria** *(novo)* | *referência (Cad_Instituicao_Financeira, opcional)* | O banco intermediário. |
| **Codigo_Roteamento_Intermediario** *(novo)* | *código (20), opcional* | O código local do intermediário, quando o país usa (por exemplo, ABA nos EUA). |
| **Conta_Intermediaria** *(novo)* | *código (34), opcional* | A conta no intermediário. |

### 4.3 `Mov_Retorno_Bancario_Item` (existente): 3 campos novos

*Só quando o retorno é de uma ordem ao exterior.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **Numero_Contrato_Cambio** *(novo)* | *código (40), opcional* | O contrato de câmbio que o banco informa. Vai para a referência da operação do Y520 (`Referencia_Operacao`). |
| **Taxa_Cambio_Ocorrencia** *(novo)* | *número, opcional* | A taxa efetivamente cobrada, **do contrato**. A baixa automática a copia para `Taxa_Cambio` (documento 101). |
| **Valor_Reais_Ocorrencia** *(novo)* | *número, opcional* | O total **debitado em reais**, o que "cai na conta" (seu princípio da baixa). A baixa automática o copia para `Valor_Pago_Reais` (documento 101). `Valor_Total_Ocorrencia` fica **na moeda da ordem**. |

### 4.4 `Mov_Remessa_Bancaria_Item.Forma_Lancamento`: 1 valor novo

`transferencia_internacional`, na enumeração fechada do item. **0 campos.**

## 5. Regras propostas

- **1. Quando existe a ordem ao exterior.** O item de remessa de pagamento cujo favorecido é participante **não residente**, com forma `transferencia_internacional`, exige a linha da seção 4.1.
- **2. Validações da geração (bloqueiam a remessa):** SWIFT do favorecido preenchido; **IBAN ou número da conta**; natureza copiada do título; `Responsavel_Tarifas` escolhido; moeda da ordem igual à do título. **Avisos, sem bloquear:** país do SWIFT (posições 5 e 6) diferente do país do banco; roteamento ausente em país que costuma exigir.
- **3. Forma do Y520 (Q103-8).** Ordem em moeda estrangeira: **forma 1**; ordem em reais: **forma 2**. A tela de confirmação da remessa mostra **forma e natureza**; o operador confirma ao gerar. É o "momento do pagamento"; sem confirmar, a remessa não é gerada. Pelo quadro do manual que li (documento 88), as formas 1 e 2 são câmbio e transferência internacional em reais; **o contador confirma** que ordem em reais é a forma 2.
- **4. Baixa automática de ordem ao exterior.** Nasce do retorno aceito com `Valor_Baixado` na moeda do título, `Taxa_Cambio` = `Taxa_Cambio_Ocorrencia` e `Valor_Pago_Reais` = `Valor_Reais_Ocorrencia`, e a classificação do Y520 nasce **`classificada`** com a forma e a natureza da ordem e a referência = `Numero_Contrato_Cambio` (documento 100, regras 1 e 10). O operador pode **corrigir** a taxa e o valor em reais com motivo (o extrato do banco manda).
- **5. Retorno sem a taxa** (o banco não devolve): a baixa fica **pendente de taxa** na tela de consistência da Tesouraria (seção 6 do documento 09), e o operador digita (Q105-3). Nada trava o retorno.
- **6. Remessa e câmbio no mesmo dia.** O contrato de câmbio fecha na execução da ordem, então a taxa **não é conhecida na geração da remessa**; por isso `Taxa_Cambio` fica no retorno e não no item.
- **7. Banco intermediário.** Quando preenchido no dado bancário do fornecedor, **vai para a ordem** como cópia (campos da seção 4.1). Vazio vale "sem intermediário".
- **8. Tarifas e IOF do câmbio.** Chegam pelo retorno nos campos que já existem (`Valor_IOF_Ocorrencia` e os demais); não proponho campo novo de tarifa de câmbio. O tratamento contábil da tarifa e do IOF fica para o contador.

## 6. O que continua como está (para você conferir)

- A **forma 5** (recursos mantidos no exterior), a **forma 4** (depósito em conta no exterior) e o cartão **não passam por remessa**: o dinheiro não sai de conta no Brasil. Seguem pelo lançamento da baixa ou do contador, com a forma deduzida pela conta (documento 106, seção 5).
- A **conta de origem da remessa** é a conta bancária brasileira do cabeçalho (`Mov_Remessa_Bancaria.ID_Conta_Bancaria`). Não mudo.
- `Canal_Transmissao` fica {`arquivo_cnab`, `api`, `open_finance`}. Se a ordem ao exterior de algum banco sair em arquivo próprio do banco, o plugin do banco trata (diretriz de arquitetura de plugin por banco). Não acrescento valor sem saber o canal.

## 7. O que eu não sei e o que não proponho

- **Canal real das ordens ao exterior:** não encontrei, nas páginas que li, como os bancos brasileiros recebem a ordem ao exterior de empresa (arquivo, API ou portal). A página do Bradesco que li trata do **recebimento** e diz que a operação "é formalizada com o fechamento do respectivo contrato de câmbio". **A confirmar com o banco do cliente**: se há layout em arquivo e a API.
- **Tarifas (SHA, BEN, OUR):** o significado vem de um blog de uma corretora de câmbio ([Ebury](https://br.ebury.com/blog/sha-ben-e-our-o-que-e)): quem arca com os custos bancários, escolhido no fechamento do câmbio e visível no comprovante SWIFT. Não li a especificação da mensagem SWIFT; o nome "details of charges" vem dessa página.
- **Documentos exigidos para o contrato de câmbio** (fatura, contrato, comprovação): não proponho campo; o contador diz se algum precisa ser guardado.
- **Mensagem SWIFT pelo ERP** (o ERP não envia SWIFT; quem envia é o banco).
- **Instrução de recebimento** (documento com os dados da conta da empresa para o cliente do exterior pagar): fora.
- **Regra de limite de valor e fracionamento:** fora, como já decidido (documento 104).

## 8. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| `Mov_Remessa_Bancaria_Item_Exterior` (nova) | 1 | 15 |
| `Cad_Participante_Dados_Bancarios`: banco intermediário | 0 | 3 |
| `Mov_Retorno_Bancario_Item`: contrato, taxa e valor em reais | 0 | 3 |
| `Mov_Remessa_Bancaria_Item.Forma_Lancamento`: valor novo | 0 | 0 |
| **Total do documento 107** | **1** | **21** |

**Totais:** documentos 100 a 103 e 106 com os opcionais: **920 entidades e 9.971 campos**; com o 107: **921 entidades e 9.992 campos**. Sobre a revisão 20, **+6 entidades e +114 campos**. Se o `Codigo_Referencia` do documento 99 for aprovado, some 1 campo. A consolidação precisa varrer quem lê as entidades alteradas (remessa e retorno CNAB e API). O dicionário continua na **revisão 20**.

## 9. Perguntas

| Nº | Pergunta | Minha recomendação |
|--------|---------------------------------------------------|-----------------------------------------|
| **Q107-1** | A ordem ao exterior fica numa **entidade própria**, uma linha por item de remessa (15 campos), e não em campos soltos no item de remessa? | Sim: o item é desenhado para CNAB brasileiro e ficaria cheio de campos opcionais |
| **Q107-2** | O **retorno** traz o contrato de câmbio, a taxa e o valor em reais (3 campos), e a baixa automática os copia, com o operador podendo corrigir? | Sim, é o seu princípio ("vale o contrato de câmbio, valor que cai na conta") |
| **Q107-3** | A **forma do Y520 é deduzida** da moeda da ordem (estrangeira: câmbio; reais: transferência em reais) e confirmada na tela ao gerar a remessa? | Sim; **o contador confirma** o significado das formas 1 e 2 |
| **Q107-4** | `Responsavel_Tarifas` (remetente, dividido, favorecido) é **obrigatório e sem valor padrão** do ERP? | Sim, quem paga escolhe |
| **Q107-5** | O **banco intermediário** fica só no dado bancário do **fornecedor** e na ordem, **não** na conta da empresa? | Sim, porque a conta da empresa só serviria para uma instrução de recebimento, que está fora |
| **Q107-6** | A **natureza do câmbio** da ordem é sempre a do título, sem poder mudar na remessa? | Sim; para mudar, corrige-se o título (e a classificação) |

**Para o contador / banco (fora do desenho):** o canal da ordem ao exterior de cada banco do cliente; a forma 2 para ordem em reais; o tratamento contábil da tarifa e do IOF do câmbio; e se algum documento da operação de câmbio precisa ser guardado.

## 10. Limites do que eu li

- Li o **dicionário** (Tesouraria, Contas a Pagar e Receber, Fase 0 e os documentos 100 a 106) e três páginas: o **blog da Ebury** (sobre SHA, BEN e OUR), a **página do Bradesco** sobre ordem de pagamento (que trata de recebimento) e a **Wikipedia** (IBAN e ISO 9362, no documento 106). Não consegui ler a especificação da mensagem SWIFT.
- **Não verifiquei** o canal de nenhum banco, nem se o CNAB padrão tem layout de ordem ao exterior.
- **Não li** a norma do Banco Central sobre o contrato de câmbio; usei só o que a página do banco diz.
- Nada foi validado pelo contador.

# Origem: documento 112

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026 · Versão 5 (26/10/2026).*

## Detalhamento da Q101-9: Taxa de Fechamento do Mês na Reavaliação Cambial — Documento 112

> **Consolidado na revisão 22 (26/10/2026, documento 113).** Entraram os **4 campos** aprovados (`Cad_Serie_Cotacao.Uso_Fechamento` e `Referencia_Fonte`; `Mov_Titulo_Reavaliacao.ID_Serie` e `Data_Referencia_Taxa`), a descrição de `Taxa_Fechamento` e a regra de que o **fechamento espera** a cotação (sem campo novo). O dicionário passou a ter 922 entidades e 9.998 campos. A frase "nada foi alterado no dicionário" abaixo é a de quando o documento foi escrito. Segue com o contador: PTAX de venda única, PTAX como "taxa à vista" do CPC 02 e taxa da variação tributada.

*Você pediu para detalhar a Q101-9 do documento 101: "qual taxa de fechamento do mês a reavaliação usa e de qual série?". Reli o que o dicionário já guarda de séries de cotação e da reavaliação, e li o que o CPC 02 (R2), a IN RFB 1.079/2010 e o Banco Central dizem sobre a taxa. **O CPC 02 não escolhe entre compra e venda**, e a IN 1.079 não traz regra de taxa para converter saldo; por isso a escolha é de critério, e há proposta e pontos para o contador. É proposta de desenho: **nada foi alterado no dicionário** (revisão 21: 920 entidades, 9.973 campos). As perguntas abertas ficam no documento 38.*

Mlegate · Alberto Beyeler · Outubro de 2026 · Versão 5 (26/10/2026)

**Sua resposta (26/10/2026):** "para variação cambial antes do pagamento está correto, taxa única e última do mês; no caso de ser não dia útil, pegar a taxa do último dia do mês". Registrei: **Q112-1 respondida (sim, taxa única, a PTAX de venda da opção A)** e **Q112-2 respondida (sim)**. Li "o último dia do mês" como o **último dia do mês que tem cotação**, isto é, o **último dia útil**: com 31/10/2026 em sábado, vale a PTAX de sexta, 30/10, que é o mesmo que "a última cotação até a data". **Se você quis outra coisa, me diga.** Li "taxa única" como a PTAX de **venda** da proposta; se queria a de compra, me diga. Faltam as Q112-3, Q112-4 e Q112-5.

**Suas respostas seguintes (26/10/2026):** **Q112-3: sim** (os 3 campos). **Q112-4:** "se não tiver câmbio cadastrado, avisar da pendência; porém o sistema pode carregar automaticamente a cotação do dólar no Banco Central". **Q112-5:** "moeda não divulgada pelo Banco Central, o usuário tem que informar a cotação, ou apontar onde é possível pegar a cotação". Registrei: aviso da pendência quando falta a cotação, **carga automática da PTAX no Banco Central** para as moedas que ele divulga, e, nas demais, **cotação digitada ou fonte indicada** (seção 4.4). Isso abriu a **Q112-6** (o fechamento espera ou conclui?) e a **Q112-7** (um campo para "onde pegar a cotação"). Nada foi alterado no dicionário.

**Suas respostas finais (26/10/2026):** **Q112-6:** "tem que esperar até alimentar a cotação". **Q112-7: sim.** Registrei: **o fechamento espera** enquanto faltar a cotação (não conclui sem reavaliar a moeda) e **entra o campo `Cad_Serie_Cotacao.Referencia_Fonte`**. **Todas as perguntas do desenho (Q112-1 a Q112-7) estão respondidas**; restam só os pontos para o contador (seção 7). Nada foi alterado no dicionário.

## 1. Resumo

- **O que a Q101-9 pergunta.** No fim de cada mês, o ERP reavalia o saldo em aberto de cada título em moeda estrangeira (`Mov_Titulo_Reavaliacao`, documento 101). A pergunta é qual **taxa** converte esse saldo e de **qual série** ela vem. Na **baixa** não há dúvida: vale o contrato de câmbio (sua decisão de 22/10/2026). A reavaliação **não tem contrato**, por isso precisa de uma regra.
- **O que as fontes dizem.** O CPC 02 (R2) manda converter os itens monetários em moeda estrangeira pela **taxa de câmbio de fechamento**, que é a taxa à vista vigente no fim do período, e reconhecer a variação no resultado do período. **Não diz** se é a taxa de compra ou a de venda e **não cita a PTAX**. A IN RFB 1.079/2010 trata de **quando** a variação é tributada (caixa ou competência); só usa o dólar de **venda** do Banco Central para medir a "elevada oscilação" (10% no mês), e não traz regra de taxa para converter saldos.
- **Proposta (A, recomendada).** Uma **única taxa**: a **PTAX de venda do Banco Central** da **data do fechamento**; se a data não tem cotação (sábado, domingo, feriado), vale a **última cotação até a data**. Combina com o seu princípio de não complicar com compra e venda. O contador confirma.
- **Para guardar isso**, sem entidade nova: **1 campo** em `Cad_Serie_Cotacao` (marca a série usada no fechamento) e **2 campos** em `Mov_Titulo_Reavaliacao` (qual série e qual data de cotação foram usadas, para auditoria): **0 entidades e 3 campos** (aprovados, Q112-3), mais **1 campo** em `Cad_Serie_Cotacao` para "onde pegar a cotação" nas moedas sem PTAX (Q112-7, aprovado): **0 entidades e 4 campos**. O fechamento **espera** a cotação (Q112-6): é regra de validação, sem campo novo.
- **Perguntas:** Q112-1 a Q112-7 **todas respondidas**; restam 3 pontos para o contador (seção 7).

## 2. O que o dicionário já tem

| Peça | O que existe | O que falta |
|---|---|---|
| Série de câmbio | `Cad_Serie_Cotacao`: `Nome`, `Tipo` (`taxa_cambio`), `ID_Moeda_Origem`, `ID_Moeda_Destino`, `Fonte` (inclui `banco_central`), `Ativo`. **Sem campo de lado** (compra ou venda) | Dizer qual série é a do fechamento |
| Valor por data | `Mov_Serie_Cotacao_Valor`: `Data_Referencia`, `Valor`, `Origem` {`manual`, `automatico`}. Uma linha por dia, nunca sobrescrita | Nada |
| Busca automática | Camada de aplicação futura: Banco Central para PTAX (já escrito no dicionário) | Nada agora |
| Reavaliação | `Mov_Titulo_Reavaliacao`: `Data_Reavaliacao` (último dia do período), `Taxa_Fechamento` "lida da série na data" | Não diz **qual série** nem **de qual dia** veio a taxa |

Como a série não tem campo de lado, **compra e venda são séries diferentes** ("Dólar PTAX venda" e "Dólar PTAX compra"), sem mudar o dicionário.

## 3. O que li

| Fonte | O que diz | Para esta pergunta |
|---|---|---|
| CPC 02 (R2), item 23 | "Itens monetários em moeda estrangeira devem ser convertidos, usando-se a taxa de câmbio de fechamento" no fim de cada período | Confirma a **reavaliação ao fim do mês** (o seu desenho do documento 101) |
| CPC 02 (R2), item 8 | Taxa de fechamento é a **taxa à vista vigente ao término do período**; taxa à vista é a normalmente usada para liquidação imediata | A norma define o **conceito**, não a **fonte** |
| CPC 02 (R2), itens 28 e 29 | A variação cambial do item monetário vai ao **resultado do período**; se a liquidação é em período posterior, a variação de cada período é a mudança de taxa dele | Confirma o desenho em duas etapas: variação **não realizada** no mês e **realizada** na quitação |
| CPC 02 (R2), compra ou venda | **Não há menção** a taxa de compra, de venda ou à PTAX no texto atual. Uma versão antiga da definição dizia que, no Brasil, a taxa é a divulgada pelo Banco Central; essa frase **não consta** do texto revisado | A escolha entre compra e venda **não vem da norma** |
| IN RFB 1.079/2010, arts. 2º a 8º | Caixa (tributa na liquidação) ou competência (tributa no período); a opção vale o ano todo | É sobre **quando tributa**. **Sem regra de taxa** para converter saldo |
| IN RFB 1.079/2010, art. 5º-A | A "elevada oscilação" é o dólar de **venda** do Banco Central variando mais de 10% no mês (primeiro contra último dia) | Só mede oscilação para trocar de regime; **não é a taxa do fechamento** |
| Banco Central, PTAX | Média de quatro consultas a dealers (10h, 11h, 12h e 13h), com **cotação de compra e de venda**; publicada **depois das 13h**. Em dia sem câmbio (fim de semana, feriado), a referência é a do **último dia útil anterior** | Existem **duas PTAX** (compra e venda); a do fim do mês cai, às vezes, em dia sem cotação |

## 4. Pontos e proposta

### 4.1 Qual taxa

| Opção | Como fica | Observação |
|---|---|---|
| **A. PTAX de venda, única (recomendada)** | Todo título em moeda, a pagar ou a receber, é reavaliado pela PTAX de venda | Simples; uma série por moeda; combina com o seu princípio de não distinguir compra e venda. A prática comum de mercado, que **não verifiquei em norma** |
| **B. Venda no a pagar e compra no a receber** | A pagar (a empresa compra a moeda para pagar): venda. A receber (a empresa vende a moeda recebida): compra | Reflete o lado da liquidação, mas são **duas séries por moeda** e uma regra por tipo de título; contraria a simplicidade que você pediu |
| **C. Taxa própria** | A empresa define o critério (por exemplo, a taxa do banco com quem opera) | Foge da fonte oficial; dificulta auditoria |

A norma contábil não obriga A nem B. **A escolha do critério é do contador**; recomendo A para começar e deixar **B como evolução**, que só pede a segunda série e uma regra, sem mudar estrutura.

### 4.2 Qual dia

A taxa é a da **`Data_Reavaliacao`**, que é o **último dia do período de fechamento**. Se esse dia **não tem cotação**, vale a **última cotação com data até ele**. Exemplo real: **31/10/2026 é sábado**; a reavaliação de outubro usa a PTAX de **sexta, 30/10/2026**. A regra vale também para 31/12. **Sem campo novo**: é uma regra de leitura da série (a maior `Data_Referencia` menor ou igual à data).

### 4.3 De qual série

A série do fechamento é uma por par de moedas (por exemplo, dólar para real). Proposta, **sem entidade nova**:

| Onde | Campo | Descrição proposta |
|---|---|---|
| `Cad_Serie_Cotacao` | `Uso_Fechamento` (**novo**, booleano) | Marca a série usada na reavaliação mensal. **No máximo uma série ativa marcada por par de moedas.** Só vale para `Tipo` = `taxa_cambio` |
| `Mov_Titulo_Reavaliacao` | `ID_Serie` (**novo**, referência a `Cad_Serie_Cotacao`) | A série da qual a taxa foi lida. Guarda o critério **daquele mês**, mesmo que o critério mude depois |
| `Mov_Titulo_Reavaliacao` | `Data_Referencia_Taxa` (**novo**, data) | O dia da cotação lida (pode ser anterior à `Data_Reavaliacao`, como na sexta de 30/10). Para auditoria |
| `Cad_Serie_Cotacao` | `Referencia_Fonte` (**novo, Q112-5 e Q112-7, aprovado**, texto) | **Onde se pega a cotação** quando a moeda não é divulgada pelo Banco Central (nome do órgão ou endereço da página). Obrigatório quando `Fonte` = `outro`. Serve de guia a quem digita a cotação e, no futuro, de base para outra busca automática |

**Por que não uma entidade de parâmetro:** o dicionário tem parâmetros por vigência para obrigações específicas, mas a série **não precisa de vigência**: quando o critério mudar, as reavaliações antigas continuam guardando a série que usaram (`ID_Serie`). Mudar de A para B é marcar outra série e, se for o caso, acrescentar a regra por lado.

### 4.4 Cotação que falta e moeda sem PTAX (Q112-4 e Q112-5, respondidas)

- **Carga automática (sua resposta à Q112-4).** O sistema **carrega sozinho** a cotação do Banco Central (PTAX) para as moedas que ele divulga, gravando uma linha por dia em `Mov_Serie_Cotacao_Valor` com `Origem` = `automatico` e a série com `Fonte` = `banco_central`. O dicionário **já tem** esses campos e já descreve a busca como camada de aplicação; **não precisa campo novo**. Eu **não testei** a integração: o Banco Central publica os boletins de câmbio como dado aberto (apareceu na pesquisa), mas não verifiquei o formato nem a disponibilidade.
- **Cotação que falta (sua resposta à Q112-4).** Se, no fechamento, **não há cotação cadastrada** para a moeda, o ERP **avisa a pendência** (qual moeda e qual data). Não usa uma taxa antiga em silêncio. **O que o fechamento faz com a pendência (sua resposta à Q112-6):** **espera**. O fechamento do período **não conclui** enquanto faltar a cotação de alguma moeda com título em aberto; só conclui depois que a cotação for **alimentada** (carga automática ou digitada). É uma **regra de validação do fechamento**, sem campo novo. Na consolidação, confiro onde o dicionário já guarda a lista de pendências do fechamento para a pendência de cotação entrar nela; se não houver lugar, volto a você antes de propor campo.
- **Moeda que o Banco Central não divulga (sua resposta à Q112-5).** O usuário **informa a cotação**, **ou aponta onde é possível pegá-la**. A cotação digitada fica com `Origem` = `manual` e a série com `Fonte` = `outro`. O "onde pegar" fica guardado no campo `Referencia_Fonte` (seção 4.3, aprovado na Q112-7).

## 5. Exemplo

Título a pagar de **US$ 10.000**, contabilizado a **5,20** (R$ 52.000). Fim de outubro de 2026: a `Data_Reavaliacao` é **sábado, 31/10/2026**, e a última cotação até lá é a de **sexta, 30/10/2026**. Suponha, como **valor ilustrativo**, PTAX de venda de **5,30** nessa sexta.

| Item | Valor |
|---|---|
| Taxa lida | 5,30 (série "Dólar PTAX venda", `Data_Referencia_Taxa` = 30/10/2026) |
| Valor em reais antes | R$ 52.000 |
| Valor em reais depois | US$ 10.000 × 5,30 = R$ 53.000 |
| Variação (a pagar, positivo é perda) | **perda de R$ 1.000**, não realizada |
| O que a linha guarda | `Taxa_Fechamento` = 5,30; `ID_Serie`; `Data_Referencia_Taxa` = 30/10/2026; `Data_Reavaliacao` = 31/10/2026 |

*O número é ilustrativo; não é a cotação do dia.*

## 6. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q112-1** | A taxa da reavaliação é **uma só**: a **PTAX de venda** do Banco Central, para título a pagar e a receber (opção A)? O contador confirma | **Respondida em 26/10/2026: sim, taxa única.** |
| **Q112-2** | Em data sem cotação (sábado, domingo, feriado), vale a **última cotação até a data**? | **Respondida em 26/10/2026: sim** (a taxa do último dia útil do mês). |
| **Q112-3** | Entram os 3 campos: `Cad_Serie_Cotacao.Uso_Fechamento`, `Mov_Titulo_Reavaliacao.ID_Serie` e `Mov_Titulo_Reavaliacao.Data_Referencia_Taxa`? | **Respondida em 26/10/2026: sim.** |
| **Q112-4** | Sem cotação no fechamento: o que o ERP faz? | **Respondida em 26/10/2026:** avisar a pendência; o sistema pode carregar automaticamente a cotação do dólar do Banco Central. |
| **Q112-5** | Moeda que o Banco Central não publica? | **Respondida em 26/10/2026:** o usuário informa a cotação ou aponta onde é possível pegá-la. |
| **Q112-6** | Com a pendência avisada (falta a cotação da moeda no fechamento), o **fechamento da contabilidade espera** até a cotação existir, ou conclui sem reavaliar aquela moeda? | **Respondida em 26/10/2026: espera** até alimentar a cotação. |
| **Q112-7** | Entra o campo `Cad_Serie_Cotacao.Referencia_Fonte` (texto, obrigatório quando `Fonte` = `outro`) para guardar **onde pegar a cotação**? | **Respondida em 26/10/2026: sim.** |

## 7. Para o contador

- Qual critério adotar: **PTAX de venda única** (A) ou **venda no a pagar e compra no a receber** (B)? O CPC 02 (R2) não escolhe, e a taxa de **fechamento** é a **à vista no fim do período**.
- A **PTAX do Banco Central** serve como a "taxa à vista" do CPC 02? (O texto atual da norma não a cita; uma versão antiga citava o Banco Central.)
- Para a empresa no regime de **competência** (IRPJ, CSLL, PIS e Cofins), qual taxa vale para a **variação mensal tributada**? A IN RFB 1.079/2010 **não traz regra de taxa** para converter saldo; **não encontrei** outra norma tributária sobre isso, e **não pesquisei** além dela.

## 8. Contagem e limites

**0 entidades e 4 campos aprovados**: 2 em `Cad_Serie_Cotacao` (`Uso_Fechamento`, `Referencia_Fonte`) e 2 em `Mov_Titulo_Reavaliacao` (`ID_Serie`, `Data_Referencia_Taxa`), a entrar na próxima consolidação (revisão 22). Mudam também, só no texto, a descrição de `Taxa_Fechamento` (a taxa da série marcada, na última cotação até a data) e a regra do fechamento (espera a cotação e lista a pendência de moeda e data).

**Limites.** Li o CPC 02 (R2) pela cópia publicada pela CVM, por extração do texto; **não li a norma inteira com os apêndices**. Li a IN RFB 1.079/2010 em página de legislação, não no Diário Oficial. O funcionamento da **PTAX** (quatro consultas, compra e venda, dia útil anterior) está em artigo de blog e deve ser **conferido no site do Banco Central**. **Não verifiquei** se a PTAX de **venda** é a prática dominante do mercado: está como recomendação minha, não como norma. Não testei nada com dados.

**Fontes consultadas.**

- CPC 02 (R2), cópia da CVM: https://conteudo.cvm.gov.br/cvm_institucional/export/sites/cvm/menu/regulados/normascontabeis/cpc/CPC_02_R2_rev_13.pdf
- IN RFB 1.079/2010: https://www.normaslegais.com.br/legislacao/in_rfb_1079_2010.htm
- Como o Banco Central calcula a PTAX (artigo): https://numerando.com.br/blog/taxa-ptax-banco-central-como-calculada

# Origem: documento 119

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q101-1: título em moeda estrangeira, os quatro campos e a taxa estimada — Documento 119

> **Aplicado na revisão 24 (26/10/2026, documento 122, D-N360).** Entrou o texto dos quatro campos de moeda do título, a taxa estimada editável até o primeiro movimento, o título novo da renegociação com a taxa herdada e as 8 casas decimais em `Mov_Serie_Cotacao_Valor.Valor` (no DDL, `numeric(19,8)` por exceção no gerador). Sem entidade nem campo novo.

> **Respondido por Alberto em 26/10/2026 (D-N360, documento 14): "seguir com todas as sugestões e a precisão de 8 casas".** Li como a recomendação de cada pergunta (Q101-1, Q101-1a a Q101-1d) e, na Q101-1e, como **8 casas decimais em `Mov_Serie_Cotacao_Valor.Valor`**. Nada foi aplicado: entra na revisão 24, quando você mandar consolidar. Se a sua intenção foi outra em alguma das perguntas, me diga.

*Detalhamento pedido por Alberto em 26/10/2026 ("detalhar Q101-1"). Os quatro campos entraram no dicionário na revisão 21 (D-N346, documento 108) com a marca "confirmar". Este documento mostra o que a Q101-1 pergunta, como os campos funcionam hoje, e **cinco pontos que achei ao detalhar** (Q101-1a a Q101-1e). **Nada foi alterado no dicionário.** As recomendações valem só depois do seu "sim"; as leituras de norma e de prática de mercado são minhas e não foram conferidas no texto oficial.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A pergunta.** O título a pagar ou a receber em moeda estrangeira ganha **quatro campos** (moeda, valor na moeda, taxa estimada e data da taxa), e o `Valor_Titulo` passa a ser, nesses títulos, o **valor estimado em reais**. A taxa estimada vem **da série de cotações** na data da emissão e é **editável** (documento 101, seção 4.1).
- **O que já existe.** Os quatro campos estão em `Mov_Titulo` desde a revisão 21. Se você responder "sim", **nada muda no dicionário**: sai só a marca "confirmar".
- **O que eu achei ao detalhar** (cinco pontos, seção 6): (a) título que nasce de parcela de pedido ou de empréstimo em reais, e o "valor negociado, nunca recalculado"; (b) qual data a `Data_Taxa_Estimada` guarda quando a emissão cai em dia sem cotação; (c) até quando a taxa pode ser editada; (d) a taxa do título novo da renegociação; (e) a precisão de 4 casas decimais da série de cotações.
- **Sem campo novo.** Nenhuma das recomendações cria campo; as respostas mudam só o texto de algumas descrições e a precisão de um campo no DDL.

## 2. A pergunta, como está no documento 101

> **Q101-1.** Os 4 campos no título (moeda, valor na moeda, taxa estimada, data da taxa) e a nova descrição do `Valor_Titulo` (valor estimado em reais nos títulos em moeda)? A taxa estimada vem **da série** na data da emissão, editável? *Recomendação: sim; data da emissão por padrão.*

Ela nasce da sua resposta à Q100-18 (documento 100): "tem que ter o que tem que pagar em moeda; pode ter uma coluna do valor convertido em reais para referência; a moeda no contas a pagar e receber tem que ser informada; o valor em reais é estimado e o efetivo só se sabe no fechamento do câmbio". Os quatro campos são a "coluna em reais para referência" e a moeda que você pediu.

## 3. O que o dicionário tem hoje em `Mov_Titulo`

| Campo | Tipo lógico | Tipo no DDL (PostgreSQL) | Regra hoje |
|---|---|---|---|
| `ID_Moeda_Titulo` | referência a `Cad_Moeda`, opcional | bigint | A moeda em que o título é pago ou recebido. **Vazio = moeda funcional da empresa**, como todos os títulos de hoje. Informada por quem lança o título |
| `Valor_Titulo_Moeda` | número, opcional | numeric(19,4) | Quanto se deve **na moeda do título**. Obrigatório quando a moeda difere da funcional. É o valor **real** do título |
| `Taxa_Estimada` | número, opcional | numeric(15,8) | A taxa que estima o valor em reais e contabiliza o título no nascimento. Obrigatória quando a moeda difere da funcional. Sugerida da série na `Data_Taxa_Estimada`, **editável** |
| `Data_Taxa_Estimada` | data, opcional | date | O dia da taxa estimada (por padrão a `Data_Emissao`). Na renegociação, o dia da renegociação |
| `Valor_Titulo` (campo que já existia) | número | numeric(19,4), obrigatório | Continua em **reais**; nos títulos em moeda é o **valor estimado**: `Valor_Titulo_Moeda` × `Taxa_Estimada`, arredondado pelas casas da moeda funcional |

**O que o banco garante hoje:** nada além do tipo. Não há restrição de "os quatro preenchidos juntos ou os quatro vazios" nem de "moeda diferente da funcional": as regras de "obrigatório quando" ficam na camada de integração, como em outros campos do dicionário.

**Onde a taxa estimada é lida depois:** na `Mov_Titulo_Reavaliacao` (o campo `Valor_Reais_Anterior` da primeira reavaliação parte dela) e nos relatórios que mostram o valor em aberto em reais estimados (Q101-6). **Onde ela não entra:** no Y520 e na baixa. O que saiu da empresa é o `Valor_Pago_Reais` da baixa, calculado com a taxa do câmbio digitada no pagamento (documento 100).

## 4. Como os campos funcionam (regras do documento 101, com o detalhe)

1. **Quando o título é em moeda estrangeira.** Quando `ID_Moeda_Titulo` está preenchido e é diferente da moeda funcional da empresa (`Cad_Empresa.ID_Moeda_Funcional`, pela filial do título). Nesse caso os quatro campos são preenchidos juntos. Se quem lança informar a **própria moeda funcional**, o ERP trata como título em moeda funcional e deixa os quatro vazios.
2. **O valor estimado.** `Valor_Titulo` = `Valor_Titulo_Moeda` × `Taxa_Estimada`, arredondado pelas `Casas_Decimais` da moeda funcional. É só referência; o valor real é o da moeda.
3. **Sentido da taxa.** Reais (moeda funcional) **por uma unidade** da moeda do título, o mesmo par `Cad_Serie_Cotacao.ID_Moeda_Origem` (a estrangeira) e `ID_Moeda_Destino` (a funcional). Escrevo isso porque o dicionário só diz "taxa" e o sentido não estava dito.
4. **De onde vem a taxa sugerida.** Da série marcada para o par de moedas (`Cad_Serie_Cotacao.Uso_Fechamento`, em regra a PTAX de venda do Banco Central, documento 112) e a **última cotação com data até a `Data_Taxa_Estimada`** (regra da Q112-2: em sábado, domingo e feriado vale a do último dia útil). A recomendação é usar **a mesma série do fechamento** também aqui, para o título e a reavaliação do mês falarem da mesma taxa; **o contador ainda confirma o critério** (Q101-9). Quando a moeda não tem série marcada, ou não há cotação até a data, a tela **pede a taxa** a quem lança (o título não é gravado sem ela).
5. **Editável.** Quem lança pode trocar a taxa sugerida, por exemplo pela taxa combinada em contrato. A taxa digitada vale como a do título; o ERP não a compara com a série.
6. **Títulos que já existem.** Ficam sem moeda (moeda funcional); nenhuma carga.
7. **Reprogramação.** O título novo nasce na **mesma moeda** (Q101-7, respondida). Ver o ponto da seção 6 (Q101-1d) sobre a taxa dele.
8. **Pedido, parcela, empréstimo e nota fiscal.** Continuam em reais; a moeda é informada na hora de lançar o título (Q101-5, ainda com a marca "confirmar").

## 5. Exemplos (valores ilustrativos)

**Exemplo 1: emissão em dia sem cotação.** Título a pagar de **US$ 10.000**, lançado com `Data_Emissao` de **sábado, 31/10/2026**. Não há PTAX no sábado; vale a de **sexta, 30/10/2026**. Suponha, como valor ilustrativo, PTAX de venda de **5,30**.

| Passo | Resultado |
|---|---|
| Taxa sugerida | 5,30 (cotação de 30/10) |
| `Valor_Titulo` estimado | 10.000 × 5,30 = **R$ 53.000,00** |
| Quem lança troca a taxa por 5,32 (a do contrato) | `Taxa_Estimada` = 5,32; `Valor_Titulo` = **R$ 53.200,00** |
| `Valor_Titulo_Moeda` | **US$ 10.000**, nos dois casos: é o valor real |

**Exemplo 2: renegociação.** O título acima fica com saldo de **US$ 7.000** e é reprogramado em **terça, 17/11/2026**. No fechamento de outubro, o saldo foi reavaliado a 5,30 (R$ 37.100). Suponha PTAX de **5,35** no dia 17.

| Taxa do título novo | Saldo contabilizado do título novo | Diferença para o título antigo |
|---|---|---|
| **A do dia da renegociação** (como está no documento 101 e na revisão 21): 5,35 | 7.000 × 5,35 = R$ 37.450 | **R$ 350** sem lançamento que a reconheça (a reprogramação não tem lote, seção 6) |
| **A última contabilizada do título antigo** (recomendação): 5,30 | 7.000 × 5,30 = R$ 37.100 | Nenhuma; a reavaliação do fim do mês leva o saldo à taxa de fechamento |

## 6. Cinco pontos que achei ao detalhar

### Q101-1a. Título que nasce de uma parcela em reais

Hoje o `Valor_Titulo` é **copiado da parcela** do pedido, da parcela do empréstimo ou do valor da nota, e a descrição diz "fidelidade ao valor já negociado, nunca recalculado". A Q101-5 deixa o usuário informar a moeda **em qualquer origem**, e aí `Valor_Titulo` passa a ser `Valor_Titulo_Moeda` × `Taxa_Estimada`, que **não é** o valor da parcela. As duas descrições se contradizem nesse caso.

- **A (recomendação):** vale a moeda. `Valor_Titulo_Moeda` é digitado, `Valor_Titulo` vira o estimado, e a parcela de origem só empresta número e vencimento. A tela **avisa** quando o estimado difere do valor em reais da parcela, sem bloquear.
- **B:** só título **sem parcela de origem** (avulso, comissão, royalty e reprogramação) pode ser em moeda; nota e empréstimo em reais ficam em reais.

### Q101-1b. Que data a `Data_Taxa_Estimada` guarda

No Exemplo 1 a emissão é de sábado, 31/10, e a cotação é de sexta, 30/10. Guardar 31/10 diz o dia **pedido**; guardar 30/10 diz o dia **da cotação lida**. Na reavaliação já existem os dois (`Data_Reavaliacao` e `Data_Referencia_Taxa`, documento 112); no título só existe um campo de data.

- **Recomendação:** guardar **o dia da cotação usada**, para auditar; quando a taxa é digitada à mão, guarda a data a que ela se refere (padrão: a emissão). **Não proponho campo novo para a série**: como a taxa é editável, nem sempre há série por trás, e a reavaliação já guarda a sua.

### Q101-1c. Até quando a taxa estimada pode ser editada

A taxa estimada é a de partida da primeira reavaliação (`Valor_Reais_Anterior`) e a do lançamento do nascimento. Se for trocada **depois** de uma reavaliação, de uma baixa ou de um crédito aplicado, o que já foi contabilizado fica com outra taxa.

- **Recomendação:** editável **até o primeiro movimento** (baixa, aplicação de crédito, encontro de contas ou reavaliação). Depois disso, a correção é cancelar o título (`Status` = cancelado) e lançar outro, ou o contador faz o ajuste por lançamento. Sem campo novo: é regra da camada de integração.

### Q101-1d. Taxa do título novo da renegociação

A revisão 21 diz que a `Data_Taxa_Estimada` do título novo é **o dia da renegociação** (Exemplo 2). Pelo documento 101 (regra 4), o saldo do título novo parte da `Taxa_Estimada`, e o saldo do título antigo estava contabilizado na última taxa dele. Se as duas são diferentes, o valor em reais da dívida muda **sem pagamento**, e `Mov_Titulo_Reprogramacao` **não tem lote contábil** para lançar essa diferença. **Não verifiquei** se a Contabilidade lança algo na renegociação por outro caminho.

- **Recomendação:** o título novo nasce com a **taxa em que o saldo antigo estava contabilizado** (a da última reavaliação, ou a `Taxa_Estimada` do título antigo) e com a data dessa taxa. A reavaliação do fim do mês leva o saldo à taxa de fechamento, que é onde a variação cambial já é reconhecida. Mudaria só o texto de `Taxa_Estimada` e de `Data_Taxa_Estimada`.
- **Alternativa:** manter a taxa do dia, e então o ERP precisa lançar a diferença como variação cambial na renegociação, o que exige **lote na reprogramação** (campo novo, não proposto aqui).

### Q101-1e. Precisão da cotação (respondida: 8 casas)

`Mov_Serie_Cotacao_Valor.Valor` está com **4 casas decimais** no DDL (`numeric(19,4)`), porque o gerador dá essa precisão a todo campo chamado `valor`; `Taxa_Estimada` e as demais taxas têm 8. Para dólar e euro, 4 casas é o que a PTAX publica (conferir no site do Banco Central, como no documento 112); para moeda de **valor unitário pequeno** (por exemplo o iene), 4 casas dão poucos algarismos significativos: **ilustrativo**, 10.000.000 de ienes a 0,0349 contra 0,03487 dá R$ 300 de diferença. **Resposta de 26/10/2026: 8 casas.** Li como a precisão do `Valor` da série (que vale também para as séries de índice, como o IPCA, que usam o mesmo campo); não li como decisão do mapa de precisão numérica inteiro (D-5, documento 31), que segue sem resposta. Varri o dicionário e **não achei outro campo de taxa fora dessa exceção**: os campos de taxa de câmbio se chamam `Taxa_*` e já têm 8 casas. **Efeito:** `numeric(19,8)` no DDL para esse campo, por exceção no gerador; o dicionário não ganha campo, só uma frase na descrição.

## 7. O que muda no dicionário conforme as respostas

| Resposta | Efeito |
|---|---|
| **Q101-1: sim** | Nada no dicionário. Sai a marca "confirmar" dos quatro campos |
| Q101-1a (A) | Só o texto de `Valor_Titulo` e de `Valor_Titulo_Moeda`: a moeda prevalece sobre a parcela, com aviso |
| Q101-1b | Só o texto de `Data_Taxa_Estimada` |
| Q101-1c | Só texto (`Taxa_Estimada`); regra da camada de integração |
| Q101-1d (recomendação) | Só o texto de `Taxa_Estimada` e de `Data_Taxa_Estimada`. A alternativa pede um campo novo na reprogramação |
| Q101-1e (8 casas) | Exceção no gerador do DDL (`Mov_Serie_Cotacao_Valor.Valor` em `numeric(19,8)`) e uma frase na descrição do campo; sem campo novo |

**Sem entidade nova e sem campo novo** em nenhuma das recomendações. **Do lado do DDL**, a equipe pode acrescentar uma restrição de "os quatro campos juntos ou vazios" em `Mov_Titulo`, porque estão na mesma tabela; é detalhe do gerador, não do dicionário.

## 8. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q101-1** | **Respondida (sim, 26/10/2026).** Aprova os 4 campos, a nova descrição do `Valor_Titulo` (estimado em reais nos títulos em moeda) e a taxa sugerida da série na data da emissão, editável? | Sim |
| **Q101-1a** | **Respondida (recomendação, 26/10/2026).** Título com parcela de origem em reais: vale a moeda informada (com aviso quando o estimado difere da parcela), ou só título sem parcela de origem pode ser em moeda? | A: vale a moeda, com aviso |
| **Q101-1b** | **Respondida (recomendação, 26/10/2026).** A `Data_Taxa_Estimada` guarda o dia da **cotação usada** (30/10 no exemplo) ou o dia **pedido** (31/10)? | O dia da cotação usada |
| **Q101-1c** | **Respondida (recomendação, 26/10/2026).** A taxa estimada é editável só até o primeiro movimento do título (baixa, crédito aplicado, encontro ou reavaliação)? | Sim |
| **Q101-1d** | **Respondida (recomendação, 26/10/2026).** O título novo da renegociação nasce com a taxa em que o saldo antigo estava contabilizado, e não com a do dia? | Sim, a taxa herdada |
| **Q101-1e** | **Respondida (26/10/2026): 8 casas decimais** na cotação. A equipe confere a precisão por moeda? | Substituída pela resposta |

## 9. Limites

- Li o documento 101, o dicionário na revisão 23 e o DDL do PostgreSQL. **Não executei** nada com dados.
- O funcionamento da PTAX (quatro consultas, compra e venda, dia útil anterior) vem do documento 112, que o tirou de artigo de blog; **conferir no site do Banco Central**. Os valores dos exemplos são ilustrativos.
- Não verifiquei como a Contabilidade contabiliza o nascimento do título em moeda quando a origem é nota fiscal, nem se a reprogramação lança alguma coisa por outro caminho (Q101-1d).
- O critério da taxa (venda única, e a PTAX como "taxa à vista" do CPC 02) segue com o contador (Q101-9, documento 38, seção 2.2).

# Origem: documento 120

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Reavaliação mensal do adiantamento em moeda estrangeira (Q101-10) — Documento 120

> **Respostas de 27/10/2026 (documento 123, D-N368):** Q101-10a **sim** (entidade `Mov_Credito_Reavaliacao`, 15 campos, entra na revisão 25); Q101-10b: **todo crédito em moeda estrangeira** é reavaliado, não só o adiantamento financeiro (o campo `ID_Credito` e a regra 1 mudam; ver Q123-2); Q101-10c **sim**, vale o valor contabilizado da última reavaliação. **Q123-2 (27/10/2026): sim**, a `Taxa_Cambio` do crédito passa a ser obrigatória em todo crédito em moeda estrangeira.
>
> **Situação na revisão 24 (26/10/2026, documento 122).** A regra "reavaliar o adiantamento em moeda todo mês" entrou como texto de `Mov_Credito.ID_Moeda_Credito`. **A entidade `Mov_Credito_Reavaliacao` não entrou:** as Q101-10a a Q101-10c seguem sem resposta (documento 38).

*Desenho para aprovação, a partir da sua resposta de 26/10/2026 à Q101-10: "Sim, é calculada a variação cambial", que você esclareceu como **reavaliar o adiantamento em moeda todo mês** (e não só na aplicação contra o título). Isso **muda a regra 6 do documento 101**, que dizia que o adiantamento não era reavaliado. Proposta, nada consolidado: o dicionário só muda depois da sua aprovação dos campos e do "consolidar" (revisão 24). Os nomes de campo abaixo são meus. As leituras de norma são minhas e não foram conferidas no texto oficial.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Decisão sua (26/10/2026):** o adiantamento em moeda estrangeira é **reavaliado no fim de cada mês**, como o título, e a variação cambial é lançada (D-N361, documento 14). O documento 101 propunha o contrário (regra 6 e Q101-10).
- **O que falta desenhar:** onde gravar a reavaliação do adiantamento. Hoje a `Mov_Titulo_Reavaliacao` só aponta para título (`ID_Titulo` obrigatório), e nada guarda a reavaliação de um `Mov_Credito`.
- **Proposta:** **uma entidade nova**, `Mov_Credito_Reavaliacao`, com **15 campos**, no mesmo molde da `Mov_Titulo_Reavaliacao`. Sem campo novo em `Mov_Credito` nem em `Mov_Credito_Aplicacao`. O lançamento da variação reaproveita `Mov_Lote_Lancamento.Origem_Tipo` = `variacao_cambial`.
- **Efeito na aplicação do adiantamento** (regra 6 do documento 101): o valor efetivo deixa de ser o `Valor_Pago_Reais` da data do envio e passa a ser o **valor contabilizado do crédito** na última taxa. Isso evita contar a variação duas vezes.
- **O Y520 não muda:** o adiantamento continua indo ao Y520 pelo `Valor_Pago_Reais` da data em que o dinheiro saiu.
- **Ponto que o contador precisa confirmar:** o que conheço do CPC 02 é que adiantamento a fornecedor por bens ou serviços é **item não monetário**, que em regra **não se reavalia**. A sua decisão é outra, e o ERP segue a sua. **Não li o CPC 02 inteiro** (documento 112, limites); a confirmação do contador entra na seção 2.2 do documento 38.

## 2. Suas respostas e como as li

| Pergunta | Sua resposta | Como leio |
|---|---|---|
| **Q101-10** (documento 101): "O adiantamento em moeda não é reavaliado (item não monetário) e a variação só aparece quando ele é aplicado contra o título?" | "Sim, é calculada a variação cambial", esclarecida na pergunta de 26/10/2026 como **"Reavaliar todo mês"** | A resposta à pergunta, tal como escrita, ficou ambígua (o "sim" confirmaria o contrário). Perguntei, e você escolheu reavaliar todo mês. **Respondida: reavaliar** |

## 3. O que o dicionário tem hoje

| Peça | O que existe | Lacuna |
|---|---|---|
| Adiantamento em moeda | `Mov_Credito`: `ID_Moeda_Credito`, `Valor_Credito` (na moeda), `Taxa_Cambio` (digitada no envio), `Valor_Pago_Reais` (snapshot do que saiu), `ID_Lote` do lançamento do adiantamento | Nada guarda a reavaliação do mês |
| Aplicação contra o título | `Mov_Credito_Aplicacao.Valor_Aplicado` (na moeda do crédito, que tem de ser a do título) | A diferença de câmbio na aplicação usava `Valor_Pago_Reais` (regra 6 do documento 101) |
| Reavaliação do título | `Mov_Titulo_Reavaliacao` (15 campos): `ID_Titulo`, `ID_Periodo_Fechamento`, `Data_Reavaliacao`, `Saldo_Moeda`, `Taxa_Fechamento`, `ID_Serie`, `Data_Referencia_Taxa`, `Valor_Reais_Anterior`, `Valor_Reais_Novo`, `Variacao_Reais`, `ID_Lote`, `Status`, `ID_Usuario`, `Data_Hora` | Só para título |
| Taxa de fechamento | Série marcada em `Cad_Serie_Cotacao.Uso_Fechamento`, última cotação até o último dia do mês (documento 112, Q112-1 e Q112-2) | Nenhuma: vale a mesma para o adiantamento |

## 4. Proposta: `Mov_Credito_Reavaliacao` (entidade nova, 15 campos)

*Uma linha por adiantamento em moeda e por mês fechado, enquanto o crédito tem saldo disponível. Contabilidade & Fiscal, sem vigência (é um fato). O estorno segue o estorno de lote que já existe (revisão 47).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Credito_Reavaliacao** | identificador | --- |
| **ID_Credito** | referência (`Mov_Credito`) | O adiantamento reavaliado. Só adiantamento em moeda estrangeira (`Origem_Tipo` = `adiantamento_financeiro` e `ID_Moeda_Credito` diferente da moeda funcional), com saldo disponível no fim do mês |
| **ID_Periodo_Fechamento** | referência (`Cad_Periodo_Fechamento`, `ID_Bloco` = contabilidade) | O mês. Crédito e período são únicos |
| **Data_Reavaliacao** | data | O último dia do período |
| **Saldo_Moeda** | número | O saldo disponível **na moeda do crédito** na data: `Valor_Credito` menos as aplicações (`Valor_Aplicado`) até a data |
| **Taxa_Fechamento** | número | A taxa de fechamento do mês, a mesma regra do título: série marcada para o fechamento, última cotação com data até a `Data_Reavaliacao` (PTAX de venda, taxa única; o contador confirma o critério, Q101-9) |
| **ID_Serie** | referência (`Cad_Serie_Cotacao`) | A série de onde a taxa foi lida (guarda o critério daquele mês) |
| **Data_Referencia_Taxa** | data | O dia da cotação lida (pode ser anterior à `Data_Reavaliacao`) |
| **Valor_Reais_Anterior** | número | O saldo em reais **antes**: `Saldo_Moeda` × a taxa em que estava contabilizado (na primeira reavaliação, a `Taxa_Cambio` do envio; depois, a da reavaliação anterior) |
| **Valor_Reais_Novo** | número | O saldo em reais **depois**: `Saldo_Moeda` × `Taxa_Fechamento` |
| **Variacao_Reais** | número | `Valor_Reais_Novo` − `Valor_Reais_Anterior`, com sinal. **Sentido invertido em relação ao título:** no adiantamento que **demos** (`Tipo` = pagar, um direito a receber bens ou serviços), positivo é **ganho**; no que **recebemos** (`Tipo` = receber, uma obrigação), positivo é **perda** |
| **ID_Lote** | referência (`Mov_Lote_Lancamento`) | O lançamento contábil da variação, com `Origem_Tipo` = `variacao_cambial` |
| **Status** | enumeração {efetivada, estornada} | `estornada` quando o período é reaberto e o lote estornado |
| **ID_Usuario** | referência (`Cad_Usuario`) | Quem executou a reavaliação do mês |
| **Data_Hora** | data/hora | Quando |

*Segundo o padrão do dicionário, `Variacao_Reais` e os valores em reais seguem a regra do sufixo `Com_Sinal` (D-N344) só onde o campo aceita sinal; aqui o sinal é dado pelo próprio campo, e o nome fica como no título para as duas entidades andarem juntas. **Se você preferir o sufixo, troco.***

**Alternativa A (não recomendo):** em vez de entidade nova, tornar `ID_Titulo` opcional em `Mov_Titulo_Reavaliacao` e acrescentar `ID_Credito`, exatamente um dos dois preenchido. Poupa uma entidade, mas deixa o nome da tabela enganoso, afrouxa a obrigatoriedade do título e mistura, na mesma consulta, o sentido de ganho e perda que são opostos.

## 5. Regras propostas

1. **Quem é reavaliado.** Só o adiantamento **financeiro** em moeda estrangeira com saldo disponível no fim do mês. O crédito não financeiro (bonificação, cashback, crédito tributário) não tem dinheiro enviado e não entra (pergunta Q101-10b).
2. **Fim do mês.** O fechamento do mês passa a executar a reavaliação dos títulos **e** dos adiantamentos. Como na revisão 22, o fechamento **espera a cotação**: sem a taxa da moeda, a reavaliação do mês lista a pendência (área de inconsistências, Q113-11 do documento 38) e não grava.
3. **Crédito totalmente aplicado** não é reavaliado: a parte aplicada já saiu do saldo.
4. **Aplicação contra o título** (muda a regra 6 do documento 101). A parte aplicada sai do saldo do crédito pelo **valor contabilizado dele** na última taxa (a da última reavaliação, ou a `Taxa_Cambio` do envio se ainda não houve reavaliação). Esse valor é comparado com o valor contabilizado da parte do título quitada. A **diferença**, se houver, é a variação cambial realizada na aplicação, em `Mov_Lote_Lancamento` com `Origem_Tipo` = `variacao_cambial`. Quando os dois já foram reavaliados com a mesma taxa no último fechamento, a diferença é zero.
5. **Estorno.** Estornar a aplicação devolve o valor ao saldo do crédito e estorna a variação da aplicação; a reavaliação do mês fechado só se estorna com o período reaberto, como a do título.
6. **Y520.** Sem mudança: o adiantamento vai ao Y520 pelo `Valor_Pago_Reais` da data em que o dinheiro saiu, e a aplicação não é novo pagamento (documento 100, seção 7, regra 14).
7. **Imposto.** No regime de caixa, a parte não realizada da variação precisa ser neutralizada na apuração (adição e exclusão, e o controle na parte B do e-Lalur). **Não verifiquei** se o desenho do lucro real (documento 93) cobre isso; é assunto do contador, e agora alcança o adiantamento também.

## 6. Exemplo (refaz o da seção 6 do documento 101)

Título de **US$ 10.000**, contabilizado a **5,00** (R$ 50.000). **Adiantamento** de **US$ 3.000** pago a **4,90** (saíram R$ 14.700). Valores ilustrativos.

| Momento | Título | Adiantamento | Variação no resultado |
|---|---|---|---|
| Envio do adiantamento | | Contabilizado R$ 14.700. **Vai ao Y520** | Nenhuma |
| Fim do mês 1, taxa 5,20 | R$ 50.000 → R$ 52.000 | **R$ 14.700 → R$ 15.600** (reavaliado, o que muda em relação ao documento 101) | Título: **perda não realizada de R$ 2.000**. Adiantamento: **ganho não realizado de R$ 900** |
| Aplicação dos US$ 3.000 | Parte quitada contabilizada a 5,20 = R$ 15.600. Saldo US$ 7.000 | Parte aplicada contabilizada a 5,20 = R$ 15.600 | **Zero** (os dois a 5,20; no documento 101 esse ganho de R$ 900 só aparecia aqui) |
| Fim do mês 2, taxa 5,30 | Saldo US$ 7.000: R$ 36.400 → R$ 37.100 | (sem saldo, não reavalia) | **Perda não realizada de R$ 700** |
| Baixa do restante, câmbio a 5,25 | Saem R$ 36.750 (US$ 7.000 × 5,25). **Vai ao Y520** | | **Ganho realizado de R$ 350** (37.100 contra 36.750) |

Resultado total: perda de R$ 2.000 + ganho de R$ 900 + zero + perda de R$ 700 + ganho de R$ 350 = **perda de R$ 1.450**, igual à do documento 101 e à diferença entre o que o título custou (R$ 14.700 + R$ 36.750 = R$ 51.450) e o estimado (R$ 50.000). **O total não muda; muda o mês em que o ganho de R$ 900 aparece** (mês 1, e não na aplicação). O Y520 recebe R$ 14.700 e R$ 36.750, como antes.

## 7. O que isto toca em outros documentos e módulos

| Onde | O que muda |
|---|---|
| Documento 101, regra 6 e Q101-10 | Superados por este documento (o adiantamento é reavaliado) |
| Contabilidade | O fechamento do mês reavalia também os adiantamentos; a variação na aplicação compara valores contabilizados |
| Tesouraria e relatórios | O saldo de adiantamento em moeda em reais passa a mostrar o valor contabilizado na última taxa, marcado como estimativa quando não há fechamento recente |
| Documento 38, seção 2.2 | O ponto "adiantamento não reavaliado, CPC 02" vira "adiantamento reavaliado, o contador confirma" |

## 8. Contagem, se aprovado

| Item | Entidades | Campos |
|---|---|---|
| `Mov_Credito_Reavaliacao` | 1 | 15 |
| Sobre a revisão 23 (922 entidades e 9.998 campos) | **923 entidades e 10.013 campos** | |

Mudam, só no texto, as descrições de `Mov_Credito.Valor_Pago_Reais` (deixa de ser o "valor efetivo" da aplicação) e do fechamento do mês. A contagem **não soma** o que você já respondeu e ainda não entrou (documentos 93, 96, 101 e 119), que também espera o "consolidar".

## 9. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q101-10** | **Respondida (26/10/2026): reavaliar o adiantamento em moeda todo mês** (D-N361) | Respondida |
| **Q101-10a** | Aprova a entidade nova `Mov_Credito_Reavaliacao` com os **15 campos** da seção 4 (em vez de generalizar `Mov_Titulo_Reavaliacao`, alternativa A)? | Entidade nova |
| **Q101-10b** | Só o adiantamento **financeiro** em moeda é reavaliado; o crédito não financeiro fica de fora? | Sim |
| **Q101-10c** | Na aplicação contra o título, o valor efetivo do crédito passa a ser o **valor contabilizado** dele (e não o `Valor_Pago_Reais`), e a diferença para o título é a variação realizada (regra 4)? | Sim |
| **Contador** | Confirma a reavaliação do adiantamento em moeda (o que conheço do CPC 02 é item não monetário, em regra não reavaliado) e o efeito fiscal no regime de caixa? | Seção 2.2 do documento 38 |

## 10. Limites

- Não li o CPC 02 inteiro nem a IN RFB 1.079/2010 no texto oficial (documento 112). A classificação do adiantamento como item não monetário é o que conheço; a decisão de reavaliar é sua, e o contador confirma.
- Os números do exemplo são ilustrativos.
- Não verifiquei se há relatórios que leem o saldo do adiantamento em reais; a descrição nova obriga a leitura do valor contabilizado.
- Nada foi alterado no dicionário.

# Origem: documento 121

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q101-8: a baixa do título em moeda estrangeira, a taxa do contrato de câmbio e o valor em reais — Documento 121

> **Aplicado na revisão 24 (26/10/2026, documento 122, D-N362 a D-N364).** Entrou o campo `Mov_Titulo_Baixa.Valor_Arredondamento_Com_Sinal` e o texto dos campos da baixa em moeda (taxa, desconto, juros, valor em reais e valor financeiro); a tolerância de R$ 0,04 é parâmetro; a conta de resultado do arredondamento é do contador. Onde o texto abaixo diz que nada foi aplicado, vale esta nota. As leituras que apliquei ("sim para três", R$ 0,04, 8d e 8e) estão no documento 38, seção 0.1, para você confirmar.

> **Respondido por Alberto em 26/10/2026 (D-N362, documento 14): Q101-8a sim; Q101-8b tolerância de 0,04 para mais ou para menos, sem percentual; Q101-8c a taxa de referência é obrigatória; Q101-8d sem aprovação do banco o item fica pendente, sem baixa; Q101-8e sim, desconto e juros em moeda convertidos pela taxa de câmbio.** As leituras que fiz de cada resposta estão na seção 6. **Segunda rodada (26/10/2026, D-N363): Q101-8g sim; Q101-8f "deixar em um campo de arredondamento". Terceira rodada (26/10/2026, D-N364): "sim para três", lido como sim às três perguntas Q101-8f1, Q101-8f2 e Q101-8f3** (campo aprovado, baixa não confirmada acima da tolerância, diferença lançada no lote). Nada foi aplicado: entra na revisão 24. Se alguma leitura estiver errada, me diga.

*Detalhamento pedido por Alberto em 26/10/2026 ("detalhar Q101-8"), logo depois da sua resposta: "Sim, quem baixa lança a taxa da moeda, com o contrato de câmbio" (D-N361, documento 14). A Q101-8 está **respondida**; este documento mostra como a baixa funciona, linha por linha, e **cinco pontos que achei ao detalhar** (Q101-8a a Q101-8e). **Nada foi alterado no dicionário**: os campos da baixa já estão nele desde a revisão 21 (D-N346) e só perdem a marca "confirmar" na revisão 24. As leituras de norma e de prática contábil são minhas e não foram conferidas no texto oficial.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A resposta.** Quem baixa o título em moeda lança, **na moeda do título**, o valor baixado, o desconto e os juros, e **a taxa da moeda, a do contrato de câmbio**. O ERP calcula o total em reais (`Valor_Pago_Reais`). Sem contrato de câmbio (cartão, conta no exterior, recursos mantidos no exterior, moeda), vale a taxa que o operador digita do pagamento (Q105-3). **Sem campo novo.**
- **O que a baixa grava:** a moeda é a do título (a baixa não tem campo de moeda); os valores ficam na moeda do título; a taxa é digitada; o total em reais é calculado e guardado como snapshot.
- **O que eu achei ao detalhar** (seção 6): (a) onde guardar o número do contrato de câmbio; (b) centavos de diferença contra o extrato e erro de digitação da taxa; (c) baixa sem dinheiro (perda, desconto) em título em moeda; (d) baixa automática do retorno bancário, que não traz a taxa; (e) o desconto e os juros em moeda **não são variação cambial**, e o documento 101 os misturava.
- **Nenhuma resposta cria campo.** Mudam só texto de descrição e a regra 5 do documento 101 (Q101-8e).

## 2. A pergunta, a sua resposta e como li

> **Q101-8 (documento 101).** Confirma a leitura da baixa: quem baixa digita **na moeda do título** o valor baixado, o desconto e os juros, e digita a **taxa**; o ERP calcula o total pago em reais (`Valor_Pago_Reais`); `Valor_Baixado`, `Valor_Desconto` e `Valor_Juros_Multa` passam a ser **na moeda do título** quando o título é em moeda? *Recomendação: sim; toda leitura em reais desses campos passa a usar `Valor_Pago_Reais`.*

**Sua resposta (26/10/2026):** "Sim, quem baixa lança a taxa da moeda, com o contrato de câmbio." **Como leio:** sim à pergunta inteira. "Com o contrato de câmbio" é **a origem da taxa**: a do contrato fechado para aquele pagamento ou recebimento, o que já era a sua decisão da Q100-17 ("na baixa vale o contrato de câmbio, o valor efetivo"). Não li como pedido de cadastro de contratos de câmbio (o documento 100 o deixou fora; só há a referência da operação, ponto Q101-8a).

## 3. O que o dicionário já tem em `Mov_Titulo_Baixa`

| Campo | Regra hoje |
|---|---|
| `Valor_Baixado` | O valor liquidado, **na moeda do título** quando o título é em moeda; em reais nos demais. Pode ser menor que o saldo (baixa parcial) |
| `Valor_Desconto` | Desconto obtido (pagar) ou concedido (receber) na baixa, **na moeda do título** |
| `Valor_Juros_Multa` | Acréscimo por atraso, **na moeda do título** |
| `Taxa_Cambio` | A taxa do **fechamento do câmbio**, **digitada** por quem paga ou recebe (Q100-17). Sem contrato de câmbio, a que o operador digita (Q105-3). **Obrigatória** quando o título é em moeda; vazia nos demais. A série de cotações só serve de sugestão na tela. Nas baixas de encontro, a mesma taxa nas duas baixas (Q114-2). DDL: `numeric(15,8)` |
| `Valor_Pago_Reais` | (`Valor_Baixado` − `Valor_Desconto` + `Valor_Juros_Multa`) × `Taxa_Cambio`, arredondado pelas casas da moeda funcional. Calculado pelo ERP, guardado como snapshot. É o valor **bruto** da baixa em reais: o da variação cambial final e o do Y520 quando a base do tipo é `valor_bruto` |
| `Valor_Financeiro` | O dinheiro que de fato se movimenta, em reais: igual ao total da baixa em reais no pagamento e no recebimento; **zero** na baixa de tipo encontro. É o que o banco, a conciliação e o Y520 (base `valor_financeiro`) leem |
| Moeda | **Não há campo na baixa**: vale a moeda do título |

## 4. Como a baixa funciona

1. **Quem baixa digita**, na moeda do título, o valor baixado, o desconto e os juros, e a **taxa do contrato de câmbio**. Em baixa manual, quem digita é o operador do financeiro (`ID_Participante_Baixa`, obrigatório na baixa manual).
2. **O ERP calcula** `Valor_Pago_Reais` somando antes e multiplicando depois pela taxa, com **um só arredondamento** no fim, pelas casas da moeda funcional.
3. **A taxa sugerida** na tela vem da série marcada do par de moedas (a mesma do fechamento), na última cotação até a data da baixa. É **sugestão**: quem baixa troca pela do contrato, e o ERP não compara nem corrige.
4. **O saldo do título** cai pelo `Valor_Baixado` na moeda do título; o saldo em reais é sempre derivado (regra 1 do documento 101).
5. **A variação cambial realizada** é lançada em `Mov_Lote_Lancamento` com `Origem_Tipo` = `variacao_cambial` (regra 5 do documento 101): a diferença entre o valor contabilizado da parte quitada, na última taxa contabilizada, e o que saiu da empresa. Ver o ponto Q101-8e sobre o desconto e os juros.
6. **O Y520** (documento 100) lê o `Valor_Pago_Reais` ou o `Valor_Financeiro`, conforme a base do tipo da baixa, menos as retenções. A taxa do contrato é a que dá o valor do Y520.
7. **Estorno** da baixa devolve o valor na moeda ao saldo e estorna a variação (regra 8 do documento 101).

## 5. Exemplo (valores ilustrativos)

Título a pagar de **US$ 10.000**, contabilizado a 5,00; no fim do mês anterior o saldo de **US$ 7.000** estava contabilizado a **5,30** (R$ 37.100). Baixa do saldo, com **desconto de US$ 100** e **juros de US$ 50**, câmbio fechado a **5,25** (taxa do contrato).

| Item | Conta | Resultado |
|---|---|---|
| `Valor_Baixado` | US$ 7.000 | Saldo na moeda zera |
| `Valor_Desconto` e `Valor_Juros_Multa` | US$ 100 e US$ 50 | Pago em dólar: 7.000 − 100 + 50 = **US$ 6.950** |
| `Taxa_Cambio` (contrato) | 5,25 | |
| `Valor_Pago_Reais` e `Valor_Financeiro` | 6.950 × 5,25 | **R$ 36.487,50** (o que sai do banco; vai ao Y520) |
| Contabilizado da parte quitada | 7.000 × 5,30 | R$ 37.100,00 |
| Diferença | 37.100,00 − 36.487,50 | **R$ 612,50** |
| **Como separar a diferença (Q101-8e, lida como a sua resposta)** | Desconto convertido pela taxa da baixa: 100 × 5,25 = R$ 525,00 (ganho de desconto). Juros convertidos pela taxa da baixa: 50 × 5,25 = R$ 262,50 (despesa). Variação cambial sobre o valor baixado: 7.000 × (5,30 − 5,25) = **R$ 350,00** (ganho) | 525,00 − 262,50 + 350,00 = **612,50** ✓ |

*Se o desconto e os juros fossem convertidos pela taxa em que o saldo estava contabilizado (5,30), como eu tinha proposto, daria R$ 530,00, R$ 265,00 e variação de R$ 347,50. A sua resposta ("convertidos pela taxa de câmbio") eu leio como a taxa da baixa, a do contrato.*

Sem separar (como dizia o documento 101), os R$ 612,50 inteiros iriam para a variação cambial, e o desconto e os juros ficariam sem conta própria.

## 6. Os cinco pontos e as suas respostas (26/10/2026)

### Q101-8a. Número do contrato de câmbio: **respondida, sim**

Fica em `Referencia_Operacao` (código de 40, "número do contrato, da fatura ou do documento do exterior"), no título e na classificação da baixa (`Mov_Ecf_Operacao_Exterior`), só para o contador achar a operação; não vai para a ECF. **Sem campo novo.**

### Q101-8b. Conferência da taxa: **respondida, com uma leitura minha e uma pergunta nova**

**Sua resposta:** "Diferença neste caso tem que ser de 0,04 centavos para mais ou para menos, não fixar percentual."

**Como leio:**

- **Sai o aviso por percentual** que eu tinha proposto (partida de 10% contra a série). O erro de digitação da taxa passa a ser pego pela conferência contra o extrato.
- A conferência é a do **valor em reais** da baixa contra o extrato: o `Valor_Financeiro` calculado pode diferir do que o banco debitou em **até R$ 0,04, para mais ou para menos**. Li "0,04 centavos" como **R$ 0,04 (quatro centavos)**, e não 0,04 de um centavo (R$ 0,0004); **me diga se foi outro valor**.
- O valor de **0,04 é um parâmetro** do sistema, com esse valor de partida, e não uma constante do programa (regra do projeto para valores que podem mudar).

**Q101-8f, respondida em 26/10/2026:** "deixar em um campo de arredondamento". Ver a proposta do campo logo abaixo.

### Q101-8c. Baixa sem dinheiro: **respondida, contra a minha recomendação**

**Sua resposta:** "Tem que colocar a taxa de referência para baixar, neste caso não tem contrato de câmbio."

**Como leio:** a taxa continua **obrigatória em toda baixa de título em moeda**, inclusive a baixa sem dinheiro (perda, desconto sem pagamento). Como não há contrato de câmbio, a taxa é **uma taxa de referência** que quem baixa digita (com a série de cotações como sugestão, como na Q105-3). **Eu tinha recomendado o contrário** (taxa opcional); a sua resposta prevalece e **o dicionário já está assim** (obrigatória), só o texto de `Taxa_Cambio` passa a dizer "taxa de referência quando não há contrato". **Sem campo novo.**

**Q101-8g, respondida em 26/10/2026: sim.** Com a taxa de referência na baixa sem dinheiro, a diferença entre o valor contabilizado do saldo (na última taxa) e o valor pela taxa de referência é **variação cambial lançada na baixa**, como na baixa com dinheiro. Muda só o texto de `Valor_Pago_Reais` e a regra do lote; **não verifiquei** que valor em reais cada tipo sem dinheiro espera hoje.

### Q101-8d. Baixa automática: **respondida, com uma leitura minha**

**Sua resposta:** "Se não foi aprovado no banco o item ainda fica pendente, não tem baixa neste caso."

**Como leio:** sem a **aprovação do banco** (o pagamento ou o câmbio não confirmado no retorno), o item **continua pendente e não gera baixa**. Isso cobre também o caso que eu perguntei (retorno sem a taxa do contrato): sem taxa, não há baixa; o item fica pendente na **tela de consistência do retorno bancário**, que já existe, e quem baixa digita a taxa do contrato e dá andamento. A **área de inconsistências** (Q113-11, ainda sem resposta) passa a mostrar o item também, se for aprovada. Se você quis dizer só que o pagamento não aprovado pelo banco não baixa (e a falta da taxa é outro caso), me diga. **Sem campo novo.**

### Q101-8e. Desconto e juros em moeda: **respondida, com uma leitura minha**

**Sua resposta:** "Sim, são em moedas e depois convertidos na moeda da empresa, pela taxa de câmbio."

**Como leio:** o desconto e os juros ficam **na moeda do título** (como já está) e são **convertidos para reais pela taxa da baixa**, a do contrato (ou a de referência, Q101-8c). **Não são variação cambial.** A variação cambial realizada é a do **valor baixado**: `Valor_Baixado` × (taxa em que estava contabilizado − taxa da baixa). É o que mostra o exemplo da seção 5 (R$ 525,00 de desconto, R$ 262,50 de juros e R$ 350,00 de variação). **Diferença em relação à minha proposta:** eu tinha escrito "à taxa contabilizada"; você respondeu "pela taxa de câmbio", e eu leio a da baixa. **Muda a regra 5 do documento 101** (que misturava tudo na variação) e o texto de `Valor_Pago_Reais`. O contador confirma as contas de desconto e juros. **Sem campo novo.**

### Proposta do campo de arredondamento (Q101-8f)

Sua resposta, "deixar em um campo de arredondamento", escolhe guardar a diferença de até R$ 0,04 **num campo**, e não numa conta contábil (a opção B que eu tinha apresentado) nem só como aviso. Isso **cria 1 campo**, **aprovado por você em 26/10/2026 (Q101-8f1, D-N364)**:

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **Valor_Arredondamento_Com_Sinal** (em `Mov_Titulo_Baixa`) | *número, opcional, aceita sinal* | A diferença, em reais, entre o valor que o **banco movimentou** (o do extrato) e o `Valor_Financeiro` **calculado** pelo ERP, numa baixa de título **em moeda estrangeira com dinheiro**. Positivo quando o extrato mostra **mais** dinheiro que o calculado, nos dois sentidos (pagar e receber). O valor absoluto **não passa da tolerância** (parâmetro, R$ 0,04 de partida). Vazio quando não há diferença e nas baixas de título em reais. O nome leva o sufixo `Com_Sinal` pela regra D-N344. |

- **Conciliação:** compara o extrato com `Valor_Financeiro` + `Valor_Arredondamento_Com_Sinal`.
- **Y520:** a diferença **não entra** (centavos); o Y520 segue lendo `Valor_Pago_Reais` ou `Valor_Financeiro`, conforme o tipo da baixa.
- **Contagem, se aprovado:** 0 entidades e 1 campo (sobre a revisão 23: 922 entidades e 9.999 campos, sem somar o que já espera o "consolidar").

**Duas coisas que a sua resposta não fecha:**

- **Q101-8f2: acima da tolerância (sim, D-N364).** A baixa **não é confirmada** até alguém corrigir a taxa (o campo só aceita a diferença dentro da tolerância).
- **Q101-8f3: contabilização (sim, D-N364).** O campo guarda a diferença, e o razão do banco só fecha com o extrato porque **a diferença também é lançada** no lote da baixa. Recomendo lançar o valor do campo numa **conta de resultado parametrizada** (a conta é do contador), no mesmo lote da baixa. Se você quis só guardar o valor no campo, sem lançar, o razão do banco fica com a diferença de centavos contra o extrato.

## 7. O que muda no dicionário

| Resposta | Efeito |
|---|---|
| **Q101-8: sim** | Nada no dicionário. Sai a marca "confirmar" dos campos da baixa |
| Q101-8a | Só o texto de `Referencia_Operacao` (cita o contrato de câmbio) |
| Q101-8b | Parâmetro da tolerância (R$ 0,04 de partida) e regra da conciliação |
| **Q101-8f** | **1 campo novo** em `Mov_Titulo_Baixa` (`Valor_Arredondamento_Com_Sinal`), aprovado (Q101-8f1); a diferença é lançada no lote numa conta de resultado parametrizada (Q101-8f3); acima da tolerância a baixa não é confirmada (Q101-8f2) |
| Q101-8g | Só o texto de `Valor_Pago_Reais` e a regra do lote da baixa sem dinheiro |
| Q101-8c | Só o texto de `Taxa_Cambio` (taxa de referência quando não há contrato) |
| Q101-8d | Regra da baixa automática e da tela de consistência do retorno; sem campo |
| Q101-8e | Só o texto de `Valor_Pago_Reais`, `Valor_Desconto` e `Valor_Juros_Multa`, e a regra 5 do documento 101 |

## 8. Perguntas

| Nº | Pergunta | Situação |
|---|---|---|
| **Q101-8** | Confirma a leitura da baixa | **Respondida: sim** |
| **Q101-8a** | Número do contrato em `Referencia_Operacao` | **Respondida: sim** |
| **Q101-8b** | Conferência da taxa | **Respondida:** tolerância de R$ 0,04 (leitura minha), sem percentual |
| **Q101-8c** | Baixa sem dinheiro em moeda | **Respondida:** taxa de referência obrigatória |
| **Q101-8d** | Baixa automática sem aprovação do banco ou sem taxa | **Respondida:** item pendente, sem baixa |
| **Q101-8e** | Desconto e juros em moeda | **Respondida:** convertidos pela taxa da baixa, fora da variação |
| **Q101-8f** | Diferença de centavos contra o extrato | **Respondida:** "deixar em um campo de arredondamento" (D-N363) |
| **Q101-8f1** | Aprova o campo `Valor_Arredondamento_Com_Sinal` em `Mov_Titulo_Baixa`, como descrito acima? | **Respondida: sim** (D-N364) |
| **Q101-8f2** | Acima da tolerância a baixa não é confirmada até corrigir a taxa? | **Respondida: sim** (D-N364) |
| **Q101-8f3** | O valor do campo é lançado no lote da baixa numa conta de resultado parametrizada (para o razão do banco fechar com o extrato)? | **Respondida: sim** (D-N364); a conta de resultado é do contador (parâmetro) |
| **Q101-8g** | Na baixa sem dinheiro, a diferença para o valor pela taxa de referência é variação cambial? | **Respondida: sim** (D-N363) |

## 9. Limites

- Li o documento 101, o documento 105 (taxa sem contrato), o documento 100 e o dicionário na revisão 23. **Não executei** nada com dados.
- **Não verifiquei** as contas em que o lote da baixa lança desconto e juros, nem os valores em reais que os tipos sem dinheiro esperam (Q101-8g).
- As leituras de "0,04 centavos" (R$ 0,04), de "taxa de câmbio" (a da baixa) e de "não aprovado no banco" estão marcadas na seção 6.
- Os valores do exemplo são ilustrativos; confira a contabilização com o contador.

# Origem: documento 124

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q107-1 a Q107-6: a remessa internacional e o banco intermediário — Documento 124

> **Aprovado por Alberto em 27/10/2026 ("sim aprovo", D-N371, documento 14).** Li como sim às seis perguntas do documento 107 e aos sete pontos novos deste documento, inclusive o campo `Taxa_Cambio_Contrato_Previo` (+1 campo); se a aprovação era só de parte, diga qual. **Nada foi aplicado ao dicionário**: entra na revisão 25 depois do seu "consolidar" (929 entidades e 10.096 campos com o que já espera). Onde o texto abaixo diz "sem resposta", vale esta nota.

> *(Texto de antes da aprovação:)* **Sem resposta às Q107-1 a Q107-6 e nada aplicado.** O dicionário continua na **revisão 24** (925 entidades e 10.033 campos); a revisão 25 (928 entidades e 10.074 campos) ainda espera o seu "consolidar". Este documento **não substitui** o documento 107: mostra como a remessa ao exterior funciona de ponta a ponta com o que já foi decidido **depois** dele (revisões 21 a 24) e traz **sete pontos novos** (Q107-1a a Q107-6a) que achei ao detalhar. Onde o documento 107 e este divergem, vale este, se você aprovar.

*Detalhamento pedido por Alberto em 27/10/2026 ("detalhar Q107-1 a Q107-6"). As leituras de norma, de prática bancária e de contabilidade são minhas e **não foram conferidas** no texto oficial nem com o banco do cliente.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A proposta continua a mesma:** 1 entidade nova (`Mov_Remessa_Bancaria_Item_Exterior`, uma linha por item de remessa que vai ao exterior), 3 campos no dado bancário do fornecedor (banco intermediário) e 3 campos no retorno do banco (contrato de câmbio, taxa e valor em reais). Total **1 entidade e 21 campos**, mais 1 valor novo em `Forma_Lancamento` (`transferencia_internacional`).
- **O que mudou desde o documento 107** (seção 3): o documento 107 foi escrito em 22/10/2026, antes das decisões sobre a baixa em moeda (revisões 21 a 24). Duas regras dele precisam de ajuste: **o valor em reais do retorno não vira `Valor_Pago_Reais`** (que é calculado pelo ERP; o valor do retorno serve para **conferir** contra o extrato, com a tolerância de R$ 0,04), e a ordem só existe quando **o banco do favorecido está no exterior**, e não sempre que o participante é não residente.
- **Sete pontos novos**, todos com recomendação: um campo opcional a mais na ordem (taxa do contrato fechado antes), a ordem ao exterior numa remessa só dela, a conferência do valor em reais contra o extrato, o que entra no valor em reais do retorno, quando a ordem existe, a sugestão de `Responsavel_Tarifas` pelo histórico, e a trava da natureza do título depois que a ordem sai.
- **Contagem se tudo for aprovado como recomendo:** 1 entidade e **22 campos** (os 21 do documento 107 mais 1 do ponto Q107-1a). Sobre a revisão 24: **926 entidades e 10.055 campos**; somada à revisão 25 prevista: **929 entidades e 10.096 campos** (os totais do documento 107, 921 e 9.992, partiam da revisão 20 e estão superados).

## 2. As perguntas do documento 107 e a situação

| Nº | Pergunta | Recomendação do documento 107 | Situação |
|---|---|---|---|
| **Q107-1** | A ordem ao exterior fica numa **entidade própria**, uma linha por item de remessa (15 campos)? | Sim | Sem resposta |
| **Q107-2** | O **retorno** traz o contrato de câmbio, a taxa e o valor em reais (3 campos), e a baixa automática os usa, com o operador podendo corrigir? | Sim | Sem resposta; **ajustada** na seção 5 |
| **Q107-3** | A **forma do Y520** é deduzida da moeda da ordem e confirmada na tela ao gerar a remessa? | Sim; o contador confirma as formas 1 e 2 | Sem resposta; **ajustada** na seção 5 |
| **Q107-4** | `Responsavel_Tarifas` é **obrigatório e sem valor padrão** do ERP? | Sim | Sem resposta |
| **Q107-5** | O **banco intermediário** fica só no dado bancário do **fornecedor** e na ordem? | Sim | Sem resposta |
| **Q107-6** | A **natureza do câmbio** da ordem é sempre a do título? | Sim | Sem resposta; **ponto novo** (Q107-6a) |

## 3. O que mudou desde o documento 107

| Tema | O documento 107 dizia | O que vale hoje | Efeito |
|---|---|---|---|
| **Valor em reais na baixa automática** (regra 4) | A baixa copia `Taxa_Cambio_Ocorrencia` e `Valor_Reais_Ocorrencia` para `Taxa_Cambio` e `Valor_Pago_Reais` | `Valor_Pago_Reais` é **calculado** pelo ERP, com um só arredondamento: (valor baixado − desconto + juros) × taxa. O dinheiro que o banco movimentou é conferido contra `Valor_Financeiro`; a diferença de até **R$ 0,04** fica em `Valor_Arredondamento_Com_Sinal`; acima disso a baixa **não é confirmada** (documento 121, Q101-8b e Q101-8f; revisão 24) | **Muda a regra 4**: só a **taxa** é copiada; o valor em reais do retorno é **conferência** (ponto Q107-2a) |
| **Retorno sem a taxa** (regra 5) | A baixa fica "pendente de taxa" e nada trava o retorno | Sem aprovação do banco ou sem a taxa do contrato, o item **fica pendente e não gera baixa** (Q101-8d). A área de inconsistências (`Mov_Processo_Inconsistencia`, Q113-11, aprovada; entra na revisão 25) passa a mostrá-lo | Igual na substância; o texto diz "sem baixa" |
| **Quando a natureza é obrigatória** | Obrigatória na entrada do título de não residente (Q103-2) | Vale para pagamento ou recebimento com não residente, **inclusive em reais** (Q103-10) | A ordem sempre tem natureza a copiar |
| **Forma do Y520** | Deduzida da moeda da ordem | Há **três fontes** da forma: conta da empresa no exterior (formas 4 e 5, documento 106), forma prevista no título e histórico do participante, além da ordem | Falta a **ordem de precedência** (ponto Q107-3a) |
| **Data do Y520** | Não tratada | É a `Data_Ocorrencia` do retorno ligado à baixa (Q111-1) | Na ordem ao exterior, é a data em que o banco registra o câmbio e a saída do dinheiro |
| **Contagem** | 921 entidades e 9.992 campos (base: revisão 20) | Revisão 24: 925 entidades e 10.033 campos | Atualizada na seção 6 |

## 4. Como funciona, passo a passo

1. **Título.** O fornecedor do exterior é participante não residente. O título nasce em moeda estrangeira, com a natureza da operação (obrigatória) e a taxa estimada (documento 119). O dado bancário do fornecedor traz banco (SWIFT), IBAN, roteamento e, se houver, o banco intermediário (documento 106 e seção 4.2 do documento 107).
2. **Remessa.** O financeiro inclui o título numa remessa de pagamento. Como o banco do favorecido está **no exterior**, o item sai com `Forma_Lancamento` = `transferencia_internacional` e o ERP exige a **ordem ao exterior** (a linha da entidade nova). A tela mostra: moeda e valor da ordem, banco, SWIFT, IBAN, intermediário, **natureza** (copiada do título), **forma do Y520** (deduzida) e `Responsavel_Tarifas` (a escolher). Gerar a remessa é "o momento do pagamento" (Q103-8): sem forma, natureza e responsável pelas tarifas, a remessa não é gerada.
3. **Banco.** O ERP **não envia mensagem SWIFT**: o banco executa a ordem, fecha o câmbio e devolve o retorno. O plugin do banco traduz o que o ERP guarda para o que o banco aceita (arquivo, API ou portal; o canal real **não verifiquei**, seção 9).
4. **Retorno.** Traz, na ocorrência aceita: o **número do contrato de câmbio**, a **taxa do contrato** e o **valor em reais debitado pelo câmbio**. O IOF e as tarifas, quando vêm, entram nos campos que já existem.
5. **Baixa automática.** Nasce do retorno aceito: `Valor_Baixado` na moeda do título, `Taxa_Cambio` = taxa do retorno, `Valor_Pago_Reais` **calculado**. O ERP confere o valor em reais do retorno contra `Valor_Financeiro`: até R$ 0,04 de diferença fica em `Valor_Arredondamento_Com_Sinal`; acima, o item fica pendente na área de inconsistências até alguém corrigir a taxa.
6. **Y520.** A classificação nasce `classificada` com a **forma** e a **natureza** da ordem e a referência = número do contrato (documento 100, regras 1 e 10). A data é a da ocorrência do retorno.
7. **Variação cambial.** Lançada no lote da baixa, como no documento 121: a diferença entre o saldo contabilizado (última taxa) e o valor pela taxa do contrato.

### Exemplo (valores ilustrativos)

Título a pagar de **US$ 8.000,00** a um fornecedor na Alemanha, contabilizado na última taxa a **5,10** (R$ 40.800,00). Ordem gerada em 10/11, com `Responsavel_Tarifas` = dividido. O banco fecha o câmbio a **5,19876543** (taxa com 8 casas).

| Passo | Conta | Resultado |
|---|---|---|
| Ordem (`Mov_Remessa_Bancaria_Item_Exterior`) | Moeda US$; valor US$ 8.000,00; natureza copiada do título; SWIFT, IBAN e país do banco; tarifas = dividido | Linha única do item |
| Retorno | Contrato nº (informado pelo banco); taxa 5,19876543; valor do câmbio em reais **R$ 41.590,13** | |
| `Valor_Pago_Reais` (calculado) | 8.000 × 5,19876543 = 41.590,12344, arredondado | **R$ 41.590,12** |
| Conferência com o extrato | 41.590,13 − 41.590,12 | **+ R$ 0,01**, dentro da tolerância: grava `Valor_Arredondamento_Com_Sinal` = +0,01 e a baixa é confirmada |
| Variação cambial | 41.590,12 − 40.800,00 | **R$ 790,12** (perda, lançada no lote) |
| Y520 | Valor = R$ 41.590,12 (sem retenção neste exemplo); forma 1; natureza e referência da ordem | A diferença de R$ 0,01 **não entra** |

**Se a taxa viesse errada** (por exemplo, 5,1987 em vez de 5,19876543): 8.000 × 5,1987 = R$ 41.589,60; a diferença para o extrato é de R$ 0,53, **acima de R$ 0,04**: a baixa **não é confirmada** e o item fica pendente até a taxa ser corrigida.

**O que "dividido" quer dizer** (fonte na seção 9): a fonte diz só que a tarifa é dividida entre as duas partes. A minha leitura é que o remetente paga a tarifa do banco dele e o favorecido arca com as do lado dele, recebendo o valor líquido; "remetente" paga todas e "favorecido" arca com todas. O ERP **só registra a escolha**; o efeito no valor que o fornecedor recebe é do banco.

## 5. As seis perguntas, uma a uma

### Q107-1. Entidade própria para a ordem ao exterior

**O que decide:** onde ficam SWIFT, IBAN, roteamento, país, natureza, tarifas e intermediário da ordem.

| Opção | Como fica | Efeito |
|---|---|---|
| **A (recomendada)** | Entidade nova, uma linha por item de remessa ao exterior, 15 campos | O item de remessa (33 campos, quase todos "só quando cobrança" ou "só quando pagamento") não ganha mais 15 campos opcionais; a regra "o item ao exterior exige a linha" fica explícita |
| **B** | 15 campos opcionais direto no item | Menos uma tabela, mas o item passa a 48 campos, e a maioria fica vazia em todo pagamento nacional |

**Os 15 campos e de onde vêm** (cópia do que foi transmitido, como já é no item):

| Campo | Origem da cópia |
|---|---|
| `ID_Item_Remessa` (única), `ID_Moeda` | O item; a moeda do título |
| `ID_Natureza_Operacao_Cambial` | O título (Q107-6) |
| `Codigo_Swift_Favorecido`, `Nome_Banco_Favorecido`, `ID_Pais_Banco_Favorecido` | `Cad_Instituicao_Financeira` do banco do favorecido |
| `Iban_Favorecido`, `Codigo_Roteamento_Favorecido` | `Cad_Participante_Dados_Bancarios` |
| `Endereco_Favorecido` | O endereço do participante, em texto único |
| `Responsavel_Tarifas` | Escolhido ao gerar (Q107-4) |
| `Codigo_Swift_Intermediario`, `Codigo_Roteamento_Intermediario`, `Conta_Intermediaria` | O dado bancário do fornecedor (Q107-5) |
| `Numero_Contrato_Cambio_Previo` | Digitado, só quando o câmbio foi fechado antes da ordem |

**Esclarecimento sem campo novo:** no item da ordem ao exterior, `Codigo_Banco_Favorecido` (3 posições, código de compensação brasileiro) fica **vazio**, porque banco estrangeiro não tem esse código; `Agencia_Favorecido` e `Conta_Favorecido` (até 5 e até 20) recebem a cópia do dado bancário quando existirem, e o **IBAN** fica na ordem. A validação do documento 107 ("IBAN ou número da conta") continua: o número da conta é o `Conta_Favorecido` do item.

#### Q107-1a. Taxa do contrato fechado antes da ordem (ponto novo)

O documento 107 diz (regra 6) que a taxa **não é conhecida na geração da remessa**, porque o câmbio fecha na execução. Mas a ordem tem o campo `Numero_Contrato_Cambio_Previo`: quando **há contrato fechado antes**, a taxa **já é conhecida** na geração. Proposta: **1 campo opcional** na ordem.

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **Taxa_Cambio_Contrato_Previo** | *número, opcional, 8 casas* | A taxa do contrato fechado antes, junto de `Numero_Contrato_Cambio_Previo` (obrigatório quando este está preenchido). Serve de **taxa sugerida** na baixa quando o retorno não a traz; quando o retorno traz a taxa, **vale a do retorno** |

**Por que recomendo:** a Q101-8d manda o item ficar pendente quando falta a taxa; com contrato fechado antes, o financeiro já tem a taxa e não precisaria digitá-la de novo. **Se não entrar**, o financeiro digita a taxa na área de inconsistências, como no caso geral.

#### Q107-1b. A ordem ao exterior vai numa remessa só dela (ponto novo)

`Valor_Principal_Remessa` do item passa a estar na **moeda da ordem**; os demais itens do cabeçalho estão em reais, e o cabeçalho (`Mov_Remessa_Bancaria`) não guarda total, mas qualquer soma de remessa **misturaria moedas**. O canal e o layout da ordem ao exterior também podem ser outros (seção 9). **Recomendo a regra:** uma remessa de pagamento tem **só itens ao exterior** ou **só itens nacionais**, e a conta de origem da remessa ao exterior é uma conta **em banco brasileiro** (as formas 4 e 5 não passam por remessa; documento 107, seção 6). **Sem campo novo.**

### Q107-2. O retorno traz contrato, taxa e valor em reais

**O que decide:** que dados do câmbio voltam do banco e o que a baixa automática faz com eles.

| Campo do retorno | Regra |
|---|---|
| `Numero_Contrato_Cambio` | Vai para `Referencia_Operacao` da classificação do Y520 (Q101-8a). O título já pode ter o seu próprio, digitado na entrada |
| `Taxa_Cambio_Ocorrencia` | Copiada para `Taxa_Cambio` da baixa (a do contrato, Q100-17 e Q101-8) |
| `Valor_Reais_Ocorrencia` | **Conferência**, não cópia (ponto Q107-2a) |
| `Valor_Total_Ocorrencia` (existente) | Fica **na moeda da ordem** quando o item tem ordem ao exterior; a moeda vem da ordem (o item de retorno não tem campo de moeda) |

#### Q107-2a. O valor em reais do retorno confere, não vira `Valor_Pago_Reais` (ponto novo)

O documento 107 mandava copiar `Valor_Reais_Ocorrencia` para `Valor_Pago_Reais`. Hoje esse campo é **calculado** (um só arredondamento no fim) e o dinheiro que o banco movimentou é conferido contra `Valor_Financeiro` (documento 121). **Recomendo:** `Valor_Reais_Ocorrencia` entra na **conferência**: diferença até R$ 0,04, para mais ou para menos, vai para `Valor_Arredondamento_Com_Sinal`; acima, a baixa **não é confirmada** e o item fica pendente (Q101-8f2). Como `Valor_Pago_Reais` não é digitado, "o operador pode corrigir o valor em reais" do documento 107 **cai**: corrige-se só a **taxa**, com motivo. **Sem campo novo; muda o texto do campo e a regra 4 do documento 107.**

#### Q107-2b. O que o valor em reais do retorno inclui (ponto novo)

O banco debita da empresa o **câmbio** e, em geral, também **IOF** e **tarifas**. O Y520 trabalha com o total do **pagamento feito** (documento 100, regra 2), e o retorno já tem `Valor_IOF_Ocorrencia`. **Recomendo:** `Valor_Reais_Ocorrencia` é **só o valor do câmbio** (moeda × taxa), **sem IOF nem tarifas**; senão a conferência da Q107-2a falharia em toda ordem com IOF. Se o banco devolver só o **total debitado**, o operador separa na área de inconsistências. O tratamento contábil da tarifa e do IOF continua do contador (documento 107, regra 8).

**Fora das perguntas (sem campo, sem decisão):** se o banco do exterior **devolve** a ordem depois de aceita, o operador **estorna a baixa** pelo estorno que já existe (regra 8 do documento 101) e a ordem nova é outro item.

### Q107-3. A forma do Y520 é deduzida e confirmada

**O que decide:** como o ERP sugere a forma ao gerar a remessa. Hoje a forma é obrigatória na baixa e confirmada no momento do pagamento (Q103-8); a dedução só **sugere**.

#### Q107-3a. Quando a ordem existe e qual sugestão vale (ponto novo)

**1) Quando existe a ordem.** O documento 107 (regra 1) a exigia para favorecido **não residente**. Mas um título **em reais** de não residente pode ser pago por TED ou Pix a uma conta do não residente **em banco no Brasil** (a Res. BCB 277 trata de contas de não residentes; seção 9): aí não há SWIFT, banco nem país no exterior. **Recomendo:** a ordem existe **somente quando o banco do favorecido está no exterior** (`Cad_Instituicao_Financeira.ID_Pais` diferente do Brasil); o item passa a `transferencia_internacional` por isso. Pagamento a conta de não residente em banco brasileiro segue como **item nacional** (TED ou Pix), com natureza e forma no Y520 do mesmo jeito.

**2) Ordem de precedência da forma sugerida** (a tela sempre deixa trocar, com confirmação):

| Ordem | Fonte | Forma sugerida |
|---|---|---|
| 1ª | Conta da empresa **no exterior** (documento 106, seção 5) | 4 (recebimento) ou 5 (pagamento). Não passa por remessa |
| 2ª | A **ordem ao exterior** (esta) | **1** se a ordem é em moeda estrangeira; **2** se é em reais |
| 3ª | `Forma_Pagamento_Exterior_Prevista` do título | A prevista |
| 4ª | Histórico do mesmo participante e tipo | A última classificada |

**O contador confirma** que ordem em reais para banco no exterior é a forma 2; pelo quadro do manual da ECF que li (documento 88), a forma 2 é "transferência internacional em reais", mas **não conferi como o banco a executa**.

### Q107-4. `Responsavel_Tarifas` obrigatório e sem valor padrão

**O que decide:** quem escolhe o responsável pelas tarifas e se o ERP preenche algo sozinho.

Os três valores do campo (`remetente`, `dividido`, `favorecido`) correspondem aos códigos SWIFT **OUR**, **SHA** e **BEN**. Na mensagem de pagamento em formato ISO 20022, o mesmo campo usa **DEBT**, **SHAR** e **CRED**, nessa ordem, no pagamento (fonte na seção 9). **O ERP guarda o valor em português e o plugin de cada banco faz a tradução**; não acrescento valor sem saber o canal.

#### Q107-4a. Sugestão pelo histórico (ponto novo)

Você decidiu na Q102-6 que a sugestão da natureza vem da **base de conhecimento** que o sistema gera, e não de um padrão. **Recomendo o mesmo aqui:** o ERP **sugere** o responsável da **última ordem confirmada do mesmo participante**, quando houver, e o operador **confirma** a cada ordem (continua obrigatório, e sem histórico a tela vem vazia). Isso respeita "sem valor padrão do ERP". **Sem campo novo**: o histórico são as próprias ordens anteriores. **Alternativa:** um campo no cadastro do fornecedor com o responsável habitual (1 campo); não recomendo, porque duplica o histórico e envelhece.

### Q107-5. Banco intermediário só no fornecedor e na ordem

**O que decide:** onde o intermediário é guardado.

| Onde | O que entra |
|---|---|
| `Cad_Participante_Dados_Bancarios` (3 campos novos) | `ID_Instituicao_Intermediaria` (referência, opcional), `Codigo_Roteamento_Intermediario`, `Conta_Intermediaria`. O cadastro é versionado, e o histórico de mudança do intermediário fica nas versões |
| `Mov_Remessa_Bancaria_Item_Exterior` (3 campos, já contados nos 15) | A **cópia**: `Codigo_Swift_Intermediario`, `Codigo_Roteamento_Intermediario`, `Conta_Intermediaria` |
| Conta bancária **da empresa** | **Nada.** O intermediário da empresa só serviria para uma instrução de recebimento, que está fora (documento 107, seção 7) |

**Limite:** **um** banco intermediário por dado bancário. Se algum fornecedor exigir mais de um, **não está coberto**; **não verifiquei** se isso ocorre em pagamento de empresa. O banco intermediário é uma instituição de `Cad_Instituicao_Financeira` (país diferente do Brasil, SWIFT obrigatório), cadastrada uma vez.

### Q107-6. A natureza da ordem é sempre a do título

**O que decide:** de onde vem a natureza da ordem e se pode mudar na remessa.

**Recomendação mantida:** a ordem **copia** a natureza do título e **não a altera**; para mudar, corrige-se o título. A natureza **tem de ir na ordem** porque a classificação da operação em cada natureza é responsabilidade do cliente e o banco a registra no contrato de câmbio (fonte na seção 9; a página que li está marcada como desatualizada).

#### Q107-6a. Trocar a natureza do título depois que a ordem saiu (ponto novo)

A ordem é **cópia do que foi enviado**; se a natureza do título muda depois, a ordem e o título **divergem**, e o Y520 nasce da ordem na baixa automática. **Recomendo:** **bloquear** a troca da natureza do título enquanto houver ordem gerada e **não rejeitada**; para trocar, a ordem é cancelada e refeita. A correção **posterior** à baixa continua do contador, na classificação (`Eh_Corrigido_Contador`), que não mexe na ordem. **Sem campo novo.**

## 6. O que muda no dicionário

| Resposta | Efeito | Campos |
|---|---|---|
| **Q107-1: sim** | Entidade `Mov_Remessa_Bancaria_Item_Exterior` com os 15 campos da seção 5; texto de `Valor_Principal_Remessa` (na moeda da ordem quando há ordem) e de `Codigo_Banco_Favorecido` (vazio na ordem ao exterior) | **+1 entidade, +15** |
| Q107-1a | `Taxa_Cambio_Contrato_Previo` na ordem | **+1** |
| Q107-1b | Regra da remessa (só itens ao exterior ou só nacionais; conta de origem no Brasil); sem campo | 0 |
| **Q107-2: sim** | 3 campos em `Mov_Retorno_Bancario_Item` (`Numero_Contrato_Cambio`, `Taxa_Cambio_Ocorrencia`, `Valor_Reais_Ocorrencia`); texto de `Valor_Total_Ocorrencia` (moeda da ordem); regra da baixa automática | **+3** |
| Q107-2a, Q107-2b | Texto de `Valor_Reais_Ocorrencia` e de `Valor_Arredondamento_Com_Sinal`; regra 4 do documento 107 substituída | 0 |
| **Q107-3: sim** | 1 valor novo em `Forma_Lancamento`; regra de sugestão da forma (precedência) | 0 |
| Q107-3a | Quando a ordem existe (banco do favorecido no exterior) e a precedência | 0 |
| **Q107-4: sim** | `Responsavel_Tarifas` (já contado nos 15); Q107-4a é regra de tela | 0 |
| **Q107-5: sim** | 3 campos em `Cad_Participante_Dados_Bancarios` | **+3** |
| **Q107-6: sim** | Natureza copiada; Q107-6a: trava de alteração do título | 0 |

**Contagem** (sobre a revisão 24: 925 entidades e 10.033 campos):

| Cenário | Entidades | Campos |
|---|---|---|
| Documento 107 como escrito (Q107-1, 2, 5) | +1 | +21 → **926 e 10.054** |
| Com a Q107-1a (recomendada) | +1 | +22 → **926 e 10.055** |
| Somado à revisão 25 prevista (928 e 10.074) | | **929 e 10.096** (com Q107-1a) |

A consolidação precisa varrer quem lê as entidades alteradas (remessa e retorno por arquivo CNAB e por API) e o texto da Tesouraria (documento 09, seção 6). O ER ganha 1 entidade com 4 relações (item de remessa, moeda, natureza e país do banco) e 1 relação nova em `Cad_Participante_Dados_Bancarios` (a instituição intermediária).

## 7. Perguntas

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q107-1** a **Q107-6** | As seis do documento 107 (seção 2 acima), com os ajustes das seções 3 e 5 | Sim às seis |
| **Q107-1a** | Entra o campo `Taxa_Cambio_Contrato_Previo` (opcional) na ordem, sugerida na baixa quando o retorno não traz a taxa? | Sim |
| **Q107-1b** | A remessa com ordem ao exterior só tem itens ao exterior e sai de conta em banco brasileiro? | Sim |
| **Q107-2a** | `Valor_Reais_Ocorrencia` só **confere** com o extrato (tolerância de R$ 0,04, acima disso a baixa não confirma) e `Valor_Pago_Reais` continua **calculado**; corrige-se só a taxa? | Sim |
| **Q107-2b** | `Valor_Reais_Ocorrencia` é **só o câmbio**, sem IOF nem tarifas? | Sim |
| **Q107-3a** | A ordem só existe quando o **banco do favorecido está no exterior**, e a forma sugerida segue a precedência da seção 5 (conta no exterior, ordem, forma prevista, histórico)? | Sim |
| **Q107-4a** | O ERP **sugere** o responsável pelas tarifas pela última ordem do participante, e o operador **confirma** sempre? | Sim |
| **Q107-6a** | A natureza do título **não pode ser trocada** depois que a ordem sai e não é rejeitada? | Sim |

**Para o contador e para o banco** (fora do desenho; se algum for relevante, vira pergunta depois):

- O **canal** da ordem ao exterior de cada banco do cliente (arquivo, API ou portal).
- Se a **lista de naturezas** que o banco usa no contrato de câmbio é **a mesma** do Y520 (`Cad_Natureza_Operacao_Cambial`, vinda da tabela da ECF). **Não verifiquei**; se forem listas diferentes, o ERP precisaria de um de-para.
- A forma 2 para ordem em reais ao exterior.
- O tratamento contábil da **tarifa** e do **IOF** do câmbio, e o efeito do `Responsavel_Tarifas` no valor que chega ao fornecedor sobre o "total do pagamento feito" do Y520 (o ERP não sabe quanto o banco do favorecido descontou).
- Se algum documento da operação de câmbio (fatura, contrato) precisa ser guardado.

## 8. Pontos que o desenho não faz

- O ERP **não envia SWIFT** nem cadastra contrato de câmbio (só a referência).
- Não há **instrução de recebimento** nem **limite e fracionamento** (documentos 104 e 107).
- Não há campo de **tarifa de câmbio**: tarifa e IOF vêm pelos campos do retorno que já existem.
- Não há **mais de um intermediário**.

## 9. Limites do que li

- Li o documento 107, o dicionário na revisão 24 (remessa, retorno, dados bancários, instituição, conta, título, baixa e classificação do Y520), os documentos 100, 103, 105, 106, 119, 121 e 123 e o histórico.
- **Tarifas.** O significado de OUR, SHA e BEN e a correspondência com os códigos DEBT, SHAR e CRED vêm da [página de documentação da Modern Treasury sobre o responsável pelas tarifas](https://docs.moderntreasury.com/payments/docs/charge-bearer), um fornecedor de pagamentos, e **não da especificação** da mensagem, que **não li**. A página diz que a correspondência é inferida das duas tabelas dela, e que **no ISO 20022 o código muda conforme a direção** (crédito ou débito); usei só a direção de pagamento.
- **Bancos.** A [página do Bradesco sobre ordem de pagamento ao exterior](https://banco.bradesco/html/corporate/solucoes-integradas/comercio-exterior/servicos-on-line/emissao-ordem-pagamento.shtm) descreve um canal online para pessoa física com limite baixo, e diz que contrato e ordem só se concluem após conferência e registro no Banco Central; não trata de empresa, de arquivo, de API nem de intermediário. A [página do Santander](https://www.santander.com.br/comercio-exterior-e-cambio/servicos-internacionais/ordem-de-pagamento-internacional) diz que a contratação é com o gerente e não lista dados, tarifas nem intermediário. **O canal real de cada banco do cliente continua a confirmar.**
- **Norma.** O resumo da [Res. BCB 277 no site Okai](https://okai.com.br/artigo/novidades-da-resolucao-277-do-banco-central-que-trata-da-regulamentacao-do-cambio-no-brasil) diz que o contrato de câmbio passa a ter formato livre com informações mínimas, e que a classificação da natureza é responsabilidade do cliente; a própria página está **marcada como desatualizada** e lista resoluções posteriores que alteraram a norma. **Não li o texto oficial.**
- Nada foi validado pelo contador nem testado com banco.

# Origem: documento 129

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Conversão do Word (o «# Sumário» vazio do início foi retirado; as tabelas ficam com o espaçamento do conversor). Data da origem (linha de autoria): Outubro de 2026.*

## O indicador do identificador da instituição financeira e da conta bancária (resposta da Q108-1) — Documento 129

> **Versão 5 (28/10/2026): a Q129-2 foi esclarecida por você (o país fica sempre na regra, junto com o indicador); nenhuma mudança no dicionário.** Versão 4 (27/10/2026): todas as perguntas do documento foram respondidas (Q129-1 a Q129-8); nada foi aplicado ao dicionário.\*\* Ele continua na **revisão 24** (925 entidades e 10.033 campos). Com os **três campos aprovados** (`Tipo_Identificador` na instituição, `Tipo_Identificador_Conta` na conta e no dado bancário do fornecedor), a revisão 25 prevê **929 entidades e 10.102 campos**; com as propostas pendentes dos documentos 127 e 128, **930 e 10.118** (931 e 10.128 com a Q125-1). **Não há pergunta aberta neste documento.**

*Documento pedido pela sua resposta à Q108-1 (“no caso de não ter o ISPB usar o BIC/SWIFT, só precisa ter um indicador se é ispb ou bic/swift”) e pelo complemento seguinte (“e na conta bancária tem um equivalente que é o IBAN”). Estende os documentos 106 e 108.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Versão 2, as suas respostas:** **Q129-1: sim** (leitura A e o mesmo desenho na conta); **Q129-2: “deixar ainda o país na regra”**; **Q129-3: sim**; **Q129-4: sim** (o dado bancário do fornecedor também recebe o indicador, contra a minha recomendação). A frase da Q129-2 aceita mais de uma leitura; adoto a de que **a regra passa a combinar país e indicador**, e não a de que o indicador substitui o país (seção 2.1). **Versão 3:** **Q129-5** respondida (a instituição brasileira pode ter **ISPB e BIC/SWIFT ao mesmo tempo**, em **campos diferentes**); o que ela não cobre ficou na **Q129-7**. **Complemento:** “a conta pode ser o equivalente ao IBAN” (lido como o mesmo para a conta: agência/número e IBAN em campos diferentes, podendo coexistir, inclusive no Brasil). **Versão 4:** Q129-6 (sim), Q129-7c (“sim, olha o Código ISPB”) e Q129-8 (sim) respondidas; nenhuma pergunta aberta.
- **A resposta, como li:** a instituição financeira é identificada pelo **ISPB**; **quando não tem ISPB**, pelo **BIC/SWIFT**; e basta **um indicador** que diga qual dos dois é. Proponho esse indicador como **1 campo** (`Tipo_Identificador`, valores `ispb` e `bic_swift`) em `Cad_Instituicao_Financeira`, **sem entidade nova** e sem mexer nos dois códigos que já existem (seção 4).
- **O que o indicador resolve:** hoje o dicionário deduz qual código é obrigatório **pelo país** da instituição (ISPB se Brasil, SWIFT se não). Com o indicador, a regra passa a ser **explícita** e vale também para o caso de uma instituição que está no Brasil e **não tem ISPB** (se existir).
- **O que a sua resposta não diz:** (a) se **continuam** os dois campos de código ou se vira **um código só** com o indicador (leitura B, seção 5, que **não recomendo**); (b) o que fazer com a **unicidade** da Q108-1 (a camada de integração impedir duplicidade), que li como **mantida** para o código que o indicador aponta.
- **Complemento sobre a conta bancária:** li como o **mesmo desenho na conta**: o **IBAN** faz, para a conta, o papel que o **SWIFT** faz para a instituição (agência e número, ou o IBAN), com **um indicador** (`Tipo_Identificador_Conta`, seção 4.2).
- **Custo:** **+2 campos** (um na instituição, um na conta), nenhuma entidade (seção 6).

## 2. Resposta e como li

| Pergunta                          | Sua resposta                                                                                     | Como li                                                                                                                                                                                                                                                                                                                                                                                                                                            | O que entra                                                      |
|-----------------------------------|--------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| **Q108-1**                        | “No caso de não ter o ISPB usar o BIC/SWIFT, só precisa ter um indicador se é ispb ou bic/swift” | **Leitura A (a que adoto):** a identidade da instituição é o ISPB, ou o SWIFT quando não há ISPB; um **indicador** diz qual dos dois **é o identificador** daquela instituição; os campos `Codigo_Ispb` e `Codigo_Swift` **continuam** como estão. **Leitura B:** um **único campo de código** e o indicador do seu tipo. A frase aceita as duas; escolho a A porque **não retira** campo já consolidado nem o SWIFT de banco brasileiro (seção 5) | **+1 campo** (`Tipo_Identificador`), a confirmar na Q129-1       |
| **Complemento**                   | “E na conta bancária tem um equivalente que é o IBAN”                                            | Em `Cad_Conta_Bancaria`, a conta é identificada por **agência e número** ou, **quando não há**, pelo **IBAN**; o mesmo indicador, agora **da conta**. Li como **resposta de desenho** (a conta ganha o indicador), não como pergunta                                                                                                                                                                                                               | **+1 campo** (`Tipo_Identificador_Conta`), a confirmar na Q129-1 |
| **Q108-1** (a parte da unicidade) | Não disse                                                                                        | A proposta do documento 38 era **a camada de integração impedir** duas instituições com o mesmo ISPB (Brasil) ou o mesmo SWIFT (exterior), porque o gerador do DDL não aceita índice único condicional. **Leio** que ela **continua**, agora com o indicador dizendo qual código vale (Q129-3)                                                                                                                                                     | Texto de regra                                                   |

### 2.1 Respostas da versão 2

| Pergunta                                      | Sua resposta                                                                                                                   | Como li                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | O que entra                                                                                    |
|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| **Q129-1**                                    | “sim”                                                                                                                          | Leitura A (os dois códigos continuam) e o mesmo desenho na conta                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | `Tipo_Identificador` e `Tipo_Identificador_Conta` (**+2 campos**, vistos nas seções 4.1 e 4.2) |
| **Q129-2**                                    | “Deixar ainda o país na regra”; esclarecimento de 28/10/2026: “Sim tem o Código do banco, mas deixar sempre o país nas regras” | **Esclarecida em 28/10/2026: vale a leitura 2.** (Texto da ambiguidade original:) Leitura 1: a regra de hoje (por país) fica **como está** e o indicador se **soma** a ela. Leitura 2 (a que adoto): a obrigatoriedade passa a depender **do país e do indicador juntos**, com a mesma lógica de hoje para o Brasil e o exterior, e o indicador abrindo a exceção que você descreveu na Q108-1 (no Brasil, sem ISPB, vale o SWIFT). A leitura 1 impediria essa exceção, pois o ISPB seguiria obrigatório no Brasil                                              | Texto de regra (tabelas das seções 4.1 e 4.2); os casos que não combinam: **Q129-5**           |
| **Q129-5**                                    | “Uma instituição brasileira pode ter o ISPB e também ter o BIC/Swift, tem que ser campos diferentes”                           | Confirma a **leitura A**: `Codigo_Ispb` e `Codigo_Swift` **continuam separados** e o banco brasileiro pode ter **os dois preenchidos** (a leitura B, de um código só, está **descartada**). **Não responde** à parte (a) da pergunta (banco fora do Brasil com `ispb`) nem à conta brasileira com IBAN; li o silêncio como “não decidido” (Q129-7). Efeito sobre o indicador: com os dois códigos preenchidos, ele diz **qual é o principal** (seção 4.1)                                                                                                       | Texto de regra; **nenhum campo novo**                                                          |
| **Complemento da Q129-5**                     | “A \[e\] a conta pode ser o equivalente ao IBAN”                                                                               | **Ambíguo (frase com erro de digitação).** Leitura adotada: vale para a conta o que vale para a instituição: **agência e número** e **IBAN** são campos diferentes e **podem ficar ambos preenchidos**, também numa conta **brasileira**; o IBAN é o equivalente da identificação por agência e número. Efeito: a conta no Brasil com `iban` **deixa de ser exceção com aviso** (era a parte b da pergunta). Outra leitura possível: o IBAN pode **substituir** agência e número (já era o desenho da seção 4.2) sem coexistirem; a leitura adotada inclui essa | Texto de regra; **nenhum campo novo**                                                          |
| **Esclarecimento sobre a conta (27/10/2026)** | “No Brasil se usa conta / agência para identificação bancária e pode ter um IBAN que representa esta conta / agência”          | **Resolve a ambiguidade acima.** No Brasil a conta é **identificada por agência e número** (sempre); o **IBAN é opcional** e **representa a mesma conta**, não é outra conta nem outra forma de identificar. Os dois ficam em campos diferentes e coexistem. Efeito: no Brasil, `Agencia` e `Numero_Conta` são **obrigatórios** e o `Iban` é **opcional**; a linha “Brasil com `iban` como principal” **sai** da tabela da seção 4.2. Fora do Brasil não muda (o número **ou** o IBAN identifica)                                                               | Texto de regra; **nenhum campo novo**; conferência IBAN × agência/número: **Q129-8**           |
| **Q129-7a**                                   | “Instituição fora do Brasil não tem ISPB”                                                                                      | Lido como **resposta sim ao bloqueio**: instituição fora do Brasil **não pode** ter `Tipo_Identificador` = `ispb` **nem** `Codigo_Ispb` preenchido; a gravação é **bloqueada**. A frase não diz “bloquear” com essas palavras; é a leitura que adoto, porque o ISPB é um código do Brasil                                                                                                                                                                                                                                                                       | Texto de regra; **nenhum campo novo**                                                          |
| **Q129-6**                                    | “sim”                                                                                                                          | Campo `Tipo_Identificador_Conta` em `Cad_Participante_Dados_Bancarios` **opcional** (vazio quando só há `Chave_Pix`), **obrigatório** quando há instituição, agência e conta, ou IBAN, com os **mesmos valores** da conta (`agencia_numero`, `iban`)                                                                                                                                                                                                                                                                                                            | **+1 campo aprovado e visto** (seção 4.3)                                                      |
| **Q129-7c**                                   | “Sim olha o Codigo ISPB”                                                                                                       | Sim aos três pontos: o indicador diz o **principal**; **PIX e TED olham o** `Codigo_Ispb` **preenchido**, não o indicador; a unicidade confere **cada código (ou identificador) preenchido**. A ênfase no ISPB é a do PIX/TED; li o “sim” como valendo também para o indicador e a unicidade (leitura minha)                                                                                                                                                                                                                                                    | Texto de regra; **nenhum campo novo**                                                          |
| **Q129-8**                                    | “sim”                                                                                                                          | Sim aos dois pontos: (1) numa conta brasileira com IBAN, o **aviso de conferência** compara o IBAN com o ISPB da instituição, a agência e o número, e o formato do IBAN brasileiro (29 posições) entra no aviso de formato; (2) gravar `iban` como principal em instituição brasileira **bloqueia**                                                                                                                                                                                                                                                             | Texto de regra; **nenhum campo novo**                                                          |
| **Q129-3**                                    | “Sim”                                                                                                                          | A camada de integração impede o mesmo tipo e o mesmo código (instituição) ou o mesmo identificador (conta) na mesma vigência; a TI confere o índice no banco                                                                                                                                                                                                                                                                                                                                                                                                    | Texto de regra                                                                                 |
| **Q129-4**                                    | “Sim”                                                                                                                          | O dado bancário do fornecedor (`Cad_Participante_Dados_Bancarios`) **recebe o indicador**. Você **não viu** o campo: a seção 4.3 o mostra, e a **Q129-6** confirmou os detalhes                                                                                                                                                                                                                                                                                                                                                                                 | **+1 campo aprovado** (Q129-6, sim)                                                            |

## 3. O que o dicionário tem hoje

`Cad_Instituicao_Financeira` (revisão 24, com vigência por versão):

| Campo             | Situação                                                                                                  |
|-------------------|-----------------------------------------------------------------------------------------------------------|
| `Codigo_Ispb`     | Opcional; **obrigatório quando o país é o Brasil**; exigido em PIX e TED                                  |
| `Codigo_Compe`    | Opcional                                                                                                  |
| `ID_Pais`         | **Obrigatório**; é o que o ERP usa para saber que a conta é do exterior                                   |
| `Codigo_Swift`    | Opcional; **obrigatório quando o país não é o Brasil**; opcional para banco brasileiro (útil para câmbio) |
| `Nome` e vigência | Como no padrão                                                                                            |

A identidade é “ISPB (Brasil) ou SWIFT (exterior)”, **deduzida do país**. Nada guarda **qual** é, e o gerador do DDL não consegue impor a unicidade (Q108-1 do documento 38).

`Cad_Conta_Bancaria` (revisão 24, com vigência por versão):

| Campo                                       | Situação                                                                                                           |
|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `Agencia` e `Numero_Conta` (com os dígitos) | Opcionais; **obrigatórios quando a instituição é brasileira**; no exterior “vale o número ou o IBAN (um dos dois)” |
| `Iban`                                      | Opcional (34 posições), “quando o país usa”                                                                        |
| `Codigo_Roteamento`                         | Opcional (ABA, BSB, sort code e outros)                                                                            |
| `ID_Instituicao_Financeira`                 | Obrigatória                                                                                                        |

Aqui também a regra é **deduzida** (da instituição) e **não há** campo que diga qual forma identifica a conta.

## 4. Proposta (leitura A)

### 4.1 `Cad_Instituicao_Financeira`

| **Campo**                       | **Tipo lógico**                | **Descrição / regra**                                                                                                                                                            |
|---------------------------------|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tipo_Identificador** *(novo)* | *enumeração {ispb, bic_swift}* | Qual código identifica a instituição: o **ISPB** ou o **BIC/SWIFT**. **Obrigatório.** Na carga das instituições atuais, `ispb` (todas as do cadastro do Banco Central têm ISPB). |

**Regras propostas:**

- **O país fica na regra (Q129-2).** A obrigatoriedade passa a depender do **país e do indicador juntos**:

| País da instituição | `Tipo_Identificador` | `Codigo_Ispb`                                | `Codigo_Swift`                      | Situação                                                                                  |
|---------------------|----------------------|----------------------------------------------|-------------------------------------|-------------------------------------------------------------------------------------------|
| Brasil              | `ispb`               | **Obrigatório**                              | Opcional (pode ter os dois, Q129-5) | O caso comum                                                                              |
| Brasil              | `bic_swift`          | Vazio ou opcional (pode ter os dois, Q129-5) | **Obrigatório**                     | A exceção que você descreveu (sem ISPB, vale o SWIFT): **aviso** quando o ISPB está vazio |
| Fora do Brasil      | `bic_swift`          | **Não tem** (preenchido **bloqueia**)        | **Obrigatório**                     | O único caso no exterior                                                                  |
| Fora do Brasil      | `ispb`               | —                                            | —                                   | **Bloqueia** (instituição fora do Brasil não tem ISPB; resposta de 27/10/2026)            |

- **O país continua obrigatório** e continua decidindo que a conta é do exterior (documento 106).
- **Os dois códigos são campos diferentes e podem ficar ambos preenchidos (Q129-5).** O `Tipo_Identificador` diz **qual dos dois é o principal** (o que identifica a instituição nas telas e na obrigatoriedade); o outro, se existir, é informação adicional.
- **PIX e TED** exigem ISPB. Como a instituição pode ter os dois códigos, a regra olha o `Codigo_Ispb` **preenchido**, **não o indicador** (Q129-7c, sim): com ISPB preenchido aceita PIX e TED mesmo se o principal for `bic_swift`; sem ISPB, aviso na remessa.
- **Unicidade:** a camada de integração impede duas instituições com o **mesmo ISPB** ou com o **mesmo SWIFT** **na mesma vigência**, conferindo **cada código preenchido** (e não só o principal), já que a instituição pode ter os dois (Q129-7c, sim). Continua sem índice no banco.
- **Não muda** o que os documentos 107 e 124 guardam como **cópia** (`Codigo_Swift_Favorecido`, `Codigo_Swift_Intermediario`): eles copiam o SWIFT, não o indicador.

**Observação (TI):** se o banco de dados escolhido aceita índice único que **ignora valores vazios**, dois índices simples (um em `Codigo_Ispb`, outro em `Codigo_Swift`) já dariam a unicidade no banco, **com ou sem o indicador**. Isso depende do banco e do gerador do DDL; não verifiquei.

### 4.2 `Cad_Conta_Bancaria` (o complemento sobre o IBAN)

| **Campo**                             | **Tipo lógico**                     | **Descrição / regra**                                                                                                                  |
|---------------------------------------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Tipo_Identificador_Conta** *(novo)* | *enumeração {agencia_numero, iban}* | Como a conta é identificada: por **agência e número** ou pelo **IBAN**. **Obrigatório.** Na carga das contas atuais, `agencia_numero`. |

**Regras propostas:**

- **O país da instituição fica na regra (Q129-2).** A obrigatoriedade passa a depender do **país da instituição e do indicador juntos**:

| País da instituição | `Tipo_Identificador_Conta` | `Agencia`       | `Numero_Conta`  | `Iban`                                  | Situação                                                                                                                                                                                              |
|---------------------|----------------------------|-----------------|-----------------|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Brasil              | `agencia_numero` (sempre)  | **Obrigatória** | **Obrigatório** | **Opcional** (representa a mesma conta) | O único caso no Brasil (como hoje)                                                                                                                                                                    |
| Brasil              | `iban`                     | —               | —               | —                                       | **Não se aplica**: no Brasil a conta é identificada por agência e número; o IBAN só complementa (esclarecimento de 27/10/2026). Gravar `iban` como principal numa instituição brasileira **bloqueia** |
| Fora do Brasil      | `agencia_numero`           | Opcional        | **Obrigatório** | Opcional                                | Como hoje (“vale o número”), agora explícito                                                                                                                                                          |
| Fora do Brasil      | `iban`                     | Opcional        | Opcional        | **Obrigatório**                         | Como hoje (“vale o IBAN”)                                                                                                                                                                             |

- **No Brasil, agência/número identificam a conta e o IBAN a representa** (esclarecimento de 27/10/2026): campos diferentes, coexistem. Fora do Brasil, o `Tipo_Identificador_Conta` diz qual é o **principal** (número ou IBAN).
- **Conferência (Q129-8, sim):** numa conta brasileira com IBAN, o **aviso** compara o IBAN com o ISPB da instituição, a agência e o número; diferença = aviso, sem bloquear. O IBAN brasileiro tem **29 posições**: `BR`, 2 dígitos de controle, **ISPB (8)**, **agência (5, sem dígito)**, **conta (10, com dígito)**, tipo de conta (1) e titular (1) (estrutura do guia do Banco Central do Brasil, conferida em 27/10/2026). O formato entra no aviso de formato acima.
- **Bloqueio (Q129-8, sim):** `Tipo_Identificador_Conta` = `iban` em instituição **brasileira** **bloqueia** a gravação.
- **Aviso de formato** (sem bloquear): `iban` fora do formato (2 letras de país, 2 dígitos e até 30 posições, como no documento 106).
- **Unicidade:** a camada de integração impede duas contas com o **mesmo IBAN**, ou com a **mesma instituição, agência e número**, **na mesma vigência**, conferindo **cada identificador preenchido** (e não só o principal), como na seção 4.1.
- **Não muda** o que o documento 107 guarda como cópia na ordem ao exterior.

### 4.3 `Cad_Participante_Dados_Bancarios` (fornecedor; Q129-4 e Q129-6, sim)

*Campo aprovado (Q129-4 e Q129-6: sim), contra a minha recomendação inicial; vale a sua resposta.*

| **Campo**                             | **Tipo lógico**                               | **Descrição / regra**                                                                                                                                                                                                                                                        |
|---------------------------------------|-----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tipo_Identificador_Conta** *(novo)* | *enumeração {agencia_numero, iban}, opcional* | Como a conta do participante é identificada: por **agência e conta** ou pelo **IBAN**. **Obrigatório quando há dado bancário** (instituição, agência e conta, ou IBAN); **vazio quando só há** `Chave_Pix`, porque lá a regra é “pelo menos um dos conjuntos: banco ou Pix”. |

**Regras propostas:** as da tabela da seção 4.2, com o país da `ID_Instituicao_Financeira` (que aqui é opcional) e com os campos `Agencia`, `Conta` e `Iban` do participante (o número da conta se chama `Conta` nesta entidade). Sem instituição informada, vale o `Iban` quando o tipo é `iban`. Unicidade: **não há** no dado bancário do fornecedor (o participante pode ter mais de uma conta, com vigência própria).

## 5. A outra leitura (B), descartada pela Q129-5

**B (só para a instituição):** `Codigo_Ispb` e `Codigo_Swift` saem e entram **dois** campos: `Codigo_Identificador` e `Tipo_Identificador`. A vantagem é a unicidade caber no gerador (chave composta). **Contras:** (1) retira dois campos **já consolidados** na revisão 21; (2) o banco brasileiro **perde o SWIFT** (hoje opcional, útil para câmbio), porque só há um código; (3) a carga e as referências dos documentos 100 a 124 têm de ser reescritas. Na conta, a leitura equivalente (um campo só com o número ou o IBAN) teria o mesmo problema: tira `Iban`, `Agencia` e `Numero_Conta` já consolidados e os dígitos. Se for a sua intenção, diga, e eu refaço a seção 4.

## 6. O que muda no dicionário (se aprovado)

| Item                                                                                                 | Entidades | Campos     |
|------------------------------------------------------------------------------------------------------|-----------|------------|
| Revisão 25 prevista antes deste documento                                                            | 929       | 10.099     |
| **Aprovados nesta versão (Q129-1):** `Tipo_Identificador` **e** `Tipo_Identificador_Conta`           | 0         | **+2**     |
| Revisão 25 prevista depois da Q129-1                                                                 | 929       | 10.101     |
| `Tipo_Identificador_Conta` **em** `Cad_Participante_Dados_Bancarios` **(Q129-4 e Q129-6, aprovado)** | 0         | **+1**     |
| **Revisão 25 prevista com os três campos**                                                           | **929**   | **10.102** |
| **Total com as propostas pendentes dos documentos 127 e 128**                                        | **930**   | **10.118** |
| Com a Q125-1                                                                                         | 931       | 10.128     |

## 7. Perguntas

**Todas respondidas em 27/10/2026:** Q129-1 (sim), Q129-2 (“deixar ainda o país na regra”), Q129-3 (sim), Q129-4 (sim), Q129-5 (os dois códigos em campos diferentes), Q129-6 (sim), Q129-7a (fora do Brasil não tem ISPB), Q129-7b (esclarecimento da conta), Q129-7c (sim, olha o Código ISPB) e Q129-8 (sim); ver a seção 2.1. **Não há pergunta aberta.**

**Para a TI** (documento 38, seção 3): se o banco de dados escolhido e o gerador do DDL aceitam índice único que ignora vazios (Q129-3, sim: a camada de integração impede a duplicidade até lá).

## 8. Limites do que li

- **Leituras minhas, sem as palavras dele:** Q129-7a lida como **bloqueio** (ele disse “fora do Brasil não tem ISPB”); Q129-7c lida como “sim” também para o indicador principal e a unicidade (ele escreveu “sim, olha o Código ISPB”); o complemento da conta (“a conta pode ser o equivalente ao IBAN”, frase com erro de digitação) foi resolvido pelo esclarecimento seguinte.
- **Não existe** caso conhecido de instituição **no Brasil sem ISPB** no cadastro que o dicionário usa; o indicador cobre a hipótese, mas **não a comprova**.
- **A Q129-2 foi esclarecida em 28/10/2026** (“sim tem o Código do banco, mas deixar sempre o país nas regras”): o país fica sempre na regra, junto com o indicador (leitura 2); a leitura 1 está descartada e as tabelas das seções 4.1 e 4.2 valem como estão. Li “sim tem o Código do banco” como: o código da instituição (ISPB ou BIC/SWIFT, conforme o indicador) continua no cadastro; se era outra coisa, diga.
- **Não verifiquei** o banco de dados nem o gerador do DDL; a observação da seção 4 é geral.
- **Não conferi** se algum documento além do 106, do 107 e do 124 cita a obrigatoriedade por país da instituição ou da conta; se citar, a Q129-2 também o altera.
- **Conferência do IBAN:** o IBAN traz a **agência sem dígito** e a **conta com dígito**; como o dicionário guarda `Agencia` e `Numero_Conta` “com os dígitos”, a comparação usa só a parte numérica da agência (a TI define como separar o dígito). É aviso, sem bloqueio.
- **Não confirmei** a regra de formato do IBAN por país (só o que o documento 106 já registra) nem se o IBAN brasileiro é usado nas contas nacionais da empresa.

