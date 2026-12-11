# MO-09 Motor de Apuração de IRPJ e CSLL, ECD e ECF: destino MO-09

*Mlegate · ERP · 07/12/2026 · versão 1*

*Volume 1 de 2 (destino acima de 300 KB vira volumes, Q289-9). Este volume traz as seções 1 a 5 e o texto inteiro dos documentos 51, 53, 54, 56, 88, 91, 93, 99, 118, 125, 126, 127. O **volume 2** traz o texto inteiro dos documentos 128, 131, 132, 134, 135, 136, 139, 180, 181, 183, 184, 185, 187, 192, 193.*

*Este é o **destino MO-09** do plano de concentração (documento 289): o **motor de apuração de IRPJ e CSLL** (motor nº 23 do documento 246) e o **motor da ECD e da ECF** (motor nº 28). Reúne, **inteiros e sem alteração**, os **27 documentos** que tratam desse assunto: **51** (LC 224/2025, Mafon e e-Processo), **53** (IN RFB 2.305, 2.306 e 2.345 e LC 235), **54** (Lei 7.689, LC 105 e Lei 15.525), **56** (Anexo da IN 2.345 e Decreto 12.808), **88** (manual da ECF, leiaute 12), **91** (plano referencial da ECF), **93** (cadeia do lucro real), **99** (cadeia do lucro presumido), **118** (fórmulas com duas versões), **125** a **128** (P130, P230, teste com ECF real, caixa e Refis), **131** e **132** (conferência com o manual e X280), **134**, **135**, **136** e **139** (demais atividades, divisão das fórmulas e comparação com as planilhas), **180**, **181**, **185** e **187** (bônus de adimplência da CSLL), **183** e **184** (ECD, leiaute 9), **192** (registro 0000 da ECF) e **193** (planilha das tabelas dinâmicas do leiaute 12).*

*Depois do resumo vêm, nesta ordem, **as origens**, uma por documento, com o **texto inteiro**, o número e a data. Quando a origem e o resumo discordarem, **vale o resumo** (seção 2), que é o desenho vigente. Os documentos 51, 53, 54, 56, 88, 91, 93, 99, 118, 125 a 128, 131, 132, 134 a 136, 139, 180, 181, 183 a 185, 187, 192 e 193 **continuam como estavam** nas pastas até você conferir este destino.*

*Os **seis documentos 131, 132, 134, 135, 136 e 139** só existiam em Word (pastas das revisões 24 e 25); entram aqui **convertidos para texto**, com o sumário que o Word gerou retirado e o resto sem alteração. Os outros 21 vêm do arquivo de texto mais recente das pastas.*

*Correção ao plano (documento 289, versão 7): **cinco documentos que eu tinha posto neste destino só pelo título não são deste assunto** e **não entram aqui**: o **84** (enquadramento da instituição na DES-IF) e o **85** (locação, DeSTDA, MEI e tabela vencida) vão para o **MO-12**; o **86** (treze perguntas do Decreto 12.955) e o **96** (DeRE mensal por conta, que é do regime específico da CBS) vão para o **MO-08**; o **87** (as 18 provisórias das revisões 12 a 14, de vários assuntos) vai para o **CT-03**. Abri o texto de cada um antes de tirar (regra da Q289-9). Com isso o destino fica com **27 documentos**, e não 32.*

# 1. O que o motor faz

É o **motor que calcula o imposto de renda e a contribuição social da empresa e entrega as duas escriturações que a Receita exige sobre o resultado**: a **ECF** (escrituração contábil fiscal, que traz o IRPJ e a CSLL) e a **ECD** (escrituração contábil digital, o livro contábil). Os documentos reunidos aqui tratam de **seis coisas**: **(1)** a **apuração do IRPJ e da CSLL** pelo lucro real, pelo lucro presumido (com a nova regra do **acréscimo da LC 224/2025** e a **redução linear dos benefícios**) e as **alíquotas da CSLL por segmento**; **(2)** a **cadeia de cálculo da ECF**, em que o ERP **interpreta as fórmulas que a Receita publica** (guardadas em cadastro, não programadas) para o lucro real (blocos M e N) e para o lucro presumido (bloco P); **(3)** o **perfil e a importação da ECF** (indicadores do registro 0020, plano referencial, registro 0000, blocos X e Y); **(4)** o **LALUR e a Parte B**; **(5)** o **bônus de adimplência da CSLL** (selos Confia e Sintonia, LC 225); **(6)** a **ECD** (leiaute 9: núcleo, moeda funcional, subcontas, plano, histórico padrão, bloco K).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 23 (apuração de IRPJ, CSLL, LALUR e presunção): **parcial, 75%** (desenho 85, regras 70, código 55); **motor** nº 28 (ECD e ECF): **parcial, 70%** (desenho 85, regras 70, código 45). Os percentuais **não foram recalculados** por esta reunião |
| **No dicionário** | **Aplicado** (revisões 4, 5, 17, 18, 19, 24, 25, 26, 28, 33, 34 e 35; seção 3.2). O que os documentos ainda tratam como proposta **já entrou**, salvo o que a seção 3.3 lista (por exemplo, o indicador de atividade rural da ECF, Q93-6) |
| **Entidades ligadas ao motor** | **58**, com **595 campos** e **162 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Perguntas em aberto para você** | **Dezesseis**, em 14 linhas (seção 4): a pergunta 8 da consulta à Receita (Q132-5), as alíquotas 7 e 8 da CSLL (Q130-1 a Q130-3 e Q130-5), dois pontos do cálculo do lucro real (Q93-3b e Q93-8), a S200 linha 90 (Q118-1), as fórmulas divergentes (Q139-1 e Q139-2), o bônus da CSLL (Q140-5b, 5d e 5e e Q180-3) e o conjunto de perguntas da consulta (Q179-1 e Q179-3) |
| **Perguntas para o contador** | No documento 188: Q93-7 (C8), Q118-2 (C9), Q122-1 (C11), Q130-4 (C12), Q140-6a a 6e com a Q185-C1 (C212) e as inconsistências do manual no registro 0000 (C223) |
| **Decisões** | D-N118 a D-N133 (LC 224 e o Decreto 12.808), D-N306 a D-N325 (manual da ECF), D-N327 a D-N333, D-N365, D-N372 a D-N375, D-N384 a D-N387, D-N398 a D-N402, D-N405, D-N432, D-N435, D-N437, D-N490 a D-N500, D-N516 a D-N519 (documento 14) |
| **O que não está pronto** | A **carga das tabelas dinâmicas da ECF é provisória** até o contador validar (D-N320 e D-N321; 4.488 linhas); as **versões de 2026 das fórmulas nunca foram executadas** (só as de 2025, no arquivo real do documento 126); a **LC 224 não tem prova** em ECF real; o **bônus da CSLL não lança** até o contador responder; as **fórmulas de 2024** das N620 18 e 19 e da N630A 18 seguem provisórias (falta a planilha do leiaute 11 de 2025); o **ato do Confia** (Q187-3) não chegou |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

## 2.1 Onde o motor se apoia

**O ERP não decide o que a Receita decide.** A **apuração** (`Mov_Apuracao_Irpj_Csll`, uma por empresa e período, com uma linha por tributo em `Mov_Apuracao_Irpj_Csll_Item`) é o cálculo do ERP; a **ECF** é a **segunda conta do mesmo número**, feita pelas fórmulas da Receita. O ERP **calcula as duas** e **avisa** quando divergem (D-N372, Q99-3: só aviso, nunca bloqueio). A provisão contábil do IRPJ e da CSLL usa **o valor da apuração**, já arredondado por linha, para a contabilidade e a ECF não divergirem (D-N374, Q126-1).

**Tudo o que tem vigência é parâmetro** (D-N752): percentuais de presunção, alíquotas da CSLL por segmento, limites da ECF (R$ 100 mil, R$ 2,26 bilhões ou 750 milhões de euros, R$ 120 mil em cartão no Y520: Q88-6, D-N323, valem desde 01/01/2026), limite trimestral da LC 224, bônus. **Nada de valor legal fica no código.**

## 2.2 A cadeia de cálculo da ECF (documentos 93, 99, 118, 125 a 128, 131, 132, 134 a 136 e 139)

1. **O motor interpreta a fórmula guardada no cadastro** (`Cad_Ecf_Tabela_Dinamica_Linha`, com `Vigencia_Inicio` e `Vigencia_Fim`), e não uma fórmula programada. Quando a Receita muda uma alíquota ou uma regra, basta uma nova carga (D-N332 e D-N333: o ERP **calcula** os blocos M300, M350 e N630 e toda a cadeia do lucro real, até N500, N600, N610, N620, N630, N650, N660 e N670; 18 abas, 3.329 linhas, 300 fórmulas).
2. **Fórmula com duas versões vira duas linhas, cada uma com a sua vigência** (D-N365, Q93-1, alternativa A): as 11 linhas do lucro real cujo texto traz «até 31/12/2025» e «a partir de 01/01/2026» passaram a 22; a P200 26 e a P400 21 do presumido também (D-N401: **4.486 para 4.488 linhas** na carga). É a **única alteração** que a carga faz no que a Receita publicou, e fica no `Motivo_Vigencia`.
3. **Cada linha calculada é arredondada a 2 casas antes de alimentar a seguinte.** Com isso as fórmulas da Receita reproduzem **108 de 108** linhas calculadas de uma ECF real de presumido de 2025 (documento 126, D-N373); sem o arredondamento, 106.
4. **Fórmula que a Receita publicou com erro: o motor acusa e o contador decide** (Q93-2): parênteses que não fecham, percentual `0,348`, linha `16.001` que não existe. **Até a resposta, o ERP avisa e não calcula a linha afetada.** As divergências herdadas do leiaute 11 (N660 5 a 9, N610 3, N660 12.01, N670 12 e M350R 267) seguem a **fórmula como publicada, com aviso** (Q139-2, recomendação; ainda aberta).
5. **O lucro presumido tem as seis abas do bloco P** (P130, P200, P230, P300, P400 e P500; 252 linhas), por decisão sua contra a minha recomendação (D-N372, Q99-1). Os valores do **P130 e do P230** vêm de **contas contábeis mapeadas às linhas** (`Cad_Ecf_Linha_Mapeamento`), somadas por período, com ajuste do contador e motivo; o mesmo mapeamento serve às «demais receitas e exclusões» do P200 e do P400 (Q99-2). **Mais de uma conta pode somar na mesma linha** (Q125-1).
6. **P130 e P230 só existem com `OPT_REFIS` = S e `IND_RED_ISEN` = S** (Q125-5, conferido no manual: documento 131) e o **X280 entra junto** (Q131-1, opção A): `Cad_Incentivo_Fiscal_Ir` e `Mov_Ecf_Incentivo_Ano`, com as 11 opções de `Tipo_Beneficio` do manual (inclui PERSE e subvenção para investimento) e valor sugerido pela apuração (um projeto por tipo; o contador reparte quando há mais de um). As conferências do X280 **só avisam**, mesmo as que são erro no PVA (Q132-2). O X280 também vale para o lucro real com `IND_LUC_EXP` = S ou `IND_RED_ISEN` = S (Q132-4).
7. **As quatro linhas de «demais atividades» do P130 (74 a 77)** = receita total do IRPJ no percentual (a do P200 2, 4, 6 e 8) **menos** as linhas incentivadas do mesmo percentual; valor **calculado** (`Origem` = `calculo`), **alterável com motivo**; derivada negativa vira zero com aviso; o ERP mostra a diferença contra o P200 10 (R$ 0,01 de arredondamento) **só para correção manual** (D-N399). A LC 224 não muda as linhas 2, 4, 6 e 8 do P200.
8. **Refis por período, com datas exatas** (D-N375, Q127-1 e Q128): `Optante_Refis` tem vigência por data; o **trimestre** é de Refis se a empresa foi optante em algum dia dele e os **meses** do Y680 saem do mesmo período. **O regime não muda no meio do ano nem na ECF daquele ano** (D-N386, Q128-5: «a opção é no começo do ano»); na exclusão do Refis o ERP **avisa e orienta a trocar a tributação no ano seguinte**. Há tensão com o manual (efeito a partir do trimestre seguinte e `FORMA_TRIB` = 3): o contador confirma.
9. **Caixa no presumido** (Q126-3): `Criterio_Reconhecimento_Receita` e a receita por baixas; **adiantamento de clientes só entra na apuração do imposto de renda e da CSLL quando é aplicado contra a nota** (D-N375, Q127-6), e a atividade vem dos itens da nota. A **atividade de presunção de cada item** vem de `Cad_Atividade_Presuncao_Mapa` (13 campos, com vigência), porque «não há uma tabela pronta» (Q102-7).
10. **Linha editável, linha calculada e linha alterada:** o contador pode alterar uma linha calculada **com motivo**; o motor guarda um valor por linha e por apuração (`Mov_Ecf_Apuracao_Linha_Valor`, com `Origem`, `Valor_Calculado_Com_Sinal`, `Eh_Alterado` e `Mes_Competencia`) e a escolha do contador no ano (`Mov_Ecf_Escolha_Contador_Ano`). **O ERP só soma os lançamentos da Parte A feitos pelo contador e não sugere adições e exclusões** (Q93-8, recomendação; aberta).

## 2.3 Perfil, plano referencial, registro 0000 e importação (documentos 88, 91, 192 e 193)

1. **O perfil anual decide quais registros dos blocos X, Y e W a empresa entrega** (`Mov_Ecf_Perfil_Indicador`). O manual do leiaute 12 tem **28 indicadores** de sim ou não no registro 0020; o domínio tinha 9 e foi completado (revisão 17). O indicador de **operação com vinculada** é **mais largo** que «parte relacionada»: vale também para país de tributação favorecida, regime fiscal privilegiado e interposta pessoa. O **X291 não existe** no leiaute 12.
2. **O plano referencial é escolhido por três dados**: o **segmento** da empresa, a **forma de tributação** e a **finalidade** (patrimonial ou de resultado). Há 22 tabelas e 18 planos; **plano não se duplica** (abas idênticas apontam para o mesmo plano) e, na troca, a vigência antiga termina **um dia antes** e a nova entra com fim 31/12/9999 (D-N327 e D-N328).
3. **O leiaute de cada versão fica em cadastro com vigência** (D-N318, Q88-12), não no programa; a **carga do leiaute 12 foi extraída do manual e da planilha da Receita** e entra **provisória até o contador validar** (D-N320). A **planilha de 24/09/2026** (documento 193) **confere com a carga**: 55 tabelas de cálculo, 4.477 linhas na planilha e 4.488 na carga, explicadas por 13 divisões de fórmula, 1 cabeçalho repetido na `ParteB_Padrao` e 1 linha duplicada na P400 20 (que a planilha traz **duas vezes, sem fórmula**).
4. **A importação guarda as linhas de todos os registros importados** (Q88-9 e Q88-10; D-N316 e D-N319: `Mov_Ecf_Importacao_Bloco`, `_Registro` e `_Registro_Campo`) e a **alteração futura é uma importação derivada** (cópia marcada e ligada à original, nunca sobrescreve; D-N322).
5. **O Y520 vem do arquivo importado do bloco Y** (D-N314): o ERP **não guarda câmbio** nele (`Mov_Ecf_Y520_Linha`). A ligação com o contas a pagar e receber está no documento 100 (módulo MD-01).
6. **Registro 0000** (documento 192, D-N519; `Mov_Ecf_Periodo`, 10 campos, mesmo padrão de `Mov_Ecd_Periodo`): situação de início do período (9 valores), situação especial (10), data do evento, patrimônio remanescente de cisão, tipo da ECF, evento da SCP (**novo em 23/07/2026**) e a marca «F» da retificadora; **11 avisos do Motor** (nenhum bloqueia). O manual tem **inconsistências** que o ERP não resolve sozinho (o 2 e o 4 contra o 6 e o 5 para a segunda ECF da incorporadora e do desenquadramento; «Transformação» contra «Mudança de Qualificação» no valor 7): vão à Receita (Q192-7, na consulta) e ao contador (C223).

## 2.4 O imposto: LC 224, redução linear, alíquotas da CSLL e JCP (documentos 51, 53, 54 e 56)

1. **Acréscimo da presunção (LC 224/2025):** o acréscimo é de **10%** e o limite é de **R$ 5 milhões por ano-calendário**, que na apuração trimestral é de **R$ 1.250.000 por trimestre**, verificado sobre a receita do trimestre, com **saldo de limite entre os trimestres do mesmo ano**; início em **01/01/2026 para o IRPJ** e **01/04/2026 para a CSLL**; aplicado **proporcionalmente às receitas de cada atividade** (`Mov_Apuracao_Presuncao_Atividade`); quem inicia ou encerra atividade usa **trimestres em atividade**, não meses (`Trimestres_Em_Atividade`); o **último trimestre faz um ajuste anual** em três cenários, com recálculo dos trimestres anteriores e, se sobrar, pedido de restituição ou compensação com Selic mais 1% (`Mov_Apuracao_Presuncao_Ajuste_Anual` e `_Ajuste_Trimestre`). Decisões D-N118 a D-N121 e D-N125 a D-N127.
2. **Redução linear de 10% dos benefícios federais** (art. 4º da LC 224; IN RFB 2.305/2025, 2.306/2026 e Decreto 12.808/2025): sete formas de benefício (`Cad_Reducao_Beneficio_Federal`), 13 exceções (`excecao_reducao_lc224`), corte nos créditos já escriturados até 31/12/2025, suspensão que é só diferimento fora da redução, e **catálogo de 34 gastos tributários** que a redução não alcança (`Cad_Gasto_Tributario_Nao_Reduzido`, D-N128). O Decreto liberou a **carga genérica** (D-N133).
3. **Alíquotas da CSLL por segmento** (Lei 7.689, art. 3º; LC 105, art. 1º, § 1º; Lei 15.525/2026): seguros e incisos II, III, V, VI, VII, IX e X da LC 105 a 15%; bancos a 20%; pagamento e incisos VIII, XI, XII e XIII a 9% até 31/03/2026, 12% depois e 15% a partir de 2028; sociedades do inciso IV da LC 105 e capitalização a 17,5% e depois 20%; demais a 9%; e **resseguradoras locais a 9% a partir de 01/01/2027** (sexto grupo, D-N129; o limite de 30% de compensação de prejuízo deixa de valer para elas: `Cad_Compensacao_Prejuizo_Parametro`). O mapeamento do **código da ECF × alíquota de 2028 em diante** tem duas leituras (manual: 3 = 20% e 4 = 15%; texto colado: 3 = 15% e 5 = 20%): **fica «a confirmar»** até a Receita responder (Q130-2).
4. **JCP:** imposto retido de **17,5%** (art. 8º da LC 224), o que fecha a pendência do rótulo «não confirmado»; **cálculo do limite do JCP** e **jurisdições de tributação favorecida** entram como D-N123 e D-N124. O IRRF do JCP não é a CSLL de 17,5% (são tributos diferentes).
5. **Comprovante do CNPJ (documento 56, D-N132):** a situação cadastral (situação, motivo, situação especial e datas) é guardada para o participante (`Cad_Participante_Situacao_Cnpj`), **fora deste motor**.

## 2.5 Bônus de adimplência da CSLL (documentos 180, 181, 185 e 187)

1. **O bônus** é o desconto de **1%** no pagamento **à vista** da CSLL até o vencimento, para quem detém o **selo Confia ou Sintonia** (o OEA não dá), só depois de **12 meses** de selo, com **+1 ponto a cada 12 meses até 3%**, **limites anuais de R$ 250 mil, R$ 500 mil e R$ 1 milhão** e a parcela não aproveitada **não passa** ao período seguinte; **não vale no Simples Nacional**. O texto da LC 225 (art. 41) e a IN RFB 2.316/2026 (arts. 12 e 13) **conferem** com o dicionário. **O primeiro bônus só pode existir a partir de abril de 2027.**
2. **O desenho que você aprovou** (D-N490 a D-N492): o bônus é **calculado por apuração** (estimativa mensal, trimestre e ajuste anual); a **guia entra pelo valor total**; **na baixa do título** o ERP registra o valor total, o desconto e o dinheiro, e o **desconto fica guardado para a ECF** (`Mov_Bonus_Adimplencia_Csll.ID_Baixa` e `Valor_Desconto_Na_Baixa`); as estimativas pagas com bônus abatem no ajuste anual **o valor total da guia** (Q181-3).
3. **Regras de aviso** (D-N500 e D-N516, só aviso, sem programar): sem bônus em estimativa mensal; o selo vale até o fim do mês do cancelamento (Sintonia) ou **por período de apuração a partir do ADE de exclusão** (Confia); readmissão no Confia antes de 2 anos da exclusão; ciência do indício de infração (o ERP só registra: `Mov_Ciencia_Indicio_Infracao`, que não está contada na seção 3.1).
4. **O ERP calcula, mas não lança o bônus** (sem lançamento contábil automático) **até o contador responder a Q140-6a a 6e** (onde o bônus entra na contabilidade e se precisa de exclusão no e-LALUR e na EFD-Contribuições). Minha leitura: **redução da despesa de CSLL**.

## 2.6 ECD (documentos 183 e 184)

1. **O núcleo da ECD já estava no dicionário** (plano de contas, lançamentos, saldos, plano referencial, estrutura das demonstrações, signatários, arquivo com recibo, hash e retificação). O manual do leiaute 9 tem 71 registros: **12 cobertos, 17 derivados, 18 parciais, 13 ausentes e 11 fora do escopo** (bloco C, que o PGE da Receita preenche, e o livro de balancetes diários, só de instituição financeira).
2. **A Mlegate entrega o diário geral (G)**, sem I012 e I015 no arquivo G; o razão auxiliar (livro Z) leva I012 e I015, derivados (Q183-2).
3. **Moeda funcional** (D-N496, Q183-3): há empresa com moeda funcional diferente do real; segundo conjunto de valores (`Mov_Saldo_Contabil_Base` e três campos em `Mov_Lancamento`). **Subcontas, ágio e RAS** (Q183-4): `Cad_Subconta_Contabil`, `Mov_Agio_Composicao`, `Mov_Item_Subconta` e `Mov_Subconta_Movimento`, com 25 naturezas em domínio.
4. **Mudança de plano de contas** (Q183-5): vale entre anos e no meio do período, e no meio do período **saem duas ECD**: a do plano antigo e a do novo, que começa na data da implantação e leva o de-para do I157 (`Cad_Plano_Contas_De_Para`, `Mov_Ecd_Periodo.Indicador_Mudanca_Plano_Contas`). **Histórico padrão** com vigência e **relacionamento com o participante** (0180) com vigência.
5. **Bloco K, ECD consolidada** (Q183-8): o grupo pode fazer escrituração consolidada; seis entidades `Mov_Ecd_Consolidacao_*` e `Cad_Conta_Consolidada_Mapa`; **a escrituração descentralizada continua desligada** (`Indicador_Escrituracao_Descentralizada` falso). **As três opções** `ecd_moeda_funcional`, `ecd_subcontas_ras` e `ecd_consolidada` são **habilitações por empresa**; você não tem a lista de empresas, basta deixar a opção pronta.
6. **Os 12 avisos do Motor da seção 5 do documento 183 e os da seção 9 do 184 estão registrados e não programados** (Q183-10).

## 2.7 Regras que valem para o motor inteiro

- **Só avisa, nunca bloqueia:** a conferência entre a apuração do ERP e a ECF (Q99-3), o X280 (Q132-2), o bônus (D-N500) e o registro 0000 (D-N519).
- **O contador altera com motivo; o ERP nunca apaga.** A alteração de linha calculada, de plano referencial ou de cadastro cria **nova versão** (Fase 0, seção 2).
- **Leiaute, tabelas e fórmulas têm vigência** e ficam no cadastro; o motor lê o valor vigente na data de referência do fato (regra do parâmetro com vigência, Fase 0). **O leiaute 13 deve mudar fórmulas**, e por isso elas não ficam no código.
- **O CNPJ sempre aceita letras** (D-N751), também nos arquivos da ECF e da ECD.

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades que **só existem para este motor** (as da ECF, da ECD, do LALUR, da apuração do IRPJ e da CSLL, da presunção, da redução dos benefícios e do bônus). **Não contei** as que o motor só lê (`Cad_Empresa`, `Cad_Conta_Contabil`, `Mov_Lancamento`, `Mov_Titulo_Baixa`, `Cad_Obrigacao_Leiaute_*`, `Cad_Classe_Sistema`, `Cad_Empresa_Perfil_Fiscal` e outras) nem as `Mov_Ecf_Reducao_Z*`, que são do equipamento emissor de cupom fiscal e **não** da escrituração. Dicionário completo na revisão 73: **1.326 entidades e 15.692 campos**.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| ECF: perfil, período, cálculo e importação (`Mov_Ecf_*`, 10) | 10 | 112 | 37 |
| ECF: cadastros (tabelas dinâmicas, linhas, mapeamento, parâmetros, parte B e incentivos) | 6 | 65 | 12 |
| Plano referencial | 3 | 29 | 6 |
| LALUR e Parte B | 4 | 30 | 8 |
| Apuração do IRPJ e da CSLL e lucro presumido | 10 | 112 | 29 |
| Compensação de prejuízo e redução linear dos benefícios (LC 224) | 3 | 44 | 7 |
| Bônus de adimplência da CSLL e selo | 3 | 47 | 9 |
| ECD: período, consolidação (bloco K) e complementos (`Mov_Ecd_*`, 8) | 8 | 60 | 23 |
| ECD: moeda funcional, subcontas, ágio, demonstrativos e de-para | 11 | 96 | 31 |
| **Total** | **58** | **595** | **162** |

**Entidades por grupo.** ECF (perfil, período, cálculo e importação): `Mov_Ecf_Periodo`, `Mov_Ecf_Perfil_Indicador`, `Mov_Ecf_Apuracao_Linha_Valor`, `Mov_Ecf_Escolha_Contador_Ano`, `Mov_Ecf_Importacao_Bloco`, `Mov_Ecf_Importacao_Registro`, `Mov_Ecf_Importacao_Registro_Campo`, `Mov_Ecf_Operacao_Exterior`, `Mov_Ecf_Y520_Linha`, `Mov_Ecf_Incentivo_Ano`. ECF (cadastros): `Cad_Ecf_Parametro`, `Cad_Ecf_Tabela_Dinamica`, `Cad_Ecf_Tabela_Dinamica_Linha`, `Cad_Ecf_Linha_Mapeamento`, `Cad_Ecf_Parte_B_Relacionamento`, `Cad_Incentivo_Fiscal_Ir`. Plano referencial: `Cad_Plano_Referencial`, `Cad_Plano_Referencial_Conta`, `Cad_Conta_Contabil_Referencial`. LALUR: `Cad_Lalur_Conta_Parte_B`, `Mov_Lalur_Lancamento_Parte_A`, `Mov_Lalur_Parte_B_Movimento`, `Mov_Lalur_Parte_B_Saldo`. Apuração: `Mov_Apuracao_Irpj_Csll`, `Mov_Apuracao_Irpj_Csll_Item`, `Mov_Apuracao_Presuncao_Atividade`, `Mov_Apuracao_Presuncao_Limite`, `Mov_Apuracao_Presuncao_Ajuste_Anual`, `Mov_Apuracao_Presuncao_Ajuste_Trimestre`, `Cad_Percentual_Presuncao`, `Cad_Atividade_Presuncao_Mapa`, `Cad_Presuncao_Acrescimo`, `Cad_Presuncao_Acrescimo_Periodo`. LC 224: `Cad_Compensacao_Prejuizo_Parametro`, `Cad_Reducao_Beneficio_Federal`, `Cad_Gasto_Tributario_Nao_Reduzido`. Bônus: `Cad_Parametro_Bonus_Adimplencia`, `Mov_Bonus_Adimplencia_Csll`, `Mov_Selo_Conformidade`. ECD (período e bloco K): `Mov_Ecd_Periodo`, `Mov_Ecd_Documento_Complementar`, `Mov_Ecd_Consolidacao_Empresa`, `_Evento`, `_Evento_Participante`, `_Eliminacao`, `_Saldo` e `_Saldo_Parte`. ECD (demais): `Mov_Saldo_Contabil_Base`, `Cad_Subconta_Contabil`, `Mov_Item_Subconta`, `Mov_Subconta_Movimento`, `Mov_Agio`, `Mov_Agio_Composicao`, `Cad_Conta_Consolidada_Mapa`, `Cad_Plano_Contas_De_Para`, `Cad_Estrutura_Demonstrativo`, `Cad_Estrutura_Demonstrativo_Linha` e `Cad_Estrutura_Demonstrativo_Linha_Conta`.

**Campos que este motor acrescenta a entidades de outros módulos** (não contados acima): `Cad_Empresa_Perfil_Fiscal.Optante_Refis`, `.Criterio_Reconhecimento_Receita`, o segmento e a forma de tributação (Q91-3); `Mov_Nota_Fiscal_Saida_Item.ID_Atividade_Presuncao`; `Mov_Apuracao_Irpj_Csll.Base_Estimativa` e `.Criterio_Reconhecimento_Aplicado`; `Cad_Conta_Contabil_Referencial.ID_Valor_Centro_Custo`; `Mov_Lancamento` (três campos da moeda funcional); `Mov_Titulo_Baixa.Valor_Desconto` (texto do bônus).

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| LC 224: acréscimo da presunção, JCP, jurisdições (51) | 4 (relatório 52) | D-N118 a D-N124 |
| Limite trimestral, ajuste anual, data de corte, catálogo dos gastos tributários, resseguradora local, CNPJ e Decreto 12.808 (53, 54, 56) | 5 (relatório 58) | D-N125 a D-N133 |
| Manual da ECF, perfil de operações, carga do leiaute 12 (88) | 17 (relatório 89) | D-N306 a D-N325 |
| Plano referencial por segmento (91) | 18 e 19 (relatórios 92 e 95) | D-N327 a D-N331 e as Q91-3 a Q91-6 e Q91-10 |
| Cadeia do lucro real, fórmulas com duas versões (93, 118) | 24 (relatório 122) | D-N365 |
| Lucro presumido, P130, P230, caixa, Refis e X280 (99, 125 a 128, 131, 132) | 25 (relatório 133) | D-N372, D-N374, D-N375, D-N385 a D-N387 |
| Demais atividades, divisão da P200 26 e da P400 21, validação das fórmulas, comparação com a planilha do leiaute 11 (134, 135, 136, 139) | 26 (relatório 145); só carga e texto | D-N398 a D-N402 e D-N405 |
| Atividade de presunção de cada item (127, 152) | 28 (relatório 154) | D-N432, D-N435 e D-N437 |
| Bônus da CSLL na baixa do título (180, 181) | 33 (relatório 182) | D-N491 e D-N492 |
| ECD: núcleo, moeda funcional, subcontas, plano, bloco K (183, 184) | 34 (relatório 186) | D-N495, D-N496 e D-N498 |
| Regras do bônus (IN 2.316 e LC 225), registro 0000 da ECF (185, 187, 192); planilha de 24/09/2026 (193, sem mudança no dicionário) | 35 (relatório 195) | D-N500, D-N516 e D-N519 |

## 3.3 O que não está no dicionário

- O **indicador de atividade rural** da ECF (Q93-6): desenho por escrever.
- A **sugestão** de adições e exclusões da Parte A (Q93-8): vira documento próprio, se você quiser.
- As **fórmulas de 2024** das N620 18, N620 19 e N630A 18: ficam provisórias (`PENDENTE_Formulas_2024.csv`) até haver a planilha do leiaute 11 de 2025.
- O **lançamento contábil e a exclusão do bônus da CSLL**: dependem do contador (Q140-6).
- O **ato do Confia** (Q187-3), se existir.
- A **ECF e a ECD nunca foram geradas e validadas no PVA da Receita**: só a ECF real de presumido de 2025 foi usada para provar fórmulas, e o PVA nunca foi usado com um arquivo gerado pelo ERP.

# 4. Perguntas em aberto, cada uma com a minha recomendação

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q132-5** | Os **pontos 1 e 2** da pergunta 8 da consulta à Receita (documento 98, seção 3.8; arquivo 08 gerado): a regra do X280 trata as linhas 74 a 77 do P130 como redução, mas a fórmula as chama de demais atividades; e o P130 não tem linha de 38,4%, que o P200 10 inclui. O ponto 3 você já aprovou na Q134-6 | Sim (o texto está pronto; o envio é seu) |
| **Q130-1** | De onde vem o texto que você colou sobre as alíquotas 7 e 8 da CSLL (resposta da Receita com protocolo e data, contador, ferramenta de pesquisa ou outra fonte)? A pergunta 3 do documento 98 foi **enviada**? | Informar a origem; se não for da Receita, manter a pergunta 3 na lista de envio |
| **Q130-2** | Mapeamento código × alíquota a partir de 2028: vale o do manual (3 = 20%, 4 = 15%) ou o do texto (3 = 15%, 5 = 20%)? | Aguardar a Receita (perguntas 3 e 4 do documento 98); de 2028 em diante «a confirmar» |
| **Q130-3** | Usar a tabela de 2026 e 2027 (7: 9% até março e 12% depois; 8: 15% e 17,5%) como parâmetro provisório «a confirmar», calculando em vez de parar e avisar (Q93-5b)? As datas por segmento batem com a IN RFB 2.315/2026 (conferida só por um artigo) | Não ainda; só depois da Q130-1 e se a origem for oficial |
| **Q130-5** | T181 6 e U182 2, código 4 de 2022 em diante: o ERP usa 15% em todos os trimestres, com aviso, enquanto a planilha não for corrigida? | Sim, 15% com aviso, e manter a pergunta 3 (3) na consulta |
| **Q93-3b** | Você pediu «guardar a composição das linhas». É o **rastro do cálculo** (quais linhas e valores formaram cada linha calculada) ou a **composição pelos lançamentos e contas da Parte A**, como nos registros M310 e M312? | Perguntei antes de desenhar |
| **Q93-8** | Escopo das linhas editáveis: o ERP só soma os lançamentos da Parte A feitos pelo contador, ou também **sugere** adições e exclusões? | Só soma agora; sugestão vira documento próprio |
| **Q118-1** | A S200 linha 90 (TEF e SAF) também é dividida em duas linhas na carga, pela mesma regra da Q93-1, quando o motor do TEF e SAF entrar? (documento 118, seção 5) | Sim, mesma regra, sem campo novo |
| **Q139-1** | Reescrevo a **pergunta 10** da consulta à Receita (documento 98, seção 3.10) com as divergências na forma do documento 139, seção 4 e gero o arquivo 10? O envio é seu | Sim; a Q136-3 fica substituída por esta |
| **Q139-2** | Das divergências herdadas (N660 5 a 9, N610 3, N660 12.01, N670 12 e M350R 267), o motor segue a **fórmula como publicada** e avisa o contador? | Sim, como publicada, com aviso |
| **Q140-5b, 5d e 5e** | «À vista» é só a cota única? As estimativas abatem no ajuste anual o valor total da guia ou o pago? Os meses de selo contam até o vencimento ou o pagamento, e em que ordem o limite anual é consumido? (documento 180, seção 3) | Cota única até o vencimento; valor total da guia; vencimento para os meses e pagamento para a ordem. Vão à Receita pela pergunta 26 do documento 179 |
| **Q180-3** | **Respondida em parte em 09/11/2026:** a IN RFB 2.316/2026 regulamenta o bônus do Selo Sintonia e o PDF da LC 225 traz o art. 41. **Falta só o ato do Confia** (Q187-3) | Enviar, se existir |
| **Q179-1** | Aprova o conjunto das 28 perguntas para envio à Receita, na ordem da seção 2 do documento 179? | **Sim**; as que preferir levar ao contador, apague antes de enviar |
| **Q179-3** | **Falta só a (2):** a planilha do leiaute 11 (de 2025), que traz o texto de 2024 das N620 18, N620 19 e N630A 18 (Q152-4) | Reenviar a planilha (ou dizer onde está) |

**Do contador, no documento 188:** Q93-7 (C8), Q118-2 (C9), Q122-1 (C11), Q130-4 (C12), Q140-6a a 6e com a Q185-C1 (C212), as inconsistências do registro 0000 (C223) e o canal das perguntas de interpretação (C215).

*A lista tem **16 perguntas em 14 linhas** (a Q140-5b, 5d e 5e reúne três). **Nenhuma pergunta nova** nasceu desta reunião.*

# 5. Fontes oficiais lidas e limites

**Lidas nos documentos de origem:** LC 224/2025 e LC 235/2026; IN RFB 2.305/2025, 2.306/2026, 2.307/2026 (só o anexo) e 2.345/2026 (só os artigos); Decreto 12.808/2025; Lei 7.689/1988, LC 105/2001 e Lei 15.525/2026; Manual de Orientação da ECF, leiautes 11 e 12 (622 páginas, atualização de 23/07/2026); planilhas das tabelas dinâmicas do leiaute 11 (09/11/2025) e do leiaute 12 (24/09/2026); Manual de Orientação da ECD, leiaute 9 (Ato Declaratório Executivo Cofis 01/2026); IN RFB 2.316/2026 (com a 2.339/2026) e LC 225/2026 (arts. 27 a 29, 40 a 47 e 58); Mafon 2024 e 2025; manual do e-Processo (2022).

**Limites que valem para tudo acima:**

1. **As leituras de norma e de prática contábil são minhas e não foram conferidas** com o contador nem na Receita, salvo onde o documento de origem diz o contrário.
2. **A carga das tabelas dinâmicas é provisória** (D-N320 e D-N321). **Nenhuma fórmula de 2026 foi executada**; só as de 2025 foram provadas, em um arquivo real de presumido (documento 126, 108 de 108).
3. **A LC 224 não tem prova em ECF real** e a **CSLL de 2026 tem limite hipotético de R$ 3,75 milhões** (três trimestres): o texto da lei não diz qual é o limite da CSLL em 2026. Confirma o contador.
4. A **MP 1.303/2025** é ressalva do documento 54 para as alíquotas da CSLL; o texto da MP não foi lido.
5. **O documento 56 não conseguiu dizer o que mudou** no Comprovante do CNPJ, porque o anexo antigo não veio.
6. **Os documentos desta reunião foram escritos entre 12/10 e 09/11/2026.** Cada um traz no topo o que foi aplicado depois; o **resumo desta página** e a **seção 3.2** valem sobre essas notas.
7. **Contagens antigas** (por exemplo «925 entidades e 10.033 campos», «932 e 10.130») valem para a data do documento; as de hoje estão na seção 3.1.
8. **Documentos que continuam em outros destinos:** o 98 (consulta à Receita ECF) e o 130, no **CT-02**; o 94 (perfis e fila de desenho), no **CT-01**; o 100 a 112 e 114 (Y520 e câmbio), nos **MD-01** e **MO-16**; o 122 e o 133 (relatórios das revisões 24 e 25), no **R2**.

# Origem: documento 51

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## LC 224/2025, Mafon 2024 e 2025 e e-Processo 2022: Leitura e Cruzamento — Documento 51

*Leitura do texto da Lei Complementar nº 224, de 26/12/2025, que Alberto colou em 12/10/2026, e dos PDFs "Mafon 2024 versão 1.0" (214 páginas), "Mafon 2025" (258 páginas) e "Manual de Funcionalidades do e-Processo" (fevereiro de 2022, 73 páginas), comparados ao dicionário de 829 entidades e aos documentos 10, 18, 20, 21, 37 e 45. Documento de proposta e controle. O desenho das seções 6.2 a 6.8 foi consolidado na revisão 4 do dicionário em 12/10/2026 (relatório no documento 52): o dicionário passou de 829 para 837 entidades.*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 12/10/2026 (documento 53): chegaram a IN RFB 2.305/2025, a IN RFB 2.306/2026 e a LC 235/2026. As seções 4 e 5 abaixo, que as davam como faltantes, ficam como estavam; o documento 53 traz o cruzamento com os textos oficiais e quatro ajustes propostos (D-N125 a D-N128).*

## 1. Resumo

Dos quatro materiais, **dois já estavam no Projeto**. O manual do e-Processo e o Mafon 2025 são cópias idênticas de arquivos que Alberto já tinha enviado (comparei o conteúdo), e o documento 37 (seções 7.2 e 7.4) já os leu e a revisão 3 já os consolidou: `Mov_Processo_Juntada`, `Cad_Procuracao_Processo`, `Mov_Caixa_Postal_Fiscal`, os campos de ciência em `Mov_Processo_Andamento` e a tabela `Cad_Retencao_Federal_Parametro`. Removi as duas cópias. **O Mafon 2024 e o texto da LC 224 são novos.**

**Mafon 2024 contra 2025.** A tabela de códigos e percentuais de retenção federal (6147, 9060, 6190 e os demais) é **idêntica** nas duas versões (página 201 da edição 2024 e página 241 da edição 2025), então a estrutura de `Cad_Retencao_Federal_Parametro` não muda. O que mudou é o que já é parâmetro com vigência (tabelas do imposto de renda e da PLR de maio de 2025) e **uma regra nova que o dicionário não tem**: o critério de acúmulo da dispensa de retenção de R$ 10 (decisão D-N121).

**LC 224/2025.** O texto **fecha a pendência do JCP**: o art. 8º fixa o imposto retido em 17,5%, e o rótulo "não confirmado" sai. Ele também confirma a base do acréscimo da presunção que o dicionário já tem (10% e limite de R$ 5 milhões por ano), mas o cruzamento com o texto e com as instruções normativas que o regulamentam mostra **quatro lacunas no desenho do lucro presumido** e uma no desenho dos benefícios fiscais:

1. o acréscimo vale a partir de 01/01/2026 para o IRPJ e de 01/04/2026 para a CSLL, e o dicionário tem uma linha só (D-N118);
2. a lei manda aplicar o acréscimo "proporcionalmente às receitas de cada uma das atividades", e a apuração não guarda receita por atividade (D-N119);
3. a lei permite "o ajuste nos períodos seguintes" e o dicionário trata o limite do trimestre como 25% fixos (D-N119);
4. o limite proporcional depende dos trimestres em que a empresa esteve em atividade (D-N119);
5. a redução linear de 10% dos benefícios federais (art. 4º) não tem parâmetro (D-N120).

**Respostas de Alberto em 12/10/2026.** Alberto aprovou D-N118 a D-N121 "como recomendado" e escolheu incluir as três perguntas que o documento deixava fora: o segmento do contribuinte na CSLL (P-R6-01, vira D-N122), o cálculo do limite do JCP (P-R6-02, vira D-N123) e a lista de jurisdições de tributação favorecida (P-R6-03, vira D-N124). A seção 6.1 registra as respostas e as seções 6.2 a 6.8 trazem o desenho completo de cada decisão. Alberto mandou "consolidar" e a revisão 4 entrou no dicionário: as oito entidades novas levaram o total de 829 para 837 (relatório no documento 52).

As regras finas do lucro presumido vêm das instruções normativas da Receita, que **não estão no Projeto**. Li o que achei em sites de terceiros, e por isso o desenho entra marcado como provisório até Alberto mandar o texto oficial (seção 4).

## 2. O que chegou e o que já estava lido

| Material | Páginas | Situação |
|---|---|---|
| Manual de Funcionalidades do e-Processo no e-CAC (08/02/2022) | 73 | Cópia idêntica de arquivo já recebido; lido no doc 37, seção 7.2; consolidado na revisão 3. Nada novo. |
| Mafon 2025 ("Versão 1.0 – XX/XX/2025") | 258 | Cópia idêntica de arquivo já recebido; lido no doc 37, seção 7.4. Aqui entra só a comparação com a edição 2024. |
| Mafon 2024 ("Versão 1.0 – 25/11/2024", atualizado até julho de 2024) | 214 | **Novo.** Comparado linha a linha com a edição 2025 (seção 7). |
| Texto da LC 224/2025 (versão do Planalto, com a alteração da LC 235/2026) | — | **Novo.** Seções 3 a 6. |

## 3. LC 224/2025: o que o texto diz

### 3.1 Estrutura e vigência

| Artigos | Conteúdo | Vigência (art. 14) |
|---|---|---|
| 1º a 3º | Critérios para conceder benefícios (alterações na LRF e na LC 105): prazo máximo de 5 anos, metas, transparência e divulgação dos beneficiários pessoa jurídica | 01/01/2026 (art. 14, III) |
| 4º | **Redução linear de 10% dos incentivos e benefícios federais** de PIS/Pasep, Cofins (inclusive importação), IRPJ, CSLL, II, IPI e contribuição previdenciária patronal; inclui o regime do lucro presumido | IRPJ e II: 01/01/2026; demais tributos sujeitos à noventena: **01/04/2026** (art. 14, I, "a") |
| 5º | Trava de novos benefícios se o total passar de 2% do PIB | 01/01/2026 |
| 6º | Responsabilidade solidária de instituições de pagamento e de quem divulga publicidade de apostas de quota fixa não autorizadas | 01/01/2026 |
| 7º | **Novas alíquotas da CSLL** por tipo de instituição financeira, de seguros e de capitalização (Lei 7.689, art. 3º) | **01/04/2026** (art. 14, I, "b") |
| 8º | **Imposto retido sobre os juros sobre capital próprio: 17,5%**, na data do pagamento ou do crédito (Lei 9.249, art. 9º, § 2º) | 01/01/2026 (art. 14, III) |
| 9º | Destinação da arrecadação das apostas (Lei 13.756) | 01/04/2026 |
| 11 e 12 | Agravante em crime ligado a bens imunes; exclusão das deduções do regime TBU | 01/01/2026 |

A vigência de 01/04/2026 sai do art. 14, I: "primeiro dia do quarto mês subsequente" ao da publicação (dezembro de 2025; os meses seguintes são janeiro, fevereiro, março e abril). O art. 14, II, foi vetado. O art. 8º não está no inciso I, então cai no inciso III (01/01/2026). A divisão do art. 4º entre IRPJ e II (janeiro) e os demais tributos (abril) vem do art. 14, I, "a" e do art. 3º da IN RFB 2.305/2025 (seção 4).

### 3.2 Como o art. 4º, § 4º, reduz cada tipo de benefício

| Inciso | Tipo de benefício | Como fica |
|---|---|---|
| I | Isenção e alíquota zero | Alíquota de **10% da alíquota do sistema padrão** de tributação |
| II | Alíquota reduzida | 90% da alíquota reduzida mais 10% da alíquota padrão |
| III | Redução de base de cálculo | 90% da redução prevista |
| IV | Crédito financeiro, tributário, presumido ou fictício | Aproveitamento limitado a 90% do crédito; o saldo é cancelado |
| V | Redução de tributo devido | 90% da redução prevista |
| VI | Regimes opcionais com tributo em percentual da receita bruta | Percentual da receita bruta elevado em 10% |
| VII | Regimes com base presumida | **Percentuais de presunção acrescidos de 10%** |

O § 3º define o "sistema padrão" de cada tributo (por exemplo, PIS/Cofins 0,65% e 3% no cumulativo, 1,65% e 7,6% no não cumulativo; IPI pela alíquota da Tipi sem as reduções das notas complementares). O § 6º impede o Executivo de alterar por decreto as alíquotas que substituem isenções. O § 7º diz que **a isenção ou a alíquota zero reduzida não dá ao adquirente o crédito que a legislação já vedava**.

O § 5º trata só do lucro presumido: o acréscimo se aplica "aos percentuais de presunção incidentes sobre a parcela da receita bruta total que exceda o valor de R$ 5.000.000,00 no ano-calendário", com duas regras: **(I) o limite vale "proporcionalmente a cada período de apuração no ano, permitido o ajuste nos períodos seguintes"** e **(II) o acréscimo vale "proporcionalmente às receitas de cada uma das atividades"**.

### 3.3 O que a lei deixa fora da redução (art. 4º, § 8º)

Imunidades; Zona Franca de Manaus e áreas de livre comércio; alíquota zero da cesta básica e dos itens do Anexo XV da LC 214; benefícios por prazo certo cuja condição onerosa já foi cumprida (projeto aprovado até 31/12/2025); entidades sem fins lucrativos (o inciso V foi reescrito pela LC 235/2026, e o texto colado mostra as duas versões); Simples-relacionados do art. 146 da Constituição; benefícios com teto global e habilitação prévia; Minha Casa, Minha Vida; Prouni; alíquotas ad rem; compensação do horário gratuito eleitoral; **CPRB** (arts. 7º a 10 da Lei 12.546); e política de tecnologia da informação e de semicondutores.

### 3.4 Os artigos sem efeito no desenho

Os arts. 2º, 3º, 5º, 6º, 9º, 11 e 12 não pedem entidade nem campo. O art. 6º só alcançaria a empresa que divulgue publicidade de operador de apostas não autorizado, e o art. 3º abre a possibilidade de a União divulgar os valores de benefício aproveitados por pessoa jurídica; o ERP só precisa poder emitir o relatório do benefício usado, sem estrutura nova.

## 4. A regulamentação que não está no Projeto

O texto da lei é curto no cálculo do lucro presumido. As regras de aplicação vêm de normas da Receita que **não temos em mãos**:

| Norma | O que traz | Como li | Situação |
|---|---|---|---|
| IN RFB 2.305/2025 (31/12/2025) | Art. 3º: início em 01/01/2026 para IRPJ e II e em 01/04/2026 para os demais tributos; arts. 13 a 15: acréscimo de 10% nos percentuais de presunção, limite de R$ 5 milhões, verificação trimestral, rateio por atividade | Cópia do texto em site de terceiros, resumida por ferramenta (sem transcrição literal) | **Não conferida** contra o DOU |
| IN RFB 2.306/2026 (DOU 23/01/2026) | Revogou os incisos I e II do art. 15 da IN 2.305 e passou a regular o limite de R$ 1,25 milhão por trimestre, o ajuste, as atividades diversificadas e os trimestres de atividade | Só por sites de contabilidade e de software (HondaTar, Taxup, Omie, Contábeis, Escola Superior do Simples Nacional); **nenhum traz o texto oficial** | **Não lida.** Os sites divergem em pontos de detalhe (seção 5) |
| Decreto 12.808/2025 e Portaria 3.278/2025 | Regulamentam o art. 4º (benefícios de PIS/Cofins, IPI e outros) | Só citados; a tentativa de abrir o decreto no Planalto não foi respondida | **Não lidos** |
| LC 235/2026 | Reescreve o inciso V do § 8º do art. 4º | Só pela marca no texto colado | Não lida |

Informações de contexto que li só em fonte secundária (Taxup, com data de 17/09/2026): as ADIs 7.936, 7.944 e 7.982 não suspenderam a regra, e o TRF da 4ª Região admitiu o IRDR 5011077-58.2026.4.04.0000 sem fixar tese. O dicionário cita só as ADIs 7.936 e 7.982.

## 5. Cruzamento com o dicionário

| Ponto | No dicionário | Resultado |
|---|---|---|
| JCP: imposto retido de 17,5% (art. 8º) | `Cad_Distribuicao_Lucro_Parametro.Aliquota_Irrf_Jcp`: carga 17,5% "Não confirmado" | **Confirmado.** O rótulo sai e a linha vale desde 01/01/2026; os 15% do Mafon 2025 (p. 58) são a versão anterior, até 31/12/2025. Sem campo novo |
| Acréscimo de 10% sobre o percentual de presunção | `Cad_Presuncao_Acrescimo.Percentual_Acrescimo` = 10, aplicado como 8% passa a 8,8% | O texto da lei diz só "acréscimo de 10% nos percentuais"; os sites que citam as Perguntas e Respostas da Receita tratam como **relativo** (32% vira 35,2%), como o dicionário. Confirmar no texto oficial |
| Limite de R$ 5 milhões por ano | `Limite_Receita_Anual` com vigência | Coberto |
| Proporção do limite por período | `Cad_Presuncao_Acrescimo_Periodo` (trimestral 25%) | Coberto; **falta** a proporção pelos trimestres de atividade (D-N119) |
| "Ajuste nos períodos seguintes" (art. 4º, § 5º, I) | Nada | **Lacuna** (D-N119) |
| Acréscimo "proporcional às receitas de cada atividade" (§ 5º, II) | `Cad_Percentual_Presuncao` tem a atividade, mas a apuração (`Mov_Apuracao_Irpj_Csll`, `_Item`) não guarda receita por atividade | **Lacuna** (D-N119); vale também sem a LC 224, porque o lucro presumido tem percentuais diferentes por atividade |
| Início em datas diferentes para IRPJ e CSLL | `Cad_Presuncao_Acrescimo` não tem o imposto; é uma linha com uma vigência só | **Lacuna** (D-N118): com a linha única, a CSLL do primeiro trimestre de 2026 sairia majorada, e ela só é a partir de 01/04/2026 |
| Redução linear dos benefícios federais (art. 4º, §§ 3º a 8º) | As alíquotas e benefícios de PIS/Cofins vêm das tabelas oficiais (`Cad_Natureza_Receita_Pis_Cofins_Aliquota`, `Cad_Beneficio_Fiscal_Pis_Cofins`); IPI e os demais tributos, pelas alíquotas de `Cad_Aliquota`; nenhum parâmetro de redução | **Lacuna** (D-N120) |
| Crédito do adquirente (§ 7º) | O crédito depende do CST e da natureza do produto | A regra precisa ser desenhada junto com D-N120: o crédito segue a natureza do benefício, e não o imposto que o fornecedor passa a destacar |
| Suspensão de exigibilidade por liminar | `Mov_Processo_Suspensao`, `Mov_Apuracao_Decisao_Risco`, `Mov_Apuracao_Irpj_Csll.ID_Processo_Suspensao` | Coberto (docs 20 e 21) |
| CSLL por tipo de instituição (art. 7º) | `Cad_Aliquota` por imposto, sem segmento | Sem efeito para a Mlegate; ver pergunta P-R6-01 |
| Benefícios excluídos (§ 8º): ZFM, CPRB, cesta básica | `Mov_Credito_Presumido_Zfm` e demais ficam como estão | Sem mudança |

## 6. Decisões propostas

| ID | Proposta | Motivo |
|---|---|---|
| D-N118 | `Cad_Presuncao_Acrescimo` ganha `ID_Imposto` (identidade; IRPJ ou CSLL). Duas linhas de carga: IRPJ com vigência desde 01/01/2026 e CSLL desde 01/04/2026. O limite de 2026 da CSLL entra como **R$ 3,75 milhões** (três trimestres de R$ 1,25 milhão), provisório, e volta a R$ 5 milhões em 2027 | O art. 14, I, e a IN 2.305 dão datas diferentes. O limite de R$ 3,75 milhões vem só de um site (Taxup, citando as Perguntas e Respostas da Receita); fica "não confirmado" até o texto oficial |
| D-N119 | Duas entidades novas na apuração do IRPJ e da CSLL: (a) `Mov_Apuracao_Presuncao_Atividade`, com uma linha por apuração, imposto e atividade (receita bruta da atividade, percentual padrão, percentual majorado, parcela da receita na faixa padrão e na faixa majorada, base presumida); (b) `Mov_Apuracao_Presuncao_Limite`, com uma linha por apuração e imposto (trimestres em atividade, limite base do período, saldo de limite do período anterior, limite ajustado, receita total do período, receita acumulada no ano, receita excedente, ajuste do período). O limite do período é rateado entre as atividades na proporção da receita de cada uma | A lei manda o limite proporcional ao período com ajuste nos períodos seguintes (§ 5º, I) e o acréscimo proporcional às atividades (§ 5º, II). Os sites que descrevem a IN 2.306 citam o limite de R$ 1,25 milhão por trimestre, o ajuste no último trimestre e o limite proporcional aos trimestres de atividade. **Os sites divergem** sobre o saldo de limite que sobra de um trimestre e vale no seguinte (um o descreve, os outros não o citam); por isso o campo é opcional e a regra espera o texto oficial |
| D-N120 | Parâmetro de redução dos benefícios federais: uma entidade com vigência (`Cad_Reducao_Beneficio_Federal`) que guarda, por tributo e por forma de benefício (os sete incisos do § 4º), o percentual da alíquota padrão devida, o percentual do benefício mantido e o acréscimo de base, com início em 01/01/2026 para IRPJ e II e em 01/04/2026 para os demais. A marca de exceção do § 8º fica no próprio benefício. O desenho completo vem depois da sua escolha | Hoje não há onde registrar a redução, e o PIS/Cofins de produto com alíquota zero (CST 06) passa a ter 10% da alíquota padrão |
| D-N121 | `Cad_Retencao_Federal_Parametro` ganha `Criterio_Dispensa_Ir` e `Criterio_Dispensa_Contribuicoes` (enumeração: por pagamento; soma do dia por beneficiário). Carga: IR, **soma do dia** (Mafon 2025, p. 220); CSLL, Cofins e PIS, **por pagamento**, aplicando a soma dos três percentuais sobre cada pagamento, "ainda que a fonte pagadora realize mais de um pagamento no mesmo dia" (p. 219 e 231, Solução de Consulta Cosit 258/2024) | Hoje o campo `Valor_Minimo_Dispensa` (R$ 10) não diz como se acumula; as duas regras diferem. A nota sobre o limite de valor para usar o Darf (art. 68 da Lei 9.430, p. 220) é outra regra, com acúmulo entre períodos, e não entra nesta decisão |

**Sem decisão, só ajuste de texto (feito na consolidação).** O JCP a 17,5% desde 01/01/2026: sai o rótulo "não confirmado" de `Aliquota_Irrf_Jcp` nos documentos 20 e 21, e a linha anterior (15%, até 31/12/2025) entra como histórico.

### 6.1 Respostas de Alberto em 12/10/2026

| ID | Resposta | O que muda |
|---|---|---|
| D-N118 | Como recomendado | `Cad_Presuncao_Acrescimo` separado por imposto; limite da CSLL em 2026 provisório (seção 6.2) |
| D-N119 | Como recomendado | Duas entidades novas na apuração do lucro presumido; saldo de limite opcional (seção 6.2) |
| D-N120 | Como recomendado | Parâmetro de redução dos benefícios federais; desenho completo na seção 6.3 |
| D-N121 | Como recomendado | Dois critérios de dispensa de R$ 10 em `Cad_Retencao_Federal_Parametro` (seção 6.4) |
| P-R6-01 | Incluir agora | Nova decisão **D-N122**: segmento do contribuinte na CSLL (seção 6.5) |
| P-R6-02 | Desenhar o cálculo | Nova decisão **D-N123**: cálculo do limite do JCP (seção 6.6) |
| P-R6-03 | Sim, incluir a lista | Nova decisão **D-N124**: jurisdições de tributação favorecida e regimes fiscais privilegiados (seção 6.7) |

### 6.2 D-N118 e D-N119: lucro presumido

**`Cad_Presuncao_Acrescimo` (alterada).** A tabela guarda uma linha por imposto e por vigência.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Imposto` | referência (Cad_Imposto) | **Novo.** Identidade: IRPJ ou CSLL. Uma linha por imposto |
| `Situacao_Dado` | enumeração {provisorio, validado} | **Novo.** Padrão da Fase 0, seção 9. Todas as linhas de carga entram como provisórias |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia, opcional) | **Novo.** Validação pela régua de aprovação |

Carga inicial (todas provisórias, até Alberto enviar a IN RFB 2.305/2025 e a 2.306/2026):

| Imposto | `Limite_Receita_Anual` | `Percentual_Acrescimo` | Vigência | Fonte |
|---|---|---|---|---|
| IRPJ | 5.000.000 | 10 | 01/01/2026 em diante | LC 224, art. 4º, § 5º, e art. 14, III |
| CSLL | 3.750.000 | 10 | 01/04/2026 a 31/12/2026 | Art. 14, I, "a"; o valor de R$ 3,75 milhões (três trimestres de R$ 1,25 milhão) vem só de fonte secundária |
| CSLL | 5.000.000 | 10 | 01/01/2027 em diante | Art. 4º, § 5º |

`Cad_Presuncao_Acrescimo_Periodo` recebe as linhas de proporção (mensal, bimestral, trimestral, semestral e anual) para cada uma das linhas acima.

**`Mov_Apuracao_Presuncao_Atividade` (nova).** Uma linha por apuração, imposto e atividade. Resolve o acréscimo "proporcional às receitas de cada uma das atividades" (art. 4º, § 5º, II). Única por (`ID_Apuracao_Irpj`, `ID_Imposto`, `ID_Atividade_Presuncao`).

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Apuracao_Presuncao_Atividade` | identificador | Chave primária |
| `ID_Apuracao_Irpj` | referência (Mov_Apuracao_Irpj_Csll) | A apuração de que a linha faz parte |
| `ID_Imposto` | referência (Cad_Imposto) | IRPJ ou CSLL, porque as datas de início e os limites diferem |
| `ID_Atividade_Presuncao` | referência (Cad_Classe_Sistema, domínio = atividade_presuncao) | A atividade de `Cad_Percentual_Presuncao` |
| `Receita_Bruta_Atividade` | número | Receita bruta da atividade no período |
| `Percentual_Presuncao_Padrao` | número | O percentual vigente de `Cad_Percentual_Presuncao` para o imposto, copiado na data da apuração |
| `Percentual_Presuncao_Majorado` | número, opcional | O percentual padrão com o acréscimo relativo (8 vira 8,8). Vazio quando não há excedente |
| `Receita_Faixa_Padrao` | número | A parte da receita da atividade que cabe no limite do período |
| `Receita_Faixa_Majorada` | número | A parte que excede o limite |
| `Base_Presumida` | número | Receita da faixa padrão vezes o percentual padrão, mais receita da faixa majorada vezes o percentual majorado |
| `ID_Presuncao_Acrescimo` | referência (Cad_Presuncao_Acrescimo, opcional) | A linha de parâmetro usada, para rastrear |

**`Mov_Apuracao_Presuncao_Limite` (nova).** Uma linha por apuração e imposto. Resolve o limite proporcional e o ajuste nos períodos seguintes (art. 4º, § 5º, I). O limite do período é rateado entre as atividades na proporção da receita de cada uma.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Apuracao_Presuncao_Limite` | identificador | Chave primária |
| `ID_Apuracao_Irpj` | referência (Mov_Apuracao_Irpj_Csll) | A apuração |
| `ID_Imposto` | referência (Cad_Imposto) | IRPJ ou CSLL |
| `ID_Presuncao_Acrescimo` | referência (Cad_Presuncao_Acrescimo) | A linha de parâmetro vigente |
| `Meses_Em_Atividade_No_Ano` | número | Meses do ano-calendário em que a empresa esteve em atividade. Sem efeito para a empresa que atuou o ano todo |
| `Limite_Base_Periodo` | número | Limite anual vezes a proporção do período (`Cad_Presuncao_Acrescimo_Periodo`), reduzido pelos meses em atividade |
| `Saldo_Limite_Periodo_Anterior` | número, opcional | **Provisório.** O limite que sobrou em período anterior do mesmo ano. Os sites que descrevem a IN 2.306 divergem; o campo fica vazio até o texto oficial |
| `Limite_Ajustado` | número | Limite do período com o ajuste |
| `Receita_Total_Periodo` | número | Soma das receitas das atividades do período |
| `Receita_Acumulada_Ano` | número | Receita bruta acumulada no ano-calendário até o fim do período |
| `Receita_Excedente` | número | Parte da receita do período acima do limite ajustado |
| `Ajuste_Periodo` | número, opcional | Valor ajustado no período, quando a receita do ano cruza o limite em período posterior |

Os dois cálculos ficam provisórios até o texto oficial das instruções normativas, principalmente o saldo de limite entre períodos.

### 6.3 D-N120: redução dos benefícios federais (art. 4º)

**`Cad_Reducao_Beneficio_Federal` (nova, com vigência: `ID_Reducao_Beneficio` e `ID_Reducao_Beneficio_Versao`).** Uma linha por tributo, regime e forma de benefício.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Imposto` | referência (Cad_Imposto) | PIS/Pasep, Cofins, IRPJ, CSLL, IPI, Imposto de Importação ou contribuição previdenciária do empregador. A carga confere se Cad_Imposto tem o Imposto de Importação e a contribuição patronal; o que faltar entra na carga |
| `Regime_Apuracao` | enumeração {cumulativo, nao_cumulativo, importacao_servico, importacao_bem, nao_se_aplica} | Decide a alíquota do sistema padrão de PIS e Cofins (art. 4º, § 3º) |
| `Forma_Beneficio` | enumeração {isencao_ou_aliquota_zero, aliquota_reduzida, reducao_base_calculo, credito_presumido_ou_financeiro, reducao_tributo_devido, regime_percentual_receita_bruta, base_presumida} | Os sete incisos do § 4º |
| `Aliquota_Sistema_Padrao` | número, opcional | A alíquota padrão fixa do § 3º. Vazia quando vem de outro cadastro (IPI pela Tipi, II pela TEC, IRPJ e CSLL pela alíquota do lucro real) |
| `Percentual_Aliquota_Padrao_Devido` | número, opcional | 10 nas formas isenção, alíquota zero e alíquota reduzida |
| `Percentual_Beneficio_Mantido` | número, opcional | 90 na alíquota reduzida, na redução de base, no crédito e na redução de tributo devido |
| `Percentual_Acrescimo` | número, opcional | 10 nos regimes sobre a receita bruta e nos de base presumida |
| `Credito_Adquirente` | enumeração {segue_beneficio_original, nao_se_aplica} | Art. 4º, § 7º. Na forma isenção ou alíquota zero, o adquirente continua sem o crédito que a lei já vedava; o crédito segue o benefício original, e não os 10% que o fornecedor passa a pagar |
| `Fundamento_Legal` | texto, opcional | O inciso do § 4º e o dispositivo do decreto ou da portaria |
| `Situacao_Dado` | enumeração {provisorio, validado} | Toda a carga entra provisória |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia, opcional) | Validação pela régua de aprovação |
| `Vigencia_Inicio` | data | 01/01/2026 para IRPJ e Imposto de Importação; 01/04/2026 para os demais (art. 14, I, "a") |

**Exceções do § 8º.** O domínio `excecao_reducao_lc224` entra em `Cad_Classe_Sistema` com os valores do § 8º (imunidade, Zona Franca e áreas de livre comércio, cesta básica e Anexo XV da LC 214, condição onerosa cumprida, entidade sem fins lucrativos, Simples do art. 146 da Constituição, teto global com habilitação, Minha Casa Minha Vida, Prouni, alíquota ad rem, horário gratuito eleitoral, CPRB, tecnologia da informação e semicondutores). O campo `ID_Excecao_Reducao` (opcional; vazio quer dizer que a redução vale) entra em `Cad_Beneficio_Fiscal_Pis_Cofins` e em `Cad_Natureza_Receita_Pis_Cofins_Aliquota`. Para IPI, Imposto de Importação, IRPJ, CSLL e contribuição patronal o dicionário não tem cadastro de benefício; a exceção entra pela regra do motor, e o desenho dessa regra espera o decreto e a portaria.

**Rastreio.** `Mov_Decisao_Motor` ganha `ID_Reducao_Beneficio` (opcional): a linha de redução que sustentou a decisão. A apuração do lucro presumido já rastreia pelo `ID_Presuncao_Acrescimo` da seção 6.2.

**O que o desenho não resolve (falta o decreto e a portaria).** Como a nota fiscal do fornecedor expressa a alíquota de 10% (CST e natureza da receita) e o valor final de cada alíquota reduzida de PIS e Cofins por produto. A carga da tabela fica como esqueleto por tributo e por forma, e a carga por produto só entra com o Decreto 12.808/2025 e a Portaria 3.278/2025.

### 6.4 D-N121: dispensa de retenção de R$ 10

`Cad_Retencao_Federal_Parametro` ganha dois campos, e `Valor_Minimo_Dispensa` continua igual.

| Campo | Tipo | Regra |
|---|---|---|
| `Criterio_Dispensa_Ir` | enumeração {por_pagamento, soma_do_dia_por_beneficiario}, opcional | Carga: soma do dia por beneficiário, nas linhas com imposto de renda (Mafon 2025, p. 220; art. 67 da Lei 9.430) |
| `Criterio_Dispensa_Contribuicoes` | enumeração {por_pagamento, soma_do_dia_por_beneficiario}, opcional | Carga: por pagamento, nas linhas com CSLL, Cofins e PIS. A soma dos três percentuais incide sobre cada pagamento, "ainda que a fonte pagadora realize mais de um pagamento no mesmo dia" (p. 219 e 231; SC Cosit 258/2024) |

A soma do dia por beneficiário sai de `Mov_Titulo_Retencao` (`ID_Participante`, `Data_Fato_Gerador` e `ID_Tipo_Retencao`). A regra do limite de valor para usar o Darf (art. 68 da Lei 9.430) é outra e não entra aqui.

### 6.5 D-N122: CSLL por segmento do contribuinte (art. 7º)

O art. 7º reescreve o art. 3º da Lei 7.689 com alíquotas por tipo de instituição, a partir de 01/04/2026. O ERP não limita o tipo de cliente, então a alíquota passa a depender do segmento da empresa.

| Alteração | Regra |
|---|---|
| `Cad_Aliquota` ganha `ID_Segmento_Contribuinte` | Referência a `Cad_Classe_Sistema`, domínio `segmento_contribuinte_csll`, opcional. Vazio vale para as demais pessoas jurídicas, como hoje. Segue o padrão do `ID_Estado` e do `ID_Municipio`, que também estreitam a alíquota |
| `Cad_Empresa_Perfil_Fiscal` ganha `ID_Segmento_Csll` | Referência ao mesmo domínio, opcional, com a vigência do perfil. Vazio quer dizer "demais pessoas jurídicas" |
| A apuração escolhe a alíquota | `Mov_Apuracao_Irpj_Csll_Item.Aliquota` vem da linha de `Cad_Aliquota` da CSLL cujo segmento é o do perfil da empresa na data |

Carga inicial do domínio e das alíquotas (art. 7º; a descrição dos incisos do § 1º do art. 1º da LC 105 não está no Projeto e precisa de conferência):

| Valor do domínio | Quem | Alíquota | Vigência |
|---|---|---|---|
| `seguros_e_lc105_ii_iii_v_vi_vii_ix_x` | Seguros privados e pessoas dos incisos II, III, V, VI, VII, IX e X | 15% | 01/04/2026 em diante |
| `bancos_lc105_i` | Pessoas do inciso I (bancos de qualquer espécie) | 20% | 01/04/2026 em diante |
| `pagamento_e_lc105_viii_xi_xii_xiii` | Instituições de pagamento e pessoas dos incisos VIII, XI, XII e XIII | 12% | 01/04/2026 a 31/12/2027 |
| `pagamento_e_lc105_viii_xi_xii_xiii` | Os mesmos | 15% | 01/01/2028 em diante |
| `lc105_iv_e_capitalizacao` | Pessoas do inciso IV e de capitalização | 17,5% | 01/04/2026 a 31/12/2027 |
| `lc105_iv_e_capitalizacao` | As mesmas | 20% | 01/01/2028 em diante |

**Fora da carga.** As alíquotas por segmento que valiam **antes** de 01/04/2026 (a redação anterior do art. 3º da Lei 7.689 não está no Projeto). Uma competência anterior a abril de 2026 de empresa desses segmentos fica sem alíquota até Alberto enviar o texto anterior.

### 6.6 D-N123: cálculo do limite do JCP

O Mafon 2025 (código 5706, p. 58, e código 9453, p. 157) dá as regras: os juros são "calculados sobre as contas do patrimônio líquido e limitados à variação, pro rata dia, da TJLP", e o pagamento ou crédito depende de existirem "lucros, computados antes da dedução dos juros, ou lucros acumulados e reservas de lucros, em montante igual ou superior ao valor de duas vezes os juros". A base considera só cinco contas do patrimônio líquido: capital social integralizado, reservas de capital dos arts. 13, § 2º, e 14, parágrafo único, da Lei 6.404, reservas de lucros (exceto a de incentivo fiscal do art. 195-A), ações em tesouraria, e lucros ou prejuízos acumulados.

**TJLP.** Não entra tabela nova: a série "TJLP" entra em `Cad_Serie_Cotacao` (tipo `indice_financeiro`, fonte `banco_central`), e os valores trimestrais em `Mov_Serie_Cotacao_Valor`. Os valores da TJLP não estão no Projeto e entram com o envio de Alberto; sem valor no período, o cálculo não confirma.

**`Cad_Conta_Contabil_Papel_Jcp` (nova, com vigência).** Diz que conta compõe a base.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Conta_Papel_Jcp` e `ID_Conta_Papel_Jcp_Versao` | identificador e versão | Padrão de vigência da Fase 0 |
| `ID_Conta` | referência (Cad_Conta_Contabil) | Conta analítica de natureza patrimônio líquido |
| `Categoria_Base_Jcp` | enumeração {capital_social_integralizado, reserva_capital_art_13_14, reserva_lucros, acoes_tesouraria, lucros_prejuizos_acumulados, fora_da_base} | `fora_da_base` marca a reserva de incentivo fiscal e qualquer conta que a lei exclui |

**`Mov_Jcp_Calculo` (nova).** Uma linha por empresa e período de cálculo.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Jcp_Calculo` | identificador | Chave primária |
| `ID_Empresa` | referência (Cad_Empresa) | A pessoa jurídica |
| `Data_Inicio_Periodo`, `Data_Fim_Periodo` | data | O período a que o limite se refere |
| `Data_Saldo_Base` | data | A data dos saldos das contas. O Mafon não diz se é o início ou o fim do período; confirmar na IN RFB 1.700, art. 75 |
| `Base_Patrimonio_Liquido` | número | Soma dos saldos das contas de `Cad_Conta_Contabil_Papel_Jcp` (credor positivo; ações em tesouraria e prejuízos reduzem) |
| `Limite_Pela_Tjlp` | número | Soma dos limites parciais de `Mov_Jcp_Calculo_Tjlp` |
| `Lucro_Antes_Jcp` | número | Lucros do período antes da dedução dos juros |
| `Lucros_Acumulados_E_Reservas` | número | Lucros acumulados e reservas de lucros |
| `Valor_Deliberado_Periodo` | número | Soma dos JCP deliberados no período (`Mov_Distribuicao_Lucro` do tipo `jcp`) |
| `Condicao_Dobro_Atendida` | booleano | Verdadeiro quando `Lucro_Antes_Jcp` ou `Lucros_Acumulados_E_Reservas` é igual ou maior que duas vezes o valor deliberado |
| `Excedente_Ao_Limite` | número | O que o valor deliberado passa de `Limite_Pela_Tjlp` |
| `Situacao` | enumeração {calculado, confirmado} | Confirmado depois da revisão do contador |

**`Mov_Jcp_Calculo_Tjlp` (nova).** Uma linha por faixa de TJLP dentro do período, para o "pro rata dia".

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Jcp_Calculo_Tjlp` | identificador | Chave primária |
| `ID_Jcp_Calculo` | referência (Mov_Jcp_Calculo) | O cálculo |
| `ID_Valor_Tjlp` | referência (Mov_Serie_Cotacao_Valor) | O valor da TJLP usado |
| `Data_Inicio`, `Data_Fim` | data | A faixa em que a taxa valeu |
| `Dias` | número | Dias da faixa |
| `Dias_Base_Ano` | número | O divisor do ano. O Mafon não diz se é 360 ou 365; confirmar na IN RFB 1.700 |
| `Limite_Parcial` | número | Base vezes a taxa anual vezes `Dias` dividido por `Dias_Base_Ano` |

**Ligação.** `Mov_Distribuicao_Lucro` ganha `ID_Jcp_Calculo` (opcional; só no tipo `jcp`). Quando a condição do dobro não é atendida, a deliberação do JCP emite alerta com justificativa, e não bloqueio. A alíquota do imposto retido continua em `Cad_Distribuicao_Lucro_Parametro.Aliquota_Irrf_Jcp` (17,5% desde 01/01/2026); o beneficiário em país de tributação favorecida paga 25% (Mafon, código 9453, nota 2, p. 157), regra da seção 6.7.

### 6.7 D-N124: jurisdições de tributação favorecida e regimes fiscais privilegiados

O Mafon 2025 (p. 207 a 211) traz a lista de países e dependências do art. 1º da IN RFB 1.037/2010 (60 itens, contando as Ilhas do Canal como um) e a lista de regimes privilegiados do art. 2º (11 países). Desde 01/01/2024 a Lei 9.430 (arts. 24 e 24-A, na redação da Lei 14.596) usa o critério de alíquota máxima **inferior a 17%**; a IN 1.037 reproduzida no Mafon ainda usa 20%. Por isso a carga entra como provisória.

**`Cad_Jurisdicao_Tributacao_Favorecida` (nova, com vigência).**

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Jurisdicao_Favorecida` e `_Versao` | identificador e versão | Padrão de vigência da Fase 0 |
| `ID_Pais` | referência (Cad_Pais, opcional) | O país, quando existe na tabela de países |
| `Nome_Dependencia` | texto, opcional | Para a dependência sem país próprio na tabela (por exemplo, Ilhas do Canal ou Ilha Queshm). Pelo menos um dos dois campos é obrigatório |
| `Fundamento_Legal` | texto | IN RFB 1.037/2010, art. 1º, e Lei 9.430, art. 24 |
| `Situacao_Dado`, `ID_Instancia_Aprovacao` | padrão da Fase 0 | Carga provisória até o texto oficial atual |

Carga: os 60 itens do Mafon 2025. Os Emirados Árabes Unidos estão na lista do Mafon 2024 e saíram na do 2025; entram com `Vigencia_Fim` a preencher, porque os manuais não trazem a data da saída.

**`Cad_Regime_Fiscal_Privilegiado` (nova, com vigência).**

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Regime_Privilegiado` e `_Versao` | identificador e versão | Padrão de vigência da Fase 0 |
| `ID_Pais` | referência (Cad_Pais) | O país do regime |
| `Descricao_Regime` | texto | Por exemplo, "holding company sem atividade econômica substantiva" (Dinamarca e Países Baixos) |
| `Condicao` | texto, opcional | A condição que enquadra o regime (atividade econômica substantiva, alíquota combinada inferior a 20%) |
| `Fundamento_Legal` | texto | IN RFB 1.037/2010, art. 2º |
| `Situacao_Dado`, `ID_Instancia_Aprovacao` | padrão da Fase 0 | Carga provisória |

Carga: uma linha por regime do art. 2º (Uruguai, Dinamarca, Países Baixos, Islândia, Estados Unidos, Espanha, Malta, Suíça, Costa Rica, Portugal e Singapura; Singapura traz 20 regimes, de "a" a "t").

**Uso na remessa ao exterior.**

| Alteração | Regra |
|---|---|
| `Mov_Reinf_Rendimento_Exterior` ganha `Situacao_Tributacao_Favorecida` | Enumeração {nao, pais_favorecido, regime_privilegiado}, calculada e guardada na data do fato gerador a partir do país da remessa |
| `Mov_Reinf_Rendimento_Exterior` ganha `ID_Jurisdicao_Favorecida` e `ID_Regime_Privilegiado` | Referências opcionais às duas tabelas novas, preenchidas conforme a situação |
| `Cad_Natureza_Rendimento_Codigo_Receita` ganha `Aliquota_Padrao_Tributacao_Favorecida` | Número, opcional. Carga 25 nos códigos de remessa em que o Mafon traz a alíquota de 25% para país de tributação favorecida (por exemplo, código 0422 nota 8, e código 9453 nota 2). `Aliquota_Padrao` segue como a alíquota geral |

O regime privilegiado só muda a alíquota em hipóteses pontuais do Mafon (afretamento de embarcação marítima acima do limite e a redução de alíquota para gastos pessoais no exterior, que deixa de valer salvo condições). Fica para o motor de regras; o campo `Situacao_Tributacao_Favorecida` alimenta essas regras. Acordos para evitar a dupla tributação prevalecem sobre a alíquota (Mafon, art. 98 do CTN); essa escolha continua manual na remessa.

### 6.8 Impacto no dicionário (consolidado na revisão 4)

| Item | Quantidade |
|---|---|
| Entidades novas | 8: `Mov_Apuracao_Presuncao_Atividade`, `Mov_Apuracao_Presuncao_Limite`, `Cad_Reducao_Beneficio_Federal`, `Cad_Conta_Contabil_Papel_Jcp`, `Mov_Jcp_Calculo`, `Mov_Jcp_Calculo_Tjlp`, `Cad_Jurisdicao_Tributacao_Favorecida`, `Cad_Regime_Fiscal_Privilegiado` |
| Total de entidades | 829 mais 8, ou **837** |
| Entidades alteradas | `Cad_Presuncao_Acrescimo`, `Cad_Retencao_Federal_Parametro`, `Cad_Aliquota`, `Cad_Empresa_Perfil_Fiscal`, `Mov_Distribuicao_Lucro`, `Mov_Decisao_Motor`, `Cad_Beneficio_Fiscal_Pis_Cofins`, `Cad_Natureza_Receita_Pis_Cofins_Aliquota`, `Mov_Reinf_Rendimento_Exterior`, `Cad_Natureza_Rendimento_Codigo_Receita`, `Cad_Distribuicao_Lucro_Parametro` (só a descrição da alíquota do JCP) e `Cad_Classe_Sistema` (os dois domínios novos): **12** |
| Domínios novos em `Cad_Classe_Sistema` | `excecao_reducao_lc224` e `segmento_contribuinte_csll` |
| Ajuste de texto sem decisão | `Aliquota_Irrf_Jcp` perde o rótulo "não confirmado" nos documentos 20 e 21 |

Depois da consolidação: 103 campos novos (88 nas entidades novas e 15 nas alteradas), 27 chaves estrangeiras novas (2.325 para 2.352) e auditoria com 0 achados. Os números completos estão no documento 52.

## 7. Mafon 2024 contra Mafon 2025

A edição 2025 tem 44 páginas a mais, e os números de página mudam em quase toda a tabela de conteúdo, por isso a comparação foi pelo texto (normalizado, sem número de página). Quase todas as 247 diferenças de texto são ajuste de redação ("imposto de renda" virou "imposto sobre a renda", "Dirf" virou "EFD-Reinf"). As que mudam regra ou número:

| Tema | Mafon 2024 | Mafon 2025 | Efeito |
|---|---|---|---|
| Tabela progressiva mensal do IRRF | Jan/2024: isento até R$ 2.112,00; fev a dez/2024: até R$ 2.259,20 (p. 165) | Jan a abr/2025: até R$ 2.259,20; **maio a dez/2025: até R$ 2.428,80** (p. 200) | Dado de carga com vigência (`Cad_Rh_Parametro_Irrf` e `Cad_Rh_Tabela_Progressiva_Faixa`). O desconto simplificado passa a ser descrito como 25% da faixa isenta, "se mais benéfico", sem o valor fixo de R$ 528,00; em maio de 2025 dá R$ 607,20 (cálculo meu) |
| Tabela da PLR | Fev/2024 em diante: isento até R$ 7.640,80 (p. 32) | Maio/2025 em diante: isento até R$ 8.214,40 (p. 38) | Dado de carga com vigência |
| JCP (código 5706) | Contas do patrimônio líquido: capital social, reservas de capital, reservas de lucros, ações em tesouraria e prejuízos acumulados (p. 45) | Capital social **integralizado**, reservas de capital só dos arts. 13, § 2º, e 14 da Lei 6.404, reservas de lucros **exceto a de incentivo fiscal**, ações em tesouraria e lucros ou prejuízos acumulados (p. 58); alíquota de 15% nas duas | O dicionário **não calcula** o limite do JCP (seção 8) |
| Dispensa de retenção de R$ 10 | Sem a regra por pagamento | Verifica-se "a cada pagamento", mesmo com mais de um no dia (p. 219 e 231; SC Cosit 258/2024) | **D-N121** |
| Quem retém | Não cita consórcio público | **Consórcio público de direito privado** é fonte retentora de IRRF em comissões, serviços profissionais, limpeza e assessoria (p. 104, 110, 129, 133 e 135; SC Cosit 112/2025) | Cabe no cadastro de participante e no motor de regras; sem campo novo previsto |
| CSLL, Cofins e PIS sobre serviços de assessoria creditícia e semelhantes | — | Nota 5 (p. 220): sujeitos à retenção das três contribuições | Linha de carga de `Cad_Retencao_Federal_Parametro` |
| Licença de software paga por sociedade de economia mista federal | — | Retenção de 9,45%, código 6190 (p. 233; SC Cosit 84/2024) | Coberto: o 6190 já está na tabela |
| Tema 1.130 do STF (IRRF de estados e municípios) | Texto mais curto | Texto ampliado, com o código 6256 na Reinf (p. 244 e 245) | Já coberto (`Ente_Pagador`, doc 37) |
| Tabela de códigos e percentuais da retenção federal (6147, 9060, 6190...) | Página 201 | Página 241 | **Idêntica** (conferido) |
| Países com tributação favorecida (p. 207) | Lista com os Emirados Árabes Unidos | Lista sem os Emirados Árabes Unidos | O dicionário **não tem** lista de jurisdições (seção 8) |
| Financiamento de exportações (código 5299) e debêntures incentivadas, FII e Fiagro | Texto anterior | Regras reescritas (p. 60, 190 e 191) | Sem efeito para a Mlegate; ficam como parâmetros de retenção se houver cliente que precise |

**Versões.** A edição 2024 traz "Versão 1.0 – 25/11/2024"; a 2025 continua com "Versão 1.0 – XX/XX/2025", sem data final. A carga do Mafon 2025 em `Cad_Retencao_Federal_Parametro` segue como **provisória**, como já está no desenho.

## 8. O que ainda falta

| Ponto | O que é |
|---|---|
| Texto oficial da IN RFB 2.305/2025, da IN RFB 2.306/2026, do Decreto 12.808/2025 e da Portaria 3.278/2025 | Fecham D-N118 a D-N120, principalmente o saldo de limite entre trimestres, o ajuste no último trimestre e o limite de 2026 da CSLL |
| Perguntas e Respostas da Receita sobre o lucro presumido | Os sites citam a versão 5 e exemplos numéricos; é a melhor fonte para os casos de teste |
| LC 235/2026 | Altera o § 8º, V, do art. 4º |
| **P-R6-01** — CSLL por tipo de instituição (art. 7º) | **Respondida em 12/10/2026: incluir.** Vira D-N122 (seção 6.5). Faltam as alíquotas anteriores a 01/04/2026 e a descrição dos incisos da LC 105 |
| **P-R6-02** — Cálculo do JCP | **Respondida em 12/10/2026: desenhar.** Vira D-N123 (seção 6.6). Faltam os valores da TJLP, a data dos saldos da base e o divisor do ano |
| **P-R6-03** — Lista de jurisdições de tributação favorecida e regimes fiscais privilegiados (Mafon 2025, p. 207 a 211) | **Respondida em 12/10/2026: incluir.** Vira D-N124 (seção 6.7). Falta o texto oficial atual da lista (a IN 1.037 reproduzida no Mafon usa o critério de 20%, e a lei usa 17%) |

## 9. Perguntas e respostas

| ID | Pergunta | Resposta de Alberto (12/10/2026) |
|---|---|---|
| D-N118 | Separar o acréscimo da presunção por imposto (IRPJ desde 01/01/2026, CSLL desde 01/04/2026), com o limite de 2026 da CSLL provisório | Como recomendado |
| D-N119 | Criar a receita por atividade e o controle do limite e do ajuste na apuração do lucro presumido (duas entidades novas) | Como recomendado |
| D-N120 | Criar o parâmetro de redução dos benefícios federais (art. 4º) e desenhar a regra de crédito do adquirente | Como recomendado |
| D-N121 | Separar o critério de acúmulo da dispensa de R$ 10 entre IR e contribuições | Como recomendado |
| P-R6-01 | Incluir segmento de contribuinte na alíquota da CSLL (art. 7º)? | Incluir agora (vira D-N122) |
| P-R6-02 | Desenhar o cálculo do limite do JCP? | Desenhar o cálculo (vira D-N123) |
| P-R6-03 | A Mlegate ou algum cliente remete pagamentos ao exterior? Se sim, entra a lista de jurisdições de tributação favorecida | Sim, incluir a lista (vira D-N124) |

**Consolidação.** Alberto respondeu "consolidar" e o desenho das seções 6.2 a 6.8 entrou no dicionário como revisão 4 em 12/10/2026 (837 entidades). O relatório é o documento 52.

## 10. Fontes e verificação

**Oficial.** Texto da LC 224/2025 (versão do Planalto, colada por Alberto), Mafon 2024 (214 páginas) e Mafon 2025 (258 páginas) da Receita Federal, Manual do e-Processo (73 páginas).

**Conferido por mim.** Comparei o Mafon 2024 e o 2025 pelo texto extraído (os números de página citados são os da edição 2025, salvo quando indicado), confirmei que a tabela de códigos e percentuais é idêntica nas duas, e li inteiras as páginas 38, 58, 200, 219, 220, 231, 233, 244 e 245 da edição 2025 e as páginas 45 e 165 da 2024. Conferi os campos citados contra o dicionário de 829 entidades.

**Fonte secundária, não oficial.** IN RFB 2.305/2025 (cópia em site de terceiros), IN RFB 2.306/2026 e o limite de R$ 3,75 milhões da CSLL (sites de contabilidade e de software), ADIs e IRDR (Taxup). Resumos feitos por ferramenta de leitura de páginas, sem transcrição literal.

**Não verificado.** O texto oficial das instruções normativas, do decreto e da portaria; o saldo de limite entre trimestres; o limite de 2026 da CSLL; o resultado final das ADIs; o cálculo do desconto simplificado de R$ 607,20 contra a instrução normativa. Para as seções 6.5 a 6.7: a redação anterior do art. 3º da Lei 7.689 (alíquotas anteriores por segmento); a descrição dos incisos do § 1º do art. 1º da LC 105; os valores da TJLP; a data dos saldos e o divisor do ano no limite do JCP (IN RFB 1.700, art. 75); o texto atual da IN RFB 1.037/2010 e de eventual norma que a substitua; a saída dos Emirados Árabes Unidos da lista de jurisdições.

# Origem: documento 53

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## IN RFB 2.305/2025, 2.306/2026, 2.345/2026 e LC 235/2026: Leitura e Cruzamento — Documento 53

*Leitura dos textos que Alberto enviou em 12/10/2026: IN RFB nº 2.305, de 31/12/2025 (redução linear dos incentivos e benefícios; páginas da Receita e PDF da versão original), IN RFB nº 2.306, de 22/01/2026 (que altera a 2.305 no lucro presumido), IN RFB nº 2.345, de 22/09/2026 (comprovante de inscrição no CNPJ) e Lei Complementar nº 235, de 27/08/2026 (Planalto). Cruzamento com a revisão 4 do dicionário (837 entidades) e com os documentos 10, 51 e 52. Documento de proposta e controle: nada foi alterado no dicionário. Alberto respondeu D-N125 a D-N128 como recomendado em 12/10/2026; falta o "consolidar" dele (revisão 5).*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 13/10/2026: as decisões D-N125 a D-N128 (limite trimestral, ajuste anual, data de corte e catálogo dos gastos tributários), respondidas por Alberto, foram aplicadas no dicionário na revisão 5 (documento 58; 846 entidades). Os totais e as contagens deste documento valem para a data em que foi escrito; o que continua provisório está na seção 8 do documento 58.*

## 1. Resumo

As duas instruções normativas que o documento 51 listava como faltantes chegaram: a **IN RFB 2.305/2025** regulamenta a redução linear de 10% do art. 4º da LC 224/2025 e a **IN RFB 2.306/2026** reescreve o art. 15 dela, que trata do limite de R$ 5 milhões do lucro presumido. O desenho da revisão 4 **confere quase inteiro** com os dois textos: as formas de benefício, os percentuais (10 e 90), as datas de início (01/01/2026 para IRPJ e Imposto de Importação, 01/04/2026 para os demais), o sistema padrão de tributação, o crédito do adquirente e as 13 exceções do art. 16, que batem uma a uma com o domínio `excecao_reducao_lc224`.

Três coisas mudam o que eu havia desenhado, e uma dúvida continua:

(1) **O limite é de R$ 1.250.000 por trimestre, verificado sobre a receita do trimestre**, e o que sobrar de um trimestre vale nos seguintes do mesmo ano (art. 15, §§ 2º a 4º). Isso **confirma** o saldo de limite entre períodos, que eu tinha deixado provisório e vazio. E a proporção de quem inicia ou encerra atividade conta **trimestres em atividade**, não meses (art. 15, § 9º): o campo `Meses_Em_Atividade_No_Ano` precisa virar `Trimestres_Em_Atividade`.

(2) **O último trimestre faz um ajuste anual** (art. 15, §§ 5º a 8º), em três cenários, com recálculo do IRPJ e da CSLL dos trimestres anteriores, dedução da diferença no último trimestre e, se sobrar, pedido de restituição ou compensação com Selic mais 1%. A revisão 4 só tem o campo `Ajuste_Periodo`, que não comporta isso.

(3) **Crédito financeiro ou presumido**: a redução vale 90% do crédito, "cancelando-se o valor não aproveitado", e **não alcança os créditos já escriturados ou com direito adquirido até 31/12/2025** (art. 10 e parágrafo único). O dicionário não guarda a data de corte nem o valor cancelado. Há também a regra do art. 6º (suspensão que é só diferimento não sofre redução).

**A dúvida que continua**: o texto diz R$ 5 milhões por ano-calendário para IRPJ e CSLL e R$ 1,25 milhão por trimestre, mas **não diz qual é o limite da CSLL em 2026**, já que ela só entra em 01/04/2026. A carga de R$ 3,75 milhões (três trimestres) segue como hipótese a confirmar com o contador.

O Anexo Único da IN 2.305 lista **34 gastos tributários que a redução não alcança** (um deles revogado), com o texto dado pela IN 2.307/2026. Proponho guardá-lo como catálogo parametrizável (D-N128).

A **LC 235/2026**, também enviada, só mexe no que a revisão 4 já trata em um ponto: o art. 11 reescreve o inciso V do § 8º do art. 4º da LC 224 (entidades sem fins lucrativos). O resto da lei (combustíveis, fertilizantes, etanol, Copa do Mundo Feminina e regras fiscais) não pede campo novo agora (seção 8).

Proposta: quatro decisões novas, **D-N125 a D-N128** (seção 5), com as perguntas na seção 6. Se todas forem aprovadas e consolidadas, o dicionário passa de 837 para **840 entidades** (3 novas) e 6 existentes são alteradas. Nada foi consolidado. Alberto respondeu as quatro decisões como recomendado; falta o "consolidar".

## 2. O que chegou

| Norma | Publicação | O que é | Situação |
|---|---|---|---|
| IN RFB nº 2.305 | 31/12/2025, DOU seção 1-A, p. 1 | Redução linear dos incentivos e benefícios de natureza tributária, financeira ou creditícia da União (arts. 1º a 19 e Anexo Único) | Lida inteira |
| IN RFB nº 2.306 | 23/01/2026, DOU seção 1, p. 26 | Altera a 2.305: reescreve os arts. 14 e 15 (lucro presumido) e revoga os incisos I e II do art. 15 | Lida inteira |
| IN RFB nº 2.307 | 20/02/2026 | Altera o Anexo Único da 2.305 (aparece só como "redação dada" na página; o texto da 2.307 em si não veio) | Anexo lido na redação atual; texto da norma não lido |
| LC nº 235 | 27/08/2026, DOU de 28/08/2026 | Renúncias de receita para o choque de energia; benefícios dos minerais críticos, fertilizantes e Copa do Mundo Feminina; altera a LC 214, a LC 221, a Lei 15.164 e, no art. 11, a LC 224 | Lida inteira (seção 8) |
| PDF "IN RFB nº 2305-2025" (upload) | Impresso em 02/01/2026 | Versão original da 2.305, antes da 2.306. Não é duplicata do texto atual | Lido; serve para registrar a regra que a 2.306 substituiu (seção 4.2) |
| IN RFB nº 2.345 | 23/09/2026, DOU seção 1-C, p. 4 | Substitui o Anexo III da IN RFB 2.119/2022 (Comprovante de Inscrição e de Situação Cadastral), para adequá-lo às alterações do CNPJ | Artigos lidos; o Anexo Único é um PDF que não abri |

A página da Receita traz a ressalva de que o texto "não substitui o publicado oficialmente". Para dado legal que vai à carga com a situação `validado`, o contador confere com o DOU, como a Fase 0 (seção 9) já manda.

## 3. IN 2.305 contra a redução do art. 4º (D-N120)

| Dispositivo | O que diz | Dicionário (revisão 4) | Resultado |
|---|---|---|---|
| Art. 2º | Nove tributos: PIS/Pasep, PIS/Pasep-Importação, Cofins, Cofins-Importação, IRPJ, CSLL, II, IPI e contribuição previdenciária do empregador | `Cad_Reducao_Beneficio_Federal` por tributo e regime (`importacao_servico` e `importacao_bem`) | Confere |
| Art. 2º, § 1º | Alcança os benefícios do demonstrativo de gastos tributários da LOA 2026 e os regimes do lucro presumido, REIQ, crédito presumido de IPI, crédito presumido de PIS/Cofins (oito leis), alíquota zero (Lei 10.925, art. 1º) e alíquota reduzida (art. 2º) | Sem carga ainda | Dá a lista de regimes para a carga inicial; a carga por produto continua dependendo da Portaria MF 3.278/2025 |
| Art. 3º | IRPJ e Imposto de Importação desde 01/01/2026; demais tributos desde 01/04/2026 | Vigência por linha de parâmetro | Confere |
| Art. 4º | Sistema padrão: IRPJ e CSLL pelo lucro real sem benefícios; IPI pela Tipi sem as reduções das notas complementares; PIS/Cofins 0,65 e 3 (cumulativo), 1,65 e 7,6 (não cumulativo); importação de serviços 1,65 e 7,6; importação de bens 2,1 e 9,65; II pela TEC; contribuição patronal sobre a remuneração total | `Aliquota_Sistema_Padrao` | Confere; as alíquotas de importação e do não cumulativo entram na carga (a descrição do campo só cita o cumulativo) |
| Art. 5º | Redução implementada cumulativamente, nos Capítulos II a X | Uma linha de redução por decisão (`Mov_Decisao_Motor.ID_Reducao_Beneficio`) | Dúvida: produto com mais de uma forma de benefício precisa de ordem de aplicação; fica para o motor de regras |
| Art. 6º | Não se aplica à suspensão que seja só diferimento temporal | Não modelado | **Ajuste** (D-N127) |
| Art. 7º | Isenção e alíquota zero: 10% da alíquota padrão; § 1º: alíquotas assim criadas não podem ser alteradas pelo Executivo (art. 153, § 1º); § 2º: o adquirente não ganha o crédito que a lei já vedava | `Percentual_Aliquota_Padrao_Devido` = 10 e `Credito_Adquirente` | Confere |
| Art. 8º | Alíquota reduzida: 90% da reduzida mais 10% da padrão | `Percentual_Beneficio_Mantido` = 90 e `Percentual_Aliquota_Padrao_Devido` = 10 | Confere |
| Art. 9º | Redução de base: 90% da redução | `Percentual_Beneficio_Mantido` = 90 | Confere |
| Art. 10 | Crédito financeiro, tributário, presumido ou fictício: aproveitamento limitado a 90%, cancelando-se o que não for aproveitado. Não vale para o crédito já escriturado ou com direito adquirido até 31/12/2025 | 90 em `Percentual_Beneficio_Mantido`; sem data de corte e sem valor cancelado | **Ajuste** (D-N127) |
| Art. 11 | Redução de tributo devido: 90% da redução | `Percentual_Beneficio_Mantido` = 90 | Confere |
| Art. 12 | Regimes opcionais com percentual da receita bruta: elevação de 10% **do percentual** | `Percentual_Acrescimo` = 10 | Confere; a descrição passa a dizer "10% do percentual (4 vira 4,4)", não 10 pontos percentuais |
| Art. 13 | Base presumida: acréscimo de 10% nos percentuais (8 vira 8,8) | `Percentual_Acrescimo` = 10 | Confere |
| Art. 16, I a XIII | As 13 exceções | `excecao_reducao_lc224`, 13 valores | Confere uma a uma. Detalhe do inciso IV: condição onerosa é "exclusivamente" investimento em projeto aprovado pelo Executivo federal até 31/12/2025; o inciso V cita as Leis 9.790/1999 e 9.637/1998 |
| Art. 17 e Anexo Único | Lista dos gastos tributários que a redução não alcança (34 itens na redação da IN 2.307) | Só o domínio das 13 exceções | **Novo** (D-N128) |
| Art. 18 | Canal prioritário "Receita Soluciona" | Nada a modelar | Só informação |

## 4. Lucro presumido: arts. 14 e 15 pela IN 2.306 (D-N118 e D-N119)

| Dispositivo | O que diz | Dicionário (revisão 4) | Resultado |
|---|---|---|---|
| Art. 14 | Acréscimo de 10% nos percentuais de presunção do IRPJ e da CSLL | `Cad_Presuncao_Acrescimo` por imposto | Confere |
| Art. 15, caput | Só incide sobre a parcela da receita bruta total acima de R$ 5.000.000 no ano-calendário | `Limite_Receita_Anual` | Confere para o IRPJ |
| Art. 15, § 1º | O limite é distribuído proporcionalmente entre os trimestres, com ajuste nos trimestres seguintes; o acréscimo é proporcional à receita de cada atividade | `Cad_Presuncao_Acrescimo_Periodo` e `Mov_Apuracao_Presuncao_Atividade` | Confere |
| Art. 15, § 2º | O limite proporcional é **R$ 1.250.000 por trimestre**, verificado sobre a receita bruta do próprio trimestre | `Limite_Base_Periodo` (limite anual vezes a proporção) | Confere no resultado; a carga da proporção é 25% por trimestre. Proponho guardar também o limite trimestral em `Cad_Presuncao_Acrescimo` |
| Art. 15, § 3º | No trimestre acima do limite proporcional, o percentual acrescido de 10% incide sobre a parcela excedente | `Receita_Faixa_Padrao` e `Receita_Faixa_Majorada` | Confere |
| Art. 15, § 4º | No trimestre abaixo do limite, a diferença serve para os trimestres seguintes do mesmo ano | `Saldo_Limite_Periodo_Anterior`, que eu tinha deixado provisório e vazio | **Confirmado**: sai o "provisório" e o campo passa a ser calculado |
| Art. 15, § 5º | No último trimestre, verifica-se o limite anual sobre a receita acumulada, em três cenários (seção 5) | Só `Ajuste_Periodo` | **Insuficiente** (D-N126) |
| Art. 15, § 6º | Atividades diversificadas: proporção da receita de cada atividade na receita total do trimestre | `Mov_Apuracao_Presuncao_Atividade` | Confere |
| Art. 15, §§ 7º e 8º | O imposto recalculado a maior que o do último trimestre pode ser restituído ou compensado, com Selic e 1% no mês da disponibilização ou da declaração de compensação; juros desde o mês seguinte ao do último trimestre | Nada (existe `Mov_Perdcomp`, sem ligação com a apuração) | **Novo** (D-N126) |
| Art. 15, § 9º | Início ou encerramento de atividade no ano: limite anual proporcional ao **número de trimestres** em atividade vezes R$ 1.250.000 | `Meses_Em_Atividade_No_Ano` | **Ajuste** (D-N125): vira `Trimestres_Em_Atividade` |
| Art. 3º, II | CSLL desde 01/04/2026 | Linha própria por imposto e vigência | Confere |
| CSLL em 2026 | A IN não traz um limite anual específico para a CSLL em 2026 | R$ 3.750.000 (três trimestres de R$ 1,25 milhão), provisório | **Continua provisório**: confirmar com o contador |

### 4.1 Os três cenários do ajuste anual (art. 15, § 5º)

No último trimestre, a pessoa jurídica compara a receita bruta acumulada do ano com o limite anual, e o resultado cai em um de três casos.

**Cenário I: receita acumulada abaixo do limite anual.** Não incide acréscimo no último trimestre. A empresa pode recalcular o IRPJ e a CSLL dos trimestres em que o acréscimo foi aplicado, sem o acréscimo, apurar a diferença para o que já foi pago e deduzi-la do que é devido no último trimestre.

**Cenário II: receita acumulada acima do limite anual, mas a parcela excedente do ano é menor que a soma das parcelas excedentes dos trimestres anteriores.** Também não incide acréscimo no último trimestre. A empresa pode recalcular os trimestres anteriores: para cada trimestre em que o limite proporcional foi excedido, calcula a razão entre a parcela excedente dele e a soma das parcelas excedentes dos trimestres anteriores ao último; multiplica a razão pela parcela da receita acumulada que excede o limite anual; refaz o cálculo com esse valor como parcela excedente do trimestre; e deduz a diferença no último trimestre.

**Cenário III: receita acumulada acima do limite anual e parcela excedente do ano maior que a soma das parcelas excedentes dos trimestres anteriores.** A parcela excedente do último trimestre fica limitada à diferença entre o excedente do ano e a soma dos excedentes dos trimestres anteriores.

Se o imposto recalculado passar do imposto apurado no último trimestre, a sobra pode ser restituída ou compensada (§ 7º), com juros pela Selic acumulada e 1% no mês da disponibilização ou da declaração de compensação (§ 8º).

### 4.2 A regra original, que a IN 2.306 substituiu

O PDF enviado por Alberto traz a IN 2.305 como foi publicada em 31/12/2025 e mostra o que mudou. Na redação original, o limite de R$ 5 milhões era verificado a cada trimestre sobre a receita bruta **acumulada no ano** (art. 15, § 1º), e nos trimestres seguintes ao da superação o acréscimo de 10% incidia sobre a **totalidade** da receita de cada trimestre (§ 2º); as atividades diversificadas rateavam a parcela excedente pela receita de cada atividade (§§ 3º e 4º). A IN 2.306, de 22/01/2026, trocou isso pelo limite de R$ 1,25 milhão por trimestre, com saldo para os trimestres seguintes e ajuste no último trimestre. Como a 2.306 saiu antes do fim do primeiro trimestre de 2026, o texto original não chegou a governar uma apuração trimestral fechada. Fica o registro do histórico: a redação original valeu de 31/12/2025 a 22/01/2026.

## 5. Ajustes propostos (D-N125 a D-N128)

**D-N125. Limite trimestral e proporção por trimestres** (altera 2 entidades, sem entidade nova).

| Entidade | Mudança |
|---|---|
| `Mov_Apuracao_Presuncao_Limite` | `Meses_Em_Atividade_No_Ano` vira `Trimestres_Em_Atividade` (número; sem efeito para quem atuou o ano todo). A descrição de `Limite_Base_Periodo` passa a dizer: R$ 1.250.000 por trimestre (IN RFB 2.305, art. 15, § 2º, na redação da 2.306), e o limite anual do início ou encerramento de atividade é R$ 1.250.000 vezes os trimestres em atividade (§ 9º). `Saldo_Limite_Periodo_Anterior` perde o "provisório": é a diferença não usada em trimestre anterior do mesmo ano (§ 4º) |
| `Cad_Presuncao_Acrescimo` | Campo novo `Limite_Receita_Trimestral` (número, opcional): 1.250.000 na carga do IRPJ e, provisório, também na da CSLL. `Limite_Receita_Anual` mantém 5.000.000 (IRPJ) e a hipótese de 3.750.000 para a CSLL em 2026, ainda provisória |

**D-N126. Ajuste anual do último trimestre** (2 entidades novas e 1 campo novo).

`Mov_Apuracao_Presuncao_Ajuste_Anual`: uma linha por empresa, imposto (IRPJ ou CSLL) e ano-calendário.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Apuracao_Presuncao_Ajuste` | identificador | Chave primária |
| `ID_Empresa` | referência (Cad_Empresa) | A pessoa jurídica |
| `ID_Imposto` | referência (Cad_Imposto) | IRPJ ou CSLL |
| `Ano_Calendario` | número | O ano do ajuste |
| `ID_Apuracao_Ultimo_Trimestre` | referência (Mov_Apuracao_Irpj_Csll) | A apuração do último trimestre, onde a dedução entra |
| `Cenario_Ajuste` | enumeração {receita_abaixo_do_limite_anual, excedente_menor_que_soma_dos_trimestres, excedente_maior_que_soma_dos_trimestres} | Os incisos I, II e III do § 5º |
| `Receita_Bruta_Acumulada_Ano` | número | Receita bruta acumulada do ano-calendário |
| `Limite_Anual_Aplicado` | número | O limite anual do ano (R$ 5 milhões, ou proporcional aos trimestres em atividade) |
| `Parcela_Excedente_Ano` | número | O que a receita acumulada passa do limite anual |
| `Soma_Excedentes_Trimestres_Anteriores` | número | Soma das parcelas excedentes dos trimestres anteriores ao último |
| `Parcela_Excedente_Ultimo_Trimestre` | número | No cenário III, limitada à diferença do § 5º, III |
| `Imposto_Apurado_Anteriormente` | número | Soma do imposto dos trimestres com o acréscimo aplicado |
| `Imposto_Recalculado` | número | Soma do imposto recalculado |
| `Diferenca_Apurada` | número | Apurado menos recalculado |
| `Valor_Deduzido_Ultimo_Trimestre` | número | O que foi deduzido do imposto do último trimestre |
| `Excedente_Restituivel` | número, opcional | O que sobra quando o recalculado passa do imposto do último trimestre (§ 7º) |
| `ID_Perdcomp` | referência (Mov_Perdcomp, opcional) | O pedido de restituição ou a compensação |
| `Mes_Inicio_Juros` | data, opcional | Mês seguinte ao do último trimestre (§ 8º) |
| `Situacao` | enumeração {calculado, confirmado} | Confirmado depois da revisão do contador |

`Mov_Apuracao_Presuncao_Ajuste_Trimestre`: uma linha por trimestre recalculado.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Apuracao_Presuncao_Ajuste_Trim` | identificador | Chave primária |
| `ID_Apuracao_Presuncao_Ajuste` | referência (Mov_Apuracao_Presuncao_Ajuste_Anual) | O ajuste |
| `ID_Apuracao_Irpj` | referência (Mov_Apuracao_Irpj_Csll) | O trimestre recalculado |
| `Parcela_Excedente_Trimestre` | número | A parcela que excedeu o limite proporcional naquele trimestre |
| `Razao_Excedente` | número, opcional | Cenário II: parcela excedente do trimestre dividida pela soma dos excedentes dos trimestres anteriores ao último |
| `Parcela_Excedente_Recalculada` | número | Cenário II: razão vezes a parcela do ano que excede o limite anual; no cenário I, zero |
| `Imposto_Apurado_Trimestre` | número | O imposto do trimestre, como apurado |
| `Imposto_Recalculado_Trimestre` | número | O imposto do trimestre depois do recálculo |
| `Diferenca_Trimestre` | número | Apurado menos recalculado |

Em `Mov_Apuracao_Presuncao_Limite` entra o campo `ID_Apuracao_Presuncao_Ajuste` (referência opcional, só no último trimestre), no lugar do `Ajuste_Periodo`, que sai.

**D-N127. Crédito reduzido, corte de 31/12/2025 e suspensão** (altera 3 entidades e 1 domínio).

| Entidade | Mudança |
|---|---|
| `Cad_Reducao_Beneficio_Federal` | Campo novo `Data_Corte_Credito_Escriturado` (data, opcional): 31/12/2025 na forma `credito_presumido_ou_financeiro` (art. 10, parágrafo único: crédito escriturado ou com direito adquirido até essa data não é reduzido). Descrições de `Percentual_Acrescimo` ("10% do percentual: 4 vira 4,4") e de `Aliquota_Sistema_Padrao` (carga do não cumulativo e da importação: 1,65 e 7,6; 2,1 e 9,65) corrigidas |
| `Mov_Credito_Fiscal` | Campos novos `ID_Reducao_Beneficio` (referência opcional) e `Valor_Cancelado_Reducao` (número, opcional): a parte dos 10% que não pode ser aproveitada e é cancelada |
| `Cad_Classe_Sistema` | Valor novo no domínio `excecao_reducao_lc224`: `suspensao_apenas_diferimento` (IN 2.305, art. 6º) |
| `Cad_Reducao_Beneficio_Federal` (texto) | A descrição do domínio registra que a condição onerosa do inciso IV é, exclusivamente, o investimento em projeto aprovado pelo Executivo federal até 31/12/2025 |

**D-N128. Catálogo dos gastos tributários não alcançados** (1 entidade nova e 1 campo novo).

`Cad_Gasto_Tributario_Nao_Reduzido`, com vigência (a IN 2.307 já mudou o Anexo e outras podem mudar): uma linha por item do Anexo Único da IN 2.305. Carga de 34 itens (33 vigentes e o item 26 revogado).

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Gasto_Tributario` | identificador | Chave primária |
| `ID_Gasto_Tributario_Versao` | identificador da versão | Padrão de vigência da Fase 0, seção 2 |
| `Numero_Item` | número | O item no Anexo Único (identidade) |
| `Grupo` | texto | O grupo do Anexo (por exemplo, Minha Casa, Minha Vida; Padis; Zona Franca de Manaus) |
| `Descricao` | texto | A descrição do benefício |
| `Fundamento_Legal` | texto | A lei do benefício |
| `ID_Imposto` | referência (Cad_Imposto, opcional) | O tributo, quando o item trata de um só |
| `Situacao_Item` | enumeração {vigente, revogado} | O item 26 está revogado |
| `Fonte_Normativa` | texto | IN RFB 2.305, Anexo Único, na redação da IN RFB 2.307/2026 |
| `Situacao_Dado` e `ID_Instancia_Aprovacao` | padrão da Fase 0, seção 9 | A carga entra provisória |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | padrão da Fase 0, seção 2 | Janela de vigência |

Campo novo em `Cad_Beneficio_Fiscal_Pis_Cofins`: `ID_Gasto_Tributario` (referência opcional), para apontar o item do Anexo quando o benefício não é reduzido. Convive com `ID_Excecao_Reducao`, que cobre as 13 exceções do art. 16.

### 5.1 Impacto, se consolidado

| Item | Quantidade |
|---|---|
| Entidades novas | 3: `Mov_Apuracao_Presuncao_Ajuste_Anual`, `Mov_Apuracao_Presuncao_Ajuste_Trimestre` e `Cad_Gasto_Tributario_Nao_Reduzido` |
| Total de entidades | 837 mais 3, ou **840** |
| Entidades alteradas | 6: `Mov_Apuracao_Presuncao_Limite`, `Cad_Presuncao_Acrescimo`, `Cad_Reducao_Beneficio_Federal`, `Mov_Credito_Fiscal`, `Cad_Classe_Sistema` (valor novo e descrição do domínio do art. 16) e `Cad_Beneficio_Fiscal_Pis_Cofins` |
| Campo que sai | `Ajuste_Periodo` de `Mov_Apuracao_Presuncao_Limite` (substituído por `ID_Apuracao_Presuncao_Ajuste`) |
| Domínio | 1 valor novo em `excecao_reducao_lc224` (14 valores no total) |

A contagem final de campos e de chaves estrangeiras fica para a consolidação, depois da regeneração do modelo e da auditoria.

## 6. Perguntas

| Id | Pergunta | Recomendação | Resposta de Alberto (12/10/2026) |
|---|---|---|---|
| D-N125 | Aplicar o limite trimestral de R$ 1,25 milhão e a proporção por trimestres em atividade? | Sim | Como recomendado |
| D-N126 | Modelar agora o ajuste anual do último trimestre (duas entidades novas)? | Sim: o recálculo mexe em imposto já pago e precisa de rastro | Duas entidades novas |
| D-N127 | Guardar a data de corte do crédito, o valor cancelado e a regra da suspensão? | Sim | Como recomendado |
| D-N128 | Guardar o Anexo Único como catálogo parametrizável (34 itens)? | Sim: a lista mudou uma vez (IN 2.307) e é regra legal | Incluir o catálogo |

**Para o contador (não para Alberto):** qual é o limite anual da CSLL em 2026, dado que ela só entra em 01/04/2026? A carga atual (R$ 3.750.000) é hipótese.

## 7. IN RFB 2.345/2026 (comprovante do CNPJ)

A norma tem dois artigos: o primeiro substitui o Anexo III da IN RFB 2.119/2022, que é o modelo do Comprovante de Inscrição e de Situação Cadastral, pelo Anexo Único da própria 2.345; o segundo põe a norma em vigor na data da publicação (23/09/2026). O preâmbulo cita a Portaria MF 220/2026, o art. 59 da LC 214/2025 e os arts. 104 e 105 do Decreto 12.955/2026. A página diz que a alteração adapta o comprovante "às alterações promovidas no CNPJ", o que combina com o CNPJ alfanumérico (documento 50), **mas não li o anexo**, que é um PDF (`Anexo Único.pdf`). Sem ele não sei quais campos novos o comprovante traz, nem se algum precisa entrar em `Cad_Participante` ou nas entidades que guardam a situação cadastral. Para abrir o anexo preciso da sua autorização para baixar o arquivo (nome: Anexo Único.pdf; origem: página da IN 2.345 no portal Normas da Receita; tamanho: não informado na página).

## 8. LC 235/2026

A lei tem 17 artigos e a maior parte não toca o dicionário. **Art. 11**: dá nova redação ao inciso V do § 8º do art. 4º da LC 224, que passa a falar em incentivos ou benefícios fruídos por pessoa jurídica sem fins lucrativos "previstos no art. 15 da Lei nº 9.532, de 10 de dezembro de 1997, e no art. 13, inciso IV, e art. 14, inciso X, da Medida Provisória nº 2.158-35". A revisão 4 já registrou, na descrição do domínio, que o texto do inciso V vem da redação da LC 235. Duas observações: a IN 2.305, art. 16, V, ainda cita as Leis 9.790/1999 e 9.637/1998, e o item 34 do Anexo (redação da IN 2.307) cita o art. 15 da Lei 9.532, o que combina com a LC 235; a IN parece não ter sido ajustada ao art. 11 da lei (a página não mostra alteração do art. 16). A descrição do valor no domínio passa a citar a LC 235, art. 11 (texto, sem decisão).

Outros dispositivos, sem campo novo agora: o art. 1º afasta em 2026 o art. 5º da LC 224 e regras da LRF e da LDO para os atos da lei; os arts. 2º a 4º tratam de renúncias nos combustíveis e de subvenção ao etanol hidratado (R$ 1,2 bilhão, pagamento em até 30 dias, juros pela Selic); o art. 5º permite aos produtores de etanol (e cooperativas) compensar saldos credores de PIS/Pasep e Cofins até R$ 750 milhões em 2026, com pedido de habilitação, e em 2027 se não for possível em 2026; os arts. 7º a 9º criam crédito fiscal para projetos de fertilizantes (até 20% do dispêndio, R$ 1 bilhão por ano de 2027 a 2031, com multa de até 20% por descumprimento); o art. 10 afasta o AFRMM de 2027 a 2031 para esses projetos; o art. 6º altera os arts. 82 e 174 da LC 214 (exportadoras e carga tributária dos combustíveis de março a junho de 2026). Se algum cliente for produtor de etanol, de fertilizantes ou de combustíveis, avise e eu desenho a habilitação e a compensação.

## 9. O que continua faltando (do documento 51)

| Material | Situação |
|---|---|
| IN RFB 2.305/2025 e 2.306/2026 | **Chegaram** (este documento) |
| Decreto 12.808/2025 e Portaria MF 3.278/2025 | Faltam: a carga da redução por produto depende deles |
| LC 235/2026 | **Chegou** (seção 8): só o art. 11 toca o dicionário |
| Texto anterior do art. 3º da Lei 7.689 e art. 1º, § 1º, da LC 105 | Falta: alíquotas de CSLL anteriores a 01/04/2026 e descrição dos incisos |
| Valores trimestrais da TJLP e IN RFB 1.700, art. 75 | Falta: JCP (data dos saldos e divisor do ano) |
| IN RFB 1.037 atual e saída dos Emirados Árabes Unidos | Falta: lista de jurisdições |
| Limite anual da CSLL em 2026 | Pergunta ao contador (seção 6) |

## 10. Fontes e verificação

Fontes: páginas do portal Normas da Receita Federal (consulta externa, textos multivigentes) das INs RFB 2.345 (item 153688), 2.305 (item 148694) e 2.306 (item 148959), abertas em 12/10/2026 pelo navegador do aplicativo, porque o leitor comum de páginas não vê o texto (a página é montada por JavaScript); o PDF da IN 2.305 original que Alberto enviou; e a página da LC 235/2026 no Planalto, também aberta pelo navegador do aplicativo.

**Conferido por mim.** Li os arts. 1º a 19 da IN 2.305 e o Anexo Único (34 itens na redação da IN 2.307; a página traz também a redação original, de 31 itens), o texto integral da IN 2.306 e os dois artigos da IN 2.345. Comparei cada dispositivo com os campos e as descrições da revisão 4 (documentos 10 e 52).

**Não verificado.** O texto da IN 2.307 em si (só vi o Anexo na redação que ela deu); o Anexo Único da IN 2.345 (PDF); o Decreto 12.808/2025 e a Portaria MF 3.278/2025; o texto da LC 235 publicado no DOU de 28/08/2026 (li o do Planalto, que traz a mesma ressalva); o resultado do cálculo do ajuste anual em um caso numérico (não testei os três cenários com valores). O texto do portal não substitui o publicado no DOU.

# Origem: documento 54

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Lei 7.689 art. 3º, LC 105 art. 1º e Lei 15.525/2026: Leitura e Cruzamento — Documento 54

*Conferência do texto sobre as alíquotas da CSLL que Alberto colou em 12/10/2026 contra o texto consolidado da Lei nº 7.689/1988 e da Lei Complementar nº 105/2001 (Planalto), com o que isso muda na revisão 4 do dicionário (837 entidades) e na proposta da revisão 5 (documento 53). Achado novo: a Lei nº 15.525, de 28/09/2026, que fixa a CSLL das resseguradoras locais. Documento de proposta e controle: nada foi alterado no dicionário. O dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 13/10/2026: as decisões D-N129 (limite de compensação de prejuízos e resseguradora local), respondidas por Alberto, foram aplicadas no dicionário na revisão 5 (documento 58; 846 entidades). Os totais e as contagens deste documento valem para a data em que foi escrito; o que continua provisório está na seção 8 do documento 58.*

## 1. Resumo

O texto que você colou **confere quase inteiro** com o dicionário: o domínio `segmento_contribuinte_csll` da revisão 4 tem os mesmos cinco grupos, os mesmos incisos da LC 105 e as mesmas alíquotas e datas (15%; 20%; 12% e depois 15%; 17,5% e depois 20%; 9% para as demais). A distinção entre o IRRF de 17,5% sobre JCP (art. 8º da LC 224) e a CSLL de 17,5% também já estava registrada. Isso fecha a pendência "texto anterior do art. 3º da Lei 7.689 e art. 1º, § 1º, da LC 105" do documento 51, com uma ressalva sobre a MP 1.303/2025 (seção 3).

Conferi o texto contra o Planalto e achei **três diferenças**, que explico na seção 2. A mais importante: o art. 3º da Lei 7.689 já está em uma redação **posterior à LC 224**, dada pela **Lei 15.525, de 28/09/2026**, que cria o inciso V (**9% para as sociedades resseguradoras locais**, a partir de 01/01/2027) e tira essas sociedades do inciso I (15%). O texto colado e a revisão 4 não têm isso.

A Lei 15.525 pede uma decisão nova, **D-N129** (seção 5): um sexto grupo no domínio de segmentos, mais um parâmetro de compensação de prejuízos (o limite de 30% hoje está escrito na descrição de um campo, e a lei afasta o limite para as resseguradoras) e a isenção do adicional do IRPJ a partir de 2030. As alíquotas da CSLL anteriores a 01/04/2026 saem do histórico do próprio art. 3º (seção 3).

## 2. O texto colado contra o Planalto

| Ponto | Texto colado | Planalto (Lei 7.689, art. 3º, e LC 105, art. 1º, § 1º) | Efeito |
|---|---|---|---|
| Inciso I (15%) | Seguros privados e incisos II, III, V, VI, VII, IX e X da LC 105 | Confere com a redação da LC 224, mas o texto vigente é o da **Lei 15.525/2026**: "seguros privados, ressalvado o disposto no inciso V" e os mesmos incisos da LC 105 | A ressalva do inciso V é nova |
| Inciso II-A (20%) | "Instituições financeiras em sentido amplo, como bancos comerciais, bancos de investimento, caixas econômicas, cooperativas de crédito, corretoras, distribuidoras e arrendamento mercantil" | O inciso I do § 1º do art. 1º da LC 105 é só "os bancos de qualquer espécie". Corretoras (III), distribuidoras (II), arrendamento (VII) e cooperativas de crédito (IX) estão no inciso I do art. 3º, a 15% | A descrição do texto colado está errada nesse trecho; o domínio da revisão 4 (`bancos_lc105_i`, 20%) está certo |
| Inciso II-C (17,5%) | "Seguradoras de resseguro, resseguradoras e capitalização" | Inciso IV do § 1º do art. 1º da LC 105 (**sociedades de crédito, financiamento e investimentos**) e as pessoas jurídicas de capitalização | O grupo de 17,5% não é de resseguradoras. O domínio da revisão 4 (`lc105_iv_e_capitalizacao`) está certo |
| Inciso II-B (12% e depois 15%) | Instituições de pagamento e incisos VIII, XI, XII e XIII | Confere. Incisos: VIII administradoras de mercado de balcão organizado, XI bolsas, XII entidades de liquidação e compensação, XIII outras sociedades assim consideradas pelo CMN | Confere |
| Inciso II (9%) | Demais pessoas jurídicas, incluindo entidades sem fins lucrativos tributadas | O inciso do 9% é o II; o inciso V (resseguradoras locais) é novo e também tem 9% | Falta o inciso V |
| IRRF do JCP | 17,5% pelo art. 8º da LC 224, art. 9º, § 2º, da Lei 9.249 | Confere com o documento 51 e com `Cad_Distribuicao_Lucro_Parametro` | Confere |

Na LC 105, art. 1º, § 1º, os incisos são: I bancos de qualquer espécie; II distribuidoras de valores mobiliários; III corretoras de câmbio e de valores mobiliários; IV sociedades de crédito, financiamento e investimentos; V sociedades de crédito imobiliário; VI administradoras de cartões de crédito; VII sociedades de arrendamento mercantil; VIII administradoras de mercado de balcão organizado; IX cooperativas de crédito; X associações de poupança e empréstimo; XI bolsas de valores, de mercadorias e de futuros; XII entidades de liquidação e compensação; e XIII outras sociedades que o Conselho Monetário Nacional considere instituições financeiras. Isso completa a descrição dos incisos que a revisão 4 deixou "a conferir".

## 3. Alíquotas da CSLL por grupo e por data

A tabela junta o que o Planalto mostra. A coluna "até 31/03/2026" vem do histórico do art. 3º (redação da Lei 14.183/2021, que vigorou de 01/01/2022 até a LC 224, art. 7º, em vigor desde 01/04/2026).

| Grupo (domínio da revisão 4) | Até 31/03/2026 | 01/04/2026 a 31/12/2026 | 2027 | A partir de 01/01/2028 |
|---|---|---|---|---|
| `seguros_e_lc105_ii_iii_v_vi_vii_ix_x` | 15% | 15% | 15% | 15% |
| `bancos_lc105_i` | 20% | 20% | 20% | 20% |
| `pagamento_e_lc105_viii_xi_xii_xiii` | 9% (eram "demais") | 12% | 12% | 15% |
| `lc105_iv_e_capitalizacao` | 15% | 17,5% | 17,5% | 20% |
| Demais pessoas jurídicas (vazio) | 9% | 9% | 9% | 9% |
| Resseguradora local (**novo**, Lei 15.525) | 15% se for tratada como seguro privado (a confirmar) | 15% (idem) | **9%** | 9% |

**Ressalva sobre a MP 1.303/2025.** O histórico do art. 3º mostra uma redação dada pela Medida Provisória 1.303/2025 (15% para seguros privados, instituições de pagamento e incisos II, III e V a XIII da LC 105; 20% para os incisos I e IV e capitalização), marcada "vigência encerrada". O Planalto não diz se ela chegou a produzir efeitos antes de perder a vigência. A carga abaixo parte do princípio de que não produziu; **o contador confirma**.

A carga entra como `provisorio`, com a Fase 0 (seção 9). Antes de 01/04/2026 a CSLL dessas empresas também depende do período de apuração (trimestral ou anual), o que `Cad_Aliquota` já separa por vigência.

## 4. Lei 15.525, de 28/09/2026

A Lei 15.525 (DOU de 29/09/2026) tem seis artigos e trata das **sociedades resseguradoras locais** (art. 4º, I, da LC 126/2007, que não li):

| Artigo | O que faz | Efeitos a partir de |
|---|---|---|
| 2º | Reescreve o art. 3º da Lei 7.689: inciso I (15%) ressalva o inciso V e acrescenta o **inciso V: 9% para as resseguradoras locais** | 01/01/2027 |
| 3º | Acrescenta o § 5º ao art. 3º da Lei 9.249: o adicional do IRPJ (§ 1º) não se aplica às resseguradoras locais | 01/01/2030 |
| 4º | Acrescenta o § 5º ao art. 2º da Lei 9.430: o § 2º não se aplica às resseguradoras locais (adicional na estimativa mensal) | 01/01/2030 |
| 5º | O limite de 30% da compensação de prejuízos fiscais e bases negativas da CSLL (Lei 8.981, arts. 42 e 58; Lei 9.065, arts. 15 e 16) **não se aplica** ao que não tiver sido compensado em 3 anos desde a apuração; vale também para prejuízos anteriores à lei e ainda não compensados (parágrafo único) | 01/01/2027 |
| 6º | Vigência: publicação; arts. 2º e 5º em 01/01/2027; arts. 3º e 4º em 01/01/2030 | |

## 5. Proposta D-N129 (resseguradora local)

Ela é pequena, mas toca um ponto que o dicionário deixou fixo no texto: o limite de 30% da compensação de prejuízos.

**Grupo novo em `segmento_contribuinte_csll`.** Valor `resseguradora_local_lc126` (9% desde 01/01/2027). Não muda estrutura: `Cad_Aliquota.ID_Segmento_Contribuinte` e `Cad_Empresa_Perfil_Fiscal.ID_Segmento_Csll` já apontam para o domínio. As descrições dos dois campos passam a dizer que o domínio vale também para o adicional do IRPJ e para o limite de compensação.

**Parâmetro novo `Cad_Compensacao_Prejuizo_Parametro` (com vigência).** Uma linha por imposto, grupo e vigência.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Compensacao_Prejuizo` | identificador | Chave primária |
| `ID_Compensacao_Prejuizo_Versao` | identificador da versão | Padrão de vigência da Fase 0, seção 2 |
| `ID_Imposto` | referência (Cad_Imposto) | IRPJ ou CSLL (identidade) |
| `ID_Segmento_Contribuinte` | referência (Cad_Classe_Sistema, domínio = segmento_contribuinte_csll, opcional) | Vazio vale para as demais (identidade) |
| `Percentual_Limite_Lucro` | número, opcional | 30 na carga das demais; vazio quando não há limite |
| `Prazo_Anos_Sem_Limite` | número, opcional | 3 para a resseguradora local: o prejuízo não compensado em 3 anos fica sem o limite (Lei 15.525, art. 5º) |
| `Aplica_A_Prejuizos_Anteriores` | booleano | Verdadeiro na linha da resseguradora (parágrafo único do art. 5º) |
| `Fundamento_Legal` | texto | Lei 8.981, arts. 42 e 58; Lei 9.065, arts. 15 e 16; Lei 15.525, art. 5º |
| `Situacao_Dado` e `ID_Instancia_Aprovacao` | padrão da Fase 0, seção 9 | A carga entra provisória |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | padrão da Fase 0, seção 2 | Janela de vigência |

**Texto que muda.** `Mov_Apuracao_Irpj_Csll_Item.Valor_Compensacao_Prejuizo` deixa de dizer "limitada a 30% do lucro no Lucro Real" e passa a dizer que o limite vem do parâmetro. **Adicional do IRPJ:** a isenção da resseguradora local desde 01/01/2030 entra como linha de `Cad_Aliquota` do adicional com alíquota zero para o grupo, sem estrutura nova.

**Carga das alíquotas anteriores a 01/04/2026:** as linhas de `Cad_Aliquota` por grupo da seção 3, provisórias.

**Impacto, se consolidado junto com a revisão 5 do documento 53:**

| Item | Quantidade |
|---|---|
| Entidade nova | 1: `Cad_Compensacao_Prejuizo_Parametro` (as 3 do documento 53 e esta somam 4) |
| Total de entidades | 837 mais 4, ou **841** |
| Entidades alteradas por D-N129 | 3, só em descrição: `Cad_Aliquota`, `Cad_Empresa_Perfil_Fiscal` e `Mov_Apuracao_Irpj_Csll_Item`; `Cad_Classe_Sistema` ganha o 6º valor (já está entre as 6 do documento 53). Total da revisão 5: 9 |
| Domínio | `segmento_contribuinte_csll` passa a ter 6 valores |

## 6. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| D-N129 (a) | Incluir o grupo "resseguradora local" no domínio de segmentos (9% desde 2027)? | Sim: o ERP não limita o tipo de cliente |
| D-N129 (b) | Criar o parâmetro de compensação de prejuízos (hoje o 30% está no texto de um campo) e a linha do adicional do IRPJ da resseguradora em 2030? | Sim: o limite de 30% é regra legal e a lei já abre uma exceção |
| D-N129 (c) | Carregar as alíquotas da CSLL anteriores a 01/04/2026 (15%, 20%, 9%, 15%) como provisórias? | Sim, provisórias, com a ressalva da MP 1.303/2025 para o contador |

**Respostas de Alberto (12/10/2026):** D-N129 (a) incluir o grupo; (b) criar o parâmetro; (c) carregar como provisórias. Nada foi consolidado: o dicionário segue com 837 entidades e a revisão 5 (841 entidades, 9 alteradas, com D-N125 a D-N129) espera o "consolidar" de Alberto.

**Para o contador (não para Alberto):** a MP 1.303/2025 produziu efeitos sobre a CSLL antes de perder a vigência? A resseguradora local era tratada como seguro privado (15%) até 31/12/2026?

## 7. Fontes e verificação

Fontes: texto consolidado da Lei nº 7.689/1988 (Planalto, com o histórico das redações), Lei Complementar nº 105/2001 (art. 1º, § 1º) e Lei nº 15.525/2026, abertos em 12/10/2026 pelo navegador do aplicativo; o texto que Alberto colou (sem indicação de fonte).

**Conferido por mim.** Li o art. 3º da Lei 7.689 com todas as redações anteriores, o § 1º do art. 1º da LC 105 e a Lei 15.525 inteira, e comparei com o domínio `segmento_contribuinte_csll`, com `Cad_Aliquota` e com o documento 51.

**Não verificado.** A LC 126/2007 (art. 4º, I: quem é "sociedade resseguradora local"); os dispositivos da Lei 9.249 (art. 3º, § 1º) e da Lei 9.430 (art. 2º, § 2º) tal como estão hoje, e as Leis 8.981 e 9.065 (li só as remissões); a regra de aplicação da CSLL anual versus trimestral por grupo; a MP 1.303/2025 em si. O texto do Planalto não substitui o publicado no DOU de 29/09/2026.

# Origem: documento 56

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Anexo Único da IN RFB 2.345/2026 e Decreto 12.808/2025: Leitura e Cruzamento — Documento 56

*Os materiais que Alberto autorizou baixar ou enviou em 12/10/2026 (o terceiro, a Portaria MF 3.278/2025, está na seção 8): o "Anexo Único.pdf" da IN RFB nº 2.345/2026 (modelos do Comprovante de Inscrição e de Situação Cadastral do CNPJ) e o Decreto nº 12.808/2025 (redução dos incentivos e benefícios federais, regulamenta a LC 224/2025). Traz também uma correção da contagem da revisão 5 (seção 2). Documento de proposta e controle: nada foi alterado no dicionário. O dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 13/10/2026: as decisões D-N132 e D-N133 (situação cadastral do CNPJ e carga do Decreto 12.808/2025), respondidas por Alberto, foram aplicadas no dicionário na revisão 5 (documento 58; 846 entidades). Os totais e as contagens deste documento valem para a data em que foi escrito; o que continua provisório está na seção 8 do documento 58.*

## 1. Resumo

**Decreto 12.808/2025.** Li o texto inteiro no Planalto. Ele **confere com o dicionário** (D-N120 e D-N127): os 7 tipos de benefício dos arts. 5º a 12 são as 7 formas de `Cad_Reducao_Beneficio_Federal.Forma_Beneficio`, com os mesmos percentuais (10%, 90%, acréscimo de 10%); as 13 exceções do art. 14 são os 13 valores de `excecao_reducao_lc224`, na mesma ordem; o corte de 31/12/2025 (art. 8º, parágrafo único) e a regra de que suspensão só de diferimento fica fora (art. 13) são os dois pontos que a D-N127 já propõe. O Decreto **libera a carga genérica** (por tributo, regime e forma) que a revisão 4 deixou esperando por ele (D-N133). O que continua faltando é a regra por produto: a Portaria MF 3.278/2025 que o art. 15 manda editar chegou depois (seção 8) e **não traz lista de produtos**; resta o demonstrativo de gastos tributários da LOA 2026, que o art. 2º, § 2º, I, usa para dizer quais benefícios entram, e a orientação da Receita sobre cada benefício.

**Anexo Único da IN 2.345.** O PDF tem 2 páginas, só com as imagens dos dois modelos do Comprovante do CNPJ (Modelo I e Modelo II). O dicionário cobre quase todos os campos, mas **não guarda a situação cadastral do CNPJ** (situação, motivo, situação especial e as respectivas datas), a data de inscrição e a de constituição de quem não é a própria empresa. Proposta **D-N132** (seção 3).

**Correção.** As decisões **D-N106 a D-N117** (documentos 48, 49 e 50), que você respondeu, **ainda não estão no dicionário**: a revisão 4 aplicou só D-N118 a D-N124. Meus documentos 53, 54 e 55 contavam a revisão 5 sem elas (seção 2).

## 2. Correção da contagem da revisão 5

**O que verifiquei.** Procurei no `model.json` da revisão 4 (837 entidades) os campos das decisões D-N106 a D-N117. Não estão lá: `Valor_Cbs` em `Cad_Mei_Parametro`, `Valor_Ibs` em `Mov_Mei_Das`, `Origem_Declaracao` e `Diferenca_Conferencia` em `Mov_Simples_Apuracao`, `Valor_Deduzido_Regime_Regular` em `Mov_Simples_Apuracao_Tributo`, `Valor_Comissao` e `Numero_Contrato_Declarado` em `Mov_Dimob_Operacao`, `Indicador_Matriz` em `Cad_Participante`, `Data_Inicio_Atividade` em `Cad_Empresa`. Os valores de domínio novos (`sublimite_inicio_atividade_mensal`, `informada_receita_anterior_opcao`, `difal_consumidor_final`, `webservice_uf`) também não. O relatório da revisão 4 (documento 52) diz que aplicou "D-N118 a D-N124", o que confere; o erro é meu, nos documentos seguintes.

**O que isso muda.** São só campos e valores, sem entidade nova (pela tabela do documento 45). Então o total de entidades da revisão 5 não muda; o de **entidades alteradas sobe**:

| Parte da revisão 5 | Entidades novas | Entidades alteradas |
|---|---|---|
| Documento 53 (D-N125 a D-N128) | 3 | 6 |
| Documento 54 (D-N129) | 1 | 3 (a `Cad_Classe_Sistema` já está acima) |
| Documento 55 (D-N130 e D-N131) | 1 | 2 |
| Documento 56 (D-N132 e D-N133) | 1 | 0 (a `Cad_Reducao_Beneficio_Federal` já está acima) |
| Decisões D-N106 a D-N117 (documentos 48 a 50) | 0 | no mínimo 9: `Cad_Mei_Parametro`, `Mov_Mei_Das`, `Mov_Simples_Apuracao_Atividade`, `Cad_Simples_Limite`, `Mov_Simples_Apuracao`, `Mov_Simples_Apuracao_Tributo`, `Cad_Empresa`, `Mov_Dimob_Operacao` e `Cad_Participante`; mais as entidades da DeSTDA (D-N113), do regime de caixa (D-N106) e da origem da receita anterior à opção (D-N110), que a tabela não nomeia |
| **Total** | **837 mais 6 = 843** | **no mínimo 20**, a recontar na consolidação |

Corrijo o documento 55 (que dizia "842 e 11 alteradas") e os documentos 45 e 14. O documento 53 e o 54 falam só do que cada um propõe e continuam certos.

## 3. Anexo Único da IN 2.345: o Comprovante do CNPJ

**O que a IN faz.** O art. 1º troca o Anexo III da IN RFB 2.119/2022 pelo Anexo Único, "para adequar o Comprovante de Inscrição e de Situação Cadastral às alterações promovidas no CNPJ" (publicada no DOU de 23/09/2026, em vigor na publicação; base: Portaria MF 220/2026, art. 59 da LC 214/2025 e arts. 104 e 105 do Decreto 12.955/2026). O anexo não traz o texto do Anexo III antigo, então **não consegui dizer o que mudou** em cada campo.

**Como li o arquivo.** O PDF (556 KB, 2 páginas) só tem imagem dos formulários; li pelo navegador do aplicativo, e o arquivo não foi guardado em lugar nenhum (o servidor onde trabalho está bloqueado para o portal da Receita por política da rede).

**Campos dos dois modelos.** Os dois modelos têm os mesmos campos básicos; o Modelo II acrescenta o representante legal e o quadro de sócios e administradores.

| Campo do comprovante | Onde está no dicionário |
|---|---|
| Número de inscrição | `Cad_Participante.Documento_Principal` (CNPJ alfanumérico) |
| Data de inscrição no CNPJ | **Falta** |
| Nome empresarial | `Cad_Participante.Nome_Razao_Social` |
| Data de constituição | **Falta** (só a empresa própria tem `Data_Obito`; nenhuma data de constituição) |
| Título do estabelecimento (nome de fantasia) | `Cad_Participante.Nome_Fantasia` |
| Porte | `Cad_Participante_Porte` (mei, me, epp, demais) |
| Atividade econômica principal e secundárias | `Cad_Filial_Atividade`, só da empresa própria e das filiais; participante de terceiros não tem CNAE |
| Natureza jurídica | `Cad_Empresa.ID_Natureza_Juridica`, só da empresa própria |
| Endereço, CEP, bairro, município, UF | `Cad_Participante_Endereco` |
| Endereço eletrônico e telefone | `Cad_Participante_Email` e `Cad_Participante_Telefone` |
| Ente federativo responsável (EFR) | `Cad_Ente_Federativo_Responsavel` existe, mas só o Reinf e o eSocial o usam; o participante em geral não aponta para ele |
| Situação cadastral, data e motivo | **Falta** |
| Situação especial e data | **Falta** (`Situacao_Especial` existe só em Simples, LCDPR e arquivo de escrituração, com outro sentido) |
| Código QR e código de barras | Não precisa de campo: o retorno completo fica no GED (`Mov_Consulta_Cadastro_Externo.ID_Documento`) |
| Modelo II: representante legal e quadro de sócios | `Cad_Empresa_Socio` cobre só a empresa própria; não proponho nada para terceiros |

**Efeito hoje.** O cadastro automático já grava o retorno completo da Receita (`Mov_Consulta_Cadastro_Externo` e `_Campo`), então nenhum dado se perde. O que falta é guardar a situação como **dado consultável com vigência**, para o ERP avisar quando um fornecedor ou cliente fica suspenso, inapto ou baixado, e saber desde quando.

### D-N132: situação cadastral do CNPJ

Entidade nova **`Cad_Participante_Situacao_Cnpj`**, com vigência:

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Participante_Situacao_Cnpj` e `_Versao` | identificadores | Padrão de vigência da Fase 0, seção 2 |
| `ID_Participante` | referência (Cad_Participante), identidade | Só participante PJ |
| `ID_Situacao_Cadastral` | referência (Cad_Classe_Sistema, domínio = situacao_cadastral_cnpj) | Domínio aberto. O anexo não lista os valores; os iniciais seriam ativa, suspensa, inapta, baixada e nula, **a conferir na página da Receita** |
| `Data_Situacao_Cadastral` | data, opcional | |
| `Motivo_Situacao_Cadastral` | texto, opcional | Como veio da Receita |
| `Situacao_Especial` e `Data_Situacao_Especial` | texto e data, opcionais | |
| `Data_Inscricao_Cnpj` | data, opcional | |
| `Data_Constituicao` | data, opcional | |
| `ID_Ente_Federativo` | referência (Cad_Ente_Federativo_Responsavel), opcional | O EFR |
| `ID_Consulta` | referência (Mov_Consulta_Cadastro_Externo), opcional | A consulta que originou a versão |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | | |

Nenhuma regra de negócio (bloquear compra de fornecedor inapto, por exemplo) entra agora: o dado fica guardado e disponível, e a regra se desenha quando você quiser.

## 4. Decreto 12.808/2025: artigo por artigo

Decreto de 29/12/2025, DOU de 30/12/2025 (edição extra, retificado no mesmo dia). O Planalto avisa que o texto "não substitui o publicado no DOU".

| Artigo | O que diz | Dicionário |
|---|---|---|
| 2º | Redução vale para PIS/Pasep e Cofins (inclusive importação), IRPJ, CSLL, II, IPI e contribuição previdenciária patronal; abrange os benefícios do demonstrativo de gastos tributários da LOA 2026 e os regimes: lucro presumido, REIQ, crédito presumido de IPI (3 leis), crédito presumido de PIS e Cofins (8 leis) e as reduções a zero e de alíquota da Lei 10.925 | Os 7 tributos estão em `ID_Imposto`. **Falta a carga dos regimes e o demonstrativo da LOA 2026 (seção 5)** |
| 3º | Sistema padrão: IRPJ e CSLL pelo lucro real sem benefício; IPI pela Tipi sem as reduções das notas complementares; PIS e Cofins a 0,65% e 3% (cumulativo) ou 1,65% e 7,6% (não cumulativo); importação a 1,65% e 7,6% (serviços) ou 2,1% e 9,65% (bens); II pela TEC; patronal sobre a remuneração total | `Regime_Apuracao` e `Aliquota_Sistema_Padrao` |
| 5º | Isenção e alíquota zero: 10% da alíquota padrão; essas alíquotas não podem ser alteradas pelo Executivo (art. 153, § 1º); o adquirente não ganha crédito vedado | `Percentual_Aliquota_Padrao_Devido` = 10; `Credito_Adquirente` |
| 6º | Alíquota reduzida: 90% da reduzida mais 10% da padrão | `Percentual_Beneficio_Mantido` = 90 e `Percentual_Aliquota_Padrao_Devido` = 10 |
| 7º | Redução de base: 90% da redução | `Percentual_Beneficio_Mantido` = 90 |
| 8º | Crédito (inclusive presumido): aproveitamento limitado a 90%, cancelando o que não foi aproveitado; **não vale para crédito escriturado ou com direito adquirido até 31/12/2025** | D-N127: `Data_Corte_Credito_Escriturado` e `Valor_Cancelado_Reducao` |
| 9º | Redução de tributo devido: 90% da redução | `Percentual_Beneficio_Mantido` = 90 |
| 10 | Regimes de percentual da receita bruta: elevação de 10% na porcentagem | `Percentual_Acrescimo` = 10 |
| 11 e 12 | Base presumida: acréscimo de 10% nos percentuais de presunção (8% passa a 8,8%, como o documento 10 já descreve); no lucro presumido, só sobre a receita acima de R$ 5 milhões no ano, com limite proporcional a cada período e ajuste nos seguintes, e acréscimo proporcional às receitas de cada atividade | `Cad_Presuncao_Acrescimo`, `Mov_Apuracao_Presuncao_Atividade` e `_Limite` (D-N118, D-N119, D-N125 e D-N126) |
| 13 | Suspensão só com diferimento temporal fica fora da redução | D-N127: valor `suspensao_apenas_diferimento` |
| 14, I a XIII | As 13 exceções | `excecao_reducao_lc224`: **os 13 valores batem, na mesma ordem** |
| 15 | O Ministro da Fazenda regulamenta; a Receita orienta cada benefício reduzido | Portaria MF 3.278/2025 (lida: seção 8) |
| 16 e 17 (Cap. III) | Responsabilidade solidária por apostas de quota fixa não autorizadas (instituições financeiras e de pagamento; quem divulga publicidade) | Sem campo, como o documento 51 já registrou |

Duas conferências sem diferença: o limite de R$ 5 milhões no ano (art. 12, parágrafo único) é o que o dicionário tem para o IRPJ; para a CSLL continua valendo a observação do documento 53 (o texto dos atos não traz o limite anual de 2026, e o R$ 3,75 milhões segue como hipótese para o contador).

## 5. D-N133: carga genérica a partir do Decreto

A `Cad_Reducao_Beneficio_Federal` guarda uma linha por tributo, regime e forma de benefício, e a carga estava presa ao Decreto e à Portaria. O Decreto dá **todos os percentuais e as alíquotas padrão** (arts. 3º a 12), então a carga genérica pode ser montada agora: as combinações de tributo, regime e forma que o Decreto prevê, com `Fundamento_Legal` no artigo, `Situacao_Dado` provisório e vigência de 01/01/2026 (IRPJ e II) ou 01/04/2026 (demais). O número exato de linhas sai na consolidação.

**O que fica de fora da carga:** qual benefício específico cai em cada forma (a regra por produto), que depende do demonstrativo de gastos tributários da LOA 2026 e da orientação da Receita (a Portaria MF 3.278/2025 não traz lista, seção 8). A tabela de benefícios por produto (`Cad_Beneficio_Fiscal_Pis_Cofins` e o catálogo da D-N128) continua sem carga.

## 6. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| D-N132 | Criar `Cad_Participante_Situacao_Cnpj` (situação, motivo, situação especial, datas de inscrição e de constituição e EFR, com vigência) sem regra de bloqueio? | Sim: o anexo da IN 2.345 é a fonte e o dado não existe no dicionário |
| D-N133 | Carregar na revisão 5 as linhas genéricas de `Cad_Reducao_Beneficio_Federal` dos arts. 3º a 12 do Decreto, como provisórias, e deixar a regra por produto para depois (a Portaria não a traz)? | Sim: o Decreto é a fonte oficial dos percentuais |

**Respostas de Alberto (12/10/2026):** D-N132 sim, sem bloqueio; D-N133 sim, provisórias. Nada foi consolidado: o dicionário segue com 837 entidades e a revisão 5 (843 entidades, no mínimo 20 alteradas, D-N106 a D-N117 e D-N125 a D-N133) espera o "consolidar" de Alberto.

**Pendências que continuam:** demonstrativo de gastos tributários da LOA 2026 (art. 2º, § 2º, I, do Decreto; o catálogo de 34 itens da IN 2.305 é outra lista); texto do Anexo III antigo da IN 2.119/2022 (para saber o que a IN 2.345 mudou); lista de valores de situação cadastral do CNPJ; limite anual da CSLL em 2026 (contador).

## 7. Fontes e verificação

Fontes: "Anexo Único.pdf" da IN RFB 2.345/2026 (portal Normas da Receita, ato 153688, anexo 86624, 556 KB, lido em 12/10/2026 no navegador do aplicativo, com autorização de Alberto); texto do Decreto nº 12.808/2025 no Planalto, lido em 12/10/2026; `model.json` da revisão 4 (837 entidades).

**Conferido por mim.** Li o Decreto inteiro e comparei cada artigo com `Cad_Reducao_Beneficio_Federal`, `excecao_reducao_lc224`, o documento 10 e o documento 53; vi as duas páginas do anexo; procurei por script, em todas as entidades da revisão 4, os campos das decisões D-N106 a D-N117 e os campos do comprovante.

**Não verificado.** O que a IN 2.345 mudou em relação ao Anexo III antigo; os valores possíveis de situação cadastral; o demonstrativo da LOA 2026; a DOU (o Planalto não substitui a publicação oficial). O arquivo do anexo não foi guardado.

## 8. Portaria MF nº 3.278, de 31/12/2025 (chegou depois)

Alberto enviou o link do portal Normas da Receita (ato 148711). A Portaria (DOU de 31/12/2025, seção 1-B, página 1; assinada pelo Ministro substituto) é curta, com 6 artigos, e **não regulamenta por produto**. O que ela traz:

| Artigo | O que diz | Dicionário |
|---|---|---|
| 2º | Os 9 tributos reduzidos (PIS/Pasep, PIS/Pasep-Importação, Cofins, Cofins-Importação, IRPJ, CSLL, II, IPI e contribuição previdenciária patronal); o § 1º repete o art. 2º, § 2º, do Decreto: benefícios do demonstrativo de gastos tributários da LOA 2026 e os regimes (lucro presumido, REIQ, créditos presumidos de IPI e de PIS/Cofins, reduções da Lei 10.925); o § 2º manda a Receita orientar os contribuintes sobre cada benefício | `ID_Imposto` e `Regime_Apuracao` (a importação é regime de PIS e Cofins, não imposto separado) |
| 3º | **Datas:** a redução vale a partir de 01/01/2026 para IRPJ e II, e de 01/04/2026 para os demais tributos | Bate com a vigência de `Cad_Reducao_Beneficio_Federal` (documento 10) |
| 4º | Sistema padrão: as mesmas regras do art. 3º do Decreto | `Aliquota_Sistema_Padrao` |
| 5º | As mesmas 13 exceções do Decreto (art. 14), na mesma ordem | `excecao_reducao_lc224`: bate |
| 6º | Vigência na publicação | |

**O que ela não traz:** lista de produtos, NCM, benefício por benefício ou o demonstrativo da LOA 2026; também não repete os arts. 5º a 12 do Decreto (as formas e os percentuais). Então a carga por produto **não depende mais da Portaria**: depende do demonstrativo da LOA 2026 (a lista dos benefícios abrangidos) e da orientação da Receita (art. 2º, § 2º). A carga genérica da D-N133 não muda. Na consolidação, a descrição de `Cad_Reducao_Beneficio_Federal` (documento 10), que diz que a carga "depende do Decreto 12.808/2025 e da Portaria 3.278/2025", passa a citar as duas fontes como lidas e a pendência do demonstrativo da LOA.

**Fonte e verificação.** Texto do portal Normas da Receita, lido em 12/10/2026 no navegador do aplicativo ("este texto não substitui o publicado oficialmente"). Comparei com o Decreto e com `excecao_reducao_lc224`; não conferi no DOU.

# Origem: documento 88

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Conferência do Manual da ECF (Leiaute 12) com o Perfil de Operações — Documento 88

*Alberto enviou o Manual de Orientação do Leiaute 12 da ECF (atualização de julho/2026, 622 páginas). Este documento fecha a **Q76-1** (nomes e regras dos indicadores do registro 0020 e registros do fim dos blocos X e Y), responde à **Q76-4** (empresa com operações vinculadas e não vinculadas), confirma pela fonte oficial os valores da **Q76-2** e traz o que muda no desenho do documento 76. Consolidado em 20/10/2026 na revisão 17 (documento 89): D-N306 a D-N311, D-N314 e D-N315 e D-N317 a D-N325 entraram; o texto abaixo é o da proposta.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

O manual oficial confirma a estrutura do documento 76 (perfil anual que decide os registros dos blocos X, Y e W) e **corrige quatro pontos**:

1. **O domínio `indicador_perfil_ecf` está incompleto.** O registro 0020 tem **28 indicadores de sim ou não**; o domínio tem 9. Dois dos nossos valores juntam o que o manual separa (recebimentos e pagamentos do exterior; rendimentos e pagamentos de serviços, juros e dividendos). Faltam 20 valores (seção 3).
2. **O indicador de operação com vinculada (`IND_OP_VINC`) é mais largo do que "parte relacionada".** Pelo texto do manual, ele também vale para operação com país de tributação favorecida, com regime fiscal privilegiado e por interposta pessoa. A regra de derivação do dicionário só olha a classificação da contraparte e precisa ser corrigida (seção 4).
3. **O registro X291 não existe no leiaute 12.** A citação do X291 que veio de um fórum (Q76-4) não está no manual. A tabela de registros fecha o caso da empresa mista (seção 5).
4. **Os valores da Q76-2 estão no manual**, e há um terceiro limite, o de cartão de crédito no Y520 (seção 6). **Todos continuam parâmetros com vigência, nunca no código**, como você reforçou hoje.

**O que pede decisão sua:** cinco perguntas na seção 9. Nenhuma cria entidade nem campo; mudam valores de domínio e texto de regras.

## 2. Fontes e limites

**Lido por mim, no PDF que você enviou:** a tabela de registros dos blocos V, W, X e Y com as condições de obrigatoriedade (páginas 54 a 58); o registro 0020 inteiro, com os 32 campos e as regras de validação (páginas 81 a 94); o X292 (p. 477), o X360 (p. 501), o X365 e o X366 (pp. 503 e 504); o texto de obrigatoriedade do bloco W (p. 427); o Y520 (p. 562). Li também o sumário e a legenda dos códigos de obrigatoriedade (p. 43).

**Não li:** as **tabelas dinâmicas** (planilha à parte; lida depois, ver seção 8.3: a planilha cobre o X292, X360, X366 e X375, e não o X370); os campos do X370, X371 e X375 (o ERP não produz o cálculo de preços de transferência, D-N189, só confere que os registros existem); o conteúdo dos registros X340 a X357, Y590 e W100 além do que a tabela de registros e o 0020 dizem; os registros que dependem do registro 0010 (forma de tributação, Refis, situação especial).

**Versão.** O endereço que você mandou antes (arquivo de 20/05/2026) abria cortado na página 12. O PDF anexado traz "Atualização: julho/2026" e é o que usei. O leiaute 12 do manual é o do **ano-calendário 2025 com situações especiais de 2026** (nome do arquivo e rodapé). Os valores abaixo valem para esse leiaute; para o ano-calendário 2026 a Receita publica novo manual, e por isso a vigência de cada valor é parâmetro.

## 3. Os indicadores do registro 0020 e o domínio do perfil

O 0020 tem 32 campos: o REG, 28 de sim ou não (campos 4 a 31), um de alíquota da CSLL (campo 2, valores 1, 3, 4, 7 e 8), um de quantidade de SCP (campo 3, igual ao número de registros 0035) e o número do CEBAS (campo 32, só se `POSSUI_CEBAS` for sim). O domínio proposto leva os **28 de sim ou não**; os três de outro tipo ficam fora do perfil (são do bloco 0, que o ERP não importa).

Coluna "Hoje": o valor do domínio atual que corresponde. Coluna "Origem": o que o ERP consegue calcular com os dados que tem (o contador confirma sempre, como no documento 76).

| Campo | Indicador | Registros que ele decide | Hoje | Origem no ERP |
|---:|---|---|---|---|
| 4 | `IND_ADM_FUN_CLU` (administra fundos e clubes de investimento) | Y630 | falta | Contador |
| 5 | `IND_PART_CONS` (participa de consórcio, arts. 278 e 279 da Lei 6.404, só se houver receita de consorciada) | Y640 e Y650 | falta | Contador |
| 6 | `IND_OP_EXT` (operação com o exterior) | X292 ou X360, X365, X366, X370 | `operacao_exterior` | Calcula (documentos e participante estrangeiro) |
| 7 | `IND_OP_VINC` (vinculada, interposta pessoa, tributação favorecida, regime privilegiado) | idem | `operacao_parte_relacionada` (corrigir, seção 4) | Calcula |
| 8 | `IND_PJ_ENQUAD` (arts. 48 ou 49 da IN RFB 1.312/2012) | nenhum que eu tenha lido | falta | Contador |
| 9 | `IND_PART_EXT` (participação no exterior) | X340, X350 e dependentes | `participacao_exterior` | Calcula em parte: investida com país estrangeiro (`Cad_Investida.ID_Pais`) |
| 10 | `IND_ATIV_RURAL` | nenhum que eu tenha lido | falta | Contador |
| 11 | `IND_LUC_EXP` (lucro da exploração) | X280 | falta | Contador |
| 12 | `IND_RED_ISEN` (isenção ou redução, lucro presumido com Refis) | X280 | falta | Contador |
| 13 | `IND_FIN` (Finor ou Finam) | nenhum que eu tenha lido | falta | Contador |
| 14 | `IND_PART_COLIG` (equivalência patrimonial) | Y620 | falta | Contador (`Cad_Investida` não guarda o método de avaliação) |
| 15 | `IND_REC_EXT` (recebimento do exterior: câmbio, transferência em reais, depósito no exterior, cartão a partir do limite) | Y520, tipo R | junto em `pagamento_recebimento_exterior` | Contador (o ERP não tem câmbio, Q76-5) |
| 16 | `IND_ATIV_EXT` (ativos no exterior; sim, salvo se o total for menor que o limite) | Y590 | `ativo_exterior_acima_limite` | Contador, comparando com o parâmetro |
| 17 | `IND_PGTO_EXT` (pagamento ao exterior) | Y520, tipo P | junto no mesmo valor | Contador |
| 18 | `IND_E-COM_TI` (venda de bens ou serviços pela internet) | X400 e X410 | falta | Contador |
| 19 | `IND_ROY_REC` (royalties recebidos) | X420 | `royalties_recebidos` | Contador |
| 20 | `IND_ROY_PAG` (royalties pagos) | X420 | `royalties_pagos` | Contador |
| 21 | `IND_REND_SERV` (serviços, juros e dividendos recebidos) | X430 | `rendimento_servico_exterior` | Contador |
| 22 | `IND_PGTO_REM` (serviços, juros e dividendos pagos ou remetidos) | X450 e X451 | junto com o 21 | Contador |
| 23 | `IND_INOV_TEC` | X460 | falta | Contador |
| 24 | `IND_CAP_INF` | X470 | falta | Contador |
| 25 | `IND_PJ_HAB` (Repes, Recap, Padis, Reidi, Recine, Retid, Reporto, RET, EBAS imune, Repetro e outros) | X480 e X485 | falta | Contador |
| 26 | `IND_POLO_AM` (Polo Industrial de Manaus e Amazônia Ocidental) | X490 | falta | Contador (o ERP guarda o processo Suframa nas notas, o que serve de pista) |
| 27 | `IND_ZON_EXP` (ZPE) | X500 | falta | Contador |
| 28 | `IND_AREA_COM` (áreas de livre comércio) | X510 | falta | Contador |
| 29 | `IND_PAIS_A_PAIS` (entidade de grupo multinacional) | W100 e dependentes | `grupo_multinacional` | Contador |
| 30 | `IND_DEREX` | bloco V (V010, V020, V030, V100) | falta | Contador |
| 31 | `POSSUI_CEBAS` | nenhum que eu tenha lido | falta | Contador |

**Proposta (D-N307).** O domínio passa de 9 para **28 valores**, um por indicador de sim ou não, com o nome do campo do manual na descrição de cada valor. Mudam: `pagamento_recebimento_exterior` vira `recebimento_exterior` e `pagamento_exterior`; `rendimento_servico_exterior` fica só com o 21 e nasce o do 22. Contas: 9 valores atuais, 1 retirado, 20 novos, 28 no total. **Motivo:** o ERP não deve limitar o tipo de cliente (entidade imune, empresa de Manaus, cliente com benefício fiscal), e o perfil só decide os registros se tiver o indicador. Um indicador novo da Receita continua sendo uma linha nova do domínio. **Custo:** 0 entidades e 0 campos; só valores de domínio.

## 4. O indicador de vinculada é mais largo do que "parte relacionada"

O texto do campo 7 (`IND_OP_VINC`, pp. 82) manda assinalar a pessoa jurídica que operou com exterior com: (a) pessoa vinculada; (b) pessoa em país ou dependência de tributação favorecida, ou com sigilo sobre a composição societária; (c) a partir de 2009, pessoa com regime fiscal privilegiado (art. 24-A da Lei 9.430/1996, alterado pela Lei 14.596/2023). Vale também quando as operações são feitas por interposta pessoa.

O dicionário hoje diz o oposto de (b) e (c): em `Cad_Participante_Vinculacao`, "a operação com jurisdição de tributação favorecida ou regime privilegiado não é vinculação", e o documento 76 deriva `operacao_parte_relacionada` só da classificação. Pelo manual, o **indicador** deve ser verdadeiro quando há operação com contraparte vinculada **ou** em jurisdição de tributação favorecida **ou** com regime privilegiado. A classificação da contraparte continua como está; o que muda é **a regra de derivação do indicador**.

**Proposta (D-N308).** Renomear o valor para `operacao_vinculada_ou_favorecida` e escrever a regra: o ERP calcula verdadeiro quando alguma operação do ano é com contraparte relacionada, ou com país de `Cad_Jurisdicao_Tributacao_Favorecida`, ou com regime de `Cad_Regime_Fiscal_Privilegiado` (todos com vigência). A **interposta pessoa** não tem como ser calculada (não há dado no ERP); só entra pela confirmação do contador, que já pode corrigir o indicador com observação. **Custo:** 0 entidades e 0 campos; texto de regra e nome de um valor.

### 4.1 Detalhamento da Q88-8: o conceito de vinculada da ECF e o art. 4º da Lei 14.596

**O que a pergunta decide.** Pelo D-N312, só o **contador** preenche `Cad_Participante_Vinculacao` (a vinculação de cada contraparte com a empresa). Isso alimenta o indicador `IND_OP_VINC` do registro 0020 e, portanto, se a empresa entrega o X292 ou a família X360. Para o contador classificar, o dicionário precisa de uma **lista fechada de tipos** com base legal. A pergunta é só: **essa lista é a do art. 4º da Lei 14.596/2023?**

**Por que a dúvida existe.** O texto do campo 7 do 0020 no manual ainda diz "pessoa vinculada" (a palavra da lei antiga), e cita a Lei 14.596 só no regime fiscal privilegiado (art. 24-A da Lei 9.430). A Lei 14.596 trocou "vinculada" por "**partes relacionadas**" (art. 4º). O manual do X360 diz que o contribuinte do ano-calendário 2023 que optou na forma do art. 69 da IN RFB 2.161/2023 já entrega a família X360; do ano-calendário 2024 em diante vale a lei nova para todos. Então, para os anos que importam ao ERP (2024 em diante), "vinculada" da ECF e "parte relacionada" do art. 4º são o mesmo conceito, e o manual só não atualizou a palavra. Isso é a minha leitura; o contador confirma.

**As hipóteses do art. 4º, § 1º, contra o tipo do dicionário** (resumo meu a partir do texto da lei; ver a ressalva abaixo)

| Inciso | Hipótese (resumida) | Tipo de `Tipo_Vinculacao` | Cobre? |
|---|---|---|---|
| I | Controlador e controladas | `controladora`, `controlada` | Sim |
| II | A entidade e sua unidade de negócios tributada separadamente (matriz e filiais) | `matriz`, `filial_ou_sucursal` | Sim |
| III | Coligadas (influência significativa, art. 243 da Lei 6.404) | `coligada` | Sim |
| IV | Entidades do grupo multinacional, em demonstrações consolidadas (ou que seriam incluídas) | `outra_parte_relacionada`, fundamento "inciso IV" | Sim, por fundamento |
| V | Direito a pelo menos 25% dos lucros da outra ou dos ativos em liquidação | `outra_parte_relacionada`, fundamento "inciso V" | Sim, por fundamento |
| VI | Controle comum, ou o mesmo sócio com 20% ou mais do capital de cada uma | `controle_comum` (e, no caso dos 20%, `outra_parte_relacionada`, fundamento "inciso VI") | Sim |
| VII | Os mesmos sócios, ou seus cônjuges, companheiros e parentes até o terceiro grau, com 20% ou mais de cada uma | `outra_parte_relacionada`, fundamento "inciso VII" | Sim, por fundamento |
| VIII | A entidade e a pessoa natural cônjuge, companheiro ou parente até o terceiro grau de conselheiro, diretor ou controlador dela | `outra_parte_relacionada`, fundamento "inciso VIII" | Sim, por fundamento |

O § 2º diz que "entidade" é qualquer pessoa, natural ou jurídica, e também arranjos contratuais ou legais sem personalidade jurídica (a lei **não cita** sociedade em conta de participação nem consórcio pelo nome). O § 3º define controle (preponderância nas deliberações, mais de 50% do capital, ou poder de administrar), e o § 4º define coligada pelo art. 243, §§ 1º, 4º e 5º, da Lei 6.404.

**Ressalva importante.** Obtive o texto do art. 4º por uma ferramenta que devolve resumo, e não o texto literal da lei. Os números dos incisos e as porcentagens acima estão de acordo com o que ela devolveu, **mas o contador deve conferir no texto oficial** (Planalto ou Diário Oficial de 15/06/2023) antes de a lista virar regra. O dicionário não depende da redação exata: o fundamento é texto livre.

**Três itens para decidir (todos com recomendação):**

- **Q88-8a. A lista de tipos é a do art. 4º, § 1º, como está?** Recomendo que sim. Os tipos que têm nome próprio no dicionário são os mais comuns em grupo (controladora, controlada, coligada, matriz, filial, controle comum); as demais hipóteses ficam em `outra_parte_relacionada` com o inciso no fundamento, que já é obrigatório. Custo: nenhum.
- **Q88-8b. Sociedade em conta de participação, consórcio e outros arranjos sem personalidade (§ 2º)** entram como `outra_parte_relacionada`, com o contador decidindo caso a caso e escrevendo o fundamento? Recomendo que sim, porque a lei não os nomeia. Custo: nenhum.
- **Q88-8c. Acrescentar um tipo `grupo_consolidado` para o inciso IV** (entidades do mesmo grupo multinacional nas demonstrações consolidadas)? Recomendo **não**: o inciso IV costuma coincidir com controlador e controladas ou controle comum, e `outra_parte_relacionada` com fundamento dá conta; um valor a mais só complicaria a tela. Se você preferir ter o valor, custa 1 valor de enumeração.

**O que fica para o contador, e não para o dicionário:** classificar cada contraparte; decidir se uma pessoa natural (inciso VIII) ou um arranjo (§ 2º) é parte relacionada num caso concreto; confirmar a redação dos incisos; decidir a **interposta pessoa**, que o ERP não consegue calcular (D-N308). A operação com país de tributação favorecida ou regime privilegiado **não** é vinculação (continua nas listas próprias, e entra no indicador pela D-N308).

**Respostas de Alberto (D-N325).** Q88-8a: **sim**, a lista de tipos é a do art. 4º, § 1º, como está. Q88-8b: **sim**, sociedade em conta de participação, consórcio e outros arranjos sem personalidade (§ 2º) entram como `outra_parte_relacionada`, com o contador decidindo caso a caso e escrevendo o fundamento. Q88-8c: **não**, não se acrescenta o tipo `grupo_consolidado`; o inciso IV fica em `outra_parte_relacionada` com o fundamento. Nenhuma entidade, campo ou valor novo. Segue a ressalva de que o contador confere os incisos no texto oficial da lei (a redação que usei veio de resumo de ferramenta).

## 5. Q76-4, empresa com operações vinculadas e não vinculadas: o manual fecha

A tabela de registros (pp. 54 a 58) diz:

| Condição | Registros exigidos |
|---|---|
| `IND_OP_EXT` = S **e** `IND_OP_VINC` = N | **X292** |
| `IND_OP_EXT` = S **e** `IND_OP_VINC` = S | **X360, X365, X366 e X370**; X371 se `X370.VL_COMPENSATORIO` for maior que zero; X375 conforme o método de `X370` |

Não há **X291** no manual. Como o indicador de vinculada é verdadeiro **se houver qualquer operação** vinculada (e não só quando todas são), a **empresa mista tem `IND_OP_VINC` = S** e entrega a família X360, sem X292. O que li não diz que o X292 seja proibido nesse caso; a tabela só o exige quando não há vinculada. Por isso a conferência trata a presença do X292 junto de X360 como aviso informativo, e a falta do X292 numa empresa mista não é aviso. **Proposta (D-N309):** fechar a Q76-4 assim; o texto da conferência no documento 76 (seção 6.4) já está de acordo, e a citação do X291 sai das notas. O contador só confirma se a leitura está certa.

### 5.1 Resposta de Alberto (Q88-5)

> Alberto respondeu "sim" e colou um texto de apoio sobre as condições do X292, do X360 e do X291.

**Conferi o texto contra o manual (leiaute 12, edição de 23/07/2026):**

- **Confere:** `IND_OP_VINC` depende de haver operação com o exterior vinculada, interposta ou com país de tributação favorecida, e não do regime (a empresa mista, lucro real e presumido, preenche); `IND_OP_EXT` = S e `IND_OP_VINC` = N exige o X292; `IND_OP_EXT` = S e `IND_OP_VINC` = S exige o X360 (e a família dele); `IND_OP_EXT` = N não exige nenhum dos três (tabela de registros, páginas 54 a 58). O manual ainda traz a regra de erro `REGRA_PREENCHIMENTO_IND_OP_VINC`: com `IND_OP_EXT` = N, `IND_OP_VINC` tem de ser N.
- **Não confere: o X291.** O texto diz que o X291 é exigido com `IND_OP_EXT` = S e `IND_OP_VINC` = S. **Não há X291 em nenhum ponto do manual** (a busca pelo código no texto inteiro não acha nada; o índice vai do X280 ao X292 e ao X340). As operações com vinculadas entram na família do X360 (X360, X365, X366, X370, X371 e X375A a E), e não num X291. O texto citou como fonte a edição de 20/05/2026 do manual; a que tenho é a de 23/07/2026.
- Por isso a D-N309 fica como estava: **o X291 sai das notas**, porque ele não existe no leiaute 12.

**Registro (D-N309 aprovada):** Q76-4 fechada pelo manual: empresa mista tem `IND_OP_VINC` = S, entrega a família X360 e não precisa do X292. Observação para a consolidação (sem decisão nova): conferir que a derivação do indicador de vinculada nunca resulta em `IND_OP_VINC` = S com `IND_OP_EXT` = N, que é erro no programa da Receita.

### 5.2 Resposta de Alberto (Q88-7)

> Alberto respondeu "sim, a leitura está certa" e colou outro texto de apoio (empresa mista, X291 e X360 sem X292, Y520 com pagamentos e recebimentos no mesmo arquivo). Enviou também o manual em Word (mesma edição, 23/07/2026), que conferi como o PDF.

- **Empresa mista, X360 sem X292:** confirmado pelo manual (PDF e Word): X292 só com `IND_OP_EXT` = S e `IND_OP_VINC` = N; X360 com S e S. A empresa mista tem `IND_OP_VINC` = S quando há operação vinculada, interposta ou favorecida.
- **X291 outra vez:** o texto diz que o correto é entregar "X291 e X360". **O X291 não existe no manual**, nem no PDF nem no Word (busca no texto inteiro dos dois sem resultado). Se o ERP um dia gerasse um X291, o programa da Receita rejeitaria o registro desconhecido. Mantenho a D-N309: a família X360 e nada de X291.
- **Y520 com os dois tipos no mesmo arquivo:** o manual dá ao Y520 ocorrência `[0;N]` (muitas linhas), a condição de obrigatoriedade é `IND_REC_EXT` = S **ou** `IND_PGTO_EXT` = S, e o campo `TIP_EXT` (R ou P) distingue cada linha; é um registro só, e não dois leiautes. **Mas as duas regras de obrigatoriedade, lidas ao pé da letra, se contradizem** quando os dois indicadores são S (a de recebimento exige que não exista P, e a de pagamento exige que não exista R); como o texto colado não menciona isso, ele não resolve a dúvida. Adoto a resposta de Alberto (os dois tipos convivem), que é o que a D-N315 já fazia (a conferência exige R quando `IND_REC_EXT` = S e P quando `IND_PGTO_EXT` = S, sem proibir o outro, e só em aviso). **Fica a conferir** com um teste no programa validador da Receita ou com o contador, e nada se perde se a Receita se mostrar mais restritiva: a conferência é aviso, e a regra de erro do programa vale de qualquer jeito na transmissão.

**Registro (D-N324):** Q88-7 respondida por Alberto: sim nos dois pontos, com o X291 corrigido e a conferência do Y520 em aviso.

## 6. Os valores legais, todos parâmetros (Q76-2)

Os limites mudam com frequência, então **nenhum fica em regra ou código**: todos vão para `Cad_Ecf_Parametro` (domínio `parametro_ecf`), com valor, fundamento, vigência e situação (provisório até o contador aprovar, Fase 0, seção 9). Mudança de valor é versão nova da linha.

| Parâmetro | Valor no manual | Onde está | Já existe? |
|---|---|---|---|
| `limite_ativo_exterior` | R$ 100.000,00 (campo 16 do 0020: sim para todos, salvo ativos de valor contábil total menor que isso, convertidos no fim do período) | p. 84 | sim |
| `limiar_receita_grupo_pais_a_pais` | R$ 2.260.000.000,00, ou € 750.000.000,00, ou o equivalente na moeda do controlador final, convertido em 31/01/2015 (IN RFB 1.681/2016) | p. 427 | sim |
| `limite_cartao_exterior_anual` | R$ 120.000,00 por ano, equivalentes a R$ 10.000,00 por mês, em cartão de crédito (campos 15 e 17 do 0020, que decidem o Y520) | pp. 84 | **não** |

**Proposta (D-N310).** Acrescentar `limite_cartao_exterior_anual` ao domínio `parametro_ecf` (carga: 120.000, fundamento "campos 15 e 17 do registro 0020, leiaute 12"). Para os outros dois, a fonte passa a ser o manual oficial, e o fundamento é atualizado; a **situação segue "provisório" até o contador aprovar**, e a vigência fica a confirmar pelo contador (o leiaute 12 é do ano-calendário 2025). Por serem valores em reais com origem em euros no caso do país a país, o texto do fundamento guarda o valor em euros e a data de conversão; não crio campo de moeda. **Custo:** 0 entidades e 0 campos; 1 valor de domínio e 1 linha de carga.

**Resposta de Alberto (Q88-6, D-N323).** "Sim, valem para 2026; a data anterior não interessa." Os três valores (R$ 100.000, R$ 2,26 bi ou € 750 mi, e R$ 120.000 em cartão) entram em `Cad_Ecf_Parametro` com `Vigencia_Inicio` = **01/01/2026** e `Vigencia_Fim` = 31/12/9999; não se carrega histórico anterior. A **situação segue provisório** até o contador aprovar (D-N310); a resposta de Alberto fixa a vigência, mas eu não a tomo como a validação do contador. Observação: a fonte que li é o manual do leiaute 12, que o próprio manual diz valer para o ano-calendário 2025 e situações especiais de 2026; quando sair o leiaute do ano-calendário 2026, os três valores são conferidos de novo, e se mudarem entra versão nova da linha (a vigência permite).

## 7. O fim dos blocos X e Y e a conferência com o perfil

A coluna da direita é o que a tabela de registros exige. **Todas as divergências são aviso, sem bloquear** (D-N229).

| Indicador do perfil | Registros que o arquivo deve trazer |
|---|---|
| `IND_OP_EXT` sim e `IND_OP_VINC` não | X292 |
| `IND_OP_EXT` sim e `IND_OP_VINC` sim | X360, X365, X366, X370 (X371 e X375 conforme o X370) |
| `IND_PART_EXT` | X340 e X350 (X351 a X357 conforme `X340.IND_CONTROLE`) |
| `IND_E-COM_TI` | X400 e X410 |
| `IND_ROY_REC` ou `IND_ROY_PAG` | X420 |
| `IND_REND_SERV` | X430 |
| `IND_PGTO_REM` | X450 e X451 |
| `IND_INOV_TEC` | X460 |
| `IND_CAP_INF` | X470 |
| `IND_PJ_HAB` | X480 e X485 |
| `IND_POLO_AM` | X490 |
| `IND_ZON_EXP` | X500 |
| `IND_AREA_COM` | X510 |
| `IND_LUC_EXP` ou `IND_RED_ISEN` | X280 |
| `IND_REC_EXT` ou `IND_PGTO_EXT` | Y520 |
| `IND_ATIV_EXT` | Y590 |
| `IND_PART_COLIG` | Y620 |
| `IND_ADM_FUN_CLU` | Y630 |
| `IND_PART_CONS` | Y640 (e Y650 se `Y640.COND_DECL` for 1) |
| `IND_PAIS_A_PAIS` | W100 (W200 e W250 conforme quem entrega; W300) |
| `IND_DEREX` | bloco V (o ERP não importa o bloco V; a conferência só avisa) |

**Fora da conferência, por dependerem do registro 0010 que o perfil não tem:** Y600 e Y612 (forma de tributação), Y660 (situação especial), Y672 (lucro presumido ou arbitrado), Y680, Y681 e Y682 (opção pelo Refis), Y720 (entrega com atraso), Y730 (deduções do IRPJ e da CSLL), X390 (imunes e isentas), Y750 (calculado pelo programa da Receita) e Y800. Se você quiser conferi-los também, o perfil precisaria dos campos do 0010 (o ERP já sabe o regime tributário da empresa); não proponho agora.

**Regras entre indicadores que o programa da Receita aplica** e que o ERP deve repetir antes de o contador confirmar, em aviso: `IND_OP_VINC` só pode ser sim se `IND_OP_EXT` for sim; entidade imune ou isenta tem `IND_OP_EXT` e `IND_PART_EXT` não; lucro presumido sem Refis tem `IND_PART_EXT` não. As regras completas estão nas pp. 92 a 94 e dependem de campos do 0010.

**Proposta (D-N311).** A tabela acima substitui a da seção 6.4 do documento 76 (que cobria 8 grupos) como a regra de conferência. **Custo:** 0 entidades e 0 campos; texto da regra.

## 8. Y520 (Q76-5) e o conceito de vinculada (Q76-3)

**Y520.** Uma linha por **tipo** (recebido R ou pago P), **país**, **forma** (1 câmbio, 2 transferência em reais, 3 cartão, 4 depósito em conta no exterior só para recebido, 5 recursos mantidos no exterior só para pago, 6 moeda nacional ou estrangeira), **natureza da operação** (código da tabela do Banco Central, Circular 3.690/2013, **vigente na data final da ECF**, porque o registro não tem data) e o **valor total**. Isso confirma o que o documento 76 dizia: o ERP não tem a fonte (contrato de câmbio, forma, natureza do Banco Central). **Alberto respondeu hoje (D-N314, documento 87, seção 5.5.1): "Isto tem que ser importado para preenchimento da ECF".** Leio como a opção A: o Y520 vem do **arquivo importado** do bloco Y (D-N228) e entra na ECF; o ERP não guarda câmbio (a opção B, que exigiria também uma tabela de naturezas do Banco Central com vigência, fica descartada). A sugestão do indicador pelo participante estrangeiro (opção C) segue aberta na Q87-22. As regras de validação do manual, lidas ao pé da letra, não deixam informar os dois tipos no mesmo arquivo (a regra de recebimento exige que não exista pagamento, e a de pagamento exige que não exista recebimento); isso parece erro do texto, e a conferência do ERP deve exigir o tipo R quando `IND_REC_EXT` for sim e o tipo P quando `IND_PGTO_EXT` for sim, sem proibir o outro. O contador confirma como a Receita trata a empresa com os dois.

**Conceito de vinculada (Q76-3).** O manual **não define** vinculada; diz "considerada pela legislação brasileira" e cita a Lei 14.596/2023 na hipótese de regime fiscal privilegiado. Alberto respondeu hoje (D-N312, documento 87, seção 5.3.1): a vinculação fica em entidade própria, com vigência, **declarada pelo contador** e não deduzida de outras empresas do grupo, que podem não usar o sistema. É o que `Cad_Participante_Vinculacao` já é; faltam a restrição ao contador e os dois campos de quem declarou e quando. Isso **reforça** a regra da seção 4: o indicador de vinculada depende da classificação que o contador declarou.

### 8.1 Guardar as linhas de todos os registros importados (Q88-9 e Q88-10, respostas de Alberto)

> Q88-9: "Guardar tudo." Q88-10: "Guardar todas as linhas importadas, para a necessidade de regerar o arquivo ou alteração futura."

**Como leio (D-N316 e D-N317).** Além do arquivo importado (que `Mov_Ecf_Importacao_Bloco` já guarda), o ERP guarda **cada linha de cada registro importado dos blocos X, Y e W**, e não só as do Y520. A razão que você deu (regerar o arquivo e alterar no futuro) pede duas coisas: a **linha exatamente como veio**, na ordem do arquivo, e os **campos separados**, para consultar e conferir (como o total do Y520). Isso **substitui** a entidade só do Y520 que eu tinha desenhado na D-N316: o Y520 passa a ser lido do mesmo armazenamento geral, e o domínio `forma_pagamento_exterior_ecf` não é mais necessário (a forma vem como número no campo, conferida pelo leiaute).

**Duas entidades**, sem vigência (movimento de uma importação):

`Mov_Ecf_Importacao_Registro` (uma linha por registro do arquivo)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Importacao_Registro** | *identificador* | --- |
| **ID_Importacao_Bloco** | *referência (Mov_Ecf_Importacao_Bloco)* | A importação que trouxe a linha. Vale a importação validada mais recente do ano-calendário; as anteriores ficam como histórico. |
| **Numero_Linha** | *número* | A posição da linha no arquivo, para regerá-lo na mesma ordem. |
| **Codigo_Registro** | *código (4)* | O registro, como veio (X292, Y520, W100, e assim por diante), inclusive os de abertura e encerramento de bloco. |
| **ID_Registro_Pai** | *referência (Mov_Ecf_Importacao_Registro, autorreferência, opcional)* | O registro pai da hierarquia do leiaute (por exemplo, o X340 do X350); vazio nos de nível 1 e 2 sem pai. |
| **Linha_Original** | *texto* | A linha exatamente como veio, com as barras, sem conversão; é o que se grava para regerar o arquivo. |

`Mov_Ecf_Importacao_Registro_Campo` (uma linha por campo de cada registro)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Registro_Campo** | *identificador* | --- |
| **ID_Importacao_Registro** | *referência (Mov_Ecf_Importacao_Registro)* | O registro a que o campo pertence. |
| **Numero_Campo** | *número* | A posição do campo no registro (o REG é o 1). |
| **ID_Leiaute_Campo** | *referência (Cad_Obrigacao_Leiaute_Campo)* | O campo do leiaute da versão importada (nome, tipo e tamanho vêm dali), D-N318 e D-N319; no lugar do nome em texto que esta tabela tinha na primeira versão. |
| **Valor** | *texto, opcional* | O valor como veio, sem conversão (a vírgula decimal fica). |

**Regras.** (1) As linhas só são gravadas se a estrutura do arquivo passou na validação (`Resultado_Validacao_Estrutura` = valido); a linha original e a ordem bastam para regerar o arquivo igual ao importado. (2) As linhas de uma importação **não se alteram**; mudar uma linha no futuro é criar uma **importação derivada** (seção 8.4, D-N322, aprovada por Alberto). (3) A conferência do perfil (seção 7) e a do Y520 (D-N315: tipo R com `IND_REC_EXT`, tipo P com `IND_PGTO_EXT`) leem estes campos. (4) **Aviso informativo, sem bloquear:** o total de cada tipo no Y520 contra a soma dos pagamentos e recebimentos do ano com participante estrangeiro nos títulos baixados. (5) O ERP continua sem câmbio (D-N314). (6) Volume: a tabela de campos tem de 5 a 10 vezes o número de linhas; as linhas de um bloco X, Y e W são da ordem de milhares por empresa e ano, e as de importações antigas podem ser arquivadas pela regra de retenção da empresa.

**Alternativa.** Só `Mov_Ecf_Importacao_Registro`, com a linha original, e separar os campos **na hora** de conferir, pelo leiaute. Custa 1 entidade e 6 campos, regera o arquivo igual, mas cada conferência por total teria de ler e separar as linhas. **Recomendo as duas entidades.**

**Custo da proposta:** 2 entidades e 11 campos (no lugar de 1 entidade e 7 campos da D-N316, que fica superada).

**Q88-11 respondida por Alberto: opção 1, as duas entidades (D-N319).** A linha original e os campos separados ficam guardados; a conferência por total e a consulta por campo leem os campos. Os campos de cada linha ligam-se ao leiaute pela seção 8.2 (`ID_Leiaute_Campo` no lugar do nome em texto).

**Duas dúvidas (a primeira respondida).** (Q88-11) Adotar as duas entidades, como recomendo, ou só a das linhas? (Q88-12) O **leiaute de cada versão** (registros e campos, com tipo, tamanho e obrigatório) fica num **cadastro com vigência**, e não no programa, para a validação de estrutura e o nome dos campos? Recomendo que sim: o leiaute 13 vira dado e não código, como os demais valores legais; custaria 2 entidades e cerca de 18 campos, que desenharei se você aprovar.

### 8.2 O leiaute de cada versão em cadastro com vigência (Q88-12, resposta de Alberto)

> Q88-12: "Sim." O leiaute de cada versão da ECF (registros e campos) fica num cadastro com vigência, e não no programa.

**Como leio (D-N318).** A estrutura do arquivo (quais registros existem, em que hierarquia, quais campos, de que tipo e tamanho) é **dado**, lido do Manual da ECF e mantido no cadastro. Quando sair o leiaute 13, entra uma versão nova de cadastro, sem mexer no programa. A validação de estrutura (`Resultado_Validacao_Estrutura`), a separação das linhas em campos e a regeração do arquivo leem este cadastro.

**Reaproveito o que já existe.** `Cad_Obrigacao_Leiaute_Versao` já guarda a versão de leiaute de cada escrituração, com vigência (hoje EFD ICMS/IPI e EFD-Contribuições). A ECF entra ali como mais uma obrigação (`ID_Obrigacao` = ECF), com `Codigo_Versao_Arquivo` = `0012` (o COD_VER do registro 0000, de 4 caracteres) e `Numero_Leiaute` = `12`. Não crio outro cadastro de versões.

**Alterações em entidades existentes**

| **Entidade** | **Campo** | **Mudança** |
|---|---|---|
| `Cad_Obrigacao_Leiaute_Versao` | `Codigo_Versao_Arquivo` | Alterado: de código (3) para código (até 4), porque o COD_VER da ECF tem 4 caracteres (0012); os códigos da EFD (002 a 021) continuam como estão. |
| `Cad_Obrigacao_Leiaute_Versao` | `Data_Edicao_Manual` | Novo, *data, opcional*: a edição do manual de onde o leiaute foi lido (o leiaute 12 teve edições em 20/05/2026 e 23/07/2026). |
| `Cad_Obrigacao_Leiaute_Versao` | `Situacao_Dado` | Novo, *enumeração {provisorio, validado}*: a carga sai provisória até o contador validar (mecanismo do Bloco 3, área de aprovação `validacao_dado_legal`). |
| `Cad_Obrigacao_Leiaute_Versao` | `ID_Instancia_Aprovacao` | Novo, *referência (Mov_Aprovacao_Instancia, opcional)*: a validação do contador. |
| `Mov_Ecf_Importacao_Bloco` | `Versao_Leiaute` | Alterado: de código (até 20) para `ID_Leiaute_Versao`, referência a `Cad_Obrigacao_Leiaute_Versao`; a versão deixa de ser texto livre. |
| `Mov_Ecf_Importacao_Registro_Campo` | `Nome_Campo` | Alterado (Q88-11, opção 1, D-N319): troca o nome em texto por `ID_Leiaute_Campo`, referência ao campo do leiaute. |

**Duas entidades novas, com vigência** (a vigência permite registrar uma correção do manual numa edição nova sem perder a anterior):

`Cad_Obrigacao_Leiaute_Registro` *(Vigência: sim)*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Leiaute_Registro** | *identificador* | --- |
| **ID_Leiaute_Registro_Versao** | *identificador da versão* | Chave primária da versão (tabela física `Cad_Obrigacao_Leiaute_Registro_Versao`); Fase 0, seção 2. |
| **ID_Leiaute_Versao** | *referência (Cad_Obrigacao_Leiaute_Versao) --- identidade* | O leiaute a que o registro pertence. |
| **Codigo_Registro** | *código (até 4) --- identidade* | O REG: 0000, X292, Y520, W100 e assim por diante. |
| **Bloco** | *código (1)* | A letra do bloco (0, C, E, J, K, L, M, N, P, Q, S, T, U, V, W, X, Y, 9). |
| **Nivel_Hierarquico** | *número* | Nível do registro na hierarquia do manual. |
| **ID_Leiaute_Registro_Pai** | *referência (Cad_Obrigacao_Leiaute_Registro, autorreferência, opcional)* | O registro pai da hierarquia; vazio nos de nível 0 e 1 sem pai. |
| **Ocorrencia** | *enumeração {um_um, zero_um, um_n, zero_n, outra}* | A ocorrência do manual (1:1, 0:1, 1:N, 0:N); `outra` cobre os poucos casos limitados (por exemplo 0:12 e 1:13), com o limite em `Ocorrencia_Maxima`. |
| **Ocorrencia_Maxima** | *número, opcional* | O máximo de ocorrências quando o manual fixa um limite. |
| **Campos_Chave** | *texto, opcional* | Os campos que identificam o registro (por exemplo, `TIP_EXT, PAIS, FORMA_PAG, NAT_OPER` no Y520). |
| **Descricao** | *texto* | O nome do registro no manual. |
| **Vigencia_Inicio / Vigencia_Fim / Motivo_Vigencia** | *data / data / texto, opcional* | Trio padrão; 31/12/9999 quando em aberto. |

`Cad_Obrigacao_Leiaute_Campo` *(Vigência: sim)*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Leiaute_Campo** | *identificador* | --- |
| **ID_Leiaute_Campo_Versao** | *identificador da versão* | Chave primária da versão (tabela física `Cad_Obrigacao_Leiaute_Campo_Versao`). |
| **ID_Leiaute_Registro** | *referência (Cad_Obrigacao_Leiaute_Registro) --- identidade* | O registro a que o campo pertence. |
| **Numero_Campo** | *número --- identidade* | A posição do campo no registro (o REG é o 1). |
| **Nome_Campo** | *código (até 40)* | O nome no manual (`IND_OP_EXT`, `VL_PERIODO` e assim por diante). |
| **Descricao** | *texto, opcional* | A descrição resumida do campo. |
| **Tipo_Dado** | *enumeração {caractere, numerico}* | C ou N do manual. |
| **Tamanho** | *número, opcional* | O tamanho; vazio quando o manual traz traço (campo de tamanho livre). |
| **Decimais** | *número, opcional* | As casas decimais, nos numéricos. |
| **Valores_Validos** | *texto, opcional* | A lista de valores válidos do manual (por exemplo `0; 1; 2; 3`), ou o nome da tabela dinâmica quando os valores vêm de tabela externa. |
| **Eh_Obrigatorio** | *booleano* | A coluna "Obrigatório" do manual. |
| **Vigencia_Inicio / Vigencia_Fim / Motivo_Vigencia** | *data / data / texto, opcional* | Trio padrão. |

**Regras.**
1. **O que a validação de estrutura confere por este cadastro:** registro existente no leiaute, posição na hierarquia (pai e ocorrência), número de campos, tipo, tamanho, obrigatório e valores válidos. Os **textos das regras do manual** (as `REGRA_*` de cada campo, por exemplo `REGRA_TRIBUT_INVALIDA`) **não** entram neste cadastro: são regras de negócio entre campos, e não proponho guardá-las agora (se você quiser, é um desenho à parte).
2. **Carga do leiaute 12:** eu extraio do Manual (622 páginas) os registros e campos para um arquivo de carga, que é conferido por amostra e contra os índices do próprio manual (a lista de registros e a tabela hierárquica), e entra **provisório** até o contador validar (`Situacao_Dado` da versão). Pelo índice do manual são da ordem de 190 registros (blocos 0, C, E, J, K, L, M, N, P, Q, S, T, U, V, W, X, Y e 9), e alguns milhares de campos; a contagem exata sai na carga.
3. **Tabelas dinâmicas** (as de códigos do X292, X360, X366, X375 e outros, na planilha enviada por Alberto, lida na seção 8.3): em `Valores_Validos` o campo aponta o código da tabela (`Cad_Ecf_Tabela_Dinamica.Codigo_Tabela`); as tabelas externas de outro tipo (NCM, país) são apontadas pelo nome.
4. Só as versões **com leiaute carregado e validado** aceitam importação; versão sem cadastro bloqueia a importação com mensagem clara, em vez de aceitar por palpite (o programa nunca decide sozinho que um arquivo "parece" bom).
5. Mudar o leiaute (leiaute 13) é: nova linha em `Cad_Obrigacao_Leiaute_Versao`, carga de registros e campos, validação do contador. As importações antigas continuam ligadas à versão em que foram feitas.
6. O mesmo cadastro serve depois a outras escriturações (ECD, EFD), se você quiser; nesta etapa só a ECF é carregada.

**Custo da proposta:** 2 entidades e 27 campos (19 próprios mais 8 do padrão de vigência: o identificador da versão e o trio, em cada uma), 3 campos novos e 1 alterado em `Cad_Obrigacao_Leiaute_Versao`, 1 alterado em `Mov_Ecf_Importacao_Bloco`, e 1 alterado em `Mov_Ecf_Importacao_Registro_Campo` (confirmado pela Q88-11). A estimativa anterior ("cerca de 18 campos") não contava as colunas padrão de vigência.

**Duas dúvidas.** (Q88-13) Você me passa a planilha das **tabelas dinâmicas** da ECF (o link da página dos manuais da Receita), para eu ler os códigos dos X292, X360, X366, X370 e outros? Sem ela o leiaute da estrutura fica completo, mas as tabelas de códigos não. (Q88-14) A carga do leiaute 12 pode ser extraída do manual por mim, entrando **provisória** até o contador validar, como descrito na regra 2? Recomendo que sim.

### 8.3 As tabelas dinâmicas da ECF (planilha de 24/09/2026; Q88-13, respondida por Alberto)

> Alberto enviou a planilha `Tabelas_Dinamicas_ECF_Leiaute_12_24_09_2026_AC_2025_SIT_ESP_2026.xlsx`. Li todas as abas; nada foi aplicado ao dicionário.

**O que a planilha traz.** Um índice e **78 tabelas, com 27.842 linhas** (contadas uma a uma, sem os cabeçalhos), de quatro tipos:

| Grupo | Tabelas | Linhas (aprox.) | Colunas |
|---|---|---:|---|
| **Planos de contas referenciais** (patrimoniais e de resultado) | L100A/B/C, L300A/B/C, P100A/B, P150A/B, S100, S150, U100A a E, U150A a E (22 abas) | 22.462 | Código, descrição, DT_INI, DT_FIM, tipo (S sintética, A analítica), conta superior, nível, natureza (1 ativo, 2 passivo, 3 patrimônio líquido, 4 resultado), orientações |
| **Linhas de cálculo e de informação** | L210, M300A/R/B/C, M350A/R/B/C, N500 a N670, P130 a P500, S200 a S700, T120 a T181, U180, U182, V100, X292, X360, X366, X375A a E, X390 a X510, Y681 (54 abas) | 4.350 | Código, descrição, DT_INI, DT_FIM, tipo da linha (R rótulo, E editável, CA cálculo alterável, CNA cálculo não alterável), formato (N, NS, LD, T, TD, D), fórmula, tipo de lançamento e relacionamento (só nas M300 e M350), orientações |
| **Tabela padrão da Parte B** | `ParteB_Padrao` | 126 | Código, descrição, DT_INI, DT_FIM, tributo (I, C ou A) |
| **Relacionamento da Parte B com M300 e M350** | `ParteB_ParteA` | 904 | Código da Parte B, relacionamento possível, DT_INI, DT_FIM, código de qualificação (01, 02, 03) |

**Achados da leitura**

1. O **X370 e o X371 não estão na planilha**: os campos deles usam tabelas externas de outro tipo (NCM, país), citadas no manual como `TABELA:`. A frase da seção 2 deste documento ("as linhas do X292, X360, X366 e X370") estava errada quanto ao X370; a planilha cobre o X292, X360, X366 e X375A a E.
2. **Repetições:** `L100B`, `P100B` e `U100B` são idênticas (4.080 linhas, todas com fim de vigência preenchido); `L300B` e `P150B` também; `L100C` e `U100C` também. Guardar cada aba por inteiro triplicaria essas linhas.
3. O dicionário **já tem** o plano referencial (`Cad_Plano_Referencial` e `Cad_Plano_Referencial_Conta`, feitos para a ECD) e **já tem** `Cad_Lalur_Tabela_Dinamica` (linhas do M300 e do M350), mas os dois são menores que a planilha: o plano não tem tipo sintética/analítica, nível nem orientações, e o segmento é lista fixa de três valores (geral, imune ou isenta, outro), enquanto a planilha tem nove segmentos; a tabela do e-Lalur não tem o tipo da linha, o formato nem a fórmula, e o tipo de lançamento dela (adição, exclusão, compensação) **não tem o valor "lucro" (L)**, que o campo `TIPO_LANCAMENTO` do M300 aceita (A, E, P e L, página 245 do manual).
4. As **fórmulas** das linhas CA e CNA (por exemplo `SE (0010.COD_QUALIF_PJ( ) = "01") ENTAO ...`) são texto do leiaute da própria Receita.
5. Dois códigos da `ParteB_ParteA` (2005 e 2210) têm início de vigência **01/01/0218**, que parece erro de digitação da Receita para 2018. Não corrijo: a carga guarda como publicado, marca a linha e deixa para o contador.
6. Os tipos vêm às vezes com espaço no fim (`E `) e a aba `M350B` traz o título `M305B`; a carga normaliza o espaço e guarda o título como veio.

**Proposta (D-N321, aprovada por Alberto em 20/10/2026: "Sim para todas", Q88-16, Q88-17 e Q88-18).** Um cadastro único, ligado ao cadastro de leiaute da seção 8.2, para as tabelas e as linhas, e o aproveitamento dos planos que já existem:

`Cad_Ecf_Tabela_Dinamica` *(Vigência: não; uma linha por aba da planilha)*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Tabela_Dinamica** | *identificador* | --- |
| **ID_Leiaute_Versao** | *referência (Cad_Obrigacao_Leiaute_Versao) --- identidade* | O leiaute a que a tabela pertence (ECF, leiaute 12). |
| **Codigo_Tabela** | *código (até 10) --- identidade* | O nome da aba: L100A, M300A, X292, ParteB_Padrao e assim por diante. |
| **Descricao** | *texto* | O título do índice, como veio. |
| **Tipo_Tabela** | *enumeração {linhas, plano_referencial, parte_b_padrao, parte_b_relacionamento}* | Os quatro grupos da tabela acima. |
| **ID_Plano_Referencial** | *referência (Cad_Plano_Referencial, opcional)* | Só nas de plano referencial: as contas ficam no plano, e as abas idênticas (L100B, P100B e U100B) apontam para o mesmo plano, sem repetir linha. |

`Cad_Ecf_Tabela_Dinamica_Linha` *(Vigência: sim; vale para as tabelas de linhas e para a tabela padrão da Parte B)*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Tabela_Linha** | *identificador* | --- |
| **ID_Tabela_Linha_Versao** | *identificador da versão* | Chave primária da versão (tabela física `Cad_Ecf_Tabela_Dinamica_Linha_Versao`). |
| **ID_Tabela_Dinamica** | *referência (Cad_Ecf_Tabela_Dinamica) --- identidade* | A tabela da linha. |
| **Codigo** | *código (até 60) --- identidade* | O código da linha como publicado (`2`, `1.01`, `2005`), guardado em texto. |
| **Descricao** | *texto* | --- |
| **Tipo_Linha** | *enumeração {rotulo, editavel, calculo_alteravel, calculo_nao_alteravel}, opcional* | R, E, CA e CNA do manual (seção 2.9); vazio na tabela padrão da Parte B. |
| **Formato** | *código (até 3), opcional* | Como publicado: N, NS, LD, T, TD, D; o significado de cada um é conferido na carga com o manual. |
| **Formula** | *texto, opcional* | A fórmula publicada, como texto. **Não proponho interpretá-la nem executá-la**; é referência para o cálculo que o ERP já tem desenhado (Lalur, Fase 2). |
| **Tipo_Lancamento** | *enumeração {adicao, exclusao, compensacao_prejuizo, lucro}, opcional* | Só nas M300 e M350 (A, E, P e L). |
| **Indicador_Relacao** | *texto (até 20), opcional* | Os valores de IND_RELACAO que a linha aceita (1 a 4), como publicado (`1 ou 3`). |
| **Tributo** | *enumeração {irpj, csll, ambos}, opcional* | Na tabela padrão da Parte B (I, C, A) e onde a aba traz. |
| **Orientacoes** | *texto, opcional* | O texto de orientação publicado. |
| **Vigencia_Inicio / Vigencia_Fim / Motivo_Vigencia** | *data / data / texto, opcional* | Trio padrão: DT_INI e DT_FIM como publicados (DDMMAAAA vira data; vazio vira 31/12/9999). |

`Cad_Ecf_Parte_B_Relacionamento` *(Vigência: sim; uma linha por linha da aba ParteB_ParteA)*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Parte_B_Relacionamento** | *identificador* | --- |
| **ID_Parte_B_Relacionamento_Versao** | *identificador da versão* | Chave primária da versão (tabela física `Cad_Ecf_Parte_B_Relacionamento_Versao`). |
| **ID_Tabela_Linha_Parte_B** | *referência (Cad_Ecf_Tabela_Dinamica_Linha) --- identidade* | O código da Parte B (linha da `ParteB_Padrao`). |
| **Relacionamento_Possivel** | *código (até 20) --- identidade* | O código relacionado, como publicado (`60.15`, `173`, `88.30`). O que ele aponta (linha do M300 ou M350, ou conta) é conferido na carga. |
| **Codigo_Qualificacao_Pj** | *código (2) --- identidade* | 01, 02 ou 03 (as 904 linhas trazem uma das três). |
| **Vigencia_Inicio / Vigencia_Fim / Motivo_Vigencia** | *data / data / texto, opcional* | Trio padrão; as duas linhas com 01/01/0218 entram marcadas. |

**O que muda no que já existe**

| **Entidade** | **Mudança** |
|---|---|
| `Cad_Lalur_Tabela_Dinamica` | **Sai**: as linhas do M300 e do M350 passam a ser linhas de `Cad_Ecf_Tabela_Dinamica_Linha` (suas 9 colunas têm correspondente nela; o valor "lucro" passa a existir). |
| `Mov_Lalur_Lancamento_Parte_A` | `ID_Lalur_Tabela` passa a referenciar `Cad_Ecf_Tabela_Dinamica_Linha` (1 campo alterado). |
| `Cad_Plano_Referencial` | `Segmento` (lista fixa de três) vira `ID_Segmento`, referência a um domínio de `Cad_Classe_Sistema` (`segmento_plano_referencial`, nove valores: PJ em geral, financeiras, seguradoras e previdência aberta, TEF e SAF, imunes e isentas em geral, associação de poupança e empréstimo, previdência aberta sem fins lucrativos, previdência fechada e partidos políticos), pela regra de enumerações que podem crescer (D-N305). 1 campo alterado, 1 domínio novo. |
| `Cad_Plano_Referencial_Conta` | +`Tipo_Conta` (*enumeração {sintetica, analitica}*), +`Nivel` (*número*), +`Orientacoes` (*texto, opcional*): 3 campos novos. |

**Regras.** (1) A carga das 78 abas é **provisória** até o contador validar, como a do leiaute (D-N320). (2) `Valores_Validos` dos campos do leiaute (seção 8.2) aponta para o `Codigo_Tabela`: a validação de estrutura confere o código de cada linha importada na tabela. (3) Os códigos das linhas só valem na janela de vigência; um código fora da janela é erro de validação, como já é nos planos referenciais. (4) A carga lê a planilha como publicada e **não corrige** nenhum dado.

**Custo da proposta:** 3 entidades novas (6, 15 e 8 campos: 29 campos) e 1 que sai (9 campos), 3 campos novos em `Cad_Plano_Referencial_Conta`, 2 campos alterados (1 em `Mov_Lalur_Lancamento_Parte_A`, 1 em `Cad_Plano_Referencial`) e 1 domínio novo (9 valores). Resultado líquido: **2 entidades a mais e 23 campos a mais**.

**Três dúvidas.** (Q88-16) Substituir `Cad_Lalur_Tabela_Dinamica` pelo cadastro geral de linhas (inclusive o valor "lucro" do tipo de lançamento), em vez de manter as duas? Recomendo substituir, para ter uma só fonte. (Q88-17) Ajustar os planos referenciais como descrito (segmento em domínio, tipo, nível e orientações), com as abas idênticas apontando para o mesmo plano? Recomendo que sim. (Q88-18) A tabela padrão da Parte B ficar como linhas do cadastro geral e o relacionamento com M300 e M350 como entidade própria, com os dois códigos de 2018 marcados para o contador (item 5)? Recomendo que sim.

### 8.4 Alteração futura: importação derivada (Q88-15, resposta de Alberto)

> Q88-15: "Sim." Mudar um valor de uma importação já gravada é feito criando uma **importação derivada**: cópia com a alteração, marcada e ligada à original, sem sobrescrever as linhas da original; o arquivo regerado sai da derivada.

**Como fica (D-N322).**
1. A importação **original nunca muda**: linhas, campos, arquivo e hash ficam como entraram, como histórico.
2. A **derivada** é uma nova linha de `Mov_Ecf_Importacao_Bloco` que aponta para a original, com cópia de todas as linhas e campos e a alteração feita nos campos que mudaram (que ficam marcados).
3. A linha de um registro alterado é **remontada a partir dos campos**, no formato do leiaute da versão (seção 8.2); as linhas não alteradas mantêm a linha original como veio. Por isso a derivada precisa passar de novo pela validação de estrutura, e pela conferência do perfil e do Y520, que valem como nas demais importações.
4. O arquivo regerado sai da **derivada**, na ordem do arquivo, e é guardado no GED com o hash novo.
5. Vale, para o ano-calendário, a **importação validada mais recente** (regra da seção 8.1): a derivada validada substitui a original como a atual, e a original continua consultável.
6. Uma derivada pode ter outra derivada (cadeia), sempre apontando para a anterior.

**Campos (3 novos)**

| **Entidade** | **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|---|
| `Mov_Ecf_Importacao_Bloco` | **ID_Importacao_Origem** | *referência (Mov_Ecf_Importacao_Bloco, opcional)* | A importação de que esta é cópia; vazio na importação original (arquivo vindo de fora). Importação com este campo preenchido é derivada. |
| `Mov_Ecf_Importacao_Bloco` | **Motivo_Alteracao** | *texto, opcional* | Por que foi derivada (obrigatório quando `ID_Importacao_Origem` está preenchido). Quem derivou e quando já vêm de `ID_Usuario` e `Data_Hora_Importacao`. |
| `Mov_Ecf_Importacao_Registro_Campo` | **Eh_Alterado** | *booleano* | Verdadeiro nos campos que a derivada mudou em relação à origem; falso nos copiados. |

**Não decidido (não proponho aqui):** quem tem permissão para derivar uma importação e se a derivada exige aprovação do contador; ficam para o mecanismo de permissões e aprovações já existente, a menos que você queira uma regra própria.

**Custo:** 3 campos, nenhuma entidade nova.

## 9. Decisões propostas, efeito e perguntas

| Decisão | Entidades | Campos | O que muda |
|---|---:|---:|---|
| D-N306 (resposta de Alberto, 20/10/2026) | 0 | 0 | Os limites da ECF são parâmetros com vigência, nunca código; já era assim, e vale para os três desta seção 6 |
| D-N307 (**aprovada por Alberto**, Q88-1) | 0 | 0 | `indicador_perfil_ecf`: de 9 para 28 valores (1 retirado, 20 novos) |
| D-N308 (**aprovada por Alberto**, Q88-2) | 0 | 0 | `operacao_parte_relacionada` vira `operacao_vinculada_ou_favorecida`; regra de derivação corrigida |
| D-N309 (**aprovada por Alberto**, Q88-5) | 0 | 0 | Q76-4 fechada pelo manual; X291 sai das notas |
| D-N310 (**aprovada por Alberto**, Q88-3) | 0 | 0 | `parametro_ecf`: +`limite_cartao_exterior_anual` (carga 120.000); fundamento dos outros dois passa ao manual; os três valores provisórios até o contador aprovar |
| D-N311 (**aprovada por Alberto**, Q88-4) | 0 | 0 | Tabela de conferência com 21 linhas no lugar da de 8, só em aviso, sem os registros que dependem do 0010 |
| D-N314 (Q76-5, resposta de Alberto, documento 87) | 0 | 0 | O Y520 vem do arquivo importado do bloco Y; o ERP não guarda câmbio |
| D-N316 (Q88-9, resposta de Alberto) | 0 | 0 | **Superada pela D-N317** (a entidade só do Y520 não é mais necessária) |
| D-N317 (Q88-10, resposta de Alberto) | 2 | 11 | `Mov_Ecf_Importacao_Registro` e `Mov_Ecf_Importacao_Registro_Campo`: todas as linhas dos registros importados |
| D-N318 (Q88-12, resposta de Alberto) | 2 | 30 | `Cad_Obrigacao_Leiaute_Registro` e `Cad_Obrigacao_Leiaute_Campo` (27 campos); em `Cad_Obrigacao_Leiaute_Versao`: +3 campos e 1 alterado; 1 campo alterado em `Mov_Ecf_Importacao_Bloco` e 1 em `Mov_Ecf_Importacao_Registro_Campo` (confirmado pela Q88-11) |
| D-N325 (Q88-8a, 8b e 8c, respostas de Alberto) | 0 | 0 | Lista de tipos de vinculação como está (art. 4º, § 1º, Lei 14.596); arranjos sem personalidade como `outra_parte_relacionada` por decisão do contador; sem `grupo_consolidado` |
| D-N324 (Q88-7, resposta de Alberto) | 0 | 0 | Leitura da empresa mista (X360 sem X292) confirmada; os dois tipos de Y520 convivem no mesmo arquivo, conferência só em aviso; o X291 não existe |
| D-N323 (Q88-6, resposta de Alberto) | 0 | 0 | Os três limites da ECF valem para o ano-calendário 2026: `Vigencia_Inicio` = 01/01/2026 na carga de `Cad_Ecf_Parametro`, sem histórico anterior; seguem provisórios até o contador aprovar |
| D-N322 (Q88-15, resposta de Alberto) | 0 | 3 | `ID_Importacao_Origem` e `Motivo_Alteracao` em `Mov_Ecf_Importacao_Bloco`, `Eh_Alterado` em `Mov_Ecf_Importacao_Registro_Campo`: alteração futura por importação derivada, sem sobrescrever a original |
| D-N321 (**aprovada por Alberto**, Q88-16, Q88-17 e Q88-18, seção 8.3) | 2 | 23 | Cadastro geral das tabelas e linhas (3 entidades novas, 29 campos), `Cad_Lalur_Tabela_Dinamica` sai (9 campos), planos referenciais ajustados (3 campos novos, 2 alterados, 1 domínio de 9 valores) |
| D-N320 (Q88-14, resposta de Alberto) | 0 | 0 | A carga do leiaute 12 (cerca de 190 registros e alguns milhares de campos) é extraída do manual por mim, entra provisória e só vale depois da validação do contador; é gerada na consolidação |
| D-N319 (Q88-11, resposta de Alberto) | 0 | 0 | Opção 1: as duas entidades da D-N317 ficam como desenhadas (linha original mais campos separados) |
| D-N315 (**aprovada por Alberto**, seção 8) | 0 | 0 | Conferência do Y520: tipo R quando `IND_REC_EXT` é sim e tipo P quando `IND_PGTO_EXT` é sim, sem proibir o outro; o conceito de vinculada fica com o contador (D-N312) |
| D-N312 (Q76-3, resposta de Alberto, documento 87) | 0 | 2 | `ID_Usuario_Confirmacao` e `Data_Hora_Confirmacao` em `Cad_Participante_Vinculacao`; só o contador cria e altera |
| **Total** | **6** | **69** | 6 entidades, 66 campos, 5 campos alterados, 1 domínio novo (9 valores), 21 valores de domínio, 1 linha de carga e a carga do leiaute 12 (cerca de 190 registros e alguns milhares de campos) |

Contagem de partida (revisão 16): 900 entidades e 9.672 campos; este documento soma 6 entidades e 69 campos (D-N312, D-N317, D-N318, D-N321 e D-N322).

### 9.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q88-1 | O domínio do perfil leva os 28 indicadores de sim ou não do registro 0020, com os valores renomeados da seção 3 (D-N307)? | **Respondida por Alberto: sim (D-N307, seção 3)** |
| Q88-2 | O indicador de vinculada passa a incluir tributação favorecida e regime privilegiado, com a interposta pessoa só por confirmação do contador (D-N308)? | **Respondida por Alberto: sim (D-N308, seção 4)** |
| Q88-3 | Acrescentar o limite de R$ 120.000 por ano de cartão como parâmetro, e deixar os três valores provisórios até o contador aprovar (D-N310)? | **Respondida por Alberto: sim ("os valores legais, todos parâmetros")** |
| Q88-4 | Adotar a tabela de conferência de 21 linhas, só em aviso, e deixar fora os registros que dependem do 0010 (D-N311)? | **Respondida por Alberto: sim (seção 7)** |
| Q88-5 | Fechar a Q76-4 pelo manual: empresa mista tem `IND_OP_VINC` sim e entrega a família X360, sem X292; o X291 sai das notas (D-N309)? | **Respondida por Alberto: sim (D-N309, seção 5.1; o X291 não existe no manual)** |
| Q88-9 | Y520 importado (D-N314): o ERP guarda só o arquivo do bloco Y, como `Mov_Ecf_Importacao_Bloco` já faz, ou também as linhas lidas (país, forma, natureza e valor), para conferir o total com a contabilidade e mostrar o que vai na ECF? | **Respondida por Alberto: guardar tudo (D-N316)** |
| Q88-10 | "Guardar tudo" é o arquivo mais as linhas do Y520 (seção 8.1), e não as linhas de todos os registros importados? | **Respondida por Alberto: guardar todas as linhas importadas, para regerar o arquivo ou alterar no futuro (D-N317)** |
| Q88-11 | Adotar as duas entidades (linha original mais campos separados) ou só a das linhas (seção 8.1)? | **Respondida por Alberto: opção 1, as duas entidades (D-N319)** |
| Q88-15 | "Alteração futura": mudar um valor de uma importação já gravada é feito criando uma importação derivada (cópia com a alteração, marcada, ligada à original), sem sobrescrever as linhas da original; o arquivo regerado sai da derivada? | **Respondida por Alberto: sim (D-N322, seção 8.4)** |
| Q88-12 | O leiaute de cada versão (registros e campos) fica num cadastro com vigência, e não no programa? | **Respondida por Alberto: sim (D-N318, seção 8.2)** |
| Q88-13 | Você me passa a planilha das tabelas dinâmicas da ECF (link da página dos manuais) para ler os códigos do X292, X360, X366, X370 e outros? | **Respondida por Alberto: enviou a planilha de 24/09/2026 (seção 8.3)** |
| Q88-16 | Substituir `Cad_Lalur_Tabela_Dinamica` pelo cadastro geral de linhas, com o valor "lucro" no tipo de lançamento (seção 8.3)? | **Respondida por Alberto: sim (D-N321)** |
| Q88-17 | Ajustar os planos referenciais (segmento em domínio, tipo, nível e orientações), com as abas idênticas apontando para o mesmo plano? | **Respondida por Alberto: sim (D-N321)** |
| Q88-18 | Tabela padrão da Parte B como linhas do cadastro geral e o relacionamento com M300 e M350 como entidade própria, com os dois códigos de 2018 marcados para o contador? | **Respondida por Alberto: sim (D-N321)** |
| Q88-14 | A carga do leiaute 12 pode ser extraída do manual por mim e entrar provisória até o contador validar? | **Respondida por Alberto: sim (D-N320)** |

### 9.2 Para o contador

| Nº | Pergunta | Se não vier |
|---|---|---|
| Q88-6 | Os três valores (R$ 100.000; R$ 2,26 bi ou € 750 mi; R$ 120.000 em cartão) valem para o ano-calendário 2026 e desde quando? | **Respondida por Alberto: valem para 2026, vigência desde 01/01/2026, sem histórico anterior (D-N323); seguem provisórios até o contador aprovar** |
| Q88-7 | Empresa mista: a leitura da tabela de registros está certa (X360 sem X292)? A Receita aceita os dois tipos de Y520 no mesmo arquivo? | **Respondida por Alberto: sim (D-N324, seção 5.2); o X291 não existe; Y520 com os dois tipos a conferir no validador da Receita** |
| Q88-8 | O conceito de vinculada da ECF é o da Lei 14.596, art. 4º? (o contador passa a **preencher** a vinculação, D-N312) | **Respondida por Alberto (D-N325): 8a sim, 8b sim, 8c não (seção 4.1)** |

## 10. O que deixa de estar aberto

**Q76-1 e Q87-17** (o Manual da ECF) ficam respondidas, com a ressalva das tabelas dinâmicas (planilha à parte, não lida). **Q76-4** fecha com a Q88-5. **Q76-2**: os valores têm fonte oficial; falta o contador aprovar (Q88-6) e, por isso, ficam provisórios. **Q76-3** foi respondida por Alberto (D-N312); resta o contador confirmar o conceito (Q88-8). **Q76-5** foi respondida por Alberto (D-N314: o Y520 vem do arquivo importado; D-N317: guardar todas as linhas importadas); a **Q88-11** foi respondida (D-N319, opção 1: as duas entidades). **Q88-12** foi respondida (D-N318: o leiaute de cada versão vai para cadastro com vigência); a **Q88-14** foi respondida (D-N320: carga extraída do manual, provisória até o contador validar); a **Q88-13** foi respondida (planilha lida, seção 8.3, e a D-N321 aprovada: Q88-16, Q88-17 e Q88-18 respondidas com sim); a **Q88-15** foi respondida (D-N322: alteração futura por importação derivada). **Q76-2**: Alberto aprovou a seção 6 (todos os valores legais são parâmetros).

# Origem: documento 91

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Plano Referencial da ECF por Segmento da Empresa — Documento 91

*Desenho para aprovação, a partir das suas respostas de 20/10/2026 sobre o plano compartilhado por segmentos diferentes, sobre a vigência do leiaute e sobre as perguntas Q91-1 e Q91-2 (seção 9). Consolidado em 20/10/2026 na revisão 18 (documento 92): D-N327 a D-N331 entraram no dicionário e a carga foi regerada; ficaram de fora a Q91-10 e as Q91-3, Q91-4, Q91-5 e Q91-6, sem resposta. Depois de respondidas, entraram na revisão 19 (documento 95): Q91-10 (4 campos), Q91-4 (bloqueio), Q91-5 (vigência do plano e das contas), Q91-3 (segmento nas abas M300, M350 e N630 A, B e C, na carga) e Q91-6 (texto). O texto abaixo é o da proposta. Os nomes de campo abaixo são meus, não seus.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

Você decidiu três coisas: não deixar plano referencial duplicado; nos planos que se diferenciam, identificar qual segmento cada um atende, para facilitar o relacionamento entre o plano de contas da empresa e o de referência; e guardar o segmento no cadastro da empresa, para o ERP saber qual plano referencial usar. Sobre a vigência, você confirmou que, na troca de plano, a vigência do plano antigo termina um dia antes do início da nova e o novo entra com vigência aberta (31/12/9999).

Conferi o desenho com a planilha e achei um ponto que muda a proposta: **o segmento sozinho não escolhe o plano.** No segmento "PJ em geral" há planos diferentes para lucro real e para lucro presumido, e o plano patrimonial é diferente do plano de resultado. A escolha precisa de três dados da empresa e da tabela: o **segmento**, a **forma de tributação** e a **finalidade** (patrimonial ou de resultado). A seção 3 traz a matriz completa das 22 tabelas de plano e dos 18 planos.

A proposta não cria entidade nova. Ela acrescenta **3 campos** em `Cad_Ecf_Tabela_Dinamica`, tira **1 campo** de `Cad_Plano_Referencial` e acrescenta **2 campos** em `Cad_Empresa_Perfil_Fiscal` (o segmento e a forma de tributação, esta com a lista do manual: seção 9). O plano continua único e passa a servir a vários segmentos pelas tabelas que apontam para ele.

## 2. O que você decidiu

**D-N327 (plano e segmento).** Sem plano duplicado (já era a regra da D-N321: as abas idênticas apontam para o mesmo plano). Cada plano identifica os segmentos que atende. O cadastro da empresa guarda o segmento, e é por ele que o ERP escolhe o plano referencial.

**D-N328 (vigência).** Na troca, a vigência anterior termina um dia antes do início da nova, e a nova entra com fim 31/12/9999. É a convenção da Fase 0, e confirma a carga do leiaute 12 (início 01/01/2025, fim 31/12/9999).

## 3. Como o plano é escolhido hoje na planilha

A planilha traz 22 abas de plano referencial, e várias apontam para o mesmo plano. As abas de "linhas" que também variam por segmento estão na Q91-3. As colunas "Forma de tributação" e "Segmento" abaixo foram lidas por mim do título de cada aba; vale conferir.

| Aba | Forma de tributação | Segmento | Finalidade | Plano |
|--------|------------------------|-----------------------------------------|---------------|------------|
| L100A | lucro real | PJ em geral | patrimonial | Plano 01 |
| L100B | lucro real | financeiras | patrimonial | Plano 02 |
| L100C | lucro real | seguradoras e previdência aberta | patrimonial | Plano 03 |
| L300A | lucro real | PJ em geral | resultado | Plano 04 |
| L300B | lucro real | financeiras | resultado | Plano 05 |
| L300C | lucro real | seguradoras e previdência aberta | resultado | Plano 06 |
| P100A | lucro presumido | PJ em geral | patrimonial | Plano 07 |
| P100B | lucro presumido | financeiras | patrimonial | Plano 02 |
| P150A | lucro presumido | PJ em geral | resultado | Plano 08 |
| P150B | lucro presumido | financeiras | resultado | Plano 05 |
| S100 | TEF/SAF | TEF e SAF | patrimonial | Plano 09 |
| S150 | TEF/SAF | TEF e SAF | resultado | Plano 10 |
| U100A | imune ou isenta | imunes e isentas em geral | patrimonial | Plano 11 |
| U100B | imune ou isenta | associação de poupança e empréstimo | patrimonial | Plano 02 |
| U100C | imune ou isenta | previdência aberta sem fins lucrativos | patrimonial | Plano 03 |
| U100D | imune ou isenta | previdência fechada | patrimonial | Plano 12 |
| U100E | imune ou isenta | partidos políticos | patrimonial | Plano 13 |
| U150A | imune ou isenta | imunes e isentas em geral | resultado | Plano 14 |
| U150B | imune ou isenta | associação de poupança e empréstimo | resultado | Plano 15 |
| U150C | imune ou isenta | previdência aberta sem fins lucrativos | resultado | Plano 16 |
| U150D | imune ou isenta | previdência fechada | resultado | Plano 17 |
| U150E | imune ou isenta | partidos políticos | resultado | Plano 18 |

Três leituras desta tabela:

- **O Plano 02** serve a três abas de formas de tributação diferentes (lucro real e presumido das financeiras, e imune ou isenta da associação de poupança e empréstimo). O **Plano 03** serve a seguradoras (lucro real) e a previdência aberta sem fins lucrativos (imune ou isenta). O **Plano 05** serve às financeiras no lucro real e no presumido. Por isso o segmento não pode ficar no plano como um valor só.
- **A forma de tributação só desempata** no segmento "PJ em geral" (Plano 01 e 04 para lucro real, 07 e 08 para presumido). Nos outros segmentos o plano não muda com ela, mas a aba muda, e é a aba que a ECF usa.
- **Cada combinação de forma de tributação, segmento e finalidade aparece uma só vez** nas 22 abas. Então a aba é a unidade certa para guardar essas três informações: nenhuma combinação aponta para dois planos.

## 4. Proposta de campos

### 4.1 `Cad_Ecf_Tabela_Dinamica` (3 campos novos, os três opcionais)

Preenchidos nas abas de plano referencial (Tipo_Tabela = plano_referencial); vazios nas demais, até a Q91-3.

| Campo | Tipo | Regra |
|-------------|-------------------------------------------|-------------------------------------------|
| `ID_Segmento` | referência (`Cad_Classe_Sistema`, domínio = `segmento_plano_referencial`), opcional | O segmento que a aba atende, lido do título (os nove segmentos da D-N321). |
| `Forma_Tributacao` | enumeração {lucro_real, lucro_presumido, tef_saf, imune_isenta}, opcional | A forma de tributação a que a aba se aplica. Enumeração fechada pelas quatro famílias de aba da planilha (L, P, S e U); se a Receita criar uma quinta, vira domínio, pela regra da D-N305. |
| `Finalidade_Plano` | enumeração {patrimonial, resultado}, opcional | Contas patrimoniais (série 100) ou contas de resultado (série 150 ou 300). |

### 4.2 `Cad_Plano_Referencial` (1 campo sai)

`ID_Segmento` sai. Um plano passa a servir a vários segmentos, e o segmento de cada um está nas abas que apontam para ele. Continua valendo que o plano é uma edição da tabela por leiaute (`Leiaute_Sped`), sem duplicar linha.

### 4.3 `Cad_Empresa_Perfil_Fiscal` (2 campos novos, depois da Q91-1 e da Q91-2)

| Campo | Tipo | Regra |
|--------------------|----------------------------------------|----------------------------------------|
| `ID_Segmento_Plano_Referencial` | referência (`Cad_Classe_Sistema`, domínio = `segmento_plano_referencial`) | O segmento da empresa para escolher o plano referencial. Obrigatório (Q91-2, resposta sim). Como o perfil tem vigência, o segmento pode mudar no tempo (por exemplo, uma empresa que passa a ser financeira), e a ECF usa o do período da escrituração. Não confundir com `ID_Segmento_Csll`: são domínios diferentes (a CSLL usa a divisão da LC 224 e da LC 105; o plano usa a divisão da planilha da RFB). |
| `ID_Forma_Tributacao_Ecf` | referência (`Cad_Classe_Sistema`, domínio = `forma_tributacao_ecf`), opcional | A forma de tributação da empresa na ECF (campo FORMA_TRIB do registro 0010), com os dez valores do manual (seção 9). Como o perfil tem vigência, a forma pode mudar no tempo (Q91-1, resposta sim). Vazio para a empresa que não entrega a ECF. |

### 4.4 Regra de escolha do plano

Para o período da escrituração, o ERP procura em `Cad_Ecf_Tabela_Dinamica` as abas de plano referencial da versão do leiaute vigente com `ID_Segmento` igual ao da empresa, `Forma_Tributacao` igual à dela e as duas finalidades. O resultado são duas abas (patrimonial e de resultado) e os dois planos para onde elas apontam. O mapeamento `Cad_Conta_Contabil_Referencial` só aceita código de um desses planos (Q91-4: aviso ou bloqueio). Quando dois segmentos usam o mesmo plano, o ERP não carrega nada duas vezes. Refinamento depois da conferência com o manual: seção 9.

### 4.5 Vigência (D-N328)

O plano é uma edição por leiaute e **não ganha vigência própria**: a validade dele é a da versão do leiaute a que a aba pertence (`Cad_Obrigacao_Leiaute_Versao`, com início e fim). Na carga de um novo leiaute, o ERP encerra a versão anterior com fim igual ao início da nova menos um dia e grava a nova com 31/12/9999. A vigência de cada código, dentro do plano, continua como está (DT_INI e DT_FIM da planilha). Se você preferir que o plano tenha janela própria, ele viraria entidade mestre, com tabela de versão, e o desenho cresce: Q91-5.

## 5. Efeito na carga

Se você aprovar, a carga muda assim: `Cad_Ecf_Tabela_Dinamica.csv` ganha as três colunas nas 22 abas de plano (a matriz da seção 3); `Cad_Plano_Referencial.csv` perde a coluna de segmento; e as duas pendências de "plano compartilhado por segmentos diferentes" fecham. O número de planos (18) e de contas (12.744) não muda.

## 6. Contagem

| | Hoje (revisão 17) | Com este documento |
|---|---:|---:|
| Entidades | 907 | 907 |
| Campos em `Cad_Ecf_Tabela_Dinamica` | 6 | 9 |
| Campos em `Cad_Plano_Referencial` | 6 | 5 |
| Campos em `Cad_Empresa_Perfil_Fiscal` | 14 | 16 |
| Saldo de campos | | +4 |
| Domínios em `Cad_Classe_Sistema` | 266 | 267 (novo: `forma_tributacao_ecf`) |

Somado ao documento 90, se os dois forem aprovados: 914 entidades, 9.861 campos e 271 domínios (os 4 do documento 90 mais este).

## 7. Perguntas para você

| Nº | Pergunta | Recomendação |
|------|-----------------------------------------------|-----------------------------------------------|
| Q91-1 | **Respondida (sim, e pode mudar no tempo).** Campo da forma de tributação da empresa na ECF no perfil fiscal. | Feito na seção 4.3, com a lista do manual. |
| Q91-2 | **Respondida (sim, obrigatório).** | Feito na seção 4.3; a Q91-7 trata da empresa que não entrega a ECF. |
| Q91-3 | As abas de "linhas" que também mudam por segmento (M300A, B e C; M350A, B e C; N630A, B e C) recebem os mesmos três campos preenchidos, para o ERP escolher a aba certa do e-Lalur e da apuração? A atividade rural (M300R, M350R) é outra divisão. | Sim para o segmento; a atividade rural fica para uma pergunta própria. |
| Q91-4 | O código referencial fora do plano da empresa dá aviso ou bloqueia o mapeamento? | Aviso, até o contador validar a carga (mesmo critério da D-N311). |
| Q91-5 | O plano fica sem vigência própria (a da versão do leiaute vale), ou vira mestre com janela própria? | Sem vigência própria: o plano é uma edição por leiaute. |
| Q91-6 | O contador confirma como o leiaute 12 convive com o 13: o leiaute 12 também vale para as situações especiais de 2026, enquanto o 13 deve valer para o ano-calendário 2026, e as datas de início podem coincidir (01/01/2026). | Escolher a versão pelo período e pelo tipo da escrituração (normal ou situação especial), não só pela data. Ponto do contador. |

## 8. Limites

As colunas de segmento e de forma de tributação da seção 3 foram lidas por mim do título das abas, e não de um campo da planilha. Não conferi se a Receita publica o plano de resultado de "imunes e isentas em geral" separado do de "PJ em geral" por regra própria ou só por título. A matriz é a carga atual (leiaute 12); um leiaute novo pode desfazer o que aqui parece regra. Nada disto foi aplicado ao dicionário, ao banco ou à carga.

## 9. Respostas de 20/10/2026 e o que a conferência com o manual mudou

Você respondeu **sim** à Q91-1 (criar o campo da forma de tributação da empresa na ECF, que pode mudar com o tempo) e **sim** à Q91-2 (segmento obrigatório). Registrei como **D-N329** no documento 14. O perfil fiscal da empresa já tem vigência, então os dois campos mudam no tempo sem nada a mais.

Ao ajustar o desenho, li no manual (registro 0010, páginas 70 e seguintes) a **regra oficial de escolha do plano referencial**, que confirma a matriz da seção 3 e acrescenta dois pontos:

- **O plano segue a qualificação da pessoa jurídica (0010.COD_QUALIF_PJ):** 01 PJ em geral, 02 componente do sistema financeiro, 03 seguradoras, de capitalização ou entidade aberta de previdência complementar, 04 SAF. Para imunes e isentas, o campo fica vazio e vale o tipo da entidade (0010.TIP_ENT): 11 associação de poupança e empréstimo; 12 previdência aberta sem fins lucrativos; 06 previdência fechada; 15 partidos políticos; e os demais tipos (01 a 05, 07 a 10, 13, 14 e 99) usam o plano de imunes e isentas em geral. É exatamente a lista de nove segmentos da D-N321, o que dá segurança ao domínio.
- **A forma de tributação do manual (0010.FORMA_TRIB) tem dez valores, e não quatro:** 1 lucro real; 2 lucro real/arbitrado; 3 lucro presumido/real; 4 lucro presumido/real/arbitrado; 5 lucro presumido; 6 lucro arbitrado; 7 lucro presumido/arbitrado; 8 imune do IRPJ; 9 isenta do IRPJ; 10 TEF. Por isso o campo da empresa (`ID_Forma_Tributacao_Ecf`) guarda os dez valores, como um domínio de `Cad_Classe_Sistema` (a lista já cresceu com o TEF, e a regra das listas que podem crescer é a D-N305). Os quatro valores que propus para a aba (lucro real, lucro presumido, TEF/SAF e imune ou isenta) continuam servindo para agrupar as abas.

**Ligação entre a forma da empresa e a aba:** valores 1 e 2 levam à aba de lucro real; 5 e 7, à de lucro presumido; 8 e 9, à de imune ou isenta; 10, à de TEF/SAF. Nos valores 3, 4 e 6 (mistos e arbitrado) a forma muda por trimestre; nesse caso a escolha segue a forma de cada período (`Regime_Aplicado` da apuração, e o campo FORMA_TRIB_PER do manual), e não só a forma anual da empresa.

Perguntas novas:

| Nº | Pergunta | Recomendação |
|------|-----------------------------------------------|-----------------------------------------------|
| Q91-7 | **Respondida (sim, obrigatório).** O segmento é obrigatório também para a empresa que não entrega a ECF. | Padrão "PJ em geral" na criação da empresa; a forma de tributação segue opcional (seção 10). |
| Q91-8 | **Respondida por Alberto (o contador ainda confirma):** no período arbitrado o ERP avisa e o contador seleciona o plano, normalmente o de "PJ em geral". | Campos na seção 10 (Q91-10). |
| Q91-9 | O segmento escolhe o plano, mas não preenche o 0010.TIP_ENT (16 valores de tipo de imune ou isenta, 01 a 15 e 99, e vários caem no mesmo segmento). O tipo da entidade imune ou isenta vira campo do perfil fiscal, ou fica para o desenho da geração do 0010? | **Respondida (criar o campo agora, leitura B da seção 10.2)**, depois de eu pedir a confirmação do "sim" ambíguo. |

## 10. Respostas de 20/10/2026 às Q91-7 a Q91-9

**D-N330.** Você respondeu: (Q91-7) **sim, segmento obrigatório** para toda empresa, inclusive a que não entrega a ECF (com o padrão "PJ em geral" na criação, como recomendei, para o cadastro não travar). (Q91-8) No período arbitrado **o ERP avisa e o contador seleciona o plano**, normalmente o de "PJ em geral". (Q91-9) Respondeu "sim", que não consegui separar da recomendação; pedi a confirmação e você escolheu criar o campo agora (D-N331).

### 10.1 Plano escolhido pelo contador no período arbitrado (Q91-8)

Hoje o dicionário não tem onde guardar a escolha do contador. Proponho 4 campos opcionais em `Mov_Apuracao_Irpj_Csll` (a apuração já traz o `Regime_Aplicado` do período):

| Campo | Tipo | Regra |
|------------------------|-------------------------------|---------------------------------------------|
| `ID_Plano_Referencial_Patrimonial` | referência (`Cad_Plano_Referencial`), opcional | O plano das contas patrimoniais escolhido pelo contador. Obrigatório quando `Regime_Aplicado` = arbitrado e a escrituração for gerada; nos outros regimes o ERP escolhe pela seção 4.4 e o campo fica vazio. |
| `ID_Plano_Referencial_Resultado` | referência (`Cad_Plano_Referencial`), opcional | Idem, para as contas de resultado. |
| `ID_Usuario_Confirmacao_Plano` | referência (`Cad_Usuario`), opcional | Quem escolheu (padrão de confirmação da Fase 0). |
| `Data_Hora_Confirmacao_Plano` | data e hora, opcional | Quando escolheu. |

Regra: na geração da ECF de um período arbitrado sem escolha, o ERP **avisa** e não escolhe sozinho. Como você disse que normalmente será o plano de "PJ em geral", a tela pode sugerir esse plano, mas só vale depois da confirmação do contador. Fica por decidir se a sugestão é a das abas de lucro real ou a das de lucro presumido (as duas têm plano de "PJ em geral"): é ponto do contador. **Q91-10:** aprova os 4 campos?

### 10.2 Tipo de imune ou isenta (Q91-9)

- **Leitura A (a recomendação):** nada muda agora; o tipo da entidade (0010.TIP_ENT, 16 valores) entra no desenho da geração do registro 0010.
- **Leitura B (a pergunta):** o tipo vira campo do perfil fiscal agora: `ID_Tipo_Entidade_Imune_Ecf` (referência a `Cad_Classe_Sistema`, domínio `tipo_entidade_imune_ecf`, com os 16 valores do manual (01 a 15 e 99), opcional, obrigatório quando a forma de tributação for 8 ou 9). Mais 1 campo e 1 domínio.

**Q91-11: respondida.** Você confirmou a **leitura B**: o campo `ID_Tipo_Entidade_Imune_Ecf` entra no perfil fiscal (D-N331).

### 10.3 Contagem

| | Com as seções 1 a 9 | Com a seção 10 |
|-----------------------------|-------------------|-----------------------------------------------------|
| Campos (junto com o documento 90) | 9.861 | 9.866 (os 4 campos do 10.1, se aprovados na Q91-10, e o campo da leitura B, já decidido) |
| Domínios | 271 | 272 (novo: `tipo_entidade_imune_ecf`) |

# Origem: documento 93

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Cálculo da Cadeia do Lucro Real da ECF (M300, M350 a N670) — Documento 93

> **Aplicado na revisão 24 (26/10/2026, documento 122, D-N365).** Entraram no dicionário as entidades `Mov_Ecf_Apuracao_Linha_Valor` (10 campos) e `Mov_Ecf_Escolha_Contador_Ano` (8 campos; a chave primária ficou `ID_Escolha_Contador_Ano`), o campo `Base_Estimativa` em `Mov_Apuracao_Irpj_Csll` e o valor `indicador_aliquota_csll_ecf` em `Cad_Classe_Sistema.Dominio`; a carga das tabelas dinâmicas foi regerada com as 11 fórmulas divididas (4.486 linhas) e a M350A 171 corrigida para `M350(344)`. **Não entrou:** o campo do indicador de atividade rural (Q93-6, desenho por escrever). Seguem abertas Q93-3b, Q93-7 e Q93-8. A M350R 345 (`M(170)`) ficou como publicada: pergunta Q122-1 no documento 38. Onde o texto abaixo diz "proposta, nada consolidado", vale esta nota.

*Atualizado em 22/10/2026 com as suas respostas (Q93-1, Q93-2, Q93-3, Q93-5 e Q93-6), o teste com os seus dois arquivos de ECF (Q93-4) e o desenho da entidade do indicador da CSLL (seção 5.6). Desenho para aprovação, a partir da sua resposta de 21/10/2026: "o ERP tem que calcular estes blocos". Proposta, nada consolidado: o dicionário e a carga só mudam depois da sua aprovação e do "consolidar" (revisão 19). Os nomes de campo abaixo são meus, não seus. As leituras que faço das funções da planilha estão marcadas como minhas, porque o manual não as define.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

Você decidiu três coisas (registradas como **D-N332** e **D-N333** no documento 14):

## 1. O ERP **calcula** os blocos M300, M350 e N630 da ECF. Na pergunta de alcance você escolheu a **cadeia do lucro real**: tudo o que alimenta o IRPJ e a CSLL, de M300 e M350 até N500, N600, N610, N620, N630, N650, N660 e N670 (18 abas, 3.329 linhas, **300 fórmulas**). 2. O cálculo **interpreta a fórmula guardada no cadastro** (`Cad_Ecf_Tabela_Dinamica_Linha`), em vez de ficar programado. Quando a Receita mudar uma alíquota ou uma regra, basta nova carga. 3. O segmento passa a existir também nas abas de linhas M300, M350 e N630 (resposta à Q91-3).

O que descobri ao ler as 300 fórmulas e o que falta decidir:

- A planilha **já traz o cálculo** nas linhas do tipo "cálculo" (299 linhas, 300 com fórmula) numa linguagem própria da Receita (SE/ENTAO/SENAO/FIM_SE, SOMA, referências do tipo `M300(169)`). As outras 2.990 linhas são "editáveis": valores que vêm de lançamento, de importação ou do contador.
- **11 fórmulas trazem duas versões no mesmo texto** ("Até 31/12/2025 … A partir de 01/01/2026 …"), por causa da LC 224/2025. Uma linha só, com vigência 2015 a 9999, não dá para executar sem separar (seção 4, Q93-1).
- **2 fórmulas têm erro de digitação na planilha** (`M(344)` no lugar de `M350(344)`, na M350A linha 171 e na M350R linha 345). A carga não corrige o que a Receita publicou; o motor deve acusar e o contador decide.
- **O manual não define as funções** `T_DRE`, `DEBITO`, `CREDITO` e `MESES_PERIODO` (nem as de período). Minha leitura de cada uma está na seção 3, e **precisa de um arquivo de ECF real com os valores calculados para conferir** (Q93-4).
- O ERP precisa de **uma tabela de valores por linha** da apuração. Hoje só guarda o total por imposto (`Mov_Apuracao_Irpj_Csll_Item`), o que não basta para gerar o M300, o M350 e o N630 linha a linha (seção 5).

## 2. O que entra no cálculo

| Registro | Abas | Linhas | Fórmulas | Papel |
|---------------------------|-------------|------|--------|----------------------------------------------|
| M300 (lucro real, e-Lalur Parte A) | M300A, B, C, R | 1.495 | 28 | Do lucro contábil, somando adições e excluindo exclusões, ao lucro real |
| M350 (base da CSLL, e-Lacs Parte A) | M350A, B, C, R | 1.391 | 24 | O mesmo para a base da CSLL |
| N500 | N500 | 2 | 1 | Base do IRPJ depois da compensação de prejuízos |
| N600 | N600 | 81 | 42 | Lucro da exploração (lê o L300) |
| N610 | N610 | 119 | 118 | Isenção e redução do imposto (é a maior tabela de fórmulas) |
| N620 | N620 | 43 | 17 | IRPJ mensal por estimativa |
| N630 | N630A, B, C | 123 | 47 | IRPJ com base no lucro real |
| N650 | N650 | 2 | 1 | Base da CSLL depois da compensação de base negativa |
| N660 | N660 | 34 | 11 | CSLL mensal por estimativa |
| N670 | N670 | 39 | 11 | CSLL com base no lucro real |

**Cadeia de dependência (lida das referências das fórmulas):** L300 (resultado contábil no plano referencial) → M300 → N500 → N610 e N620 → N630; L300 → M350 → N650 → N660 e N670; N600 (lucro da exploração) alimenta o N610. Fora do escopo desta proposta, e já com fórmula na planilha: lucro presumido (P), TEF e SAF (S), T, U, V, X e Y (207 fórmulas), mais as 6 do L210 (213 fora da cadeia).

## 3. A linguagem das fórmulas

**Como a fórmula chama os dados:**

- `L300("3.01")`, `M300(169)`, `N630(3)`: valor de uma linha de outra tabela (ou da mesma) no período da apuração. O número é o código da linha; entre aspas, um código de conta do plano referencial.
- `SOMA(M300(6:"92.99"))`: soma de um intervalo de linhas. `SOMA(N620("20.01";"A01":PERIODO_ANTERIOR()))` soma a mesma linha em vários períodos (os meses A01 até o anterior).
- `0010.FORMA_TRIB()`, `0010.COD_QUALIF_PJ()`, `0010.FORMA_APUR()`, `0020.IND_ALIQ_CSLL()`, `0000.DT_INI()`: campos dos registros de abertura da ECF.

**Funções e o que acho que fazem** (minha leitura, a confirmar):

| Função | Usos | Leitura |
|------------------------------------------|-----------|-----------------------------------------------|
| `SE … ENTAO … SENAO … FIM_SE`, `E`, `OU`, comparações | 322 | Condicional normal |
| `SOMA(intervalo)` | 84 | Soma de linhas de uma tabela, por intervalo de códigos ou de períodos |
| `MESES_PERIODO()` | 96 | Número de meses do período, para o limite do adicional do IRPJ (R$ 20.000 por mês). **A conferir na estimativa**, onde o período pode ser acumulado desde janeiro |
| `PERIODO_ATUAL()`, `PERIODO_ANTERIOR()` | 8 | Código do período (A00, T01 a T04, A01 a A12) |
| `T_DRE(...)` | 11 | **Não definida no manual.** Leio como a conversão do saldo das contas de resultado para o sinal de lucro (receita positiva, despesa negativa) |
| `DEBITO(x)`, `CREDITO(x)` | 12 e 9 | **Não definidas.** Leio `DEBITO(x)` como "x se for negativo, senão zero" (parte devedora) e `CREDITO(x)` como a parte credora |
| `BAL_RED(período)` | 6 | Indica se o mês foi apurado por balanço ou balancete de redução ("B") ou por receita (estimativa comum) |
| `ARRED`, `CONTAR`, `CASO`, `IGUAL`, `PERIODO_ULTIMO`, `PERIODO_PRIMEIRO` | 0 na cadeia | Aparecem só nas abas fora do escopo (lucro presumido, S, T, U, X, Y); entram com o motor dessas obrigações |

O motor é um interpretador desta linguagem, de ordem pequena (a lista acima cobre as 300 fórmulas da cadeia; contei só as chamadas de função das fórmulas dessas 18 abas), com avaliação por dependência: uma linha só é calculada depois das que ela cita.

## 4. O que a leitura das fórmulas pede decidir

### 4.1 Fórmulas com duas versões (11 linhas)

N610 linhas 10, 15 e 50; N620 linhas 18, 19 e 26; N630A linhas 17, 18 e 26; N630B linha 23; N630C linha 23. Cada uma traz o texto "Até 31/12/2025 …" e "A partir de 01/01/2026 …" na mesma célula, com vigência 2015 a 9999.

**Alternativas:** (A) guardar as duas versões como linhas separadas, cada uma com a sua vigência (a estrutura já permite: a chave da linha tem `Vigencia_Inicio`); (B) criar uma entidade de fórmula com vigência; (C) o motor lê o texto "Até … A partir de …" na execução.

**Recomendação: A**, sem campo novo. A carga divide cada uma dessas 11 linhas em duas (até 31/12/2025 e a partir de 01/01/2026) e marca no `Motivo_Vigencia` que foi dividida porque a fórmula trazia duas versões. É a única alteração que a carga faz no que a Receita publicou, e fica registrada. Resultado: **22 linhas no lugar de 11**, e a carga de linhas passa de 4.475 para 4.486.

**Q93-1.** Aceita a alternativa A?

### 4.2 Erros de digitação na planilha (2 linhas)

M350A linha 171 e M350R linha 345 têm `M(344)` no lugar de `M350(344)`. Mantenho como publicado e o motor **acusa** a linha e **não calcula** até o contador dizer qual é a leitura certa (provavelmente M350(344)).

**Q93-2.** O contador confirma a leitura M350(344), ou a Receita já corrigiu em planilha mais nova?

## 5. O que o dicionário ganha

Hoje existem `Mov_Apuracao_Irpj_Csll` (um registro por período), `Mov_Apuracao_Irpj_Csll_Item` (um por imposto, com base, alíquota, valor, deduções, compensação e valor a pagar) e `Mov_Lalur_Lancamento_Parte_A` (os lançamentos da Parte A). Falta o **valor de cada linha**.

### 5.1 `Mov_Ecf_Apuracao_Linha_Valor` (entidade nova, 10 campos)

Um valor por linha de tabela dinâmica, por apuração. É o que o ERP calcula e o que gera o M300, o M350 e os registros N. *Atualização de 22/10/2026: a tabela abaixo tem 10 campos (o texto de 21/10 dizia 9, por contar `ID_Usuario_Alteracao` e `Data_Hora_Alteracao` como um só). O campo `Valor` passa a se chamar `Valor_Com_Sinal` e `Valor_Calculado` a `Valor_Calculado_Com_Sinal`, pela regra do sufixo (D-N344: sem indicador de natureza, aceita sinal). Falta a composição das linhas, que você pediu guardar (Q93-3): ver a pergunta Q93-3b na seção 7.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------------|----------------------------------|----------------------------------------|
| `ID_Apuracao_Linha_Valor` | identificador | --- |
| `ID_Apuracao_Irpj` | referência (`Mov_Apuracao_Irpj_Csll`) | O período apurado. O código do período da ECF (A00, T01 a T04, A01 a A12) sai de `Tipo_Apuracao` e das competências; não é campo. |
| `ID_Tabela_Linha` | referência (`Cad_Ecf_Tabela_Dinamica_Linha`) | A linha, na versão vigente no período. |
| `Valor_Com_Sinal` | número | O valor da linha. |
| `Origem` | enumeração {calculo, lancamento, manual, importado_ecf} | De onde veio: fórmula, soma dos lançamentos da Parte A, digitado pelo contador, ou importado de uma ECF. |
| `Valor_Calculado_Com_Sinal` | número, opcional | O que a fórmula deu, quando o contador alterou o valor; permite mostrar a diferença. |
| `Eh_Alterado` | booleano | Linha do tipo "cálculo alterável" ou "editável" com valor diferente do calculado. Linha "não alterável" nunca é alterada. |
| `Motivo_Alteracao` | texto, opcional | Obrigatório quando `Eh_Alterado`. |
| `ID_Usuario_Alteracao` e `Data_Hora_Alteracao` | referência (`Cad_Usuario`), opcional; data e hora, opcional | Quem alterou e quando (padrão de confirmação da Fase 0). |

Regra do tipo da linha (já na carga, campo `Tipo_Linha`): **rótulo** (40 linhas) não tem valor; **cálculo não alterável** (150) o ERP calcula e ninguém muda; **cálculo alterável** (149) o ERP calcula e o contador pode mudar, com motivo; **editável** (2.990) vem do lançamento da Parte A ou é digitada. A chave de negócio é a apuração mais a linha.

### 5.2 Campo novo em `Mov_Apuracao_Irpj_Csll`

`Base_Estimativa`, enumeração {receita_bruta, balancete_reducao}, opcional, só para `Tipo_Apuracao = estimativa_mensal`. É o que a função `BAL_RED` lê: hoje o dicionário diz que "estimativa mensal e balancete de suspensão ou redução ficam em estimativa_mensal", sem separar as duas.

### 5.3 O que o perfil e a apuração já dão às fórmulas (sem campo novo)

| Dado que a fórmula pede | De onde vem |
|-------------------------------------|---------------------------------------------------------------|
| `0010.FORMA_TRIB` | `ID_Forma_Tributacao_Ecf` do perfil (revisão 18) |
| `0010.COD_QUALIF_PJ` | `ID_Segmento_Plano_Referencial` do perfil (revisão 18) |
| `0010.FORMA_APUR` (A ou T) | `Forma_Apuracao_Irpj` do perfil (anual_por_estimativa ou trimestral) |
| `0020.IND_ALIQ_CSLL` (1, 3, 4, 7 ou 8) | **Escolha do contador** para a ECF do ano, guardada na entidade da seção 5.6 (Q93-5, respondida em 22/10/2026). Não há mapeamento automático a partir de `ID_Segmento_Csll` |
| `0000.DT_INI` | `Competencia_Inicio` da apuração |
| `L300(conta)` | Saldo da conta contábil mapeada ao plano referencial (`Cad_Conta_Contabil_Referencial`), no período |

### 5.4 Segmento nas abas de linhas (Q91-3, respondida)

`Cad_Ecf_Tabela_Dinamica.ID_Segmento` (já existe desde a revisão 18) passa a ser preenchido também nas abas M300A, B e C, M350A, B e C e N630A, B e C (PJ em geral, financeiras, seguradoras e previdência aberta). A forma de tributação dessas abas é lucro real e a finalidade não se aplica. As demais abas da cadeia (N500, N600, N610, N620, N650, N660, N670) têm uma só versão e ficam sem segmento. A atividade rural (M300R e M350R) fica para a Q93-6.

### 5.5 Contagem se tudo for aprovado

*Contagem do texto de 21/10/2026, sobre a revisão 18. A contagem sobre a revisão 20 está na seção 5.6.*

| | Revisão 18 | Com este documento |
|------------------------------------|-------------|---------------------------------------------------|
| Entidades | 907 | 908 |
| Campos | 9.765 | 9.775 (9 da entidade nova e 1 em `Mov_Apuracao_Irpj_Csll`) |
| Campos de referência (FK) | 2.627 | 2.630 |
| Linhas da carga de tabelas dinâmicas | 4.475 | 4.486 |

### 5.6 Entidade nova: `Mov_Ecf_Escolha_Contador_Ano` (Q93-5 e Q93-5d)

**O que você decidiu (22/10/2026):** o contador seleciona o `IND_ALIQ_CSLL` do registro 0020 no momento de fazer a ECF do período, porque o indicador pode mudar a cada ano e só nesse momento ele sabe o que preencher. Por isso **não há mapeamento** do segmento para o indicador, e a entidade `Cad_Ecf_Indicador_Aliquota_Csll` que eu tinha proposto saiu. Você aprovou criar a entidade abaixo ("ok gerar esta entidade") e respondeu **sim** à Q93-5d, de modo que o `IND_QTE_SCP` entra nela, informado pelo contador por ano. Como ela passa a guardar mais de um campo do registro 0020, **mudei o nome** de `Mov_Ecf_Indicador_Aliquota_Csll` para `Mov_Ecf_Escolha_Contador_Ano`; o nome é meu e você pode trocar. O padrão é o de `Mov_Ecf_Perfil_Indicador` (uma linha por empresa e ano-calendário). **A lista de campos é minha** e você a vê aqui pela primeira vez.

Contabilidade & Fiscal, sem vigência (é movimento do ano, não parâmetro). Uma linha por empresa e ano-calendário.

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------------------|----------------------------------------|
| `ID_Ecf_Indicador_Aliquota_Csll` | identificador | --- |
| `ID_Empresa` | referência (`Cad_Empresa`) | A empresa. Identidade, com o ano. |
| `Ano_Calendario` | número | O ano da ECF. Identidade, com a empresa. |
| `ID_Indicador_Aliquota_Csll` | referência (`Cad_Classe_Sistema`, domínio = `indicador_aliquota_csll_ecf`) | O valor que o contador escolheu para o campo `IND_ALIQ_CSLL` do registro 0020. Domínio fechado com os cinco valores do leiaute 12: 1 (9%), 3 (20%), 4 (15%), 7 (9% e 12%) e 8 (15% e 17,5%), com a alíquota na descrição de cada valor. Os valores 5 e 6 (de 2021) não entram. Código novo da Receita é linha nova do domínio. |
| `Quantidade_Scp` | número, opcional | O que o contador informa no campo `IND_QTE_SCP` do registro 0020: a quantidade total de SCP do sócio ostensivo (3 posições no leiaute). Vazio quando a empresa não é sócia ostensiva de SCP, como nos seus dois arquivos de teste. Sem sinal. |
| `ID_Usuario_Confirmacao` | referência (`Cad_Usuario`) | Quem escolheu (padrão de confirmação da Fase 0). |
| `Data_Hora_Confirmacao` | data/hora | Quando escolheu. |
| `Observacao` | texto, opcional | Motivo da escolha, por exemplo mudança de segmento durante o ano. |

**Regras:**

## 1. A geração da ECF do ano **sem essa escolha avisa o contador e não escolhe sozinha**. O ERP não preenche o indicador a partir do segmento. 2. Nas linhas em que a fórmula da planilha não cobre o indicador escolhido (7 ou 8 em N660 3, N670 2, T181 6 e U182 2), o ERP **não calcula**: para a linha, avisa e espera o valor do usuário (Q93-5b, respondida). 3. A tela pode mostrar, só como apoio, o segmento do perfil (`ID_Segmento_Csll`) e as alíquotas de `Cad_Aliquota` vigentes no ano. Isso não preenche o campo. 4. Cada fórmula do cadastro que lê `0020.IND_ALIQ_CSLL()` lê o valor desta entidade para a empresa e o ano da escrituração. 5. `ID_Segmento_Csll` continua no perfil fiscal para escolher a linha de `Cad_Aliquota`, o adicional do IRPJ e o limite de compensação de prejuízos. Só deixa de decidir o indicador da ECF. 6. **Q93-5d, respondida: sim.** O `IND_QTE_SCP` (quantidade de SCP do sócio ostensivo), outro campo do 0020 que não é sim/não, entra nesta entidade com a mesma regra (o contador informa por ano). Os 28 indicadores sim/não continuam em `Mov_Ecf_Perfil_Indicador`.

**Contagem se aprovada (sobre a revisão 20):**

| | Revisão 20 | Com esta entidade |
|-------------------------------------|------------------|----------------------------------------------|
| Entidades | 915 | 916 |
| Campos | 9.878 | 9.886 (8 novos) |
| Campos de referência (FK) | 2.654 | 2.657 |
| Domínios | 272 | 273 (`indicador_aliquota_csll_ecf`) |

A contagem não soma as propostas do documento 96 (a entidade da DeRE e as demais), que também aguardam o seu "consolidar".

## 6. Como o cálculo roda

## 1. **Escolher as abas** do período: pelo segmento e pela forma de tributação do perfil vigente (revisão 18), nas versões de leiaute vigentes. 2. **Carregar as linhas vigentes** de cada aba na data do período (as 22 linhas das fórmulas divididas entram pela vigência). 3. **Resolver a ordem** por dependência entre linhas (as referências das fórmulas); uma referência circular é erro de carga. 4. **Calcular**: linhas "editáveis" recebem a soma dos lançamentos da Parte A (ou o valor do contador); linhas de cálculo executam a fórmula; o resultado vai para `Mov_Ecf_Apuracao_Linha_Valor`. 5. **Fechar** o IRPJ e a CSLL: os totais finais das abas N630 e N670 (e N620 e N660 na estimativa) alimentam `Mov_Apuracao_Irpj_Csll_Item`, que gera a provisão e a guia. Quais linhas são o "imposto devido" de cada aba é a Q93-7. 6. **Gerar** os registros M300, M350 e N a partir dos valores, no leiaute da versão.

O cálculo pode ser refeito: um novo cálculo recompõe as linhas do tipo cálculo e **mantém** as alterações do contador (marcadas em `Eh_Alterado`), avisando as linhas cuja fórmula mudou.

## 7. Perguntas para você

| Nº | Pergunta | Recomendação |
|-------|------------------------------------------------|---------------------------------------------|
| Q93-1 | **Respondida em 22/10/2026:** dividir a regra, 11 fórmulas em 22 linhas com vigência (alternativa A). | Seção 4.1 |
| Q93-2 | **Respondida em 22/10/2026:** o erro de digitação existe no manual da Receita; a leitura `M350(344)` está confirmada por você. | O motor acusa a linha e segue a sua decisão |
| Q93-3 | **Respondida em 22/10/2026:** aprovada a entidade `Mov_Ecf_Apuracao_Linha_Valor` (10 campos) e o campo `Base_Estimativa`. | Seção 5 |
| Q93-3b | Você pediu "guardar a composição das linhas". É o **rastro do cálculo** (quais linhas e valores formaram cada linha calculada) ou a **composição pelos lançamentos e contas da Parte A**, como nos registros M310 e M312? | Perguntei antes de desenhar |
| Q93-4 | **Teste feito em 22/10/2026** com os seus dois arquivos (seção 9). O contador ainda confirma `CREDITO`, as variantes não testadas e o Y520. | Seção 9 |
| Q93-5 | **Respondida em 22/10/2026:** o contador seleciona o indicador no momento da ECF do período; sem mapeamento automático. | Seção 5.6 |
| Q93-5b | **Respondida em 22/10/2026: sim.** Com o indicador 7 ou 8, as linhas N660 3, N670 2, T181 6 e U182 2 (a fórmula da planilha só trata 1 e 3, e 5 em duas delas, e o resto cairia em 15% ou 20%) **não são calculadas**: o ERP para a linha, avisa e **espera a resposta do usuário** (o valor que o contador informar). | Sem fórmula nova minha; a pergunta à Receita segue com o contador |
| Q93-5d | **Respondida em 22/10/2026: sim.** A entidade (seção 5.6, agora `Mov_Ecf_Escolha_Contador_Ano`, 8 campos) está aprovada e o `IND_QTE_SCP` entra nela, informado pelo contador por ano. | Seção 5.6 |
| Q93-6 | **Respondida em 22/10/2026:** sim, indicador de atividade rural no perfil (campo próprio). | Desenho do campo a escrever |
| Q93-7 | Quais linhas de N630, N670, N620 e N660 são o "imposto devido" que vai para `Mov_Apuracao_Irpj_Csll_Item`? Marcar por parâmetro, e não no programa. | Parâmetro, indicado pelo contador |
| Q93-8 | **Escopo das linhas editáveis:** o ERP só soma os lançamentos da Parte A que o contador faz, ou também **sugere** adições e exclusões a partir das contas (por exemplo, multas e doações não dedutíveis)? A sua decisão cobre o cálculo da cadeia; a geração automática dos lançamentos é outro desenho. | Só soma agora; a sugestão automática vira um documento próprio |

## 8. Limites

Li as 300 fórmulas e as referências entre as abas, mas **não executei nenhuma**. As leituras das funções `T_DRE`, `DEBITO`, `CREDITO` e `MESES_PERIODO` são minhas e podem estar erradas. A planilha de 24/09/2026 é do leiaute 12 (ano-calendário 2025 e situações especiais de 2026); o leiaute 13 deve mudar fórmulas, e é por isso que elas ficam no cadastro. Os totais por aba que alimentam a provisão (Q93-7) precisam do contador. Nada disto foi aplicado ao dicionário, à carga ou ao DDL.

## 9. Teste com dois arquivos de ECF reais (Q93-4, 22/10/2026)

Você mandou dois arquivos de ECF de dezembro de 2025 gerados pelo contador, o segundo com preço de transferência. Executei as fórmulas da variante A (PJ em geral, lucro real, anual por estimativa) que valem em 2025 contra os valores desses arquivos:

- **Resultado:** 424 pontos no arquivo 1 e 289 no arquivo 2 reproduzidos **sem nenhuma diferença**. São as 52 fórmulas da variante A que valem em 2025.
- **Correções da seção 3:** `DEBITO(x)` vale x se for **positivo**, senão zero (eu tinha escrito o contrário); `T_DRE` com débito positivo e crédito negativo, `MESES_PERIODO` e `BAL_RED` (string mensal da `FORMA_APUR_I` do 0010) estão confirmadas; `CREDITO` não foi exercitada.
- **Erro a mais na planilha da Receita:** a N660 linha 3 não tem o `FIM_SE`.
- **Não coberto pelo teste:** N600 e N610 (não estão nos arquivos), atividade rural, financeiras e seguradoras, as versões de 2026 (LC 224), `CREDITO` e `IND_ALIQ_CSLL` diferente de 1 (os dois arquivos têm indicador 1). As linhas editáveis foram tomadas do arquivo, não derivadas da contabilidade.
- **Candidatas ao "imposto devido" (Q93-7):** N620 linha 26 (IRPJ), N660 linha 18 (CSLL), N630A 26, N630B e N630C 23, N670 21, a confirmar pelo contador.

# Origem: documento 99

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Cálculo da Cadeia do Lucro Presumido da ECF (P200, P300, P400 e P500) — Documento 99

> **Respondido em 27/10/2026 (D-N372, documento 125): Q99-2 a Q99-6 sim; Q99-1 não: P130 e P230 entram agora, por contas mapeadas às linhas (desenho no documento 125, com as perguntas Q125-1 a Q125-7). Q99-7 respondida pelo envio de uma ECF real de presumido de 2025, provada no documento 126 (108 de 108 linhas calculadas; LC 224 sem prova). Nada foi aplicado ao dicionário;** o Q99-5 (`Codigo_Referencia`) entra na revisão 25. Onde o texto abaixo diz que P130 e P230 ficam para a segunda etapa, vale esta nota.

*Proposta de desenho, no mesmo molde do documento 93 (lucro real): o ERP calcula as abas do lucro presumido da ECF interpretando as fórmulas guardadas no cadastro. É um relatório e uma proposta: **nada foi alterado no dicionário**. Só entra depois das suas respostas e do seu "consolidar", com a lista de campos que você tiver visto.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Por que existe:** você pediu o desenho do lucro presumido depois de enviar os capítulos VI e XIII das Perguntas e Respostas da PJ. O documento 93 só cobre o **lucro real**. As abas do lucro presumido da ECF são as do **bloco P**: P130, P200, P230, P300, P400 e P500. (O bloco T é o lucro arbitrado e o U é imunes e isentas; em uma versão anterior do documento 98 eu os troquei, e já corrigi.)
- **Tamanho:** o núcleo (P200, P300, P400, P500) tem **132 linhas e 64 fórmulas**. P130 (receitas incentivadas, 82 linhas, 19 fórmulas) e P230 (isenção e redução, 38 linhas, 36 fórmulas) ficam para uma segunda etapa.
- **Proposta central: não criar entidade nova para o núcleo.** O motor do documento 93 (`Mov_Ecf_Apuracao_Linha_Valor`, que guarda um valor por linha e por apuração, e `Mov_Ecf_Escolha_Contador_Ano`) já serve ao presumido. O que muda é a **leitura**: mais funções na linguagem da fórmula (seção 4), a fonte dos valores das linhas editáveis (seção 5) e um aviso de conferência entre a apuração do ERP e a da ECF (seção 6).
- **O dicionário já calcula o presumido:** `Mov_Apuracao_Presuncao_Atividade`, `Mov_Apuracao_Presuncao_Limite` e `Mov_Apuracao_Presuncao_Ajuste_Anual` guardam o acréscimo da LC 224/2025 (limite de R$ 1.250.000 por trimestre, saldo entre trimestres, ajuste anual). As linhas 25100 a 25250 do P200 e 18100 a 18500 do P300 e do P500 refazem a mesma conta na ECF. Hoje são **dois cálculos do mesmo número**, e é isso que vale conferir.
- **A planilha da Receita tem erros nessas abas** (percentual `0,348`, parênteses que não fecham, indicadores 7 e 8 que a linha P500 2 ignora). Eles estão no documento 98, perguntas 2, 3 e 7. Até a resposta, o ERP avisa e não calcula a linha afetada.
- **Perguntas:** 7 (seção 8). Nenhuma delas altera o que já foi consolidado.

## 2. O que entra no cálculo

| Aba | Papel | Linhas | Fórmulas | Linhas que mudam em 2026 (LC 224/2025) |
|---------------|--------------------------------------------|------|--------|----------------|
| P200 | Base de cálculo do IRPJ: receita bruta por percentual (1,6%, 8%, 16%, 32%, 38,4%), mais as demais receitas e ganhos, menos as exclusões | 47 | 18 | 22 |
| P300 | IRPJ: 15%, adicional, deduções, imposto a pagar | 24 | 9 | 6 |
| P400 | Base de cálculo da CSLL: receita bruta por percentual (12%, 32%, 38,4%) e as mesmas somas | 39 | 28 | 17 |
| P500 | CSLL: alíquota, deduções, CSLL a pagar | 22 | 9 | 6 |
| P130 | Demonstrativo das receitas incentivadas | 82 | 19 | 0 |
| P230 | Isenção e redução do IRPJ (lucro da exploração) | 38 | 36 | 0 |

**Cadeia de dependência (lida das referências das fórmulas):** P200 → P300 (base do IRPJ e adicional), P400 → P500 (base da CSLL), P200 e P400 → blocos da LC 224/2025 (acréscimo), P230 → P300 (redução por reinvestimento, linha 9), P300 → P500 (receitas da atividade imobiliária pelo RET, linha 14).

**Duas versões de fórmula (a regra do Q93-1, dividir por vigência):** P200 26 e P400 21 têm texto "Até 31/12/2025" e "A partir de 01/01/2026" na mesma linha. Pela decisão do documento 93, cada uma vira duas linhas de vigência (2 linhas a mais). P200 24 (resultados não tributáveis de cooperativas) também tem duas versões, mas já vem separada na planilha (até 2025 e a partir de 2026).

**Tipos de linha:** o P200 tem 27 linhas editáveis, 18 de cálculo não alterável e 2 rótulos; o P300, 12 editáveis, 8 de cálculo não alterável, 1 de cálculo alterável e 3 rótulos; o P400, 12 editáveis, 15 de cálculo não alterável, 10 de cálculo alterável e 2 rótulos; o P500, 11 editáveis, 7 de cálculo não alterável, 2 de cálculo alterável e 2 rótulos.

## 3. O que o presumido herda do documento 93

| Tema | Como fica no presumido |
|-----------------------------|----------------------------------------------------------|
| Valor por linha e por apuração | `Mov_Ecf_Apuracao_Linha_Valor` como está (10 campos). A apuração é a de `Mov_Apuracao_Irpj_Csll` com `Regime_Aplicado` = lucro_presumido e `Tipo_Apuracao` = trimestral |
| Forma de tributação e segmento | Pelo perfil fiscal (revisão 18): `ID_Forma_Tributacao_Ecf` = lucro presumido escolhe o conjunto P130, P200, P230, P300, P400, P500; o segmento (PJ em geral ou financeiras) escolhe o plano referencial P100 e P150 |
| `0020.IND_ALIQ_CSLL` | Escolha do contador por ano (Q93-5), na entidade `Mov_Ecf_Escolha_Contador_Ano`. A fórmula do P500 2 lê o indicador de lá |
| Indicadores 7 e 8 | A fórmula da P500 2 não os trata (documento 98, pergunta 3). Vale a regra da Q93-5b: o ERP para a linha, avisa e espera o valor do usuário. Pista: a linha P500 18300 da própria planilha usa 9% (código 7) ou 15% (código 8) em T01 de 2026 e 12% ou 17,5% nos demais trimestres |
| Linha alterada pelo contador | `Eh_Alterado`, `Motivo_Alteracao` e `Valor_Calculado_Com_Sinal`, como no documento 93 |
| Majoração da LC 224/2025 | A ECF sempre calcula com a majoração (requisito já registrado em `Mov_Apuracao_Decisao_Risco`); o valor não recolhido aparece como tributo devido não pago |
| Imposto a pagar | **A resposta da Q93-7 vale por analogia**: P300 15 (IRPJ a pagar) e P500 13 (CSLL a pagar), com o adicional dentro do item do IRPJ e sem dedução do adicional (as Perguntas e Respostas XIII-025 e VI-030 confirmam). Linhas 16 e 17 (RET e imposto postergado) fora do "a pagar". Fica para a Q93-7c e d, se você concordar |

## 4. A linguagem das fórmulas: o que o presumido acrescenta

O documento 93 listou as funções das fórmulas do lucro real. As abas do presumido usam outras, que o ERP precisa entender:

| Função ou construção | Usos | Onde | Leitura |
|---------------------------|------|------------------------|--------------------------------------------------|
| `ARRED(x)` | 9 | P300 18300 e 18500, P500 18300 | Arredonda para duas casas |
| `CASO(x) IGUAL("T01") ... FIM_IGUAL ... CASO_CONTRARIO ... FIM_CASO` | 2 | P200 25120, P400 20120 | Seleção por valor: soma da receita dos trimestres anteriores do ano. A sintaxe vem grudada na planilha (`CASO(PERIODO_ATUAL())IGUAL("T01")0FIM_IGUAL`) |
| `PERIODO_PRIMEIRO()` e `PERIODO_ULTIMO()` | 38 | P200, P400, P300 e P500 (LC 224) | Primeiro e último trimestre em atividade no ano. O último é onde sai o ajuste anual |
| `CONTAR(P030(*))` | 2 | P200 25180, P400 20180 | Quantidade de períodos em atividade no ano (registro P030): limite anual = quantidade × R$ 1.250.000 |
| `ANO(0000.DT_INI())` | 2 | P500 18300 | O ano da escrituração |
| `0030.COD_NAT()` | 1 | P200 24 | Natureza jurídica do registro 0030 (código 2143, cooperativa) |
| Referência a outro período: `P200(2:9;"T01")` e `P200("25.130";PERIODO_ULTIMO())` | vários | P200, P400, P300, P500 | Valor da linha em outro trimestre do mesmo ano. O ERP lê o `Mov_Ecf_Apuracao_Linha_Valor` da apuração daquele trimestre |
| Intervalo com `SOMA(x(a:b))` e `SOMA(x(a:b;periodo1:periodo2))` | 47 | todas | Soma por intervalo de linhas e, na LC 224, também por intervalo de períodos |

**Ordem de cálculo entre trimestres:** a linha do último trimestre lê valores do primeiro ao penúltimo; o ERP precisa ter calculado e confirmado T01 a T03 antes de calcular T04. Se um trimestre anterior estiver pendente (`pendente_decisao`), o ERP avisa em vez de calcular o ajuste.

## 5. De onde vêm os valores das linhas editáveis

O documento 93 já previu que as linhas "editáveis" vêm da Parte A do e-Lalur. No presumido **não há Parte A**. Por isso a fonte é outra:

| Linhas | O que são | Fonte proposta |
|----------------------------|----------------------------------|----------------------------------------------------|
| P200 2, 4, 6, 8 e 9; P400 2, 4 e 5 | Receita bruta por percentual de presunção | `Mov_Apuracao_Presuncao_Atividade.Receita_Bruta_Atividade`, somada por percentual padrão da atividade (IRPJ: 1,6, 8, 16, 32 e 38,4; CSLL: 12, 32 e 38,4). Já existe |
| P200 11 a 20.01; P400 7 a 16.01 | Rendimentos de aplicação financeira, juros sobre o capital próprio, valores diferidos, recuperação de custos, preços de transferência, multas por rescisão, lucros e rendimentos do exterior, variações cambiais, demais receitas e ganhos de capital, contraprestação de arrendamento | **A decidir (Q99-2).** O dicionário tem as receitas por atividade, mas não vi hoje uma entidade que guarde essas outras receitas acrescidas ao lucro presumido, trimestre a trimestre. As Perguntas e Respostas XIII-014 listam as sete parcelas |
| P200 22 a 25.02; P400 18 a 20 | Exclusões (excedente de variação cambial, resultados de cooperativa, divulgação eleitoral) | A decidir (Q99-2), com a mesma resposta |
| P300 e P500, linhas de dedução (retenções, imposto pago no exterior, isenções) | Deduções do imposto e da CSLL | `Mov_Apuracao_Irpj_Csll_Item.Valor_Deducoes`, que já guarda "incentivos, retenções na fonte e estimativas já pagas" (o presumido não tem estimativa) |
| P300 5 | Diferença de imposto pela mudança de coeficiente | Digitada pelo contador, com motivo |
| P300 16 e 17; P500 14 e 15 | Receitas do RET e imposto ou CSLL postergado | Digitadas pelo contador (como no lucro real) |

**Regime de caixa:** as Perguntas e Respostas XIII-038 tratam do regime de reconhecimento de receitas no presumido (caixa ou competência). A escolha muda o momento em que a receita entra na linha; a ECF só lê o resultado da apuração. A conferir: se a apuração do presumido do dicionário já distingue caixa e competência.

## 6. Conferência entre a apuração do ERP e a da ECF

O ERP calcula o presumido em `Mov_Apuracao_Presuncao_*` (revisões 4 e 5) e a ECF recalcula o mesmo valor pelas fórmulas da Receita. Proposta: **o cálculo da ECF não substitui o da apuração; o ERP compara e avisa**, como já faz na DeRE (Q96-1: avisa se der diferente, não bloqueia).

| Comparação | Valor no ERP | Valor na ECF |
|------------------------|-------------------------------------|------------------------------------------|
| Base do IRPJ do trimestre | `Mov_Apuracao_Irpj_Csll_Item.Base_Calculo_Com_Sinal` (IRPJ) | P300 1 (igual a P200 26) |
| Base da CSLL do trimestre | idem (CSLL) | P500 1 (igual a P400 21) |
| Adicional da LC 224 | `Mov_Apuracao_Presuncao_Atividade` (faixa majorada) | P200 25200 a 25250 |
| Limite ajustado e excedente | `Mov_Apuracao_Presuncao_Limite` | P200 25140 a 25190 |
| IRPJ, adicional e CSLL a pagar | `Valor_A_Pagar` do item | P300 15 e P500 13 |
| Ajuste anual (tributo a maior) | `Mov_Apuracao_Presuncao_Ajuste_Anual` | P300 18300 e 18500; P500 18300 e 18500 |

Diferença acima de R$ 0,01 gera aviso para o contador, que decide qual valor vale (aprovando a linha com `Eh_Alterado` e motivo). **Pode ser que a diferença seja erro da planilha** (documento 98): o aviso mostra a linha e a fórmula, para o contador comparar com o PVA da Receita.

## 7. Achados que afetam o cálculo

- **Percentual `0,348`** na linha P500 18200 (deveria ser `0,384`): documento 98, pergunta 7.
- **Parênteses que não fecham** nas linhas P200 25210 a 25250 e P300 9: documento 98, pergunta 2.
- **P500 2 sem os indicadores 7 e 8**, enquanto a P500 18300 os trata: documento 98, pergunta 3.
- **Códigos de linha escritos de dois jeitos.** A planilha publica alguns códigos como número (por exemplo `25110`, `51100`, mostrados como "25.110" com separador de milhar) e as fórmulas os citam com ponto (`P200("25.110")`). Na carga, **165 referências** de fórmula citam o código com ponto e a linha foi gravada sem ponto (por exemplo `N600("3.100")` aponta a linha `3100`). Outros códigos foram gravados com ponto como texto (80 linhas, como `17.951`). O motor precisa comparar **sem os pontos**. Há **4 colisões** na aba X480 (`1.1` e `11`, `18.1` e `181`, `19.1` e `191`, `21.1` e `211`), fora do escopo desta proposta. Isso vale também para o documento 93 (lucro real), cujas fórmulas também citam códigos com ponto (por exemplo no N600).
- **Funções sem definição** (documento 98, pergunta 5): `ARRED`, `CASO` e `CONTAR` também não estão no manual. A leitura das seções 4 é a mais provável, mas não confirmada.

## 8. Perguntas para você

| Nº | Pergunta | Recomendação |
|------|------------------------------------------------------------|------------------------------------------------------|
| Q99-1 | **Alcance.** Começar pelo núcleo (P200, P300, P400, P500; 132 linhas e 64 fórmulas) e deixar P130 e P230 para a segunda etapa, junto com o N610 do lucro real (mesma lógica de isenção e redução)? | Sim. P230 e P130 dependem de lucro da exploração e de incentivos, que o lucro real já precisa desenhar |
| Q99-2 | **Fonte das "demais receitas e exclusões"** (P200 11 a 25.02 e P400 7 a 20: rendimentos de aplicação, JCP, recuperação de custos, preços de transferência, multas, ganhos de capital, exterior, cooperativa). Preencher por **soma das contas mapeadas** ao plano referencial P150 (como o L300 faz no lucro real), com ajuste do contador e motivo? Ou o contador digita cada linha por trimestre? | Por contas mapeadas, com ajuste e motivo; o ERP não inventa valor onde não houver mapeamento e avisa o contador |
| Q99-3 | **Conferência** entre a apuração do ERP e a da ECF (seção 6): só aviso, sem bloquear a geração? | Sim, só aviso |
| Q99-4 | **Imposto a pagar do presumido** (P300 15 e P500 13; adicional dentro do item do IRPJ; RET e postergado fora): vale a mesma resposta que você der à Q93-7c e d? | Sim, uma decisão só para os dois regimes |
| Q99-5 | **Campo `Codigo_Referencia`** (texto, opcional) em `Cad_Ecf_Tabela_Dinamica_Linha`: o código da linha sem pontos, para resolver as referências das fórmulas (seção 7). Único por aba e vigência; as 4 colisões da X480 ficam sem valor e vão para a lista de pendências da carga. Aprova? | Sim, 1 campo; evita adivinhar o código a cada leitura |
| Q99-6 | **Funções novas** (seção 4: `ARRED`, `CASO`, `PERIODO_PRIMEIRO`, `PERIODO_ULTIMO`, `CONTAR`, `ANO`, `COD_NAT` e referência a outro período). Aprova a leitura como provisória até a Receita responder (documento 98, pergunta 5)? | Sim, provisória, com teste em ECF real de presumido (você tem alguma para enviar?) |
| Q99-7 | **Teste.** Para provar o desenho como fez com o lucro real, envio de **um ou dois arquivos reais de ECF de lucro presumido** (de preferência 2025, trimestral, sem LC 224, e um de 2026 se houver) para eu rodar as fórmulas contra os valores gravados. Pode enviar? | Sim, sem isso as fórmulas da LC 224 ficam sem prova |

## 9. Se tudo for aprovado

| | Revisão 20 | Com este documento |
|----------------------------|--------------|------------------------------------------------|
| Entidades | 915 | 915 (nenhuma nova) |
| Campos | 9.878 | 9.879 (só `Codigo_Referencia`, se a Q99-5 for aprovada) |
| Linhas de carga das tabelas dinâmicas | 4.475 | 4.477 (P200 26 e P400 21 passam a duas linhas de vigência cada) |

*A contagem soma só a Q99-5 e a divisão das duas fórmulas. As contagens do documento 93 (revisão 21: `Mov_Ecf_Apuracao_Linha_Valor`, `Mov_Ecf_Escolha_Contador_Ano`, `Base_Estimativa`, 22 linhas de vigência) continuam à parte e só entram quando você mandar "consolidar".*

## 10. Limites

- O desenho cobre o **lucro presumido anual por trimestre**. O presumido de SCP e o de entidade de futebol (bloco S) ficam fora.
- **Não é parecer tributário.** As regras vêm da planilha da Receita (leiaute 12, 24/09/2026), das Perguntas e Respostas da PJ (capítulos VI e XIII, edições de 2020 e 2021, anteriores à LC 224/2025) e dos documentos 51, 53 e 54 do projeto. Os capítulos de 2020 e 2021 confirmam o adicional integral sem deduções, a ausência de incentivo no presumido e a compensação do imposto pago a maior; não tratam da LC 224/2025.
- As fórmulas da LC 224/2025 não foram provadas contra arquivo real: o arquivo enviado na Q99-7 é de 2025 (documento 126). A conferência de caixa e competência da seção 5 está respondida no documento 126, seção 6.3: a apuração do presumido do dicionário **não** distingue os dois critérios.

# Origem: documento 118

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento da Q93-1: divisão das fórmulas com duas versões — Documento 118

> **Aplicado na revisão 24 (26/10/2026, documento 122, D-N365).** A carga das tabelas dinâmicas foi regerada com as 11 fórmulas divididas em 22 linhas, de 4.475 para 4.486 linhas, e a M350A 171 corrigida para `M350(344)`. A seção 9 (correção do registro) está superada: o que ela dizia que entraria na revisão 24 entrou, exceto o campo de atividade rural (Q93-6). Seguem abertas Q118-1 a Q118-3.

*Detalhamento pedido por Alberto em 26/10/2026 ("detalhar Q93-1"). A Q93-1 já foi respondida por você em 22/10/2026 (alternativa A, dividir em duas linhas com vigência); este documento mostra o que essa resposta faz, linha por linha, e **não é uma decisão nova**. Nada foi aplicado ao dicionário nem à carga: a divisão entra quando você mandar consolidar (revisão 24). As leituras que faço do texto das fórmulas são minhas, marcadas como tal; o manual da Receita não as explica, e o contador as confirma.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- A planilha da Receita (leiaute 12) traz **11 linhas da cadeia do lucro real** cuja fórmula tem duas versões escritas no mesmo texto: "Até 31/12/2025 …" e "A partir de 01/01/2026 …". A linha vale de 2015 a 9999, e o ERP não consegue executar um texto com duas fórmulas dentro.
- Sua resposta de 22/10/2026 foi **dividir cada uma em duas linhas**, cada qual com a sua vigência: a primeira de 01/01/2015 a 31/12/2025, a segunda de 01/01/2026 a 31/12/9999. São **22 linhas no lugar de 11**.
- **Não há campo novo.** A estrutura que já existe (`Cad_Ecf_Tabela_Dinamica_Linha` com `Vigencia_Inicio`, `Vigencia_Fim` e `Motivo_Vigencia`) comporta a divisão. A carga dessa tabela vai de **4.475 para 4.486 linhas**.
- A divisão é a **única alteração** que a carga faz no que a Receita publicou, e fica registrada no `Motivo_Vigencia`. As fórmulas em si não são alteradas: cada versão é o texto da Receita, sem os rótulos "Até …" e "A partir de …".
- Achei **um ponto novo** ao ler as versões de 2026: a N630A linha 18 cita uma linha `16.001` que não existe na própria tabela (seção 6). Segue a mesma regra da Q93-2: o motor acusa e o contador decide.

## 2. A pergunta e a resposta

**Q93-1 (documento 93, seção 4.1).** As fórmulas com duas versões podem ser tratadas de três jeitos: (A) duas linhas separadas, cada uma com a sua vigência, sem campo novo; (B) uma entidade de fórmula com vigência; (C) o motor lê o texto "Até … A partir de …" na hora de executar. A recomendação era A.

**Resposta (22/10/2026): A.** Registrada na seção 7 do documento 93. O que este documento acrescenta é o detalhe do que muda em cada fórmula e como o motor escolhe a versão.

## 3. As 11 linhas e o que muda em 2026

Todas as 11 estão nas abas N610, N620 e N630 (variantes A, B e C), com vigência original de 01/01/2015 a 31/12/9999. A coluna "o que muda" é a minha leitura do texto das duas versões, sem a norma ao lado; **não executei as versões de 2026** (o teste com os seus dois arquivos de ECF, documento 93 seção 9, cobriu só as versões de 2025).

| Tabela e linha | O que a linha é | O que muda na versão de 01/01/2026 (leitura minha) |
|---|---|---|
| N610 linha 10 | Isenção (valor derivado do subtotal da linha 9) | O fator passa de 1,00 para 0,90 sobre o subtotal. |
| N610 linha 15 | Isenção (subtotal da linha 14) | O fator passa de 1,00 para 0,9. |
| N610 linha 50 | Redução (subtotal da linha 49) | O fator passa de 0,75 para 0,75 × 0,9. |
| N620 linha 18 | (−) Isenção e redução do imposto, na estimativa mensal | A conta do limite soma de volta nove linhas de dedução (N620 7, 9, 11, 12, 13, 14, 15, 16 e 17) ao imposto antes de comparar com o benefício da N610 linha 76. |
| N620 linha 19 | (−) Redução por reinvestimento, na estimativa mensal | A base soma de volta as mesmas nove deduções, e o valor do reinvestimento (N610 linha 77) entra multiplicado por 0,90 quando é ele que limita. |
| N620 linha 26 | Imposto de renda devido no mês | Soma de volta as mesmas nove deduções ao resultado (as linhas 7 a 20 continuam sendo subtraídas, mas essas nove voltam). |
| N630A linha 17 | (−) Isenção e redução do imposto, lucro real (PJ em geral) | Como a N620 18: soma de volta dez linhas de dedução (N630 6, 8, 10 a 16 e 16.10) antes de comparar com o benefício. |
| N630A linha 18 | (−) Redução por reinvestimento, lucro real (PJ em geral) | Soma de volta as mesmas dez deduções e usa 0,9 × N610 linha 77 como teto. Cita a linha `16.001`, que não existe (seção 6). |
| N630A linha 26 | Imposto de renda a pagar (PJ em geral) | Soma de volta as mesmas dez deduções ao resultado. |
| N630B linha 23 | Imposto de renda a pagar (financeiras) | Soma de volta dez deduções (N630 6, 8 a 15 e 15.10). |
| N630C linha 23 | Imposto de renda a pagar (seguradoras e previdência aberta) | A mesma soma de volta da N630B. |

**Em palavras simples (leitura minha):** nas três linhas da N610, a isenção e a redução de 2026 valem 90% do que valiam (o 0,9 que aparece nas fórmulas). Nas linhas de imposto devido e de limite do benefício (N620 e N630), a versão de 2026 soma de volta ao imposto as deduções de incentivo listadas (cultura, alimentação do trabalhador, audiovisual, fundos da criança e do idoso, desporto, PRONON, PRONAS/PCD, licença-maternidade e paternidade, reciclagem), de modo que elas deixam de reduzir o imposto nesse cálculo. O desenvolvimento tecnológico (N620 10 e N630A 9) não está na lista de soma de volta. **Não verifiquei** qual dispositivo da LC 224/2025 ou da regulamentação gera cada soma de volta; quem confirma é o contador. O ERP não precisa dessa explicação para executar: ele executa o texto da fórmula vigente na data.

## 4. O que a divisão produz

Para cada uma das 11 linhas, a carga grava duas linhas com o mesmo código, o mesmo tipo (`Tipo_Linha`), o mesmo formato e a mesma descrição, mudando só a fórmula e a vigência:

| | Versão 1 | Versão 2 |
|---|---|---|
| `Vigencia_Inicio` | 01/01/2015 | 01/01/2026 |
| `Vigencia_Fim` | 31/12/2025 | 31/12/9999 |
| `Formula` | o texto sob "Até 31/12/2025", sem o rótulo | o texto sob "A partir de 01/01/2026", sem o rótulo |
| `Motivo_Vigencia` | "Linha dividida na carga: a fórmula publicada trazia duas versões (até 31/12/2025 e a partir de 01/01/2026)" | o mesmo texto, indicando a versão de 2026 |

Exemplo, N610 linha 50 (redução): a versão 1 fica `N610(49)*0,75` com vigência até 31/12/2025; a versão 2 fica `N610(49)*0,75*0,9` a partir de 01/01/2026.

**Sobre a vigência inicial da versão 1:** mantive 01/01/2015, a data que a planilha traz para a linha. Isso não diz que a fórmula "até 2025" era igual em 2015 a 2024; diz só que a planilha da Receita não separa esse período, e a carga não inventa o que ela não publica.

**Já existe um caso parecido na carga.** A P200 linha 24 (resultados não tributáveis de cooperativas, lucro presumido) já está em duas linhas, uma de 2015 a 2025 e outra a partir de 2026; foi a própria planilha que as publicou separadas. A divisão das 11 linhas segue o mesmo desenho.

**Quantas linhas:** 4.475 − 11 + 22 = **4.486** na cadeia do lucro real. As duas linhas do lucro presumido do documento 99 (P200 26 e P400 21, ver a seção 5) somam mais duas se você as aprovar na consolidação.

**O que não muda no dicionário:** nenhuma entidade, nenhum campo, nenhum domínio. A divisão acontece na **carga** da tabela, e o dicionário (922 entidades, 9.998 campos) fica igual por causa dela.

## 5. As três linhas fora da cadeia que também têm duas versões

Na mesma tabela de carga há três linhas com o mesmo padrão que **não** estão entre as 11 da cadeia do lucro real:

| Linha | O que é | Onde está tratada |
|---|---|---|
| P200 linha 26 | Base de cálculo do imposto sobre o lucro presumido | Documento 99 (cadeia do lucro presumido da ECF): divisão proposta lá, mesma regra. |
| P400 linha 21 | Base de cálculo da CSLL no lucro presumido | Documento 99, idem. |
| S200 linha 90 | Total de tributos a pagar (TEF e SAF), vigência a partir de 01/01/2021 | **Nenhum documento até agora.** A versão de 2026 soma a linha 55 ao total (`S200(40)+S200(55)`). |

A S200 linha 90 vira a pergunta **Q118-1** (seção 7): ela segue a mesma regra assim que o motor do TEF e SAF entrar.

## 6. Ponto novo: referência a uma linha que não existe

Na versão de 01/01/2026 da N630A linha 18, a fórmula cita `N630("16.001")`. A aba N630A tem as linhas 16, 16.01 a 16.07, 16.10, 16.15 e 16.50, mas **não tem a 16.001**. Pode ser erro de digitação da Receita, parecido com o `M(344)` da Q93-2 e o `FIM_SE` que falta na N660 linha 3 (documento 93, seção 9).

Mantenho como publicado. Como nos outros erros da planilha, o motor **acusa** a linha e **não calcula** até o contador dizer qual é a leitura certa; eu não escolho (não sei se é a 16.01, a 16.10 ou outra) e a carga não corrige o que a Receita publicou. Vira a **Q118-2**.

As outras referências das 11 fórmulas, nas duas versões, existem nas suas tabelas (conferi todas as citações de linha contra a carga).

## 7. Como o motor escolhe a versão (leitura minha)

O motor carrega as linhas vigentes na **data de início do período apurado** (`Competencia_Inicio` da apuração, o `DT_INI` do registro 0000 da ECF). Para o ano-calendário 2025, vale a versão 1; para períodos iniciados a partir de 01/01/2026, a versão 2. Os períodos da ECF (anual, trimestres e meses da estimativa) começam e terminam dentro do ano-calendário; por isso não conheço caso de período que atravesse a virada de 31/12/2025 para 01/01/2026, e se existir é pergunta ao contador. A ECF do ano-calendário 2026 usa a versão 2 inteira.

**Cuidado com a estimativa de 2026:** o mês de janeiro de 2026 começa em 01/01/2026 e usa a versão 2, mesmo que a empresa tenha a ECF do ano 2025 ainda em preparo. A data que decide é a do período apurado, não a data em que o contador gera a ECF.

## 8. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q93-1 | **Respondida em 22/10/2026:** alternativa A. Este documento só detalha. | Entra na revisão 24 (carga de 4.486 linhas). |
| Q118-1 | A S200 linha 90 (TEF e SAF) também é dividida em duas linhas na carga, pela mesma regra, quando o motor do TEF e SAF entrar? | Sim, mesma regra, sem campo novo. Não depende de nada além da sua decisão. |
| Q118-2 | A referência `16.001` da N630A linha 18 (versão de 2026): o contador confirma qual é a linha certa, ou a Receita já corrigiu em planilha mais nova? | O motor acusa a linha e não calcula até a resposta; a carga mantém o texto publicado. |
| Q118-3 | O contador confere as 11 fórmulas de 2026 contra a lei (a soma de volta das deduções e o fator 0,90), já que meu teste só cobriu 2025? | Faz parte da Q93-4 (versões de 2026 não testadas); sem nada novo a desenhar. |

## 9. Estado do que você respondeu em 22/10/2026 (correção do registro)

Ao preparar este detalhe achei **um erro meu de registro**: a seção 1.4 (Q93) e a seção 1.2 (Q96) do documento 38 estavam mostrando como abertas perguntas que você já respondeu em 22/10/2026 (Q93-1, Q93-2, Q93-3, Q93-5, Q93-5b, Q93-5d, Q93-6 e as Q96-1 a Q96-17), porque reconstruí o documento 38 em 23/10 a partir de uma versão anterior. As revisões 21, 22 e 23 do dicionário também **não aplicaram** o que você aprovou nos documentos 93 e 96 (por exemplo, as entidades `Mov_Ecf_Apuracao_Linha_Valor`, com 10 campos, e `Mov_Ecf_Escolha_Contador_Ano`, com 8, e o campo `Base_Estimativa`). Eu não as listei como pendentes de aplicação.

O que está **realmente aberto** da Q93: Q93-3b (rastro do cálculo ou composição pela Parte A), Q93-7 (quais linhas são o imposto devido) e Q93-8 (se o ERP só soma ou também sugere lançamentos). A Q93-4 segue com a confirmação do contador para `CREDITO`, as variantes não testadas e as versões de 2026. As demais estão respondidas e entram na **revisão 24**, se você mandar consolidar. Já corrigi os documentos 38, 113 e 117.

# Origem: documento 125

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## P130 e P230 do lucro presumido por contas mapeadas, e as respostas às Q99-1 a Q99-6 — Documento 125

> **Nota de 27/10/2026 (documento 131):** a conferência com o manual **corrige** duas recomendações deste documento: o P130 e o P230 exigem também `OPT_REFIS` = S (Q125-5, e a seção 6 não vale quando diz que o desenho não exige o Refis) e o **X280 não pode ficar de fora** (Q125-7 foi substituída pela Q131-1).

> **Respostas de 27/10/2026 registradas (D-N372, documento 14); nada foi aplicado ao dicionário.** O dicionário continua na **revisão 24** (925 entidades e 10.033 campos); a revisão 25 (929 entidades e 10.096 campos com o que já espera) aguarda o seu "consolidar". Este documento tem duas partes: o que você respondeu e como li (seção 2), e o **desenho novo** que a sua resposta à Q99-1 pede (seções 3 a 8), com **sete perguntas** (Q125-1 a Q125-7) e a lista de campos que você precisa ver antes de eles entrarem.

*Documento pedido pela sua resposta à Q99-1 ("P130 e P230: estes dois itens podem ser incluídos agora, pois vão ser contas mapeadas para estes registros que vão compor os valores destes itens"). Estende o documento 99 (cadeia do lucro presumido). As leituras de norma e de prática contábil são minhas e **não foram conferidas** com o contador nem no texto oficial.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **O alcance muda:** o lucro presumido passa a ter **as seis abas do bloco P** (P130, P200, P230, P300, P400 e P500; 252 linhas), e não só o núcleo de quatro (132 linhas). Você respondeu **o contrário da minha recomendação** na Q99-1, e a sua resposta prevalece.
- **De onde vêm os valores do P130 e do P230:** de **contas contábeis mapeadas às linhas**, somadas por período, com ajuste do contador e motivo (a mesma ideia da Q99-2, que você aprovou para as "demais receitas e exclusões" do P200 e do P400).
- **O que falta no dicionário:** hoje uma conta só se liga a um **código do plano referencial** (`Cad_Conta_Contabil_Referencial`); **nada liga uma conta a uma linha de tabela dinâmica**. Proponho **1 entidade nova de mapeamento** (`Cad_Ecf_Linha_Mapeamento`, **10 campos**), que serve ao P130, ao P230, e também às linhas de "demais receitas e exclusões" do P200 e do P400 (a Q99-2).
- **O P230 quase não precisa de mapeamento:** das 38 linhas, **37 são cálculo** (lê o P130 e o P200) e **só a linha 38** (redução por reinvestimento) é editável. O peso do mapeamento está no **P130** (54 das 82 linhas são editáveis).
- **Campos aprovados que entram na revisão 25:** só o `Codigo_Referencia` (Q99-5, **1 campo**). Com a entidade de mapeamento, se você aprovar: **930 entidades e 10.107 campos** (seção 7).
- **Para o contador** (seção 6): o P130 e o P230 valem, pelo manual, para o presumido **optante pelo Refis** com isenção ou redução; o P130 **não tem os percentuais majorados** da LC 224/2025 nem o de 38,4%; e a redução por reinvestimento tem texto de orientação que fala só de períodos até 2013.

## 2. Suas respostas e como as li

| Item | Sua resposta | Como li |
|---|---|---|
| **Q99-1** | "P130 e P230: estes dois itens podem ser incluídos agora, pois vão ser contas mapeadas para estes registros que vão compor os valores destes itens" | **Não** à minha recomendação (deixar para a segunda etapa): os dois entram **agora**, junto com o núcleo. Li "contas mapeadas para estes registros" como **contas contábeis ligadas às linhas do P130 e do P230**, cujo saldo no período compõe o valor da linha. **Se você quis dizer contas do plano referencial P150, diga** (a Q125-1 pergunta isso) |
| **Q99-2** | "Sim" | As "demais receitas e exclusões" do P200 e do P400 (linhas 11 a 25.02 do P200 e 7 a 20 do P400) vêm da **soma das contas mapeadas ao plano referencial P150**, com **ajuste do contador e motivo**; o ERP não inventa valor onde não há mapeamento e **avisa** o contador |
| **Q99-3** | "Sim" | A conferência entre a apuração do ERP e a da ECF **só avisa**, sem bloquear a geração (diferença acima de R$ 0,01) |
| **Q99-4** | "Sim" | Vale para o presumido a **mesma decisão** que você der à Q93-7c e d (que **continuam sem resposta**): imposto a pagar = P300 15 e P500 13, com o adicional dentro do item do IRPJ e sem as linhas de RET e de imposto postergado. Se a Q93-7 mudar o desenho, o presumido muda junto |
| **Q99-5** | "Sim" | Entra o campo `Codigo_Referencia` (texto, opcional) em `Cad_Ecf_Tabela_Dinamica_Linha`: o código da linha sem pontos, único por aba e vigência; as 4 colisões da X480 ficam sem valor e vão para a lista de pendências da carga. **+1 campo** |
| **Q99-6** | "Sim" | As funções novas (`ARRED`, `CASO`, `PERIODO_PRIMEIRO`, `PERIODO_ULTIMO`, `CONTAR`, `ANO`, `COD_NAT` e a referência a outro período) valem como leitura **provisória** até a Receita responder (documento 98) |
| **Q99-7** | Enviou a ECF 2025 de uma empresa de presumido, com o texto "ECF lucro presumido" | Lido como a resposta. Teste no documento 126: **108 de 108** linhas calculadas do P200, P300, P400 e P500 batem (com arredondamento por linha). P130, P230 e LC 224 seguem sem prova: o arquivo é de 2025 e tem `IND_RED_ISEN` = N |

## 3. O que são o P130 e o P230 (lido da carga, leiaute 12)

**P130, "Demonstração das Receitas Incentivadas do Lucro Presumido"** (82 linhas; 54 editáveis, 9 de cálculo alterável, 10 de cálculo não alterável, 9 rótulos). São **nove blocos**, um por benefício, com a mesma forma:

| Linha do bloco | Tipo | O que é |
|---|---|---|
| 4 linhas de receita | editável | **Receita bruta sujeita ao percentual** de 1,6%, 8%, 16% e 32% |
| Lucro presumido da atividade | cálculo alterável | Soma de cada receita × o seu percentual |
| Ajustes decorrentes de métodos (preços de transferência) | editável | Valor do ajuste |
| Recuperação de custos e despesas | editável | Valor |
| Lucro presumido **ajustado** da atividade | cálculo não alterável | A soma das três linhas acima |

Os nove blocos são: **atividade isenta; redução de 75%, 70%, 50%, 33,33%, 25% e 12,5%; redução por reinvestimento; demais atividades**. A linha 82 soma os nove lucros ajustados. Essa lista **coincide com os benefícios do registro X280** do leiaute (isenção, reduções de 75%, 70%, 50%, 33,33%, 25% e 12,5%, reinvestimento), o que me faz ler cada bloco como "as receitas de um benefício reconhecido".

**P230, "Cálculo da Isenção e Redução do Lucro Presumido"** (38 linhas; 21 de cálculo alterável, 15 de cálculo não alterável, 1 rótulo, 1 editável). São **sete blocos** (isenção e as seis reduções), cada um com: o lucro ajustado da atividade (lido do P130), a parcela do lucro com o benefício (lucro × 1,00, 0,75, 0,70, 0,50, 0,3333, 0,25 ou 0,125), o **imposto** (15%) e o **adicional** (10% sobre o que passa de R$ 20.000 por mês do período) proporcionais à fatia incentivada, e o total do bloco. A linha 37 soma tudo. **A linha 38**, "redução por reinvestimento" (válida desde 2020), é **editável** e é lida pelo P300 linha 9.

**Quem lê o quê:** o P230 lê o **P130** (lucros ajustados) e o **P200** (linhas 26, a base do IRPJ, e 22, o excedente de variação cambial) e usa `MESES_PERIODO()` (3 no trimestre). O resultado vai para o **P300**: a linha 8 ("isenção e redução do imposto") é **editável** na planilha, com o limite "não pode ser maior que a soma das linhas 3, 4 e 5", e a linha 9 (reinvestimento) é calculada a partir do P230 linha 38.

## 4. Como os valores nascem (proposta)

### 4.1 O mapeamento de contas às linhas

**O problema.** O P130 pede receita **por benefício e por percentual**. O dicionário já tem a receita por atividade e percentual (`Mov_Apuracao_Presuncao_Atividade`), mas **sem a dimensão do benefício**: uma conta de receita não diz se a receita é incentivada. A sua resposta resolve isso mapeando **a conta** à **linha**: a conta "receita de serviços do projeto na área da Sudene" é ligada à linha "redução de 75%, receita sujeita a 32%" do P130.

**A entidade nova (proposta; você ainda não a viu).**

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Linha_Mapeamento** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa para a qual o mapeamento vale |
| **ID_Tabela_Linha** | *referência (Cad_Ecf_Tabela_Dinamica_Linha)* | A linha **editável** que recebe a soma (do P130, e, pela Q99-2, do P200 e do P400). Linha de cálculo ou rótulo não aceita mapeamento |
| **Tipo_Origem** | *enumeração {conta_contabil, codigo_referencial}* | De onde sai o valor: de uma conta da empresa, ou do conjunto de contas ligadas a um código do plano referencial |
| **ID_Conta_Contabil** | *referência (Cad_Conta_Contabil), opcional* | Obrigatória quando a origem é `conta_contabil`. Conta **analítica** de resultado |
| **ID_Codigo_Referencial** | *referência (Cad_Plano_Referencial_Conta), opcional* | Obrigatório quando a origem é `codigo_referencial`: um código **vigente** do plano P150 da empresa (a regra de escolha do plano é a da revisão 18). As contas ligadas a ele por `Cad_Conta_Contabil_Referencial` entram na soma |
| **Operacao** | *enumeração {somar, subtrair}* | Como o saldo entra na linha |
| **Vigencia_Inicio**, **Vigencia_Fim**, **Motivo_Vigencia** | *data, data, texto opcional* | Vigência própria do mapeamento, no padrão de `Cad_Conta_Contabil_Referencial` |

**Regras propostas:**

- **Valor da linha** = soma, na `Operacao`, do **movimento líquido do período** (o trimestre da apuração) das contas mapeadas, na natureza da conta de resultado (receita: créditos menos débitos).
- Uma conta **não entra em duas linhas da mesma aba** na mesma vigência (evita contar duas vezes); o ERP bloqueia.
- **Sem mapeamento**, o ERP **não inventa valor** e avisa o contador (Q99-2). **Ajuste do contador** com motivo: o campo `Eh_Alterado` e o motivo de `Mov_Ecf_Apuracao_Linha_Valor` já existem.
- `Mov_Ecf_Apuracao_Linha_Valor.Origem` ganha o valor **`contas_mapeadas`** (hoje {calculo, lancamento, manual, importado_ecf}). **0 campos.**
- **Regime de caixa:** o movimento da conta segue a **contabilidade** (competência). A empresa que apura a receita do presumido por caixa precisa do **ajuste do contador** com motivo (o documento 99 já registrava o ponto; ver seção 6).

### 4.2 A fonte de cada grupo de linhas

| Linhas | Fonte proposta |
|---|---|
| **P130, 4 linhas de receita dos oito blocos incentivados** (isenta, 75%, 70%, 50%, 33,33%, 25%, 12,5% e reinvestimento) | **Contas mapeadas** à linha (o benefício e o percentual estão na linha) |
| **P130, 4 linhas de receita da "demais atividades"** (74 a 77) | **O total da receita por percentual** (o que a apuração já guarda e alimenta o P200 2, 4, 6 e 8) **menos** a soma dos oito blocos incentivados, no mesmo percentual (**Q125-2**) |
| **P130, ajustes de preços de transferência e recuperação de custos** (2 por bloco) | **Contas mapeadas**, com ajuste do contador (as mesmas linhas existem no P200 e entram na Q99-2) |
| **P130, linhas de cálculo** (lucro da atividade, lucro ajustado, total) | **Fórmula** da planilha |
| **P230, linhas 2 a 37** | **Fórmula** da planilha (lê P130 e P200). Não há valor a mapear |
| **P230, linha 38** (redução por reinvestimento) | **Digitada pelo contador, com motivo** (**Q125-3**) |
| **P300, linha 8** (isenção e redução do imposto) | O ERP **preenche com o P230 linha 37** e o contador pode alterar com motivo (**Q125-4**) |

### 4.3 Quando o P130 e o P230 existem

O perfil fiscal já guarda os indicadores do registro 0020 (revisão 17), entre eles o **`IND_RED_ISEN`** (isenção e redução do imposto para o lucro presumido). **Proponho:** o P130 e o P230 são gerados **só quando** a forma de tributação é lucro presumido **e** o indicador é **sim**; fora disso as duas abas não existem para a empresa (**Q125-5**). Se uma conta mapeada ao P130 tiver movimento com o indicador em **não**, o ERP **avisa**.

### 4.4 Exemplo (valores ilustrativos)

Trimestre com receita de serviços de **R$ 600.000**, tudo no percentual de 32%. **R$ 200.000** estão numa conta mapeada à linha P130 **14** (bloco de redução de 75%, receita sujeita a 32%). Sem outras receitas nem exclusões.

| Passo | Conta | Resultado |
|---|---|---|
| P130 14 (conta mapeada) | Saldo do período da conta | **R$ 200.000** |
| P130 77 (demais atividades, 32%) | 600.000 − 200.000 | **R$ 400.000** |
| P130 15 e P130 18 (bloco de 75%) | 200.000 × 0,32 | **R$ 64.000** |
| P130 78 e P130 81 (demais) | 400.000 × 0,32 | **R$ 128.000** |
| P130 82 | 64.000 + 128.000 | **R$ 192.000** |
| P200 26 (base do IRPJ) | 600.000 × 0,32 | **R$ 192.000** |
| P300 3 e 4 (imposto e adicional integrais) | 192.000 × 15% = 28.800; (192.000 − 60.000) × 10% = 13.200 | **R$ 28.800 e R$ 13.200** |
| P230 9 (imposto do bloco de 75%) | 192.000 × 0,15 × 0,75 × (64.000 / 192.000) | **R$ 7.200** |
| P230 10 (adicional do bloco) | 132.000 × 0,10 × 0,75 × (64.000 / 192.000) | **R$ 3.300** |
| P230 11 e P230 37 | 7.200 + 3.300 | **R$ 10.500** |
| P300 8 (isenção e redução) | Preenchida com P230 37; limite: 42.000 | **R$ 10.500** |
| P300 15 (IRPJ a pagar) | 28.800 + 13.200 − 10.500 | **R$ 31.500** |

*Conferência por fora:* a fatia incentivada é um terço do lucro; o imposto integral dela é R$ 14.000 e o benefício de 75% tira R$ 10.500, que é 75% de R$ 14.000. O limite de 20.000 por mês é de 60.000 no trimestre.

## 5. Conferências (só avisos, como na Q99-3)

| Conferência | Regra proposta |
|---|---|
| **Receita do P130 contra a do P200** | A soma, por percentual, dos nove blocos do P130 = a receita do P200 no mesmo percentual (2, 4, 6 e 8). Pela Q125-2 ela fecha por construção; o aviso vale quando o contador alterar uma linha |
| **P300 8 contra P230 37** | Se o contador alterou a linha 8, mostra a diferença e o motivo |
| **P300 8 acima de P300 3 + 4 + 5** | Excede o limite da orientação da linha: aviso (o PVA da Receita pode recusar) |
| **P230 6 contra o X280** | Uma página de ajuda de software que li diz que o PVA exige que a soma do valor de incentivo do X280 com benefício "01 isenção" seja igual à soma do P230 linha 6 nos quatro trimestres ([Alterdata](https://ajuda.alterdata.com.br/prosoftcontabil/c1490-sped-ecf-registro-p230-x280-148076623.html)). **O dicionário não tem o X280** (ver Q125-7), então esta conferência **não existe** hoje |
| **Mapeamento sem saldo** ou conta de resultado com movimento e sem mapeamento | Aviso ao contador, linha a linha |

## 6. Para o contador (fora do desenho)

- **Quem usa o P130 e o P230.** O texto do campo `IND_RED_ISEN` do 0020 diz que é a PJ do lucro presumido **optante pelo Refis** que usufrui isenção ou redução do imposto, e a descrição do P130 que li num leiaute publicado por um software diz o mesmo ([Senior](https://documentacao.senior.com.br/goup/5.10.3/Menu_Controladoria/sped/contabil-fiscal-ecf/bloco-p.htm)). O desenho **não exige o Refis**: só o indicador. O contador diz se a condição existe. Uma página de consultoria que li diz que o lucro presumido está **excluído** do benefício de 75% da Sudam e da Sudene (seção 9), o que não casa com o P230.
- **Percentuais majorados da LC 224/2025 e 38,4%.** O P130 só tem 1,6%, 8%, 16% e 32%; o P200 tem 38,4% e, a partir de 2026, o acréscimo de 10% sobre a faixa que passa do limite. O P130 **não tem onde informar** isso. O desenho segue o P130 como publicado, e o contador diz como a Receita espera o dado.
- **Redução por reinvestimento.** A orientação da linha P300 9 fala em depósito nos bancos regionais e em **períodos até 31/12/2013**, e a linha do P230 vale desde **2020**. O contador diz se a redução ainda se aplica e como se informa (por isso a Q125-3 recomenda digitar).
- **Regime de caixa.** Receita do presumido por caixa não coincide com o movimento contábil por competência (documento 99, seção 5).
- **O documento 99 (seção 10) diz** que os capítulos das Perguntas e Respostas que li confirmam "a ausência de incentivo no presumido". Isso **não casa** com a existência do P130 e do P230. Leio a frase como "sem incentivos de dedução do imposto" (por exemplo, programas que deduzem imposto do lucro real); **não reli o capítulo**. O contador confirma, e eu corrijo o documento 99.

## 7. O que muda no dicionário

| Item | Efeito | Campos |
|---|---|---|
| **Q99-5 (aprovada)** | `Codigo_Referencia` em `Cad_Ecf_Tabela_Dinamica_Linha` | **+1** |
| Q99-6 (aprovada) | Texto da seção de funções: leitura provisória; sem campo | 0 |
| Q99-2, Q99-3, Q99-4 (aprovadas) | Regras da apuração do presumido (fonte por contas mapeadas, conferência só aviso, imposto a pagar); sem campo, e dependem da entidade da Q125-1 para a Q99-2 | 0 |
| **Q125-1, se aprovada** | Entidade `Cad_Ecf_Linha_Mapeamento` (seção 4.1) | **+1 entidade, +10** |
| Q125-1 | Valor `contas_mapeadas` em `Mov_Ecf_Apuracao_Linha_Valor.Origem` | 0 |
| Q125-6, se aprovada | P200 26 e P400 21 em duas linhas de vigência cada (como a Q93-1; doc 99 seção 2): **+2 linhas de carga**, 0 campos | 0 |
| Carga do P130 e do P230 | Já está na carga (82 e 38 linhas); nada muda | 0 |

**Contagem:**

| Cenário | Entidades | Campos |
|---|---|---|
| Revisão 25 prevista antes desta rodada (documentos 123 e 124) | 929 | 10.096 |
| Com a Q99-5 (aprovada) | 929 | **10.097** |
| Com a entidade de mapeamento (Q125-1) | **930** | **10.107** |

## 8. Perguntas

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q125-1** | O mapeamento é **uma entidade só** (`Cad_Ecf_Linha_Mapeamento`, 10 campos), que liga **conta contábil** (P130) ou **código do plano P150** (P200 e P400, Q99-2) a uma linha editável? Ou você queria só **código do plano referencial** também para o P130? | Entidade única. O P130 precisa de **conta** porque o código do P150 não diz se a receita é incentivada |
| **Q125-2** | As quatro linhas de "**demais atividades**" do P130 (74 a 77) saem do **total da receita por percentual menos os oito blocos incentivados**, e só as contas incentivadas são mapeadas? | Sim: mapear toda a receita da empresa seria trabalho sem ganho |
| **Q125-3** | A linha 38 do P230 (**redução por reinvestimento**) é **digitada pelo contador, com motivo**, e não por contas mapeadas? | Sim: é um valor de imposto com condições, e não saldo de conta |
| **Q125-4** | O ERP **preenche o P300 linha 8** com o P230 linha 37, e o contador pode alterar com motivo? | Sim |
| **Q125-5** | O P130 e o P230 só são gerados com **lucro presumido e o indicador `IND_RED_ISEN` = sim** no perfil? | Sim |
| **Q125-6** | **P200 26 e P400 21** (duas versões de fórmula no mesmo texto, até 2025 e a partir de 2026) são divididas em **duas linhas de vigência**, como as 11 da Q93-1? | Sim (sem isso o motor lê o texto inteiro) |
| **Q125-7** | O **X280** (atividades incentivadas) **fica de fora agora**? Ele guarda ato concessório, órgão, projeto, vigência e receita líquida por benefício, e a Receita confere o P230 linha 6 contra ele | Sim, fica de fora; o contador diz se o ERP deve gerá-lo, e então o desenho entra junto da lista do bloco X |

**Também confirme** as duas leituras da seção 2: a da **Q99-1** (contas contábeis ligadas às linhas, e não só códigos do P150) e a da **Q99-4** ("sim" como adoção do desenho do documento 99, atado à Q93-7).

## 9. Limites do que li

- Li a **carga** das abas P130, P230, P200 (linhas 20.01 a 26) e P300 (linhas 1 a 17), com fórmulas e orientações; as **descrições do 0020 e do X280** do leiaute 12; os documentos 88, 93, 99 e 118; e o dicionário na revisão 24.
- Das páginas externas, a [Alterdata (P230 e X280)](https://ajuda.alterdata.com.br/prosoftcontabil/c1490-sped-ecf-registro-p230-x280-148076623.html) trata só da validação P230 6 contra o X280 e não menciona o P130; a [Senior](https://documentacao.senior.com.br/goup/5.10.3/Menu_Controladoria/sped/contabil-fiscal-ecf/bloco-p.htm) lista os campos do P130 e do P230 (iguais), com a observação sobre o Refis. A [Planning (Sudam e Sudene)](https://planning.com.br/incentivos-sudam-sudene-irpj/) diz que o lucro presumido está **excluído** do benefício de 75%, o que **contraria** o P230 da planilha; **não resolvi isso** e o deixo para o contador, junto do ponto do Refis.
- **Não provei** o desenho contra arquivo real de ECF: o arquivo de presumido que você enviou (documento 126) prova o núcleo (P200, P300, P400 e P500) em 2025, mas **não tem P130 nem P230** (`IND_RED_ISEN` = N), então estes dois seguem sem prova.
- Nada foi validado pelo contador.

# Origem: documento 126

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Teste do lucro presumido com ECF real (Q99-7) — Documento 126

> **Respondidas em 27/10/2026 (D-N374, documento 127): Q126-1 sim; Q126-2 sim, com o Refis por período; Q126-3 sim, com o detalhamento do caixa no documento 127.**
>
> **Nada foi aplicado ao dicionário.** Ele continua na **revisão 24** (925 entidades e 10.033 campos); a revisão 25 (929 entidades e 10.097 campos com o que já espera) aguarda o seu "consolidar". **Leitura que fiz:** o arquivo que você enviou, com o texto "ECF lucro presumido", é a **resposta à Q99-7** (pedi um arquivo real de presumido para provar as fórmulas). **Resultado:** as fórmulas da Receita reproduzem **108 de 108** linhas calculadas do arquivo, **desde que cada linha calculada seja arredondada a 2 casas antes de alimentar a seguinte**. Há **3 perguntas** (Q126-1 a Q126-3).

*Documento pedido pelo seu envio do arquivo `SpedEcf-43671544000198-Original-dez.2025.txt` (ECF do ano-calendário 2025, lucro presumido trimestral). Estende os documentos 99 e 125. As leituras de norma e de prática contábil são minhas e **não foram conferidas** com o contador.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Prova do núcleo do presumido (P200, P300, P400 e P500): 108 de 108** linhas calculadas batem com o arquivo, nos quatro trimestres de 2025. Sem o arredondamento por linha, são 106 de 108 (dois desvios de R$ 0,01 na linha 15 do P300). O arredondamento por linha é o que a função `ARRED` que você aprovou na Q99-6 faz; o teste mostra **onde ela precisa ser aplicada**: em toda linha calculada.
- **A fonte das "demais receitas" que você aprovou na Q99-2 se confirma no arquivo:** a linha 11 do P200 (rendimentos de aplicação financeira) é igual, nos quatro trimestres, ao valor da conta referencial `3.01.01.05.01.05` do P150.
- **O percentual de presunção não sai do código do P150.** No 4º trimestre o arquivo tem R$ 350.000,00 na conta referencial de "prestação de serviços" e os mesmos R$ 350.000,00 na linha de **8%** do IRPJ (P200 4) e de **12%** da CSLL (P400 2). Isso confirma o desenho do documento 99 (o percentual vem da atividade, em `Mov_Apuracao_Presuncao_Atividade`) e mostra o caso em que o código sozinho não basta.
- **O arquivo traz dois fatos que o dicionário não guarda:** a empresa é **optante do Refis** (0010) e reconhece a receita por **regime de caixa** (0010). O perfil fiscal não tem campo para nenhum dos dois (Q126-2 e Q126-3).
- **P130 e P230 não foram provados:** o arquivo não tem esses registros (o indicador `IND_RED_ISEN` é não). Eles seguem desenhados no documento 125 e sem prova.
- **LC 224/2025 não foi provada:** o arquivo é de 2025, antes da lei. As fórmulas de 2026 seguem como leitura provisória (Q99-6).
- **Provisão contábil e ECF diferem em R$ 0,01** em três dos quatro trimestres (seção 6.1, Q126-1).

## 2. O arquivo

### 2.1 Registros 0010 e 0020 (o que decide o presumido)

| Campo | Valor no arquivo | O que significa |
|------------------------|--------|--------------------------------------------------|
| `0010.FORMA_TRIB` | 5 | Lucro presumido |
| `0010.FORMA_APUR` | T | Apuração trimestral |
| `0010.COD_QUALIF_PJ` | 01 | PJ em geral |
| `0010.FORMA_TRIB_PER` | PPPP | Presumido nos quatro trimestres |
| `0010.OPT_REFIS` | **S** | **Optante pelo Refis** |
| `0010.TIP_ESC_PRE` | C | Obrigada a entregar a ECD (ou entrega facultativa) |
| `0010.IND_REC_RECEITA` | **1** | **Regime de caixa** (2 seria competência) |
| `0020.IND_ALIQ_CSLL` | 1 | CSLL a 9% |
| `0020.IND_RED_ISEN` | **N** | **Sem isenção ou redução do imposto** |
| Os outros 27 indicadores do 0020 | N | Todos não |

### 2.2 Registros do bloco P

| Registro | Linhas no arquivo | Observação |
|------|-----|----------------------------------------------|
| P030 | 4 | T01 a T04 de 2025 |
| P100 e P150 | 2.928 e 844 | Plano referencial de balanço e de resultado, por trimestre |
| P200 | 100 | 25 linhas por trimestre; 2 com fórmula (10 e 26) |
| P300 | 69 | Linhas 1, 3, 4, 10 e 15 com valor |
| P400 | 88 | 22 linhas por trimestre; 15 com fórmula |
| P500 | 61 | Linhas 1, 2, 4 e 13 com valor |
| **P130 e P230** | **0** | Não existem no arquivo (coerente com `IND_RED_ISEN` = N) |
| **X280** | **0** | Idem |

## 3. Como testei

1. Usei **as fórmulas da carga de tabelas dinâmicas** do dicionário (Cad_Ecf_Tabela_Dinamica_Linha, a planilha da Receita), só as **versões vigentes em 2025** (as da LC 224 não valem em 2025).
2. As linhas **editáveis** (receita por percentual, rendimentos, retenções) foram **lidas do arquivo**; as **calculadas** foram **refeitas** pelo motor de fórmulas e **comparadas** com o valor gravado. Linha ausente no arquivo vale zero.
3. Parâmetros lidos do arquivo: qualificação 01 (PJ em geral), alíquota da CSLL 1 (9%), apuração trimestral.
4. O teste roda **na memória**: nada foi gravado no dicionário e a planilha da Receita não foi alterada.

## 4. Resultado

| Aba | Linhas calculadas comparadas | Batem | Observação |
|-----|-----|-----|------------------------------------------|
| P200 | 8 | 8 | Linhas 10 e 26 nos quatro trimestres |
| P300 | 20 | 20 | Linhas 1, 3, 4, 9 (zero) e 15 |
| P400 | 60 | 60 | 15 linhas por trimestre |
| P500 | 20 | 20 | Linhas 1, 2, 4, 13 e 14 |
| **Total** | **108** | **108** | Com arredondamento por linha |

**Sem o arredondamento por linha: 106 de 108.** Os dois desvios são da linha 15 do P300 (imposto a pagar), de R$ 0,01 no T01 e no T03. A razão: o arquivo grava a linha 3 (15%) e a linha 4 (adicional) **já arredondadas** e a linha 15 é a soma delas menos a retenção; o motor, sem arredondar, somava os valores com mais casas. Arredondando cada linha calculada (meio para cima ou meio para o par dão o mesmo resultado neste arquivo), os 108 batem.

**A cadeia do 4º trimestre, linha a linha (todos os valores batem com o arquivo):**

| Passo | Conta | Valor (R$) |
|------------------------------|------------------------------------|------------|
| Receita a 32% (P200 8) | lida do arquivo | 441.504,72 |
| Receita a 8% (P200 4) | lida do arquivo | 350.000,00 |
| Resultado dos percentuais (P200 10) | 441.504,72 × 32% + 350.000,00 × 8% | 169.281,51 |
| Rendimentos de aplicação (P200 11) | lida do arquivo | 52.629,73 |
| **Base do IRPJ (P200 26 = P300 1)** | 169.281,51 + 52.629,73 | **221.911,24** |
| IRPJ a 15% (P300 3) | 221.911,24 × 15% | 33.286,69 |
| Adicional (P300 4) | (221.911,24 − 60.000,00) × 10% | 16.191,12 |
| Retenção na fonte (P300 10) | lida do arquivo | 9.368,84 |
| **IRPJ a pagar (P300 15)** | 33.286,69 + 16.191,12 − 9.368,84 | **40.108,97** |
| Resultado dos percentuais (P400 6) | 441.504,72 × 32% + 350.000,00 × 12% | 183.281,51 |
| **Base da CSLL (P400 21 = P500 1)** | 183.281,51 + 52.629,73 | **235.911,24** |
| **CSLL a pagar (P500 13)** | 235.911,24 × 9% | **21.232,01** |

A base da CSLL (235.911,24) é **maior** que a do IRPJ (221.911,24) só no 4º trimestre, porque os R$ 350.000,00 entram a 8% no IRPJ e a 12% na CSLL. É o comportamento esperado do presumido.

## 5. O que o arquivo confirma do desenho

| Ponto do desenho | O que se viu no arquivo |
|------------------------------------|------------------------------------------------------|
| P200 11 por **soma das contas mapeadas ao P150** (Q99-2, aprovada) | Igual à conta referencial `3.01.01.05.01.05` ("Outras Receitas Financeiras") nos 4 trimestres: 100.497,50, 122.867,27, 95.603,23 e 52.629,73. Prova com **um** código; os outros códigos do P200 vieram zerados |
| Receita por percentual vem da **atividade** (documento 99) | P200 8 (32%) é a conta de locação em todos os trimestres; P200 4 (8%) no T04 é a mesma conta de "prestação de serviços" que o arquivo marca a 8%. O código sozinho não diz o percentual |
| Soma dos percentuais = receita bruta do P150 | Nos 4 trimestres, a soma das linhas de receita por percentual (P200 e P400) é igual à receita bruta do P150 (`3.01.01.01.01`): 437.033,98, 441.504,72, 441.504,72 e 791.504,72 |
| `ARRED` como função provisória (Q99-6, aprovada) | Necessária em toda linha calculada; sem ela, R$ 0,01 de desvio |
| CSLL a pagar sem retenção (Q99-4, atada à Q93-7) | P500 13 = P500 4 = P500 2 nos 4 trimestres (o arquivo não tem retenção de CSLL) |
| P130 e P230 só com `IND_RED_ISEN` = sim (Q125-5, sem resposta) | Compatível: o arquivo é **Refis = S** e **IND_RED_ISEN = N**, e **não traz** P130 nem P230. Mostra que o Refis, sozinho, não gera os dois registros. É **um** arquivo, não regra |

## 6. O que o arquivo mostra que o desenho ainda não cobre

### 6.1 Provisão contábil diferente da ECF em R$ 0,01

O P150 traz a **provisão para o IRPJ** e a **provisão para a CSLL** do trimestre. A da CSLL é **igual** ao P500 nos 4 trimestres. A do IRPJ **não** é igual à soma das linhas 3 e 4 do P300 em três trimestres:

| Trimestre | Provisão no P150 (R$) | P300 3 + 4 (R$) | Diferença |
|-----|-----------|-----------|-----------|
| T01 | 54.087,09 | 54.087,10 | −0,01 |
| T02 | 60.037,21 | 60.037,20 | +0,01 |
| T03 | 53.221,19 | 53.221,18 | +0,01 |
| T04 | 49.477,81 | 49.477,81 | 0,00 |

Os sinais mudam, então não é um método único de arredondamento: a contabilidade da empresa calculou o IRPJ por outro caminho. **Consequência para o ERP:** se o lançamento da provisão sair de um cálculo e a ECF sair de outro, a conferência que você aprovou como **só aviso** (Q99-3) avisaria por R$ 0,01. **Q126-1.**

### 6.2 Optante do Refis sem os campos do 0010

`OPT_REFIS` = S muda o que a ECF aceita (por exemplo, o texto de `FORMA_TRIB_PER` e os registros Y680 e Y681, que o arquivo traz). Pelo documento 91, o perfil fiscal (`Cad_Empresa_Perfil_Fiscal`) tem hoje **a forma de tributação** (`FORMA_TRIB`) e **o tipo de entidade imune ou isenta** (`TIP_ENT`) do 0010. **Não tem** `OPT_REFIS`. Dos outros campos do 0010 não conferi aqui se o dicionário já os obtém de dados existentes. **Q126-2.**

### 6.3 Receita por regime de caixa

`IND_REC_RECEITA` = 1: a empresa reconhece a receita do presumido **no recebimento**, não na emissão. No documento 99 (seção 5) eu tinha deixado como "a conferir" se a apuração do presumido do dicionário distingue caixa e competência. **Conferi: não distingue.** O único campo parecido do dicionário (`Situacao_Transicao`, valor `receita_regime_caixa`) é da transição da reforma tributária, não do presumido. No arquivo, a receita do 4º trimestre (R$ 350.000,00 + R$ 441.504,72) bate com a **receita bruta do resultado contábil** (P150), e não tenho como saber, só pelo arquivo, se o contador a ajustou por caixa antes. **Q126-3.**

### 6.4 Para o contador (não decidi nada)

- **Classificação do R$ 350.000,00 do 4º trimestre:** a conta referencial é de "prestação de serviços" e o percentual usado é o de 8% (IRPJ) e 12% (CSLL), e há "custo dos produtos de fabricação própria vendidos" de R$ 110.250,00 no mesmo trimestre. Não afirmo erro; o ponto é que o percentual vem da atividade que o contador classifica, e o ERP precisa guardar essa classificação com motivo (já é o desenho do documento 99).
- **Optante do Refis sem benefício** (`IND_RED_ISEN` = N): confirmar com o contador se isso é o caso comum, porque o desenho do documento 125 depende disso (item do documento 38, seção 2.2).
- **Regime de caixa com `TIP_ESC_PRE` = C:** o manual diz que o presumido por competência é obrigado a entregar a ECD; o arquivo é por caixa e mesmo assim marca "C" (o manual aceita a entrega facultativa). Sem consequência para o dicionário.

## 7. Defeitos da planilha da Receita encontrados no teste

O teste precisou de **três reparos em memória** (a planilha não foi alterada). Os dois primeiros são da planilha; o terceiro é convenção de data:

| Aba e linha | Defeito | Efeito |
|-----------|--------------------------------------------|-------------------------------------|
| P300 9 | Parênteses que não fecham (já está no documento 98, pergunta 2) | O motor não lê a fórmula; a linha 9 só deu zero porque o P230 38 não existe no arquivo |
| P500 2 | Barra vertical `\|` sobrando no fim da fórmula | O motor para; reparo: retirar o caractere |
| P500 2, M300B, M350B, T181 e U182 | Compara a data de início com texto no formato `"2022-01-01"` (ou `"2024-12-31"`), enquanto a ECF grava a data como `ddmmaaaa` (`01012025`) | Sem converter, a comparação de texto dá resultado errado. **O ERP compara datas como datas**, o que resolve; não é pendência do dicionário |

Se você decidir enviar a consulta à Receita (documento 98), os dois primeiros podem entrar na lista. **Não envio nada por você.**

## 8. Limites do teste

- **Um arquivo, um ano, uma empresa** (locação de imóveis, com um trimestre misto de 8%, 12% e 32%). O teste prova que as fórmulas e o motor reproduzem esse arquivo; **não prova** os caminhos que ele não usa (percentuais de 1,6%, 16% e 38,4%, rendimento do exterior, ganhos de capital, JCP, retenção de CSLL, RET).
- **Só 2025.** As linhas da LC 224/2025 (P200 25100 a 25250, P300 e P500 18100 a 18500) não existem no arquivo, e a ECF de 2026 só existirá em 2027. **Elas seguem sem prova** e como leitura provisória (Q99-6).
- **P130, P230 e X280 sem prova.** O arquivo não os traz.
- **As linhas editáveis foram lidas do arquivo**, não calculadas pelo ERP. O teste **não** prova que o ERP chegará aos mesmos R$ 441.504,72 ou R$ 100.497,50; isso depende do mapeamento (Q99-2 e documento 125) e da apuração por atividade do dicionário. O que ele prova é a **cadeia de cálculo da ECF a partir** dessas linhas.
- **Não conferi** o P100, a conferência do plano referencial contra o balanço, nem os blocos C, E, J e K do arquivo.

## 9. Perguntas

| # | Pergunta | Recomendação |
|-----|--------------------------------------------------|---------------------------|
| **Q126-1** | O lançamento contábil da provisão do IRPJ (e da CSLL) usa o **valor da apuração** (soma das linhas já arredondadas, igual ao P300 e ao P500), para a contabilidade e a ECF não divergirem em R$ 0,01? A conferência da Q99-3 continua só aviso. | **Sim.** Um só valor de imposto, o da apuração; a diferença de R$ 0,01 some e a conferência só avisa o que for real |
| **Q126-2** | O perfil fiscal (`Cad_Empresa_Perfil_Fiscal`, com vigência) ganha **`Optante_Refis`** (sim ou não) para guardar o `0010.OPT_REFIS`? Hoje ele não tem campo. Custo: **1 campo**. | **Sim.** É dado do contribuinte que o ERP não deduz, e o P130/P230 e o Y680 dependem dele |
| **Q126-3** | O perfil fiscal ganha **`Criterio_Reconhecimento_Receita`** (`caixa` ou `competencia`, obrigatório quando a forma de tributação é lucro presumido) para o `0010.IND_REC_RECEITA`, e eu **detalho no próximo documento** como a receita por percentual é apurada quando o critério é caixa (hoje a apuração do presumido não distingue)? Custo do campo: **1 campo**. | **Sim ao campo e ao detalhamento.** Sem ele, uma empresa por caixa, como a do arquivo, teria a receita da apuração diferente da da ECF |

**Não decidi nada** nas três. Se você aprovar as três como recomendo, a revisão 25 passa de 929 entidades e 10.097 campos para **929 entidades e 10.099 campos** (930 e 10.109 com a entidade de mapeamento da Q125-1).

## 10. O que este documento fecha e o que deixa aberto

- **Fecha:** a **Q99-7** (arquivo enviado). O teste do núcleo do presumido em 2025 está feito.
- **Deixa aberto:** a prova da LC 224/2025 (depende de ECF de 2026), a prova do P130 e do P230 (depende de um arquivo com `IND_RED_ISEN` = sim), as perguntas Q125-1 a Q125-7 e as três novas deste documento.
- **Custo no dicionário (se tudo aprovado como recomendo):** 0 entidades e 2 campos novos, **todos** dependentes de você ver e aprovar. Nada entra antes do "consolidar".

# Origem: documento 127

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Caixa no lucro presumido, atividade de presunção por item e as respostas às Q126, Q102-7 e Q103-6 — Documento 127

> **Respostas de 27/10/2026 registradas (D-N374, documento 14); nada foi aplicado ao dicionário.** Ele continua na **revisão 24** (925 entidades e 10.033 campos). A revisão 25 passa a prever **929 entidades e 10.099 campos** com o que você já aprovou (inclui `Optante_Refis` e `Criterio_Reconhecimento_Receita`, as Q126-2 e Q126-3). Este documento tem duas partes: o que você respondeu e como li (seção 2) e o **desenho novo** que as respostas pedem (seções 3 a 7): a apuração do presumido por **caixa** (Q126-3), a **atividade de presunção de cada item**, a partir dos exemplos que você mandou (Q102-7), e a **natureza do royalty na origem** (Q103-6). Há **seis perguntas** novas (Q127-1 a Q127-6).

*Atualização (documento 128, 27/10/2026): a Q127-1 foi detalhada e substituída pelas Q128-1 a Q128-5; a Q127-6 foi respondida; as seções 2.2, 4.1, 4.2, 4.3 e 7 e a seção 8 foram corrigidas.*

*Documento pedido por suas respostas às Q126-1 a Q126-3 ("Sim ... Q126-3: sim"), à Q102-7 ("não há uma tabela pronta ... segue alguns exemplos de como seriam estes de-paras", com seis planilhas) e à Q103-6. Estende os documentos 99, 102, 103, 125 e 126. As leituras de norma e de prática contábil são minhas e **não foram conferidas** com o contador.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Q126-1, sim:** o lançamento da provisão do IRPJ e da CSLL usa o valor da apuração (soma das linhas arredondadas, igual ao P300 e ao P500). Só texto de regra.
- **Q126-2, sim, com um ponto novo:** o `Optante_Refis` **muda de período para período** (um trimestre optante, outro não). Como o perfil fiscal tem vigência, o campo vale **por data**, e a regra de qual data decide o trimestre foi **revista no documento 128** (o último dia não serve: o manual diz que a exclusão vale a partir do trimestre seguinte; o trimestre é de Refis se houve Refis em algum dia dele). O que vai no `0010.OPT_REFIS` com o ano partido **é ponto do contador** (Q128-2).
- **Q126-3, sim aos dois:** o campo `Criterio_Reconhecimento_Receita` e o detalhamento da receita por caixa, que está na seção 4. **A apuração por caixa não precisa de entidade nova:** a receita sai das **baixas dos títulos a receber** que já existem, repartida entre as atividades pelos itens da nota.
- **O que o dicionário não tem, e a sua resposta à Q102-7 mostra:** **nada liga o item da nota a uma atividade de presunção** (8%, 16%, 32% e assim por diante). Vale para caixa e para competência. Os seus exemplos mostram o desenho: um **de-para por serviço (NBS) ou por CFOP, que varia com o CNAE da empresa**. Proponho **1 entidade nova** (`Cad_Atividade_Presuncao_Mapa`, 12 campos) e **1 campo no item da nota** (seção 5).
- **Q102-7:** lida como **"não há tabela pronta"**, o que **fecha** a pergunta. O mapa do documento 102 (natureza do câmbio) continua **vazio na carga** e aprende pelo histórico, e as suas planilhas são exemplos de **outro** de-para (NBS para a linha do P200), que uso na seção 5.
- **Q103-6, sim:** a natureza do royalty é preenchida **pelo contador no cadastro de cálculo do royalty** e **fica na origem** (o título herda). O dicionário **não tem** um "cadastro de royalty" além da regra do Motor de Regras, então a **posição do campo** é a pergunta Q127-5.
- **Nos seus exemplos, os cálculos batem** (seção 5.1), e **uma linha pede conferência**: transporte rodoviário de **cargas** com **16%** no IRPJ (seção 5.2).

## 2. Respostas e como li

| Pergunta | Sua resposta | Como li | O que entra |
|------|------|--------------------------------------------|-----------------------------|
| **Q126-1** | "sim" | O lançamento contábil da provisão do IRPJ e da CSLL usa o **valor da apuração** (soma das linhas arredondadas, o mesmo do P300 e do P500). A conferência da Q99-3 continua só aviso. | Texto da regra da apuração e do lançamento |
| **Q126-2** | "Sim, mas o optante para o Refis ele é por período, um período de optante outro não" | `Optante_Refis` (sim ou não) em `Cad_Empresa_Perfil_Fiscal`, **com vigência por data**; minha primeira leitura era o valor vigente no último dia do período, **retirada no documento 128** (o trimestre é de Refis se houve Refis em algum dia dele; Q128-1) | **+1 campo** (`Optante_Refis`) |
| **Q126-3** | "Sim" | **Sim ao campo** `Criterio_Reconhecimento_Receita` (`caixa` ou `competencia`, obrigatório no presumido) **e ao detalhamento** que prometi: seção 4 | **+1 campo** e o desenho da seção 4 (a aprovar) |
| **Q102-7** | "Não há uma tabela pronta, pois pode ter variações dentro da mesma atividade, dependendo do CNAE principal da empresa. Segue alguns exemplos de como seriam estes de-paras" | **Não existe tabela de NBS para natureza** que sirva de carga. O que você mandou é um exemplo de de-para **NBS para linha do P200**, e **não** de NBS para natureza do câmbio. O mapa do documento 102 fica **sem carga**; a variação por CNAE vale para o de-para do P200 (seção 5) | Nenhum campo; fecha a Q102-7 |
| **Q103-6** | "Sim no cadastro dos Royalties para cálculo tem que indicar a natureza que o contador tem que preencher. Deixar na origem" | Sim: **o contador indica a natureza de cada tipo de royalty** (não existe lista minha) e ela é guardada **na origem do cálculo do royalty**, sem digitar de novo no título. "Cadastro dos Royalties para cálculo" lido como **a regra do Motor de Regras** que resolve o `percentual_royalty` (única estrutura de cálculo de royalty que o dicionário tem) | Posição do campo: **Q127-5** |

### 2.1 Contagem da revisão 25 prevista

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| Revisão 24 | 925 | 10.033 |
| Itens já aprovados (documento 123, Q107 e Q99-5) | +4 | +64 |
| **Q126-2 e Q126-3 (esta rodada)** | 0 | +2 |
| **Revisão 25 prevista** | **929** | **10.099** |

### 2.2 O Refis por período

O perfil fiscal (`Cad_Empresa_Perfil_Fiscal`) **já tem vigência**, então o `Optante_Refis` muda no tempo sem estrutura nova. O que ficava em aberto era **qual data decide o trimestre** e o que vai no `0010.OPT_REFIS`. **Detalhado no documento 128:** o último dia do trimestre **não serve** (o manual diz que a exclusão vale a partir do trimestre seguinte e que o Y680 e o Y681 são **mensais**); a proposta é o trimestre ser de Refis se houve Refis em **algum dia** dele (**Q128-1** a **Q128-5**). A Q127-1 fica **substituída** por elas.

## 3. O que o dicionário tem hoje

| Assunto | O que existe | Limite |
|------------------------|-------------------------------------------------|-----------------------------|
| Critério de caixa do **PIS e da Cofins cumulativos** | `Criterio_Escrituracao_Cumulativo` (`caixa`, `competencia_consolidada`, `competencia_detalhada`) em `Cad_Empresa_Perfil_Fiscal`, com vigência | É o `0110.IND_REG_CUM` da EFD-Contribuições; **não** decide o IRPJ nem a CSLL |
| Critério das **variações monetárias** | `Criterio_Variacao_Monetaria` (`caixa`, `competencia`, `caixa_oscilacao_cambial`) no perfil | Só variação cambial (MIT) |
| Caixa do **Simples Nacional** | `Regime_Apuracao` e `Receita_Recebida_*` na apuração do PGDAS-D | Termina com a Resolução CGSN 190 (D-N106) |
| **Recebimento** do título | `Mov_Titulo_Baixa` (`Data_Baixa`, `Valor_Baixado`, `Valor_Pago_Reais`, tipo da baixa) e, no retorno do banco, `Mov_Retorno_Bancario_Item.Data_Ocorrencia` (a data em que o banco registra o pagamento) | Nada diz que a baixa é "receita" de uma atividade |
| Título → nota | `Mov_Titulo.Origem_Tipo` = `nota_fiscal_saida` e `ID_Origem` = a nota; a nota tem itens com NBS e CFOP | O item **não tem atividade de presunção** |
| Receita por atividade | `Mov_Apuracao_Presuncao_Atividade.Receita_Bruta_Atividade` | **Nenhuma regra de onde o número vem** |
| Percentuais | `Cad_Percentual_Presuncao`, por atividade (domínio `atividade_presuncao`) e vigência, com `Percentual_Irpj` e `Percentual_Csll` | Os valores do domínio **não conferi** (seção 7) |

**Conclusão:** o presumido por caixa seria o **quarto** critério de caixa, e **os três primeiros são decisões diferentes** da mesma empresa. A fonte que li (um artigo, não a norma) diz que, se o IRPJ e a CSLL são apurados por caixa, o PIS e a Cofins também têm de ser (seção 4.1).

## 4. A apuração por caixa (Q126-3)

### 4.1 O critério e suas regras

| Regra | Texto proposto | Origem |
|------|----------------------------------------------|---------------------------|
| 1. Onde mora | `Criterio_Reconhecimento_Receita` em `Cad_Empresa_Perfil_Fiscal` (aprovado, Q126-3) | Sua resposta |
| 2. Vale o ano todo | A opção vale **para o ano-calendário inteiro**. O perfil só aceita **mudar com vigência em 1º de janeiro**; em outra data o ERP **avisa** e não bloqueia (o contador decide) | IN RFB 1.700/2017, art. 214, §§ 1º e 2º (o regime presumido vale o ano de atividade e se manifesta com a primeira quota ou a quota única); que a **escolha de caixa ou competência** é anual vem de uma Solução de Consulta citada por portal, **não do texto que li** (documento 128, seção 4) |
| 3. Coerência | Se `caixa`, o `Criterio_Escrituracao_Cumulativo` deve ser `caixa` quando a empresa é cumulativa exclusiva, e a empresa não pode ficar com um tributo por caixa e outro por competência. O ERP **avisa** quando divergem | **IRPJ e CSLL:** art. 224 (a CSLL só pode usar caixa se o IRPJ usar), então o ERP **bloqueia** CSLL em caixa com IRPJ em competência. **PIS e Cofins:** portal, **aviso** |
| 4. Cópia na apuração | A apuração guarda o critério usado, como já guarda o `Regime_Aplicado`: **`Criterio_Reconhecimento_Aplicado`** em `Mov_Apuracao_Irpj_Csll` (**+1 campo**, a aprovar) | Padrão do dicionário |
| 5. ECF | O `0010.IND_REC_RECEITA` sai do critério: `caixa` = 1, `competencia` = 2 | Manual da ECF (leiaute 12) |

### 4.2 De onde vem a receita por caixa

**Competência (como hoje se pensa):** soma dos itens das notas de saída **emitidas no período**, por atividade, menos devoluções, cancelamentos, IPI e descontos incondicionais.

**Caixa (proposta):** soma das **baixas dos títulos a receber** cuja **data de recebimento** cai no período, por atividade. Cada baixa é ligada, pelo caminho que já existe, a uma **nota** e aos seus **itens** (`Mov_Titulo_Baixa` → `Mov_Titulo` → `Mov_Nota_Fiscal_Saida` → itens), e o valor é **repartido entre as atividades dos itens na proporção do valor de cada item**. O mesmo caminho serve ao **demonstrativo de recebimentos** que o contador usa para provar o número (cada recebimento com a sua nota, como o artigo diz que a norma exige).

| Ponto | Proposta |
|----------------------|----------------------------------------------|
| **Data** | A do **recebimento**: `Data_Ocorrencia` do retorno (baixa automática) ou `Data_Baixa` (manual). `Data_Baixa` na baixa automática é a do **processamento** e pode cair no trimestre seguinte (retorno de sexta, processado na segunda); por isso **não** vale nesse caso. O contador confirma se vale a data do pagamento pelo sacado ou a do crédito |
| **Valor** | O **principal** da baixa, em reais. Juros e multa **não** são receita da atividade: o art. 223, § 3º, conta o que o cliente paga, a qualquer título, como recebimento do preço **até o limite do preço**; o contador diz onde entra o excedente (linhas de "demais receitas", Q99-2). A retenção na fonte **conta como recebida** (os arts. 221 e 222, parágrafos únicos, deduzem do devido o imposto retido sobre receita que integrou a base, o que pressupõe a receita pelo valor cheio); leitura minha |
| **Baixa parcial** | Proporcional: cada parcela recebida reparte-se entre as atividades da nota pela mesma proporção |
| **Tipo da baixa** | Contam as baixas que **extinguem o crédito**: **dinheiro**, na data do recebimento, e **aplicação de adiantamento** (`Mov_Credito_Aplicacao`), na `Data_Aplicacao` (resposta da Q127-6, documento 128). O **recebimento do adiantamento** (`Mov_Credito.Data_Credito`) **não** conta. Estorno entra com sinal negativo, na data do estorno. O contador confirma o encontro de contas |
| **Moeda** | Título em moeda: o principal convertido pela taxa **da baixa**; a diferença para o valor contabilizado é variação cambial e segue o `Criterio_Variacao_Monetaria` (já no perfil). Pelo art. 215, §§ 27 e 28, e arts. 152 a 155, a variação entra **na liquidação** (caixa), ou pela **competência** se a empresa optar, para o ano inteiro; no texto do lucro real a opção é só em janeiro e vai na DCTF (se vale no presumido: contador) |
| **Adiantamento de cliente** | **Respondida (Q127-6, 27/10/2026):** o recebimento **não entra** na apuração do IRPJ e da CSLL; entra no **faturamento em que é aplicado**, na data da aplicação, e a atividade vem dos **itens da nota**. Substitui o aviso e a alocação manual que eu propunha. IBS e CBS do adiantamento: documento 128, Q128-6 |
| **Receita que não vem de nota** | Rendimentos, juros, JCP e outros: **não** passam por aqui. Seguem a Q99-2 (contas mapeadas ao P150) |

### 4.3 Mudança de critério

- **Competência para caixa (início do ano):** o recebimento de nota **já tributada por competência** em ano anterior **não pode** entrar de novo. O ERP **exclui** do caixa os recebimentos de títulos de nota emitida **antes** do início do critério caixa, e o contador confirma (risco de pagar duas vezes).
- **Caixa para competência (início do ano):** a receita **auferida e não recebida** em 31/12 passa a ser tributada; o **P&R oficial** (pergunta 036, art. 223-A) diz que isso ocorre **em dezembro do ano-calendário anterior** à mudança; se a mudança for **no meio do ano por obrigação do lucro real**, a receita auferida e não recebida entra no período anterior, com recálculo e pagamento da diferença sem multa e sem juros (documento 128, seção 4). O ERP **propõe o valor** pelos títulos a receber em aberto, **como já faz** na transição do Simples (D-N209), e o contador confirma. **O art. 223-A não está no texto de 2017 que li** (vem do P&R). O art. 223, § 4º, diz que receita computada em período posterior ao devido paga IRPJ e CSLL com juros e multa; por isso a transição **avisa**.

## 5. Atividade de presunção por item (Q102-7 e os seus exemplos)

### 5.1 O que você mandou e o que conferi

| Planilha | O que traz | Conferência |
|----------------------------|------------------------------------|----------------------------|
| Natureza, receita, presunção e base (IRPJ e CSLL) | Revenda R$ 1.000.000 (8% e 12%), consultoria R$ 500.000 (32% e 32%), transporte de cargas R$ 300.000 (16% e 12%) | Bases do IRPJ: 80.000 + 160.000 + 48.000 = **288.000** ✓. Bases da CSLL: 120.000 + 160.000 + 36.000 = **316.000** ✓ |
| Linha conceitual do P200 | Receita a 8%, 16% e 32% e as bases | Soma das bases = **288.000** ✓ |
| IRPJ | 288.000 × 15% = 43.200; adicional (288.000 − 60.000) × 10% = 22.800; **66.000** | ✓ (o limite de R$ 60.000 do trimestre é 3 × R$ 20.000) |
| CSLL | 316.000 × 9% = **28.440** | ✓ |
| **NBS, tipo de receita, linha do P200, percentuais, benefício, status e observação** | **17 linhas de serviços e mercadorias** (consultoria, programas, publicidade, engenharia, advocacia, contabilidade, locação de bens móveis, administração e intermediação de imóveis, transporte de cargas e apoio logístico, revenda, industrialização, construção civil com material, serviço público específico, rendimentos de aplicação e JCP) | O código NBS está **"[confirmar]" em todas**; o status é **Proposto** (14) ou **Revisar** (3: construção civil, rendimentos e JCP) |

**Duas coisas que a planilha de NBS mostra:**

1. A **observação fiscal** de quase toda linha é uma **dúvida que só o contador resolve** ("pode ser intermediação", "separar licenciamento", "com material pode ser 8%"). Por isso o de-para **só sugere**, como o mapa do documento 102, e a escolha final é do contador.
2. A **construção civil com material** é **mista** (8% e 32%): "exige segregação analítica da nota e do contrato". O de-para precisa dizer que **uma linha só não basta**.

### 5.2 Uma linha para conferir

A linha **"Transporte rodoviário de cargas"** traz **16% no IRPJ** e 12% na CSLL, e a mesma planilha de natureza usa 16%. Pelo que li, em fonte secundária (um fórum de contadores, **sem o artigo da lei**), **transporte de cargas** é **8%** no IRPJ e **passageiros** é **16%**; a CSLL é 12% nos dois. Como a linha é "Proposto" e o código NBS é "[confirmar]", trato como **ponto para o contador** (item do documento 38, seção 2.2). **Não mudo o seu exemplo.**

### 5.3 Desenho proposto: `Cad_Atividade_Presuncao_Mapa` (nova, com vigência)

O percentual **não** entra no mapa: o mapa só diz **qual atividade**, e `Cad_Percentual_Presuncao` (que já tem `Percentual_Irpj`, `Percentual_Csll` e vigência) dá os números. A **linha do P200** também sai da atividade. Assim, uma lei que muda um percentual não obriga a refazer o mapa. O desenho segue o do documento 102 (`Cad_Natureza_Operacao_Sugestao`: critérios opcionais, prioridade e vigência).

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|--------------------------------|------------------------------------------|
| **ID_Atividade_Presuncao_Mapa** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa, opcional)* | Vazio vale para todas as empresas. |
| **Prefixo_Cnae_Principal** | *código (7), opcional* | Começo do **CNAE principal da empresa**: é a variação que você citou. Vazio não olha o CNAE. |
| **Prefixo_NBS** | *código (9), opcional* | Começo do NBS do serviço do item. Vazio não olha o NBS. |
| **Prefixo_CFOP** | *código (4), opcional* | Começo do CFOP do item. Distingue **revenda** de **produção própria** (a diferença que a planilha chama de "distinguir industrialização de prestação de serviço"). Vazio não olha o CFOP. |
| **Prioridade** | *inteiro* | Menor número vence; a linha mais específica deve ter o menor. |
| **ID_Atividade_Presuncao** | *referência (Cad_Classe_Sistema, domínio = atividade_presuncao)* | A atividade sugerida. |
| **Exige_Segregacao** | *booleano* | Verdadeiro nos casos mistos (construção civil com material): o item **não é aceito sem divisão** entre atividades. |
| **Observacao_Fiscal** | *texto, opcional* | A observação da sua planilha ("pode ser intermediação"); aparece para quem confirma. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | Padrão da Fase 0, seção 9. Todas as linhas nascem `provisorio` (a coluna "Status" da planilha: Proposto e Revisar). |
| **Vigencia_Inicio** | *data* | Início. |
| **Vigencia_Fim** | *data, opcional* | Fim. |
| **Motivo_Vigencia** | *texto, opcional* | Por que a versão foi criada. |

**No item da nota de saída** (`Mov_Nota_Fiscal_Saida_Item`, que também recebe a NFS-e de aluguel): **`ID_Atividade_Presuncao`** (referência, opcional, **+1 campo**), preenchido com a **sugestão do mapa** e **confirmado ou trocado** pelo usuário ou pelo contador. O valor fica **no item** (cópia na emissão, como o NCM e o NBS). Item sem atividade **aparece como pendência** na apuração do presumido, **sem bloquear a emissão**.

**Ordem das fontes (a mesma da Regra 2 do documento 102):** (a) a **última atividade confirmada** para o mesmo produto ou serviço; (b) a **linha do mapa** mais específica vigente na data da emissão; (c) vazio.

**Carga:** o mapa **sai vazio** (a sua resposta: não há tabela, e varia com o CNAE). As **17 linhas** da sua planilha servem de **linhas de partida**, como `provisorio`, **depois** de o contador informar o código NBS (hoje "[confirmar]"). Não carrego nada sem o código. **Q127-3.**

**Rendimentos de aplicação e JCP** (linhas "Revisar"): **não são atividade**. São as "demais receitas" do P200 (Q99-2), que saem das contas mapeadas ao P150. **Não entram no mapa.**

## 6. A natureza do royalty na origem (Q103-6)

**O que o dicionário tem:** o royalty de licenciamento é **calculado pelo Motor de Regras** (`Cad_Motor_Regra`, `Tipo_Resultado` = `percentual_royalty`, critério `licenciamento_produto`), **estimado** no item do pedido (`Percentual_Royalty_Estimado`) e provisionado; no recebimento da venda nasce uma **obrigação a pagar** ao licenciante, que é o título com `Origem_Tipo` = `royalty_venda`. **Não achei** uma entidade de "cadastro de royalty" nem o vínculo entre o produto e o licenciante; por isso **li** o seu "cadastro dos Royalties para cálculo" como essa regra.

**Proposta (opção A, a mais barata):**

- o `Tipo_Resultado` do Motor de Regras ganha o valor **`id_natureza_operacao_cambial`**: o contador cria, **na mesma regra de licenciamento**, a linha que diz qual natureza vale para aquele tipo de royalty (marca, patente, programa, direito autoral), **resumido ou detalhado** conforme o contrato; **0 campos**, 1 valor de domínio;
- o item do pedido guarda a natureza resolvida (**`ID_Natureza_Operacao_Cambial_Royalty`**, opcional, **+1 campo** em `Mov_Pedido_Venda_Item`), na hora em que guarda o percentual estimado;
- o **título `royalty_venda`** nasce com a natureza **herdada** do item (`Mov_Titulo.ID_Natureza_Operacao_Cambial`, que já existe): o financeiro não digita de novo, e pode trocar só com o motivo.

**Opção B:** campo no cadastro do **licenciante** (participante) ou do **produto**. Fica fora porque o dicionário **não tem** esses dois vínculos desenhados, e a natureza depende do **tipo** de royalty, e não só de quem recebe.

**O royalty do exterior sem venda** (Q103-3, entra como `avulso`) **não** passa pelo Motor de Regras: a natureza continua obrigatória na entrada do título, com a sugestão do mapa do documento 102. A sua resposta vale para o royalty **de venda**; se você queria que valesse também para o avulso, **diga**.

## 7. Limites do que li

- **Li** as seis planilhas inteiras. **Não** conferi os códigos NBS (estão "[confirmar]") nem os valores do domínio `atividade_presuncao` do dicionário: o mapa depende de haver **uma atividade para cada par de percentuais** (IRPJ e CSLL) dos seus exemplos (8 e 12; 32 e 32; 16 e 12, e o 8 e 12 do transporte de cargas se for o caso). **Se faltar atividade no domínio, ela entra junto com o mapa.**
- **Li o texto original da IN RFB 1.700/2017** (DOU de 16/03/2017, enviado por você): arts. 214, 215, 216, 219 a 225 e 152 a 155. **Não** li as alterações posteriores (o **art. 223-A** não está nesse texto; vale o P&R oficial) nem a IN SRF 104/1998. A seção 4 segue como **proposta para o contador** (documento 128, seção 4).
- A conferência do transporte de cargas vem de um **fórum**; não é fonte para decidir.
- **Não desenhei** a apuração por competência (só a descrevi para comparar) nem a locação por unidade imobiliária (`Mov_Locacao_Faturamento`): o item da NFS-e de aluguel cobre o caso da empresa do arquivo de teste, mas **não verifiquei** o faturamento que não passa por nota.
- **Nada foi testado em arquivo:** o arquivo do documento 126 é de caixa, mas as linhas editáveis foram lidas do arquivo; ele **não prova** a apuração por caixa do ERP.

## 8. Perguntas

| # | Pergunta | Recomendação |
|-----|--------------------------------------------------|---------------------------|
| **Q127-1** | **Refis por período:** substituída pelas **Q128-1 a Q128-5** (documento 128): o último dia não serve, o trimestre é de Refis se houve Refis em algum dia dele, e o Y680 e o Y681 são mensais | Ver documento 128 |
| **Q127-2** | **Caixa (seção 4):** aprova as regras 1 a 5 (opção por ano-calendário com aviso, coerência com o PIS e a Cofins, `Criterio_Reconhecimento_Aplicado` em `Mov_Apuracao_Irpj_Csll`, **+1 campo**) e a receita por caixa pelas **baixas** repartidas pelos itens (seção 4.2), com demonstrativo de recebimentos e **sem entidade nova**? | **Sim.** Reaproveita o que existe e deixa o contador provar cada recebimento |
| **Q127-3** | **Mapa da atividade de presunção (seção 5.3):** aprova a entidade `Cad_Atividade_Presuncao_Mapa` (**12 campos**), o `ID_Atividade_Presuncao` no item da nota (**+1 campo**), a ordem das fontes e a carga **vazia**, com as 17 linhas da planilha como linhas de partida **só depois do código NBS**? | **Sim.** O percentual fica em `Cad_Percentual_Presuncao` e o mapa só sugere |
| **Q127-4** | **Mudança de critério (seção 4.3):** o ERP exclui do caixa o recebimento de nota já tributada por competência e propõe o valor da transição pelos títulos em aberto, **com confirmação do contador**? | **Sim** |
| **Q127-5** | **Royalty (seção 6):** a natureza fica no Motor de Regras (valor `id_natureza_operacao_cambial` em `Tipo_Resultado`) e no item do pedido (**+1 campo**), e o título herda? Ou prefere outra posição (licenciante ou produto)? | **Opção A** |
| **Q127-6** | **Adiantamento de cliente em regime de caixa:** **respondida em 27/10/2026** (não entra no IRPJ e na CSLL no recebimento; entra no faturamento em que é aplicado). Ver documento 128, seção 2 | Respondida |

**Não decidi nada** nas seis (a Q127-1 foi substituída e a Q127-6 respondida; ver documento 128). **Para o contador** (entram no documento 38, seção 2.2): o regime de caixa (data de recebimento, tipo de baixa, retenção, juros, mudança de critério), o transporte de cargas a 16%, o Refis (documento 128: ingresso no meio do trimestre, o `0010.OPT_REFIS` no ano da exclusão e os meses do Y680) e o adiantamento de cliente (entrega antes do faturamento).

## 9. Contagem

| Item | Entidades | Campos |
|------------------------------|-----------|--------|
| Revisão 25 prevista (seção 2.1, **já aprovada**) | 929 | 10.099 |
| `Criterio_Reconhecimento_Aplicado` em `Mov_Apuracao_Irpj_Csll` (Q127-2) | 0 | +1 |
| `Cad_Atividade_Presuncao_Mapa` (Q127-3) | +1 | +12 |
| `ID_Atividade_Presuncao` em `Mov_Nota_Fiscal_Saida_Item` (Q127-3) | 0 | +1 |
| `ID_Natureza_Operacao_Cambial_Royalty` em `Mov_Pedido_Venda_Item` e o valor de `Tipo_Resultado` (Q127-5) | 0 | +1 |
| **Com tudo da Q127 aprovado como recomendo** | **930** | **10.114** |
| Mais a entidade de mapeamento do documento 125 (Q125-1, ainda sem resposta) | 931 | 10.124 |

Nada entra no dicionário antes do seu **"consolidar"** e de você ver e aprovar as listas de campos acima.

