# MD-02 Módulo Setor Automotivo (crédito presumido da CBS, tributação do veículo, Mover e Rota 2030, autopeças por destinação, ST de autopeças por UF e as listas legais do setor): destino MD-02

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e, depois dos motores, entreguei o primeiro destino de **módulo**: o **MD-02**, o maior (documento 289, seção 3.2). Ele reúne os **dez documentos** do plano para o setor automotivo, **inteiros e sem alteração**: **202** (o crédito presumido da CBS dos projetos habilitados), **204** (o Imposto Seletivo, o IPI e o art. 149 do veículo), **205** (a conferência das oito normas do automotivo), **206** (o Programa Mover e o Rota 2030), **207** (a alíquota de IPI de 31/12/2025 e a `Al` da Lei 9.826), **209** (as autopeças por destinação), **215** (a substituição tributária de autopeças e as variações por UF), **235** (a lista de autopeças não produzidas), **238** (a conferência da chave das listas legais) e **239** (os anexos do Decreto 12.955 e a Res. Gecex 553 na versão da 822). **As decisões dos dez já estão no dicionário** (seção 3.2); o que resta com você é **uma pergunta só, a Q215-5**, que **só trava a carga por UF** (seção 4). **Nada foi aplicado ao dicionário** (revisão 74) e os documentos de origem **não mudaram**. O módulo é **parte do nº 31** do inventário (regimes setoriais); a outra parte (combustíveis e usina) é o **MD-03**, e a lista de autopeças que também aparece no documento 236 (as resoluções Gecex) fica no **MD-04**.*

*Este destino tem **2 volumes** (destino acima de 300 KB vira volumes, Q289-9; os dez documentos somam cerca de 451 KB). O **volume 1** (este) traz as seções 1 a 5 e o texto inteiro dos documentos 202, 204, 205, 206 (o crédito presumido da CBS, a tributação do veículo, a conferência das normas e o Mover). O **volume 2** traz os documentos 207, 209, 215, 235, 238, 239 (a `Al` do IPI, as autopeças por destinação, a ST por UF e as listas legais). Os volumes foram divididos por tamanho e por assunto.*

# 1. Resumo

É o **módulo do ramo automotivo**: tudo o que **só existe para quem fabrica, importa ou revende veículo e autopeça**, e que **usa os motores** (apuração de CBS e IBS, do Imposto Seletivo, de ICMS e IPI, de PIS e Cofins, o catálogo de parâmetros e as listas legais) **sem ser um motor**. Dos dez documentos: **(1)** o **crédito presumido da CBS** dos projetos habilitados, de 2027 a 2032, com as duas fórmulas (a da Lei 9.440, por faixa de mês de fruição, e a da Lei 9.826, `V × Al × (1 − Al) × F`), o limite de uso, os compromissos e a devolução (202); **(2)** a **tributação do veículo** por propulsão, potência e outros três critérios, no Imposto Seletivo, no IPI até 31/12/2026 e no art. 149 da LC 214 (táxi e pessoa com deficiência) (204), com a **alíquota de IPI de 31/12/2025** e a `Al` de cada ficha de veículo (207); **(3)** a **conferência das normas** que mostrou que os Decretos 10.457 e 7.422 continuam valendo (205); **(4)** o **Mover** (ato de registro, habilitação, projeto, dispêndio, crédito financeiro e aportes), o **regime de autopeças não produzidas** e o **legado do Rota 2030** (206); **(5)** as **autopeças por destinação** (fabricação de veículos ou reposição) em PIS e Cofins, IPI, ICMS, CBS e IBS (209) e a **ST por UF** (215); e **(6)** as **listas legais** do setor: a lista de autopeças não produzidas, a chave de `Cad_Lista_Legal_Item` e as cargas do Decreto 12.955 e da Res. Gecex 553 (235, 238 e 239).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Módulo**, **parte do nº 31** (regimes setoriais): **parcial, 75%** (desenho 85, regras 70, código 55), segundo o documento 246. O 246 lista, para o nº 31, só os documentos 170, 173, 215, 216 e 218; **os percentuais não foram recalculados** por esta reunião |
| **Origens** | **10 documentos inteiros**: 202, 204, 205, 206, 207, 209, 215, 235, 238 e 239 (cerca de 451 KB) |
| **No dicionário** | **Aplicado.** Entrou nas **revisões 39, 40, 42, 43, 51 e 52** (seção 3.2). A seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao módulo** | **41**, com **667 campos** e **139 chaves estrangeiras** (medido na revisão 73; seção 3.1), em quatro grupos. Mais **o que fica de fora** da contagem, de outros destinos (3.1) |
| **Perguntas em aberto para você** | **Uma: a Q215-5** (enviar os textos oficiais de ST que faltam, para a carga por UF; **só trava a carga**, documento 38, seção 1.39). Todas as outras (**Q202-1 a Q202-11, Q204-1 a Q204-11, Q205-1 a Q205-4, Q206-1 a Q206-12, Q207-1 a Q207-7, Q209-1 a Q209-11, Q215-1 a Q215-4 e Q215-6, Q235-1 a Q235-7, Q238-1 e Q239-1 a Q239-4**) foram **respondidas** |
| **Perguntas para o contador** | **60 no documento 188**: C248 a C255 (202), C256 a C265 (204), C266 a C268 (205), C269 a C277 (206), C278 a C285 (209), C286 (235), C303 a C307 (207) e C308 a C323 (215). **Nenhuma trava o dicionário**; o ERP avisa e usa o padrão visível. Algumas já têm resposta parcial do contador (a de 16/11/2026 trouxe a C256, a C258 e a C279; seção 4) |
| **Decisões** | Documento 14: ver a seção 3.2 (de **D-N541** a **D-N628**) |
| **O que não está pronto** | **A carga de ST por UF** (só o modelo está no dicionário), **a lista de autopeças não produzidas é provisória** (sem o regime de cada item e com 3.713 Ex que vencem em 31/12/2026), **as leituras provisórias do crédito presumido e do IS** (esperam o contador), **a Tipi atualizada** com o Decreto 12.549 no capítulo 87, **as portarias finais do Mover para veículos pesados** e **a tela e o cálculo** (nada deste módulo tem protótipo ou código) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo, das regras, das decisões e das perguntas. Li o início e as perguntas dos dez documentos, mas **não conferi linha a linha** as tabelas de campos, as cargas, os anexos de valores (as 124 linhas de ajuste do IS, as 85 da alíquota de IPI, as 34 de parâmetros do Mover, as 18 regras de autopeças e as 18 variações por UF) nem as contas dos exemplos. **Vale o texto das origens** (volumes) e, onde houve resposta sua depois, o documento 14.*

## 2.1 O crédito presumido da CBS dos projetos habilitados (documentos 202 e 205)

A LC 214 (arts. 309 a 315) e o Decreto 12.955 (arts. 518 a 527) dão, **de 01/01/2027 a 31/12/2032**, um **crédito presumido de CBS** aos projetos habilitados que produzem veículos. Há **duas fórmulas**, conforme a lei do projeto: na **Lei 9.440**, um percentual das vendas no mercado interno que cai por faixa do **mês de fruição** (11,60%, 10% e 8,70%, reduzidos em 20% do inicial por ano de 2029 a 2032); na **Lei 9.826**, **`V × Al × (1 − Al) × F`**, com `Al` a alíquota de IPI de 31/12/2025 por posição da Tipi e `F` o fator do ano (32% em 2027 e 2028, até 6,40% em 2032). O crédito **não se transfere, não se ressarce**, só se usa a partir do mês seguinte e só abate a CBS e os **débitos federais próprios** do estabelecimento habilitado, na fração entre as vendas de veículos dele e as de todos os estabelecimentos da pessoa jurídica nos três meses anteriores. A habilitação pode ser **suspensa** (irregularidade fiscal: o uso para) ou **cancelada** (o crédito apurado volta, vezes 100% menos F1 × F2 × F3).

O desenho: a **habilitação automotiva** é extensão da habilitação genérica de regime especial (`Cad_Habilitacao_Regime_Especial`, valor novo `regime_automotivo`), com a lista de produtos do projeto; os **percentuais, fatores e o mínimo de pesquisa e desenvolvimento** ficam num cadastro com vigência (22 linhas provisórias); a **apuração mensal** tem uma linha por habilitação e uma por NCM; o **limite de uso** guarda os débitos próprios; os **compromissos** do ato são só registrados; e a **devolução** guarda F1, F2 e F3 como **conferência** do valor que o MDIC apurar e gera um título a pagar. O crédito nasce em `Mov_Credito_Fiscal` com a origem nova `presumido_automotivo`. **O ERP calcula, grava e avisa; não bloqueia** (D-N284). Os **25 parâmetros** entram **com a documentação do efeito e da obrigação** (regra do documento 201), 34 efeitos, todos na escrituração do IBS e da CBS.

**Oito pontos em que a lei não fecha a conta** foram lidos de um jeito meu e vão ao contador (C248 a C255): de quando se conta o mês de fruição, o IPI na base, os débitos próprios, o tratamento contábil, a `Al` com as Notas Complementares, as **partes, peças e pneumáticos** (que o Decreto traz e a LC 214 que li não), o que é «veículo» na fração e a devolução. **Quatro** viraram **parâmetros por empresa com padrão visível e aviso a cada uso**.

**A conferência do documento 205** (oito normas: Leis 9.440 e 9.826, Decretos 10.457, 7.422 e 9.557, Tipi, LC 214 e o quadro dos decretos de 2010) **manteve o 202 e o 204** e trouxe **uma correção** (a NC 87-2 é a das ambulâncias, carros celulares e carros funerários; a pista que o 204 deu estava errada), **quatro campos novos e dois avisos** (a informação anual de pesquisa até 31 de julho, a intimação com 30 dias) e **duas descobertas**: o Decreto 12.955, art. 518, § 5º, manda **continuar valendo os Decretos 10.457 e 7.422** até o ato dos compromissos, e **a Tipi enviada não traz o Decreto 12.549** no capítulo 87. O conflito entre a perda do direito do Decreto 7.422 e o cancelamento com devolução proporcional da LC 214 (art. 315) vai ao contador (C267).

## 2.2 A tributação do veículo e a `Al` (documentos 204 e 207)

A alíquota do **Imposto Seletivo** do veículo (MP 1.399/2026, a partir de 02/02/2027) **não é uma por NCM**: é a alíquota-base do Anexo I (6,3% na 87.03; 3,9% nos comerciais leves listados) **mais cinco ajustes** lidos da versão do veículo (**propulsão, eficiência energética, potência em kW, desempenho estrutural e reciclabilidade**), com piso de zero, **multiplicada por 1,21** e, na importação, por mais **1,17**. O **IPI segue a mesma regra até 31/12/2026** (NC 87-13 e 87-14, mesmas tabelas), com IPI zero para a versão sustentável (NC 87-15); **a partir de 01/01/2027 o IPI é reduzido a zero**, salvo o que concorre com a Zona Franca de Manaus (LC 214, art. 454). O **art. 149 da LC 214** dá alíquota zero de IBS e CBS ao automóvel de **táxi** e ao de **pessoa com deficiência e TEA**, e faltava o reconhecimento do direito e a conferência da compra.

O desenho do 204: a **ficha do veículo** (`Cad_Veiculo_Versao` e a versão sustentável), a **tabela de ajustes** (`Cad_Is_Veiculo_Ajuste`, 124 linhas de carga, **62 delas de IPI** com fim em 31/12/2026; o IPI não ganha entidade nova), a **apuração do IS** do veículo, o **reconhecimento do benefício** (táxi, PcD, TEA) e a **utilização** dele em cada compra. **Dez pontos** em que o texto não fecha vão ao contador (C256 a C265): o arredondamento, o item 2 da MP contra o item 5 do Decreto, a potência (kW contra cv), as posições fora das listas, a versão sem CAT, a motorização do táxi, a obrigação acessória do IS, as notas transitórias da Tipi, o IPI da Lei 9.826 e a conversão da MP.

O 207 fecha a **`Al` da Lei 9.826**: a alíquota de 31/12/2025 é a do **Decreto 12.549** (6,30% em 19 códigos da 87.03), **e não a da Tipi enviada** (que mostra 5,27%, 9,78% e 18,81%); isso muda o fator `Al × (1 − Al)` de **0,1527 para 0,0590** (cerca de **61% menos** crédito para a mesma base), e com a NC 87-15 a `Al` é zero e o **crédito do veículo é zero**. A tabela por NCM não basta, porque as Notas Complementares mudam a alíquota veículo a veículo; por isso entra **`Mov_Aliquota_Ipi_Veiculo`** (21 campos), que guarda a `Al` calculada de cada ficha, na data de referência, e a **carga provisória de 85 linhas** (56 NCM e 29 destaques «Ex») em `Cad_Classificacao_Mercadoria.Aliquota_Ipi` e `Cad_NCM_Ex_Tipi`. Cinco perguntas ao contador (C303 a C307).

## 2.3 O Programa Mover e o Rota 2030 (documento 206)

Desde **01/06/2025**, o fabricante ou o importador de veículo novo dos códigos do Anexo I do Decreto 12.435 precisa ter **ato de registro de compromissos** (eficiência energética, reciclabilidade, rotulagem e desempenho estrutural); quem importa sem o ato paga **multa de 20%** e só nacionaliza com o comprovante. A empresa **habilitada** forma **crédito financeiro de CSLL** (50% dos dispêndios, limitado a 5% da receita bruta do segundo mês anterior, com acréscimos por indicadores e crédito sobre o investimento em ativo fixo), compensado ou ressarcido no 48º mês. O **regime de autopeças não produzidas** dá isenção do imposto de importação com **contrapartida de 2% do valor aduaneiro** em pesquisa e desenvolvimento. O desenho é o **bloco B8**: **18 entidades novas**, em quatro grupos (ato de registro, requisitos por ano e importação sem ato; habilitação, projeto, dispêndio, crédito, indicadores e aporte; item importado e contrapartida; obrigações com o MDIC e o legado do Rota 2030), mais 34 linhas de parâmetros legais, 80 linhas do Anexo I do Decreto 12.435 na lista legal e 4 obrigações novas no catálogo.

**Três achados:** o **Rota 2030 acabou** (a habilitação cessou em 30/11/2023 e o ato foi revogado em 01/06/2025; ficam os direitos adquiridos, e o legado da dedução do IRPJ e da CSLL **foi mantido**, Q206-5); a **multa das autopeças** é de 30% na lei e de 100% no Decreto 9.557, e o desenho usa **30%** (C275); e a aba «Pontuação» do modelo de pedido **não foi modelada** (Q206-11). O ERP **registra, calcula o que a lei fecha e avisa; não bloqueia**. **Nove** perguntas ao contador (C269 a C277). O documento 235 acrescentou que as portarias e os avisos do Mover para **veículos pesados** não pedem campo novo (`Mov_Mover_Requisito_Ano` já cobre) e que as consultas públicas são **minutas** (Q235-6).

## 2.4 As autopeças por destinação (documento 209)

**A diferença está no comprador, não na peça:** a mesma peça dos Anexos I e II da Lei 10.485 paga **1,65% e 7,6%** de PIS e Cofins quando vai para fabricante de veículos e máquinas e **2,3% e 10,8%** quando vai para atacadista, varejista ou consumidor; quem fabrica veículos e revende peça cai na alíquota da reposição. Por isso o desenho guarda a **destinação por item de pedido e de nota**, e não por produto. A **retenção** de 0,1% de PIS e 0,5% de Cofins é de **quem compra** (a linha de retenção espera o **código de receita**, C278); o **IPI** das peças dos autopropulsados sai com **suspensão** (Lei 9.826, art. 5º); o **ICMS**: o Convênio 142 só diz quando a ST **não se aplica**, e não cria a ST. **Em 2027**, a LC 214 **revoga os arts. 1º a 3º, 5º e 6º da Lei 10.485** (art. 542, XVI) e não traz regra por destinação: a destinação passa a importar só para o **crédito presumido do estoque de 01/01/2027** (art. 381, II, «b»). A proposta: **1 entidade nova** (`Cad_Autopecas_Perfil`), 7 campos em três entidades que já existiam e **18 regras provisórias** no Motor (as de PIS, Cofins e IPI terminam em 31/12/2026).

## 2.5 A ST de autopeças e as variações por UF (documento 215)

**A ST de autopeças não é uma regra: é uma família de regras por UF.** O Protocolo ICMS 41/2008 diz como o remetente retém, mas cada UF muda o **acordo** que usa (41/08, 97/10 ou nenhum), a **MVA** (36,56% e 71,78%; 26,50% e 40%; 33,08% e 59,60%; IVA-ST; alíquota fixa), a **lista de itens** (por NCM ou por CEST), a **ordem dos preços da base**, a **alíquota interna usada**, o **prazo e a guia**, as **hipóteses de não aplicação** e os **regimes especiais**. O ERP **não pode gravar «36,56 e 71,78» como regra do protocolo**; grava o percentual **por UF, por perfil do remetente, por CEST e por vigência**. Você pediu (12/11/2026) que se desenhassem **só as variações por UF**, com a carga depois; saíram **18 variações** e **7 entidades novas** (acordo, MVA, critério da base, recolhimento, não aplicação, lista de itens e a base de cálculo do item), mais 6 campos em duas entidades que já existiam, 18 regras e 18 avisos. **O MT não implementou** a MVA de fidelidade de 36,56%; **o Protocolo 41/08 perdeu SP em 01/10/2026** (Protocolo 93/26). **Não há carga de UF**: os números lidos estão no Anexo B como quadro de referência, com o grau da fonte. **Dezesseis** perguntas ao contador (C308 a C323).

## 2.6 As listas legais do setor (documentos 235, 238 e 239)

O 235 trouxe a **lista oficial de autopeças não produzidas** (a pergunta Q206-10): a foto de outubro de 2026 tem **10.717 ex-tarifários** (Anexo I 9.609; Anexo II 1.108) em **438 NCM**, e **3.713 (35%) vencem em 31/12/2026**; a lista **não traz o regime** (isenção ou redução) de cada item. O desenho (**Q235-1 a Q235-7**, todas aprovadas): **tipo único** `autopecas_nao_produzidas` em `Cad_Lista_Legal_Item`, com o regime dado pela habilitação; **dois campos novos** nessa entidade (`Numero_Ex` e `Descricao_Item`), sem os quais a chave colide (um NCM chega a ter 693 Ex); e, pelo seu princípio (D-N608), **o produto fica um só em `Cad_Produto_Servico`**, com **atributos só nos casos específicos** como autopeças (a referência ao Ex entra em `Cad_Produto_Servico_Dados_Produto` e em `Mov_Autopecas_Importacao_Item`). O 238 conferiu as cargas das listas legais contra a chave nova e achou **um problema**: a **Carga26** (LC 214 e Imposto Seletivo) repete a chave em **49 chaves e 151 linhas**, só no SQL Server; a **Q238-1** foi aprovada (**uma linha por chave**, os itens juntos em `Fundamento_Legal`), e a Carga26 passa de **708 para 606 linhas**. O 239 entregou a **Carga239**: os **738 itens** do Decreto 12.955 (Repetro, GNL, Reporto, arts. 196 e 197) viram **373 chaves e 369 linhas**; o Anexo Único da Res. Gecex 553/2024 passa à **versão da Res. 822/2025** (7.188 linhas; troca as 7.128 da Carga51); a depreciação do Anexo I do decreto tem **208 linhas** (Q239-2) e 14 NCM do decreto, 2 da lista da 822 e 28 da lista original **não existem mais** na tabela de 16/11/2026 (Q239-3). A **Q239-4** (a unicidade de `Cad_Taxa_Depreciacao_Cbs`) ficou **«não agora»**.

## 2.7 Regras que valem para o módulo inteiro

- **Calcula, grava e avisa; não bloqueia** (D-N284): vale para o crédito, o IS, o Mover e as autopeças.
- **Provisório até o contador:** as leituras provisórias têm **padrão visível e aviso a cada uso** (Q201-4); as 80 linhas do Anexo I do Decreto 12.435, as 85 da `Al` e as cargas das listas são **provisórias**.
- **Vigência por data:** cada percentual, fator, alíquota, Ex e lista tem início e fim; o crédito de 2033 em diante **não existe** (Q202-10).
- **Nenhum parâmetro entra sem a documentação do efeito e da obrigação** (Q201-3), o que fez o 202 (25 parâmetros) e o 206 (28 códigos) trazerem as suas.
- **Produto único** (D-N608): as peças produzidas ou compradas ficam no cadastro de produtos; o automotivo só põe **atributos** onde a regra pede.
- **Fora deste módulo:** o motor que **apura** CBS, IBS, IS, ICMS, IPI, PIS e Cofins (MO-08, MO-10 e MO-11) e o motor de **cadastros e tabelas oficiais** (MO-07): o módulo traz as **regras e os parâmetros do ramo**, e o motor faz a conta.

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao módulo (medido na revisão 73)

O critério é meu: contei **as entidades novas que os documentos criam para o ramo automotivo** (as 8 do 202, as 6 do 204, a do 207, as 18 do 206, a do 209 e as 7 do 215) **e que não foram contadas em outro destino**. **Fora da contagem:** **as entidades que o módulo só usa ou altera**, contadas em outro destino: no **MO-10**, `Cad_Habilitacao_Regime_Especial` (o valor novo `regime_automotivo`) e `Mov_Nota_Fiscal_Saida_Item_St_Informacao` (1 campo do 209); no **MO-08**, `Cad_Is_Produto_Ficha`, `Cad_NCM_Imposto_Seletivo`, `Cad_Habilitacao_Suframa` e `Cad_Taxa_Depreciacao_Cbs`; no **MO-08 e no MO-10**, `Cad_Lista_Legal_Item` (a lista legal que o 235, o 238 e o 239 carregam, com os 2 campos novos do 235); no **MO-11**, `Mov_Credito_Fiscal` e `Mov_Credito_Fiscal_Aplicacao` (a origem nova `presumido_automotivo` e o campo novo do 202); no **MO-05**, `Mov_Nota_Fiscal_Saida_Item` (3 campos do 209) e `Mov_Apuracao_Tributo_Item`; no **MO-07**, `Cad_Classificacao_Mercadoria` e `Cad_NCM_Ex_Tipi` (a carga da `Al`), `Cad_Produto_Servico_Dados_Produto` (a referência ao Ex, Q235-7) e `Cad_Obrigacao_Acessoria` (as obrigações novas); no **MO-13**, `Cad_Retencao_Federal_Parametro` e `Mov_Titulo_Retencao` (a linha de retenção do 209); no **MO-15**, o catálogo e a documentação dos parâmetros (`Cad_Obrigacao_Parametro_Definicao`, `Cad_Parametro_Documentacao` e `Cad_Parametro_Efeito_Obrigacao`); no **MO-16**, `Mov_Titulo` (o título a pagar da devolução). **Citadas e sem destino de motor:** `Mov_Pedido_Venda_Item` (3 campos do 209), `Cad_Filial_Regime_Icms` (3 campos do 215) e `Cad_Produto_Servico` (o produto único, D-N608). **Não contei** as linhas de carga (as 22 de parâmetro do crédito, as 124 de ajuste do IS e do IPI, as 85 da `Al`, as 34 do Mover, as 10.717 da lista de autopeças, as 373 chaves do Decreto 12.955 e as demais cargas), **nem** as regras e os avisos do Motor, que são **linhas e regras**, e **não** entidades. Os campos que os documentos acrescentam às entidades já existentes **estão contados** nelas, nos outros destinos. 

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Regime automotivo da montadora: crédito presumido da CBS dos projetos habilitados (documentos 202 e 205) | 8 | 134 | 17 |
| B. Tributação do veículo: Imposto Seletivo, IPI e art. 149 da LC 214; a alíquota Al do IPI (documentos 204, 205 e 207) | 7 | 143 | 30 |
| C. Programa Mover e Rota 2030: ato de registro, habilitação, projeto, dispêndio, crédito financeiro e autopeças não produzidas (documentos 206 e 235) | 18 | 247 | 58 |
| D. Autopeças: destinação (fabricação de veículos ou reposição) e substituição tributária por UF (documentos 209 e 215) | 8 | 143 | 34 |
| **Total** | **41** | **667** | **139** |

**Entidades por grupo.** **A.** `Cad_Habilitacao_Automotiva`, `Cad_Habilitacao_Automotiva_Produto`, `Cad_Credito_Automotivo_Parametro`, `Mov_Habilitacao_Automotiva_Compromisso`, `Mov_Credito_Automotivo_Apuracao`, `Mov_Credito_Automotivo_Apuracao_Ncm`, `Mov_Credito_Automotivo_Debitos_Proprios`, `Mov_Credito_Automotivo_Devolucao`. **B.** `Cad_Veiculo_Versao`, `Cad_Veiculo_Versao_Sustentavel`, `Cad_Is_Veiculo_Ajuste`, `Mov_Is_Veiculo_Apuracao`, `Cad_Beneficio_Veiculo_Reconhecimento`, `Mov_Beneficio_Veiculo_Utilizacao`, `Mov_Aliquota_Ipi_Veiculo`. **C.** `Cad_Mover_Ato_Registro`, `Cad_Mover_Habilitacao`, `Cad_Mover_Parametro`, `Cad_Mover_Projeto`, `Mov_Mover_Aporte`, `Mov_Mover_Credito_Apuracao`, `Mov_Mover_Credito_Autorizacao_Ano`, `Mov_Mover_Credito_Indicador`, `Mov_Mover_Dispendio`, `Mov_Mover_Dispendio_Minimo_Ano`, `Mov_Mover_Habilitacao_Ocorrencia`, `Mov_Mover_Importacao_Sem_Ato`, `Mov_Mover_Obrigacao_Acessoria`, `Mov_Mover_Projeto_Cronograma`, `Mov_Mover_Requisito_Ano`, `Mov_Autopecas_Contrapartida`, `Mov_Autopecas_Importacao_Item`, `Mov_Rota_2030_Deducao`. **D.** `Cad_Autopecas_Perfil`, `Cad_Icms_St_Acordo_Regra`, `Cad_Icms_St_Uf_Mva`, `Cad_Icms_St_Uf_Base_Criterio`, `Cad_Icms_St_Uf_Recolhimento`, `Cad_Icms_St_Uf_Nao_Aplicacao`, `Cad_Icms_St_Lista_Item`, `Mov_Icms_St_Base_Calculo_Item`.

**Medida por nome:** os números de campos e de chaves vêm do dicionário na revisão 73 e **incluem** campos que revisões posteriores acrescentaram (por exemplo, `Mov_Habilitacao_Automotiva_Compromisso` tem hoje 17 campos, os 14 do documento 202 mais 3 do ajuste A1 do 205, e `Mov_Is_Veiculo_Apuracao` tem 24, os 22 do 204 mais 2 do ajuste B1); por isso a soma pode passar a dos documentos.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| **O crédito presumido da CBS** (8 entidades; 25 parâmetros documentados) (202) e o **ajuste A1** da conferência (205) | **39** | D-N541 (Q202-1 a Q202-11), D-N546; D-N544 (205) |
| **A tributação do veículo** (6 entidades) (204) e o **ajuste B1** da conferência (205) | **40** | D-N548 e D-N551 (Q204-1 a Q204-10) |
| **O Programa Mover e o Rota 2030** (18 entidades) (206) | **40** | Q206-1 a Q206-12 (respondidas) |
| **As autopeças por destinação** (1 entidade e 7 campos) (209) | **40** | Q209-1 a Q209-11 |
| **A `Al` e a carga de 85 linhas** (1 entidade) (207) | **42** | D-N565, D-N566 e D-N567 |
| **A ST de autopeças por UF** (7 entidades) (215, versão 2.1) | **43** | D-N571, D-N572 (a leitura de AC, AM, DF, PR e MT) e D-N573 |
| **A lista de autopeças não produzidas** (2 campos em `Cad_Lista_Legal_Item`; Carga235) (235) | **51** | D-N608, D-N612 e D-N614 |
| **A chave das listas legais, a Carga239 e a Res. 553 na versão da 822** (238 e 239) | **52** | D-N617, D-N618 (Q238-1), D-N619 (Q239-1 a Q239-3), D-N620 e D-N628 (Q239-4) |

*Leitura minha:* a coluna das revisões e das decisões vem do registro das consolidações no documento 14, e **os números das decisões que a tabela cita são os que o registro traz para cada documento**; **não conferi** uma a uma as decisões intermediárias (por exemplo, as das respostas que você deu em mais de uma mensagem). **Conferi no dicionário** que existem hoje as **41 entidades** da seção 3.1. **Não conferi** campo a campo nenhuma delas contra os documentos, nem as cargas, que são **arquivos**. Pelo registro, a **Q235-5, a Q235-6 e a Q236-4 não criaram estrutura**.

## 3.3 O que não está no dicionário

- **A carga de ST por UF** (Q215-5): só o **modelo** entrou; a carga espera os textos oficiais (Anexo X do RICMS-MT e a Portaria 195/2019, os valores do Anexo 1 do RICMS-BA, a lista e o regulamento atual do PR, o Decreto 90.309/2023 de AL e os Protocolos 97/10, 93/26, 94/26 e 96/26 do CONFAZ). **Trava só a carga.**
- **A linha de retenção do documento 209**: espera o **código de receita** (C278).
- **A lista de autopeças não produzidas é provisória**: **não tem o regime** de cada item (a Res. Gecex 284/2021 ou a 368/2022 e o Decreto 12.515 **não foram lidos**, C286), e **3.713 Ex vencem em 31/12/2026**, sem prorrogação automática.
- **A `Al` com o Decreto 12.549 incorporado** (C266, C307): a Tipi enviada está desatualizada no capítulo 87; a carga de 85 linhas é a de 01/11/2025, **provisória**.
- **Os textos oficiais que os documentos não leram:** a Lei 9.440 por inteiro (o 205 leu só os artigos citados), o ato concessório de qualquer projeto, as **portarias do Rota 2030** e do Mover que o 206 não leu, a **portaria final** do Mover para veículos pesados (as consultas públicas do 235 são **minutas**, Q235-6) e a **conversão da MP 1.399** (C265).
- **As respostas do contador** (as 60 perguntas): nada do que depende delas virou regra; as leituras provisórias **seguem com aviso**.
- **O cálculo, a tela e o código:** o módulo tem **desenho e dicionário**, sem protótipo.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você (documento 38, seção 1.39):**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q215-5** | Quando for dar a carga de ST por UF, envia os textos oficiais que ainda faltam (Anexo X do RICMS-MT e a Portaria 195/2019, o Anexo 1 do RICMS-BA, a lista de itens e o regulamento atual de ST do RICMS-PR, o Decreto 90.309/2023 de AL e os Protocolos 97/10, 93/26, 94/26 e 96/26 em PDF do CONFAZ)? AC, AM e DF já foram lidos | **Enviar, sem pressa**: só trava a carga, e o modelo já aceita as variações |

*Se você pedir «consolidar» sem responder, **a Q215-5 segue em aberto**: a carga por UF só começa com os textos.*

**Do contador (só no 188; sem bloqueio):** **60 perguntas** (C248 a C255, C256 a C265, C266 a C268, C269 a C277, C278 a C285, C286, C303 a C307 e C308 a C323). **Respondidas em parte** na devolução de 16/11/2026 (D-N583): a **C256**, a **C258** e a **C279**; as demais seguem abertas. **As que pesam mais no dinheiro:** a **C248** (de quando se conta o mês de fruição), a **C249** (IPI na base), a **C252** e a **C266** (a `Al` com as Notas Complementares), a **C253** (partes, peças e pneumáticos), a **C267** (o conflito entre o Decreto 7.422 e o art. 315), a **C275** (multa das autopeças de 30% ou 100%) e a **C286** (o regime de cada Ex). **Enquanto isso, o ERP avisa e usa o padrão visível.**

# 5. Fontes e limites

**Fontes:** os dez documentos, que se apoiam na LC 214/2025 (arts. 149 a 155, 309 a 316, 381, 412 a 425, 454 e 542), na LC 227/2026, no Decreto 12.955/2026 (arts. 518 a 527 e 605), na MP 1.399/2026, nos Decretos 12.549/2025, 12.435/2025, 10.457/2020, 7.422/2010 e 9.557/2018, nas Leis 9.440/1997, 9.826/1999, 10.485/2002 e 14.902/2024, no Convênio ICMS 142/18, no Protocolo ICMS 41/2008 e nos RICMS de MG, SP, PB, RJ, PA, MA, PI, AP, AL, PR, AM, DF, RR, BA, AC e MT (em graus de fonte diferentes, que o 215 declara), na lista oficial do MDIC de autopeças não produzidas e nas Res. Gecex 553, 645, 785 e 822. **Limites que os próprios documentos declaram:** o 202 **não leu** a Lei 9.440, a Lei 9.826, os Decretos 10.457 e 7.422 (o 205 leu depois), o ato de nenhum projeto nem o leiaute da escrituração do IBS e da CBS; o 204 leu a MP 1.399 em parte e **não leu** as notas transitórias da Tipi; o 206 **não copiou** dado do modelo de pedido e não leu nenhuma portaria do Mover nem as do Rota 2030; o 209 **não leu** o Protocolo 41/2008 (o 215 leu); o 215 **não leu** o Anexo X do MT e cita **cópias de portais privados** para vários estados; o 235 **não leu** as resoluções antigas das listas de 2020 e 2021; e **nada passou por validação do contador**. **Limites desta reunião:** li o início, as perguntas e as decisões dos dez documentos, **mas não conferi linha a linha** as tabelas de valores, as cargas e as contas; **a contagem do módulo** (seção 3.1) é do dicionário, **por nome de entidade**, e o critério é meu; os percentuais do inventário **não foram recalculados**; as revisões e decisões da seção 3.2 vêm do documento 14. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Dez origens inteiras (202, 204, 205, 206, 207, 209, 215, 235, 238 e 239), com uma pergunta com você (Q215-5, que só trava a carga por UF) e 60 com o contador; as decisões estão no 14 e entraram nas revisões 39, 40, 42, 43, 51 e 52; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 202

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Regime automotivo: crédito presumido da CBS dos projetos habilitados (B6) — Documento 202

> **O que este documento faz.** Você escolheu o B6 como o próximo desenho. É o regime automotivo da montadora: o **crédito presumido da CBS** dos projetos habilitados nos termos do art. 11-C da Lei 9.440/1997 e dos arts. 1º a 4º da Lei 9.826/1999, de 2027 a 2032 (LC 214, arts. 309 a 315; Decreto 12.955, arts. 518 a 527). Li os dois textos, conferi o que o dicionário já tem e propus **oito entidades e um campo novo**, com as duas fórmulas, o limite de uso, os compromissos e a devolução. Pela regra do documento 201 (Q201-3), os **25 parâmetros** do B6 entram **com a documentação do efeito e da obrigação**. Onde a lei não fecha a conta, deixei uma leitura minha, marcada como provisória, e perguntei ao contador (C248 a C255).
>
> **Nada foi aplicado ao dicionário.** Ele continua na revisão 37 (1.155 entidades e 13.017 campos). Os documentos 200 e 201 foram aprovados (D-N534 e D-N536) e entram no próximo "consolidar" com 1.165 entidades e 13.204 campos; este documento soma a esse total e só entra depois das suas respostas à seção 7.

*Fontes: o texto da LC 214/2025 consolidado com a LC 227/2026 (arts. 309 a 316; o texto que li não traz marca de alteração da LC 227 nesses artigos) e o Decreto 12.955/2026 (arts. 518 a 527), os dois lidos na íntegra nos artigos citados; os documentos do Projeto 94 e 115 (a fila de desenho), 158 (a habilitação da Suframa e o crédito presumido da ZFM), 155 e 160 (o catálogo central de parâmetros por obrigação), 198 e 200 (D-N529 a D-N534) e 201 (a documentação dos parâmetros, D-N535 e D-N536). **Não li** a Lei 9.440, a Lei 9.826, os Decretos 10.457/2020 e 7.422/2010 (que o decreto manda continuar valendo), o ato concessório de nenhum projeto, a Tipi, nem o leiaute da escrituração do IBS e da CBS (não fechado, documento 32).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O que a lei dá.** Um **crédito presumido de CBS**, de 01/01/2027 a 31/12/2032, para projetos habilitados que **produzem veículos** (elétricos, com ou sem motor a combustão a biocombustível; a combustão a biocombustível, só para projeto antigo; e, pelo Decreto, partes, peças e pneumáticos). Há **duas fórmulas**, conforme a lei do projeto: na Lei 9.440, um **percentual** das vendas no mercado interno que cai por faixa do **mês de fruição** (11,60%, 10% e 8,70%, reduzidos em 20% do inicial por ano de 2029 a 2032); na Lei 9.826, **`V × Al × (1 − Al) × F`**, com **Al** a alíquota de IPI de 31/12/2025 por posição da Tipi e **F** o fator do ano (32% em 2027 e 2028, caindo até 6,40% em 2032). Em 2033 o crédito acaba.
- **O que a lei limita.** O crédito **não se transfere**, **não se ressarce**, só se usa **a partir do mês seguinte** e só abate **a CBS** e os **débitos federais próprios** do estabelecimento habilitado, na **fração** entre as vendas de veículos dele e as de todos os estabelecimentos da pessoa jurídica nos três meses anteriores. Não se soma a outro benefício federal de CBS. A habilitação pode ser **suspensa** (irregularidade fiscal: o uso para) ou **cancelada** (o crédito apurado volta, vezes 100% menos F1 × F2 × F3).
- **O que o dicionário já tem.** A habilitação genérica (`Cad_Habilitacao_Regime_Especial`, com situação ativa, suspensa e cancelada, e versões com vigência), o **marcador da habilitação no item de venda** (`Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao`, que já tem também os campos de veículo), a **alíquota de IPI da Tipi com vigência** (`Cad_Classificacao_Mercadoria.Aliquota_Ipi`), o crédito fiscal e o seu uso (`Mov_Credito_Fiscal`, `Mov_Credito_Fiscal_Aplicacao`, `Mov_Perdcomp`) e o molde da Suframa (`Cad_Habilitacao_Suframa`) para uma habilitação com extensão própria. **Faltam** a parte automotiva da habilitação, a lista de produtos do projeto, os percentuais, a apuração mensal, o limite de uso, os compromissos e a devolução.
- **Proposta: 8 entidades novas e 1 campo novo em entidade existente, nenhum domínio novo** (um valor novo em `tipo_regime_especial_federal`). `Cad_Habilitacao_Automotiva` (22 campos) e `Cad_Habilitacao_Automotiva_Produto` (10); `Cad_Credito_Automotivo_Parametro` (16, com vigência; 22 linhas de carga); `Mov_Credito_Automotivo_Apuracao` (20) e `Mov_Credito_Automotivo_Apuracao_Ncm` (9); `Mov_Credito_Automotivo_Debitos_Proprios` (14); `Mov_Habilitacao_Automotiva_Compromisso` (14); `Mov_Credito_Automotivo_Devolucao` (26). O crédito nasce em `Mov_Credito_Fiscal` com origem nova `presumido_automotivo`. O ERP **calcula, grava e avisa; não bloqueia** (D-N284).
- **Oito pontos em que a lei não fecha a conta** foram lidos de um jeito meu e vão ao contador: de quando se conta o **mês de fruição** (C248), o **IPI na base** (C249), os **débitos próprios** e o limite mensal (C250), o **tratamento contábil** (C251), a **alíquota de IPI com as Notas Complementares** (C252), as **partes, peças e pneumáticos**, que o Decreto traz e a LC 214 que li não (C253), o que é **veículo** na fração (C254) e a **devolução** (C255). Quatro viram **parâmetros por empresa com padrão visível e aviso**, como na Q201-4.
- **Documentação dos parâmetros** (regra do documento 201): **25 parâmetros** (7 legais, 14 chaves de decisão e 4 leituras provisórias), **34 efeitos**, **todos na escrituração do IBS e da CBS**, e 5 linhas novas no catálogo central. ECD, ECF e as obrigações de compensação ficam **sem efeito documentado** por falta de norma (C251).
- **Perguntas:** Q202-1 a Q202-11 (seção 7), cada uma com recomendação. **Para o contador:** C248 a C255 (Anexo E), que entram no documento 188.
- **Se você aprovar:** 1.173 entidades (+8), 13.336 campos (+132), 3.463 chaves estrangeiras (+18), 22 linhas de parâmetros legais, 25 de documentação, 34 de efeito, 5 do catálogo e 1 valor de domínio; os documentos 14 (D-N537) e 38 (seção 1.31) acompanham.

## 2. O que a lei e o decreto dizem

Li os arts. 309 a 316 da LC 214 e os arts. 518 a 527 do Decreto 12.955. O decreto repete a lei e acrescenta o que a lei deixou para ato do Poder Executivo; as diferenças estão na coluna da direita.

| Tema | Onde | O que diz | Diferença entre a LC e o Decreto |
|-------------|------------------------|--------------------------------|--------------------------------|
| Quem tem o crédito | LC 309, caput e § 1º; Decreto 518 | Projetos habilitados ao art. 11-C da Lei 9.440 e aos arts. 1º a 4º da Lei 9.826, de 2027 a 2032: projetos aprovados até 31/12/2024 de pessoas jurídicas habilitadas em 20/12/2023, e novos projetos aprovados até 31/12/2025 que ampliam ou reiniciam produção em planta já habilitada | Iguais |
| O que o projeto produz | LC 309, § 1º, I e § 2º; Decreto 518, §§ 1º e 2º | Veículos com motor elétrico capaz de tracionar sozinho (com ou sem motor a combustão a biocombustível); os projetos antigos também de veículos a combustão a biocombustível | **O Decreto soma partes, peças, componentes, conjuntos, subconjuntos e pneumáticos** (518, § 2º, III), que não achei no art. 309 (C253) |
| Requisitos | LC 309, §§ 2º a 6º; Decreto 518, §§ 3º a 6º, e 519 | Iniciar a produção de veículos até 01/01/2028; compromissos de investimento mínimo, produção mínima, processo produtivo básico, manutenção da produção e pesquisa, desenvolvimento e inovação de 10% do crédito; regularidade fiscal; comprovação no MDIC, que manda as auditorias à RFB todo ano; os Decretos 10.457 e 7.422 seguem valendo até o ato | O Decreto traz o inciso II do § 3º com os cinco compromissos; a LC põe a pesquisa e desenvolvimento no § 3º, I |
| Sem cumulação | LC 310; Decreto 520 | Não se soma a outro benefício fiscal federal da CBS do mesmo beneficiário | Iguais |
| Lei 9.440: percentual | LC 311; Decreto 521 | Percentual sobre as vendas no mercado interno do mês dos produtos do projeto: 11,60% até o 12º mês de fruição, 10% do 13º ao 48º e 8,70% do 49º ao 60º; reduzidos em 20% do inicial por ano, de 2029 a 2032; extinto em 2033 | **O Decreto escreve a matriz ano × faixa**; conferi que ela bate com a conta do § 3º da LC (Anexo C) |
| Base de cálculo | LC 311, §§ 1º e 2º; Decreto 521, §§ 1º e 2º | Não entram os tributos da venda e saem os descontos incondicionais; só vendas com CBS integral; ficam fora isentas, imunes, alíquota zero, reduzidas, suspensas, canceladas e devolvidas | **A LC fala em "impostos e contribuições incidentes"; o Decreto lista seis (ICMS, ICMS substituição, ISS, CBS, IBS e Imposto Seletivo) e não cita o IPI** (C249) |
| Lei 9.826: fórmula | LC 312; Decreto 522 | `CP = V × Al × (1 − Al) × F`; Al é a alíquota de IPI de 31/12/2025 da Tipi, com as Notas Complementares, nas posições 8702 a 8704; F é 32% (2027 e 2028), 25,60%, 19,20%, 12,80% e 6,40% (2032) | A LC chama (1 − Al) de "fator de eficiência", para cada posição da Tipi; mesma conta |
| Uso do crédito | LC 313; Decreto 523 | Só para compensar com débitos de CBS (art. 26, I) e com débitos próprios de tributos da RFB; não se transfere a outro estabelecimento; só a partir do mês seguinte; não se ressarce | **A LC deixa o rateio dos débitos próprios para ato do Poder Executivo; o Decreto o escreve** (§§ 2º e 3º): fração entre vendas de veículos do habilitado e de todos os estabelecimentos, nos três meses anteriores ao fato gerador (C250 e C254) |
| Descumprimento | LC 314; Decreto 524 e 525 | Cancelamento da habilitação com efeitos retroativos ou suspensão; a suspensão é por irregularidade fiscal e suspende o uso do crédito; sanada, o crédito pretérito pode ser usado | O parágrafo único é da LC; o Decreto o repete no art. 525 |
| Devolução | LC 315; Decreto 526 e 527 | Crédito apurado no período do ato × (100% − F1 × F2 × F3); cada F é a razão entre o realizado e o mínimo do ato, até 100%; o MDIC apura; juros de mora como os tributos federais; recolher até o último dia útil do mês seguinte ao cancelamento; cinco anos para iniciar o processo e para cobrar | Iguais |
| IPI de 2026 | LC 316 | Prorroga até 31/12/2026 os benefícios de **IPI** dos mesmos projetos; o crédito presumido do art. 11-C é a alíquota da Lei 10.485 vezes o valor das vendas vezes 0,75 | **Fora deste documento**: é IPI, e de 2026 |

## 3. O que o dicionário já tem

| Entidade | O que guarda hoje | O que falta para o B6 |
|---------------------------------|----------------------------------|----------------------------------|
| `Cad_Habilitacao_Regime_Especial` (versionada) | O titular, o tipo (domínio `tipo_regime_especial_federal`), o número do ato, a situação (ativa, suspensa, cancelada) e a vigência. Serve ao REIDI, ao REPES, ao IPI e à Suframa. | Um valor para o tipo (`regime_automotivo`) e os dados do projeto automotivo (lei, estabelecimento, início da fruição, período do crédito). |
| `Cad_Habilitacao_Suframa` | O molde: uma extensão 1:1 da habilitação geral, com os dados próprios do regime. | Nada: é o modelo que o B6 copia. |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Habilitacao`, `ID_Classificacao_NCM`, os campos `Veiculo_*` e os descontos do item. | Nada: o `ID_Habilitacao` já é a marca de que o item é do projeto. |
| `Mov_Apuracao_Tributo_Item` | Por item: forma de tributação, mecanismo de redução, valor desonerado e os tributos. | Nada: o B6 lê dele o que é "CBS integral" e os tributos que saem da base. |
| `Cad_Classificacao_Mercadoria` | A alíquota de IPI da Tipi, com vigência (`Aliquota_Ipi`). | Nada: a versão vigente em 31/12/2025 dá o Al. |
| `Mov_Credito_Fiscal`, `Mov_Credito_Fiscal_Aplicacao`, `Mov_Perdcomp` | O crédito, os usos (compensação com a CBS, declaração de compensação, ressarcimento) e o PER/DCOMP. | Uma origem nova (`presumido_automotivo`) e a ligação do uso ao limite mensal. |
| `Mov_Credito_Presumido_Zfm` e `Cad_Zfm_Alc_Regra` | O crédito presumido da ZFM e o catálogo de regras com vigência (documento 158). | Nada: o B6 segue o desenho, com outra entidade porque a fórmula e o uso são outros. |
| `Cad_Obrigacao_Parametro_Definicao` e a documentação do documento 201 | O catálogo central e a regra de que todo parâmetro tem efeito e obrigação. | Cinco linhas novas e as 25 documentações do B6. |
| `Mov_Titulo` | Os títulos a pagar, com `Origem_Tipo`. | Um valor novo para o título da devolução. |

## 4. Achados e leituras minhas

**4.1 A habilitação já existe e o B6 só a estende.** O titular, a situação e a vigência estão na habilitação geral. A suspensão por irregularidade fiscal (art. 525) é uma **versão nova** da habilitação com `Situacao_Habilitacao = suspensa`, e o parágrafo único (o crédito pretérito volta a poder ser usado quando sanada) é a versão seguinte com `ativa`. Por isso não criei entidade de ocorrência, como a Suframa precisou.

**4.2 O item de venda já tem a marca.** O `ID_Habilitacao` do item de venda e os campos `Veiculo_*` já existem. A base do crédito é o conjunto de itens de saída do estabelecimento, no mês, com a habilitação marcada. O Motor **sugere a marca** quando o estabelecimento e a NCM batem com a lista de produtos do projeto; sem a marca o item não entra e há aviso.

**4.3 Duas fórmulas, uma só apuração.** O projeto é de uma lei ou de outra, e a fórmula segue a lei. A apuração mensal tem um cabeçalho (a base, o mês de fruição e o crédito) e, para a Lei 9.826, uma linha por NCM, porque o Al é de cada posição e a conta não é linear no total.

**4.4 Leitura minha: o mês de fruição conta do início da fruição do benefício.** A lei diz "mês de fruição do benefício" e dá três faixas de 12, 36 e 12 meses. Não diz se o mês é contado desde o início da fruição do benefício original (que pode ter começado antes de 2027) ou se recomeça com a CBS. Li a primeira: a habilitação guarda a **data de início da fruição** e o Motor conta os meses dela. Depois do 60º mês não há percentual, e o crédito do mês é zero. O usuário pode **informar o mês** na apuração. Vira o parâmetro `credito_auto_contagem_mes_fruicao` (padrão provisório `desde_inicio_fruicao`) e a C248.

**4.5 Leitura minha: o IPI fica na base.** A LC 214 diz que não entram "os impostos e as contribuições incidentes sobre a operação"; o Decreto lista seis tributos e não cita o IPI. Segui o Decreto: o IPI **fica na base**, e o Motor avisa quando o item tem IPI destacado. Vira o parâmetro `credito_auto_ipi_fora_da_base` (padrão provisório falso) e a C249.

**4.6 Leitura minha: o limite é mensal e não acumula.** O art. 523, § 2º, diz que os débitos próprios são os débitos federais do mês multiplicados pela fração. Não diz se o limite que sobrou num mês soma ao seguinte. Li que **não acumula**, e que os tributos que entram nos débitos são os tributos federais que o ERP apura no mês, com os acréscimos legais. Viram dois parâmetros (`credito_auto_limite_acumula` e `credito_auto_tributos_debito_proprio`, com padrões provisórios) e a C250.

**4.7 A alíquota Al tem duas fontes.** A lei manda a alíquota de IPI de 31/12/2025, com as Notas Complementares. O Motor lê `Cad_Classificacao_Mercadoria.Aliquota_Ipi` da versão dessa data. Como a Tipi muda e as Notas Complementares podem mudar a alíquota por produto, o produto do projeto pode **trazer a alíquota informada**, que vale no lugar da lida e fica gravada na apuração com a origem. A C252 pergunta qual é a fonte certa.

**4.8 O ERP não conversa com o MDIC.** Os compromissos, a auditoria e o cancelamento são do MDIC. O ERP **registra** o que o ato e a auditoria dizem (o mínimo, o realizado, a situação) e usa o registro para os avisos e para a conferência da devolução, como o documento 150 fez com o auto de infração (D-N284). O valor da devolução é o que o MDIC apurou; o que o ERP calcula é só **conferência**.

**4.9 As partes, peças e pneumáticos estão só no Decreto.** O art. 518, § 2º, III, do Decreto inclui esses produtos no projeto; o art. 309 da LC 214 que li não tem a alínea. Pus a marca `Abrange_Partes_Pecas_Pneumaticos` e um **aviso permanente** enquanto a C253 não for respondida. Não inventei fórmula própria para elas: seguem a lei do projeto.

**4.10 O IPI de 2026 fica fora.** O art. 316 da LC 214 prorroga os benefícios de **IPI** dos mesmos projetos até 31/12/2026. É outro tributo e é do ano que está acabando; não desenhei. Se algum cliente precisar do crédito presumido de IPI de 2026, é outro documento.

**4.11 Efeito nas obrigações.** O crédito aparece na apuração da escrituração do IBS e da CBS (que não tem leiaute fechado) e é usado em compensações com débitos federais por declaração de compensação. **Não encontrei norma** sobre o efeito nas demais obrigações (ECD, ECF, DCTFWeb): não documentei efeito algum nelas, e a C251 pergunta.

## 5. Proposta

### 5.1 Nenhum domínio novo

O B6 **não cria domínio**. Entra **um valor novo** em `tipo_regime_especial_federal`, domínio aberto de `Cad_Classe_Sistema`: **`regime_automotivo`** (Anexo D). As enumerações das entidades novas ficam nas próprias entidades.

### 5.2 As oito entidades

| Entidade | Para quê | Vigência | Campos |
|--------------------------------|---------------------------------------------------|---------|-------|
| `Cad_Habilitacao_Automotiva` | A parte automotiva da habilitação: o projeto aprovado nos termos do art. | sim | 22 |
| `Cad_Habilitacao_Automotiva_Produto` | Os produtos do projeto: o que a habilitação alcança, por NCM. | não | 10 |
| `Cad_Credito_Automotivo_Parametro` | Os parâmetros legais do crédito presumido automotivo: os percentuais por faixa do mês de fruição (art. | sim | 16 |
| `Mov_Credito_Automotivo_Apuracao` | A apuração mensal do crédito presumido de um estabelecimento habilitado: a base (vendas no mercado interno com CBS integral, menos as exclusões), o mês de fruição, o percentual ou o fator, o crédito calculado e a data a partir da qual ele pode ser usado. | não | 20 |
| `Mov_Credito_Automotivo_Apuracao_Ncm` | A base por NCM do mês, para a fórmula do IPI da Lei 9.826 (`CP = V × Al × (1 − Al) × F`): a alíquota de IPI é a de cada posição, por isso a conta é por NCM. | não | 9 |
| `Mov_Credito_Automotivo_Debitos_Proprios` | O limite mensal de uso do crédito: os débitos federais do mês multiplicados pela fração entre as vendas de veículos do estabelecimento habilitado e as de todos os estabelecimentos da pessoa jurídica nos três meses anteriores (art. | não | 14 |
| `Mov_Habilitacao_Automotiva_Compromisso` | Os compromissos do ato concessório e o que se cumpriu: investimento mínimo, produção mínima, processo produtivo básico, manutenção da produção e pesquisa, desenvolvimento e inovação de 10% do crédito. | não | 14 |
| `Mov_Credito_Automotivo_Devolucao` | A devolução do crédito quando a habilitação é cancelada (art. | não | 26 |

Em `Cad_Habilitacao_Automotiva` e em `Cad_Credito_Automotivo_Parametro` valem as convenções da Fase 0: `ID_X` é a identidade, `ID_X_Versao` a chave da versão, e `Vigencia_Inicio`, `Vigencia_Fim` (31/12/9999 quando em aberto) e `Motivo_Vigencia` fecham cada linha. Nas outras seis, que não têm vigência, o que muda de valor entra como linha nova do mês (apuração, limite) ou como atualização do registro (compromisso, devolução).

#### `Cad_Habilitacao_Automotiva` (Contabilidade & Fiscal, com vigência, 22 campos)

A parte automotiva da habilitação: o projeto aprovado nos termos do art. 11-C da Lei 9.440/1997 ou dos arts. 1º a 4º da Lei 9.826/1999, o estabelecimento incentivado, o ato concessório, o início da fruição e o período do crédito. Especializa `Cad_Habilitacao_Regime_Especial` (tipo `regime_automotivo`) do mesmo jeito que `Cad_Habilitacao_Suframa` o faz para a Suframa. O titular, a situação (ativa, suspensa, cancelada) e o número do ato ficam na habilitação geral.

| Campo | Tipo | Descrição |
|------------------------|--------------------------------------|--------------------------------------|
| `ID_Habilitacao_Automotiva` | identificador | Chave. |
| `ID_Habilitacao_Automotiva_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Habilitacao_Automotiva_Versao). Fase 0, seção 2. |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) --- identidade | A habilitação de tipo `regime_automotivo` (valor novo em `tipo_regime_especial_federal`). O titular é a pessoa jurídica habilitada. |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento incentivado, na região incentivada. O crédito só se usa para os débitos próprios dele (Decreto 12.955, art. 523, § 1º, II). |
| `Lei_Origem` | enumeração {lei_9440_art_11c, lei_9826_arts_1_a_4} | De qual lei vem o projeto. Decide a fórmula: percentual sobre as vendas (Lei 9.440, art. 11-C; Decreto, art. 521) ou a fórmula do IPI (Lei 9.826; Decreto, art. 522). |
| `Condicao_Projeto` | enumeração {projeto_aprovado_ate_2024, novo_projeto_aprovado_ate_2025} | Projeto aprovado até 31/12/2024 de pessoa jurídica habilitada em 20/12/2023, ou novo projeto aprovado até 31/12/2025 que amplia ou reinicia produção em planta já habilitada (art. 518, § 1º, II). |
| `Abrange_Veiculo_Eletrico` | booleano | O projeto produz veículos com motor elétrico capaz de tracionar sozinho, com ou sem motor a combustão a biocombustível (art. 518, § 2º, I). |
| `Abrange_Veiculo_Combustao_Biocombustivel` | booleano | O projeto produz veículos de motor a combustão com biocombustível (art. 518, § 2º, II). |
| `Abrange_Partes_Pecas_Pneumaticos` | booleano | O projeto produz partes, peças, conjuntos, subconjuntos e pneumáticos para veículos elétricos (art. 518, § 2º, III). Não achei esta alínea no texto do art. 309 da LC 214 que li (C253). |
| `Numero_Ato_Concessorio` | código (até 40) | O número do ato concessório do benefício, que fixa os compromissos e o período do crédito. |
| `Data_Ato_Concessorio` | data | A data do ato concessório. |
| `Data_Aprovacao_Projeto` | data | A data da aprovação do projeto, que decide a condição do projeto. |
| `Data_Inicio_Fruicao` | data | O primeiro mês de fruição do benefício. O Motor conta daqui o mês de fruição das faixas do art. 521 (leitura minha, C248). |
| `Periodo_Credito_Inicio` | competência | Primeiro mês do período do crédito fixado no ato concessório; é a base da devolução do art. 526. |
| `Periodo_Credito_Fim` | competência | Último mês do período do crédito. |
| `Data_Limite_Inicio_Producao` | data | O prazo para iniciar a produção de veículos no estabelecimento incentivado: 01/01/2028 (art. 518, § 3º, I). |
| `Data_Inicio_Producao_Veiculos` | data, opcional | Quando a produção de veículos de fato começou. Vazia depois do prazo gera aviso. |
| `Normas_Anteriores_Vigentes` | booleano | Verdadeiro enquanto o ato do Poder Executivo do § 4º não sair e o ato concessório segue o Decreto 10.457/2020 ou o Decreto 7.422/2010 (art. 518, § 5º). |
| `Fundamento_Legal` | texto, opcional | Os artigos da LC 214 e do Decreto. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Habilitacao_Automotiva_Produto` (Contabilidade & Fiscal, sem vigência, 10 campos)

Os produtos do projeto: o que a habilitação alcança, por NCM. É a lista que o Motor usa para marcar os itens de venda (`Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao`) e, no projeto da Lei 9.826, a alíquota de IPI de cada posição.

| Campo | Tipo | Descrição |
|-----------------------|-----------------------------------|------------------------------------------|
| `ID_Habilitacao_Automotiva_Produto` | identificador | Chave. |
| `ID_Habilitacao_Automotiva` | referência (Cad_Habilitacao_Automotiva) | A habilitação automotiva a que o produto pertence. |
| `ID_Classificacao` | referência (Cad_Classificacao_Mercadoria) | A NCM do produto. Na Lei 9.826 vale a posição 8702, 8703 ou 8704 (Decreto, art. 522). |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico), opcional | O produto do cadastro, quando o projeto aponta um item específico. |
| `Descricao_No_Projeto` | texto, opcional | Como o produto aparece no ato concessório. |
| `Aliquota_Ipi_Referencia` | número, opcional | A alíquota de IPI vigente em 31/12/2025 conforme a Tipi, com as Notas Complementares. Vazia: o Motor lê `Cad_Classificacao_Mercadoria.Aliquota_Ipi` da versão da data de referência. Informar aqui congela o valor do ato (C252). |
| `Origem_Aliquota_Ipi` | enumeração {tipi_na_data_referencia, informada}, opcional | De onde vem a alíquota usada: da Tipi na data de referência ou informada por quem cadastra. |
| `Data_Inclusao` | data | Desde quando o produto está no projeto. |
| `Data_Exclusao` | data, opcional | Até quando; vazia enquanto o produto estiver no projeto. |
| `Observacao` | texto, opcional | Anotação livre. |

#### `Cad_Credito_Automotivo_Parametro` (Contabilidade & Fiscal, com vigência, 16 campos)

Os parâmetros legais do crédito presumido automotivo: os percentuais por faixa do mês de fruição (art. 521), os fatores multiplicadores da fórmula do IPI (art. 522), a data de referência da alíquota de IPI e o percentual mínimo de pesquisa e desenvolvimento (art. 518, § 3º, II, e). Uma linha por valor, com vigência, como `Cad_Zfm_Alc_Regra`.

| Campo | Tipo | Descrição |
|-----------------------|--------------------------------------|--------------------------------------|
| `ID_Credito_Automotivo_Parametro` | identificador | Chave. |
| `ID_Credito_Automotivo_Parametro_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Credito_Automotivo_Parametro_Versao). Fase 0, seção 2. |
| `Codigo` | código (até 60) --- identidade | Estável, em minúsculas (por exemplo, `auto_pct_faixa_1_2027`). |
| `Tipo_Parametro` | enumeração {percentual_faixa_fruicao, fator_multiplicador_ipi, data_referencia_aliquota_ipi, pdi_minimo_sobre_credito} | `percentual_faixa_fruicao`: percentual do art. 521. `fator_multiplicador_ipi`: fator F do art. 522. `data_referencia_aliquota_ipi`: a data da alíquota de IPI (31/12/2025). `pdi_minimo_sobre_credito`: o mínimo de pesquisa e desenvolvimento, 10% do crédito apurado. |
| `Lei_Origem` | enumeração {lei_9440_art_11c, lei_9826_arts_1_a_4, ambas} | A lei do projeto a que o parâmetro se aplica. |
| `Mes_Fruicao_Inicial` | número inteiro, opcional | Primeiro mês de fruição da faixa (1, 13 ou 49). Só no percentual por faixa. |
| `Mes_Fruicao_Final` | número inteiro, opcional | Último mês de fruição da faixa (12, 48 ou 60). Só no percentual por faixa. |
| `Valor_Percentual` | número, opcional | O percentual ou o fator, em pontos percentuais (11,60 é onze inteiros e sessenta centésimos). Vazio na data de referência. |
| `Data_Referencia` | data, opcional | Só no tipo `data_referencia_aliquota_ipi`. |
| `Origem_Regra` | enumeração {lei, decreto} | `lei` quando a LC 214 e o Decreto dizem o mesmo; `decreto` quando só o Decreto traz o número. Os percentuais de 2029 a 2032 são `lei` pela conta do art. 311, § 3º, da LC 214, que bate com as tabelas do art. 521. |
| `Fundamento_Legal` | texto | Os artigos da LC 214 e do Decreto. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Mov_Credito_Automotivo_Apuracao` (Contabilidade & Fiscal, sem vigência, 20 campos)

A apuração mensal do crédito presumido de um estabelecimento habilitado: a base (vendas no mercado interno com CBS integral, menos as exclusões), o mês de fruição, o percentual ou o fator, o crédito calculado e a data a partir da qual ele pode ser usado. Guarda a memória de cálculo que o auditor pede. O crédito nasce em `Mov_Credito_Fiscal` com origem `presumido_automotivo`.

| Campo | Tipo | Descrição |
|------------------------|-----------------------------------|------------------------------------------|
| `ID_Credito_Automotivo_Apuracao` | identificador | Chave. |
| `ID_Habilitacao_Automotiva` | referência (Cad_Habilitacao_Automotiva) | A habilitação apurada. |
| `Competencia` | competência | O mês das vendas. |
| `Lei_Origem` | enumeração {lei_9440_art_11c, lei_9826_arts_1_a_4} | Copiada da habilitação na data da apuração, para a memória de cálculo. |
| `Mes_Fruicao_Calculado` | número inteiro, opcional | O mês de fruição da competência, contado de `Cad_Habilitacao_Automotiva.Data_Inicio_Fruicao` (ou de 01/2027, conforme o parâmetro de contagem). Só na Lei 9.440. |
| `Mes_Fruicao_Informado` | número inteiro, opcional | O mês de fruição que o usuário informa quando discorda do calculado (por exemplo, pelo ato concessório). Quando preenchido, vale no lugar do calculado, e o Motor avisa. |
| `ID_Credito_Automotivo_Parametro` | referência (Cad_Credito_Automotivo_Parametro), opcional | A linha do percentual por faixa usada. Só na Lei 9.440; na Lei 9.826 a linha é a do fator, na linha de cada NCM. |
| `Valor_Vendas_Projeto` | número | As vendas dos produtos do projeto no mercado interno no mês (itens com `Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao` da habilitação). |
| `Valor_Vendas_Sem_Cbs_Integral` | número | As vendas isentas, imunes, fora da incidência, com alíquota zero, com redução de alíquota ou de base, ou com suspensão: saem da base (art. 521, § 2º, I). |
| `Valor_Vendas_Canceladas_Devolvidas` | número | As vendas canceladas e as devolvidas: saem da base (art. 521, § 2º, II). |
| `Valor_Tributos_Excluidos` | número | ICMS, ICMS substituição, ISS, CBS, IBS e Imposto Seletivo da operação: saem da base (art. 521, § 1º, I). O IPI só sai se o parâmetro mandar (C249). |
| `Valor_Descontos_Incondicionais` | número | Os descontos incondicionais: saem da base (art. 521, § 1º, II). Desconto condicional não sai. |
| `Valor_Base_Calculo` | número | Calculado: as vendas menos as quatro exclusões acima. Na Lei 9.826 é a soma das bases por NCM. |
| `Percentual_Aplicado` | número, opcional | Na Lei 9.440: o percentual da faixa do mês de fruição. Vazio na Lei 9.826. |
| `Valor_Credito_Calculado` | número | Calculado. Lei 9.440: base × percentual. Lei 9.826: soma dos créditos por NCM (`Mov_Credito_Automotivo_Apuracao_Ncm`). Zero depois de 2032 e quando a habilitação está cancelada. |
| `Data_Disponivel_Uso` | data | O primeiro dia do mês seguinte à competência: o crédito só se usa a partir daí (art. 523, § 1º, II). |
| `ID_Credito` | referência (Mov_Credito_Fiscal), opcional | O crédito gerado (`Origem` = `presumido_automotivo`, CBS). |
| `Regra_Provisoria` | booleano | Verdadeiro quando o cálculo usou parâmetro provisório ou padrão visível (todas as linhas de `Cad_Credito_Automotivo_Parametro` nascem provisórias). |
| `Memoria_Calculo` | texto | O cálculo escrito: vendas, exclusões, base, mês de fruição, percentual ou fator, crédito. |
| `Aviso` | texto, opcional | Os avisos da seção 6 que valeram para esta apuração. |

#### `Mov_Credito_Automotivo_Apuracao_Ncm` (Contabilidade & Fiscal, sem vigência, 9 campos)

A base por NCM do mês, para a fórmula do IPI da Lei 9.826 (`CP = V × Al × (1 − Al) × F`): a alíquota de IPI é a de cada posição, por isso a conta é por NCM. Na Lei 9.440 a linha não é usada.

| Campo | Tipo | Descrição |
|-----------------------|------------------------------------|-----------------------------------------|
| `ID_Credito_Automotivo_Apuracao_Ncm` | identificador | Chave. |
| `ID_Credito_Automotivo_Apuracao` | referência (Mov_Credito_Automotivo_Apuracao) | A apuração do mês. |
| `ID_Classificacao` | referência (Cad_Classificacao_Mercadoria) | A NCM (posição 8702 a 8704). |
| `Valor_Base_Ncm` | número | A base da NCM no mês, depois das mesmas exclusões da apuração. |
| `Aliquota_Ipi_Referencia` | número | Al: a alíquota de IPI vigente em 31/12/2025 da NCM, gravada na apuração. |
| `Origem_Aliquota_Ipi` | enumeração {tipi_na_data_referencia, informada_no_projeto} | De onde veio Al: da Tipi na data de referência ou do produto do projeto. |
| `Fator_Multiplicador` | número | F do ano (32%, 25,60%, 19,20%, 12,80% ou 6,40%), lido de `Cad_Credito_Automotivo_Parametro`. |
| `ID_Credito_Automotivo_Parametro` | referência (Cad_Credito_Automotivo_Parametro) | A linha do fator usada. |
| `Valor_Credito_Ncm` | número | Calculado: `Valor_Base_Ncm × Al × (1 − Al) × F`, com Al e F em fração. |

#### `Mov_Credito_Automotivo_Debitos_Proprios` (Contabilidade & Fiscal, sem vigência, 14 campos)

O limite mensal de uso do crédito: os débitos federais do mês multiplicados pela fração entre as vendas de veículos do estabelecimento habilitado e as de todos os estabelecimentos da pessoa jurídica nos três meses anteriores (art. 523, §§ 2º e 3º). Cada uso do crédito consome este limite.

| Campo | Tipo | Descrição |
|---------------------------|----------------------------|---------------------------------------------|
| `ID_Credito_Automotivo_Debitos_Proprios` | identificador | Chave. |
| `ID_Habilitacao_Automotiva` | referência (Cad_Habilitacao_Automotiva) | A habilitação. |
| `Competencia` | competência | O mês do fato gerador dos tributos que se quer compensar. |
| `Competencia_Base_Inicio` | competência | Primeiro dos três meses anteriores. |
| `Competencia_Base_Fim` | competência | Último dos três meses anteriores (o mês imediatamente anterior ao fato gerador). |
| `Valor_Vendas_Veiculos_Habilitado` | número | As vendas de veículos produzidos no estabelecimento habilitado nos três meses, pelas notas fiscais eletrônicas, sem canceladas, devolvidas, tributos e descontos incondicionais (art. 523, § 3º). |
| `Valor_Vendas_Veiculos_Total` | número | As vendas de veículos de todos os estabelecimentos da pessoa jurídica nos mesmos três meses, com as mesmas exclusões. |
| `Fracao_Debitos_Proprios` | número, opcional | Calculado: habilitado ÷ total. Vazio quando o total é zero; aí o limite é zero e o ERP avisa. |
| `Valor_Debitos_Federais_Mes` | número | Os débitos da pessoa jurídica nos impostos e contribuições federais do mês, com os acréscimos legais, dos tributos que o parâmetro de composição manda somar (C250). |
| `Valor_Limite_Uso` | número | Calculado: débitos federais do mês × fração. O máximo que o crédito pode abater no mês. |
| `Valor_Utilizado_Mes` | número | Calculado: a soma dos usos do mês (`Mov_Credito_Fiscal_Aplicacao` ligados a esta linha), na compensação com a CBS e na declaração de compensação. |
| `Saldo_Limite_Mes` | número | Calculado: limite menos utilizado. Negativo gera aviso. |
| `Regra_Provisoria` | booleano | Verdadeiro quando a composição dos débitos usou o padrão visível. |
| `Memoria_Calculo` | texto | O cálculo escrito. |

#### `Mov_Habilitacao_Automotiva_Compromisso` (Contabilidade & Fiscal, sem vigência, 14 campos)

Os compromissos do ato concessório e o que se cumpriu: investimento mínimo, produção mínima, processo produtivo básico, manutenção da produção e pesquisa, desenvolvimento e inovação de 10% do crédito. Alimenta os fatores F1, F2 e F3 da devolução e os avisos. O ERP só registra o que o ato e a auditoria do MDIC dizem (D-N284).

| Campo | Tipo | Descrição |
|-----------------------|--------------------------------------|--------------------------------------|
| `ID_Habilitacao_Automotiva_Compromisso` | identificador | Chave. |
| `ID_Habilitacao_Automotiva` | referência (Cad_Habilitacao_Automotiva) | A habilitação. |
| `Tipo_Compromisso` | enumeração {investimento_minimo, producao_minima, processo_produtivo_basico, manutencao_producao, pdi_sobre_credito} | Os cinco compromissos do art. 518, § 3º, II. |
| `Periodo_Inicio` | data | Início do período a que o mínimo e o realizado se referem. |
| `Periodo_Fim` | data | Fim do período. |
| `Unidade_Medida` | texto, opcional | Reais, unidades, meses ou "cumprido" (processo produtivo básico). |
| `Valor_Minimo_Ato` | número, opcional | O mínimo fixado no ato concessório. No `pdi_sobre_credito`, o Motor calcula 10% do crédito apurado e grava aqui. |
| `Valor_Realizado` | número, opcional | O que se realizou no período. |
| `Percentual_Cumprimento` | número, opcional | Calculado: realizado ÷ mínimo, limitado a 100% (art. 526, § 1º, II). |
| `Fonte` | enumeração {ato_concessorio, auditoria_mdic, informado_usuario} | De onde vem o dado. |
| `Data_Auditoria` | data, opcional | Quando o MDIC auditou e mandou o resultado à RFB (art. 519, parágrafo único). |
| `Situacao` | enumeração {em_andamento, cumprido, descumprido} | O estado do compromisso, informado ou conferido. |
| `ID_Documento` | referência (Cad_Documento), opcional | O ato, o laudo ou a auditoria. |
| `Observacao` | texto, opcional | Anotação livre. |

#### `Mov_Credito_Automotivo_Devolucao` (Contabilidade & Fiscal, sem vigência, 26 campos)

A devolução do crédito quando a habilitação é cancelada (art. 526): o crédito apurado no período vezes 100% menos o produto de F1, F2 e F3. O MDIC apura o valor; o ERP guarda o que o MDIC apurou, calcula a conta como conferência, avisa da divergência, gera o título a pagar e conta o prazo de cinco anos.

| Campo | Tipo | Descrição |
|---------------------|---------------------------------------|---------------------------------------|
| `ID_Credito_Automotivo_Devolucao` | identificador | Chave. |
| `ID_Habilitacao_Automotiva` | referência (Cad_Habilitacao_Automotiva) | A habilitação cancelada. |
| `Data_Ciencia_Descumprimento` | data | A ciência do descumprimento; o processo de cancelamento começa em até cinco anos dela (art. 527, I). |
| `Data_Cancelamento` | data | O cancelamento da habilitação; o recolhimento vence no último dia útil do mês seguinte (art. 527, III). |
| `Periodo_Credito_Inicio` | competência | Início do período do crédito fixado no ato concessório. |
| `Periodo_Credito_Fim` | competência | Fim do período. |
| `Valor_Credito_Apurado_Periodo` | número | Calculado: a soma de `Valor_Credito_Calculado` das apurações do período. |
| `Valor_Investimentos_Realizados` | número | Somatório dos investimentos realizados no período do crédito (de `Mov_Habilitacao_Automotiva_Compromisso`). |
| `Valor_Investimentos_Minimo` | número | O volume mínimo de investimentos do ato. |
| `Fator_F1` | número | Calculado: investimentos realizados ÷ mínimo, no máximo 100%. |
| `Valor_Producao_Realizada` | número | Somatório dos volumes de produção realizados no período do crédito. |
| `Valor_Producao_Minima` | número | O volume mínimo de produção do ato. |
| `Fator_F2` | número | Calculado: produção realizada ÷ mínima, no máximo 100%. |
| `Prazo_Manutencao_Realizado_Meses` | número inteiro | O prazo em que a produção se manteve no estabelecimento, inclusive depois do fim do benefício. |
| `Prazo_Manutencao_Minimo_Meses` | número inteiro | O prazo mínimo do ato, inclusive o período depois do fim do benefício. |
| `Fator_F3` | número | Calculado: prazo realizado ÷ mínimo, no máximo 100%. |
| `Percentual_Devolucao` | número | Calculado: 100% menos F1 × F2 × F3. |
| `Valor_Devolucao_Calculado` | número | Calculado: crédito apurado no período × percentual de devolução. |
| `Valor_Devolucao_Apurado_Mdic` | número, opcional | O valor que o MDIC apurou no encerramento do processo (art. 527, I). É o que vale; o calculado confere. |
| `Valor_Juros_Mora` | número, opcional | Os juros de mora informados, na forma dos tributos federais, contados do período em que ocorreu o fato do cancelamento (art. 527, II). O ERP não os calcula. |
| `Divergencia_Mdic` | booleano | Calculado: o apurado pelo MDIC difere do calculado. |
| `Data_Vencimento_Recolhimento` | data | O último dia útil do mês seguinte ao cancelamento (art. 527, III). |
| `ID_Titulo` | referência (Mov_Titulo), opcional | O título a pagar da devolução (`Origem_Tipo` = `devolucao_credito_automotivo`). |
| `Data_Limite_Cobranca` | data | Cinco anos a partir do primeiro dia do mês seguinte àquele em que o recolhimento deveria ter sido feito (art. 527, parágrafo único). |
| `Situacao` | enumeração {em_apuracao, apurada, titulo_gerado, recolhida, prescrita} | O estado da devolução. |
| `Memoria_Calculo` | texto | A conta escrita. |

### 5.3 O que muda em entidades que já existem

**Um campo novo:**

| Entidade | Campo | Tipo | Para quê |
|----------------|--------------------|------------------------------|---------------------------------|
| `Mov_Credito_Fiscal_Aplicacao` | `ID_Credito_Automotivo_Debitos_Proprios` | referência (Mov_Credito_Automotivo_Debitos_Proprios), opcional | O limite mensal que o uso do crédito presumido automotivo consumiu. Só quando o crédito tem `Origem` = `presumido_automotivo`. Aviso quando o uso passa do limite. |

**Textos, enumerações e carga** (sem campo novo):

| Entidade | Mudança |
|--------------------------------------------------|--------------------------------------------------|
| `Mov_Credito_Fiscal.Origem` | Um valor novo, **`presumido_automotivo`**. O crédito é de CBS e usa o mesmo ciclo de estados dos demais; não tem prazo de utilização na lei, então `Data_Limite_Utilizacao` fica vazia. |
| `Mov_Titulo.Origem_Tipo` | Um valor novo, **`devolucao_credito_automotivo`**: a devolução do art. 526 gera título a pagar, como o `arrendamento_parcela` do documento 200. |
| `Cad_Habilitacao_Regime_Especial.Numero_Habilitacao` | **Só texto:** a descrição passa a dizer que, no regime automotivo, o número é o do **ato concessório**, que vem do MDIC e não da Receita. |
| `Cad_Classe_Sistema` | **Só carga:** `tipo_regime_especial_federal` ganha `regime_automotivo`. |
| `Cad_Obrigacao_Parametro_Definicao` | **Só carga:** cinco linhas novas, em `ESCRITURACAO_IBS_CBS` (Anexo D). |
| `Cad_Parametro_Documentacao` e `Cad_Parametro_Efeito_Obrigacao` (documento 201) | **Só carga:** 25 e 34 linhas do B6 (Anexos A e B), pela regra da Q201-3. |
| `Mov_Nota_Fiscal_Saida_Item`, `Mov_Apuracao_Tributo_Item`, `Cad_Classificacao_Mercadoria`, `Mov_Perdcomp` | **Nenhum campo novo:** o B6 só lê. |

### 5.4 Como o crédito é calculado

O Motor calcula **por mês**, no fechamento da competência. O ERP **calcula, grava e avisa; não bloqueia**. Os números dos exemplos são **inventados**, só para mostrar a conta.

- **Passo 1. Acha a habilitação.** Lê `Cad_Habilitacao_Regime_Especial` do tipo `regime_automotivo` e a extensão `Cad_Habilitacao_Automotiva` do estabelecimento, com vigência na competência. Sem habilitação ativa, o crédito do mês é zero (cancelada) ou o uso fica suspenso (suspensa, seção 5.5). A lei do projeto (`Lei_Origem`) escolhe a fórmula.
- **Passo 2. Junta os itens.** Os itens de saída do estabelecimento, no mês, com `Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao` igual à habilitação. O Motor sugere a marca quando a NCM bate com `Cad_Habilitacao_Automotiva_Produto`; item da NCM do projeto sem a marca gera aviso.
- **Passo 3. Tira o que a lei manda tirar.** Do total das vendas dos itens saem: as vendas **sem CBS integral** (isentas, imunes, fora da incidência, com alíquota zero, com redução de alíquota ou de base, ou com suspensão, lidas de `Mov_Apuracao_Tributo_Item`: forma de tributação, mecanismo de redução e valor desonerado); as **canceladas e devolvidas**; os **tributos da operação** (ICMS, ICMS substituição, ISS, CBS, IBS e Imposto Seletivo; o IPI só se o parâmetro mandar); e os **descontos incondicionais** (`Valor_Desconto_Item`). O desconto condicional não sai. O resultado é `Valor_Base_Calculo`.
- **Passo 4. Aplica a fórmula da lei do projeto.**
  - **Lei 9.440 (`lei_9440_art_11c`).** Calcula o **mês de fruição** (`Mes_Fruicao_Calculado` = meses entre `Data_Inicio_Fruicao` e a competência, mais um, ou o `Mes_Fruicao_Informado`), escolhe em `Cad_Credito_Automotivo_Parametro` a linha do ano e da faixa e calcula **crédito = base × percentual**. Exemplo: em 2027, mês 5, base de R$ 80.000.000 e percentual de 11,60%: crédito de R$ 9.280.000. Depois do 60º mês não há linha, e o crédito do mês é zero, com aviso.
  - **Lei 9.826 (`lei_9826_arts_1_a_4`).** Para cada NCM (posição 8702 a 8704), lê a alíquota **Al** (do produto do projeto, se informada, ou de `Cad_Classificacao_Mercadoria.Aliquota_Ipi` na versão de 31/12/2025) e o fator **F** do ano, e calcula **crédito da NCM = base da NCM × Al × (1 − Al) × F**. Exemplo: base de R$ 50.000.000, Al de 10% e F de 32% (2027): 50.000.000 × 0,10 × 0,90 × 0,32 = R$ 1.440.000. O crédito do mês é a soma dos créditos das NCMs, gravados em `Mov_Credito_Automotivo_Apuracao_Ncm`.
- **Passo 5. Aplica o fim do benefício.** Competência de 2033 em diante: não há linha de parâmetro (o crédito está extinto) e o crédito é zero, com aviso.
- **Passo 6. Grava.** Cria `Mov_Credito_Automotivo_Apuracao` com a memória de cálculo e cria o crédito em `Mov_Credito_Fiscal` (CBS, `Origem` = `presumido_automotivo`), com `Data_Apropriacao` e `Data_Disponivel_Uso` no primeiro dia do mês seguinte. Marca `Regra_Provisoria` quando usou algum padrão provisório.

### 5.5 Uso do crédito e limite mensal

O crédito é usado nas **duas formas** do art. 523: **compensação com débitos de CBS** (art. 26, I; `Forma_Utilizacao` = `compensacao_cbs`) e **compensação com débitos próprios de tributos federais** por declaração de compensação (`declaracao_compensacao`, com `Mov_Perdcomp`). Cada uso é uma linha de `Mov_Credito_Fiscal_Aplicacao`, ligada à linha do limite do mês pelo campo novo.

- **Limite do mês.** `Mov_Credito_Automotivo_Debitos_Proprios`, uma linha por habilitação e mês do fato gerador: `Valor_Limite_Uso` = `Valor_Debitos_Federais_Mes` × `Fracao_Debitos_Proprios`, com a fração = vendas de veículos do estabelecimento habilitado ÷ vendas de veículos de todos os estabelecimentos, **nos três meses anteriores** ao fato gerador (art. 523, §§ 2º e 3º). Exemplo: débitos federais de R$ 40.000.000, vendas do habilitado de R$ 300.000.000 e totais de R$ 900.000.000 nos três meses: fração de 1/3 e limite de R$ 13.333.333,33. O uso do mês não passa do limite do mês (padrão provisório, C250); passou, o ERP avisa.
- **Só a partir do mês seguinte.** Uso com data anterior a `Data_Disponivel_Uso` gera aviso (art. 523, § 1º, II).
- **O que é vedado.** O crédito **não pode ser ressarcido** nem **transferido** a outro estabelecimento (art. 523, § 1º, I e III): ressarcimento (`pedido_ressarcimento`), transferência por sucessão e transferência de cooperativa em crédito com origem `presumido_automotivo` geram aviso. Compensação com débitos de **outro** estabelecimento da pessoa jurídica gera aviso.
- **Sem cumulação.** Se o beneficiário tem, na mesma competência, outro benefício federal de CBS (por exemplo, um crédito presumido de outra habilitação), o ERP avisa (art. 520).

### 5.6 Suspensão, cancelamento e devolução

- **Suspensão (art. 525).** A irregularidade fiscal suspende o **uso** do crédito, e o crédito do mês continua nascendo. No ERP é uma **versão nova** de `Cad_Habilitacao_Regime_Especial` com `Situacao_Habilitacao = suspensa`: o uso na data da suspensão gera aviso. Sanada, vem outra versão `ativa` e o crédito pretérito volta a poder ser usado, sem prazo. O ERP **não suspende sozinho**: a suspensão é ato, e quem a registra é o usuário.
- **Cancelamento (art. 526).** A habilitação passa a `cancelada` com efeito retroativo. O MDIC apura a devolução; o processo começa em até cinco anos da ciência do descumprimento.
- **Devolução.** `Mov_Credito_Automotivo_Devolucao`: `Valor_Credito_Apurado_Periodo` (soma das apurações do período do ato) × **(100% − F1 × F2 × F3)**, com F1 = investimentos realizados ÷ mínimo, F2 = produção realizada ÷ mínima e F3 = prazo de manutenção realizado ÷ mínimo, cada um **limitado a 100%**. Exemplo: crédito apurado de R$ 120.000.000, F1 de 80%, F2 de 100% e F3 de 50%: devolve R$ 120.000.000 × (1 − 0,40) = R$ 72.000.000. **O valor que vale é o do MDIC** (`Valor_Devolucao_Apurado_Mdic`); o calculado é conferência, e a diferença gera aviso. Os **juros de mora** o ERP não calcula: guarda o informado. O **título a pagar** vence no último dia útil do mês seguinte ao cancelamento (art. 527, III), e o prazo de cobrança é de cinco anos (`Data_Limite_Cobranca`).
- **Compromissos.** `Mov_Habilitacao_Automotiva_Compromisso` guarda, por tipo e período, o mínimo do ato e o realizado (`Valor_Minimo_Ato`, `Valor_Realizado`). A pesquisa e desenvolvimento tem mínimo calculado: 10% do crédito apurado (`Cad_Credito_Automotivo_Parametro`, tipo `pdi_minimo_sobre_credito`). Descumprimento gera aviso na apuração.

### 5.7 Documentação dos parâmetros (regra do documento 201)

Pela Q201-3, **nenhum parâmetro entra sem documentação do efeito e da obrigação**. O B6 tem **25 parâmetros e chaves de decisão** em três grupos: **7 parâmetros legais** (as colunas de `Cad_Credito_Automotivo_Parametro` e o catálogo que as mostra), **14 chaves de decisão** (campos da habilitação, do produto, da apuração e do compromisso que o Motor lê, mais três que já existem e o B6 passa a ler) e **4 leituras provisórias** (os parâmetros por empresa da seção 5.8). A documentação de cada um está no **Anexo A** e os **34 efeitos** no **Anexo B**: 9 de cálculo do valor, 10 de seleção de regra, 6 que condicionam o crédito, 3 que o vedam, 2 de vigência e 4 avisos. **Todos os efeitos estão na escrituração do IBS e da CBS**; ECD, ECF, DCTFWeb e as demais não têm efeito documentado por falta de norma (C251). A auditoria da carga confere que cada parâmetro tem documentação e ao menos um efeito (Q201-3).

### 5.8 Padrão provisório das quatro leituras

Quatro leituras minhas viram **parâmetros por empresa com padrão visível e aviso a cada uso**, como as cinco do documento 201 (Q201-4): a contagem do mês de fruição (`credito_auto_contagem_mes_fruicao`, padrão `desde_inicio_fruicao`, C248), o IPI fora da base (`credito_auto_ipi_fora_da_base`, padrão falso, C249), os tributos que compõem os débitos próprios (`credito_auto_tributos_debito_proprio`, padrão "todos os tributos federais que o ERP apura", C250) e o limite que acumula (`credito_auto_limite_acumula`, padrão falso, C250). O padrão está em `Valor_Padrao` da documentação e na tela; a resposta do contador cria o valor em `Cad_Obrigacao_Parametro_Valor` (por empresa, com vigência e situação "validado") e o aviso some. É a mesma exceção à regra "sem padrão" da Q155 que você aprovou na Q201-4.

## 6. Regras de texto: o que o Motor avisa

Nenhuma regra bloqueia; todas gravam o aviso na linha e mostram a mensagem ao usuário (D-N284: "o ERP avisa, não bloqueia").

| # | Regra | Onde avisa |
|------|-----------------------------------------------|-----------------------------------------------|
| 1 | Habilitação da Lei 9.440 **sem data de início da fruição**: o mês de fruição não é calculável | `Mov_Credito_Automotivo_Apuracao` |
| 2 | **Mês de fruição informado** no lugar do calculado | `Mov_Credito_Automotivo_Apuracao` |
| 3 | Mês de fruição **acima de 60**: sem percentual, crédito do mês zero | `Mov_Credito_Automotivo_Apuracao` |
| 4 | **Padrão provisório** de parâmetro usado (a mensagem traz o parâmetro, o padrão e a documentação) | `Mov_Credito_Automotivo_Apuracao` e `Mov_Credito_Automotivo_Debitos_Proprios` |
| 5 | Item com a **NCM do projeto vendido sem a marca** da habilitação | `Mov_Nota_Fiscal_Saida_Item` |
| 6 | Item com **IPI destacado** com o IPI na base (padrão) | `Mov_Credito_Automotivo_Apuracao` |
| 7 | Produto da Lei 9.826 **sem alíquota Al** (nem na Tipi da data nem informada): crédito da NCM zero | `Mov_Credito_Automotivo_Apuracao_Ncm` |
| 8 | **Alíquota informada** no produto diferente da Tipi da data de referência | `Mov_Credito_Automotivo_Apuracao_Ncm` |
| 9 | Uso do crédito com a habilitação **suspensa** na data | `Mov_Credito_Fiscal_Aplicacao` |
| 10 | Uso **antes do mês seguinte** à competência | `Mov_Credito_Fiscal_Aplicacao` |
| 11 | Uso **acima do limite mensal** | `Mov_Credito_Automotivo_Debitos_Proprios` |
| 12 | **Ressarcimento**, transferência a outro estabelecimento ou compensação de débito de outro estabelecimento com crédito automotivo (art. 523, § 1º) | `Mov_Credito_Fiscal_Aplicacao` |
| 13 | **Fração sem denominador** (vendas totais de veículos zero): limite zero | `Mov_Credito_Automotivo_Debitos_Proprios` |
| 14 | Outro **benefício federal de CBS** do mesmo beneficiário na competência (art. 520) | `Mov_Credito_Automotivo_Apuracao` |
| 15 | Passou de **01/01/2028** sem data de início da produção de veículos | `Cad_Habilitacao_Automotiva` |
| 16 | **Compromisso** descumprido ou abaixo do mínimo; pesquisa e desenvolvimento **abaixo de 10%** do crédito apurado | `Mov_Habilitacao_Automotiva_Compromisso` |
| 17 | **Condição do projeto** incompatível (projeto de combustão com condição de projeto novo) ou aprovação depois do limite | `Cad_Habilitacao_Automotiva` |
| 18 | **Partes, peças e pneumáticos** no projeto: aviso permanente até a C253 | `Cad_Habilitacao_Automotiva` |
| 19 | Venda **antes de 01/01/2027** ou **depois de 31/12/2032**: sem linha de parâmetro | `Mov_Credito_Automotivo_Apuracao` |
| 20 | **Divergência** entre a devolução calculada e a apurada pelo MDIC | `Mov_Credito_Automotivo_Devolucao` |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|---------|------------------------------------------------------------|-------------------------------|
| Q202-1 | Aprova o **escopo** do B6: o crédito presumido da CBS dos projetos habilitados (Lei 9.440, art. 11-C, e Lei 9.826, arts. 1º a 4º), de 2027 a 2032, as **oito entidades** e o campo novo em entidade existente, para **qualquer cliente**, deixando de fora o crédito de IPI de 2026 (LC 214, art. 316)? | Sim |
| Q202-2 | Aprova a **habilitação automotiva** como extensão de `Cad_Habilitacao_Regime_Especial` (valor novo `regime_automotivo`), com `Cad_Habilitacao_Automotiva` (22 campos) e `Cad_Habilitacao_Automotiva_Produto` (10), no molde da Suframa, com a suspensão como versão nova da habilitação geral? | Sim |
| Q202-3 | Aprova `Cad_Credito_Automotivo_Parametro` (16 campos, com vigência) e as **22 linhas provisórias** do Anexo C (15 percentuais, 5 fatores, a data de referência do IPI e o mínimo de 10% de pesquisa e desenvolvimento), que nascem com `Situacao_Dado = provisorio`? | Sim |
| Q202-4 | Aprova a **apuração mensal** (`Mov_Credito_Automotivo_Apuracao`, 20 campos, e a base por NCM, 9 campos) com as duas fórmulas da seção 5.4, a alíquota Al lida da Tipi de 31/12/2025 ou informada no produto (C252), o crédito em `Mov_Credito_Fiscal` com a origem `presumido_automotivo` e o uso a partir do mês seguinte? | Sim |
| Q202-5 | Aprova as **quatro leituras provisórias** como parâmetros por empresa, com **padrão visível e aviso a cada uso** (como na Q201-4): mês de fruição contado do início da fruição (C248), IPI na base (C249), débitos próprios com todos os tributos federais que o ERP apura e limite que não acumula (C250)? A alternativa é o Motor não calcular até o contador responder. | Sim, com padrão visível e aviso |
| Q202-6 | Aprova o **limite mensal de uso** (`Mov_Credito_Automotivo_Debitos_Proprios`, 14 campos), o campo novo `ID_Credito_Automotivo_Debitos_Proprios` em `Mov_Credito_Fiscal_Aplicacao` e os avisos de uso da seção 6 (limite, mês seguinte, ressarcimento e transferência, habilitação suspensa, sem cumulação), com "veículo" como as posições 8702 a 8704 (C254)? | Sim |
| Q202-7 | Aprova `Mov_Habilitacao_Automotiva_Compromisso` (14 campos): o ERP **só registra** o que o ato e a auditoria do MDIC dizem, avisa sem bloquear e usa o registro nos fatores da devolução? | Sim |
| Q202-8 | Aprova `Mov_Credito_Automotivo_Devolucao` (26 campos): **F1, F2 e F3 como conferência** do valor que o MDIC apurar, o **título a pagar** (valor novo `devolucao_credito_automotivo` em `Mov_Titulo.Origem_Tipo`) e o prazo de cinco anos, **sem calcular os juros de mora** (C255)? | Sim |
| Q202-9 | Aprova a **documentação dos 25 parâmetros** do B6 (34 efeitos, todos na escrituração do IBS e da CBS), as **cinco linhas** novas no catálogo central e o texto novo de `Cad_Habilitacao_Regime_Especial.Numero_Habilitacao`, deixando ECD, ECF, DCTFWeb e demais **sem efeito documentado** até a C251? | Sim |
| Q202-10 | O crédito vale de **01/01/2027** a **31/12/2032**, com aviso para venda fora do período, e o parâmetro de 2033 em diante **não existe** (crédito extinto)? | Sim |
| Q202-11 | As **partes, peças e pneumáticos** do art. 518, § 2º, III, do Decreto entram com a marca `Abrange_Partes_Pecas_Pneumaticos` e **aviso permanente** até o contador responder se a LC 214 os alcança (C253)? | Sim |

## 8. O que acontece se você aprovar

| Item | Efeito |
|---------------------------|-------------------------------------------------------------------------|
| Entidades | **1.165 → 1.173** (+8, todas em Contabilidade & Fiscal; 1.155 na revisão 37 mais 8 do documento 200, 2 do 201 e 8 deste) |
| Campos | **13.204 → 13.336** (+132: 131 nas oito entidades novas e 1 em `Mov_Credito_Fiscal_Aplicacao`) |
| Chaves estrangeiras | **3.445 → 3.463** (+18: 17 nas entidades novas e 1 em `Mov_Credito_Fiscal_Aplicacao`) |
| Domínios | **355 → 355** (nenhum novo) |
| Valores de domínio | **+1** em `tipo_regime_especial_federal` (`regime_automotivo`) |
| Carga | **22** linhas de `Cad_Credito_Automotivo_Parametro`, **25** de documentação, **34** de efeito, **5** do catálogo central e **1** valor de domínio (Anexo D) |
| Textos e enumerações | `Mov_Credito_Fiscal.Origem` (+1), `Mov_Titulo.Origem_Tipo` (+1) e `Cad_Habilitacao_Regime_Especial.Numero_Habilitacao` (texto) |
| Ondas, DDL e ER | As oito entidades entram na onda de Contabilidade & Fiscal; `Cad_Habilitacao_Automotiva` e `Cad_Credito_Automotivo_Parametro` geram também a tabela `_Versao`; regerados na consolidação |
| Documentos | 14 (D-N537), 38 (seção 1.31) e 188 (C248 a C255, total 255) |

## 9. Limites

- **Li a LC 214, arts. 309 a 316, e o Decreto 12.955, arts. 518 a 527, na íntegra.** O texto da LC que li não traz marca de alteração da LC 227 nesses artigos; **não conferi** com o texto oficial do Planalto neste documento.
- **Não li** a Lei 9.440 e a Lei 9.826 (a lei do projeto e o que "mês de fruição" quer dizer vêm delas), os Decretos 10.457/2020 e 7.422/2010 (que o Decreto manda continuar valendo até o ato), **nenhum ato concessório**, a Tipi e o ato do Poder Executivo do art. 518, § 4º (não publicado, pelo que sei). As entidades guardam o que a lei manda saber, e não o que os atos concessórios trazem.
- **Quatro leituras são minhas e provisórias**: o mês de fruição contado do início da fruição, o IPI na base, os débitos próprios com todos os tributos federais e o limite que não acumula. Mais três **leituras de desenho** sem parâmetro: "veículo" como as posições 8702 a 8704 na fração, a alíquota Al por NCM de oito dígitos, e o crédito do mês de uma habilitação suspensa continuando a nascer (só o uso para). **Todas as 22 linhas de parâmetro nascem provisórias**; o contador valida linha a linha.
- **Os percentuais e fatores** foram conferidos contra o texto do art. 521 (15 percentuais) e do art. 522 (5 fatores) por um programa, e a matriz de 2029 a 2032 bate com a conta do art. 311, § 3º, da LC.
- **O ERP não conversa com o MDIC** nem transmite nada: registra o ato, os compromissos, a auditoria e o cancelamento, e avisa. A suspensão e o cancelamento são registrados pelo usuário.
- **A fórmula da Lei 9.826 depende da Tipi de 31/12/2025**, que o ERP só tem se o cadastro de NCM carregou a versão dessa data; sem ela, vale a alíquota informada no produto.
- **O leiaute da escrituração do IBS e da CBS não existe**: a coluna `Local_Do_Efeito` descreve o ponto da apuração, e `Leiaute_Referencia` fica "leiaute ainda não fechado".
- **Fora deste desenho:** o crédito presumido de **IPI de 2026** (LC 214, art. 316), a **venda a ZFM ou ALC** pelo beneficiário e o efeito contábil do crédito (C251).
- **As contagens** vêm de um programa sobre o modelo da revisão 37 (1.155 entidades, 13.017 campos, 3.404 chaves, 355 domínios) somado aos documentos 200 e 201, conferido contra os nomes e os destinos de cada chave; o texto dos artigos eu conferi à mão nos trechos citados.
- **Nada passou por validação do contador.** As oito perguntas C248 a C255 estão no documento 188.

## Anexo A. Documentação dos 25 parâmetros do B6

Pela regra da Q201-3. Cada linha é uma linha de `Cad_Parametro_Documentacao`; o **efeito** de cada uma está no Anexo B. **Quem altera:** `contador` (parâmetro, com a permissão "Parametrizar obrigação", Q155-4), `usuario_do_contrato` (quem cadastra a habilitação ou o movimento) ou `carga_do_sistema`.

### A. Parâmetros legais do crédito

| Parâmetro | O que é | Valores, padrão e sem valor | Quem altera e fundamento |
|---------------|----------------------------|----------------------------|----------------------------|
| `credito_auto_parametros_legais` | **Parâmetros legais do crédito presumido automotivo** (catálogo central). O catálogo legal dos percentuais por faixa de fruição, dos fatores do IPI, da data de referência da alíquota de IPI e do mínimo de pesquisa e desenvolvimento. Aparece na tela de parâmetros da escrituração em leitura; o contador valida as linhas. | Valores: Uma linha por valor e por vigência (22 linhas na carga). Padrão: Sem padrão: sem linha para o ano e a faixa, o Motor não calcula e avisa. Sem valor: Sem linha para a competência o crédito não nasce; o ERP avisa. Em 2033 em diante não há linha porque o crédito está extinto. | contador. LC 214, arts. 309 a 315; Decreto 12.955, arts. 518 a 527 |
| `credito_auto_tipo_parametro` | **Tipo do parâmetro legal** (`Cad_Credito_Automotivo_Parametro.Tipo_Parametro`). Diz o que a linha do catálogo é: percentual por faixa (Lei 9.440), fator multiplicador do IPI (Lei 9.826), data de referência da alíquota de IPI ou mínimo de pesquisa e desenvolvimento. | Valores: percentual_faixa_fruicao, fator_multiplicador_ipi, data_referencia_aliquota_ipi, pdi_minimo_sobre_credito. Padrão: Sem padrão: campo obrigatório. Sem valor: A carga recusa a linha. | contador. LC 214, arts. 309 a 315; Decreto 12.955, arts. 518 a 527 |
| `credito_auto_percentual_faixa` | **Percentual por faixa de fruição (Lei 9.440)** (`Cad_Credito_Automotivo_Parametro.Valor_Percentual`). O percentual aplicado sobre as vendas no mercado interno, por ano e por faixa do mês de fruição: 11,60%, 10% e 8,70% em 2027 e 2028, reduzidos em 20% do inicial por ano de 2029 a 2032. | Valores: 2027-2028: 11,60 / 10 / 8,70; 2029: 9,28 / 8 / 6,96; 2030: 6,96 / 6 / 5,22; 2031: 4,64 / 4 / 3,48; 2032: 2,32 / 2 / 1,74. Padrão: Sem padrão: valor legal. Sem valor: Sem linha, não calcula. | contador. LC 214, art. 311 e § 3º; Decreto 12.955, art. 521 |
| `credito_auto_faixa_mes_fruicao` | **Faixa do mês de fruição** (`Cad_Credito_Automotivo_Parametro.Mes_Fruicao_Inicial`). O intervalo de meses de fruição de cada percentual: do 1º ao 12º, do 13º ao 48º e do 49º ao 60º. | Valores: 1 a 12, 13 a 48, 49 a 60. Padrão: Sem padrão: valor legal. Sem valor: Mês de fruição fora das três faixas (acima de 60): o Motor não acha linha, o crédito é zero e há aviso. | contador. LC 214, art. 311, I a III; Decreto 12.955, art. 521, I a V |
| `credito_auto_fator_multiplicador` | **Fator multiplicador da fórmula do IPI (Lei 9.826)** (`Cad_Credito_Automotivo_Parametro.Valor_Percentual`). O fator F que multiplica `V × Al × (1 − Al)`: 32% em 2027 e 2028, 25,60% em 2029, 19,20% em 2030, 12,80% em 2031 e 6,40% em 2032. | Valores: 32 (2027-2028), 25,60, 19,20, 12,80, 6,40. Padrão: Sem padrão: valor legal. Sem valor: Sem linha para o ano, o crédito é zero e há aviso. De 2033 em diante o benefício está extinto (F = 0). | contador. LC 214, art. 312, IV; Decreto 12.955, art. 522 |
| `credito_auto_data_referencia_ipi` | **Data de referência da alíquota de IPI** (`Cad_Credito_Automotivo_Parametro.Data_Referencia`). A data em que vale a alíquota de IPI da Tipi usada em Al: 31/12/2025. | Valores: 2025-12-31. Padrão: Sem padrão: valor legal. Sem valor: Sem linha, o Motor usa a alíquota informada no produto do projeto; sem as duas, avisa e não calcula. | contador. LC 214, art. 312, II; Decreto 12.955, art. 522 |
| `credito_auto_pdi_minimo` | **Mínimo de pesquisa e desenvolvimento sobre o crédito** (`Cad_Credito_Automotivo_Parametro.Valor_Percentual`). O percentual mínimo do crédito apurado que o projeto deve investir em pesquisa, desenvolvimento e inovação na região: 10%. | Valores: 10. Padrão: Sem padrão: valor legal. Sem valor: Sem linha, o ERP não calcula o mínimo e não avisa. | contador. LC 214, art. 309, § 3º, I; Decreto 12.955, art. 518, § 3º, II, e |

### B. Chaves de decisão

| Parâmetro | O que é | Valores, padrão e sem valor | Quem altera e fundamento |
|-----------------|----------------------------|----------------------------|----------------------------|
| `credito_auto_lei_origem` | **Lei do projeto habilitado** (`Cad_Habilitacao_Automotiva.Lei_Origem`). A lei de origem do projeto decide qual das duas fórmulas vale: percentual sobre as vendas ou fórmula do IPI. | Valores: lei_9440_art_11c, lei_9826_arts_1_a_4. Padrão: Sem padrão: campo obrigatório. Sem valor: A habilitação não é gravada sem a lei. | usuario_do_contrato. LC 214, arts. 309 a 315; Decreto 12.955, arts. 518 a 527 |
| `credito_auto_condicao_projeto` | **Condição do projeto** (`Cad_Habilitacao_Automotiva.Condicao_Projeto`). Projeto aprovado até 31/12/2024 de pessoa jurídica habilitada em 20/12/2023, ou novo projeto aprovado até 31/12/2025 em planta já habilitada. Só quem está numa das duas condições tem o crédito. | Valores: projeto_aprovado_ate_2024, novo_projeto_aprovado_ate_2025. Padrão: Sem padrão: campo obrigatório. Sem valor: A habilitação não é gravada sem a condição. | usuario_do_contrato. LC 214, art. 309, § 1º, II; Decreto 12.955, art. 518, § 1º, II |
| `credito_auto_abrange_veiculo_eletrico` | **Projeto de veículo elétrico** (`Cad_Habilitacao_Automotiva.Abrange_Veiculo_Eletrico`). O projeto produz veículos com motor elétrico capaz de tracionar o veículo só com energia elétrica, com ou sem motor a combustão a biocombustível. | Valores: verdadeiro, falso. Padrão: falso. Sem valor: Sem nenhuma das três marcas o ERP avisa que a habilitação não diz o que o projeto produz. | usuario_do_contrato. LC 214, art. 309, § 1º, I; Decreto 12.955, art. 518, §§ 1º, I, e 2º, I |
| `credito_auto_abrange_combustao` | **Projeto de veículo a combustão com biocombustível** (`Cad_Habilitacao_Automotiva.Abrange_Veiculo_Combustao_Biocombustivel`). O projeto produz veículos tracionados por motor a combustão que usa biocombustíveis, isolados ou com derivados de petróleo. Só vale para projeto aprovado até 31/12/2024 de pessoa jurídica habilitada em 20/12/2023. | Valores: verdadeiro, falso. Padrão: falso. Sem valor: Sem a marca, os produtos desse tipo não entram na base. | usuario_do_contrato. LC 214, art. 309, § 2º; Decreto 12.955, art. 518, § 2º, II |
| `credito_auto_abrange_partes_pecas` | **Projeto de partes, peças e pneumáticos** (`Cad_Habilitacao_Automotiva.Abrange_Partes_Pecas_Pneumaticos`). O projeto produz partes, peças, componentes, conjuntos e subconjuntos, acabados e semiacabados, e pneumáticos usados nos veículos elétricos. Está no Decreto e não achei no texto do art. 309 da LC 214 (C253). | Valores: verdadeiro, falso. Padrão: falso. Sem valor: Sem a marca, esses produtos não entram na base. | usuario_do_contrato. Decreto 12.955, art. 518, § 2º, III |
| `credito_auto_data_inicio_fruicao` | **Início da fruição do benefício** (`Cad_Habilitacao_Automotiva.Data_Inicio_Fruicao`). O primeiro mês de fruição do benefício, de onde o Motor conta o mês de fruição para escolher a faixa do percentual. | Valores: Uma data. Padrão: Sem padrão: campo obrigatório na Lei 9.440. Sem valor: Sem a data o Motor não calcula o mês de fruição e avisa; o usuário pode informar o mês na apuração. | usuario_do_contrato. LC 214, art. 311, I a III; Decreto 12.955, art. 521 |
| `credito_auto_periodo_credito` | **Período do crédito fixado no ato concessório** (`Cad_Habilitacao_Automotiva.Periodo_Credito_Inicio`). O período do crédito que o ato concessório fixa. É o período sobre o qual a devolução do art. 526 é calculada. | Valores: Duas competências. Padrão: Sem padrão: campo obrigatório. Sem valor: Sem o período o ERP não monta a devolução e avisa. | usuario_do_contrato. LC 214, art. 315, § 1º, I; Decreto 12.955, art. 526, § 1º, I |
| `credito_auto_limite_inicio_producao` | **Prazo para iniciar a produção** (`Cad_Habilitacao_Automotiva.Data_Limite_Inicio_Producao`). O prazo para iniciar a produção de veículos no estabelecimento incentivado: 01/01/2028. | Valores: Uma data (01/01/2028 pelo Decreto). Padrão: 2028-01-01. Sem valor: Sem a data efetiva de início depois do prazo, o ERP avisa. | usuario_do_contrato. LC 214, art. 309, § 2º, I; Decreto 12.955, art. 518, § 3º, I |
| `credito_auto_aliquota_ipi_produto` | **Alíquota de IPI de referência do produto** (`Cad_Habilitacao_Automotiva_Produto.Aliquota_Ipi_Referencia`). A alíquota de IPI de 31/12/2025 do produto do projeto, informada para congelar o valor do ato, inclusive com as Notas Complementares da Tipi. | Valores: Um número, ou vazio. Padrão: Vazio: o Motor lê a Tipi na data de referência. Sem valor: Sem valor informado e sem Tipi na data, o crédito da NCM é zero e há aviso. | usuario_do_contrato. LC 214, art. 312, II e III; Decreto 12.955, art. 522 |
| `credito_auto_mes_fruicao_informado` | **Mês de fruição informado** (`Mov_Credito_Automotivo_Apuracao.Mes_Fruicao_Informado`). O mês de fruição que o usuário informa na apuração quando discorda do calculado, por exemplo, quando o ato concessório conta de outra forma. | Valores: Número inteiro, ou vazio. Padrão: Vazio: vale o calculado. Sem valor: Vazio, vale o calculado a partir da data de início da fruição. | usuario_do_contrato. Decreto 12.955, art. 521 |
| `credito_auto_tipo_compromisso` | **Tipo de compromisso do ato concessório** (`Mov_Habilitacao_Automotiva_Compromisso.Tipo_Compromisso`). Qual dos cinco compromissos do ato a linha registra: investimento mínimo, produção mínima, processo produtivo básico, manutenção da produção ou pesquisa, desenvolvimento e inovação. | Valores: investimento_minimo, producao_minima, processo_produtivo_basico, manutencao_producao, pdi_sobre_credito. Padrão: Sem padrão: campo obrigatório. Sem valor: A linha não é gravada sem o tipo. | usuario_do_contrato. LC 214, art. 309, §§ 2º e 3º; Decreto 12.955, art. 518, § 3º, II |
| `credito_auto_situacao_habilitacao` | **Situação da habilitação** (`Cad_Habilitacao_Regime_Especial.Situacao_Habilitacao`). Ativa, suspensa ou cancelada. Já existe no dicionário; o B6 passa a lê-la no uso do crédito. A suspensão por irregularidade fiscal suspende o uso do crédito; sanada a irregularidade, o crédito pretérito volta a poder ser usado. | Valores: ativa, suspensa, cancelada. Padrão: ativa (na habilitação nova). Sem valor: Sem versão na data do uso, o ERP avisa. | usuario_do_contrato. LC 214, art. 314, parágrafo único; Decreto 12.955, arts. 524 e 525 |
| `credito_auto_item_habilitacao` | **Habilitação marcada no item de venda** (`Mov_Nota_Fiscal_Saida_Item.ID_Habilitacao`). Já existe no dicionário. O B6 passa a usá-la como a marca de que o item de venda é produto do projeto: sem a marca, o item não entra na base do crédito. | Valores: Uma habilitação, ou vazio. Padrão: Vazio: o item não entra. Sem valor: Item vendido sem a habilitação e com a NCM do projeto gera aviso. | usuario_do_contrato. Decreto 12.955, art. 521 |
| `credito_auto_aliquota_ipi_tipi` | **Alíquota de IPI da Tipi por NCM** (`Cad_Classificacao_Mercadoria.Aliquota_Ipi`). Já existe no dicionário, com vigência. O B6 lê a versão vigente em 31/12/2025 para a alíquota Al da Lei 9.826. | Valores: Um número por NCM e vigência. Padrão: Sem padrão. Sem valor: Sem versão na data de referência e sem alíquota no produto do projeto, o crédito da NCM é zero e há aviso. | carga_do_sistema. LC 214, art. 312, II; Decreto 12.955, art. 522 |

### C. Leituras provisórias

| Parâmetro | O que é | Valores, padrão e sem valor | Quem altera e fundamento |
|-----------------|----------------------------|----------------------------|---------------------------|
| `credito_auto_contagem_mes_fruicao` | **Contagem do mês de fruição** (catálogo central). Escolhe de onde se conta o mês de fruição: do início da fruição do benefício, que vem do ato (padrão provisório), ou de janeiro de 2027, quando o crédito da CBS começa. Muda o percentual aplicado; aguarda a C248. | Valores: desde_inicio_fruicao (padrão provisório), desde_2027. Padrão: desde_inicio_fruicao. Sem valor: Sem valor, vale o padrão provisório e o ERP avisa a cada apuração. | contador. LC 214, art. 311, I a III; Decreto 12.955, art. 521 |
| `credito_auto_ipi_fora_da_base` | **IPI fora da base do crédito** (catálogo central). Verdadeiro: o IPI da operação sai da base, como os demais tributos. Falso (padrão provisório): só saem os seis tributos que o Decreto lista, e o IPI fica na base. A LC 214 diz "impostos e contribuições incidentes", o Decreto lista seis sem o IPI; aguarda a C249. | Valores: verdadeiro, falso. Padrão: falso. Sem valor: Sem valor, vale o padrão provisório (IPI na base) e o ERP avisa quando o item tem IPI destacado. | contador. LC 214, art. 311, § 1º; Decreto 12.955, art. 521, § 1º, I |
| `credito_auto_tributos_debito_proprio` | **Tributos que compõem os débitos próprios** (catálogo central). A lista de tributos federais que somam os débitos do mês sobre os quais a fração do art. 523, § 2º, é aplicada (padrão provisório: os tributos federais que o ERP apura no mês, com os acréscimos legais). Muda o limite mensal de uso; aguarda a C250. | Valores: Uma lista de `Cad_Imposto`. Padrão: Todos os tributos federais apurados no mês. Sem valor: Sem valor, vale o padrão provisório e o ERP avisa. | contador. LC 214, art. 313, § 2º; Decreto 12.955, art. 523, § 2º |
| `credito_auto_limite_acumula` | **Limite mensal acumula sobre meses sem uso** (catálogo central). Verdadeiro: o limite não usado de um mês soma ao do mês seguinte. Falso (padrão provisório): cada mês tem o seu limite, e o que não foi usado não acumula. O texto não diz; aguarda a C250. | Valores: verdadeiro, falso. Padrão: falso. Sem valor: Sem valor, vale o padrão provisório e o ERP avisa quando o uso passa do limite do mês. | contador. Decreto 12.955, art. 523, § 2º |


## Anexo B. Os 34 efeitos por obrigação

Todos na obrigação **`ESCRITURACAO_IBS_CBS`**. O **local** é de dois tipos, porque o leiaute oficial não existe: (a) **apuração do crédito presumido** da escrituração, com conferência na aba de créditos do espelho da Plataforma (`Mov_Cbs_Apuracao_Espelho_Conta`); (b) **uso do crédito**, na compensação com débitos de CBS (`Mov_Credito_Fiscal_Aplicacao`, forma `compensacao_cbs`) e na declaração de compensação com débitos federais. Tipos de efeito: `calcula_valor`, `seleciona_regra`, `condiciona_credito`, `veda_credito`, `define_fonte_do_dado`, `define_vigencia` e `gera_aviso`.

| Parâmetro | Quando o valor é | Tipo | Local | O que muda |
|--------------------|----------------------------|-----------|--------|---------------------------------|
| `credito_auto_parametros_legais` | qualquer valor | calcula_valor | (a) apuração | Fornece o percentual ou o fator usado na conta do crédito do mês; sem a linha, o crédito do mês é zero e há aviso. |
| `credito_auto_tipo_parametro` | percentual_faixa_fruicao | seleciona_regra | (a) apuração | O Motor busca a linha do tipo certo para a fórmula da habilitação: percentual por faixa na Lei 9.440, fator na Lei 9.826. |
| `credito_auto_tipo_parametro` | fator_multiplicador_ipi | seleciona_regra | (a) apuração | Fator F do ano da competência, na fórmula `V × Al × (1 − Al) × F`. |
| `credito_auto_tipo_parametro` | data_referencia_aliquota_ipi | define_vigencia | (a) apuração | Data em que a alíquota de IPI de cada posição da Tipi é lida (31/12/2025). |
| `credito_auto_tipo_parametro` | pdi_minimo_sobre_credito | gera_aviso | (a) apuração | Base do aviso de pesquisa e desenvolvimento abaixo de 10% do crédito apurado. |
| `credito_auto_percentual_faixa` | qualquer valor | calcula_valor | (a) apuração | Crédito = base de vendas × percentual da faixa do mês de fruição, no ano da competência. |
| `credito_auto_faixa_mes_fruicao` | qualquer valor | seleciona_regra | (a) apuração | Escolhe a linha do percentual pelo mês de fruição calculado ou informado. |
| `credito_auto_faixa_mes_fruicao` | mes_fruicao > 60 | veda_credito | (a) apuração | Depois do 60º mês de fruição não há percentual e o crédito do mês é zero (leitura minha, C248). |
| `credito_auto_fator_multiplicador` | qualquer valor | calcula_valor | (a) apuração | Crédito da NCM = base × Al × (1 − Al) × F do ano. |
| `credito_auto_data_referencia_ipi` | qualquer valor | define_vigencia | (a) apuração | Escolhe a versão de `Cad_Classificacao_Mercadoria.Aliquota_Ipi` vigente na data, para a alíquota Al de cada NCM. |
| `credito_auto_pdi_minimo` | qualquer valor | gera_aviso | (a) apuração | Quando o realizado do compromisso `pdi_sobre_credito` é menor que 10% do crédito apurado, avisa; o benefício fica condicionado ao investimento. |
| `credito_auto_lei_origem` | lei_9440_art_11c | seleciona_regra | (a) apuração | Aplica o percentual por faixa sobre a base de vendas (Lei 9.440, art. 11-C). |
| `credito_auto_lei_origem` | lei_9826_arts_1_a_4 | seleciona_regra | (a) apuração | Aplica `V × Al × (1 − Al) × F` por NCM (Lei 9.826). |
| `credito_auto_condicao_projeto` | qualquer valor | condiciona_credito | (a) apuração | O crédito só nasce para projeto numa das duas condições; data de aprovação fora do limite (2024 ou 2025) gera aviso. |
| `credito_auto_abrange_veiculo_eletrico` | qualquer valor | condiciona_credito | (a) apuração | Marca o escopo do projeto; os produtos fora do escopo não entram na base (aviso). |
| `credito_auto_abrange_combustao` | qualquer valor | condiciona_credito | (a) apuração | Inclui os veículos a combustão a biocombustível no escopo; exige que a condição do projeto seja `projeto_aprovado_ate_2024` (aviso se não for). |
| `credito_auto_abrange_partes_pecas` | qualquer valor | condiciona_credito | (a) apuração | Inclui as partes, peças e pneumáticos no escopo e na base; aviso permanente enquanto a C253 não for respondida. |
| `credito_auto_data_inicio_fruicao` | qualquer valor | seleciona_regra | (a) apuração | Mês de fruição = meses entre esta data e a competência, mais um; escolhe a faixa de 1 a 12, 13 a 48 ou 49 a 60. |
| `credito_auto_periodo_credito` | qualquer valor | calcula_valor | (a) apuração | Define a soma dos créditos apurados que entra na base da devolução em caso de cancelamento da habilitação. |
| `credito_auto_limite_inicio_producao` | qualquer valor | gera_aviso | (a) apuração | Aviso quando passa de 01/01/2028 sem `Data_Inicio_Producao_Veiculos`; o ERP não suspende o crédito sozinho (a suspensão e o cancelamento são do ato). |
| `credito_auto_aliquota_ipi_produto` | qualquer valor | calcula_valor | (a) apuração | Al da fórmula `V × Al × (1 − Al) × F`; se informada, vale no lugar da lida na Tipi (aviso de origem). |
| `credito_auto_mes_fruicao_informado` | qualquer valor | seleciona_regra | (a) apuração | Quando preenchido, escolhe a faixa por este número e o Motor avisa que usou o informado. |
| `credito_auto_tipo_compromisso` | qualquer valor | gera_aviso | (a) apuração | Compromisso descumprido ou abaixo do mínimo gera aviso na apuração do crédito e alimenta F1, F2 e F3 da devolução. |
| `credito_auto_tipo_compromisso` | investimento_minimo, producao_minima, manutencao_producao | calcula_valor | (a) apuração | Os tipos `investimento_minimo`, `producao_minima` e `manutencao_producao` alimentam F1, F2 e F3 da devolução. |
| `credito_auto_situacao_habilitacao` | suspensa | veda_credito | (b) uso | Habilitação suspensa na data do uso: o ERP avisa que o uso está suspenso e não deixa apropriar a compensação sem confirmação. |
| `credito_auto_situacao_habilitacao` | ativa | condiciona_credito | (b) uso | Sanada a suspensão, o crédito pretérito pode ser usado, e o aviso some. |
| `credito_auto_situacao_habilitacao` | cancelada | veda_credito | (a) apuração | Habilitação cancelada: o crédito do mês não nasce (a devolução do art. 526 é registrada). |
| `credito_auto_item_habilitacao` | qualquer valor | seleciona_regra | (a) apuração | Junta o item à base de vendas do projeto na competência. |
| `credito_auto_aliquota_ipi_tipi` | qualquer valor | calcula_valor | (a) apuração | Fornece Al quando o produto do projeto não traz a alíquota informada. |
| `credito_auto_contagem_mes_fruicao` | desde_inicio_fruicao | seleciona_regra | (a) apuração | Conta o mês de fruição desde a data de início da fruição da habilitação. |
| `credito_auto_contagem_mes_fruicao` | desde_2027 | seleciona_regra | (a) apuração | Conta o mês de fruição desde janeiro de 2027: a faixa de 11,60% (ou 10%, ou 8,70%) recomeça no primeiro mês da CBS. |
| `credito_auto_ipi_fora_da_base` | verdadeiro | calcula_valor | (a) apuração | Verdadeiro: o IPI destacado sai da base; falso: fica na base e a base é maior. |
| `credito_auto_tributos_debito_proprio` | qualquer valor | calcula_valor | (b) uso | Soma dos débitos do mês que entra no limite (débitos × fração). |
| `credito_auto_limite_acumula` | falso | condiciona_credito | (b) uso | Falso: o uso do mês não passa do limite do mês. Verdadeiro: o limite não usado acumula. |

## Anexo C. Carga de `Cad_Credito_Automotivo_Parametro` (22 linhas)

Todas com `Situacao_Dado = provisorio`, vigência do ano de cada valor e `Origem_Regra = lei`. **Conferência:** os 15 percentuais foram comparados por programa com o texto do art. 521 do Decreto, e os cinco fatores com o do art. 522; a matriz de 2029 a 2032 é igual a "percentual inicial × (1 − 20% × anos depois de 2028)", como manda o art. 311, § 3º, da LC 214.

| Código | Tipo | Lei do projeto | Mês de fruição | Valor (%) ou data | Vigência |
|--------------------|---------------------|---------------|------------|--------------|------------------|
| `auto_pct_faixa_1_2027_2028` | percentual_faixa_fruicao | lei_9440_art_11c | 1 a 12 | 11,60 | 01/01/2027 a 31/12/2028 |
| `auto_pct_faixa_2_2027_2028` | percentual_faixa_fruicao | lei_9440_art_11c | 13 a 48 | 10,00 | 01/01/2027 a 31/12/2028 |
| `auto_pct_faixa_3_2027_2028` | percentual_faixa_fruicao | lei_9440_art_11c | 49 a 60 | 8,70 | 01/01/2027 a 31/12/2028 |
| `auto_pct_faixa_1_2029` | percentual_faixa_fruicao | lei_9440_art_11c | 1 a 12 | 9,28 | 01/01/2029 a 31/12/2029 |
| `auto_pct_faixa_2_2029` | percentual_faixa_fruicao | lei_9440_art_11c | 13 a 48 | 8,00 | 01/01/2029 a 31/12/2029 |
| `auto_pct_faixa_3_2029` | percentual_faixa_fruicao | lei_9440_art_11c | 49 a 60 | 6,96 | 01/01/2029 a 31/12/2029 |
| `auto_pct_faixa_1_2030` | percentual_faixa_fruicao | lei_9440_art_11c | 1 a 12 | 6,96 | 01/01/2030 a 31/12/2030 |
| `auto_pct_faixa_2_2030` | percentual_faixa_fruicao | lei_9440_art_11c | 13 a 48 | 6,00 | 01/01/2030 a 31/12/2030 |
| `auto_pct_faixa_3_2030` | percentual_faixa_fruicao | lei_9440_art_11c | 49 a 60 | 5,22 | 01/01/2030 a 31/12/2030 |
| `auto_pct_faixa_1_2031` | percentual_faixa_fruicao | lei_9440_art_11c | 1 a 12 | 4,64 | 01/01/2031 a 31/12/2031 |
| `auto_pct_faixa_2_2031` | percentual_faixa_fruicao | lei_9440_art_11c | 13 a 48 | 4,00 | 01/01/2031 a 31/12/2031 |
| `auto_pct_faixa_3_2031` | percentual_faixa_fruicao | lei_9440_art_11c | 49 a 60 | 3,48 | 01/01/2031 a 31/12/2031 |
| `auto_pct_faixa_1_2032` | percentual_faixa_fruicao | lei_9440_art_11c | 1 a 12 | 2,32 | 01/01/2032 a 31/12/2032 |
| `auto_pct_faixa_2_2032` | percentual_faixa_fruicao | lei_9440_art_11c | 13 a 48 | 2,00 | 01/01/2032 a 31/12/2032 |
| `auto_pct_faixa_3_2032` | percentual_faixa_fruicao | lei_9440_art_11c | 49 a 60 | 1,74 | 01/01/2032 a 31/12/2032 |
| `auto_fator_ipi_2027_2028` | fator_multiplicador_ipi | lei_9826_arts_1_a_4 |  | 32,00 | 01/01/2027 a 31/12/2028 |
| `auto_fator_ipi_2029` | fator_multiplicador_ipi | lei_9826_arts_1_a_4 |  | 25,60 | 01/01/2029 a 31/12/2029 |
| `auto_fator_ipi_2030` | fator_multiplicador_ipi | lei_9826_arts_1_a_4 |  | 19,20 | 01/01/2030 a 31/12/2030 |
| `auto_fator_ipi_2031` | fator_multiplicador_ipi | lei_9826_arts_1_a_4 |  | 12,80 | 01/01/2031 a 31/12/2031 |
| `auto_fator_ipi_2032` | fator_multiplicador_ipi | lei_9826_arts_1_a_4 |  | 6,40 | 01/01/2032 a 31/12/2032 |
| `auto_data_referencia_ipi` | data_referencia_aliquota_ipi | lei_9826_arts_1_a_4 |  | 2025-12-31 | 01/01/2027 a 31/12/2032 |
| `auto_pdi_minimo` | pdi_minimo_sobre_credito | ambas |  | 10,00 | 01/01/2027 a 31/12/2032 |

## Anexo D. Arquivos de carga (pasta `Carga202`)

| Arquivo | Linhas | Conteúdo |
|----------------------------------------|-------|-----------------------------------------------------|
| `Cad_Credito_Automotivo_Parametro.csv` | 22 | Os percentuais por faixa, os fatores do IPI, a data de referência e o mínimo de pesquisa e desenvolvimento (Anexo C) |
| `Cad_Parametro_Documentacao_linhas_B6.csv` | 25 | A documentação dos 25 parâmetros (Anexo A), para `Cad_Parametro_Documentacao` do documento 201 |
| `Cad_Parametro_Efeito_Obrigacao_linhas_B6.csv` | 34 | Os 34 efeitos (Anexo B), para `Cad_Parametro_Efeito_Obrigacao` do documento 201 |
| `Cad_Obrigacao_Parametro_Definicao_linhas_novas.csv` | 5 | Uma linha para o catálogo legal (em leitura) e quatro para as leituras provisórias, em `ESCRITURACAO_IBS_CBS` |
| `Cad_Classe_Sistema_valores_novos.csv` | 1 | O valor `regime_automotivo` em `tipo_regime_especial_federal` |

As duas cargas de documentação dependem da estrutura do documento 201 (aprovada na D-N536) e só podem ser carregadas depois dela.

## Anexo E. Perguntas ao contador (C248 a C255, documento 188, Parte 11)

Oito perguntas novas; o documento 188 passa a ter **255**. Cada uma traz o fundamento, o que o ERP faz hoje e o que muda com a resposta.

**C248 · LC 214, art. 311, I a III, e Decreto 12.955, art. 521 · Crédito presumido automotivo: de quando se conta o mês de fruição**

*Documento 202, seção 4.4 (Q202-5)*

O percentual do crédito da Lei 9.440, art. 11-C, cai por faixa do "mês de fruição do benefício": 11,60% até o 12º mês, 10% do 13º ao 48º e 8,70% do 49º ao 60º em 2027 e 2028 (e, reduzidos em 20% do inicial por ano, de 2029 a 2032). O texto não diz se o mês é contado desde o início da fruição do benefício original, que pode ter começado antes de 2027, ou se recomeça em janeiro de 2027, com a CBS.

Pergunta: (a) o mês de fruição conta do início da fruição do benefício (data do ato concessório ou do primeiro mês de uso), ou de 01/2027? (b) depois do 60º mês de fruição não há crédito, ou vale a última faixa? (c) quem fixa o mês de fruição: o ato concessório, o MDIC ou a RFB? (d) para o projeto novo (aprovado até 31/12/2025), o mês 1 é o primeiro mês em que o crédito foi apurado?

**O que o ERP faz:** Proposta do documento 202 (Q202-5): parâmetro por empresa `credito_auto_contagem_mes_fruicao`, padrão provisório "desde o início da fruição"; o usuário pode informar o mês na apuração; depois do 60º mês o crédito do mês é zero, com aviso. Nada aplicado ao dicionário.

**C249 · LC 214, art. 311, § 1º, e Decreto 12.955, art. 521, § 1º, I · Crédito presumido automotivo: o IPI fica na base ou sai?**

*Documento 202, seção 4.5 (Q202-5)*

A LC 214 manda não incluir na base do crédito "os impostos e as contribuições incidentes sobre a operação de venda". O Decreto lista seis tributos (ICMS, ICMS substituição, ISS, CBS, IBS e Imposto Seletivo) e não cita o IPI.

Pergunta: (a) o IPI destacado na venda sai da base do crédito, como "imposto incidente", ou fica, como o Decreto sugere? (b) para o projeto da Lei 9.826 a resposta é a mesma? (c) outras parcelas da nota (frete, seguro, outras despesas acessórias) entram na base?

**O que o ERP faz:** Proposta do documento 202 (Q202-5): parâmetro por empresa `credito_auto_ipi_fora_da_base`, padrão provisório falso (o IPI fica na base, como o Decreto), com aviso quando o item tem IPI destacado; nada aplicado ao dicionário.

**C250 · LC 214, art. 313, § 2º, e Decreto 12.955, art. 523, §§ 2º e 3º · Crédito presumido automotivo: débitos próprios, fração e limite mensal**

*Documento 202, seção 4.6 (Q202-5 e Q202-6)*

O crédito só abate os "débitos próprios" do estabelecimento habilitado: os débitos da pessoa jurídica em impostos e contribuições federais e acréscimos legais do mês, multiplicados pela razão entre as vendas de veículos do habilitado e as de todos os estabelecimentos nos três meses anteriores ao fato gerador.

Pergunta: (a) quais tributos entram nos débitos do mês: CBS, IRPJ, CSLL, IPI, contribuições previdenciárias, retenções? (b) os três meses são os três imediatamente anteriores ao mês do fato gerador? (c) o limite não usado num mês acumula para o seguinte? (d) a fração se aplica ao uso na compensação com a própria CBS, ou só à compensação com os demais tributos? (e) o limite vale por estabelecimento habilitado ou por pessoa jurídica?

**O que o ERP faz:** Proposta do documento 202 (Q202-5 e Q202-6): parâmetros por empresa `credito_auto_tributos_debito_proprio` (padrão provisório: todos os tributos federais que o ERP apura) e `credito_auto_limite_acumula` (padrão provisório falso), limite por habilitação; aviso quando o uso passa do limite; nada aplicado ao dicionário.

**C251 · LC 214, arts. 309 a 315 · Crédito presumido automotivo: tratamento contábil e efeito na ECD, na ECF e nas obrigações de compensação**

*Documento 202, seção 4.11 (Q202-9)*

O documento 202 documenta o efeito de cada parâmetro do crédito na escrituração do IBS e da CBS, onde o crédito é apurado. Para a ECD, a ECF e as obrigações que informam as compensações com débitos federais não encontrei norma.

Pergunta: (a) o crédito presumido da CBS é registrado como redução de tributo, receita ou subvenção, e entra na base do IRPJ e da CSLL? (b) há conta do plano referencial da ECD ou código da ECF para ele? (c) a compensação com débitos federais aparece na DCTFWeb ou só no PER/DCOMP? (d) o crédito presumido compõe o mesmo registro da escrituração que os créditos comuns ou tem registro próprio?

**O que o ERP faz:** Proposta do documento 202 (Q202-9): nenhum efeito é documentado na ECD, na ECF, na DCTFWeb e nas demais obrigações até a sua resposta; o crédito segue como Mov_Credito_Fiscal, sem lançamento contábil novo; nada aplicado ao dicionário.

**C252 · LC 214, art. 312, II e III, e Decreto 12.955, art. 522 · Crédito presumido automotivo (Lei 9.826): a alíquota de IPI de 31/12/2025 e as Notas Complementares**

*Documento 202, seção 4.7 (Q202-4)*

A fórmula da Lei 9.826 usa a alíquota de IPI de 31/12/2025, "conforme a Tipi, inclusive Notas Complementares", nas posições 8702 a 8704, "para cada posição na Tipi". O ERP lê a alíquota de `Cad_Classificacao_Mercadoria` na versão dessa data e deixa o produto do projeto trazer a alíquota informada.

Pergunta: (a) a alíquota é por NCM de oito dígitos ou por posição de quatro, quando os itens da posição têm alíquotas diferentes? (b) a Nota Complementar que reduz ou zera a alíquota de certo produto vale para o Al, e como identificar o produto (ex-tarifário)? (c) a alíquota congela em 31/12/2025 mesmo que a Tipi mude depois? (d) a lista de produtos de cada projeto vem do ato concessório?

**O que o ERP faz:** Proposta do documento 202 (Q202-4): o Motor lê a Tipi na data de referência; o produto do projeto pode trazer a alíquota informada, que vale no lugar e fica gravada com a origem; sem nenhuma das duas, o crédito da NCM é zero e há aviso; nada aplicado ao dicionário.

**C253 · Decreto 12.955, art. 518, § 2º, III · Crédito presumido automotivo: partes, peças, componentes e pneumáticos**

*Documento 202, seção 4.9 (Q202-11)*

O Decreto inclui no projeto "partes, peças, componentes, conjuntos e subconjuntos, acabados e semiacabados, e pneumáticos" usados nos veículos elétricos. Esta alínea não está no texto do art. 309, § 2º, da LC 214 que li.

Pergunta: (a) o crédito alcança esses produtos? (b) como se calcula: pelo percentual da Lei 9.440 ou pela fórmula da Lei 9.826, conforme a lei do projeto? (c) as vendas desses produtos entram na fração do art. 523 (vendas de veículos)? (d) a base inclui as vendas a outros fabricantes de veículos?

**O que o ERP faz:** Proposta do documento 202 (Q202-11): a marca `Abrange_Partes_Pecas_Pneumaticos` na habilitação; os produtos entram na base pela lei do projeto, com aviso permanente até a sua resposta; nada aplicado ao dicionário.

**C254 · Decreto 12.955, art. 523, §§ 2º e 3º · Crédito presumido automotivo: o que é "venda de veículos" na fração dos débitos próprios**

*Documento 202, seção 4.6 (Q202-6)*

A fração do limite de uso é a razão entre "o valor total da venda dos veículos produzidos no estabelecimento habilitado" e "o valor total da venda de veículos de todos os estabelecimentos da pessoa jurídica", pelas notas fiscais eletrônicas, sem canceladas, devolvidas, tributos e descontos incondicionais.

Pergunta: (a) "veículos" são só as posições 8702 a 8704, ou todo o capítulo 87 (motocicletas, reboques, chassis, partes)? (b) vendas de veículos usados e revendidos entram no denominador? (c) vendas para a Zona Franca e para exportação entram? (d) a nota de venda sem a marca da habilitação, mas de veículo produzido no estabelecimento, entra no numerador?

**O que o ERP faz:** Proposta do documento 202 (Q202-6): numerador e denominador pelos itens de saída com a NCM das posições 8702 a 8704 (leitura minha), guardados como valores na linha do limite; nada aplicado ao dicionário.

**C255 · LC 214, art. 315, e Decreto 12.955, arts. 526 e 527 · Crédito presumido automotivo: devolução na hipótese de cancelamento**

*Documento 202, seção 5.6 (Q202-8)*

No cancelamento da habilitação, o crédito apurado no período do ato volta, multiplicado por 100% menos F1 × F2 × F3. O MDIC apura o valor; há juros de mora e recolhimento até o último dia útil do mês seguinte ao cancelamento.

Pergunta: (a) o crédito já compensado e o ainda não usado têm o mesmo tratamento (o que não foi usado é baixado, o usado é recolhido)? (b) os juros de mora seguem a Selic acumulada desde o mês do fato do cancelamento, e o ERP deve calcular ou só registrar o informado? (c) F3, quando o benefício ainda não acabou, usa o prazo já realizado até a data do cancelamento? (d) qual a contabilização do título da devolução: despesa, redução do crédito ou outra?

**O que o ERP faz:** Proposta do documento 202 (Q202-8): o ERP guarda o valor apurado pelo MDIC, calcula F1, F2 e F3 só como conferência, não calcula os juros de mora e gera o título a pagar pelo valor informado; nada aplicado ao dicionário.

# Origem: documento 204

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Tributação do veículo por combustível, potência e demais critérios: IS, IPI e art. 149 da LC 214 — Documento 204

> **O que este documento faz.** Você observou que o documento 202 não mostra a diferença de tributação dos veículos conforme o combustível e a potência do motor (D-N539). Você tem razão, e o assunto é maior que o crédito presumido da CBS: o **Imposto Seletivo** dos veículos (MP 1.399/2026, a partir de 02/02/2027), o **IPI** até 31/12/2026 (Decreto 12.549/2025, Notas Complementares NC 87-13, 87-14 e 87-15) e as condições de combustível e cilindrada do **art. 149 da LC 214** (táxi) variam com os mesmos dados do veículo. Li os textos oficiais que você enviou e propus **seis entidades novas**, 8 campos em entidades existentes e 2 domínios.
>
> **Nada foi aplicado ao dicionário.** Ele está na revisão 38 (1.165 entidades e 13.204 campos). Este documento soma a esse total (1.171 entidades e 13.331 campos se você aprovar tudo) e é independente do documento 202; se os dois forem aprovados, a soma é 1.179 entidades e 13.463 campos.

*Fontes: MP 1.399/2026 (texto oficial do DOU de 04/11/2026, com os Anexos I a VI, lido na íntegra nos arts. 1º a 10, 15 a 19 e nos Anexos I, II, III e V), Decreto 12.549/2025 (lido na íntegra, com os Anexos I a V), Decreto 12.435/2025 (Anexo III, itens 16 a 19, reciclabilidade veicular), Lei 14.902/2024 (arts. 2º, 9º, 10 e 11), MP 1.205/2023 (só o início, vigência encerrada: a Lei 14.902 a substituiu), Decretos 4.186/2002 e 8.168/2013 (revogados; só como pista das Notas Complementares 87-2, 88-1, 88-2 e 88-3), LC 214/2025 consolidada com a LC 227/2026 (arts. 149 a 155, 412 a 425 e 454), e os documentos do Projeto 14, 38, 94, 115, 158 e 196 a 202.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O que muda de verdade.** A alíquota do Imposto Seletivo do veículo **não é uma por NCM**: é a alíquota-base do Anexo I (6,3% na posição 87.03; 3,9% nos comerciais leves listados) **mais cinco ajustes** lidos da versão do veículo (propulsão, eficiência energética, potência em kW, desempenho estrutural e reciclabilidade), com piso de zero, **multiplicada por 1,21** e, na importação, por mais **1,17**. Combustível e potência são dois dos cinco ajustes: de **−2,0 a +12,0 pontos** na propulsão e de **−2,15 a +6,5 pontos** na potência. O dicionário só tem uma alíquota por NCM em `Cad_NCM_Imposto_Seletivo` e, na nota, cavalos (`Veiculo_Potencia_Cv`), cilindrada e o código de combustível do Denatran: não dá para calcular.
- **O IPI segue a mesma regra até 31/12/2026** (NC 87-13 e 87-14, mesmas tabelas, piso de zero), com IPI zero para a versão sustentável (NC 87-15). **A partir de 01/01/2027 o IPI é reduzido a zero**, salvo o que concorre com a Zona Franca de Manaus (LC 214, art. 454): por isso o IPI do veículo não ganha entidade nova, só 62 linhas na tabela de ajustes com fim em 31/12/2026.
- **O art. 149 da LC 214** dá alíquota zero de IBS e CBS ao automóvel de táxi (só elétrico, ou até 2.000 cm³ com combustível renovável, sistema reversível ou híbrido) e ao de PcD e TEA (preço de até R$ 200.000,00, benefício até R$ 100.000,00). O dicionário tem os limites e os intervalos como parâmetros, mas **não tem o reconhecimento do direito nem a conferência da compra**.
- **Proposta: 6 entidades novas (119 campos), 8 campos em 3 entidades existentes e 2 domínios novos (22 valores).** `Cad_Veiculo_Versao` (27) e `Cad_Veiculo_Versao_Sustentavel` (17); `Cad_Is_Veiculo_Ajuste` (16, 124 linhas de carga); `Mov_Is_Veiculo_Apuracao` (22); `Cad_Beneficio_Veiculo_Reconhecimento` (16) e `Mov_Beneficio_Veiculo_Utilizacao` (21).
- **Dez pontos em que o texto não fecha a conta** foram lidos de um jeito meu e vão ao contador (C256 a C265): o **arredondamento** da alíquota final, o **item 2 da MP contra o item 5 do Decreto** no desempenho estrutural, a **potência** (kW da ficha contra cv da nota), as **posições fora das listas** (8703.10 e 8703.90), a **versão sem CAT** (importação e usado), a **motorização do táxi**, a **obrigação acessória do IS**, as **notas transitórias da Tipi** que não li, o **IPI da Lei 9.826** (liga-se à C252) e a **conversão da MP**.
- **Perguntas:** Q204-1 a Q204-11 (seção 7), cada uma com recomendação. **Para o contador:** C256 a C265 (Anexo D), que entram no documento 188.
- **Se você aprovar:** 1.171 entidades (+6), 13.331 campos (+127), 3.468 campos de referência (+23), 357 domínios (+2), 124 linhas de ajuste, 10 de NCM, 22 de domínio e 4 do catálogo de parâmetros; os documentos 14 (D-N540) e 38 (seção 1.32) acompanham.

## 2. O que as normas dizem

### 2.1 Imposto Seletivo dos veículos (MP 1.399/2026)

Li o texto oficial. A MP entrou em vigor em 04/11/2026, produz efeitos **a partir de 02/02/2027** e vale até o início dos efeitos da lei que o Poder Executivo deve enviar até 31/05/2027 para as alíquotas de 2028 em diante (arts. 15 e 19).

| Assunto | O texto | Onde |
|----------------|----------------------------------------------|--------------------------------------|
| Fórmula | Alíquota final = (alíquota-base do Anexo I + ajustes dos Anexos II ou III) × fator de conversão do Anexo V. O piso do Decreto 12.549 (alíquota não menor que zero) vale por remissão. | Art. 3º, caput, § 1º, I, § 2º, I; Anexos I, II, III e V |
| Alíquota-base | 6,3% na posição 87.03; 3,9% nas posições 8704.21 e 8704.31 e nos códigos 8704.41.00, 8704.51.00, 8704.60.00 e 8704.90.00. | Anexo I |
| Fator de conversão | 1,21 nos veículos; 1,04 nas aeronaves (final 6,8%); 1,20 nas embarcações (final 12,0% nos barcos a motor da 8903.3 e 7,8% nas demais). O decreto pode reduzir o fator até 1,00. | Art. 3º, § 3º; Anexo V |
| Importação | Fator de ajuste de 1,17 (veículos, embarcações e aeronaves), **cumulativo** com o de conversão; base é o valor aduaneiro mais o imposto de importação. | Art. 8º, §§ 1º e 2º |
| Alíquota zero | PcD, TEA e táxi com direito reconhecido pela RFB (LC 214, arts. 153 e 420); veículo com registro de versão sustentável do MDIC que cumpre os critérios do Decreto 12.549; embarcações e aeronaves sustentáveis. | Art. 4º |
| Não incidência | Caminhões (PBT de 3.500 kg ou mais; a picape nunca é caminhão) e veículos, aeronaves e embarcações de uso operacional das Forças Armadas e da segurança pública. | Art. 5º |
| Transitório | Até 31/12/2027: alíquota zero nas notas complementares 87-2, 88-1 (a, b e c) e 89-1 da Tipi e redução de 50% na 88-2. Recebi dois decretos **revogados** com textos antigos dessas notas (Decreto 4.186/2002: NC 88-1 e 88-2, aeronaves; Decreto 8.168/2013: NC 87-2, veículos de habitáculo maior que 6 m³); servem de pista, não do texto atual (Q204-11, C263). | Art. 6º, III |
| Tipi de referência | A do Decreto 11.158/2022. | Art. 2º |

Os cinco critérios dos veículos, com os valores completos, estão no Anexo A. Em resumo: **propulsão** (14 níveis; no Anexo II vai de −2,0 do elétrico a +12,0 do diesel, e no Anexo III de −2,0 a +2,5), **eficiência energética** (−2, −1 ou 0, conforme os itens 2 e 3 do Anexo III do Decreto 12.549), **potência** (11 faixas de −2,15 a +6,5 no Anexo II e 7 faixas de −0,25 a +3,0 no Anexo III), **desempenho estrutural** (−1 ou 0) e **reciclabilidade** (−2, −1 ou 0, itens 17 e 18 do Anexo III do Decreto 12.435).

### 2.2 IPI dos veículos até 31/12/2026 (Decreto 12.549/2025)

As Notas Complementares NC (87-13) (posição 87.03) e NC (87-14) (posição 87.04, com destaques Ex) repetem **os mesmos cinco critérios e os mesmos valores** dos Anexos II e III da MP, com piso de 0%, **até 31/12/2026**. A NC (87-15) zera o IPI da versão sustentável: emissão de até 83 gCO₂/km do poço à roda, reciclabilidade de pelo menos 80%, etapas fabris no País (Processo Produtivo Básico) e categoria subcompacto, compacto, utilitário esportivo compacto ou picape compacta, tudo com registro do MDIC (Decreto, art. 4º). A alíquota-base é a da Tipi (87.03 a 6,30%; 87.04 por Ex entre 0%, 3,9% e 6,5%). **Desde 01/01/2027 as alíquotas do IPI ficam em zero**, exceto para produtos com industrialização incentivada na Zona Franca de Manaus que concorrem com os do restante do País (LC 214, art. 454, e art. 126, III, do ADCT, que o art. 454 cita; não li o texto do ADCT).

### 2.3 IBS e CBS do automóvel de táxi, PcD e TEA (LC 214, arts. 149 a 155, com a LC 227)

Alíquota zero na venda de automóvel de passageiros de fabricação nacional com no mínimo quatro portas, comprado por motorista profissional de táxi ou por pessoa com deficiência física, visual, auditiva, mental severa ou profunda, ou com TEA moderado ou grave. **Táxi:** só automóvel elétrico ou com motor de cilindrada de até 2.000 cm³ movido a combustível de origem renovável, sistema reversível de combustão ou híbrido (art. 149, § 2º, I). **PcD e TEA:** preço ao consumidor de até R$ 200.000,00, benefício limitado ao valor da operação de R$ 100.000,00, limites atualizados todo 1º de janeiro pela Tabela Fipe (art. 149, § 2º, II, e § 6º). Intervalo mínimo de 2 anos no táxi e 3 anos na PcD e no TEA, salvo perda total, furto ou roubo (art. 152). Reconhecimento pelo estado ou Distrito Federal do domicílio e pela RFB (art. 153), com laudo (art. 151). Alienação antes do intervalo obriga o alienante a pagar os tributos dispensados, com multa e juros, salvo seguradora, falecimento do beneficiário e alienação fiduciária (art. 155).

### 2.4 Versão sustentável e MOVER (Lei 14.902/2024)

O art. 11 manda registrar a versão sustentável por marca e modelo; o art. 2º exige os compromissos do programa e o CAT/Renavam; o Decreto 12.549 (art. 4º) exige o requerimento ao MDIC, o ato de registro dos compromissos e o ato do MDIC sobre a comprovação. A MP 1.399 reaproveita o registro: o veículo registrado, que cumpre CO₂, reciclabilidade, etapas fabris e categoria do Anexo II do Decreto, tem IS zero (art. 4º, II). A MP 1.205/2023 está com a vigência encerrada (vide Lei 14.902).

## 3. O que o dicionário já tem

- **`Cad_NCM_Imposto_Seletivo`**: uma alíquota ad valorem ou específica por NCM e `ID_Grupo_Produto_Is`, com vigência. Não guarda fator, nem ajuste, nem tabela de critérios.
- **`Cad_Is_Hipotese_Base`**: hipótese de fato gerador, contribuinte e base (arts. 412, 414 e 424), 11 linhas de carga.
- **`Mov_Apuracao_Tributo_Item`**: `ID_Is_Hipotese_Base`, `Valor_Referencia_Informado`, alíquota nominal e efetiva, memória e referência normativa. É onde o resultado do IS cai.
- **Nota de saída e de entrada**: `Veiculo_Potencia_Cv`, `Veiculo_Cilindrada_Cc`, `Veiculo_Codigo_Combustivel`, `Veiculo_Peso_Bruto`, `Veiculo_Lotacao`, `Veiculo_Codigo_Marca_Modelo`, `Veiculo_Chassi` e outros do XML. **Não há** quilowatts, propulsão, categoria, eficiência, reciclabilidade nem desempenho estrutural.
- **`Cad_Classificacao_Mercadoria.Aliquota_Ipi`** e **`Cad_NCM_Ex_Tipi`**: o IPI da Tipi com vigência. Não guardam as Notas Complementares.
- **`Cad_Participante_Deficiencia`** e **`Cad_Parametro_Legal_Ibs_Cbs`**: o tipo de deficiência do participante, os limites de R$ 200.000,00 e R$ 100.000,00 e os intervalos de 2 e 3 anos do art. 149. **Não há** o reconhecimento do direito, a conferência da compra nem o controle da alienação.
- **`Cad_Veiculo_Transporte`**: o veículo de carga do transporte (placa, RNTRC); **não** é a ficha tributária do veículo vendido.

## 4. Achados e leituras minhas

- **O NCM sozinho não basta no veículo.** Você decidiu que o NCM é a base da segregação do IS (Q196-8). Continua valendo: o NCM dá o grupo, a alíquota-base e os fatores. O que o NCM não dá é a propulsão, os kW e os atestados, que são da **versão** (marca, modelo e versão do CAT). Por isso a ficha da versão é nova e o NCM ganha só o modo `composta_por_versao`.
- **A nota não substitui a ficha.** O XML traz cv, cm³ e o código de combustível do Denatran, que não distingue híbrido leve, completo e recarregável nem diz a norma de medição. A ficha guarda os kW pela norma certa e a nota fica como está; o Motor confere e avisa.
- **Divergência no desempenho estrutural.** A MP (Anexo II, critério 4) manda o benefício a quem "atende ao item 2 do Anexo IV" do Decreto; o Decreto (NC 87-13 e 87-14, critério 4) fala do "item 5". O item 2 lista os requisitos e o item 5 dá a redução a quem cumpre todos os dos Grupos A e B. Li como **a mesma exigência** e guardei um booleano; vai ao contador (C257).
- **Erro de remissão no Decreto.** A NC (87-14), critério 2, diz "ao atende item 3 do Anexo II"; o certo é Anexo III. Li como Anexo III.
- **O arredondamento não está dito para os veículos.** O Anexo V traz a alíquota final com uma casa decimal nas aeronaves e embarcações (6,5 × 1,04 = 6,76 aparece como 6,8) e deixa os veículos como "alíquota-base + ajustes" vezes 1,21, sem final. Por isso `Aliquota_Final_Aplicada` segue um parâmetro por empresa, padrão provisório **sem arredondar** (C256).
- **Posições fora das listas.** A NC (87-13) lista os códigos de 8703.21 a 8703.80, e a MP fala em "posição 87.03". Para 8703.10 e 8703.90 a tabela de propulsão pode não se aplicar (C259). A NC (87-14) lista códigos de 8704 com Ex; a MP lista posições e códigos inteiros.
- **Versão sem CAT.** Importação de veículo usado ou de versão ainda sem código no Renavam não tem como provar os atestados. Padrão provisório: critérios 2, 4 e 5 em "não atende", propulsão e kW informados no item (C260).
- **Caminhão e picape.** O PBT de 3.500 kg decide o caminhão, mas a picape fica de fora do conceito qualquer que seja o peso. A ficha guarda `Eh_Picape` e o PBT; o Motor decide a não incidência.
- **MP não convertida.** A MP vale por prazo constitucional e o art. 19 diz que ela permanece até a lei do art. 15; se perder a eficácia, os efeitos mudam. Toda linha entra provisória e com vigência de fim aberto (C265, Q204-8).
- **O documento 202 não muda de estrutura.** A alíquota `Al` do crédito presumido da Lei 9.826 vem da Tipi por NCM; a Nota Complementar do IPI faz a alíquota variar por versão até 2026 e o IPI é zero em 2027. O que a `Al` deve ser é a C252, agora com a C264.

## 5. Proposta

### 5.1 Domínios novos

- **`tecnologia_propulsao_veiculo`** (14 valores): elétrico, híbridos recarregáveis, completos e leves a flex-fuel/etanol, a gasolina e a diesel, etanol, flex-fuel, gasolina e diesel. Descrição de cada um com a definição da ABNT NBR 16567 (Decreto 12.549, Anexo II).
- **`categoria_veiculo_eficiencia`** (8 valores): as categorias do Anexo III do Decreto 12.549, item 1.

### 5.2 As seis entidades

| Entidade | Para quê | Vigência | Campos |
|-------------------------------|-----------------------------------------------------|---------|-------|
| `Cad_Veiculo_Versao` | A ficha técnica da versão do veículo (marca, modelo e versão do CAT/Renavam): o que a lei usa para graduar o Imposto Seletivo, o IPI até 2026 e as condições do art. | sim | 27 |
| `Cad_Veiculo_Versao_Sustentavel` | O registro de versão sustentável concedido pelo MDIC (Lei 14.902, art. | sim | 17 |
| `Cad_Is_Veiculo_Ajuste` | A tabela dos ajustes de alíquota por critério: as cinco tabelas dos Anexos II e III da MP 1.399 (Imposto Seletivo, desde 02/02/2027) e as das Notas Complementares NC (87-13) e NC (87-14) da Tipi (IPI, até 31/12/2026). | sim | 16 |
| `Mov_Is_Veiculo_Apuracao` | A memória do Imposto Seletivo (ou do IPI até 2026) de um item de veículo: cada ajuste lido, a alíquota inicial, os fatores, a alíquota final e a hipótese de alíquota zero ou de não incidência. | não | 22 |
| `Cad_Beneficio_Veiculo_Reconhecimento` | O direito reconhecido a quem compra automóvel com alíquota zero de IBS e CBS (art. | não | 16 |
| `Mov_Beneficio_Veiculo_Utilizacao` | A compra com o benefício: o item vendido, as condições conferidas (preço máximo, quatro portas, fabricação nacional, motorização do táxi, intervalo mínimo), o valor dispensado de IBS, CBS e IS e, se houver alienação antes do intervalo, o tributo que o alienante deve pagar (art. | não | 21 |

Em `Cad_Veiculo_Versao`, `Cad_Veiculo_Versao_Sustentavel` e `Cad_Is_Veiculo_Ajuste` valem as convenções da Fase 0: `ID_X` é a identidade, `ID_X_Versao` a chave da versão, e `Vigencia_Inicio`, `Vigencia_Fim` (31/12/9999 quando em aberto) e `Motivo_Vigencia` fecham cada linha. Nas outras três, que não têm vigência, o que muda de valor entra como linha nova (apuração, utilização) ou como atualização do registro (situação do reconhecimento).

#### `Cad_Veiculo_Versao` (Contabilidade & Fiscal, com vigência, 27 campos)

A ficha técnica da versão do veículo (marca, modelo e versão do CAT/Renavam): o que a lei usa para graduar o Imposto Seletivo, o IPI até 2026 e as condições do art. 149 da LC 214. Liga-se ao produto vendido ou importado; a NCM do produto continua dando o grupo e a alíquota-base.

| Campo | Tipo | Descrição |
|---------------------|---------------------------------------|---------------------------------------|
| `ID_Veiculo_Versao` | identificador | Chave. |
| `ID_Veiculo_Versao_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Veiculo_Versao_Versao). Fase 0, seção 2. |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico) --- identidade | O produto (veículo) que a empresa fabrica, importa ou revende. A NCM dele dá o grupo do IS (Cad_NCM_Imposto_Seletivo). |
| `Codigo_Marca_Modelo` | código (até 6), opcional | O código de marca e modelo do Denatran/Senatran, o mesmo que a nota leva em `Veiculo_Codigo_Marca_Modelo`. |
| `Codigo_Versao_Cat` | código (até 20), opcional | A versão no CAT/Renavam (Decreto 12.549, Anexo IV, itens 4 e 5: o critério vale para o código de marca/modelo/versão). |
| `Numero_Cat` | código (até 30), opcional | Número do Certificado de Adequação à Legislação de Trânsito. |
| `ID_Categoria_Veiculo_Eficiencia` | referência (Cad_Classe_Sistema, domínio = categoria_veiculo_eficiencia) | A categoria do Anexo III do Decreto 12.549 (item 1), que decide qual fórmula de consumo energético vale (itens 5, 6 e 7). |
| `ID_Tecnologia_Propulsao` | referência (Cad_Classe_Sistema, domínio = tecnologia_propulsao_veiculo) | A fonte de energia e tecnologia de propulsão (critério 1): 14 valores, com as definições da ABNT NBR 16567 (Decreto 12.549, Anexo II). |
| `Potencia_Kw` | número | A potência do sistema de propulsão, em quilowatts, medida pela norma de `Norma_Medicao_Potencia`. Com dois combustíveis vale a mais alta (ISO 1585:2020). |
| `Norma_Medicao_Potencia` | enumeração {iso_1585_2020, unece_r85, gtr_21, metodologia_mdic} | Combustão interna: ISO 1585:2020; elétrico de motor único: UNECE R85; elétrico ou híbrido de motores múltiplos: UN GTR 21 ou metodologia do MDIC. |
| `Cilindrada_Cc` | número, opcional | Cilindrada do motor a combustão, em cm³. Entra na condição do táxi (art. 149, § 2º, I: até 2.000 cm³). |
| `Numero_Portas` | número, opcional | Número de portas, contando a de acesso ao bagageiro (art. 149, caput: no mínimo quatro). |
| `Massa_Ordem_Marcha_Kg` | número, opcional | Massa em ordem de marcha (ABNT NBR ISO 1176), base das fórmulas de consumo máximo CE2 e CE3. |
| `Peso_Bruto_Total_Kg` | número, opcional | Peso bruto total. Decide o caminhão (PBT de 3.500 kg ou mais, MP 1.399, art. 5º, § 1º, I). |
| `Consumo_Energetico_Mj_Km` | número, opcional | Consumo energético medido no ciclo combinado (dado do Ibama), guardado para conferir o nível informado. |
| `Nivel_Eficiencia_Energetica` | enumeração {item_2, item_3, nao_atende} | Atende ao item 2 do Anexo III do Decreto 12.549 (redução de 2 pontos), ao item 3 (1 ponto) ou a nenhum. |
| `Atende_Desempenho_Estrutural` | booleano | Cumpre, de série, todos os requisitos dos Grupos A e B do Anexo IV do Decreto 12.549, com a substituição pelo Grupo C quando regulamentada. A MP fala em "item 2" e o Decreto em "item 5" (C257). |
| `Nivel_Reciclabilidade` | enumeração {item_17_nivel_2, item_18_nivel_1, nao_atende} | Atende ao item 17 (nível 2: um veículo em fim de vida para cada cinco) ou ao item 18 (nível 1: um para cada dez) do Anexo III do Decreto 12.435. |
| `Eh_Picape` | booleano | Picape: compartimento de passageiros ligado de fábrica a área aberta de carga, qualquer que seja o PBT. A picape nunca é caminhão (MP 1.399, art. 5º, § 1º, II). |
| `Uso_Operacional_Forcas_Seguranca` | booleano | Versão com características técnicas para uso operacional exclusivo das Forças Armadas ou dos órgãos de segurança pública (MP 1.399, art. 5º, II e § 2º): o IS não incide. |
| `Documento_Comprovacao` | texto, opcional | Onde está a prova: CAT, laudo do Ibama, atestado do fabricante. |
| `Fundamento_Legal` | texto, opcional | Artigos que sustentam os níveis informados. |
| `Situacao_Dado` | enumeração {provisorio, validado} | Como nos parâmetros legais: a ficha entra provisória até o contador ou o responsável técnico validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Veiculo_Versao_Sustentavel` (Contabilidade & Fiscal, com vigência, 17 campos)

O registro de versão sustentável concedido pelo MDIC (Lei 14.902, art. 11; Decreto 12.549, art. 4º). Dá alíquota zero de IS (MP 1.399, art. 4º, II) e, até 31/12/2026, IPI zero (NC 87-15).

| Campo | Tipo | Descrição |
|-----------------------|---------------------------------------|---------------------------------------|
| `ID_Veiculo_Versao_Sustentavel` | identificador | Chave. |
| `ID_Veiculo_Versao_Sustentavel_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Veiculo_Versao_Sustentavel_Versao). |
| `ID_Veiculo_Versao` | referência (Cad_Veiculo_Versao) --- identidade | A versão registrada. O registro é pedido por marca e modelo (Decreto 12.549, art. 4º, I); aqui fica por versão para a conta do item. |
| `Numero_Registro_Mdic` | código (até 40) | Número do registro concedido pelo MDIC. |
| `Data_Registro` | data | Data do registro. |
| `Numero_Ato_Compromissos` | código (até 40), opcional | O ato de registro dos compromissos do art. 2º, § 2º, da Lei 14.902, exigido pelo art. 4º, II, do Decreto. |
| `Emissao_Co2_Poco_Roda_G_Km` | número | Emissão de CO₂ do poço à roda, em g/km. O limite do Decreto é 83. |
| `Percentual_Reciclabilidade` | número | Reciclabilidade ou reutilização de materiais. O mínimo do Decreto é 80%. |
| `Atende_Etapas_Fabris_Pais` | booleano | Cumpre o Processo Produtivo Básico: estampagem de painéis externos, soldagem, pintura, fabricação de motor e montagem. |
| `Categoria_Sustentavel` | enumeração {subcompacto, compacto, utilitario_esportivo_compacto, picape_compacta, outra} | A categoria exigida pelo Decreto: subcompacto, compacto, utilitário esportivo compacto ou picape compacta. `outra` não dá o benefício. |
| `Situacao_Registro` | enumeração {ativo, suspenso, cancelado} | Só o registro ativo dá o benefício. |
| `Fundamento_Legal` | texto, opcional | Lei 14.902, art. 11; Decreto 12.549, arts. 4º e 6º; MP 1.399, art. 4º, II. |
| `Situacao_Dado` | enumeração {provisorio, validado} | O ato do MDIC sobre o requerimento ainda não está no Projeto (Q204-11). |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Is_Veiculo_Ajuste` (Contabilidade & Fiscal, com vigência, 16 campos)

A tabela dos ajustes de alíquota por critério: as cinco tabelas dos Anexos II e III da MP 1.399 (Imposto Seletivo, desde 02/02/2027) e as das Notas Complementares NC (87-13) e NC (87-14) da Tipi (IPI, até 31/12/2026). Os valores são idênticos; muda o imposto e a vigência.

| Campo | Tipo | Descrição |
|-------------------|-----------------------------------------|-----------------------------------------|
| `ID_Is_Veiculo_Ajuste` | identificador | Chave. |
| `ID_Is_Veiculo_Ajuste_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Is_Veiculo_Ajuste_Versao). |
| `ID_Imposto` | referência (Cad_Imposto, Fase 0) --- identidade | Imposto Seletivo ou IPI. |
| `Tabela_Ajuste` | enumeração {tabela_87_03, tabela_8704} --- identidade | Anexo II da MP (NC 87-13) para a posição 87.03; Anexo III (NC 87-14) para as posições 8704 listadas. |
| `Criterio` | enumeração {propulsao, eficiencia_energetica, potencia, desempenho_estrutural, reciclabilidade} --- identidade | Os cinco critérios. |
| `ID_Tecnologia_Propulsao` | referência (Cad_Classe_Sistema, domínio = tecnologia_propulsao_veiculo), opcional --- identidade | Só no critério propulsão. |
| `Nivel_Chave` | código (até 30), opcional --- identidade | O nível dos critérios de eficiência (`item_2`, `item_3`, `nao_atende`), desempenho estrutural (`atende`, `nao_atende`) e reciclabilidade (`item_17_nivel_2`, `item_18_nivel_1`, `nao_atende`). |
| `Potencia_Ate_Kw` | número, opcional | Limite superior da faixa de potência, inclusive. Vazio na última faixa. |
| `Faixa_Aberta_Superior` | booleano | Verdadeiro na linha "acima de 290 kW", que não tem limite superior. |
| `Ajuste_Pontos` | número | O ajuste, em pontos percentuais (negativo reduz). |
| `Fundamento_Legal` | texto | O anexo e o artigo (por exemplo, "MP 1.399/2026, Anexo II, critério 3"). |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória: a MP precisa ser convertida e o contador valida (C265). |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Mov_Is_Veiculo_Apuracao` (Contabilidade & Fiscal, sem vigência, 22 campos)

A memória do Imposto Seletivo (ou do IPI até 2026) de um item de veículo: cada ajuste lido, a alíquota inicial, os fatores, a alíquota final e a hipótese de alíquota zero ou de não incidência. A linha de `Mov_Apuracao_Tributo_Item` guarda o resultado; esta guarda a conta.

| Campo | Tipo | Descrição |
|---------------------|----------------------------------------|----------------------------------------|
| `ID_Is_Veiculo_Apuracao` | identificador | Chave. |
| `ID_Apuracao` | referência (Mov_Apuracao_Tributo_Item) | A linha de apuração do item que recebeu o resultado. |
| `ID_Veiculo_Versao` | referência (Cad_Veiculo_Versao) | A ficha usada, na versão vigente na data do fato gerador. |
| `ID_NCM_Imposto_Seletivo` | referência (Cad_NCM_Imposto_Seletivo) | A linha da NCM que deu a alíquota-base e os fatores. |
| `ID_Veiculo_Versao_Sustentavel` | referência (Cad_Veiculo_Versao_Sustentavel), opcional | O registro usado quando a hipótese é a versão sustentável. |
| `ID_Beneficio_Veiculo_Utilizacao` | referência (Mov_Beneficio_Veiculo_Utilizacao), opcional | A utilização do benefício do art. 149, quando a hipótese é PcD, TEA ou táxi. |
| `Data_Fato_Gerador` | data | Data que escolhe as linhas vigentes. |
| `Operacao` | enumeração {saida_fabricante, importacao} | Na importação entra o fator de ajuste. |
| `Aliquota_Base_Anexo` | número | A alíquota-base do Anexo I (6,3 ou 3,9). |
| `Ajuste_Propulsao` | número | Pontos do critério 1. |
| `Ajuste_Eficiencia` | número | Pontos do critério 2. |
| `Ajuste_Potencia` | número | Pontos do critério 3. |
| `Ajuste_Desempenho_Estrutural` | número | Pontos do critério 4. |
| `Ajuste_Reciclabilidade` | número | Pontos do critério 5. |
| `Aliquota_Inicial` | número | Base mais ajustes, com o piso de zero (Decreto 12.549, art. 3º, parágrafo único, por remissão da MP, art. 3º, § 2º, I). |
| `Fator_Conversao` | número | O fator do Anexo V (1,21 nos veículos). |
| `Fator_Ajuste_Importacao` | número, opcional | O fator do art. 8º (1,17), cumulativo com o de conversão. Vazio na saída do fabricante. |
| `Aliquota_Final_Aplicada` | número | Inicial × conversão × importação, com o arredondamento do parâmetro da empresa (C256). |
| `Potencia_Kw_Usada` | número | A potência que escolheu a faixa, copiada da ficha. |
| `Hipotese_Excecao` | enumeração {nenhuma, aliquota_zero_pcd_tea, aliquota_zero_taxi, aliquota_zero_versao_sustentavel, aliquota_zero_nota_complementar_tipi, reducao_50_nota_complementar_tipi, nao_incide_caminhao, nao_incide_uso_operacional} | Quando diferente de `nenhuma`, a alíquota final é zero (ou 50% na nota 88-2) ou o imposto não incide, e o item guarda o motivo. |
| `Dados_Provisorios` | booleano | Verdadeiro se alguma linha usada está `provisorio`: o relatório avisa. |
| `Memoria_Calculo` | texto | O texto da conta, para auditoria. |

#### `Cad_Beneficio_Veiculo_Reconhecimento` (Contabilidade & Fiscal, sem vigência, 16 campos)

O direito reconhecido a quem compra automóvel com alíquota zero de IBS e CBS (art. 149 da LC 214): o táxi, a pessoa com deficiência e a pessoa com transtorno do espectro autista. O mesmo reconhecimento dá alíquota zero de IS (MP 1.399, art. 4º, I). O reconhecimento é pela administração estadual ou distrital do domicílio e pela RFB (art. 153).

| Campo | Tipo | Descrição |
|----------------------|---------------------------------------|---------------------------------------|
| `ID_Beneficio_Veiculo_Reconhecimento` | identificador | Chave. |
| `ID_Participante` | referência (Cad_Participante) | O adquirente beneficiário. |
| `Tipo_Beneficio` | enumeração {taxi, pessoa_com_deficiencia, transtorno_espectro_autista} | O inciso do art. 149. |
| `ID_Deficiencia` | referência (Cad_Participante_Deficiencia), opcional | A deficiência cadastrada, nos dois últimos tipos. |
| `Tipo_Laudo` | enumeração {servico_publico_saude, servico_privado_sus, detran_clinica_credenciada}, opcional | Quem emitiu o laudo (art. 151). Vazio no táxi. |
| `Numero_Laudo` | código (até 40), opcional | Número do laudo. |
| `Data_Laudo` | data, opcional | Data do laudo. |
| `Numero_Autorizacao_Taxi` | código (até 40), opcional | Autorização, permissão ou concessão do poder público ao motorista profissional (art. 149, I). |
| `Numero_Reconhecimento_Rfb` | código (até 40) | O reconhecimento pela RFB (art. 153). |
| `Data_Reconhecimento_Rfb` | data | Data. |
| `ID_Estado_Reconhecimento` | referência (Cad_Estado), opcional | O estado ou o Distrito Federal do domicílio. |
| `Numero_Reconhecimento_Estadual` | código (até 40), opcional | O reconhecimento da administração estadual ou distrital. |
| `Data_Reconhecimento_Estadual` | data, opcional | Data. |
| `ID_Participante_Representante` | referência (Cad_Participante), opcional | Representante legal ou mandatário, solidariamente responsável (art. 149, §§ 4º e 5º). |
| `Situacao` | enumeração {reconhecido, utilizado, cancelado} | `utilizado` depois da compra; o intervalo mínimo é conferido na utilização. |
| `Observacao` | texto, opcional | Livre. |

#### `Mov_Beneficio_Veiculo_Utilizacao` (Contabilidade & Fiscal, sem vigência, 21 campos)

A compra com o benefício: o item vendido, as condições conferidas (preço máximo, quatro portas, fabricação nacional, motorização do táxi, intervalo mínimo), o valor dispensado de IBS, CBS e IS e, se houver alienação antes do intervalo, o tributo que o alienante deve pagar (art. 155).

| Campo | Tipo | Descrição |
|----------------------|---------------------------------------|---------------------------------------|
| `ID_Beneficio_Veiculo_Utilizacao` | identificador | Chave. |
| `ID_Beneficio_Veiculo_Reconhecimento` | referência (Cad_Beneficio_Veiculo_Reconhecimento) | O direito usado. |
| `ID_Nota_Fiscal_Saida_Item` | referência (Mov_Nota_Fiscal_Saida_Item), opcional | O item da venda. |
| `ID_Veiculo_Versao` | referência (Cad_Veiculo_Versao) | A versão comprada: dela vêm portas, cilindrada e propulsão. |
| `Data_Aquisicao` | data | Conta o intervalo do art. 152 (2 anos no táxi, 3 anos na PcD e no TEA). |
| `Preco_Venda_Consumidor` | número, opcional | Preço ao consumidor com os tributos que incidiriam sem a redução e sem a adaptação (art. 149, § 2º, II). Só PcD e TEA. |
| `Valor_Operacao` | número | Valor da operação. |
| `Valor_Base_Beneficio` | número | O valor da operação limitado ao teto do benefício (R$ 100.000,00 na PcD e no TEA; `Cad_Parametro_Legal_Ibs_Cbs`). |
| `Atende_Preco_Maximo` | booleano, opcional | Preço de venda até R$ 200.000,00 (PcD e TEA). |
| `Atende_Quatro_Portas` | booleano | No mínimo quatro portas, com a de acesso ao bagageiro. |
| `Atende_Fabricacao_Nacional` | booleano | Automóvel de passageiros de fabricação nacional. |
| `Atende_Motorizacao_Taxi` | booleano, opcional | Elétrico, ou cilindrada até 2.000 cm³ e combustível renovável, sistema reversível ou híbrido (art. 149, § 2º, I). Só táxi. |
| `Atende_Intervalo_Minimo` | booleano | Passou o intervalo desde a compra anterior com o benefício. |
| `Perda_Total_Furto_Roubo` | booleano | Perda total, furto ou roubo do automóvel anterior: o benefício vale a qualquer tempo (art. 152, parágrafo único). |
| `Valor_Ibs_Cbs_Dispensado` | número | IBS e CBS que seriam devidos sem o benefício. |
| `Valor_Is_Dispensado` | número, opcional | IS que seria devido sem a alíquota zero. |
| `Data_Alienacao` | data, opcional | Venda do automóvel pelo beneficiário. |
| `Alienacao_Antecipada` | booleano, opcional | Alienação antes do intervalo, a quem não tem o reconhecimento (art. 155). |
| `Excecao_Alienacao` | enumeração {nenhuma, seguradora_perda_total, falecimento_beneficiario, alienacao_fiduciaria}, opcional | Os casos do art. 155, § 2º, em que não se cobra. |
| `Valor_Tributo_A_Recolher_Alienante` | número, opcional | Os tributos dispensados, atualizados, mais multa e juros (art. 155, caput e § 1º). |
| `Observacao` | texto, opcional | Livre. |


### 5.3 O que muda em entidades que já existem

| Entidade | Campo novo | Para quê |
|--------------------|---------------------------------------|-----------------------------------------|
| `Cad_NCM_Imposto_Seletivo` | `Modo_Aliquota` (enumeração {fixa, composta_por_versao}) | `fixa`: vale `Aliquota_Ad_Valorem` (aeronaves, embarcações). `composta_por_versao`: o Motor monta a alíquota pelos ajustes da ficha do veículo. |
| `Cad_NCM_Imposto_Seletivo` | `Aliquota_Inicial` (número, opcional) | Alíquota-base do Anexo I (veículos) ou inicial do Anexo V (aeronaves e embarcações). |
| `Cad_NCM_Imposto_Seletivo` | `Fator_Conversao` (número, opcional) | Fator do Anexo V (1,21; 1,04; 1,20). |
| `Cad_NCM_Imposto_Seletivo` | `Fator_Ajuste_Importacao` (número, opcional) | Fator do art. 8º (1,17 para veículos, aeronaves e embarcações), cumulativo. |
| `Cad_NCM_Imposto_Seletivo` | `Tabela_Ajuste` (enumeração {tabela_87_03, tabela_8704}, opcional) | Qual tabela de ajustes vale (só nos veículos). |
| `Cad_NCM_Imposto_Seletivo` | `Aliquota_Minima` (número, opcional) | Piso depois dos ajustes (zero). |
| `Mov_Nota_Fiscal_Saida_Item` | `ID_Veiculo_Versao` (referência (Cad_Veiculo_Versao), opcional) | A ficha do veículo do item. A nota continua levando os campos do XML (cv, cm³, combustível); o Motor confere kW contra cv e avisa. |
| `Mov_Nota_Fiscal_Entrada_Item` | `ID_Veiculo_Versao` (referência (Cad_Veiculo_Versao), opcional) | Idem, na entrada do importador ou do revendedor. |

`Cad_NCM_Imposto_Seletivo` continua sendo a fonte única da alíquota e do grupo (Q196-8): nos veículos, o `Aliquota_Ad_Valorem` fica vazio e o Motor monta a alíquota; nas aeronaves e embarcações, vale o final publicado. As 10 linhas de carga:

| NCM | Descrição | Modo | Alíquota inicial | Fator de conversão | Final | Tabela |
|--------|-------------------------------------|-------------|-----------|-------------|--------|---------|
| 8703 | Veículos da posição 87.03 | composta por versao | 6,3 | 1,21 | (calculada) | tabela_87_03 |
| 8704.21 | Posição 8704.21 | composta por versao | 3,9 | 1,21 | (calculada) | tabela_8704 |
| 8704.31 | Posição 8704.31 | composta por versao | 3,9 | 1,21 | (calculada) | tabela_8704 |
| 8704.41.00 | Código 8704.41.00 | composta por versao | 3,9 | 1,21 | (calculada) | tabela_8704 |
| 8704.51.00 | Código 8704.51.00 | composta por versao | 3,9 | 1,21 | (calculada) | tabela_8704 |
| 8704.60.00 | Código 8704.60.00 | composta por versao | 3,9 | 1,21 | (calculada) | tabela_8704 |
| 8704.90.00 | Código 8704.90.00 | composta por versao | 3,9 | 1,21 | (calculada) | tabela_8704 |
| 8802 | Aeronaves da posição 88.02, exceto o código 8802.60.00 | fixa | 6,5 | 1,04 | 6,8 | --- |
| 8903.3 | Barcos a motor da subposição 8903.3 | fixa | 10 | 1,2 | 12,0 | --- |
| 8903 | Demais embarcações de recreio ou de esporte, a motor, da posição 89.03 (exceto a subposição 8903.3) | fixa | 6,5 | 1,2 | 7,8 | --- |

Observação: nas aeronaves, a 8802.60.00 fica de fora (nave espacial); e na 89.03 as demais embarcações excluem a subposição 8903.3, tratada na linha própria. Uso `Ex_Descricao` onde o corte é parcial.

### 5.4 Como o IS do veículo é calculado

- **1.** O fato gerador é a saída do fabricante ou o desembaraço na importação (arts. 412 e 434 da LC 214); a data escolhe as linhas vigentes.
- **2.** O NCM do item acha a linha de `Cad_NCM_Imposto_Seletivo`. Se `Modo_Aliquota = fixa`, vale a alíquota final publicada e o passo 7 (importação) se aplica. Se `composta_por_versao`, segue.
- **3.** O item aponta a ficha (`ID_Veiculo_Versao`). Sem ficha, o Motor não calcula e devolve pendência (como na alíquota do ISS), exceto no caso do parâmetro de versão sem CAT.
- **4.** Para cada critério o Motor lê a linha de `Cad_Is_Veiculo_Ajuste` da tabela da NCM (`tabela_87_03` ou `tabela_8704`): propulsão pelo domínio da ficha; eficiência, desempenho estrutural e reciclabilidade pelo nível; potência pela primeira faixa cujo limite superior é maior ou igual aos kW da ficha.
- **5.** Alíquota inicial = alíquota-base + soma dos cinco ajustes, **não menor que zero**.
- **6.** Alíquota final = inicial × fator de conversão (1,21) e, na importação, × fator de ajuste (1,17), cumulativos (MP, art. 8º, § 2º).
- **7.** Antes de aplicar, o Motor confere as exceções, na ordem: não incidência (caminhão e uso operacional); alíquota zero do art. 4º (reconhecimento do art. 149, registro de versão sustentável) e das notas transitórias; só então a alíquota final.
- **8.** A base é a do art. 414 (valor de venda; na importação, valor aduaneiro mais imposto de importação), que a Q196-9 já trata.

**Exemplos** (cálculo meu, com os valores do Anexo II; conferir no Anexo A):

| Veículo (87.03) | Conta | Alíquota |
|--------------------------------------------------|-----------------------------------------|---------|
| Gasolina, 100 kW, nenhum atestado | 6,3 + 6,5 (propulsão) + 0,75 (potência) = 13,55; × 1,21 | **16,3955%** |
| Elétrico, 80 kW, eficiência item 2, estrutural sim, reciclabilidade item 17 | 6,3 − 2 − 2 + 0 − 1 − 2 = −0,7, piso zero; × 1,21 | **0%** |
| Flex-fuel, 85 kW, eficiência item 3, estrutural sim, reciclabilidade item 18 | 6,3 + 0 − 1 + 0 − 1 − 1 = 3,3; × 1,21 | **3,993%** |
| O mesmo, importado | 3,3 × 1,21 × 1,17 | **4,6718%** |

### 5.5 IPI até 31/12/2026

A mesma conta, sem o fator de conversão: alíquota da Tipi (`Cad_Classificacao_Mercadoria.Aliquota_Ipi` ou `Cad_NCM_Ex_Tipi`) mais os cinco ajustes das linhas com `ID_Imposto = IPI`, piso zero (Decreto 12.549, art. 3º, parágrafo único); com registro de versão sustentável ativo, a NC (87-15) zera. As linhas de IPI terminam em 31/12/2026; o Motor, depois dessa data, só as lê para operação anterior (retificação de até cinco anos). A partir de 2027 o IPI do veículo é zero (LC 214, art. 454), sem regra nova. O resultado também grava `Mov_Is_Veiculo_Apuracao`, com a linha de apuração do IPI.

### 5.6 Benefício do art. 149

- O **reconhecimento** (`Cad_Beneficio_Veiculo_Reconhecimento`) é cadastrado uma vez por beneficiário e direito; o Motor só o aceita se houver número do reconhecimento da RFB e, quando a administração estadual o exigir, o do estado.
- Na **venda**, `Mov_Beneficio_Veiculo_Utilizacao` guarda as conferências: quatro portas e cilindrada (da ficha), fabricação nacional (da origem do item), preço máximo e teto de R$ 100.000,00 (do parâmetro vigente), motorização do táxi (propulsão da ficha: elétrico, ou cilindrada até 2.000 cm³ e propulsão renovável, reversível ou híbrida) e intervalo desde a compra anterior. Falhou uma conferência, o Motor **não dá a alíquota zero** e avisa; o usuário pode registrar a decisão do responsável.
- Na **alienação** antes do intervalo, a linha guarda a data, a exceção do art. 155, § 2º, e o tributo a recolher pelo alienante.
- O mesmo reconhecimento vale para o IS: a utilização guarda `Valor_Is_Dispensado` e a apuração do IS usa a hipótese `aliquota_zero_pcd_tea` ou `aliquota_zero_taxi`.

### 5.7 Versão sustentável

O registro ativo de `Cad_Veiculo_Versao_Sustentavel` dá IS zero (MP, art. 4º, II) e IPI zero até 2026 (NC 87-15) quando: CO₂ do poço à roda até 83 g/km, reciclabilidade de pelo menos 80%, etapas fabris no País e categoria subcompacto, compacto, utilitário esportivo compacto ou picape compacta. O Motor compara os campos com esses limites (carga como parâmetros legais) e avisa se o registro está ativo mas um limite não é cumprido.

### 5.8 Parâmetros por empresa e documentação (regra do documento 201)

| Parâmetro | Padrão provisório | De onde vem | Efeito documentado |
|------------------------|-------------------------|----------|-----------------------------------------|
| `is_veiculo_arredondamento_casas` | sem arredondar | C256 | Apuração do IS do item; resultado em `Mov_Apuracao_Tributo_Item` |
| `is_veiculo_item_sem_cat` | critérios 2, 4 e 5 em "não atende" | C260 | Idem |
| `is_veiculo_kw_derivado_do_cv` | não deriva (kW da ficha) | C258 | Conferência da nota e da ficha |
| `is_veiculo_tabela_fora_da_lista` | aplica a tabela da posição | C259 | Escolha da tabela de ajustes |

A obrigação em que o IS é declarado ainda não está no Projeto (C262); ECD e ECF ficam sem efeito documentado até lá. As 4 linhas entram no catálogo central com a documentação de efeito, como nos documentos 201 e 202.

## 6. Regras de texto: o que o Motor avisa

- **Ficha ausente:** item de NCM `composta_por_versao` sem `ID_Veiculo_Versao` não calcula e vira pendência.
- **kW e cv:** `Potencia_Kw` × 1,35962 diferente de `Veiculo_Potencia_Cv` da nota em mais de 2%: aviso.
- **Cilindrada:** `Cilindrada_Cc` da ficha diferente de `Veiculo_Cilindrada_Cc` da nota: aviso.
- **Combustível:** código do Denatran da nota incompatível com a propulsão da ficha (por exemplo, diesel na nota e gasolina na ficha): aviso.
- **Linha provisória:** cálculo que usou linha `provisorio` marca `Dados_Provisorios` e entra no relatório de pendências.
- **Atestado sem prova:** nível de eficiência, desempenho ou reciclabilidade diferente de "não atende" sem `Documento_Comprovacao`: aviso.
- **Versão sustentável:** registro ativo com limite não cumprido, ou suspenso e cancelado depois da venda: aviso.
- **Caminhão:** PBT de 3.500 kg ou mais, sem `Eh_Picape`, em posição 8704: o IS não incide; o Motor grava a hipótese e avisa se a NCM é de comercial leve.
- **Art. 149:** condição não cumprida, intervalo menor que o mínimo sem perda total, furto ou roubo, ou limite desatualizado depois de 1º de janeiro: aviso e alíquota normal.
- **IPI depois de 2026:** linha de IPI do veículo usada com fato gerador a partir de 01/01/2027: aviso (zero, art. 454).
- **Fim da MP:** se as linhas de MP forem encerradas sem substituta, o Motor deixa de calcular o IS dos veículos e devolve pendência.

## 7. Perguntas

| Id | Pergunta | Recomendação |
|-----------|-----------------------------------------------------------------------|-----------------|
| Q204-1 | Aprova o **escopo** do documento 204: a tributação do veículo por propulsão, potência e demais critérios no **Imposto Seletivo** (veículos, aeronaves e embarcações dos Anexos I, II, III e V da MP 1.399), no **IPI até 31/12/2026** e nas condições do **art. 149 da LC 214** (táxi, PcD e TEA), com **seis entidades novas**, 8 campos em entidades existentes e 2 domínios? Bebidas, fumígenos e minerais (Anexos IV e VI) ficam para outro documento. | Sim |
| Q204-2 | Aprova a **ficha da versão do veículo** (`Cad_Veiculo_Versao`, 27 campos, com vigência) e o **registro de versão sustentável** (`Cad_Veiculo_Versao_Sustentavel`, 17 campos), com a ficha ligada ao produto e a nota continuando a levar os campos do XML? | Sim |
| Q204-3 | Aprova a **tabela de ajustes** (`Cad_Is_Veiculo_Ajuste`, 16 campos, com vigência) e a **carga provisória de 124 linhas**: 62 do Imposto Seletivo (desde 02/02/2027) e 62 do IPI (de 01/11/2025 a 31/12/2026)? | Sim |
| Q204-4 | Aprova os **6 campos novos** de `Cad_NCM_Imposto_Seletivo` (modo da alíquota, inicial, fator de conversão, fator de importação, tabela e piso) e as **10 linhas provisórias** de NCM (veículos 87.03 e 8704, aeronaves e embarcações), mantendo o NCM como base, como você decidiu na Q196-8? | Sim |
| Q204-5 | Aprova a **apuração do item de veículo** (`Mov_Is_Veiculo_Apuracao`, 22 campos) e a **regra de cálculo** da seção 5.4: base + cinco ajustes, piso de zero, fator 1,21, fator 1,17 na importação, as oito hipóteses de alíquota zero e de não incidência e a memória da conta? | Sim |
| Q204-6 | Aprova o **reconhecimento e a utilização do benefício do art. 149** (`Cad_Beneficio_Veiculo_Reconhecimento`, 16 campos, e `Mov_Beneficio_Veiculo_Utilizacao`, 21), com o intervalo mínimo, o preço máximo, as quatro portas, a motorização do táxi e a alienação antecipada? A alternativa é deixar o art. 149 só nos parâmetros que já existem. | Sim |
| Q204-7 | Aprova `ID_Veiculo_Versao` nos itens da nota de saída e de entrada (2 campos) e o aviso do Motor quando os cavalos da nota (`Veiculo_Potencia_Cv`) não batem com os quilowatts da ficha (1 cv = 0,7355 kW)? | Sim |
| Q204-8 | Aceita a **carga provisória e visível**: toda linha de MP nasce `provisorio`, com o fundamento "MP 1.399/2026", sem fim de vigência, e o relatório do Motor avisa quando um cálculo usa linha provisória, até a MP ser convertida (C265)? | Sim |
| Q204-9 | Aprova os **4 parâmetros por empresa** da seção 5.8 (arredondamento da alíquota, item sem CAT, kW derivado do cv e tabela para posições fora da lista), com padrão provisório, aviso a cada uso e a documentação de efeito da regra do documento 201? | Sim |
| Q204-10 | Mantém o documento 202 **como está** (nada muda nas oito entidades) e trata a alíquota `Al` do crédito presumido (C252, C264) depois que o contador responder? A alternativa é rever o documento 202 antes das suas respostas. | Manter |
| Q204-11 | Envia, quando puder, os textos que **não li**: o texto **atual** das Notas Complementares da Tipi 87-2, 88-1, 88-2 e 89-1 (alíquota zero transitória do art. 6º da MP; os Decretos 4.186/2002 e 8.168/2013 que você enviou foram revogados e só mostram a origem; a 89-1 não veio), o Anexo XVII da LC 214 com as posições, o ato do MDIC sobre o registro de versão sustentável e o Decreto 9.557/2018 (itens que o Decreto 12.549 mantém, art. 7º, parágrafo único)? | Enviar |

## 8. O que acontece se você aprovar

- 1.171 entidades (+6), 13.331 campos (+127: 119 nas seis entidades e 8 nas três existentes), 3.468 campos de referência (+23), 357 domínios (+2, com 22 valores), sobre a revisão 38. Com o documento 202 aprovado, 1.179 entidades e 13.463 campos.
- Carga: 124 linhas de ajuste (todas provisórias), 10 de NCM, 22 de domínio e 4 do catálogo de parâmetros.
- Os documentos 14 (D-N540) e 38 (seção 1.32) acompanham; o documento 188 ganha a Parte 12 (C256 a C265).
- Nada entra no dicionário antes de você responder e pedir "consolidar".

## 9. Limites

- **Não li:** o texto **atual** das Notas Complementares da Tipi 87-2, 88-1, 88-2 e 89-1 (só tenho os textos antigos e revogados da 87-2, da 88-1 e da 88-2, nos Decretos 8.168/2013 e 4.186/2002; da 89-1 não tenho nada), o Anexo XVII da LC 214 (a lista legal), o Decreto 9.557/2018 (itens que o Decreto 12.549 mantém), o ato do MDIC sobre o registro de versão sustentável, o texto do art. 126 do ADCT e a Tipi vigente por código (as alíquotas de IPI de cada código).
- **Fora do escopo:** o IS de bebidas, fumígenos e minerais (Anexos IV e VI da MP) e o valor de referência (art. 414, § 2º). A tabela `Cad_NCM_Imposto_Seletivo` com os campos novos já os comporta; o desenho fica para outro documento.
- **Fórmula do art. 8º, § 4º:** o fator de ajuste vem por imagem no PDF e não foi lido; a MP já traz o valor 1,17 e o decreto pode reduzi-lo.
- **Os cálculos de exemplo** são meus, com os valores dos anexos; a conta oficial é a do contador.
- **O sistema não decide** o enquadramento técnico (eficiência, desempenho estrutural, reciclabilidade): quem informa é o responsável técnico do fabricante ou do importador, com a prova.

## Anexo A. Tabelas de ajuste (valores da MP 1.399, Anexos II e III)

### A.1 Posição 87.03 (Anexo II da MP; NC 87-13 do IPI)

| Critério | Nível | Ajuste (pontos percentuais) |
|----------------------------|----------------------------------------|-------------------------------|
| 1. Propulsão | Elétrico | -2 |
| 1. Propulsão | Híbrido recarregável flex-fuel/etanol | -2 |
| 1. Propulsão | Híbrido completo flex-fuel/etanol | -1,5 |
| 1. Propulsão | Híbrido leve flex-fuel/etanol | -1 |
| 1. Propulsão | Etanol | -0,5 |
| 1. Propulsão | Flex-fuel | 0 |
| 1. Propulsão | Híbrido recarregável gasolina | 2 |
| 1. Propulsão | Híbrido completo gasolina | 3 |
| 1. Propulsão | Híbrido leve gasolina | 4,5 |
| 1. Propulsão | Híbrido recarregável diesel | 3 |
| 1. Propulsão | Híbrido completo diesel | 4 |
| 1. Propulsão | Híbrido leve diesel | 5,5 |
| 1. Propulsão | Gasolina | 6,5 |
| 1. Propulsão | Diesel | 12 |
| 2. Eficiência energética | item 2 | -2 |
| 2. Eficiência energética | item 3 | -1 |
| 2. Eficiência energética | nao atende | 0 |
| 3. Potência | até 55 kW | -2,15 |
| 3. Potência | até 66 kW | -1,75 |
| 3. Potência | até 72 kW | -0,25 |
| 3. Potência | até 85 kW | 0 |
| 3. Potência | até 105 kW | 0,75 |
| 3. Potência | até 132 kW | 1,5 |
| 3. Potência | até 165 kW | 3 |
| 3. Potência | até 200 kW | 3,5 |
| 3. Potência | até 240 kW | 4 |
| 3. Potência | até 290 kW | 6,25 |
| 3. Potência | acima de 290 kW | 6,5 |
| 4. Desempenho estrutural | atende | -1 |
| 4. Desempenho estrutural | nao atende | 0 |
| 5. Reciclabilidade | item 17 nivel 2 | -2 |
| 5. Reciclabilidade | item 18 nivel 1 | -1 |
| 5. Reciclabilidade | nao atende | 0 |


### A.2 Posições 8704 listadas (Anexo III da MP; NC 87-14 do IPI)

| Critério | Nível | Ajuste (pontos percentuais) |
|----------------------------|----------------------------------------|-------------------------------|
| 1. Propulsão | Elétrico | -2 |
| 1. Propulsão | Híbrido recarregável flex-fuel/etanol | -2 |
| 1. Propulsão | Híbrido completo flex-fuel/etanol | -1,5 |
| 1. Propulsão | Híbrido leve flex-fuel/etanol | -1 |
| 1. Propulsão | Etanol | -0,5 |
| 1. Propulsão | Flex-fuel | 0 |
| 1. Propulsão | Híbrido recarregável gasolina | 0,5 |
| 1. Propulsão | Híbrido completo gasolina | 1 |
| 1. Propulsão | Híbrido leve gasolina | 1,75 |
| 1. Propulsão | Híbrido recarregável diesel | 1 |
| 1. Propulsão | Híbrido completo diesel | 1,5 |
| 1. Propulsão | Híbrido leve diesel | 2 |
| 1. Propulsão | Gasolina | 2,25 |
| 1. Propulsão | Diesel | 2,5 |
| 2. Eficiência energética | item 2 | -2 |
| 2. Eficiência energética | item 3 | -1 |
| 2. Eficiência energética | nao atende | 0 |
| 3. Potência | até 85 kW | -0,25 |
| 3. Potência | até 105 kW | 0 |
| 3. Potência | até 132 kW | 0,25 |
| 3. Potência | até 165 kW | 0,5 |
| 3. Potência | até 240 kW | 1 |
| 3. Potência | até 290 kW | 2 |
| 3. Potência | acima de 290 kW | 3 |
| 4. Desempenho estrutural | atende | -1 |
| 4. Desempenho estrutural | nao atende | 0 |
| 5. Reciclabilidade | item 17 nivel 2 | -2 |
| 5. Reciclabilidade | item 18 nivel 1 | -1 |
| 5. Reciclabilidade | nao atende | 0 |


Nos dois anexos: eficiência `item_2` atende ao item 2 do Anexo III do Decreto 12.549 (consumo energético menor ou igual a CE2 = a + b × massa em ordem de marcha, por categoria), `item_3` ao item 3 (CE3); reciclabilidade `item_17_nivel_2` e `item_18_nivel_1` são os itens 17 e 18 do Anexo III do Decreto 12.435.

## Anexo B. Carga (pasta `Carga204`)

- `cad_is_veiculo_ajuste.csv`: 124 linhas (62 de IS com vigência de 02/02/2027 a 31/12/9999; 62 de IPI de 01/11/2025 a 31/12/2026). Todas `provisorio`.
- `cad_ncm_imposto_seletivo_veiculos_aeronaves_embarcacoes.csv`: 10 linhas.
- `dominios.csv`: 22 valores de 2 domínios.
- `LEIA-ME.txt`.

## Anexo C. Documentação dos 4 parâmetros por empresa

Ver a seção 5.8. Efeito: apuração do IS do item (e do IPI até 2026). Obrigação: IS ainda sem obrigação acessória no Projeto (C262); ECD, ECF e DCTFWeb sem efeito documentado.

## Anexo D. Perguntas ao contador (C256 a C265, documento 188, Parte 12)

- **C256** Arredondamento da alíquota final do IS dos veículos: casas decimais, e se o fator 1,21 multiplica a inicial já arredondada.
- **C257** Desempenho estrutural: item 2 (MP) ou item 5 (Decreto) do Anexo IV; substituição do Grupo B pelo Grupo C.
- **C258** Potência: kW da ficha (ISO 1585, UNECE R85, GTR 21) contra os cv da nota; quem atesta e se a nota deve levar kW.
- **C259** Posições 8703.10 e 8703.90 e códigos de 8704 fora das listas: qual tabela vale.
- **C260** Versão sem CAT/Renavam (importação de veículo usado ou sem código): quais critérios valem.
- **C261** Art. 149, § 2º, I: combustível renovável, sistema reversível e híbrido (e a cilindrada do híbrido).
- **C262** Obrigação acessória e escrituração do IS: apuração, recolhimento, nota fiscal.
- **C263** Notas Complementares da Tipi 87-2, 88-1, 88-2 e 89-1: texto atual e alcance (só tenho os textos antigos dos Decretos 4.186/2002 e 8.168/2013, revogados).
- **C264** IPI: a `Al` da Lei 9.826 com as NC 87-13, 87-14 e 87-15 e o fim do IPI em 2027 (liga-se à C252).
- **C265** Conversão da MP 1.399: o que fazer com os cálculos se ela perder a eficácia.

# Origem: documento 205

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência das oito normas do automotivo: o que confirmam e o que mudam nos documentos 202 e 204 — Documento 205

> **O que este documento faz.** Você enviou, sem mensagem, oito normas (Lei 9.440/1997, Lei 9.826/1999, Decretos 10.457/2020, 7.422/2010 e 9.557/2018, Tipi, LC 214 compilada e o quadro dos decretos de 2010). Eu li o que interessa ao regime automotivo e conferi com o documento 202 (crédito presumido da CBS, aprovado) e com o documento 204 (IS, IPI e art. 149 do veículo, proposto). **Resultado: o 202 e o 204 se mantêm.** Há **uma correção minha** no 204, **cinco ajustes pequenos** (quatro campos novos e dois avisos), e **duas descobertas** que pesam mais que os ajustes: o Decreto 12.955 manda continuar valendo os Decretos 10.457 e 7.422 (art. 518, § 5º), e a Tipi que você enviou **não traz o Decreto 12.549** no capítulo 87.
>
> **Nada foi aplicado ao dicionário.** Ele está na revisão 38 (1.165 entidades e 13.204 campos). Este documento só vale junto com o 202 e o 204: com os três aprovados, a soma é 1.179 entidades e 13.468 campos (a conferir no "consolidar").

*Fontes: Lei 9.440/1997 (arts. 1º, 11, início do 11-A, 11-C e 12 a 18), Lei 9.826/1999 (inteira), Decreto 10.457/2020 (inteiro, com o Decreto 12.799/2025), Decreto 7.422/2010 (inteiro), Decreto 9.557/2018 (Anexos III e IV lidos; os demais artigos e anexos só varridos por remissão), Tipi do Decreto 11.158/2022 baixada do Planalto em 10/11/2026 (posições 87.03 e 87.04, Notas Complementares dos capítulos 87, 88 e 89), LC 214/2025 compilada (arts. 309 a 316), Decreto 12.955/2026 (arts. 518 e 519), Decreto 12.549/2025 e MP 1.399/2026 (art. 6º), já lidos nos documentos 202 e 204.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **Os Decretos 10.457 e 7.422 valem agora.** O Decreto 12.955, art. 518, § 5º, diz que, até o ato do § 4º (que define os requisitos dos compromissos), "permanecerão válidas" as disposições desses dois decretos. As condições deles são, portanto, a regra provisória do crédito da CBS de 2027 a 2032, e o documento 202 as tinha só em parte.
- **O que o 202 não tinha:** a informação anual dos investimentos em pesquisa até **31 de julho**, a **intimação com 30 dias** para regularizar, e o conflito entre a perda do direito do Decreto 7.422 (tributo com juros e multa) e o cancelamento com devolução proporcional da LC 214 (art. 315). Propomos quatro campos e dois avisos; o conflito vai ao contador (C267).
- **As fórmulas do 202 estão certas.** LC 214, arts. 311 e 312, e Lei 9.826, art. 1º, § 2º (32% do IPI), batem com o que o 202 usa. O "mês de fruição" do Decreto 10.457 (art. 2º, §§ 2º e 4º) reforça o padrão do 202 (contar do início da fruição), **sem fechar a C248**.
- **Uma consequência que o 202 já cobre, mas você deve conhecer:** projeto da Lei 9.440 que começou a fruir o crédito de IPI até janeiro de 2022 chega a janeiro de 2027 no 61º mês, e o crédito do art. 311 é **zero**.
- **Textos atuais das Notas Complementares (Q204-11 respondida).** Li a NC 87-2, a 88-1, a 88-2, a 88-3 e a 89-1 na Tipi. **A pista que dei no documento 204 sobre a NC 87-2 estava errada**: a NC 87-2 trata de ambulâncias, carros celulares e carros funerários; o texto dos 6 m³ do Decreto 8.168 é a NC 87-3 de hoje (6,02%).
- **A Tipi enviada está desatualizada no capítulo 87.** Mostra a posição 87.03 com 9,78% e 18,81% e as NC 87-4 a 87-12, e **não tem** as NC 87-13 a 87-15 nem os 6,30% do Decreto 12.549 (que produz efeitos desde 01/11/2025). Para a alíquota `Al` da Lei 9.826 (a de 31/12/2025, LC 214, art. 312, II) isso importa: a tabela certa é a do Decreto 12.549 com as Notas Complementares, não esta Tipi (C266).
- **Anexo XVII da LC 214 (lido depois):** a lista legal do IS confere com as posições e códigos do documento 204 e responde em parte a C259 (seção 4.4).
- **A numeração das Notas Complementares da Rota 2030 não fecha** entre o Decreto 9.557, o Decreto 12.549 e a Tipi (a "NC 87-16" e a "NC 87-17" do Decreto 9.557 não existem). Vai ao contador (C268).

## 2. O que li

| Norma | O que li | Para que serve |
|---------------------------|-------------------------------------|-------------------------------------|
| Lei 9.440/1997 | Arts. 1º, 11, início do 11-A, 11-C e 12 a 18 | Origem do crédito do art. 11-C (projetos habilitados do 202) |
| Lei 9.826/1999 | Inteira | Origem do crédito do art. 1º (SUDAM, SUDENE e Centro-Oeste): 32% do IPI, projetos apresentados até 31/10/1999, 10% em pesquisa |
| Decreto 10.457/2020 | Inteiro, com a redação do Decreto 12.799/2025 | Regulamenta o art. 11-C: faixas, condições, projetos novos de veículo elétrico |
| Decreto 7.422/2010 | Inteiro | Regulamenta o art. 1º da Lei 9.826 e o 11-A da Lei 9.440: condições, perda do direito |
| Decreto 9.557/2018 (Rota 2030) | Anexos III (eficiência) e IV (desempenho estrutural); os demais só por remissão | Conferir os critérios do 204 |
| Tipi (Decreto 11.158/2022, até o ADE RFB 1/2026) | Posições 87.03 e 87.04; Notas Complementares dos capítulos 87, 88 e 89 | Textos atuais das notas (Q204-11) e alíquotas |
| LC 214/2025 compilada | Arts. 309 a 316 | Conferir o 202 |
| Quadro decreto_2010 | É só o índice dos decretos de 2010 | Não traz regra |

## 3. Documento 202: o que as normas dizem

| Ponto | O que a norma diz | Efeito no 202 |
|----------------------|---------------------------------------|---------------------------------------|
| Os dois decretos valem | Decreto 12.955, art. 518, § 5º: até o ato do § 4º, valem o Decreto 10.457 (art. 11-C da Lei 9.440) e o Decreto 7.422 (art. 1º a 4º da Lei 9.826). | As condições abaixo são regra provisória. O 202 já dizia que o ERP só registra o que o ato diz; agora sabe qual é o texto. |
| Fórmulas | LC 214, art. 311 (11,60%, 10% e 8,70% por faixa; −20% do inicial ao ano de 2029 a 2032) e art. 312 (vendas × Al × (1 − Al) × 32%, 25,6%, 19,2%, 12,8% e 6,4%). Lei 9.826, art. 1º, § 2º: o crédito antigo era 32% do IPI. | **Confirmado.** Nada muda. |
| Mês de fruição | Decreto 10.457, art. 2º, § 2º: as mesmas três faixas (1º ao 12º, 13º ao 48º e 49º ao 60º mês "de fruição do benefício"), para vendas de 01/01/2021 a 31/12/2025; § 4º: o crédito "ficará extinto em 31 de dezembro de 2025 ainda que os períodos [...] não tenham se encerrado". | O mês de fruição conta do início da fruição do crédito de IPI (2021 em diante), e a CBS segue a faixa de onde parou. **Sustenta o padrão do 202** (`desde_inicio_fruicao`). Não fecha a C248: a LC 214 não diz isso expressamente. |
| Projeto antigo sem saldo | Janeiro de 2022 é o 1º mês; janeiro de 2027 é o 61º. | Quem começou a fruir até 01/2022 tem percentual zero em 2027. O aviso 3 do 202 (mês acima de 60) já cobre. |
| Condições de fruição | Decreto 10.457, art. 3º: (I) pesquisa de 10% do crédito apurado; (II) regularidade fiscal (Lei 9.069, art. 60); (III) **informações sobre os investimentos até 31 de julho de cada ano**; (IV) não acumulação com ZFM, ALC, Finor e Finam; (V) obrigações da Lei 11.434, art. 8º; § 1º: investimentos nas regiões Norte, Nordeste e Centro-Oeste, exceto a ZFM. O Decreto 7.422, art. 4º, tem condições parecidas: pesquisa de 10%, regularidade fiscal, informação até 31/07, não acumulação (no art. 3º, só com outros benefícios federais, exceto os regionais do IRPJ) e investimentos nas áreas da SUDAM e da SUDENE e no Centro-Oeste, exceto a ZFM e o Distrito Federal. | O 202 já tem os 10%, a regularidade fiscal (art. 518, § 6º) e a não acumulação (aviso 14). **Falta a informação anual de 31/07** (ajuste A1). |
| Intimação | Decreto 10.457, art. 3º, § 2º, e Decreto 7.422, art. 4º, § 2º: descumprida a regularidade fiscal ou a informação anual, a empresa é intimada para regularizar em **até 30 dias** da intimação (o 7.422 diz "uma única vez"). | **Falta o prazo** (ajuste A1). |
| Verificação | Decreto 10.457, art. 3º, §§ 3º e 4º: o órgão do governo ou auditoria credenciada verifica; o resultado vai à Receita em até três anos da utilização dos créditos. | O 202 já guarda `Data_Auditoria` (art. 519, parágrafo único, do Decreto 12.955). Nada muda. |
| Saldo de pesquisa | Decreto 7.422, art. 6º, parágrafo único: o que faltar do mínimo soma-se ao mínimo do ano seguinte; o excesso dos dois anos anteriores pode ser usado. | O ERP registra o `Valor_Realizado` que o ato e a auditoria dizem. **Sem cálculo.** A compensação vale para a CBS? C267 (a). |
| Perda do direito | Decreto 7.422, art. 7º: portaria do Ministro da Fazenda declara a perda; os efeitos começam no 1º dia do ano (pesquisa e informação) ou no descumprimento (regularidade, não acumulação e demais); o tributo não pago é devido com juros e multa. | **Conflita com a LC 214, art. 315**: cancelamento da habilitação e devolução só da parcela F1 × F2 × F3, sem multa. O 202 seguiu a LC 214. Qual prevalece? C267 (b). |
| Projetos novos de veículo elétrico | Decreto 10.457, art. 2º, §§ 6º a 8º (Decreto 12.799/2025): capacidade de até 35 mil unidades por ano; investimento de pelo menos capacidade × R$ 33.700 até 31/12/2026; limite global de R$ 132.936.000 para fruição **só em 2026**; declaração irretratável do montante máximo de fruição, com renúncia ao excesso. | Os mínimos entram em `investimento_minimo` do ato. O limite é de 2026, antes do crédito da CBS. A declaração do máximo vale para 2027 a 2032? C267 (c). **Não proponho campo** até a resposta. |
| Lei 9.826 | Art. 1º, § 3º, a partir da Lei 14.076/2020: crédito até 31/12/2025; art. 2º: projetos apresentados até 31/10/1999, implantados em 42 meses, direito desde a aprovação. | Histórico. O projeto entra com o ato concessório; nada muda. |

## 4. Documento 204: o que as normas mudam

### 4.1 Textos atuais das Notas Complementares (Q204-11 respondida)

| Nota | Texto atual da Tipi | O que a MP 1.399, art. 6º, III, faz |
|-------|----------------------------------------------|----------------------------------------------|
| NC 87-2 | Alíquota zero para **ambulâncias, carros celulares e carros funerários**, classificados na posição 87.03. | IS em zero até 31/12/2027 (alínea "a", 1). |
| NC 87-3 | Alíquota fixa de 6,02% para o código 8703.22.90 com habitáculo de passageiros e motorista superior a 6 m³, com certificação da Receita. | Não citada. É a que o Decreto 8.168/2013 mostrava como "87-2". |
| NC 88-1 | Zero na posição 88.02 (exceto 8802.60.00): (a) adquirida ou arrendada por concessionária de linha regular de transporte aéreo; (b) por empresa de aerofotogrametria autorizada pelo Ministério da Defesa; (c) aviões agrícolas inscritos no Registro Aeronáutico Brasileiro. | IS em zero até 31/12/2027: as letras "a" e "b" (aquisição ou arrendamento) e a "c" (aeronave). |
| NC 88-2 | Alíquota de **3,25%** na posição 88.02 quando adquirida ou arrendada por empresa de táxi-aéreo. | IS **reduzido em 50%** até 31/12/2027 (alínea "b"). |
| NC 88-3 | Zero na subposição 8802.1 quando adquirida ou arrendada pelos órgãos de segurança pública da União, dos estados e do Distrito Federal. | **Não citada** no art. 6º; a MP trata o uso operacional exclusivo das Forças Armadas e da segurança em outro dispositivo (não incidência). A 88-3 está coberta por ele ou fica sem benefício? Complemento da C263. |
| NC 89-1 | Zero nos barcos e embarcações dos códigos 8903.2 e 8903.3 adquiridos por **empresas de turismo**, incorporados ao ativo imobilizado e destinados aos serviços turísticos da empresa. | IS em zero até 31/12/2027 (alínea "a", 2). |

**Correção ao documento 204.** O quadro "Transitório" da seção 2.1, a Q204-11, a seção 9 ("Não li") e a C263 do documento 188 dizem que a NC 87-2 seria a dos veículos de habitáculo maior que 6 m³ e que eu não tinha o texto da NC 89-1. **Os dois pontos estão errados ou superados:** a NC 87-2 é a das ambulâncias, carros celulares e carros funerários, e a NC 89-1 é a das empresas de turismo. As hipóteses `aliquota_zero_nota_complementar_tipi` e `reducao_50_nota_complementar_tipi` do 204 ficam como estão; o que falta é dizer **qual nota** vale na venda (ajuste B1).

### 4.2 A Tipi enviada não está atualizada no capítulo 87

A Tipi do Planalto que você enviou lista as atualizações até o Decreto 12.665/2025 e o Ato Declaratório Executivo RFB nº 1/2026, mas, no capítulo 87, **não incorporou o Decreto 12.549/2025**:

- a posição 87.03 aparece com 5,27%, 9,78%, 18,81% e 33,86%, e a 87.04 com 0, 2,6, 5,2 e 6,5%; o Decreto 12.549 (Anexo I) fixa 6,30% nos códigos de 87.03 e, em 87.04, 0, 3,9 e 6,5% por destaque;
- aparecem as NC 87-4 a 87-12, que o art. 7º do Decreto 12.549 revoga (o parágrafo único mantém as reduções da Rota 2030 enquanto não vigorar a revogação), e **não aparecem** as NC 87-13, 87-14 e 87-15;
- o Decreto 12.549 produz efeitos desde 01/11/2025 (a NC 87-15, desde 11/07/2025), isto é, **antes de 31/12/2025**, a data da alíquota `Al` da Lei 9.826.

**Efeito.** Quem carregar `Cad_Classificacao_Mercadoria.Aliquota_Ipi` da Tipi do Planalto e usar a versão de 31/12/2025 vai calcular o crédito da Lei 9.826 com alíquotas que não eram as vigentes naquela data. A fonte certa é a tabela do Decreto 12.549 com as Notas Complementares, ou a Tipi consolidada da Receita. A LC 214, art. 312, II, diz "inclusive Notas Complementares", o que confirma a resposta (a) da C264: **a `Al` inclui as notas**. Como as NC 87-13 a 87-15 variam por **versão** do veículo e a LC fala em "cada posição na Tipi", fica aberto se a `Al` é por posição ou por versão (C266). O 202 já aceita `Al` informada no produto, e isso basta.

### 4.3 Rota 2030 e Mover: os critérios batem

Conferi as seis fórmulas de consumo energético dos itens 3 e 4 do Anexo III do Decreto 9.557 (CE2 e CE3, com as constantes 0,920304 e 0,000473; 0,707190 e 0,000717; 0,507320 e 0,000988; 0,970200 e 0,000498; 0,745531 e 0,000756; 0,534825 e 0,001041) com o Anexo III do Decreto 12.549: **são iguais**. No desempenho estrutural, o item 6 do Anexo IV do Decreto 9.557 (todos os requisitos do Grupo A e do Grupo B, um ponto) corresponde ao item 5 do Anexo IV do Decreto 12.549, o que reforça a leitura da C257 (a MP cita o "item 2", e o critério é o do "item 5").

**Mas a numeração das notas não fecha:**

| Onde | O que diz |
|----------------------------------------|------------------------------------------------------------|
| Decreto 9.557, Anexo III, item 3 (2 pontos) | NC 87-12 e NC 87-14 |
| Decreto 9.557, Anexo III, item 4 (1 ponto) | NC 87-13 e NC 87-15 |
| Decreto 9.557, Anexo IV, item 6 (1 ponto) | **NC 87-16 e NC 87-17**, que não existem na Tipi nem no Decreto 12.549 |
| Decreto 12.549, Anexo III, itens 2 e 3 | NC 87-13 e NC 87-14, tanto no item 2 (dois pontos) quanto no item 3 (um ponto) |
| Tipi: NC 87-7 a 87-12 | Reduções da Rota 2030 até 31/12/2026, com os itens 3, 4, 7 e 8 do Anexo III e 6, 9 e 10 do Anexo IV do Decreto 9.557 |

Isso não muda o 204: o `Cad_Is_Veiculo_Ajuste` guarda os valores, não os números das notas. Muda a **leitura do contador** sobre qual redução vale para cada versão em 31/12/2025 (C268).

### 4.4 Anexo XVII da LC 214 (lista legal do Imposto Seletivo)

Li o Anexo XVII na LC 214 compilada (a lista que o dicionário já carregou como `Cad_Lista_Legal_Item` na revisão 26 e que o documento 204 usa como base das linhas de NCM). Comparei com as 25 linhas do Anexo XVII que estão nas 708 de `Cad_Lista_Legal_Item` da revisão 26 (tipo `imposto_seletivo`) e com as 10 linhas de NCM do documento 204, e **tudo confere**, sem diferença de código, de exceção ou de ressalva (os 24 códigos do texto, mais a linha sem código dos concursos de prognósticos e fantasy sport):

| Grupo | Texto do Anexo XVII | Com o documento 204 |
|-----------------|-------------------------------------------|----------------------------------------|
| Veículos | 87.03; 8704.21, 8704.31, 8704.41.00, 8704.51.00, 8704.60.00 e 8704.90.00, todos "exceto os caminhões"; ressalvados os veículos com **características técnicas específicas para uso operacional** das Forças Armadas ou dos órgãos de Segurança Pública | Mesmas seis posições e códigos de 8704 e a posição 87.03 inteira. |
| Aeronaves e embarcações | 8802, exceto 8802.60.00; embarcações **com motor** da posição 8903; mesma ressalva de uso operacional | Linhas 8802, 8903.3 e 8903 (a motor). |

O que isso fecha ou aperta:

- **C259 (a), respondida em parte:** a lista legal alcança a posição **87.03 inteira**, inclusive 8703.10 e 8703.90. A tabela de ajustes do Anexo II da MP vale para ela toda (como o 204 propõe).
- **C259 (b), respondida em parte:** em 8704 só entram os seis códigos listados; 8704.10, 8704.22, 8704.23, 8704.24 e 8704.32 estão **fora** do IS, e nos seis a lei exclui os caminhões (a MP define caminhão por peso bruto de 3.500 kg ou mais, com a picape fora). O 204 já não cria linha para os demais.
- **O uso operacional é por característica técnica, não por comprador.** Isso aperta o complemento da C263 (a): a NC 88-3 dá zero a helicóptero comprado por órgão de segurança, mas o Anexo XVII só retira do IS o bem com característica técnica específica de uso operacional. Um helicóptero comum comprado pela polícia **não está** na ressalva da lei, e a MP, art. 6º, não cita a NC 88-3. Fica sem benefício, salvo resposta do contador.
- **Sem ressalva para táxi, pessoa com deficiência e versão sustentável:** o zero deles é alíquota zero da MP (art. 4º), não exclusão da lista; o bem continua sujeito ao IS, com alíquota zero, como o 204 modela.

## 5. Proposta

### 5.1 Ajustes ao documento 204 (B1)

**B1. Qual nota complementar vale na venda.** Dois campos novos em `Mov_Is_Veiculo_Apuracao` (de 22 para 24 campos):

| Campo | Tipo | Descrição |
|------------------|-----------------------------------------|-----------------------------------------|
| `Condicao_Nota_Complementar` | enumeração {nc_87_2_ambulancia_carro_celular_funerario, nc_88_1_a_concessionaria_linha_regular, nc_88_1_b_aerofotogrametria, nc_88_1_c_aviao_agricola, nc_88_2_taxi_aereo, nc_89_1_empresa_turismo}, opcional | A nota da Tipi em que a venda se enquadra. Preenchido quando `Hipotese_Excecao` é `aliquota_zero_nota_complementar_tipi` ou `reducao_50_nota_complementar_tipi`. |
| `ID_Documento_Condicao` | referência (Cad_Documento), opcional | O documento que prova a condição do adquirente (concessão de linha aérea, autorização da Defesa, inscrição no RAB, cadastro de turismo, laudo do tipo de veículo). |

**Regras do Motor.** Só aceita a hipótese com `Condicao_Nota_Complementar` preenchida; confere a NCM (87.03 para a NC 87-2; 88.02, exceto 8802.60.00, para a NC 88-1 e a NC 88-2; 8903.2 e 8903.3 para a NC 89-1); só vale na data da venda até **31/12/2027** (MP, art. 6º); a NC 88-2 reduz em 50% e as demais zeram. Fora disso, o IS segue o cálculo normal e o Motor avisa. A NC 88-3 não tem valor na lista: fica à espera do complemento da C263.

### 5.2 Ajustes ao documento 202 (A1)

**A1. As condições dos Decretos 10.457 e 7.422.** Três campos novos em `Mov_Habilitacao_Automotiva_Compromisso` (de 14 para 17 campos) e um valor novo na enumeração `Tipo_Compromisso`:

| Campo ou valor | Tipo | Descrição |
|---------------------------------|-----------------|-------------------------------------------------|
| `Tipo_Compromisso` ganha `informacao_anual_pdi` | valor da enumeração | A informação anual dos investimentos em pesquisa, desenvolvimento e inovação (Decreto 10.457, art. 3º, III; Decreto 7.422, art. 4º, III). |
| `Data_Limite_Cumprimento` | data, opcional | Quando o compromisso deve estar cumprido. Na `informacao_anual_pdi`, o Motor sugere 31/07 do ano seguinte ao do crédito; o usuário pode mudar quando o ato disser outra data. |
| `Data_Intimacao` | data, opcional | A intimação para regularizar a regularidade fiscal ou a informação anual. |
| `Data_Limite_Regularizacao` | data, opcional | Calculada: `Data_Intimacao` mais 30 dias corridos (leitura minha, C267 (d)). |

**Dois avisos novos** (a tabela da seção 6 do 202 passa de 20 para 22 avisos): **21.** informação anual de pesquisa **vencida ou a vencer em 30 dias** (`Data_Limite_Cumprimento`); **22.** intimação com prazo de regularização **aberto ou vencido** (`Data_Limite_Regularizacao`). Nenhum parâmetro novo: o dia 31/07 e os 30 dias são texto do Decreto, citado no aviso, e não entram em `Cad_Credito_Automotivo_Parametro`.

**O que não proponho.** O cálculo do saldo de pesquisa (Decreto 7.422, art. 6º, parágrafo único), a perda do direito por portaria (art. 7º) e a declaração do montante máximo de fruição (Decreto 10.457, art. 2º, § 8º) ficam sem campo até o contador responder a C267: o conflito com o art. 315 da LC 214 pode mudar o desenho da devolução.

### 5.3 Alíquota `Al` da Lei 9.826

O 202 **não muda**: ele aceita a `Al` informada no produto da habilitação, e é nela que o ERP deve gravar a alíquota correta de 31/12/2025. O que muda é a **fonte**: a tabela do Decreto 12.549 (Anexo I), com as Notas Complementares, e não a Tipi do Planalto enviada. A Q205-4 pergunta se você quer que eu prepare essa tabela como carga provisória das posições 8702 a 8704.

## 6. Perguntas

| Id | Pergunta | Recomendação |
|----------|--------------------------------------------------------------------|----------------------|
| Q205-1 | Aceita a **correção** do documento 204: a NC 87-2 é a das ambulâncias, carros celulares e carros funerários; a NC 89-1 é a das empresas de turismo; a Q204-11 fica respondida e os textos atuais das notas passam a ser os da seção 4.1? | Sim |
| Q205-2 | Aprova o ajuste **B1**: `Condicao_Nota_Complementar` e `ID_Documento_Condicao` em `Mov_Is_Veiculo_Apuracao` (24 campos) e as regras do Motor da seção 5.1, com a NC 88-3 fora até o complemento da C263? | Sim |
| Q205-3 | Aprova o ajuste **A1** no documento 202: três campos novos e um valor novo em `Mov_Habilitacao_Automotiva_Compromisso` (17 campos), dois avisos (22 no total) e nenhum parâmetro novo, com o saldo de pesquisa, a perda do direito e a declaração do máximo de fruição **fora** até a C267? | Sim |
| Q205-4 | Pede que eu prepare, num próximo documento, a **tabela da alíquota de IPI de 31/12/2025** das posições 8702 a 8704 (Decreto 12.549, Anexo I, com as Notas Complementares e as reduções da Rota 2030 que valiam em 31/12/2025), como carga provisória da `Al` da Lei 9.826, e envia, quando puder, a **Tipi consolidada da Receita** com o Decreto 12.549 incorporado? | Preparar e enviar |

## 7. O que acontece se você aprovar

- **Documento 204 (B1 e a correção):** 24 campos em `Mov_Is_Veiculo_Apuracao` e a seção "Transitório" com os textos certos. O documento 204 passa a 1.171 entidades e 13.333 campos (sobre a revisão 38).
- **Documento 202 (A1):** 17 campos em `Mov_Habilitacao_Automotiva_Compromisso`, 22 avisos. O documento 202 passa a 1.173 entidades e 13.339 campos.
- **Os três juntos (202, 204 e 205):** 1.179 entidades, **13.468 campos**, 3.486 campos de referência e 357 domínios. São somas minhas, a conferir no "consolidar". Nada é aplicado antes.
- **Ao contador:** três perguntas novas, C266 a C268 (documento 188, Parte 13), e um complemento na C263.

## 8. Limites

- **Não li:** os arts. 13 a 19 e os Anexos I, II e V a X do Decreto 9.557 (habilitação ao Rota 2030, que não afeta o crédito da CBS), o Decreto 9.557 em relação às NC 87-16 e 87-17 (procurei, não achei), nenhum ato concessório e o ato do MDIC sobre o registro de versão sustentável.
- **A Tipi que li está desatualizada no capítulo 87.** Os textos das Notas Complementares 87-2, 87-3, 88-1, 88-2, 88-3 e 89-1 são os da Tipi do Planalto; se a Receita alterou alguma nota depois do ADE RFB nº 1/2026, não vi.
- **A leitura do mês de fruição** (seção 3) é minha; só a Receita ou o MDIC fecham a C248.
- **O dado de `Data_Limite_Regularizacao`** usa 30 dias corridos por leitura minha: o Decreto diz "até trinta dias, contado da data da intimação".

## Anexo A. Perguntas ao contador (C266 a C268, documento 188, Parte 13)

- **C266** · LC 214, art. 312, II, Decreto 12.549/2025 e Tipi · A alíquota de IPI de 31/12/2025 da Lei 9.826 e as notas da MP 1.399.
- **C267** · Decretos 7.422/2010 e 10.457/2020, e Decreto 12.955, art. 518, § 5º · As condições que valem hoje e o conflito com o art. 315 da LC 214.
- **C268** · Decreto 9.557/2018, Anexos III e IV, e Decreto 12.549/2025, art. 7º, parágrafo único · A numeração das Notas Complementares das reduções da Rota 2030.

O texto completo de cada pergunta está no documento 188, Parte 13. A C263 (Parte 12) ganha um complemento: os textos atuais das notas estão na seção 4.1 deste documento, e a pergunta passa a ser só sobre o alcance (a prova do adquirente, a NC 88-3 e a NC 87-3 fora da lista da MP).

# Origem: documento 206

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Programa Mover e Rota 2030: ato de registro, habilitação, pesquisa e desenvolvimento e autopeças não produzidas (bloco B8) — Documento 206

> **O que este documento faz.** Você enviou a página e a legislação do Rota 2030 do MDIC e o modelo de pedido de ato de registro, e escolheu o escopo "programa inteiro: ato, habilitação, P&D e autopeças". Li a Lei 14.902/2024 (Mover), o Decreto 12.435/2025, o Decreto 9.557/2018 (Rota 2030) e o modelo, e desenhei o bloco **B8**: 18 entidades novas que registram o ato de registro de compromissos, a habilitação, o projeto, os dispêndios, o crédito financeiro, os aportes ao FNDIT, o regime de autopeças e as obrigações com o MDIC. Entra também o legado do Rota 2030 (a dedução do IRPJ e da CSLL), que a lei nova não revogou por inteiro.
>
> **Nada foi aplicado ao dicionário.** Ele está na revisão 38 (1.165 entidades e 13.204 campos). Este documento só vale com a sua resposta às Q206-1 a Q206-12.

*Fontes: Lei 14.902/2024 (texto de 02/07/2025, arts. 2º a 8º e 12 a 32), Decreto 12.435/2025 (arts. 1º a 15 e Anexo I; os Anexos II a IV só varridos), Decreto 9.557/2018 (arts. 13 a 38, Anexos VI, X e XI só varridos), páginas "Rota 2030 - Mobilidade e Logística" e "Legislação Rota 2030" do MDIC e a planilha "Solicitação de Ato de Registro de Compromissos – Pessoa Jurídica". Dicionário: revisão 38, mais os documentos 202, 204 e 205.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **O que o MDIC pede de quem vende veículo no País.** Desde 01/06/2025, o fabricante ou o importador de veículo novo dos códigos do Anexo I do Decreto 12.435 precisa ter **ato de registro de compromissos** (eficiência energética, reciclabilidade, rotulagem e desempenho estrutural). Quem importa sem o ato paga multa de 20% e só nacionaliza com o comprovante (art. 7º). O ato antigo do Rota 2030 foi revogado na mesma data (art. 14).
- **O que o Mover dá a quem faz pesquisa e desenvolvimento.** A empresa **habilitada** forma **crédito financeiro de CSLL**: 50% dos dispêndios, limitado a 5% da receita bruta do segundo mês anterior, com acréscimos por indicadores (até 7%, 13% ou 16% da receita) e crédito sobre o investimento em ativo fixo (12,5% ou 25%). O crédito é compensado ou ressarcido em dinheiro no 48º mês; os tetos globais vão de R$ 3,5 bilhões (2024) a R$ 4,1 bilhões (2028).
- **O que o regime de autopeças pede.** A importação sem produção nacional equivalente é **isenta do Imposto de Importação**, com contrapartida de **2% do valor aduaneiro** em P&D, até o último dia útil do segundo mês depois do desembaraço, e aplicação do bem na industrialização em três anos.
- **Proposta:** **18 entidades novas** (247 campos, contando 1 campo novo em entidade do 204), **1 domínio novo** (`tipo_atividade_pd_mover`, 6 valores), 4 valores novos em domínios existentes, 3 valores novos em enumerações (`Mov_Credito_Fiscal.Origem` e `Mov_Titulo.Origem_Tipo`), **34 linhas de parâmetros legais** (28 códigos, todos documentados pela regra da Q201-3), **80 linhas** do Anexo I do Decreto 12.435 na lista legal e **4 obrigações novas** no catálogo. O ERP **registra, calcula o que a lei fecha e avisa; não bloqueia** (D-N284).
- **Três achados.** (1) O **Rota 2030 acabou**: a habilitação cessou em 30/11/2023 e o ato de registro foi revogado em 01/06/2025; só ficam os direitos adquiridos. O modelo de pedido que você enviou é de 2018 e pede os documentos do art. 2º do Decreto 9.557. (2) A **multa das autopeças** é de 30% sobre a diferença na lei (art. 28, § 1º) e de 100% no Decreto 9.557 (art. 38, § 3º); a lei é posterior, e o desenho usa 30% (C275). (3) A aba **Pontuação** do modelo tem 14 perguntas que somam 25 pontos, com fórmulas quebradas, e não diz a que processo serve; **não modelei** (Q206-11).
- **Contador:** 9 perguntas novas, C269 a C277 (documento 188, Parte 14).

## 2. O que li

| Fonte | O que li | O que tirei |
|-------------------|-----------------------------------------|-----------------------------------------|
| Lei 14.902/2024 | Arts. 2º a 8º (requisitos, ato, multas), 12 a 25 (habilitação, créditos, penalidades), 26 a 28 (autopeças), 29 (FNDIT) e 31 | Os percentuais, limites, prazos e penalidades do Anexo A |
| Decreto 12.435/2025 | Arts. 1º a 15 e Anexo I | O ato de registro, as multas por requisito, a importação sem ato e os 80 códigos da Tipi |
| Decreto 9.557/2018 | Arts. 13 a 38 | A habilitação e a dedução do Rota 2030; o regime de autopeças (arts. 34 a 38), ainda a única regra detalhada |
| Páginas do MDIC | Duas | A lista de 17 portarias do Rota 2030 e a estrutura do programa; nenhuma portaria do Mover |
| Modelo de pedido (planilha) | Três abas | Os campos do requerimento e a declaração; a aba Pontuação |

O modelo é um exemplo preenchido de 2018 (assinado em novembro de 2018, de uma montadora); **não copiei nenhum dado dele**, só os campos: razão social, CNPJ da matriz, contato, endereço, anexos (contrato social, procuração, identidade do solicitante) e a declaração de compromisso.

## 3. O que o dicionário já tem

| Peça | Entidade | Uso no B8 |
|----------------------|----------------------------------|--------------------------------------------|
| Habilitação de regime especial | `Cad_Habilitacao_Regime_Especial` (21 campos) | O Mover e as autopeças entram como dois tipos novos; o ato e a situação ficam aqui |
| Regime automotivo (B6) | `Cad_Habilitacao_Automotiva` e as outras sete do 202 | Outro regime, da LC 214; não se mistura com o Mover |
| Lista legal | `Cad_Lista_Legal_Item` | O Anexo I do Decreto 12.435 e a lista de autopeças entram como dois tipos de lista |
| Importação | `Mov_Duimp`, `Mov_Duimp_Item`, `Mov_Duimp_Item_Tributo` | A multa sem ato e a isenção do II ligam-se ao item |
| Crédito e compensação | `Mov_Credito_Fiscal`, `Mov_Perdcomp` | O crédito financeiro do Mover nasce e é compensado aqui |
| Título | `Mov_Titulo` | Aportes e recolhimentos viram título a pagar |
| Apuração do IRPJ e da CSLL | `Mov_Apuracao_Irpj_Csll_Item` (`Valor_Deducoes`) | Recebe a dedução do Rota 2030 |
| Contabilidade | `Mov_Lancamento`, `Cad_Dimensao_Contabil_Valor` | O dispêndio liga-se ao lançamento e ao centro de custo de P&D |
| Versão sustentável (204) | `Cad_Veiculo_Versao_Sustentavel` | Recebe a referência ao ato de registro |

Não há hoje nenhuma entidade de Mover, de Rota 2030, de FNDIT nem de dispêndio de P&D (procurei por nome e por texto nos campos).

## 4. Achados e leituras minhas

## 1. **O Rota 2030 acabou.** O Decreto 9.557 fixa a habilitação até 30/11/2023 e manda cancelar todas nessa data, "exceto quanto ao cumprimento dos compromissos assumidos e ao usufruto dos direitos adquiridos" (art. 14, II e § 4º). O Decreto 12.435 revoga os atos de registro do art. 2º do Decreto 9.557 a partir de 01/06/2025 (art. 14). A página do MDIC, atualizada em 06/07/2026, ainda descreve o programa antigo. O desenho trata o Rota 2030 como **legado**: um valor de `Programa` na habilitação e uma entidade de dedução. 2. **O Mover não substitui tudo por inteiro.** O art. 21, I, da Lei 14.902 diz que os benefícios do Mover **não se acumulam** com os arts. 1º a 26 da Lei 13.755 (a lei do Rota 2030). O regime de autopeças, porém, está na Lei 14.902 (arts. 26 a 28) com o Decreto 9.557 como único detalhe; **não achei decreto novo** do regime. Uso o Decreto 9.557, arts. 34 a 38, como regra e marco a divergência da multa (C275). 3. **Multa das autopeças: 30% ou 100%.** Lei 14.902, art. 28, § 1º: 30% sobre a diferença entre o aporte devido e o realizado. Decreto 9.557, art. 38, § 3º: 100%. A lei é de 2024 e o decreto de 2018; uso 30% (Q206-7). 4. **A multa de importação sem ato tem base composta.** Decreto 12.435, art. 7º, I: 20% "sobre o valor aduaneiro, acrescido dos tributos da nacionalização e de margem de comercialização de 20%". Leio como 20% × (valor aduaneiro + tributos) × 1,20 (C271). A Lei (art. 5º) fala em 20% da receita da venda; para o importado, o art. 5º, parágrafo único, manda cobrar na nacionalização. 5. **Os tetos de multa dos requisitos.** As multas de eficiência energética (arts. 6º e 7º da Lei: R$ 50 a R$ 500 por faixa) e de desempenho estrutural multiplicam por veículo licenciado, somam no máximo 20% da receita dos veículos que não cumpriram (art. 8º, § 1º) e, nos importados, 20% do valor aduaneiro mais tributos (§ 2º). Só a multa maior vale quando falham os dois ciclos de eficiência (art. 6º, parágrafo único). **O ERP não recalcula**: registra o valor que o MDIC apurou (Q206-6, C270). 6. **O dispêndio mínimo e o crédito.** O benefício "não incidirá" sobre 0,6%, 0,3% e 0,3% da receita bruta (art. 16, § 4º): é o dispêndio mínimo, que não gera crédito. A lei é anual; o crédito é mensal. **Leio** que os primeiros dispêndios aprovados do ano cobrem o mínimo e só o excedente forma crédito (C274). 7. **Os indicadores do art. 18.** O crédito de 50% "poderá ser acrescido" em até 20 pontos (fabril e mercado, limite 7% da receita) e em até 250 pontos (tecnologia avançada, limite 13% ou 16% da receita dos produtos). Leio que os pontos **somam ao 50%** e que o limite de receita **substitui** o de 5% (C274). Os pesos e a escala MRL estão em ato do MDIC que **não li**. 8. **A aba Pontuação.** Quatorze perguntas (eficiência, segurança, conectividade, novos materiais, inovação, reciclabilidade, novo modelo, início da produção local, componentes nacionais, baixa escala, complexidade, patentes, inexistência de tecnologia, política industrial) valem 1 ou 2 pontos, até 25. As fórmulas apontam para células removidas (`#REF!`) e as perguntas falam de "autopeça importada": parece pontuação de pleito de autopeça não produzida. Não achei essa pontuação na lei nem nos decretos (Q206-11). 9. **Os anexos de 2018.** O Anexo X (lista de autopeças não produzidas, cerca de mil linhas) e o Anexo XI (percentuais mínimos do Rota 2030, 2018 a 2023) são de 2018; a Camex altera a lista (Decreto 9.557, art. 34, § 3º). Não carreguei nenhum (Q206-10).

## 5. Proposta

### 5.1 Como as peças se encaixam

O B8 tem quatro grupos. O **grupo 1** responde "a empresa pode vender ou importar veículo?" (ato de registro, requisitos por ano, multa na importação sem ato). O **grupo 2** responde "a empresa pode formar crédito de P&D?" (habilitação, projeto, dispêndios, mínimo, crédito, indicadores, aportes, ocorrências). O **grupo 3** responde "a importação de autopeça com isenção está em dia?" (item importado e contrapartida de 2%). O **grupo 4** cobre as obrigações com o MDIC e o legado do Rota 2030. O Mover e as autopeças são dois tipos novos de `Cad_Habilitacao_Regime_Especial`, como o B6 fez com o regime automotivo e a Suframa com a ZFM.

| Entidade | Para quê | Vigência | Campos |
|-----------------------------|------------------------------------------------------|---------|--------|
| `Cad_Mover_Ato_Registro` | O ato de registro de compromissos que o MDIC emite ao fabricante ou ao importador de veículos novos (Decreto 12.435, art. | sim | 23 |
| `Mov_Mover_Requisito_Ano` | Cada requisito do art. | não | 14 |
| `Mov_Mover_Importacao_Sem_Ato` | A importação de veículo por quem não tem ato de registro de compromissos: a multa compensatória de 20% sobre o valor aduaneiro mais os tributos da nacionalização mais a margem de 20%, recolhida como aporte ao FNDIT, e a informação ao importador autorizado da marca (Decreto 12.435, art. | não | 14 |
| `Cad_Mover_Habilitacao` | A habilitação da empresa ao regime de incentivos à pesquisa, ao desenvolvimento e à produção tecnológica do Programa Mover (Lei 14.902, arts. | sim | 19 |
| `Cad_Mover_Projeto` | O projeto com autorização prévia do MDIC que sustenta os créditos financeiros: de pesquisa e desenvolvimento (art. | não | 14 |
| `Mov_Mover_Projeto_Cronograma` | O cronograma físico-financeiro e de produção do projeto (art. | não | 9 |
| `Mov_Mover_Credito_Autorizacao_Ano` | O valor de crédito financeiro que o MDIC autoriza ao projeto em cada ano-calendário, dentro do teto global da lei (R$ 3,5 bilhões em 2024 a R$ 4,1 bilhões em 2028, art. | não | 9 |
| `Mov_Mover_Dispendio` | Cada dispêndio de pesquisa e desenvolvimento, de engenharia ou de investimento em ativo fixo que a empresa lança no Mover: o valor, a atividade, a forma de execução, a prova e a elegibilidade. | não | 16 |
| `Mov_Mover_Dispendio_Minimo_Ano` | O dispêndio mínimo do ano: o percentual da receita bruta, o realizado, o resíduo que passa ao ano seguinte, o excesso dos dois anos anteriores e o complemento por aporte (Lei 14.902, art. | não | 11 |
| `Mov_Mover_Credito_Apuracao` | A apuração mensal do crédito financeiro do Mover, por habilitação e por tipo de crédito: a base de dispêndios, o saldo não utilizado, o limite sobre a receita bruta do segundo mês anterior, o percentual e o crédito calculado. | não | 17 |
| `Mov_Mover_Credito_Indicador` | Os pontos percentuais que cada indicador do art. | não | 7 |
| `Mov_Mover_Aporte` | Todo aporte ao FNDIT ou a conta de programa prioritário: o dispêndio feito sob a forma de aporte, o complemento de glosa, a contrapartida de 2% das autopeças e as multas pagas por aporte. | não | 13 |
| `Mov_Mover_Habilitacao_Ocorrencia` | A prorrogação, a suspensão, o cancelamento e o restabelecimento da habilitação, com a consequência de cada um: o cancelamento retroage ao início do ano-calendário do fato e obriga a recolher os créditos ressarcidos ou compensados, ou a estorná-los, até o último dia útil do mês seguinte (Lei 14.902, arts. | não | 12 |
| `Mov_Mover_Obrigacao_Acessoria` | As obrigações de prestar informação ao MDIC que a lei e o decreto criam: relatório de acompanhamento do ato, comprovação anual da habilitação e dos dispêndios, inventário e pegada de carbono, comprovação do aporte das autopeças. | não | 13 |
| `Cad_Mover_Parametro` | Os parâmetros legais do Programa Mover e do regime de autopeças: percentuais, limites, prazos e tetos. | sim | 14 |
| `Mov_Autopecas_Importacao_Item` | O item importado no regime de autopeças não produzidas (isenção do Imposto de Importação das partes, peças, componentes, conjuntos, subconjuntos e pneumáticos sem produção nacional equivalente: Lei 14.902, art. | não | 14 |
| `Mov_Autopecas_Contrapartida` | A contrapartida de 2% do valor aduaneiro em pesquisa, desenvolvimento e inovação e programas prioritários, por habilitação e mês de desembaraço, com o prazo (último dia útil do segundo mês seguinte), a multa sancionatória e a multa de mora (Lei 14.902, arts. | não | 14 |
| `Mov_Rota_2030_Deducao` | A dedução do IRPJ e da CSLL devidos da empresa habilitada ao Rota 2030: 30% dos dispêndios de pesquisa e desenvolvimento, mais até 15% sobre os estratégicos (limite de 45%), com o excedente levado aos períodos seguintes (Decreto 9.557, art. | não | 13 |


### 5.2 Grupo 1: Ato de registro de compromissos (Decreto 12.435)

#### `Cad_Mover_Ato_Registro` (Contabilidade & Fiscal, com vigência, 23 campos)

O ato de registro de compromissos que o MDIC emite ao fabricante ou ao importador de veículos novos (Decreto 12.435, art. 2º). Sem ele, a empresa não cumpre a condição do art. 1º para comercializar veículo produzido no País nem para importar veículo dos códigos do Anexo I; a importação sem o ato paga a multa de 20% do art. 7º. Substitui, desde 01/06/2025, os atos do art. 2º do Decreto 9.557 (Decreto 12.435, art. 14).

| Campo | Tipo | Descrição |
|------------------------|--------------------------------------|--------------------------------------|
| `ID_Mover_Ato_Registro` | identificador | Chave. |
| `ID_Mover_Ato_Registro_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Mover_Ato_Registro_Versao). Fase 0, seção 2. |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | A empresa titular do ato (CNPJ da matriz, como no requerimento). |
| `Numero_Ato` | código (até 40) | O número do ato publicado pelo MDIC. A nota e o Duimp do veículo podem citá-lo. |
| `Data_Ato` | data | A data de emissão do ato, assinado pelo Secretário de Desenvolvimento Industrial, Inovação, Comércio e Serviços (art. 2º, § 1º, II). |
| `Tipo_Requerente` | enumeração {fabricante, importador, fabricante_e_importador} | Quem o ato alcança. O importador sem vínculo direto com o fabricante fica dispensado do ato (Lei 14.902, art. 4º) e paga a multa do art. 7º do Decreto na importação (C269). |
| `Abrange_Veiculos_Leves` | booleano | O ato cobre os códigos da seção A do Anexo I (veículos leves): metas de eficiência, reciclabilidade, rotulagem e desempenho estrutural (art. 1º, I). |
| `Abrange_Veiculos_Pesados` | booleano | O ato cobre os códigos da seção B (veículos pesados): relatório de eficiência, reciclabilidade, rotulagem e desempenho estrutural (art. 1º, II). |
| `Producao_Sob_Licenca_Encomenda` | booleano | Verdadeiro quando a empresa produz sob licença ou encomenda. Se ela não tem ato, os requisitos recaem sobre o licenciante ou o encomendante (art. 1º, §§ 4º e 5º). |
| `ID_Participante_Licenciante_Encomendante` | referência (Cad_Participante), opcional | O licenciante ou encomendante a quem os requisitos recaem. Obrigatório quando `Producao_Sob_Licenca_Encomenda` é verdadeiro e a empresa não tem ato. |
| `Tem_Autorizacao_Assistencia_Rede` | booleano | A empresa está formalmente autorizada a prestar assistência técnica e a organizar rede de distribuição no País (art. 2º, § 2º, III, a). |
| `Tem_Autorizacao_Marca` | booleano | A empresa está autorizada a usar as marcas do fabricante nos veículos comercializados no País, por documento válido no Brasil (art. 2º, § 2º, III, b). |
| `Situacao_Ato` | enumeração {solicitado, vigente, cancelado, revogado} | Só `vigente` cumpre a condição do art. 1º. `revogado` é o ato do Decreto 9.557 extinto em 01/06/2025. |
| `Motivo_Cancelamento` | enumeração {a_pedido, descumprimento_reciclabilidade, descumprimento_rotulagem, outro}, opcional | O cancelamento é consequência do não cumprimento das metas de reciclabilidade ou de rotulagem (art. 4º) ou é pedido a qualquer tempo pelo titular (art. 2º, § 5º). |
| `Data_Solicitacao_Cancelamento` | data, opcional | A data em que a empresa pediu o cancelamento. |
| `Janela_Residual_Inicio` | data, opcional | Calculada: 12 meses antes de `Data_Solicitacao_Cancelamento`. O cancelamento não dispensa os requisitos, calculados nos 12 meses anteriores ao pedido ou nos últimos 12 meses de atividade (art. 2º, § 6º). |
| `Janela_Residual_Fim` | data, opcional | Calculada: a data do pedido de cancelamento (ou o último dia de atividade). |
| `ID_Documento_Solicitacao` | referência (Cad_Documento), opcional | O requerimento e os anexos: contrato social, procuração, autorizações e declaração de compromisso (art. 2º, § 2º). |
| `Numero_Ato_Rota_2030_Revogado` | código (até 40), opcional | O número do ato emitido pelo art. 2º do Decreto 9.557, quando a empresa tinha um; fica só como histórico. |
| `Fundamento_Legal` | texto, opcional | Lei 14.902, art. 2º; Decreto 12.435, arts. 1º a 7º. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Mov_Mover_Requisito_Ano` (Contabilidade & Fiscal, sem vigência, 14 campos)

Cada requisito do art. 1º do Decreto 12.435 em cada ano-calendário: a meta, o resultado informado, a situação e a sanção prevista. O ERP registra o que o MDIC e a auditoria credenciada apuram e avisa; não calcula a média ponderada da frota (D-N284).

| Campo | Tipo | Descrição |
|------------------|-----------------------------------------|-----------------------------------------|
| `ID_Mover_Requisito_Ano` | identificador | Chave. |
| `ID_Mover_Ato_Registro` | referência (Cad_Mover_Ato_Registro) | O ato a que o requisito pertence. |
| `Ano_Calendario` | número | O ano da meta. |
| `Tipo_Requisito` | enumeração {eficiencia_energetica_leves, relatorio_eficiencia_pesados, reciclabilidade, rotulagem, desempenho_estrutural, pegada_carbono, inventario_carbono} | Os requisitos do art. 1º, I e II; a pegada de carbono vale a partir de 01/01/2027 (art. 1º, § 1º); o inventário, a apresentar até 31/12/2026 (art. 2º, § 2º, V). |
| `Meta_Valor` | número, opcional | A meta numérica do ano, quando existe (por exemplo, o consumo energético máximo em MJ/km). A meta vem dos Anexos II a IV; o ERP guarda o número informado. |
| `Unidade_Meta` | texto (30), opcional | A unidade da meta: MJ/km, gCO₂e/km, razão de reciclabilidade, percentual de modelos etiquetados. |
| `Resultado_Valor` | número, opcional | O resultado atingido, informado a partir do relatório ao MDIC ou do relatório da auditoria. |
| `Situacao_Requisito` | enumeração {a_apurar, em_acompanhamento, cumprido, nao_cumprido, dispensado} | `dispensado` para os produtos do art. 3º (aplicação especial, uso bélico, pequena série, quadriciclos e triciclos). |
| `Sancao_Prevista` | enumeração {nenhuma, multa_compensatoria, cancelamento_do_ato} | Preenchida pelo Motor pela tabela do tipo: eficiência energética e desempenho estrutural geram multa compensatória (arts. 5º e 6º do Decreto; arts. 6º e 7º da Lei); reciclabilidade e rotulagem geram o cancelamento (art. 4º). |
| `Valor_Multa_Compensatoria` | número, opcional | O valor que o MDIC apurou. O ERP não recalcula as faixas por centésimo e por grama (C270); só registra e confere o aporte. |
| `ID_Mover_Aporte` | referência (Mov_Mover_Aporte), opcional | O aporte ao FNDIT que pagou a multa. |
| `Verificado_Por` | enumeração {mdic, auditoria_credenciada}, opcional | Quem verificou o atendimento: o MDIC diretamente ou entidade credenciada contratada pela empresa (art. 2º, § 4º; art. 11). |
| `ID_Documento_Verificacao` | referência (Cad_Documento), opcional | O relatório do MDIC ou da auditoria. |
| `Observacao` | texto, opcional | Anotação livre. |

#### `Mov_Mover_Importacao_Sem_Ato` (Contabilidade & Fiscal, sem vigência, 14 campos)

A importação de veículo por quem não tem ato de registro de compromissos: a multa compensatória de 20% sobre o valor aduaneiro mais os tributos da nacionalização mais a margem de 20%, recolhida como aporte ao FNDIT, e a informação ao importador autorizado da marca (Decreto 12.435, art. 7º). O comprovante é condição para nacionalizar o veículo.

| Campo | Tipo | Descrição |
|--------------------------|-------------------------------|-------------------------------------------|
| `ID_Mover_Importacao_Sem_Ato` | identificador | Chave. |
| `ID_Duimp` | referência (Mov_Duimp) | A declaração de importação do veículo. |
| `ID_Duimp_Item` | referência (Mov_Duimp_Item), opcional | O item (veículo) da declaração, quando a declaração tem mais de um. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa importadora. |
| `Valor_Aduaneiro` | número | O valor aduaneiro do veículo, em reais. |
| `Valor_Tributos_Nacionalizacao` | número | Os tributos incidentes na nacionalização (II, IPI, PIS, Cofins, IS e demais). A leitura de quais entram é minha (C271). |
| `Percentual_Margem_Comercializacao` | número | 20, do parâmetro `importacao_sem_ato_margem` (art. 7º, I e § 3º). |
| `Base_Multa` | número | Calculada: (`Valor_Aduaneiro` + `Valor_Tributos_Nacionalizacao`) × (1 + margem). Leitura minha do § 3º (C271). |
| `Percentual_Multa` | número | 20, do parâmetro `importacao_sem_ato_multa`. |
| `Valor_Multa` | número | Calculada: `Base_Multa` × `Percentual_Multa`. |
| `ID_Mover_Aporte` | referência (Mov_Mover_Aporte), opcional | O aporte ao FNDIT que pagou a multa (art. 7º, § 1º). |
| `Data_Informacao_Importador_Autorizado` | data, opcional | A data em que a empresa informou a entrada do veículo ao importador autorizado da marca. Deve ser anterior à homologação do veículo (art. 7º, II e § 4º). |
| `ID_Participante_Importador_Autorizado` | referência (Cad_Participante), opcional | O importador autorizado da marca, quando há. |
| `Situacao` | enumeração {a_pagar, paga, ato_vigente_na_data} | `ato_vigente_na_data`: havia ato vigente e a multa não se aplica. |

### 5.3 Grupo 2: Habilitação, projeto, dispêndio e crédito financeiro (Lei 14.902)

#### `Cad_Mover_Habilitacao` (Contabilidade & Fiscal, com vigência, 19 campos)

A habilitação da empresa ao regime de incentivos à pesquisa, ao desenvolvimento e à produção tecnológica do Programa Mover (Lei 14.902, arts. 12 a 14), concedida por ato do Secretário do MDIC, com comprovação anual. Especializa `Cad_Habilitacao_Regime_Especial` (tipo `mover`), como `Cad_Habilitacao_Automotiva` o faz para o regime automotivo. Com `Programa` = `rota_2030`, guarda a habilitação antiga (Decreto 9.557, art. 13), que cessou em 30/11/2023 e só mantém os direitos adquiridos.

| Campo | Tipo | Descrição |
|----------------------|---------------------------------------|---------------------------------------|
| `ID_Mover_Habilitacao` | identificador | Chave. |
| `ID_Mover_Habilitacao_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Mover_Habilitacao_Versao). Fase 0, seção 2. |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) --- identidade | A habilitação de tipo `mover` (valor novo em `tipo_regime_especial_federal`). O titular é a pessoa jurídica habilitada; o número do ato e a situação ficam lá. |
| `Programa` | enumeração {mover, rota_2030} | `rota_2030` só para a habilitação antiga, que mantém os direitos adquiridos (Decreto 9.557, art. 14, § 4º). |
| `Modalidade_Habilitacao` | enumeração {producao_automotiva, projeto_desenvolvimento_producao, servicos_pd_engenharia} | As três do art. 13: (I) produção de produtos automotivos, sistemas e soluções estratégicas; (II) projeto de desenvolvimento e produção tecnológica aprovado; (III) serviços de pesquisa, desenvolvimento, inovação ou engenharia. No Rota 2030 as modalidades eram outras (Decreto 9.557, art. 13). |
| `Segmento_Empresa` | enumeração {automoveis_comerciais_leves, caminhoes_onibus, autopecas_sistemas} | Decide o dispêndio mínimo: 0,6%, 0,3% ou 0,3% da receita bruta (art. 16, § 4º). Uma empresa com mais de um segmento tem uma habilitação por segmento (C272). |
| `ID_Filial` | referência (Cad_Filial), opcional | O estabelecimento da fábrica, planta ou linha: a habilitação do projeto é específica para cada uma (art. 13, § 4º, III). |
| `Descricao_Planta_Linha` | texto, opcional | A fábrica, a planta industrial ou a linha de produção que o projeto instala. |
| `Tipo_Projeto_Especial` | enumeração {nova_producao, relocalizacao_unidade, reciclagem_economia_circular, infraestrutura_gnl_baixo_carbono}, opcional | Os projetos do art. 13, § 4º, I: relocalização de unidade, linha ou célula; unidade de reciclagem ou economia circular; infraestrutura de postos de GNL e fontes de baixa emissão. |
| `Data_Ato_Habilitacao` | data | A data do ato do Secretário. |
| `Prorrogada` | booleano | A habilitação do projeto só pode ser prorrogada uma vez, se o cronograma foi cumprido (art. 13, § 4º, III). |
| `Data_Fim_Prorrogacao` | data, opcional | O novo fim da habilitação, quando prorrogada. |
| `ID_Dimensao_Valor_Centro_Custo_Pd` | referência (Cad_Dimensao_Contabil_Valor), opcional | O centro de custo de pesquisa e desenvolvimento que a lei exige (art. 13, § 1º, II). |
| `Marca_Propria_Tecnologia_Global` | booleano | A empresa faz no País o desenvolvimento e a gestão global de tecnologia e de marca própria de veículo ou autopeça: o limite do art. 18, § 4º sobe de 13% para 16% (art. 18, § 5º). |
| `Data_Ultima_Comprovacao_Anual` | data, opcional | A última comprovação anual do atendimento aos compromissos (art. 13, § 2º, I). |
| `Fundamento_Legal` | texto, opcional | Lei 14.902, arts. 12 a 14 e 18; Decreto 9.557, arts. 13 a 18, no Rota 2030. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

#### `Cad_Mover_Projeto` (Contabilidade & Fiscal, sem vigência, 14 campos)

O projeto com autorização prévia do MDIC que sustenta os créditos financeiros: de pesquisa e desenvolvimento (art. 16), de investimento em ativos fixos e P&D (art. 19) e de importação de equipamento ou de exportação (art. 20). Sem a autorização prévia e o cronograma, o crédito não se forma (art. 15, § 1º).

| Campo | Tipo | Descrição |
|-----------------------|--------------------------------------|--------------------------------------|
| `ID_Mover_Projeto` | identificador | Chave. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao) | A habilitação do projeto. |
| `Codigo_Projeto_Mdic` | código (até 40) | O código ou número do projeto no MDIC. |
| `Nome_Projeto` | texto | O nome do projeto. |
| `Tipo_Beneficio` | enumeração {pesquisa_desenvolvimento_art16, investimento_producao_art19, importacao_equipamento_art20, exportacao_art20} | Qual crédito o projeto sustenta. |
| `Categoria_Investimento` | enumeração {veiculos_automotores, autopecas_sistemas_estrategicos}, opcional | Decide o percentual do art. 19: 12,5% dos investimentos em veículos; 25% em autopeças ou sistemas e soluções estratégicas. |
| `Numero_Autorizacao_Previa` | código (até 40) | O número da autorização prévia do projeto (art. 15, § 1º, II; art. 19, § 1º, II, a). |
| `Data_Autorizacao_Previa` | data | A data da autorização. |
| `Data_Inicio_Execucao` | data, opcional | O início da execução. |
| `Data_Fim_Prevista` | data, opcional | O fim previsto no cronograma. |
| `Valor_Investimento_Ativo_Fixo_Previsto` | número, opcional | O investimento em ativos fixos previsto no projeto. |
| `Valor_Dispendio_Pd_Previsto` | número, opcional | O dispêndio em pesquisa e desenvolvimento previsto, inclusive engenharia automotiva. |
| `Situacao_Projeto` | enumeração {proposto, autorizado, em_execucao, concluido, cancelado} | Só `autorizado` e `em_execucao` formam crédito. |
| `ID_Documento_Projeto` | referência (Cad_Documento), opcional | O projeto e a autorização. |

#### `Mov_Mover_Projeto_Cronograma` (Contabilidade & Fiscal, sem vigência, 9 campos)

O cronograma físico-financeiro e de produção do projeto (art. 15, § 1º, III; art. 19, § 1º, II, b): o previsto e o realizado por competência. O descumprimento do cronograma é motivo de aviso e de possível suspensão ou cancelamento.

| Campo | Tipo | Descrição |
|---------------------------|---------------------------------------|----------------------------------|
| `ID_Mover_Projeto_Cronograma` | identificador | Chave. |
| `ID_Mover_Projeto` | referência (Cad_Mover_Projeto) | O projeto. |
| `Competencia` | competência | O mês da etapa. |
| `Etapa` | texto, opcional | A etapa física do cronograma. |
| `Valor_Previsto` | número | O valor físico-financeiro previsto. |
| `Valor_Realizado` | número, opcional | O valor realizado. |
| `Producao_Prevista_Unidades` | número, opcional | A produção prevista, em unidades. |
| `Producao_Realizada_Unidades` | número, opcional | A produção realizada. |
| `Situacao_Etapa` | enumeração {no_prazo, atrasada, concluida} | O Motor avisa a etapa atrasada. |

#### `Mov_Mover_Credito_Autorizacao_Ano` (Contabilidade & Fiscal, sem vigência, 9 campos)

O valor de crédito financeiro que o MDIC autoriza ao projeto em cada ano-calendário, dentro do teto global da lei (R$ 3,5 bilhões em 2024 a R$ 4,1 bilhões em 2028, art. 15, § 2º); a autorização pode alcançar anos seguintes, nos projetos plurianuais (§ 3º).

| Campo | Tipo | Descrição |
|-------------------------|----------------------------|-----------------------------------------------|
| `ID_Mover_Credito_Autorizacao_Ano` | identificador | Chave. |
| `ID_Mover_Projeto` | referência (Cad_Mover_Projeto) | O projeto. |
| `Ano_Calendario` | número | O ano da autorização. Único por projeto. |
| `Valor_Autorizado` | número | O crédito autorizado no ano. |
| `Valor_Utilizado` | número, calculado | Soma de `Mov_Mover_Credito_Apuracao.Credito_Calculado` do projeto no ano. |
| `Saldo_Autorizado` | número, calculado | `Valor_Autorizado` menos `Valor_Utilizado`. O Motor avisa quando o crédito apurado passa do saldo. |
| `Data_Autorizacao` | data, opcional | A data do ato de autorização. |
| `Numero_Ato_Autorizacao` | código (até 40), opcional | O número do ato. |
| `ID_Documento` | referência (Cad_Documento), opcional | O ato de autorização. |

#### `Mov_Mover_Dispendio` (Contabilidade & Fiscal, sem vigência, 16 campos)

Cada dispêndio de pesquisa e desenvolvimento, de engenharia ou de investimento em ativo fixo que a empresa lança no Mover: o valor, a atividade, a forma de execução, a prova e a elegibilidade. É a base do dispêndio mínimo e do crédito financeiro.

| Campo | Tipo | Descrição |
|--------------------|----------------------------------------|----------------------------------------|
| `ID_Mover_Dispendio` | identificador | Chave. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao) | A habilitação. |
| `ID_Mover_Projeto` | referência (Cad_Mover_Projeto), opcional | O projeto, quando o dispêndio é de projeto autorizado. |
| `Data_Dispendio` | data | A data do dispêndio. |
| `Competencia` | competência | O mês em que o dispêndio entra na apuração. |
| `Valor_Dispendio` | número | O valor do dispêndio, em reais. |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento que realizou o dispêndio. A lei exige que seja realizado no País. |
| `ID_Dimensao_Valor_Centro_Custo` | referência (Cad_Dimensao_Contabil_Valor), opcional | O centro de custo de pesquisa e desenvolvimento. |
| `ID_Lancamento` | referência (Mov_Lancamento), opcional | O lançamento contábil do dispêndio. |
| `ID_Tipo_Atividade` | referência (Cad_Classe_Sistema, domínio = tipo_atividade_pd_mover) | Pesquisa básica dirigida, pesquisa aplicada, desenvolvimento experimental, projeto estruturante, engenharia automotiva e ativo fixo de produção. Domínio aberto; a carga de partida usa as definições do Decreto 9.557, arts. 22 e 23 (C273). |
| `Forma_Execucao` | enumeração {direta, fornecedor_contratado, universidade_ict_empresa_especializada, aporte_programa_prioritario, aporte_fndit} | Como o dispêndio foi feito (Decreto 9.557, art. 15, § 1º, II; Lei 14.902, art. 14, § 1º). |
| `ID_Participante_Executor` | referência (Cad_Participante), opcional | O fornecedor, a universidade, a ICT ou a instituição do programa prioritário. |
| `ID_Documento_Comprovacao` | referência (Cad_Documento), opcional | Nota, contrato ou comprovante. |
| `Situacao_Elegibilidade` | enumeração {informado, submetido, aprovado, glosado} | O MDIC ou a auditoria aprova ou glosa. A glosa pode ser complementada por aporte ao FNDIT (art. 14, § 3º). |
| `Valor_Glosado` | número, opcional | A parte glosada. |
| `Motivo_Glosa` | texto, opcional | O motivo da glosa. |

#### `Mov_Mover_Dispendio_Minimo_Ano` (Contabilidade & Fiscal, sem vigência, 11 campos)

O dispêndio mínimo do ano: o percentual da receita bruta, o realizado, o resíduo que passa ao ano seguinte, o excesso dos dois anos anteriores e o complemento por aporte (Lei 14.902, art. 16, § 3º; art. 14, § 3º). Só o que passa do mínimo gera crédito financeiro (art. 16, § 4º).

| Campo | Tipo | Descrição |
|--------------------|---------------------------------------|-----------------------------------------|
| `ID_Mover_Dispendio_Minimo_Ano` | identificador | Chave. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao) | A habilitação. |
| `Ano_Calendario` | número | O ano. Único por habilitação. |
| `Receita_Bruta_Base` | número | A receita bruta total de venda de bens e serviços do ano, sem os impostos e contribuições sobre a venda. Vem de `Mov_Apuracao_Tributo_Item`. |
| `Percentual_Minimo` | número | 0,6, 0,3 ou 0,3, do parâmetro do `Segmento_Empresa`. |
| `Dispendio_Minimo_Exigido` | número, calculado | `Receita_Bruta_Base` × `Percentual_Minimo` mais o resíduo do ano anterior. |
| `Dispendio_Realizado` | número, calculado | Soma dos dispêndios aprovados do ano (`Mov_Mover_Dispendio`). |
| `Residuo_Ano_Anterior` | número, opcional | O que faltou no ano anterior e se soma ao mínimo deste (art. 16, § 3º, I). |
| `Excesso_Anos_Anteriores_Usado` | número, opcional | O excesso dos dois anos anteriores usado para cumprir o mínimo (art. 16, § 3º, II). |
| `Complemento_Aporte_Fndit` | número, opcional | O complemento do mínimo por aporte ao FNDIT (art. 14, § 3º). |
| `Situacao` | enumeração {a_apurar, cumprido, residual_transferido, descumprido} | O Motor avisa o `descumprido` e o `residual_transferido`. |

#### `Mov_Mover_Credito_Apuracao` (Contabilidade & Fiscal, sem vigência, 17 campos)

A apuração mensal do crédito financeiro do Mover, por habilitação e por tipo de crédito: a base de dispêndios, o saldo não utilizado, o limite sobre a receita bruta do segundo mês anterior, o percentual e o crédito calculado. O crédito é crédito de CSLL (art. 17) e nasce em `Mov_Credito_Fiscal` com origem `credito_financeiro_mover`.

| Campo | Tipo | Descrição |
|-----------------------|--------------------------------------|--------------------------------------|
| `ID_Mover_Credito_Apuracao` | identificador | Chave. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao) | A habilitação. |
| `ID_Mover_Projeto` | referência (Cad_Mover_Projeto), opcional | O projeto autorizado, quando o crédito é de projeto. |
| `Competencia` | competência | O mês de apuração. |
| `Tipo_Credito` | enumeração {pd_art16, investimento_art19, importacao_equipamento_art20_i, exportacao_art20_ii} | O crédito apurado. Os indicadores do art. 18 acrescem o `pd_art16` e ficam em `Mov_Mover_Credito_Indicador`. |
| `Base_Dispendios_Elegiveis` | número | Os dispêndios aprovados do mês acima do mínimo (art. 16, § 4º) ou o investimento do art. 19. |
| `Saldo_Dispendio_Nao_Utilizado_Anterior` | número | O dispêndio que ficou sem uso por causa do limite e pode ser usado nos meses seguintes (art. 16, § 1º). |
| `Receita_Bruta_Segundo_Mes_Anterior` | número | A receita bruta total de venda de bens e serviços do segundo mês-calendário anterior, sem impostos (art. 16, II). No limite do art. 18, § 4º, é só a receita dos produtos do inciso III. |
| `Percentual_Credito` | número | 50% sobre o dispêndio (art. 16, I) mais os pontos dos indicadores; 12,5% ou 25% no art. 19. |
| `Limite_Percentual_Receita` | número | 5%, ou 7%, 13% ou 16% com os indicadores (arts. 16, II, e 18, §§ 2º, 4º e 5º). |
| `Limite_Valor` | número, calculado | `Receita_Bruta_Segundo_Mes_Anterior` × `Limite_Percentual_Receita`. |
| `Credito_Calculado` | número, calculado | O menor entre `Percentual_Credito` × (`Base_Dispendios_Elegiveis` + `Saldo_Dispendio_Nao_Utilizado_Anterior`) e `Limite_Valor`. A leitura da soma de indicadores é minha (C274). |
| `Limitado_Por` | enumeração {dispendio, limite_receita, autorizacao_anual, nenhum} | O que travou o crédito do mês. O `autorizacao_anual` vem do saldo de `Mov_Mover_Credito_Autorizacao_Ano`. |
| `Saldo_Dispendio_Nao_Utilizado_Final` | número, calculado | O dispêndio que sobra por causa do limite e passa ao mês seguinte. |
| `Ajuste_Periodo_Cumulativo` | número, opcional | O ajuste do cálculo em períodos cumulativos, abatidos os créditos já pedidos para ressarcimento ou compensação (art. 16, § 2º). |
| `ID_Credito_Fiscal` | referência (Mov_Credito_Fiscal), opcional | O crédito financeiro gerado. Origem `credito_financeiro_mover`. |
| `Situacao_Apuracao` | enumeração {calculada, conferida, autorizada_mdic, cancelada} | `autorizada_mdic` quando o MDIC reconheceu o valor. |

#### `Mov_Mover_Credito_Indicador` (Contabilidade & Fiscal, sem vigência, 7 campos)

Os pontos percentuais que cada indicador do art. 18 acrescenta ao crédito de pesquisa e desenvolvimento: atividade fabril e de engenharia no País, diversificação de mercados, produção de tecnologias de propulsão avançada, veículos e sistemas eletrônicos embarcados, volume de investimentos. O ERP guarda os pontos que o ato do MDIC fixa e confere os tetos da lei.

| Campo | Tipo | Descrição |
|------------------|-----------------------------------------|-----------------------------------------|
| `ID_Mover_Credito_Indicador` | identificador | Chave. |
| `ID_Mover_Credito_Apuracao` | referência (Mov_Mover_Credito_Apuracao) | A apuração acrescida. |
| `Indicador` | enumeração {atividade_fabril_engenharia, diversificacao_mercados, propulsao_avancada, veiculo_propulsao_avancada_ou_recarga, sistemas_eletronicos_autonomos, volume_investimento} | Os indicadores do art. 18, I, II, III (a, b, c) e § 8º. |
| `Pontos_Percentuais` | número | Os pontos que o indicador soma. Tetos: 20 pontos para os dois primeiros somados (§ 1º); 250 para o inciso III (§ 3º); 20 para o volume de investimento (§ 8º). |
| `Peso_Metodologia` | número, opcional | O peso da metodologia do MDIC que pondera os pontos (§ 1º). |
| `Nivel_Mrl` | número, opcional | O nível de maturidade da manufatura (escala MRL) que pondera o inciso III (§§ 3º e 7º). |
| `ID_Documento_Metodologia` | referência (Cad_Documento), opcional | O ato ou a planilha de metodologia do MDIC. |

#### `Mov_Mover_Aporte` (Contabilidade & Fiscal, sem vigência, 13 campos)

Todo aporte ao FNDIT ou a conta de programa prioritário: o dispêndio feito sob a forma de aporte, o complemento de glosa, a contrapartida de 2% das autopeças e as multas pagas por aporte. Gera título a pagar em `Mov_Titulo`.

| Campo | Tipo | Descrição |
|------------------|-----------------------------------------|-----------------------------------------|
| `ID_Mover_Aporte` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa que paga. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao), opcional | A habilitação do Mover, quando o aporte é dela. |
| `ID_Habilitacao_Autopecas` | referência (Cad_Habilitacao_Regime_Especial), opcional | A habilitação do regime de autopeças, quando é o caso. |
| `ID_Autopecas_Contrapartida` | referência (Mov_Autopecas_Contrapartida), opcional | A contrapartida de 2% que o aporte paga. |
| `Origem_Aporte` | enumeração {dispendio_pd_fndit, complemento_glosa, autopecas_contrapartida, multa_importacao_sem_ato, multa_eficiencia_energetica, multa_desempenho_estrutural, multa_autopecas} | Lei 14.902, arts. 14, §§ 1º e 3º, 27 e 28; Decreto 12.435, arts. 5º a 7º. |
| `Destino` | enumeração {fndit, conta_programa_prioritario} | Se o FNDIT não funciona, o aporte vai a conta específica da instituição coordenadora (Lei 14.902, art. 29, § 6º). |
| `Competencia_Referencia` | competência, opcional | O mês a que o aporte se refere (por exemplo, o do desembaraço, nas autopeças). |
| `Data_Aporte` | data, opcional | A data do pagamento. |
| `Valor_Aporte` | número | O valor aportado. |
| `ID_Titulo` | referência (Mov_Titulo), opcional | O título a pagar do aporte (valor novo `aporte_mover` em `Origem_Tipo`). |
| `ID_Documento_Comprovante` | referência (Cad_Documento), opcional | O comprovante do aporte. |
| `Situacao_Aporte` | enumeração {previsto, realizado, comprovado, glosado} | `comprovado` quando o MDIC ou a auditoria aceitou. |

#### `Mov_Mover_Habilitacao_Ocorrencia` (Contabilidade & Fiscal, sem vigência, 12 campos)

A prorrogação, a suspensão, o cancelamento e o restabelecimento da habilitação, com a consequência de cada um: o cancelamento retroage ao início do ano-calendário do fato e obriga a recolher os créditos ressarcidos ou compensados, ou a estorná-los, até o último dia útil do mês seguinte (Lei 14.902, arts. 23 a 25).

| Campo | Tipo | Descrição |
|---------------------|----------------------------------------|----------------------------------------|
| `ID_Mover_Habilitacao_Ocorrencia` | identificador | Chave. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao) | A habilitação. O cancelamento de uma não afeta as outras da mesma empresa (art. 24, § 1º). |
| `Tipo_Ocorrencia` | enumeração {prorrogacao, suspensao, cancelamento, restabelecimento} | O que aconteceu. |
| `Motivo_Legal` | enumeração {descumprimento_requisitos_art14, nao_realizacao_projeto, condicao_art13_1_iii, obrigacao_acessoria_3_meses, outro}, opcional | Os motivos dos arts. 24 e 25. |
| `Data_Ocorrencia` | data | A data do ato. |
| `Retroage_Desde` | data, opcional | O início do ano-calendário em que ocorreu o fato que causou o cancelamento (art. 24, § 2º). |
| `Valor_A_Recolher` | número, opcional | O valor dos créditos ressarcidos ou compensados que se recolhe, ou dos créditos formados que se estornam (art. 24, II). Cálculo do ERP: soma de `Mov_Mover_Credito_Apuracao.Credito_Calculado` desde `Retroage_Desde`. |
| `Prazo_Recolhimento` | data, opcional | O último dia útil do mês seguinte ao cancelamento. |
| `Tratamento_Credito` | enumeração {nao_se_aplica, recolher, estornar} | Recolher o que já foi ressarcido ou compensado; estornar o que ainda é saldo. |
| `ID_Titulo` | referência (Mov_Titulo), opcional | O título do recolhimento (valor novo `recolhimento_mover` em `Origem_Tipo`). |
| `ID_Documento_Ato` | referência (Cad_Documento), opcional | O ato do MDIC. |
| `Situacao_Recolhimento` | enumeração {nao_se_aplica, a_recolher, recolhido, estornado} | O Motor avisa o prazo. |

### 5.4 Grupo 3: Regime de autopeças não produzidas

#### `Mov_Autopecas_Importacao_Item` (Contabilidade & Fiscal, sem vigência, 14 campos)

O item importado no regime de autopeças não produzidas (isenção do Imposto de Importação das partes, peças, componentes, conjuntos, subconjuntos e pneumáticos sem produção nacional equivalente: Lei 14.902, art. 26; Decreto 9.557, art. 34). Liga o item do Duimp à habilitação, à contrapartida de 2% e ao prazo de três anos para aplicar o bem na industrialização.

| Campo | Tipo | Descrição |
|--------------------------|----------------------------------|-----------------------------------------|
| `ID_Autopecas_Importacao_Item` | identificador | Chave. |
| `ID_Duimp_Item` | referência (Mov_Duimp_Item) | O item da declaração de importação. |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) | A habilitação de tipo `autopecas_nao_produzidas` (valor novo em `tipo_regime_especial_federal`). |
| `Modalidade_Importacao` | enumeração {direta, por_encomenda, por_conta_e_ordem} | A importação pode ser direta, por encomenda ou por conta e ordem, com o mesmo tratamento tributário (Lei 14.902, art. 26, § 6º). |
| `ID_Participante_Encomendante_Adquirente` | referência (Cad_Participante), opcional | Na encomenda e na conta e ordem, a empresa habilitada que encomenda ou adquire, sobre quem recai a contrapartida (art. 26, § 7º). |
| `Valor_Aduaneiro` | número | O valor aduaneiro do item, base da contrapartida de 2%. |
| `Valor_Ii_Isentado` | número | O Imposto de Importação que seria devido sem a isenção (`Mov_Duimp_Item_Tributo`). |
| `Data_Fato_Gerador_Ii` | data | A data de desembaraço (fato gerador do II). |
| `Data_Limite_Industrializacao` | data, calculada | `Data_Fato_Gerador_Ii` mais 3 anos (Decreto 9.557, art. 37). |
| `Quantidade_Importada` | número | A quantidade do item. |
| `Quantidade_Aplicada` | número, opcional | A quantidade já aplicada na industrialização de produtos automotivos. |
| `Percentual_Perda_Inevitavel` | número, opcional | A perda inevitável do processo, declarada na EFD e tolerada (Decreto 9.557, art. 37, § 2º). |
| `ID_Autopecas_Contrapartida` | referência (Mov_Autopecas_Contrapartida), opcional | A contrapartida do mês do desembaraço. |
| `Situacao_Aplicacao` | enumeração {a_aplicar, aplicada, vencida_sem_aplicacao} | `vencida_sem_aplicacao`: o II isentado passa a ser devido com juros e multa de mora desde o fato gerador (Decreto 9.557, art. 37, § 1º). |

#### `Mov_Autopecas_Contrapartida` (Contabilidade & Fiscal, sem vigência, 14 campos)

A contrapartida de 2% do valor aduaneiro em pesquisa, desenvolvimento e inovação e programas prioritários, por habilitação e mês de desembaraço, com o prazo (último dia útil do segundo mês seguinte), a multa sancionatória e a multa de mora (Lei 14.902, arts. 27 e 28; Decreto 9.557, art. 36, § 3º).

| Campo | Tipo | Descrição |
|--------------------|----------------------------------------|----------------------------------------|
| `ID_Autopecas_Contrapartida` | identificador | Chave. |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) | A habilitação. |
| `Competencia_Desembaraco` | competência | O mês dos desembaraços cobertos. Único por habilitação. |
| `Valor_Aduaneiro_Total` | número, calculado | Soma de `Mov_Autopecas_Importacao_Item.Valor_Aduaneiro` do mês. |
| `Percentual_Contrapartida` | número | 2, do parâmetro `autopecas_contrapartida`. |
| `Valor_Obrigacao` | número, calculado | `Valor_Aduaneiro_Total` × `Percentual_Contrapartida`. |
| `Data_Limite_Aporte` | data, calculada | O último dia útil do segundo mês-calendário posterior ao mês do desembaraço (Decreto 9.557, art. 36, § 3º). |
| `Valor_Aportado` | número, calculado | Soma dos `Mov_Mover_Aporte` ligados à contrapartida. |
| `Diferenca_A_Menor` | número, calculado | `Valor_Obrigacao` menos `Valor_Aportado`, quando positivo. |
| `Percentual_Multa_Sancionatoria` | número | 30, do parâmetro `autopecas_multa_sancionatoria`. O Decreto 9.557, art. 38, § 3º, diz 100%; a lei posterior fixou 30% (C275). |
| `Valor_Multa_Sancionatoria` | número, calculado | `Diferenca_A_Menor` × `Percentual_Multa_Sancionatoria`. |
| `Data_Termo_Inicio_Fiscalizacao` | data, opcional | O recebimento do termo de início de fiscalização: nos 20 dias seguintes a multa cai pela metade se o devido é pago (art. 28, § 3º). |
| `Multa_Mora_Calculada` | número, opcional | 0,33% por dia de atraso, limitada a 20%, desde o primeiro dia útil depois do prazo (art. 28, §§ 5º e 6º). |
| `Situacao` | enumeração {a_aportar, cumprida, aporte_a_menor, pago_espontaneamente, em_fiscalizacao} | O Motor avisa o prazo e o aporte a menor. |

### 5.5 Grupo 4: Obrigações acessórias e legado do Rota 2030

#### `Mov_Mover_Obrigacao_Acessoria` (Contabilidade & Fiscal, sem vigência, 13 campos)

As obrigações de prestar informação ao MDIC que a lei e o decreto criam: relatório de acompanhamento do ato, comprovação anual da habilitação e dos dispêndios, inventário e pegada de carbono, comprovação do aporte das autopeças. A obrigação descumprida por mais de três meses seguidos pode suspender a habilitação (Lei 14.902, art. 25, II; Decreto 9.557, art. 27, II).

| Campo | Tipo | Descrição |
|-------------------|----------------------------------------|----------------------------------------|
| `ID_Mover_Obrigacao_Acessoria` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa obrigada. |
| `ID_Mover_Ato_Registro` | referência (Cad_Mover_Ato_Registro), opcional | O ato de registro, nas obrigações dele. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao), opcional | A habilitação do Mover. |
| `ID_Habilitacao_Autopecas` | referência (Cad_Habilitacao_Regime_Especial), opcional | A habilitação das autopeças. |
| `Tipo_Obrigacao` | enumeração {relatorio_acompanhamento_requisitos, comprovacao_anual_habilitacao, comprovacao_dispendios_pd, comprovacao_aporte_autopecas, inventario_carbono, pegada_carbono, informacao_importador_autorizado, registro_mensal_beneficio_rota_2030} | Decreto 12.435, arts. 2º, §§ 2º, V, e 3º, e 7º, II; Lei 14.902, arts. 13, § 2º, 14, § 4º, e 28; Decreto 9.557, art. 30, § 1º. |
| `Competencia_Referencia` | competência, opcional | O mês ou o ano a que a obrigação se refere. |
| `Data_Limite` | data, opcional | O prazo. O ato do MDIC fixa os prazos e modelos; sem o ato, o campo fica vazio e o Motor não avisa vencimento. |
| `Data_Entrega` | data, opcional | Quando foi entregue. |
| `Numero_Protocolo` | código (até 40), opcional | O protocolo do MDIC ou do Siscomex. |
| `ID_Documento` | referência (Cad_Documento), opcional | O relatório entregue. |
| `Situacao` | enumeração {a_entregar, entregue, em_atraso} | `em_atraso` quando passou a `Data_Limite` sem entrega. |
| `Meses_Consecutivos_Atraso` | número, calculado | Contagem para o aviso de suspensão: mais de três meses seguidos (Lei 14.902, art. 25, II). |

#### `Mov_Rota_2030_Deducao` (Contabilidade & Fiscal, sem vigência, 13 campos)

A dedução do IRPJ e da CSLL devidos da empresa habilitada ao Rota 2030: 30% dos dispêndios de pesquisa e desenvolvimento, mais até 15% sobre os estratégicos (limite de 45%), com o excedente levado aos períodos seguintes (Decreto 9.557, art. 19). A habilitação cessou em 30/11/2023; o legado fica para o excedente e os direitos adquiridos (C276).

| Campo | Tipo | Descrição |
|---------------------|----------------------------------|---------------------------------------------|
| `ID_Rota_2030_Deducao` | identificador | Chave. |
| `ID_Mover_Habilitacao` | referência (Cad_Mover_Habilitacao) | A habilitação com `Programa` = `rota_2030`. |
| `ID_Apuracao_Irpj` | referência (Mov_Apuracao_Irpj_Csll) | A apuração do IRPJ e da CSLL em que a dedução entra. |
| `ID_Imposto` | referência (Cad_Imposto, Fase 0) | IRPJ ou CSLL. |
| `Dispendio_Base_Deducao` | número | Os dispêndios do período, no País, classificáveis como despesa operacional, até o limite da base. |
| `Dispendio_Estrategico` | número, opcional | Os dispêndios estratégicos do art. 24. |
| `Deducao_Basica_Calculada` | número, calculado | Alíquota e adicional do IRPJ (ou alíquota da CSLL) × 30% × `Dispendio_Base_Deducao`. |
| `Deducao_Adicional_Calculada` | número, calculado | Alíquota × até 15% × `Dispendio_Estrategico`, limitada a 45% da base do caput. |
| `Limite_Imposto_Devido` | número, calculado | O imposto devido do período: a dedução não passa dele (art. 19, § 1º). |
| `Deducao_Utilizada` | número, calculado | O menor entre a dedução calculada mais o excedente anterior usado e o limite. |
| `Excedente_Anterior_Utilizado` | número, opcional | O excedente de períodos anteriores, usado até 30% do tributo (art. 19, § 3º). |
| `Excedente_A_Carregar` | número, calculado | O que passou do limite e segue para os períodos seguintes. |
| `ID_Apuracao_Item` | referência (Mov_Apuracao_Irpj_Csll_Item), opcional | A linha da apuração cujo `Valor_Deducoes` recebe a dedução. |



### 5.6 O que muda em entidades que já existem

**Um campo novo:**

| Entidade | Campo | Tipo | Para quê |
|--------------------------|--------------|-------------------------|------------------------------------|
| `Cad_Veiculo_Versao_Sustentavel` (documento 204) | `ID_Mover_Ato_Registro` | referência (Cad_Mover_Ato_Registro), opcional | O registro de versão sustentável exige o ato de compromissos (Decreto 12.549, art. 4º, II). O número que o 204 já guarda continua. |

**Valores, textos e carga** (sem campo novo):

| Entidade | Mudança |
|--------------------------------------------------|--------------------------------------------------|
| `Mov_Credito_Fiscal.Origem` | Um valor novo, **`credito_financeiro_mover`**: crédito de CSLL (Lei 14.902, art. 17), no mesmo ciclo de estados dos demais; compensação ou ressarcimento pelo `Mov_Perdcomp`. Sem prazo de utilização na lei. |
| `Mov_Titulo.Origem_Tipo` | Dois valores novos: **`aporte_mover`** (aportes ao FNDIT) e **`recolhimento_mover`** (recolhimento do cancelamento da habilitação). |
| `Cad_Habilitacao_Regime_Especial.Numero_Habilitacao` | **Só texto:** nos tipos `mover` e `autopecas_nao_produzidas`, o número é o do ato do MDIC (ato do Secretário; habilitação no Siscomex). |
| `Cad_Classe_Sistema` | **Só carga:** 2 valores em `tipo_regime_especial_federal`, 2 em `tipo_lista_legal` e o domínio novo `tipo_atividade_pd_mover` (6 valores). |
| `Cad_Lista_Legal_Item` | **Só carga:** 80 linhas do Anexo I do Decreto 12.435 (tipo `mover_requisitos_anexo_i`). |
| `Cad_Obrigacao_Acessoria` | **Só carga:** 4 linhas (`MDIC_MOVER`, `MDIC_AUTOPECAS`, `PERDCOMP`, `DUIMP`). |
| `Cad_Parametro_Documentacao` e `Cad_Parametro_Efeito_Obrigacao` (documento 201) | **Só carga:** 28 e 28 linhas do B8 (Anexos A e B), pela regra da Q201-3. |
| `Mov_Duimp`, `Mov_Duimp_Item_Tributo`, `Mov_Perdcomp`, `Mov_Apuracao_Irpj_Csll_Item`, `Mov_Nota_Fiscal_Saida_Item` | **Nenhum campo novo:** o B8 só lê e liga. |

### 5.7 Como o ERP calcula

**Crédito de pesquisa e desenvolvimento (art. 16).** Para cada mês, por habilitação: `Crédito = menor de [ percentual × (dispêndios elegíveis do mês + saldo não utilizado) ] e [ limite % × receita bruta do segundo mês anterior ]`. O percentual é 50%, mais os pontos dos indicadores. O limite é 5%, ou 7%, 13% ou 16% com os indicadores. O dispêndio que sobra por causa do limite passa ao mês seguinte (art. 16, § 1º). Os dispêndios elegíveis são os aprovados do ano **acima do mínimo** (0,6%, 0,3% ou 0,3% da receita bruta do ano). Depois do cálculo, o Motor confere o saldo autorizado do ano ao projeto; se o crédito passa dele, avisa e marca `Limitado_Por` = `autorizacao_anual`.

**Crédito de investimento (art. 19).** Base de investimento do projeto × 12,5% (veículos) ou 25% (autopeças e sistemas estratégicos), sujeito à autorização prévia, ao cronograma e aos indicadores fabril e de mercado; os limites do art. 15 valem. O crédito do art. 20 (II de equipamento importado; IRPJ e CSLL sobre o lucro da exportação) entra como valor informado, porque a lei não traz a fórmula.

**Uso do crédito (art. 17).** O crédito nasce em `Mov_Credito_Fiscal` com origem `credito_financeiro_mover`; a empresa compensa por `Mov_Perdcomp` ou pede ressarcimento em dinheiro; se não compensou, a Receita ressarce no 48º mês a contar do pedido. O valor entra no resultado operacional (art. 17, § 1º); o tratamento na ECF é a C277.

**Cancelamento da habilitação (art. 24).** O valor a recolher é a soma dos créditos já ressarcidos ou compensados desde o início do ano-calendário do fato; o prazo é o último dia útil do mês seguinte; o que ainda é saldo é estornado. O cancelamento de uma habilitação não afeta as outras da empresa.

**Importação sem ato (Decreto 12.435, art. 7º).** `Base = (valor aduaneiro + tributos da nacionalização) × 1,20`; `Multa = Base × 20%`. O comprovante do aporte ao FNDIT é condição para a nacionalização; a informação ao importador autorizado vem antes da homologação do veículo.

**Autopeças (Lei 14.902, arts. 27 e 28; Decreto 9.557, arts. 36 e 37).** Contrapartida do mês = soma do valor aduaneiro dos desembaraços × 2%, até o último dia útil do segundo mês seguinte. Aporte a menor: multa de 30% sobre a diferença; pagamento espontâneo até o segundo mês seguinte ao aporte a menor dispensa a multa (art. 28, § 2º); depois do termo de fiscalização, 20 dias para pagar com a multa pela metade (§ 3º). Multa de mora de 0,33% por dia, até 20%, e juros pela Selic. O bem importado deve ser aplicado em três anos do fato gerador; a perda inevitável declarada na EFD é tolerada.

### 5.8 Ligações com os outros blocos

- **B6 (documento 202).** O regime automotivo da LC 214 (crédito presumido da CBS) e o Mover são regimes diferentes, com habilitações diferentes; a mesma empresa pode ter os dois. O art. 21 da Lei 14.902 diz quais benefícios não se acumulam (os da Lei 13.755 e do Decreto-Lei 288); o ERP só avisa quando a empresa tem os dois cadastrados.
- **Documento 204.** A versão sustentável exige o ato de registro; o campo novo do 5.6 faz a ligação. Os requisitos de reciclabilidade e desempenho estrutural do 204 (`Nivel_Reciclabilidade`, `Atende_Desempenho_Estrutural`) são o cumprimento por veículo do que o ato exige da empresa.
- **Duimp.** A multa sem ato e a isenção do II ligam-se a `Mov_Duimp` e `Mov_Duimp_Item`; o II isentado vem de `Mov_Duimp_Item_Tributo`.
- **IPI (documento 207, a preparar).** As Notas Complementares 87-7 a 87-12 (reduções do Rota 2030 até 31/12/2026) entram na tabela de IPI da Q205-4, não aqui.

### 5.9 Documentação dos parâmetros (regra do documento 201)

As 34 linhas de `Cad_Mover_Parametro` têm 28 códigos; cada código tem documentação (Anexo A) e efeito por obrigação (Anexo B), como a Q201-3 manda. As obrigações são cinco: `MDIC_MOVER`, `MDIC_AUTOPECAS`, `PERDCOMP` e `DUIMP` (novas no catálogo) e `ECF` (existente). O MDIC não tem leiaute oficial nem arquivo de entrega que o ERP gere; o "local do efeito" é a entidade do ERP que calcula e a comprovação que a empresa faz ao MDIC. **Nenhum parâmetro por empresa** é novo: não há escolha da empresa que a lei deixe em aberto (as leituras minhas estão nas C269 a C277).

## 6. Regras de texto: o que o Motor avisa

| N | Aviso | Quando |
|------|----------------------------------------------|------------------------------------------------|
| 1 | Veículo do Anexo I vendido ou importado sem ato de registro vigente | A nota de saída ou o Duimp tem NCM da lista e o ato não está `vigente` na data |
| 2 | Importação sem ato sem comprovante da multa | O Duimp aproxima-se da nacionalização e `Mov_Mover_Importacao_Sem_Ato.Situacao` é `a_pagar` |
| 3 | Importador autorizado sem informação | Falta `Data_Informacao_Importador_Autorizado` antes da homologação |
| 4 | Requisito de reciclabilidade ou rotulagem não cumprido | O ato fica sujeito a cancelamento (art. 4º) |
| 5 | Meta de eficiência ou de desempenho não cumprida, multa sem aporte | `Sancao_Prevista` é `multa_compensatoria` e não há `ID_Mover_Aporte` |
| 6 | Inventário e pegada de carbono | Inventário vence em 31/12/2026; a pegada vale desde 01/01/2027 |
| 7 | Habilitação sem pré-requisito | Falta centro de custo de P&D, lucro real ou regularidade federal |
| 8 | Dispêndio sem prova ou glosado | `Situacao_Elegibilidade` em `informado` sem documento ou `glosado`; o complemento por aporte é possível |
| 9 | Dispêndio mínimo do ano | `Situacao` do mínimo em `descumprido` ou `residual_transferido` |
| 10 | Crédito do mês limitado | `Limitado_Por` é `limite_receita` ou `autorizacao_anual` |
| 11 | Pontos de indicador acima do teto | 20, 250 ou 20 pontos |
| 12 | Etapa do projeto atrasada | `Situacao_Etapa` = `atrasada` |
| 13 | Obrigação acessória atrasada | Atraso por mais de três meses seguidos: risco de suspensão |
| 14 | Habilitação suspensa ou cancelada | Suspensa: uso do crédito pede confirmação; cancelada: recolher ou estornar até o último dia útil do mês seguinte |
| 15 | Fim da vigência dos incentivos | Cinco anos (art. 31); a habilitação cessa (art. 13, § 6º) |
| 16 | Ressarcimento do 48º mês | Aviso da data do ressarcimento no pedido |
| 17 | Autopeça: contrapartida a vencer, vencida ou a menor | Pelo prazo e pela diferença |
| 18 | Autopeça: três anos sem aplicação | Aviso 90 dias antes e no vencimento |
| 19 | Autopeça fora da lista | O NCM do item não está em `autopecas_nao_produzidas` |
| 20 | Rota 2030: excedente de dedução a carregar | `Excedente_A_Carregar` maior que zero |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|--------|-----------------------------------------------------|---------------------------------------|
| Q206-1 | Aprova o **grupo 1** (ato de registro, requisitos por ano e importação sem ato: 3 entidades) como no 5.2? | Sim |
| Q206-2 | Aprova o **grupo 2** (habilitação, projeto, cronograma, autorização anual, dispêndio, mínimo, crédito, indicador, aporte e ocorrência: 10 entidades) e as regras do 5.7? | Sim |
| Q206-3 | Aprova o **grupo 3** (item importado e contrapartida das autopeças: 2 entidades; a lista de autopeças entra na lista legal)? | Sim |
| Q206-4 | Aprova o **grupo 4** (`Mov_Mover_Obrigacao_Acessoria` e o legado `Mov_Rota_2030_Deducao`) e as 4 obrigações novas no catálogo (`MDIC_MOVER`, `MDIC_AUTOPECAS`, `PERDCOMP`, `DUIMP`)? | Sim |
| Q206-5 | Mantém o legado do **Rota 2030** (habilitação `rota_2030` e dedução do IRPJ e da CSLL com excedente), mesmo com a habilitação extinta em 2023? | Sim: o excedente pode ainda estar em uso (C276) |
| Q206-6 | O ERP só **registra** a multa compensatória de eficiência energética e de desempenho estrutural (valor do MDIC), sem recalcular as faixas por centésimo e por grama? | Sim: D-N284 e C270 |
| Q206-7 | Usa **30%** na multa das autopeças (lei) e não 100% (Decreto 9.557)? | Sim: a lei é posterior (C275) |
| Q206-8 | Aceita a **leitura provisória** do crédito: o 50% soma os pontos dos indicadores, o limite de receita substitui o de 5% e o dispêndio mínimo sai dos primeiros dispêndios do ano? | Sim, provisória até a C274 |
| Q206-9 | Aceita a **base da multa de importação sem ato**: (valor aduaneiro + tributos) × 1,20 × 20%? | Sim, provisória até a C271 |
| Q206-10 | Envia a **lista vigente de autopeças não produzidas** (ato da Camex, por NCM)? Sem ela, o tipo de lista fica criado e sem carga. | Enviar |
| Q206-11 | **Não modela** a aba Pontuação do modelo (14 perguntas, 25 pontos, fórmulas quebradas) até saber a que processo serve? Se você souber, diga. | Sim: não modelar |
| Q206-12 | Aprova o campo novo `ID_Mover_Ato_Registro` em `Cad_Veiculo_Versao_Sustentavel` (documento 204) e os 3 valores novos de enumeração do 5.6? | Sim |

## 8. O que acontece se você aprovar

- **Tudo (Q206-1 a Q206-12):** 18 entidades novas, 247 campos (246 nas entidades novas e 1 no 204), 58 campos de referência, 1 domínio novo. Sobre a revisão 38, só o 206: 1.183 entidades e 13.451 campos. **Com 202, 204, 205 e 206:** 1.197 entidades, **13.715 campos**, 3.544 campos de referência e 358 domínios. São somas minhas, a conferir no "consolidar". Nada é aplicado antes.
- **Carga:** 34 linhas de parâmetros, 80 do Anexo I, 10 valores de domínio, 4 obrigações, 28 documentações e 28 efeitos (pasta `Carga206`).
- **Ao contador:** nove perguntas novas, C269 a C277 (documento 188, Parte 14).
- **Se a Q206-4 vier "não" para o legado:** saem `Mov_Rota_2030_Deducao` (13 campos) e o valor `rota_2030` de `Programa`; o resto não muda.

## 9. Limites

- **Não li:** as portarias do Mover (o ato do MDIC do art. 14 sobre dispêndios mínimos e comprovação, o ato dos indicadores e da metodologia do art. 18, o ato do art. 13, § 7º), as 17 portarias do Rota 2030 listadas na página do MDIC, os Anexos II a IV do Decreto 12.435 (metas) e os Anexos VI, IX, X e XI do Decreto 9.557 por inteiro, a Lei 13.755/2018 e o art. 35 da Lei 14.902 (que trata do fim das habilitações).
- **Os valores das metas** (consumo, CO₂, reciclabilidade, desempenho estrutural) não entram no desenho: o campo `Meta_Valor` guarda o número que o MDIC informar.
- **As leituras minhas** estão nas C269 a C277: a base da multa de importação, o acúmulo dos indicadores, o desconto do mínimo, a compensação dos tributos e o tratamento contábil do crédito.
- **O formulário** que você enviou é de 2018 e não vale para o ato atual (art. 2º do Decreto 12.435 pede outros documentos); o ERP guarda o pacote de documentos, não o formulário.
- **O dicionário** não tem entidade de **FNDIT** nem de programa prioritário: o aporte é registrado, mas a conta do fundo está fora do ERP.

## Anexo A. Documentação dos parâmetros do B8 (34 linhas, 28 códigos)

| Parâmetro | Segmento ou ano | Valor | O que é | Fundamento |
|--------------------|--------------|-----------|------------------------------|-------------------------|
| `credito_pd_percentual` | --- | 50 % | Crédito financeiro sobre os dispêndios de pesquisa e desenvolvimento. | Lei 14.902, art. 16, I |
| `credito_pd_limite_receita` | --- | 5 % | Limite do crédito sobre a receita bruta do segundo mês anterior. | Lei 14.902, art. 16, II |
| `credito_ind_pontos_max_fabril_mercado` | --- | 20 pontos | Teto da soma dos indicadores de atividade fabril e de diversificação de mercados. | Lei 14.902, art. 18, § 1º |
| `credito_ind_limite_receita_fabril_mercado` | --- | 7 % | Limite do crédito com os indicadores fabril e de mercado. | Lei 14.902, art. 18, § 2º |
| `credito_ind_pontos_max_tecnologia` | --- | 250 pontos | Teto dos pontos do indicador de produção de tecnologia avançada. | Lei 14.902, art. 18, § 3º |
| `credito_ind_limite_receita_tecnologia` | --- | 13 % | Limite do crédito com o indicador de tecnologia, sobre a receita dos produtos do inciso III. | Lei 14.902, art. 18, § 4º |
| `credito_ind_limite_receita_marca_propria` | --- | 16 % | Limite quando a empresa desenvolve e gere no País tecnologia e marca própria. | Lei 14.902, art. 18, § 5º |
| `credito_ind_pontos_max_investimento` | --- | 20 pontos | Teto do acréscimo pelo volume de investimentos no País. | Lei 14.902, art. 18, § 8º |
| `credito_art19_veiculos` | --- | 12,5 % | Crédito sobre os investimentos em ativos fixos e P&D para produzir veículos. | Lei 14.902, art. 19, § 1º, I, a |
| `credito_art19_autopecas` | --- | 25 % | Crédito sobre os investimentos para autopeças ou sistemas e soluções estratégicas. | Lei 14.902, art. 19, § 1º, I, b |
| `dispendio_minimo_percentual` | automoveis comerciais leves | 0,6 % | Dispêndio que não gera crédito: automóveis e comerciais leves, sobre a receita bruta. | Lei 14.902, art. 16, § 4º, I |
| `dispendio_minimo_percentual` | caminhoes onibus | 0,3 % | Dispêndio que não gera crédito: caminhões e ônibus. | Lei 14.902, art. 16, § 4º, II |
| `dispendio_minimo_percentual` | autopecas sistemas | 0,3 % | Dispêndio que não gera crédito: autopeças e sistemas automotivos. | Lei 14.902, art. 16, § 4º, III |
| `credito_teto_global_ano` | 2024 | 3.500.000.000 reais | Teto global de crédito financeiro do ano, para todo o País. | Lei 14.902, art. 15, § 2º, I |
| `credito_teto_global_ano` | 2025 | 3.800.000.000 reais | Teto global de 2025. | Lei 14.902, art. 15, § 2º, II |
| `credito_teto_global_ano` | 2026 | 3.900.000.000 reais | Teto global de 2026. | Lei 14.902, art. 15, § 2º, III |
| `credito_teto_global_ano` | 2027 | 4.000.000.000 reais | Teto global de 2027. | Lei 14.902, art. 15, § 2º, IV |
| `credito_teto_global_ano` | 2028 | 4.100.000.000 reais | Teto global de 2028. | Lei 14.902, art. 15, § 2º, V |
| `credito_ressarcimento_meses` | --- | 48 meses | Prazo para a Receita ressarcir em dinheiro o crédito não compensado, a contar do pedido. | Lei 14.902, art. 17, § 3º |
| `incentivo_vigencia_anos` | --- | 5 anos | Vigência dos incentivos dos arts. 15 a 20 da lei. | Lei 14.902, art. 31 |
| `suspensao_meses_obrigacao_acessoria` | --- | 3 meses | Meses seguidos de obrigação acessória em atraso que permitem suspender a habilitação. | Lei 14.902, art. 25, II |
| `importacao_sem_ato_multa` | --- | 20 % | Multa compensatória da importação de veículo sem ato de registro. | Decreto 12.435, art. 7º, I |
| `importacao_sem_ato_margem` | --- | 20 % | Margem de comercialização somada à base da multa. | Decreto 12.435, art. 7º, I e § 3º |
| `autopecas_contrapartida` | --- | 2 % | Contrapartida sobre o valor aduaneiro em pesquisa, desenvolvimento e inovação. | Lei 14.902, art. 27 |
| `autopecas_prazo_aporte_meses` | --- | 2 meses | Prazo do aporte: último dia útil do segundo mês depois do desembaraço. | Decreto 9.557, art. 36, § 3º; Lei 14.902, art. 28, § 2º |
| `autopecas_multa_sancionatoria` | --- | 30 % | Multa sobre a diferença entre o aporte devido e o realizado. | Lei 14.902, art. 28, § 1º |
| `autopecas_multa_reducao_fiscalizacao` | --- | 50 % | Redução da multa se o devido é pago em 20 dias do termo de fiscalização. | Lei 14.902, art. 28, § 3º |
| `autopecas_multa_mora_dia` | --- | 0,33 % | Multa de mora por dia de atraso do aporte. | Lei 14.902, art. 28, § 5º |
| `autopecas_multa_mora_limite` | --- | 20 % | Limite da multa de mora. | Lei 14.902, art. 28, § 5º |
| `autopecas_prazo_industrializacao_anos` | --- | 3 anos | Prazo para aplicar o bem importado com isenção na industrialização. | Decreto 9.557, art. 37 |
| `rota_deducao_percentual_dispendio` | --- | 30 % | Parte dos dispêndios de P&D sobre a qual se aplicam alíquota e adicional do IRPJ e alíquota da CSLL. | Decreto 9.557, art. 19 |
| `rota_deducao_adicional_estrategico` | --- | 15 % | Dedução adicional sobre os dispêndios estratégicos. | Decreto 9.557, art. 19, § 4º |
| `rota_deducao_limite_estrategico` | --- | 45 % | Limite da dedução adicional sobre os dispêndios do caput. | Decreto 9.557, art. 19, § 4º |
| `rota_deducao_limite_excedente` | --- | 30 % | Limite de uso do excedente nos períodos seguintes, sobre o valor do tributo. | Decreto 9.557, art. 19, § 3º |


## Anexo B. Os 28 efeitos por obrigação

| Parâmetro | Obrigação | Tipo | Local | O que muda |
|--------------------|--------|----------|-------------------------------|-------------------------------|
| `credito_pd_percentual` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Multiplica a base de dispêndios elegíveis do mês; é a conta do crédito `pd_art16`. |
| `credito_pd_limite_receita` | `MDIC_MOVER` | condiciona_credito | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Trava o crédito do mês; o que passa do limite fica como saldo de dispêndio. |
| `credito_ind_pontos_max_fabril_mercado` | `MDIC_MOVER` | gera_aviso | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Confere os pontos em `Mov_Mover_Credito_Indicador`; aviso se passam. |
| `credito_ind_limite_receita_fabril_mercado` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Troca o limite de 5% pelo de 7% na apuração. |
| `credito_ind_pontos_max_tecnologia` | `MDIC_MOVER` | gera_aviso | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Confere os pontos do inciso III; aviso se passam. |
| `credito_ind_limite_receita_tecnologia` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Troca o limite na apuração do inciso III. |
| `credito_ind_limite_receita_marca_propria` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Vale no lugar de 13% se `Marca_Propria_Tecnologia_Global` é verdadeiro. |
| `credito_ind_pontos_max_investimento` | `MDIC_MOVER` | gera_aviso | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Confere os pontos do indicador de volume de investimento. |
| `credito_art19_veiculos` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Multiplica o investimento do projeto com `Categoria_Investimento` = `veiculos_automotores`. |
| `credito_art19_autopecas` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Multiplica o investimento do projeto com `Categoria_Investimento` = `autopecas_sistemas_estrategicos`. |
| `dispendio_minimo_percentual` | `MDIC_MOVER` | calcula_valor | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Calcula o mínimo do ano e tira a parcela do mínimo da base do crédito. |
| `credito_teto_global_ano` | `MDIC_MOVER` | gera_aviso | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Só informativo: o ERP não controla o teto global; o saldo que vale é o da autorização do projeto. |
| `credito_ressarcimento_meses` | `PERDCOMP` | gera_aviso | pedido de utilização do crédito (`Mov_Perdcomp`) | Gera o aviso da data do ressarcimento no pedido de utilização do crédito. |
| `incentivo_vigencia_anos` | `MDIC_MOVER` | define_vigencia | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Limita a data final de apuração do crédito; depois dela a habilitação cessa (art. 13, § 6º). |
| `suspensao_meses_obrigacao_acessoria` | `MDIC_MOVER` | gera_aviso | apuração do crédito (`Mov_Mover_Credito_Apuracao`) e comprovação ao MDIC (a obrigação não tem leiaute oficial no catálogo) | Dispara o aviso de risco de suspensão em `Mov_Mover_Obrigacao_Acessoria`. |
| `importacao_sem_ato_multa` | `DUIMP` | calcula_valor | item do Duimp (`Mov_Duimp_Item`) | Multiplica a base da multa em `Mov_Mover_Importacao_Sem_Ato`. |
| `importacao_sem_ato_margem` | `DUIMP` | calcula_valor | item do Duimp (`Mov_Duimp_Item`) | Compõe a base da multa. |
| `autopecas_contrapartida` | `MDIC_AUTOPECAS` | calcula_valor | contrapartida do mês (`Mov_Autopecas_Contrapartida`) e comprovação ao MDIC | Multiplica o valor aduaneiro do mês em `Mov_Autopecas_Contrapartida`. |
| `autopecas_prazo_aporte_meses` | `MDIC_AUTOPECAS` | define_vigencia | contrapartida do mês (`Mov_Autopecas_Contrapartida`) e comprovação ao MDIC | Calcula `Data_Limite_Aporte`. |
| `autopecas_multa_sancionatoria` | `MDIC_AUTOPECAS` | calcula_valor | contrapartida do mês (`Mov_Autopecas_Contrapartida`) e comprovação ao MDIC | Multiplica a diferença a menor (C275: o Decreto 9.557 dizia 100%). |
| `autopecas_multa_reducao_fiscalizacao` | `MDIC_AUTOPECAS` | calcula_valor | contrapartida do mês (`Mov_Autopecas_Contrapartida`) e comprovação ao MDIC | Calcula a multa reduzida na janela de 20 dias. |
| `autopecas_multa_mora_dia` | `MDIC_AUTOPECAS` | calcula_valor | contrapartida do mês (`Mov_Autopecas_Contrapartida`) e comprovação ao MDIC | Multiplica os dias de atraso, até o limite. |
| `autopecas_multa_mora_limite` | `MDIC_AUTOPECAS` | condiciona_credito | contrapartida do mês (`Mov_Autopecas_Contrapartida`) e comprovação ao MDIC | Trava a multa de mora. |
| `autopecas_prazo_industrializacao_anos` | `DUIMP` | define_vigencia | item do Duimp (`Mov_Duimp_Item`) | Calcula `Data_Limite_Industrializacao`. |
| `rota_deducao_percentual_dispendio` | `ECF` | calcula_valor | dedução do IRPJ e da CSLL devidos (`Mov_Apuracao_Irpj_Csll_Item.Valor_Deducoes`) | Calcula a dedução básica do legado Rota 2030. |
| `rota_deducao_adicional_estrategico` | `ECF` | calcula_valor | dedução do IRPJ e da CSLL devidos (`Mov_Apuracao_Irpj_Csll_Item.Valor_Deducoes`) | Calcula a dedução adicional. |
| `rota_deducao_limite_estrategico` | `ECF` | condiciona_credito | dedução do IRPJ e da CSLL devidos (`Mov_Apuracao_Irpj_Csll_Item.Valor_Deducoes`) | Trava a dedução adicional. |
| `rota_deducao_limite_excedente` | `ECF` | condiciona_credito | dedução do IRPJ e da CSLL devidos (`Mov_Apuracao_Irpj_Csll_Item.Valor_Deducoes`) | Limita `Excedente_Anterior_Utilizado`. |


## Anexo C. Anexo I do Decreto 12.435 na lista legal (80 linhas)

Tipo de lista `mover_requisitos_anexo_i`, vigência desde 01/06/2025 (art. 1º), provisório. A observação é o texto do decreto ("Ex" é o ex-tarifário da Tipi).

| Seção | Código da Tipi | Observação |
|---------|--------------------|------------------------------------------------------------------------|
| A | 8702.10.00 | exceto Ex 02 |
| A | 8702.20.00 | exceto Ex 02 |
| A | 8702.30.00 | exceto Ex 02 |
| A | 8702.40.90 | exceto Ex 02 |
| A | 8702.90.00 | exceto Ex 02 |
| A | 8703.21.00 | --- |
| A | 8703.22.10 | --- |
| A | 8703.22.90 | --- |
| A | 8703.23.10 | --- |
| A | 8703.23.10 | Ex 01 |
| A | 8703.23.90 | --- |
| A | 8703.23.90 | Ex 01 |
| A | 8703.24.10 | --- |
| A | 8703.24.90 | --- |
| A | 8703.31.10 | --- |
| A | 8703.31.90 | --- |
| A | 8703.32.10 | --- |
| A | 8703.32.90 | --- |
| A | 8703.33.10 | --- |
| A | 8703.33.90 | --- |
| A | 8703.40.00 | --- |
| A | 8703.50.00 | --- |
| A | 8703.60.00 | --- |
| A | 8703.70.00 | --- |
| A | 8703.80.00 | --- |
| A | 8703.90.00 | --- |
| A | 8704.21.10 | Ex 01 |
| A | 8704.21.20 | Ex 01 |
| A | 8704.21.30 | Ex 01 |
| A | 8704.21.90 | Ex 01 |
| A | 8704.31.10 | exceto Ex 01 |
| A | 8704.31.20 | exceto Ex 01 |
| A | 8704.31.30 | exceto Ex 01 |
| A | 8704.31.90 | exceto Ex 01 |
| A | 8704.41.00 | Ex 01 |
| A | 8704.41.00 | Ex 02 |
| A | 8704.41.00 | Ex 03 |
| A | 8704.51.00 | exceto Ex 01, 02 e 03 |
| A | 8704.60.00 | Ex 01 |
| B | 8701.21.00 | --- |
| B | 8701.22.00 | --- |
| B | 8701.23.00 | --- |
| B | 8701.24.00 | --- |
| B | 8701.29.00 | --- |
| B | 8702.10.00 | Ex 02 |
| B | 8702.20.00 | Ex 02 |
| B | 8702.30.00 | Ex 02 |
| B | 8702.40.90 | Ex 02 |
| B | 8702.90.00 | Ex 02 |
| B | 8704.21.10 | exceto Ex 01 |
| B | 8704.21.20 | exceto Ex 01 |
| B | 8704.21.30 | exceto Ex 01 |
| B | 8704.21.90 | exceto Ex 01 |
| B | 8704.22.10 | --- |
| B | 8704.22.20 | --- |
| B | 8704.22.30 | --- |
| B | 8704.22.90 | --- |
| B | 8704.23.10 | --- |
| B | 8704.23.20 | --- |
| B | 8704.23.30 | --- |
| B | 8704.23.90 | exceto Ex 01 |
| B | 8704.31.10 | Ex 01 |
| B | 8704.31.20 | Ex 01 |
| B | 8704.31.30 | Ex 01 |
| B | 8704.31.90 | Ex 01 |
| B | 8704.32.10 | --- |
| B | 8704.32.20 | --- |
| B | 8704.32.30 | --- |
| B | 8704.32.90 | --- |
| B | 8704.41.00 | exceto Ex 01, 02 e 03 |
| B | 8704.42.00 | --- |
| B | 8704.43.00 | exceto Ex 01 |
| B | 8704.51.00 | Ex 01 |
| B | 8704.51.00 | Ex 02 |
| B | 8704.51.00 | Ex 03 |
| B | 8704.52.00 | --- |
| B | 8704.60.00 | exceto Ex 01 |
| B | 8704.90.00 | --- |
| B | 8706.00.10 | exceto chassis com motor dos veículos do Ex 01 de 8702.10.00, 8702.20.00, 8702.30.00, 8702.40.90 e 8702.90.00 |
| B | 8706.00.90 | Ex 01 |


## Anexo D. Arquivos de carga (pasta `Carga206`)

| Arquivo | Linhas |
|-----------------------------------------------------------------------------------|-----------------|
| `Cad_Mover_Parametro.csv` | 34 |
| `Cad_Lista_Legal_Item_mover_anexo_i.csv` | 80 |
| `Cad_Classe_Sistema_valores_novos.csv` | 10 |
| `Cad_Obrigacao_Acessoria_linhas_novas.csv` | 4 |
| `Cad_Parametro_Documentacao_linhas_B8.csv` | 28 |
| `Cad_Parametro_Efeito_Obrigacao_linhas_B8.csv` | 28 |

## Anexo E. Perguntas ao contador (C269 a C277, documento 188, Parte 14)

- **C269** · Lei 14.902/2024, arts. 4º e 5º, e Decreto 12.435/2025, art. 7º · Importação de veículo sem ato de registro: dispensa, multa e tratamento da multa.
- **C270** · Lei 14.902/2024, arts. 6º, 7º e 8º, e Decreto 12.435/2025, arts. 5º e 6º · Multa compensatória de eficiência energética e de desempenho estrutural.
- **C271** · Decreto 12.435/2025, art. 7º, I e § 3º · Base da multa de importação sem ato.
- **C272** · Lei 14.902/2024, art. 16, § 4º · Dispêndio mínimo da empresa com mais de um segmento.
- **C273** · Lei 14.902/2024, art. 14 e Decreto 9.557/2018, arts. 22 e 23 · O que conta como dispêndio de P&D no Mover.
- **C274** · Lei 14.902/2024, arts. 16 e 18 · Como o crédito financeiro soma os indicadores e desconta o mínimo.
- **C275** · Lei 14.902/2024, arts. 26 a 28, e Decreto 9.557/2018, arts. 34 a 38 · Regime de autopeças não produzidas: multa de 30% ou 100%, e o decreto que vale.
- **C276** · Decreto 9.557/2018, arts. 14 e 19 · Rota 2030: excedente da dedução e direitos adquiridos depois de 30/11/2023.
- **C277** · Lei 14.902/2024, arts. 15 a 17 · Crédito financeiro do Mover: tratamento contábil, tributário e de compensação.

O texto completo de cada pergunta está no documento 188, Parte 14.

