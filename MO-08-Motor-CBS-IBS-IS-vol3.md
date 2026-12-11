# MO-08 Motor de Apuração de CBS, IBS e Imposto Seletivo, volume 3: documentos 157, 158, 159, 212

*Mlegate · ERP · 07/12/2026 · versão 2*

*Volume 3 de 4 do **destino MO-08** (motor nº 22). O volume 1 traz o resumo do desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e os limites. Aqui estão, **inteiros e sem alteração**, os documentos 157, 158, 159, 212.*

# Origem: documento 157

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho do B0a: fato gerador, ajuste da operação, acréscimos do art. 27, locação, transição de 2026, documento fiscal e cadastro — Documento 157

*Segundo dos seis desenhos que você liberou com o reenvio da LC 214, da LC 227 e do Decreto 12.955 (Q161-4), na ordem que você escolheu (156, 157, 150, 158, 159 e 160). Cobre o que sobrou do bloco B0a depois do documento 156. **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O B0a tinha cinco partes (documento 115). O documento 156 já fez a base de cálculo, o valor de mercado e o uso e consumo pessoal. Este documento faz o resto: **o fato gerador e a antecipação (B0a-1), o ajuste, a devolução e o cancelamento (B0a-3), a transição de 2026 e a redução de 0,1 ponto (B0a-4), a entrega do arquivo ao adquirente e o cadastro da filial (B0a-5)**, mais os acréscimos do art. 27 (que você pôs no B0a na Q115-2), o valor de mercado da locação de imóvel e dois pontos pendentes (Q137-6 e D-N393). Li os textos legais (LC 214 consolidada com a LC 227, e o Decreto 12.955 com as alterações dos Decretos 13.075 e 13.133) e conferi um a um os nomes no dicionário da revisão 29.

O desenho acrescenta **13 entidades novas** e altera **24 existentes** (18 com campos novos, 6 só com valores, cargas ou texto). Nenhum campo é removido, exceto `Valor_Acrescimos` do estorno do estoque de abertura, que o par multa e juros substitui (Q157-6). Tudo fica na Contabilidade & Fiscal.

| Parte | O que a lei diz | O que o dicionário tinha | O que este documento acrescenta |
|---|---|---|---|
| **Fato gerador e antecipação** (LC, art. 10; Decreto, art. 11) | Momento por hipótese; a LC 227 mudou a execução continuada, a alíquota da antecipação, o excesso e o distrato | Só o imobiliário tinha o momento; a data do fato gerador só existia na NFS-e paulistana | Catálogo `Cad_Regra_Fato_Gerador` (12 linhas), a data do fato gerador gravada no item da nota e `Competencia_Debito` na apuração |
| **Ajuste da operação** (Decreto, arts. 57, 59 e 61; LC, art. 47) | Devolução e cancelamento com efeitos por lado e por modalidade de extinção do débito | Nenhuma entidade de ajuste; só o precedente do estoque de abertura | `Mov_Cbs_Ajuste_Operacao`, `Mov_Cbs_Ajuste_Operacao_Efeito` e a matriz `Cad_Cbs_Ajuste_Efeito_Regra` (21 linhas) |
| **Acréscimos do art. 27** (Decreto, art. 27; LC, art. 29) | Multa de 0,33% ao dia até 20% e juros pela Selic mais 1%; **22 artigos** do Decreto remetem a ele | Os números só em texto de descrição | `Cad_Acrescimo_Legal_Cbs` e `Cad_Acrescimo_Legal_Hipotese` (28 linhas) |
| **Locação de imóvel** (Decreto, art. 364; LC, arts. 255 e 256) | Valor de mercado da locação não onerosa ou abaixo do mercado, por percentual do valor de referência | Nada | Parâmetro `Cad_Valor_Mercado_Locacao_Parametro`, valor de referência do imóvel e três colunas na locação |
| **Transição de 2026 e 2027–2028** (LC, arts. 343 a 348; Decreto, arts. 464, 465, 582 a 585) | Dispensa de recolher em 2026; CBS menos 0,1 ponto em 2027 e 2028 | Alíquotas de teste e a carga do calendário | `Mov_Cbs_Transicao_2026_Periodo`, suprimento de omissão no auto, a redução gravada na apuração |
| **Documento fiscal e cadastro** (Decreto, arts. 104 a 108 e 134) | Entrega imediata do arquivo ao adquirente; comunicação de domicílio, venda e encerramento até o último dia útil do mês seguinte | Nada registra que o arquivo foi entregue nem o ato cadastral | `Mov_Documento_Fiscal_Entrega_Xml` e `Mov_Filial_Evento_Cadastral` |
| **Q137-6 e D-N393** (Decreto, arts. 105, § 4º-A, 115, § 3º e 239) | Obrigação de inscrição e de emissão desde 01/01/2027 para a pessoa física contribuinte e o produtor rural pessoa física | Nada | Quatro linhas de calendário e dois catálogos com vigência |

**Seis achados que mudam o que estava escrito antes.**

1. **A numeração do B0a-4 estava errada.** A LC 214 não tem art. 585. A redução de 0,1 ponto da CBS em 2027 e 2028 está no **art. 347 da LC**, e o **art. 585 do Decreto** a reproduz. Citarei sempre os dois.
2. **A LC 227 mudou duas regras que o documento 153 trata pela regra antiga.** Depois da LC 227 a antecipação **maior** que o valor definitivo deixou de ser crédito do contribuinte e segue as regras do pagamento a maior (LC, art. 10, § 4º, II, c; Decreto, art. 11, § 5º, II, c). E o fornecimento que não ocorre (inclusive o distrato) segue as regras do **cancelamento** (LC, art. 10, § 5º; Decreto, art. 11, § 6º e art. 57). O texto do documento 153 sobre o excesso e sobre a devolução do adiantamento precisa de correção, que a consolidação faz (capítulo 10).
3. **O número de artigos do art. 27 é 22, e não "mais de dez".** O documento 70 listava dez; o Decreto tem **22** remissões ao art. 27 (multa e juros) e outros artigos que falam só em "acréscimos legais". O art. 167 que o documento 70 punha na lista é genérico, e o art. 160, § 2º é só juros da Selic.
4. **"Evento cadastral" não existe na lei.** O Decreto usa "ato cadastral" (art. 105, § 5º) e "evento" só no art. 108, II. Li "evento cadastral da filial" como os atos do art. 108 (domicílio principal, venda ou transferência, encerramento ou paralisação). Confirme na Q157-11.
5. **O Decreto não regulamentou a regra dos cinco dias** (LC, art. 10, § 7º): a antecipação que consta como débito no período do fornecimento, se o intervalo for de até cinco dias. Reservo as colunas sem carga; o ERP não presume.
6. **O Decreto 13.075 criou as datas de 01/01/2027 da pessoa física** (art. 105, § 4º-A e art. 115, § 3º). Não existem na LC. É a base da Q137-6 e da D-N393.

## 2. Regras que segui

Valem as do documento 156 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; condições do Motor em colunas; carga provisória com `Situacao_Dado = provisorio` até o contador validar; o Motor sugere e o usuário confirma com `aprovar`, sem bloquear; extensão 1:1 para o que a minoria usa; nomes em português com sublinhado; prefixo `Valor_` só em número, referência, texto e enumeração). Acrescento:

1. **O ERP só registra o que não se deriva.** A base e a alíquota de um ajuste vêm da apuração original e nunca são digitadas; o prazo da entrega do arquivo e o prazo do cadastro saem de parâmetros; o valor total de uma multa de mora sai de principal, vencimento, pagamento e Selic. Guardo uma data ou um valor derivável só quando um evento posterior pode mudá-lo e o cálculo precisa se reproduzir (a data prevista de entrega, pelo evento 112150) ou quando serve para conferir com a Receita.
2. **Sem linha de parâmetro, aviso.** Sem linha vigente do fato gerador, do acréscimo ou do valor de referência o ERP avisa; nunca presume "emissão", nunca presume um percentual.
3. **Cito sempre "LC, art. X" e "Decreto, art. Y".** A numeração dos dois não coincide.
4. **Onde o Decreto vai além da LC**, a linha de carga leva `Origem_Regra = decreto` e vai ao contador, como no documento 156.
5. **Reaproveito o que o documento 156 e o 153 já desenharam.** O estorno do uso pessoal (documento 156, Q156-5) usa a linha de efeito do ajuste (capítulo 4); o adiantamento devolvido (documento 153) liga ao ajuste pela referência `ID_Credito_Ajuste`, sem duplicar campo.

## 3. Fato gerador e fornecimento com pagamento antecipado (B0a-1)

### 3.1 O que o texto pede

A LC, art. 10, diz que o fato gerador ocorre **no momento do fornecimento**, mesmo na execução continuada ou fracionada. O § 1º dá o momento por tipo de operação (transporte iniciado no País: início do transporte; transporte de carga iniciado no exterior: término; demais serviços: término do fornecimento; bem sem documento fiscal idôneo: a constatação; bem apreendido, abandonado ou de leilão: a aquisição). O § 2º diz que a compra da administração direta, das autarquias e das fundações sujeitas ao art. 473 tem o **pagamento** como fato gerador. O Decreto, art. 11, acrescenta o que a LC não traz: define fornecimento de bem material (entrega ou disponibilização) e de bem imaterial (instituição, transferência, cessão, concessão, licenciamento), diz o que é exigibilidade da parcela (art. 11, § 3º, I e § 4º: a data em que se constitui o direito de receber, e com fatura, a data da fatura) e fixa a **data prevista de entrega** informada no documento como a do fornecimento, salvo prova em contrário, e na falta dela a data de emissão (§§ 8º e 9º).

**O que a LC 227 mudou.**

| Dispositivo (LC, art. 10) | Antes | Depois da LC 227 | Efeito |
|---|---|---|---|
| § 3º | Lista de setores (água, saneamento, gás, telecomunicações, internet, energia) cujo fato gerador era "quando se torna devido o pagamento" | Toda operação de execução continuada ou fracionada: vale a primeira entre a exigibilidade da parcela e o pagamento | O catálogo precisa da regra sem lista de setores |
| § 4º, I, a, 2 | Antecipação: alíquota da data do pagamento de cada parcela | A da data da emissão do documento fiscal do pagamento **ou** a do pagamento, a que vier primeiro | Nova coluna de critério da data da alíquota (3.4) |
| § 4º, II, c | Antecipação maior que o definitivo: a diferença vira crédito | Aplicam-se as regras do pagamento indevido ou a maior (Decreto, art. 38) | Corrige o texto do documento 153 |
| § 5º | Sem fornecimento: o fornecedor apropria crédito das parcelas devolvidas | Aplicam-se as regras do cancelamento (Decreto, art. 57) | Capítulo 4 |
| § 6º (novo) | Não havia | A extinção do débito da antecipação permite ao adquirente apropriar crédito | Ligação do crédito ao débito extinto (pergunta Q157-E3 à equipe) |
| § 7º (novo) | Não havia | O regulamento pode permitir que a antecipação conste como débito no período do fornecimento, se o intervalo for de até 5 dias | O Decreto **não** regulamentou; só reserva de colunas (3.4) |
| Art. 3º, § 3º | Não havia | Locação, arrendamento e cessão temporária de bem entram como fornecimento contínuo | Linha de execução continuada |

### 3.2 Entidade nova: `Cad_Regra_Fato_Gerador`

Catálogo com vigência. Cada linha diz **em que momento** ocorre o fato gerador numa hipótese e **de qual data do registro** o ERP o lê. Não existe hoje; o dicionário só tem o momento do imobiliário (`Cad_Regime_Geral_Imobiliario.Momento_Fato_Gerador`, art. 254 da LC), que **continua onde está** e não é duplicado.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Fato_Gerador` | identificador | |
| `ID_Hipotese_Fato_Gerador` | referência (`Cad_Classe_Sistema`, domínio = `hipotese_fato_gerador`) --- identidade | Domínio novo com 12 valores (Anexo A): bem material, bem imaterial e direito, transporte iniciado no País, transporte de carga iniciado no exterior, demais serviços, bem sem documento idôneo, aquisição em leilão ou licitação, compra de ente público, execução continuada, e as três modalidades de importação de bem material. |
| `Aplica_Ibs`, `Aplica_Cbs` | booleanos | Como na `Cad_Regra_Base_Calculo_Cbs` do documento 156 (Q156-12). O Decreto só regulamenta a CBS; o texto da LC vale para os dois. |
| `Momento_Fato_Gerador` | enumeração {entrega_disponibilizacao, ato_de_cessao, inicio_transporte, termino_transporte, termino_servico, constatacao, aquisicao, pagamento, primeira_entre_exigibilidade_e_pagamento, liberacao_despacho_consumo, liberacao_admissao_temporaria, lancamento_credito_tributario} | O evento. |
| `Fonte_Data` | enumeração {data_previsao_entrega, data_emissao_documento, data_entrega_comprovada, data_inicio_transporte, data_termino_transporte, data_termino_servico, data_ato, data_pagamento, data_emissao_fatura, data_liberacao_aduaneira, data_constatacao, data_aquisicao} | De que data do registro o ERP lê o evento. |
| `Fonte_Data_Subsidiaria` | enumeração (os mesmos valores), opcional | Quando falta a primeira: no bem material, a data de emissão (Decreto, art. 11, § 9º). |
| `Criterio_Exigibilidade` | enumeração {emissao_fatura, medicao_aceita, vencimento_contratual, a_definir}, opcional | Só na execução continuada: o que "constitui o direito de receber" (Decreto, art. 11, § 3º, I e § 4º). Carga `a_definir` até o contador responder (Q157-C4); `a_definir` gera aviso, não presume a fatura. |
| `Origem_Regra` | enumeração {lc, decreto, lc_e_decreto} | Onde o Decreto vai além da LC (fornecimento de bem material e imaterial, exigibilidade, data prevista de entrega) a linha leva `decreto` e vai ao contador. |
| `Fundamento_Legal` | texto | LC e Decreto. |
| `Origem_Valor` | enumeração {texto_expresso, resposta_do_gestor, a_confirmar} | Como em `Cad_Adiantamento_Regra_Tributacao`. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

**Como o Motor escolhe a linha.** Pela natureza do item (bem, serviço, transporte, importação) e pelo modelo do documento. O usuário pode trocar a hipótese, com aviso. **Sem linha vigente para a hipótese, o ERP avisa; não presume "emissão" nem "pagamento".** O fato gerador do imóvel (locação, alienação, administração) fica em `Cad_Regime_Geral_Imobiliario`; a importação de serviço **não** tem linha própria, porque a LC, art. 64, § 5º, I, a e o Decreto, art. 69, I a mandam seguir o momento do fornecimento (bem imaterial, demais serviços, execução continuada), e a linha dessa natureza vale.

### 3.3 A data do fato gerador gravada na nota

Hoje só a NFS-e paulistana grava a data do fato gerador (`Mov_Nfse_Rps.Data_Fato_Gerador`). A alíquota do definitivo (LC, art. 10, § 4º, II, a) e a PTAX (Decreto, art. 13, § 4º, a data é o **dia anterior** ao fato gerador, regra do documento 156) dependem dessa data, e o evento 112150 (data prevista de entrega) a muda depois da emissão. Sem o retrato, o cálculo não se reproduz.

Em `Mov_Nota_Fiscal_Saida_Item` e em `Mov_Nota_Fiscal_Entrada_Item` entram três campos (padrão do `Competencia_Abatimento` e do `Valor_Tributo`: um retrato da época):

| Campo | Tipo | Descrição |
|---|---|---|
| `Data_Fato_Gerador` | data, opcional | A data que o ERP usou. Vazia quando não há linha de regra vigente (e então há aviso). |
| `Criterio_Data_Fato_Gerador` | enumeração (os valores de `Fonte_Data`), opcional | De onde a data veio. Com prova em contrário da data prevista (Decreto, art. 11, § 8º), passa a `data_entrega_comprovada` e o usuário informa a data. |
| `ID_Regra_Fato_Gerador` | referência (`Cad_Regra_Fato_Gerador`), opcional | A versão da regra usada. |

Em `Mov_Apuracao_Tributo_Item` entra **`Competencia_Debito`** (competência, opcional) para IBS e CBS: o período de apuração em que o débito de cada item consta (Decreto, art. 11, § 5º, I, b e II, b; art. 43). Deriva-se de `Data_Fato_Gerador`, mas é gravada pelo mesmo motivo: o evento 112150 mexe na data. A descrição de `Mov_Cbs_Apuracao_Espelho.Periodo` ("os documentos entram por data de emissão", ambiente beta) passa a registrar que o espelho é da Plataforma e que a competência do ERP segue o fato gerador.

### 3.4 Pagamento antecipado: três colunas em `Cad_Adiantamento_Regra_Tributacao`

O documento 153 desenhou a antecipação (D-N435 e D-N436: IBS e CBS no recebimento). O texto da LC e do Decreto confirma o momento, e acrescenta três pontos.

| Coluna nova | Tipo | Descrição |
|---|---|---|
| `Criterio_Data_Aliquota` | enumeração {menor_entre_emissao_documento_e_pagamento, data_pagamento, a_definir}, opcional | A alíquota da antecipação é a vigente na data da emissão do documento fiscal do pagamento ou na do pagamento, **a que vier primeiro** (LC, art. 10, § 4º, I, a, 2; Decreto, art. 11, § 5º, I, a, 2). Carga: `menor_entre_emissao_documento_e_pagamento` nas linhas de CBS e IBS, `texto_expresso`. Vazio nas linhas federais (PIS, Cofins, IRPJ, CSLL), onde não se aplica. O dicionário dizia só "alíquota do local" (Q128-6) e silenciava sobre a data. |
| `Prazo_Maximo_Dias_Ate_Fornecimento` | número, opcional | **Reserva** da regra dos 5 dias (LC, art. 10, § 7º). O Decreto não a regulamentou. Vazio significa que a regra não existe; o ERP não presume. Entra por versão nova da linha quando o regulamento definir. |
| `Periodo_Debito_Antecipacao` | enumeração {periodo_do_pagamento, periodo_do_fornecimento}, opcional | Idem: em que período a antecipação consta como débito, nas hipóteses que o regulamento vier a definir. |

**Duas atualizações de texto e de carga.** (a) Nas duas linhas de CBS e IBS, `Origem_Valor` passa de `resposta_do_gestor` para `texto_expresso` no que toca ao **momento** (o recebimento está no texto: LC, art. 10, § 4º, I; Decreto, art. 11, § 5º, I), e o `Fundamento_Legal` passa a citar também o Decreto, art. 11, § 5º. A `Base_Calculo` continua `resposta_do_gestor` até o contador validar (Q153-C1). (b) A cadeia da competência do documento 153 (data prevista, depois data de saída, depois emissão) vem da cartilha do CG-IBS. O Decreto diz data prevista e, na falta dela, **data de emissão**; "data de saída" não está no texto. Mantenho a cadeia como está e pergunto ao contador (Q157-C2).

**O excesso da antecipação deixou de ser crédito.** O texto de `Mov_Credito_Aplicacao_Tributo` diz que o excesso "é crédito do contribuinte, derivado". Depois da LC 227 (LC, art. 10, § 4º, II, c) aplicam-se as regras do pagamento indevido ou a maior: o Decreto, art. 38, só admite a restituição se a operação **não** gerou crédito ao adquirente e o fornecedor prova ter assumido o encargo. Em `Mov_Credito_Aplicacao_Tributo` entram:

| Campo | Tipo | Descrição |
|---|---|---|
| `Adquirente_Tomou_Credito` | booleano, opcional | A condição do art. 38, I. Sem a marca, o ERP avisa; não bloqueia. |
| `ID_Perdcomp` | referência (`Mov_Perdcomp`), opcional | O pedido de restituição do excesso (`Mov_Perdcomp.Tipo_Documento` já tem `pedido_restituicao`). |

### 3.5 Execução continuada: a data da exigibilidade

Na execução continuada o fato gerador é a primeira data entre a exigibilidade da parcela e o pagamento (LC, art. 10, § 3º). O contrato periódico sem título (`Mov_Gestao_Contrato_Apuracao` com `ID_Titulo` vazio) não tem a data em que o direito de receber se constitui. Em `Mov_Gestao_Contrato_Apuracao` entra **`Data_Exigibilidade`** (data, opcional): a data que o critério da regra (`Criterio_Exigibilidade`: fatura, medição aceita, vencimento contratual) indica. O fato gerador (a menor entre essa data e a primeira baixa, `Mov_Titulo_Baixa.Data_Baixa`) **se deriva**; o retrato fica no item da nota (3.3).

### 3.6 O que não crio, e dois acertos pequenos

- **`Mov_Fornecimento_Antecipacao` não se cria.** O nome vem da fila do documento 94, mas a antecipação já tem entidades: `Cad_Adiantamento_Regra_Tributacao`, `Mov_Credito` (tipo adiantamento), `Mov_Credito_Aplicacao_Tributo` (o abatimento no fornecimento) e `Mov_Credito_Ajuste_Documento` (o adiantamento devolvido). O que faltava são as colunas acima e o ajuste do capítulo 4.
- **Imóvel não oneroso.** O Decreto, art. 363, § 3º, diz que na locação não onerosa o fato gerador é o fornecimento e na administração não onerosa é o término. Em `Cad_Regime_Geral_Imobiliario` entra a coluna **`Momento_Fato_Gerador_Nao_Oneroso`** (enumeração {fornecimento, termino_administracao}, opcional): vazia onde não há regra.
- **Importação de bem material.** A LC, arts. 65 e 67, e o Decreto, arts. 75 e 78, dão três momentos conforme o despacho (liberação para consumo, liberação na admissão temporária, lançamento do crédito tributário). Entram como três linhas do catálogo (Anexo A); o B1 detalha o resto.
- **Nota de saída sem os campos do pagamento antecipado.** Notas de entrada, CT-e, NFCom, NFAg, NFGás e NF3e têm `Tipo_Pagamento_Antecipado` e `Chave_Dfe_Pagamento_Antecipado`; **não achei** na nota de saída. A nota de fornecimento tem de citar a nota da antecipação (NT 2025.002). Depende da NT; peço à equipe conferir (Q157-E2) antes de propor campo.


## 4. Ajuste, devolução e cancelamento da operação (B0a-3)

### 4.1 O que o texto pede

O Decreto, art. 57, trata a **devolução** (desfazimento depois do fornecimento) e o **cancelamento** (antes). A base e a alíquota são as da operação original (Decreto, art. 13, § 6º e art. 18; LC, art. 12, § 7º e art. 17). Quem emite o documento: na devolução, o adquirente se for emitente de documento fiscal, senão o fornecedor; no cancelamento, o fornecedor (art. 57, § 6º). Vedado cancelar operação já **atestada** pelo destinatário (§ 7º). Os efeitos dependem de a operação ter gerado crédito ao adquirente.

**Operação que gerou crédito (art. 57, § 2º).** Sai um documento fiscal no valor devolvido ou cancelado.

- **Adquirente**, nesta ordem: estorna o crédito a apropriar; estorna o crédito apropriado e não utilizado; gera débito do mesmo valor se o crédito já foi apropriado e utilizado.
- **Fornecedor**: estorna a parte do débito ainda não extinta. Na parte já extinta, depende da **modalidade de extinção do art. 26**: pelo split payment (III) recebe transferência em dinheiro; por compensação (I) tem o crédito restabelecido, com a data e as características originais (§ 5º); por pagamento do contribuinte (II) ou do responsável (V) apropria crédito; por recolhimento pelo adquirente (IV) segue o art. 487 (transferência em dinheiro). Se o adquirente já usou o crédito, o fornecedor recebe de volta à medida que o débito for extinto (§ 2º, II, c).

**Operação que não gerou crédito (art. 57, § 3º).** Só o lado do fornecedor, com as mesmas saídas, e condicionado ao art. 38, II (o fornecedor prova ter assumido o encargo ou estar autorizado por terceiro), que pode ser verificado depois (§ 8º, I). Se o adquirente emite documento fiscal, a emissão da devolução supre a autorização (§ 9º). O adquirente do regime regular não tem débito pelo destaque da devolução (§ 8º, II). A Receita transfere o dinheiro em até três dias úteis (§ 4º) e o contribuinte guarda a prova (§ 10).

**Erro na emissão do documento (Decreto, arts. 59 e 61).** O fornecedor emite documento com o valor a reduzir e os efeitos são os mesmos, em outras palavras: no art. 59 o fornecedor restabelece o crédito se a extinção foi por compensação e apropria crédito nas demais modalidades, **sem transferência em dinheiro**. Condiciona-se ao **aceite do adquirente por documento fiscal** (art. 59, § 1º; art. 61, § 2º). Esses dois artigos não têm correspondente na LC (só o gancho do art. 47, § 12). **O texto não trata de desconto posterior ou abatimento sem erro e sem devolução**: o Decreto, art. 13, § 3º, só exclui da base o desconto que consta do documento e não depende de evento posterior. Fica fora do desenho e vai ao contador (Q157-C1).

**O que a LC 227 mudou.** No art. 47 da LC: nova redação do § 8º (devolução e cancelamento com adquirente fora do regime regular: o fornecedor apropria crédito ou estorna débito); **§ 12 novo** (no regime regular, o regulamento disciplina o débito ou estorno do adquirente e o crédito ou estorno do fornecedor); **§ 13 novo** (débito extinto por split: o regulamento pode prever a transferência ao fornecedor em até três dias úteis, e o valor transferido **não** é crédito do fornecedor). O art. 57 do Decreto é a regulamentação disso. No art. 10 da LC, o § 5º (distrato do pagamento antecipado segue o cancelamento) é novo (3.1).

### 4.2 O que o dicionário já tem e o que falta

O dicionário tem `Mov_Devolucao_Compra` e `Mov_Devolucao_Venda` (nota original, data, motivo, documento de devolução), `Mov_Estoque_Abertura_Cbs_Estorno` (o precedente da divisão em três ramos, só para o estoque de abertura), `Mov_Credito_Ajuste_Documento` (o ajuste pendente do adiantamento devolvido, documento 153), `Mov_Apuracao_Tributo_Item_Complemento` (tipos `devolucao_tributo`, `estorno_credito`, `valor_ajuste_ibs_cbs`) e `Mov_Credito_Fiscal` (com `Modalidade_Extincao_Debito` de três valores: `split_payment`, `rad`, `pcont`).

Faltam: (1) uma entidade do **ajuste da operação** e do **efeito por lado**; (2) em `Mov_Credito_Fiscal`, a origem "restabelecimento" e "ajuste da operação" e o status "estornado"; (3) duas das cinco modalidades do art. 26, **compensação (I)** e **pagamento pelo responsável (V)**, que o art. 57 trata de forma diferente; (4) o papel de quem emite, o aceite do adquirente (arts. 59 e 61), a condição do art. 38, II e a prova guardada (§ 10); (5) o ajuste da apuração positivo e negativo (art. 44, § 1º): o `Valor_Ajuste_Apuracao` do estoque de abertura aponta para nada.

### 4.3 Entidade nova: `Mov_Cbs_Ajuste_Operacao`

O cabeçalho do ajuste (uma devolução, um cancelamento ou uma correção de erro). Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Cbs_Ajuste_Operacao` | identificador | |
| `ID_Empresa` | referência (`Cad_Empresa`) | |
| `Papel_Empresa` | enumeração {adquirente, fornecedor} | O lado em que a empresa está nesta operação. |
| `ID_Tipo_Ajuste` | referência (`Cad_Classe_Sistema`, domínio = `tipo_ajuste_operacao_cbs`) | Domínio novo, aberto: `devolucao`, `cancelamento`, `correcao_erro`, `ajuste_acrescimo`. O valor para desconto posterior **não entra** até o contador responder (Q157-C1). |
| `ID_Documento_Fiscal_Original` | referência (`Mov_Documento_Fiscal`) | A operação que se desfaz ou corrige. A base e a alíquota vêm dela, nunca são digitadas. |
| `ID_Documento_Fiscal_Ajuste` | referência (`Mov_Documento_Fiscal`), opcional | O documento do ajuste; vazio até ser emitido. |
| `Papel_Emitente_Documento` | enumeração {adquirente, fornecedor, plataforma_digital} | Quem emite (art. 57, § 6º; na plataforma digital, ela emite: art. 59, § 2º). |
| `Data_Ajuste` | data | |
| `Aceite_Adquirente` | enumeração {nao_exigido, pendente, aceito} | O aceite por documento fiscal dos arts. 59 e 61. |
| `ID_Documento_Fiscal_Aceite` | referência (`Mov_Documento_Fiscal`), opcional | O documento do aceite. |
| `Condicao_Art_38` | enumeração {nao_aplicavel, pendente_verificacao, suprida_pelo_documento_do_adquirente, comprovada} | A condição do art. 38, II, nas operações que não geraram crédito (art. 57, §§ 8º e 9º). |
| `Operacao_Atestada_Destinatario` | booleano, opcional | O art. 57, § 7º veda cancelar operação atestada. O ERP **avisa**; não bloqueia. Qual evento conta como "atestar" vai ao contador (Q157-C6). |
| `ID_Dfe_Evento` | referência (`Mov_Dfe_Evento`), opcional | O evento fiscal do ajuste (112140 no cancelamento de antecipação). |
| `ID_Motivo` | referência (`Cad_Classe_Sistema`, domínio = `motivo_devolucao`), opcional | O motivo. |
| `ID_Documento_Prova` | referência (`Cad_Documento`), opcional | A prova guardada (art. 57, § 10). |
| `ID_Credito_Ajuste` | referência (`Mov_Credito_Ajuste_Documento`), opcional | Liga o adiantamento devolvido do documento 153, sem duplicar campo. |
| `Situacao` | enumeração {calculado, lancado, cancelado} | O mesmo padrão do estorno do estoque de abertura. |

Aviso (não bloqueio): quando o tipo do ajuste não bate com a data do fornecimento (devolução antes do fornecimento ou cancelamento depois), e quando há confirmação da operação pelo destinatário antes do cancelamento.

### 4.4 Entidade nova: `Mov_Cbs_Ajuste_Operacao_Efeito`

Uma linha por efeito do ajuste, por lado. Sem vigência. **Serve também ao estorno do uso e consumo pessoal** do documento 156 (Q156-5): exatamente um entre `ID_Cbs_Ajuste_Operacao` e `ID_Uso_Consumo_Pessoal_Item` fica preenchido (o mesmo padrão "exatamente um entre estes" de `Mov_Empreendimento_Deducao`).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Cbs_Ajuste_Operacao_Efeito` | identificador | |
| `ID_Cbs_Ajuste_Operacao` | referência (`Mov_Cbs_Ajuste_Operacao`), opcional | |
| `ID_Uso_Consumo_Pessoal_Item` | referência (`Mov_Uso_Consumo_Pessoal_Item`, documento 156), opcional | O estorno do art. 64, §§ 1º e 2º do Decreto. |
| `ID_Apuracao_Origem` | referência (`Mov_Apuracao_Tributo_Item`) | O item de CBS original. |
| `Lado` | enumeração {adquirente, fornecedor} | |
| `Efeito` | enumeração {estorno_credito_a_apropriar, estorno_credito_apropriado_nao_utilizado, debito_por_credito_utilizado, estorno_debito_nao_extinto, transferencia_em_dinheiro, restabelecimento_credito, apropriacao_credito} | O resultado da matriz (4.5). |
| `Modalidade_Extincao_Debito` | enumeração {split_payment, rad, pcont, compensacao, responsavel}, opcional | Como o débito do fornecedor foi extinto, nas linhas do fornecedor (art. 26: I compensação, II pagamento do contribuinte, III split, IV recolhimento pelo adquirente, V pagamento pelo responsável). |
| `Valor_Efeito` | número | |
| `Competencia_Apuracao` | competência | O período em que o efeito entra como ajuste positivo ou negativo (Decreto, art. 44, § 1º). |
| `ID_Credito_Fiscal` | referência (`Mov_Credito_Fiscal`), opcional | O crédito tocado ou criado. |
| `ID_Titulo` | referência (`Mov_Titulo`), opcional | A transferência em dinheiro, quando houver. |
| `Valor_Multa_Mora`, `Valor_Juros_Mora` | números, opcionais | Só no `debito_por_credito_utilizado`, se o contador confirmar os acréscimos do art. 44, § 2º (Q157-C8). |
| `ID_Acrescimo_Legal` | referência (`Cad_Acrescimo_Legal_Cbs`), opcional | A versão do parâmetro usada. |
| `ID_Cbs_Ajuste_Efeito_Regra` | referência (`Cad_Cbs_Ajuste_Efeito_Regra`), opcional | A linha da matriz que deu o efeito. |
| `ID_Espelho_Conta` | referência (`Mov_Cbs_Apuracao_Espelho_Conta`), opcional | Conferência com a Plataforma. |

A soma dos ramos do adquirente tem de fechar com o valor do documento de ajuste; se não fechar, **aviso**. O que se deriva **não** se grava: o efeito de cada parcela (sai da matriz), o prazo de três dias úteis, o valor do fornecedor (vem do documento) e a base e a alíquota.

### 4.5 Entidade nova: `Cad_Cbs_Ajuste_Efeito_Regra`

A matriz do Decreto, art. 57, §§ 2º e 3º, e arts. 59 e 61, como parâmetro com vigência: o Motor lê a matriz e o ERP não esconde a regra no código (a LC 227, art. 47, § 12, diz que o regulamento "poderá" variar). Carga de **21 linhas** provisórias no Anexo B. **Vale a linha mais específica:** a linha com `ID_Tipo_Ajuste` preenchido vence a de tipo vazio (a correção de erro, que só tem as linhas do fornecedor, usa as do adquirente da regra geral).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Cbs_Ajuste_Efeito_Regra` | identificador | |
| `ID_Tipo_Ajuste` | referência (`Cad_Classe_Sistema`, domínio = `tipo_ajuste_operacao_cbs`), opcional | Vazio vale para qualquer tipo (devolução e cancelamento têm a mesma matriz). |
| `Lado` | enumeração {adquirente, fornecedor} --- identidade | |
| `Operacao_Gerou_Credito` | booleano --- identidade | O art. 57, § 2º (gerou) ou § 3º (não gerou). |
| `Parcela` | enumeração {credito_a_apropriar, credito_apropriado_nao_utilizado, credito_utilizado, debito_nao_extinto, debito_extinto} --- identidade | A parcela sobre a qual o efeito incide. |
| `Modalidade_Extincao_Debito` | enumeração {split_payment, rad, pcont, compensacao, responsavel}, opcional --- identidade | Vazio vale para qualquer modalidade. |
| `Efeito` | enumeração (os valores de `Mov_Cbs_Ajuste_Operacao_Efeito.Efeito`) | |
| `Ordem` | número | Nas parcelas do adquirente, a ordem do art. 57, § 2º, I. |
| `Fundamento_Legal` | texto | Decreto e LC. |
| `Origem_Regra` | enumeração {lc, decreto, lc_e_decreto} | Os arts. 59 e 61 são só do Decreto. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

### 4.6 Mudanças em entidades existentes

| Entidade | Mudança |
|---|---|
| `Mov_Credito_Fiscal` | `Origem` ganha `ajuste_operacao` (crédito que o fornecedor apropria) e `restabelecimento` (crédito de volta com a data original); `Status` ganha `estornado`; `Modalidade_Extincao_Debito` ganha `compensacao` e `responsavel`; campo novo **`ID_Cbs_Ajuste_Operacao_Efeito`** (referência, opcional). No restabelecimento, `Data_Apropriacao` é a da original, para preservar o prazo de cinco anos (art. 54). |
| `Mov_Devolucao_Compra` e `Mov_Devolucao_Venda` | Campo novo **`ID_Cbs_Ajuste_Operacao`** (referência, opcional): a devolução física liga ao ajuste fiscal. O documento de devolução pode vir do cliente (nota de entrada) ou ser emitido por nós; quem emite está em `Papel_Emitente_Documento`. |
| `Mov_Estoque_Abertura_Cbs_Estorno` | Campo novo **`ID_Cbs_Ajuste_Operacao_Efeito`** (referência, opcional): o `Valor_Ajuste_Apuracao` passa a apontar para a linha do efeito. O `Valor_Acrescimos` é substituído pelo par multa e juros do capítulo 5. |
| `Mov_Credito_Ajuste_Documento` | Só texto: o cancelamento do adiantamento segue o art. 57 (Decreto, art. 11, § 6º), e o ajuste liga a este registro por `ID_Credito_Ajuste`. |

O **estorno do uso e consumo pessoal** (documento 156) usa a mesma linha de efeito, que guarda a divisão entre crédito não utilizado e utilizado. O art. 64 do Decreto só manda estornar e não detalha os ramos; a divisão em três ramos para o uso pessoal e para o perecimento (art. 48) vai ao contador (Q157-C8), e a carga é provisória.

Domínios novos em `Cad_Classe_Sistema`: `tipo_ajuste_operacao_cbs` (4 valores) e `hipotese_fato_gerador` (12 valores, capítulo 3).


## 5. Acréscimos legais do art. 27

### 5.1 O que o texto pede

O pagamento depois do vencimento (o último dia útil do mês seguinte, art. 45 do Decreto) leva, pelo Decreto, art. 27, § 2º a § 5º (LC, art. 29, §§ 2º a 5º): **(I) multa de mora de 0,33% por dia de atraso**, do dia seguinte ao vencimento até o pagamento (§ 3º), **limitada a 20%** (§ 4º); **(II) juros pela Selic**, do primeiro dia do mês seguinte ao vencimento até o mês anterior ao do pagamento, **mais 1% no mês do pagamento** (§ 2º, II). Os juros incidem também sobre as multas punitivas não pagas (§ 5º, acrescentado pela LC 227). As multas punitivas são calculadas depois dos juros (Decreto, art. 572; LC, art. 341-B) e, até a notificação do lançamento de ofício, a multa de mora **não** se soma quando o tributo já serviu de base à multa punitiva (Decreto, art. 574, parágrafo único). O § 1º (excesso de pagamento devolvido em três dias úteis) e o § 6º (atraso do banco) são prazo, não acréscimo.

A LC 227 **não mexeu** nos §§ 2º a 4º do art. 29 da LC (0,33%, 20%, Selic mais 1%); mexeu no § 1º e acrescentou o § 5º.

**Quem usa.** O Decreto tem **22 artigos** que remetem ao art. 27 (multa e juros), em faixas diferentes, de regimes que não são de comércio exterior (estorno de crédito, plataforma digital, responsável, Zona Franca, áreas de livre comércio, Repetro, Reporto, Reidi, ZPE e outros); outros falam só em "acréscimos legais"; o art. 160, § 2º (admissão temporária) diz só juros da Selic; o art. 446, parágrafo único, **afasta** juros e penalidade (tributo pago conforme resposta de consulta). O Anexo C lista as **28 hipóteses** com a faixa e o termo inicial de cada uma.

### 5.2 O que o dicionário já tem

Nenhum parâmetro do art. 27. Os valores 0,33%, 20% e "Selic mais 1%" aparecem **só em texto de descrição** de `Mov_Estoque_Abertura_Cbs_Estorno.Valor_Acrescimos`. Há parâmetros parecidos, de outra base legal: `Cad_Regra_Ressarcimento_Cbs.Percentual_Juros_Mes_Pagamento` (Decreto, art. 39, § 15: a correção do que o **Fisco** deve) e `Mov_Cbs_Pedido_Ressarcimento.Valor_Correcao_Selic`. As séries mensais já existem (`Cad_Serie_Cotacao`, tipo `indice_financeiro`, `Mov_Serie_Cotacao_Valor`); a Selic é mais uma série. A multa e os juros efetivamente cobrados já são gravados onde a Receita os devolve (`Mov_Cbs_Apuracao_Espelho_Conta`: `Valor_Multa`, `Valor_Juros`, `Valor_Principal`, `Valor_Total` da composição do DARF).

### 5.3 Entidade nova: `Cad_Acrescimo_Legal_Cbs`

Parâmetro com vigência (identidade e versão), uma linha vigente por vez.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Acrescimo_Legal` | identificador | |
| `Percentual_Multa_Mora_Dia` | número | 0,33 (Decreto, art. 27, § 3º). |
| `Percentual_Multa_Mora_Limite` | número | 20 (§ 4º). |
| `ID_Serie_Cotacao_Juros` | referência (`Cad_Serie_Cotacao`) | A série da Selic (acumulada no mês). A fonte e o arredondamento vão ao contador e à equipe (Q157-C7 e Q157-E4). |
| `Meses_Defasagem_Inicio_Juros` | número | 1: os juros contam do primeiro dia do mês seguinte ao vencimento (§ 2º, II). |
| `Percentual_Juros_Mes_Pagamento` | número | 1 (§ 2º, II, parte final). |
| `Juros_Incidem_Sobre_Multa_Punitiva` | booleano | Verdadeiro desde a LC 227 (§ 5º). |
| `Multa_Punitiva_Apos_Juros` | booleano | Verdadeiro: a multa punitiva se calcula depois dos juros (Decreto, art. 572). |
| `Multa_Mora_Afastada_Com_Multa_Punitiva` | booleano | Verdadeiro até a notificação do lançamento de ofício (art. 574, parágrafo único). |
| `Fundamento_Legal` | texto | Decreto, art. 27, §§ 2º a 5º; LC, art. 29, §§ 2º a 5º. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | A vigência inicial provisória é 01/01/2027 (início da cobrança); o contador confirma (Q157-C7). |

**Sem valor padrão escondido:** sem linha vigente, o ERP avisa; não presume 0,33%.

### 5.4 Entidade nova: `Cad_Acrescimo_Legal_Hipotese`

Parâmetro com vigência. Cada módulo (B1, B3, B5, importação) consulta a hipótese em vez de repetir o percentual: é a "condição do Motor como coluna". Carga de **28 linhas** provisórias no Anexo C.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Acrescimo_Legal_Hipotese` | identificador | |
| `ID_Hipotese_Acrescimo` | referência (`Cad_Classe_Sistema`, domínio = `hipotese_acrescimo_cbs`) --- identidade | Domínio novo, aberto, com 28 valores. |
| `Faixa_Acrescimo` | enumeração {multa_e_juros_art_27, somente_juros_selic, acrescimos_genericos, afasta_acrescimos} | O que o artigo manda: M+J do art. 27, só a Selic, "acréscimos legais" sem remeter ao art. 27, ou afasta. |
| `Aplica_Multa`, `Aplica_Juros`, `Aplica_Limite_Multa` | booleanos, opcionais | Derivam da faixa, mas são colunas porque o Motor lê cada uma. Vazios nas linhas de faixa `acrescimos_genericos`, onde o texto diz só "acréscimos legais": o ERP avisa "faixa não definida" até o contador responder (Q157-C7), e não presume multa nem juros. |
| `Termo_Inicial` | enumeração {vencimento_do_debito, fato_gerador, data_operacao, emissao_documento_fiscal, liberacao_declaracao_admissao_ou_registro_exportacao, apropriacao_indevida_ou_exigibilidade, nao_definido_no_texto, nao_se_aplica} | De quando contam os acréscimos. Onde o texto não diz, `nao_definido_no_texto`, com aviso, e o contador responde (Q157-C7). |
| `Fundamento_Legal` | texto | O artigo do Decreto e o da LC. |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

### 5.5 Onde o resultado entra

Nas movimentações que calculam acréscimo entra o par **`Valor_Multa_Mora`** e **`Valor_Juros_Mora`** (números, opcionais) e **`ID_Acrescimo_Legal`** (a versão usada, como `ID_Presuncao_Acrescimo` faz no IRPJ). O valor é calculado (deriva de principal, vencimento, pagamento e Selic) e fica gravado **só para conferir com a Receita**. Neste documento o par entra em `Mov_Estoque_Abertura_Cbs_Estorno` (substitui `Valor_Acrescimos`, que não separa os juros sobre multa punitiva) e em `Mov_Cbs_Ajuste_Operacao_Efeito` (capítulo 4). Os documentos do B1, do B3 e do B5 acrescentam o par onde os seus artigos calcularem.

**Parâmetros parecidos que não misturo:** a proporção de 0,033% por dia da admissão temporária (Decreto, art. 160, § 1º), a multa de 3% ao mês do split (art. 579, II), a correção do ressarcimento pelo Fisco (art. 39, §§ 15 e 17) e a UPF de R$ 200 (art. 573; LC, art. 341-C). A UPF e as multas dos arts. 341-A a 341-H da LC têm decisão própria na Q157-13.

## 6. Valor de mercado da locação de imóvel

### 6.1 O que o texto pede

O Decreto, art. 364, §§ 7º a 10, trata a base nas operações não onerosas ou abaixo do mercado. Para locação, cessão onerosa e arrendamento, sucessivamente: (a) a operação mais recente do próprio fornecedor com partes não relacionadas, em imóvel de características e localização semelhantes; (b) o valor calculado sobre o **valor de referência do Sinter** por "percentual determinado pela autoridade fiscal", com limites mínimo e máximo fixados em ato conjunto da RFB e do CGIBS (§ 8º, II, b). O percentual é revisado periodicamente e pode variar por tipo de imóvel, região e outros critérios (§ 9º). Sem apuração possível, vale o valor do art. 375, § 2º (§ 10). Para os direitos reais, a alínea b do inciso III do § 8º usa parâmetros do ato conjunto "para cada tipo de direito real". O fato gerador na locação não onerosa é o fornecimento (art. 363, § 3º, I), e não o pagamento.

**Só o Decreto regulamenta.** Os arts. 255 e 256 da LC (base da locação e valor de referência) **não foram alterados** pela LC 227 e não têm os §§ 7º a 10. O Decreto também exclui da base o **foro anual e a taxa de ocupação** (art. 364, § 3º, III), que a LC, art. 255, § 2º, não cita, desde que haja "prova inequívoca do pagamento" (§ 4º); benfeitorias e outras contraprestações do locatário **não** se deduzem (§ 2º). Na locação entre partes relacionadas, os limites da pessoa física contam pelo **valor de mercado** (art. 382, § 8º), e a fração ideal conta como imóvel distinto (§ 9º).

### 6.2 O que o dicionário já tem e o que falta

Tem `Cad_Imovel`, `Mov_Locacao_Faturamento` (aluguel, exclusão de IPTU, condomínio e emolumentos, redutor social), `Mov_Locacao_Limite_Pf` e `Cad_Locacao_Obrigacao_Emissao`. **Não tem** valor de referência do imóvel, parâmetro de percentual, nem o foro e a taxa de ocupação. As três entidades de valor de mercado do B0a-2 estão no documento 156; **conferi lá** para não duplicar.

### 6.3 Entidade nova: `Cad_Valor_Mercado_Locacao_Parametro`

Parâmetro com vigência. **Carga vazia** até o ato conjunto sair; sem linha, o ERP avisa e não presume percentual. Mantenho o nome do documento 94 e cubro também os direitos reais pela coluna `Tipo_Operacao`.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Valor_Mercado_Locacao_Parametro` | identificador | |
| `Tipo_Operacao` | enumeração {locacao_cessao_arrendamento, direito_real} --- identidade | A servidão, a cessão de espaço, a permissão de uso e o direito de passagem seguem a locação (Decreto, art. 360, § 2º). |
| `ID_Tipo_Imovel` | referência (`Cad_Classe_Sistema`, domínio existente), opcional --- identidade | O percentual pode variar por tipo (§ 9º). |
| `Uso_Imovel` | enumeração (a do `Cad_Imovel`), opcional --- identidade | |
| `ID_Estado`, `ID_Municipio` | referências (`Cad_Estado`, `Cad_Municipio`), opcionais --- identidade | A região. |
| `Tipo_Direito_Real` | texto, opcional | Só em `direito_real` (o ato conjunto fixa por tipo). |
| `Percentual_Valor_Referencia` | número | |
| `Periodicidade_Percentual` | enumeração {mensal, anual, a_definir} | O texto não diz se o percentual é mensal ou anual. Sem padrão escondido: `a_definir` até o contador responder (Q157-C9). |
| `Percentual_Minimo`, `Percentual_Maximo` | números, opcionais | Os limites do ato conjunto. |
| `Ato_Conjunto` | texto | Número e data do ato. |
| `Fundamento_Legal` | texto | |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

### 6.4 Entidade nova: `Mov_Imovel_Valor_Referencia`

O valor de referência do Sinter é dado publicado, que o ERP **não deriva**; a atualização pelo IPCA (art. 366, § 3º, III) o ERP também não recalcula: guarda o que o Sinter mostra. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Imovel_Valor_Referencia` | identificador | |
| `ID_Imovel` | referência (`Cad_Imovel`) | |
| `Data_Referencia` | data | |
| `Valor_Referencia` | número | |
| `Origem` | enumeração {sinter, impugnacao_deferida} | A impugnação do art. 367 só como origem do valor corrigido. |
| `Situacao_Dado` | enumeração {provisorio, validado} | |

### 6.5 Mudanças em entidades existentes

| Entidade | Mudança |
|---|---|
| `Cad_Regra_Valor_Mercado` (documento 156) | **Duas linhas novas** na carga do Anexo E do documento 156, que passa de 8 para 10: método 9 `percentual_valor_referencia_imovel` (Decreto, art. 364, § 8º, II, b; § 9º) e método 10 `estimativa_valor_imovel` (art. 364, § 10; art. 375, § 2º). O critério (a) já é o método 1 ou 2. |
| `Mov_Valor_Mercado_Apuracao` (documento 156) | Duas colunas novas: **`ID_Valor_Mercado_Locacao_Parametro`** (referência, opcional) e **`ID_Imovel_Valor_Referencia`** (referência, opcional): o percentual e o valor de referência usados. "Características e localização semelhantes" não tem critério numérico: registro manual, com aviso. |
| `Mov_Locacao_Faturamento` | Quatro colunas: **`Valor_Foro_Taxa_Ocupacao`** (número, opcional); **`Comprovacao_Pagamento_Despesas`** (booleano, opcional; aviso se faltar, art. 364, § 4º); **`Valor_Contraprestacao_Nao_Monetaria`** (número, opcional; compõe a base, § 2º); **`ID_Apuracao_Valor_Mercado`** (referência, opcional; a base quando a locação é não onerosa ou abaixo do mercado). O `Valor_Aluguel` pode ser zero na locação gratuita, que passa a ter linha de faturamento para existir o fato gerador "no fornecimento". |
| `Mov_Locacao_Limite_Pf` | Coluna **`Receita_Locacao_Valor_Mercado_Relacionada`** (número, opcional): o valor de mercado da locação entre partes relacionadas, que conta nos limites (art. 382, § 8º). Hoje a `Receita_Locacao` só soma o que foi cobrado. |


## 7. Transição de 2026 e redução de 0,1 ponto em 2027 e 2028 (B0a-4)

### 7.1 O que o texto pede

| Tema | Artigos | O que a norma diz |
|---|---|---|
| CBS em 2026 | LC, art. 346; Decreto, art. 582 | 0,9% sobre os fatos geradores de 2026. |
| IBS em 2026 | LC, art. 343 | 0,1%, só a parcela estadual. A arrecadação vai ao Comitê Gestor e ao fundo de compensação do ICMS: não é assunto do ERP. |
| Como se aplicam em 2026 | LC, art. 348, III; Decreto, art. 582, parágrafo único | Reduzidas na mesma proporção nas operações de alíquota reduzida; aplicadas nos regimes específicos, respeitadas as bases; fora combustíveis e biocombustíveis; não se aplicam ao optante do Simples Nacional. |
| Compensação em 2026 | LC, art. 348, I e II; Decreto, art. 583, I e II | O que for recolhido compensa o PIS e a Cofins do mesmo período; sem débito suficiente, compensa outro tributo federal ou é ressarcido em até 60 dias, mediante requerimento. |
| Dispensa de recolher | LC, art. 348, §§ 1º e 2º; Decreto, art. 464 e art. 583, §§ 1º e 2º | Fica dispensado quem cumprir as obrigações acessórias. O Decreto, art. 464, II, acrescenta quem for **desobrigado** delas (a LC não diz isso). A apuração de 2026 vale como informação (art. 464, § 1º). O PIS e a Cofins seguem devidos por inteiro. |
| Infração em 2026 | LC, art. 348, §§ 3º e 4º (**acrescidos pela LC 227**); Decreto, arts. 464, §§ 3º e 4º, e 583, §§ 3º e 4º | Lavrado auto por descumprir obrigação acessória, o sujeito passivo é intimado a suprir a omissão em **60 dias**; o atendimento extingue a penalidade. |
| Saldo de 2026 | Decreto, art. 465 | O saldo a recuperar em 31/12/2026 é desconsiderado a partir de 2027 e não é ressarcível. |
| CBS em 2027 e 2028 | LC, art. 347; Decreto, art. 585 | A alíquota fixada nos termos do art. 14, I, e §§ 2º e 3º da LC (lei da União ou a referência) **menos 0,1 ponto percentual**, exceto combustíveis do regime específico. |
| Como a redução se aplica | LC, art. 347, § 1º; Decreto, art. 585, § 1º | (I) proporcional à redução, nas operações de alíquota reduzida; (II) também nos regimes específicos, respeitadas as bases. |
| IBS em 2027 e 2028 | LC, art. 344 e parágrafo único | 0,05% estadual e 0,05% municipal; o inciso IV (**LC 227**) trata essas alíquotas como de referência para os arts. 189, § 2º, 485, § 8º, 486, § 13 e 487, § 12. |
| Combustíveis | LC, art. 347, § 2º; Decreto, art. 585, § 2º | Em 2027 e 2028 o IBS recolhido pelo art. 344, parágrafo único, III, pode ser deduzido da CBS a recolher no regime de combustíveis. |

**A unidade da redução.** A LC, art. 347, diz "0,1 (um décimo) ponto percentual". O Decreto, art. 585, diz "um décimo por cento", que é ambíguo. Que é **ponto** percentual confirma o Decreto, art. 425, II, a (TEF): a CBS de 2027 e 2028 é 0,9% quando a base é 1%.

**O que a LC 227 mudou:** acrescentou o art. 344, parágrafo único, IV; o art. 348, §§ 3º e 4º; e os arts. 341-A a 341-H (multas, com "tributo de referência" de 6% da CBS e 12% do IBS em 2026, art. 341-G, § 5º, III). **Não mexeu** nos arts. 343, 346 e 347 (conferi o art. 347 contra o texto do DOU).

### 7.2 O que o dicionário já tem

`Cad_Aliquota` (com vigência, `Eh_Aliquota_Referencia`, natureza efetiva ou teste; as linhas de 2026 são de teste); `Cad_Calendario_Transicao` (`fase_transicao`, `cobranca_efetiva` e a linha `reducao_cbs_art_585`, em pontos percentuais, 0,1 em 2027 e 2028, com a fórmula "na Q70"); `Mov_Apuracao_Tributo_Item` (`Aliquota_Nominal`, `Aliquota_Efetiva`, `ID_Calendario` da fase, sem guardar a redução aplicada); `Mov_Cbs_Apuracao_Espelho` e `Mov_Cbs_Pedido_Ressarcimento`; `Mov_Auto_Infracao` (sem o suprimento do art. 348, § 3º). **Não existe** `Mov_Cbs_Transicao_2026_Periodo` (só estava na fila) nem entidade de penalidades da LC 227.

### 7.3 Entidade nova: `Mov_Cbs_Transicao_2026_Periodo`

Uma linha por empresa e competência de 2026. Sem vigência. O ERP **não grava** o que se deriva (a CBS e o IBS informativos somam-se dos itens com alíquota de teste); grava só o que é decisão ou fato.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Cbs_Transicao_2026_Periodo` | identificador | |
| `ID_Empresa` | referência (`Cad_Empresa`) --- identidade | A matriz (a apuração é centralizada). |
| `Periodo` | competência --- identidade | Um mês de 2026. |
| `ID_Espelho` | referência (`Mov_Cbs_Apuracao_Espelho`), opcional | O espelho do mesmo mês. |
| `Situacao_Dispensa` | enumeração {dispensada_cumpriu_obrigacoes, dispensada_desobrigada, nao_dispensada, a_avaliar} | Decreto, art. 464, I e II; LC, art. 348, § 1º. Decisão de usuário com permissão. **Aviso**, não bloqueio, se marcada "dispensada" com obrigação acessória pendente no período. |
| `ID_Usuario_Decisao`, `Data_Decisao`, `Motivo_Decisao` | referência (`Cad_Usuario`), data, texto | Quem decidiu, quando e por quê. |
| `Valor_Recolhido_Cbs`, `Valor_Recolhido_Ibs` | números, opcionais | Só quando a empresa de fato recolheu (Decreto, art. 583). |
| `Valor_Compensado_Pis_Cofins` | número, opcional | Art. 583, I. |
| `Valor_Compensado_Outro_Tributo` | número, opcional | Art. 583, II, a. |
| `Valor_Ressarcimento_Pedido`, `Data_Pedido_Ressarcimento` | número e data, opcionais | Art. 583, II, b. A data limite (pedido mais 60 dias) se deriva do parâmetro de 7.5. |
| `ID_Perdcomp` | referência (`Mov_Perdcomp`), opcional | O pedido ou a compensação. |
| `ID_Calendario_Fase` | referência (`Cad_Calendario_Transicao`) | A linha `fase_transicao` de 2026 (como `Mov_Apuracao_Tributo_Item.ID_Calendario`). |
| `Fundamento_Legal` | texto | |

**Regra de texto, sem campo:** o saldo de 2026 não passa a 2027 (Decreto, art. 465); o Motor não o leva e `Mov_Cbs_Pedido_Ressarcimento` não aceita período de 2026 para saldo da apuração informativa (aviso). O art. 583 (valor efetivamente pago, ressarcível em 60 dias) e o art. 465 (saldo da apuração informativa, não ressarcível) são lidos como coisas diferentes; confirmo com o contador (Q157-C10).

### 7.4 Suprimento da omissão no auto de infração

Em `Mov_Auto_Infracao` entram quatro colunas (LC, art. 348, §§ 3º e 4º):

| Campo | Tipo | Descrição |
|---|---|---|
| `Regime_Suprimento_2026` | booleano, opcional | O auto é de obrigação acessória descumprida em 2026. |
| `Data_Intimacao_Suprimento` | data, opcional | |
| `Data_Atendimento_Suprimento` | data, opcional | |
| `Penalidade_Extinta` | booleano, opcional | Marcado pelo usuário. O prazo (intimação mais 60 dias) se deriva do parâmetro de 7.5; **aviso** se o atendimento passa do prazo. |

### 7.5 Parâmetros novos em `Cad_Calendario_Transicao`

O `Tipo_Valor` do calendário hoje é {percentual, fator, pontos_percentuais, data, booleano, fase}. Acrescenta-se **`numero`**, para os prazos em dias. Duas linhas novas (Ano = 2026; fim de vigência 31/12/9999; `Situacao_Dado = provisorio`), com valores novos no domínio `parametro_transicao` de `Cad_Classe_Sistema`:

| Código | Valor | Fundamento |
|---|---|---|
| `prazo_ressarcimento_transicao_2026` | 60 dias | Decreto, art. 583, II, b |
| `prazo_suprimento_intimacao_2026` | 60 dias | LC, art. 348, § 3º; Decreto, art. 464, § 3º |

Os percentuais de 6% e 12% do tributo de referência das multas (LC, art. 341-G, § 5º, III) **não entram agora**: só valem quando existir entidade de penalidades (Q157-13).

### 7.6 A redução de 0,1 ponto em 2027 e 2028

**Não crio linha de CBS de 2027 já líquida em `Cad_Aliquota`.** A alíquota fixada (lei ou referência) e a redução são coisas diferentes: a referência pode mudar por resolução do Senado no meio do ano (LC, art. 349, § 2º) sem mexer na redução.

- **Parâmetro.** Mantenho a linha do calendário (pontos percentuais, 0,1 em 2027 e 2028). O código `reducao_cbs_art_585` prende a regra à numeração do Decreto; passa a **`reducao_cbs_transicao`**, com `Fundamento_Legal` "LC 214, art. 347; Decreto 12.955/2026, art. 585".
- **Fórmula.** A lei diz que a redução é proporcional à redução da operação. Com a alíquota padrão P, a redução do cClassTrib r e a da transição t, a alíquota efetiva é **(P menos t) vezes (1 menos r)**; nas operações de alíquota reduzida isso reduz t na mesma proporção (0,1 ponto vira 0,04 quando r = 60%). A ordem de aplicação é indiferente. **Leitura minha**; confirma-se com o contador (Q157-C11).
- **Retrato na apuração.** Em `Mov_Apuracao_Tributo_Item`: **`Reducao_Transicao_Pontos`** (número, opcional; o ponto percentual de fato abatido, na linha da CBS) e **`ID_Calendario_Reducao`** (referência, opcional). Vazios quando não se aplica; sem padrão escondido.
- **Condição do Motor como coluna.** `Cad_Cclasstrib.Aplica_Reducao_Transicao_Cbs` (booleano, preenchido na carga) diz se a classificação recebe a redução; a exceção dos combustíveis do regime específico (LC, arts. 172 a 180; Decreto, arts. 259 a 268) fica nessa coluna **por ora**, e passa ao catálogo do regime quando o B-combustíveis for desenhado. Quais operações são "combustíveis do regime específico" vai ao contador (Q157-C11).
- **IBS de 2027 e 2028.** Conferir na consolidação a carga de `Cad_Aliquota`: estado 0,05 e município 0,05, `Eh_Aliquota_Referencia` verdadeiro, vigência 01/01/2027 a 31/12/2028; em 2026, só a linha estadual (0,1).
- **Proveniência da alíquota.** `Cad_Aliquota` não tem `Fundamento_Legal` nem `Situacao_Dado`. Como a alíquota da CBS pode vigorar provisoriamente pelo cálculo do TCU e depois mudar (LC, art. 349, § 2º), entram **`Fundamento_Legal`** (texto, opcional) e **`Situacao_Dado`** (enumeração {provisorio, validado}, opcional), como já têm os parâmetros do calendário.
- **Dedução do IBS dos combustíveis na CBS** (LC, art. 347, § 2º): decide-se no desenho do regime de combustíveis.

## 8. Documento fiscal e cadastro (B0a-5)

### 8.1 Entrega do arquivo do documento ao adquirente

O Decreto não usa a palavra "XML": fala em "arquivo digital do documento fiscal". O art. 134, I, manda o emitente encaminhar ou disponibilizar o arquivo ao adquirente e ao destinatário **imediatamente** depois do protocolo de autorização de uso; o inciso II manda entregá-lo ao transportador contratado pelo adquirente do serviço **antes** do início da operação. Não vale para a DeRE (§ 1º); nos documentos cuja autorização é o protocolo de resposta (NF-e, CT-e e outros) entrega-se também o protocolo (§ 2º); na NFS-e Via entrega-se ainda o Registro de Passagem Veicular ao usuário do pedágio (§ 3º). **Não há prazo em horas ou dias.** A falta de entrega tem multa de 20 UPF por período de apuração sem intimação e 30 com intimação (LC, art. 341-G, IV; Decreto, art. 577, IV), afastada em mera falha ou erro material (§ 4º). O adquirente deve exigir o documento (Decreto, art. 112, § 1º) e confirmar a operação ou informar desconhecimento, desfazimento ou devolução (LC, art. 341-G, IX); isso já é evento fiscal (`Mov_Dfe_Evento`).

**O dicionário hoje:** guarda o arquivo (`Mov_Documento_Fiscal.ID_Documento_Xml_Autorizado`, no GED), o protocolo, quem pode baixar (`Mov_Nota_Fiscal_Saida_Autorizado_Xml`, que é autXML e **não** é entrega) e os e-mails do participante. **Nada registra** que o arquivo foi enviado, quando, a quem e com quê.

#### Entidade nova: `Mov_Documento_Fiscal_Entrega_Xml`

Uma linha por destinatário da entrega. Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Documento_Fiscal_Entrega_Xml` | identificador | |
| `ID_Documento_Fiscal` | referência (`Mov_Documento_Fiscal`) | |
| `Papel_Destinatario` | enumeração {adquirente, destinatario, transportador, usuario_pedagio} | |
| `ID_Participante` | referência (`Cad_Participante`), opcional | Vazio no consumidor não identificado. |
| `Forma_Entrega` | enumeração {email, portal_ou_consulta, api_edi, outra} | A lei aceita "disponibilizado": na consulta (portal ou QR), a data de disponibilização basta. |
| `Endereco_Destino` | texto, opcional | O e-mail ou a URL usados. |
| `Data_Hora_Envio` | data/hora, opcional | |
| `Data_Hora_Disponibilizacao` | data/hora, opcional | Quando a forma é por consulta. |
| `Situacao` | enumeração {pendente, enviada, disponibilizada, falha, nao_aplicavel} | |
| `Motivo_Nao_Aplicavel` | texto, opcional | Obrigatório em `nao_aplicavel` (a DeRE, por exemplo). |
| `Incluiu_Protocolo`, `Incluiu_Rpv` | booleanos | Art. 134, §§ 2º e 3º. |
| `Tentativa` | número | |
| `Mensagem_Erro` | texto, opcional | |
| `ID_Documento_Xml` | referência (`Cad_Documento`) | O arquivo entregue (GED). |

O prazo **não** é gravado: deriva-se (autorização mais o parâmetro abaixo).

#### Quatro colunas por modelo em `Cad_Modelo_Documento_Fiscal`

O catálogo já tem vigência. Entram quatro booleanos, preenchidos na carga (sem padrão escondido): **`Exige_Entrega_Ao_Adquirente`** (falso na DeRE, art. 134, § 1º), **`Exige_Protocolo_Na_Entrega`** (§ 2º), **`Exige_Rpv_Na_Entrega`** (§ 3º) e **`Exige_Entrega_Ao_Transportador`** (art. 134, II, nos modelos de bens móveis).

#### Prazo de alerta

Uma linha em `Cad_Dfe_Parametro_Regra` com `Codigo_Regra` = `DFE-ENTREGA-ARQUIVO-PRAZO`, `Unidade` = minutos e `Valor_Numerico` **vazio na carga**, até você ou o contador escolherem o valor (a lei só diz "imediatamente"). Enquanto vazio, o ERP não avisa atraso e diz que o parâmetro não foi definido (Q157-C12). Aviso, nunca bloqueio.

### 8.2 Cadastro da filial: o "evento cadastral"

O texto legal **não** usa "evento cadastral". O Decreto usa "ato cadastral" (art. 105, § 5º; art. 109, § 5º, II). Os eventos fiscais dos arts. 140 a 145 são de documento, outra coisa. **Leio "evento cadastral da filial" como os atos do Decreto, art. 108** (Q157-11).

**O que o Decreto pede.** O cadastro único é o CPF, o CNPJ e o CIB (art. 104; LC, art. 59, § 1º). Quem é sujeito à CBS e ao IBS se inscreve no CNPJ **antes de iniciar a atividade, por estabelecimento** (art. 105, caput); o estabelecimento é qualquer local físico ou virtual onde há atividade ou armazenagem (art. 106). O art. 108, I, manda atualizar o **domicílio principal** até o último dia útil do mês seguinte à alteração; o art. 108, II, manda comunicar a **venda ou transferência** do estabelecimento e o **encerramento ou paralisação temporária** no mesmo prazo. O art. 107 define o domicílio principal do adquirente: na pessoa jurídica, o local de cada estabelecimento atendido; na pessoa física, a habitação permanente ou, se não houver ou houver mais de uma, o local das relações econômicas mais relevantes. A multa é de 10 UPF por infração (LC, art. 341-G, I a III; Decreto, art. 577, I a III). CNPJ inapto, suspenso, nulo ou baixado impede a emissão (arts. 121 e 122, já em `Cad_Dfe_Parametro_Regra`, D-N272).

**O dicionário hoje:** `Cad_Filial` (o fim da vigência fecha a filial), `Cad_Participante_Endereco`, `Cad_Participante_Situacao_Cnpj`, `Cad_Participante_Inscricao`, `Cad_Regra_Vencimento` e `Mov_Consulta_Cadastro_Externo`. **Faltam** o registro do ato, o prazo e o comprovante da comunicação; a paralisação temporária não cabe na vigência da filial.

#### Entidade nova: `Mov_Filial_Evento_Cadastral`

Sem vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Filial_Evento_Cadastral` | identificador | |
| `ID_Filial` | referência (`Cad_Filial`) | |
| `Tipo_Evento` | enumeração {inscricao_cnpj, alteracao_domicilio_principal, venda_estabelecimento, transferencia_estabelecimento, encerramento, paralisacao_temporaria, reativacao} | |
| `Data_Evento` | data | A do fato. |
| `Data_Comunicacao` | data, opcional | Quando foi comunicado. |
| `Meio_Comunicacao` | texto, opcional | |
| `Numero_Protocolo` | texto, opcional | |
| `ID_Documento_Comprovante` | referência (`Cad_Documento`), opcional | |
| `ID_Participante_Sucessor` | referência (`Cad_Participante`), opcional | O adquirente ou o novo titular, na venda ou transferência. |
| `Data_Retomada` | data, opcional | Só na paralisação; vazia significa que continua paralisada. |
| `Situacao_Comunicacao` | enumeração {a_comunicar, comunicado, dispensado_por_ato} | |
| `ID_Usuario_Registro` | referência (`Cad_Usuario`) | |

O prazo se **deriva**: `comunicacao_cadastral` entra como valor novo de `Cad_Regra_Vencimento.Finalidade`, com `Referencia_Fim` = fim do mês, `Meses_Deslocamento` = 1 e `Tipo_Dia` = último dia útil, `Fundamento_Legal` "Decreto, art. 108, I e II" (carga provisória). O aviso de atraso sai da comparação com `Data_Comunicacao`. O `encerramento` fecha a vigência de `Cad_Filial` (o mecanismo já existe); a `paralisacao_temporaria` não fecha. Documento emitido por filial paralisada ou com comunicação em atraso gera **aviso**, nunca bloqueio.

#### Domicílio principal em `Cad_Participante_Endereco`

Entra a coluna **`Eh_Domicilio_Principal`** (booleano), e não um novo `Tipo_Endereco`: a pessoa jurídica usa o endereço fiscal de cada estabelecimento (derivável), mas a pessoa física com mais de uma habitação precisa de escolha registrada (art. 107, II). Preenchida sem valor padrão escondido.

### 8.3 A LC 227 no cadastro e no documento fiscal

A LC 227 deu nova redação ao art. 59, § 5º (o Domicílio Tributário Eletrônico passa a ser **unificado** no IBS e obrigatório a toda pessoa jurídica sujeita à inscrição no CNPJ), acrescentou o art. 60, § 7º (o ato conjunto deve permitir **documentos fiscais consolidados**; o Decreto, art. 150, II, diz o mesmo) e os §§ 4º e 5º do art. 58 (gratuidade dos mecanismos mínimos de integração; transações extras podem ser cobradas). O dicionário só tem a caixa postal e-CAC/DTE como origem de comunicação (`Origem_Caixa`); nada a acrescentar agora.

## 9. Início da obrigação da pessoa física e do produtor rural (Q137-6 e D-N393)

### 9.1 O que o texto pede

O Decreto 13.075 (21/07/2026) acrescentou ao Decreto 12.955 dois dispositivos que **não têm equivalente na LC**: o **art. 115, § 3º** (a obrigatoriedade de emitir documento fiscal produz efeitos desde **01/01/2027** para (I) a pessoa física contribuinte ou responsável tributário e (II) o produtor rural pessoa física do art. 239, caput, I e II) e o **art. 105, § 4º-A** (a inscrição no CNPJ da pessoa física, com os mesmos dois grupos e a mesma data). A inscrição da pessoa física vale só para a legislação da CBS e do IBS (art. 105, § 4º): o ERP não a usa em eSocial, Reinf, ECF ou outros tributos.

**O art. 239** (equivale aos arts. 164 a 167 da LC, sem alteração pela LC 227). Não é contribuinte o produtor rural, pessoa física ou jurídica, com receita no ano-calendário **menor que R$ 3.600.000,00** (inciso I) e o produtor rural **integrado** (inciso II). Portanto o inciso II do § 3º alcança a pessoa física **não contribuinte** (abaixo do limite) e a integrada; a pessoa física produtora **acima** do limite é contribuinte e entra no inciso I. O § 3º só trata da pessoa física: para o produtor rural pessoa jurídica, o nanoempreendedor, o transportador autônomo, o condomínio e os demais, a data vem de **ato conjunto** da RFB e do CGIBS (art. 112, caput), que o Decreto não dá. O art. 244 manda o produtor rural e o integrado não contribuintes emitir documento fiscal na saída e se inscrever no cadastro "com indicativo de não contribuinte". A receita do inciso I conta só as vendas da atividade do art. 238, I, exclui o contrato de integração, os bens da produção e a terra nua; o limite é atualizado pelo IPCA em janeiro a partir de 2027 (§ 3º), proporcional aos meses no início da atividade (§ 4º), soma a receita das pessoas jurídicas em que tenha participação (§ 6º); ultrapassado o limite, a pessoa vira contribuinte no segundo mês seguinte, ou em 1º de janeiro se o excesso for de até 20% (§ 8º). O art. 243 trata de quem teve receita de R$ 3,6 milhões ou mais em 2024.

**O dicionário hoje:** nada guarda a data. `Cad_Locacao_Obrigacao_Emissao` é só do aluguel. `Cad_Participante_Qualificacao_Cbs` tem `Indicador_Contribuinte_Cbs`, `Motivo_Condicao` (por limite de receita) e o tipo `produtor_rural`; `Cad_Participante_Inscricao.Tipo_Inscricao` já tem `cnpj_pessoa_fisica` (Q116-5). O limite de R$ 3,6 milhões, a tolerância de 20%, os meses de efeito e a atualização pelo IPCA **não estão em parâmetro algum**.

### 9.2 Desenho

**Quatro linhas em `Cad_Calendario_Transicao`** (`Tipo_Valor` = data, Ano vazio, 01/01/2027, `Situacao_Dado = provisorio`; valores novos em `parametro_transicao`): `inicio_emissao_documento_fiscal_pf_contribuinte` (Decreto, art. 115, § 3º, I), `inicio_emissao_documento_fiscal_produtor_rural_pf` (§ 3º, II), `inicio_cnpj_pessoa_fisica_contribuinte` (art. 105, § 4º-A, I) e `inicio_cnpj_produtor_rural_pf` (§ 4º-A, II). São quatro, e não duas, porque emissão e inscrição são dispositivos diferentes que hoje têm o mesmo dia e podem divergir amanhã.

**Entidade nova: `Cad_Qualificacao_Cbs_Inicio_Obrigacao`.** O Motor precisa saber qual linha vale para quem; a escolha é coluna, não regra escondida no código. Catálogo com vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Qualificacao_Cbs_Inicio_Obrigacao` | identificador | |
| `Tipo_Pessoa` | enumeração {pessoa_fisica, pessoa_juridica} --- identidade | |
| `ID_Tipo_Qualificacao` | referência (`Cad_Classe_Sistema`, domínio = `qualificacao_cbs`), opcional --- identidade | |
| `Indicador_Contribuinte_Cbs` | enumeração (a de `Cad_Participante_Qualificacao_Cbs`), opcional --- identidade | |
| `ID_Calendario_Inicio_Emissao` | referência (`Cad_Calendario_Transicao`), opcional | A data da emissão. Vazia quando depende de ato conjunto (aviso). |
| `ID_Calendario_Inicio_Cnpj` | referência (`Cad_Calendario_Transicao`), opcional | A data da inscrição (D-N393). |
| `Fundamento_Legal` | texto | |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

Vale a linha mais específica. Para o produtor rural pessoa jurídica, o nanoempreendedor, o transportador autônomo e o condomínio a linha não tem data (depende de ato conjunto), e o ERP avisa.

**Entidade nova: `Cad_Produtor_Rural_Parametro_Cbs`.** Parâmetro com vigência do art. 239.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Produtor_Rural_Parametro` | identificador | |
| `Valor_Limite_Receita` | número | 3.600.000,00 (art. 239, I). |
| `Percentual_Tolerancia_Excesso` | número | 20 (§ 8º). |
| `Meses_Efeito_Excesso` | número | 2: vira contribuinte no segundo mês subsequente. |
| `ID_Serie_Cotacao_Atualizacao` | referência (`Cad_Serie_Cotacao`), opcional | O IPCA, como já faz `Cad_Locacao_Obrigacao_Emissao`. O limite de 2027 ainda não foi divulgado (Q157-C14). |
| `Fundamento_Legal` | texto | |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | como acima | |

A receita apurada do ano e a qualificação resultante já cabem em `Cad_Participante_Qualificacao_Cbs` com `Origem` = `calculado_pelo_sistema`. A Q137-6 ("sim", parâmetro com vigência separado da locação, provisório) fica atendida.


## 10. O que entra no próximo "consolidar"

**13 entidades novas**, todas na Contabilidade & Fiscal.

| Entidade | Tipo | Vigência | Capítulo |
|---|---|---|---|
| `Cad_Regra_Fato_Gerador` | catálogo (12 linhas) | sim | 3 |
| `Mov_Cbs_Ajuste_Operacao` | cabeçalho do ajuste | não | 4 |
| `Mov_Cbs_Ajuste_Operacao_Efeito` | efeito por lado (serve também ao uso pessoal) | não | 4 |
| `Cad_Cbs_Ajuste_Efeito_Regra` | matriz de efeitos (21 linhas) | sim | 4 |
| `Cad_Acrescimo_Legal_Cbs` | parâmetro (1 linha) | sim | 5 |
| `Cad_Acrescimo_Legal_Hipotese` | catálogo (28 linhas) | sim | 5 |
| `Cad_Valor_Mercado_Locacao_Parametro` | parâmetro (carga vazia) | sim | 6 |
| `Mov_Imovel_Valor_Referencia` | valor de referência do Sinter | não | 6 |
| `Mov_Cbs_Transicao_2026_Periodo` | transição de 2026 por empresa e mês | não | 7 |
| `Mov_Documento_Fiscal_Entrega_Xml` | entrega do arquivo ao adquirente | não | 8 |
| `Mov_Filial_Evento_Cadastral` | atos do art. 108 | não | 8 |
| `Cad_Qualificacao_Cbs_Inicio_Obrigacao` | catálogo (3 linhas) | sim | 9 |
| `Cad_Produtor_Rural_Parametro_Cbs` | parâmetro (1 linha) | sim | 9 |

**24 entidades alteradas** (18 com **40 campos novos** e 1 campo que sai; 6 só com valores, cargas ou texto).

| Entidade | O que muda |
|---|---|
| `Mov_Nota_Fiscal_Saida_Item` | `Data_Fato_Gerador`, `Criterio_Data_Fato_Gerador`, `ID_Regra_Fato_Gerador` |
| `Mov_Nota_Fiscal_Entrada_Item` | os mesmos três campos |
| `Mov_Apuracao_Tributo_Item` | `Competencia_Debito`, `Reducao_Transicao_Pontos`, `ID_Calendario_Reducao` |
| `Cad_Adiantamento_Regra_Tributacao` | `Criterio_Data_Aliquota`, `Prazo_Maximo_Dias_Ate_Fornecimento`, `Periodo_Debito_Antecipacao`; `Origem_Valor` e fundamento das linhas de CBS e IBS |
| `Mov_Credito_Aplicacao_Tributo` | `Adquirente_Tomou_Credito`, `ID_Perdcomp`; texto do excesso |
| `Mov_Gestao_Contrato_Apuracao` | `Data_Exigibilidade` |
| `Cad_Regime_Geral_Imobiliario` | `Momento_Fato_Gerador_Nao_Oneroso` |
| `Mov_Cbs_Apuracao_Espelho` | só o texto de `Periodo` |
| `Mov_Credito_Fiscal` | `ID_Cbs_Ajuste_Operacao_Efeito`; `Origem` + 2 valores, `Status` + 1, `Modalidade_Extincao_Debito` + 2 |
| `Mov_Devolucao_Compra` | `ID_Cbs_Ajuste_Operacao` |
| `Mov_Devolucao_Venda` | `ID_Cbs_Ajuste_Operacao` |
| `Mov_Estoque_Abertura_Cbs_Estorno` | `Valor_Multa_Mora`, `Valor_Juros_Mora`, `ID_Acrescimo_Legal`, `ID_Cbs_Ajuste_Operacao_Efeito`; **sai** `Valor_Acrescimos` |
| `Mov_Credito_Ajuste_Documento` | só o texto (o cancelamento do adiantamento segue o art. 57) |
| `Mov_Locacao_Faturamento` | `Valor_Foro_Taxa_Ocupacao`, `Comprovacao_Pagamento_Despesas`, `Valor_Contraprestacao_Nao_Monetaria`, `ID_Apuracao_Valor_Mercado` |
| `Mov_Locacao_Limite_Pf` | `Receita_Locacao_Valor_Mercado_Relacionada` |
| `Mov_Auto_Infracao` | `Regime_Suprimento_2026`, `Data_Intimacao_Suprimento`, `Data_Atendimento_Suprimento`, `Penalidade_Extinta` |
| `Cad_Calendario_Transicao` | `Tipo_Valor` + `numero`; 6 linhas novas; código `reducao_cbs_art_585` renomeado `reducao_cbs_transicao` |
| `Cad_Cclasstrib` | `Aplica_Reducao_Transicao_Cbs` |
| `Cad_Aliquota` | `Fundamento_Legal`, `Situacao_Dado` |
| `Mov_Cbs_Pedido_Ressarcimento` | só o texto (período de 2026 não aceita saldo da apuração informativa) |
| `Cad_Modelo_Documento_Fiscal` | `Exige_Entrega_Ao_Adquirente`, `Exige_Protocolo_Na_Entrega`, `Exige_Rpv_Na_Entrega`, `Exige_Entrega_Ao_Transportador` |
| `Cad_Dfe_Parametro_Regra` | uma linha de carga (`DFE-ENTREGA-ARQUIVO-PRAZO`, valor vazio) |
| `Cad_Regra_Vencimento` | `Finalidade` + `comunicacao_cadastral`; uma linha de carga |
| `Cad_Participante_Endereco` | `Eh_Domicilio_Principal` |

**Alterações ao documento 156 (ainda não aplicado):** duas linhas novas na carga de `Cad_Regra_Valor_Mercado` (de 8 para 10 linhas) e duas colunas em `Mov_Valor_Mercado_Apuracao` (`ID_Valor_Mercado_Locacao_Parametro` e `ID_Imovel_Valor_Referencia`). A consolidação aplica os dois documentos juntos.

**Domínios novos** em `Cad_Classe_Sistema`: `hipotese_fato_gerador` (12 valores), `tipo_ajuste_operacao_cbs` (4) e `hipotese_acrescimo_cbs` (28). **Valores novos** em domínios existentes: `parametro_transicao` (6 códigos novos e 1 renomeado), `Finalidade` de `Cad_Regra_Vencimento` (1).

**Cargas provisórias:** 12 linhas do fato gerador (Anexo A), 21 da matriz de efeitos (Anexo B), 1 do acréscimo do art. 27 e 28 das hipóteses (Anexo C), 3 do início da obrigação da pessoa física e do produtor rural, 1 do limite do produtor rural, 6 do calendário, 1 do prazo de entrega (valor vazio) e 1 do vencimento cadastral. O valor de mercado da locação entra **vazio**. A contagem de comandos do T-SQL e dos scripts de carga é refeita na consolidação.

**Correções de texto que a consolidação faz:** (1) o texto de `Mov_Credito_Aplicacao_Tributo` sobre o excesso da antecipação ("crédito do contribuinte, derivado") passa a citar a LC, art. 10, § 4º, II, c e o Decreto, art. 38 (documento 153); (2) o texto de `Mov_Credito_Ajuste_Documento` passa a citar o Decreto, art. 11, § 6º e o art. 57; (3) os documentos 10, 94 e 115 passam a dizer que a redução de 0,1 ponto é do **art. 347 da LC** (e do art. 585 do **Decreto**), e que os acréscimos do art. 27 têm **22 artigos**, e não "mais de dez"; (4) a descrição de `Mov_Cbs_Apuracao_Espelho.Periodo` registra a diferença entre o espelho da Plataforma e a competência do ERP.

## 11. Perguntas

### 11.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q157-1** | Catálogo `Cad_Regra_Fato_Gerador` (12 linhas), data do fato gerador no item da nota (entrada e saída) e `Competencia_Debito` na apuração; o nome `Mov_Fornecimento_Antecipacao` da fila não se cria? | Sim |
| **Q157-2** | Antecipação: `Criterio_Data_Aliquota` (a menor entre a emissão do documento e o pagamento), reserva sem carga da regra dos 5 dias, e o excesso deixa de ser crédito (`Adquirente_Tomou_Credito` e `ID_Perdcomp`)? | Sim |
| **Q157-3** | `Data_Exigibilidade` no contrato periódico e `Criterio_Exigibilidade` no catálogo, com `a_definir` até o contador responder? | Sim |
| **Q157-4** | Ajuste da operação em três entidades (`Mov_Cbs_Ajuste_Operacao`, `_Efeito` e a matriz de 21 linhas) e as mudanças em `Mov_Credito_Fiscal`, nas devoluções e no estorno do estoque de abertura; a linha de efeito serve também ao uso pessoal do documento 156? | Sim |
| **Q157-5** | Acrescentar `compensacao` e `responsavel` às modalidades de extinção do débito (`rad` e `pcont` ficam como estão)? | Sim |
| **Q157-6** | Acréscimos do art. 27 em `Cad_Acrescimo_Legal_Cbs` e `Cad_Acrescimo_Legal_Hipotese` (28 linhas), a Selic como série, e o par multa e juros no lugar de `Valor_Acrescimos`? | Sim |
| **Q157-7** | Locação de imóvel: parâmetro `Cad_Valor_Mercado_Locacao_Parametro` (carga vazia, com direitos reais pela coluna `Tipo_Operacao`), `Mov_Imovel_Valor_Referencia`, os dois métodos novos no valor de mercado e as colunas na locação? | Sim |
| **Q157-8** | Transição de 2026: `Mov_Cbs_Transicao_2026_Periodo` (só decisão e fato), suprimento de omissão no auto e `numero` no `Tipo_Valor` do calendário com os dois prazos de 60 dias? | Sim |
| **Q157-9** | Redução de 0,1 ponto: sem linha de CBS já líquida; código `reducao_cbs_transicao`; a redução aplicada gravada na apuração; `Aplica_Reducao_Transicao_Cbs` em `Cad_Cclasstrib`; proveniência em `Cad_Aliquota`? | Sim |
| **Q157-10** | Entrega do arquivo ao adquirente: `Mov_Documento_Fiscal_Entrega_Xml`, quatro colunas por modelo e prazo de alerta com valor vazio até você ou o contador definirem? | Sim |
| **Q157-11** | Leio "evento cadastral da filial" como os atos do Decreto, art. 108: `Mov_Filial_Evento_Cadastral`, `comunicacao_cadastral` no vencimento e `Eh_Domicilio_Principal` no endereço? | Sim |
| **Q157-12** | Q137-6 e D-N393: quatro linhas de calendário de 01/01/2027, `Cad_Qualificacao_Cbs_Inicio_Obrigacao` (3 linhas) e `Cad_Produtor_Rural_Parametro_Cbs`? | Sim |
| **Q157-13** | As multas da LC 227 (UPF de R$ 200, arts. 341-A a 341-H) ficam só como aviso de exposição por ora, e a entidade de penalidades vai a um documento próprio depois? | Sim |
| **Q157-14** | Aplico tudo no próximo "consolidar", junto com os documentos 156, 164 e 168? | Sim |

### 11.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q157-C1** | Desconto posterior ou abatimento depois do fornecimento, sem erro e sem devolução: reduz a CBS? Por qual documento? (O Decreto, art. 13, § 3º, só exclui da base o desconto que consta do documento e não depende de evento posterior; os arts. 59 e 61 falam só em erro.) | Sem tipo de ajuste para desconto posterior |
| **Q157-C2** | A cadeia da competência do adiantamento (data prevista, depois **data de saída**, depois emissão) vem da cartilha do CG-IBS; o Decreto, art. 11, §§ 8º e 9º, só diz previsão e emissão. O passo da saída vale? E a base do recebimento (Q153-C1): o art. 13, § 2º, I, exclui da base o montante de IBS e CBS, o que apoia dividir por (1 mais as alíquotas) se o valor pago for o cheio. Confere? | Cadeia como está; base `resposta_do_gestor` |
| **Q157-C3** | Excesso da antecipação (LC, art. 10, § 4º, II, c; Decreto, art. 38): a restituição só vale se a operação não gerou crédito ao adquirente. A antecipação de cliente contribuinte normalmente gera crédito; então o excesso de cliente do regime regular fica sem restituição? Em que prazo? | Aviso, sem decisão |
| **Q157-C4** | Execução continuada (Decreto, art. 11, § 3º, I e § 4º): para a Mlegate, "exigível" é a emissão da fatura, a medição aceita ou o vencimento contratual? | `a_definir` |
| **Q157-C5** | Erro de documento (arts. 59 e 61): o fornecedor, quando o débito foi extinto por split, **apropria crédito** em vez de receber transferência em dinheiro (que o art. 57, § 2º, II, b, 1 prevê na devolução). É isso? Os efeitos do adquirente são os mesmos da devolução? E a nota de crédito de multa e juros (código 55 da Plataforma): em que caso sai? | Matriz como no Anexo B |
| **Q157-C6** | Art. 57, § 7º: qual evento do destinatário conta como "atestar a existência da operação" (confirmação, ciência)? | Só aviso |
| **Q157-C7** | Acréscimos do art. 27: (a) a vigência inicial da linha é 29/04/2026 (Decreto), 13/01/2026 (LC 227) ou 01/01/2027? Valem em 2026? (b) o termo inicial nos artigos que não o dizem (arts. 161, § 17; 186, § 3º; 529, § 6º; 537, § 6º; 96, § 5º) é o fato gerador? (c) a LC, arts. 93, § 7º e 101, diz "multa de mora e Selic" e o Decreto remete ao § 2º inteiro: vale o Decreto? O art. 160, § 2º (só Selic, "sem prejuízo dos demais") tem multa de mora também? (d) qual série da Selic e qual arredondamento; o ERP calcula ou só confere o DARF? (e) o que valem as faixas "acréscimos legais" sem remissão? | Vigência 01/01/2027; faixas genéricas sem multa nem juros presumidos |
| **Q157-C8** | (a) Débito gerado ao adquirente quando o crédito já foi utilizado (art. 57, § 2º, I, c): incidem os acréscimos do art. 44, § 2º? Desde quando? (b) Os três ramos do estorno do adquirente valem também para o uso pessoal (art. 64) e o perecimento (art. 48), que só mandam estornar? | (a) Sem acréscimo; (b) sim, provisório |
| **Q157-C9** | Locação abaixo do mercado: (a) o percentual sobre o valor de referência é mensal ou anual? O art. 364, § 10, manda usar o valor do art. 375, § 2º (estimativa do valor do imóvel): como vira aluguel? (b) Locação entre partes relacionadas nos limites da pessoa física (art. 382, § 8º): entra o valor de mercado apurado pelo ERP ou o informado? Quem comprova "características e localização semelhantes"? (c) Que prova basta para "prova inequívoca do pagamento" (art. 364, § 4º)? | `a_definir`; registro manual com aviso |
| **Q157-C10** | Transição de 2026: (a) quem é "desobrigado" das obrigações acessórias (Decreto, art. 464, II: Simples, MEI, ato conjunto)? A dispensa vale também para o IBS? (b) O art. 583, II, b (ressarcir em 60 dias o que foi recolhido) e o art. 465 (saldo da apuração informativa não ressarcível) são coisas diferentes? | Como lido |
| **Q157-C11** | Redução de 0,1 ponto: (a) a leitura (P menos 0,1) vezes (1 menos r) está certa? Em regime específico com alíquota própria ou específica por unidade, a redução é ponto sobre a alíquota ou sobre a base? (b) Quais operações são "combustíveis do regime específico" (LC, arts. 172 a 180) e ficam fora? A marca vale por cClassTrib, por produto ANP ou por regime da empresa? (c) A CBS de 2027 já foi fixada (resolução do Senado até 31/10/2026) ou vale a do TCU? Qual o valor? | (a) Leitura minha; (b) por cClassTrib; (c) sem linha |
| **Q157-C12** | Entrega do arquivo (Decreto, art. 134, I): qual prazo vale para "imediatamente"? Em contingência, sem protocolo, a entrega ocorre depois da transmissão posterior? No consumidor sem identificação, a disponibilização por QR ou consulta cumpre? A multa de 20 UPF é por período de apuração (e não por documento), o que muda o aviso do ERP? | Sem prazo; aviso por mês |
| **Q157-C13** | Cadastro: (a) o prazo do art. 108 ("último dia útil do mês seguinte") usa o calendário do município da matriz? (b) Na venda ou transferência do estabelecimento, quem comunica? O encerramento da filial com o CNPJ raiz mantido é evento do art. 108, II ou só baixa? (c) Para a pessoa física que passa a emitir em 2027, a chave de acesso usa o CNPJ ou o CPF (art. 124, § 1º, I, aceita os dois)? | Calendário da matriz; ambos os campos |
| **Q157-C14** | Pessoa física e produtor rural: (a) quem é "pessoa física responsável tributário" (arts. 115, § 3º, I e 105, § 4º-A, I)? Qual o prazo de inscrição de quem já atua em 01/01/2027? (b) Qual a data de início do produtor rural pessoa jurídica, do nanoempreendedor, do transportador autônomo e do condomínio? (c) O art. 243 fixa a receita de **2024** para "contribuinte desde 01/01/2026"; a LC, art. 165, § 3º, fala em "ano anterior ao da entrada em vigor". Confere? (d) O limite do art. 239, § 3º, de 2027 já foi divulgado? | Sem data para os do ato conjunto |

### 11.3 Para a equipe

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q157-E1** | Na NFS-e nacional, o campo de competência da DPS basta como data do fato gerador, ou a DPS precisa dos três campos do item da nota? | Só nas notas de produto |
| **Q157-E2** | O leiaute da nota de saída (NF-e e NFS-e) tem o grupo do pagamento antecipado (NT 2025.002; documento 34)? | Sem campo até a conferência |
| **Q157-E3** | Existe ligação entre `Mov_Credito` (tipo pagar) e `Mov_Credito_Fiscal` para o crédito do adquirente na extinção do débito da antecipação (LC, art. 10, § 6º)? Se não, propor `ID_Credito_Origem` em `Mov_Credito_Fiscal`. | Sem campo até a conferência |
| **Q157-E4** | Qual é a fonte da série da Selic (acumulada no mês) para `Cad_Serie_Cotacao`? | Série vazia |

## 12. Limites

- **Foram lidos** nos textos legais os arts. 10 e 11 da LC e 11, 12, 13, 18, 26, 27, 38, 43 a 46, 57, 59, 61, 104 a 108, 112 a 118, 134, 239, 244, 363, 364, 375, 382, 464, 465, 572 a 579, 582 a 585 do Decreto, mais os artigos que eles citam. **Não foram lidos** os regimes que remetem ao art. 27 (B1, B3 e B5): só a remissão, e as hipóteses do Anexo C vão ao documento de cada bloco para o detalhe.
- **Foi conferida** a LC 227 contra o DOU nos arts. 346 e 347 (não alterados), e a numeração do Decreto contra a da LC. **Não foram conferidas** três remissões da coluna "LC" do Anexo C (arts. 96, § 5º; 161, § 9º e 375, § 12 do Decreto): ficam "a conferir".
- **Os documentos 70, 72, 137 e 153 não estão no Project** (o Project está no limite de tamanho). Usei os documentos 10, 14, 38, 94, 115 e 116 e o dicionário da revisão 29. O documento 153 foi lido por meio do que o dicionário e o documento 14 dizem dele.
- **A leitura do dicionário truncou** algumas descrições longas; por isso as colunas novas que tocam descrições existentes (`Mov_Credito_Aplicacao_Tributo`, `Mov_Credito_Fiscal`) devem ser relidas na consolidação.
- **Os valores legais da carga** (0,33%, 20%, 1%, 60 dias, R$ 3,6 milhões, 20%) saíram do texto; o contador valida a carga inteira. O limite do produtor rural para 2027 e a CBS de 2027 **não estão** no que li.
- **O art. 6º, as multas da LC 227 (arts. 341-A a 341-H), o B1, o B2, o B3 e o B5** não estão neste documento.
- **Nenhum campo deste documento foi visto por você.** Os nomes, as listas e as leituras são meus até você responder.


## Anexo A. Carga provisória de `Cad_Regra_Fato_Gerador` (12 linhas)

Todas com `Aplica_Ibs` e `Aplica_Cbs` verdadeiros, `Situacao_Dado = provisorio` e vigência a partir de 01/01/2026 (a LC 227 vale desde 13/01/2026, e a regra do art. 10 já existia). A importação de serviço não tem linha própria (capítulo 3). O imóvel fica em `Cad_Regime_Geral_Imobiliario`.

| Nº | Hipótese | Momento | `Fonte_Data` | `Fonte_Data_Subsidiaria` | `Origem_Regra` | Fundamento |
|---|---|---|---|---|---|---|
| 1 | `bem_material` | `entrega_disponibilizacao` | `data_previsao_entrega` | `data_emissao_documento` | `lc_e_decreto` | LC, art. 10, caput; Decreto, art. 11, § 1º, I e §§ 8º e 9º |
| 2 | `bem_imaterial_direito` | `ato_de_cessao` | `data_ato` |  | `decreto` | Decreto, art. 11, § 1º, II (a LC não traz) |
| 3 | `transporte_inicio_pais` | `inicio_transporte` | `data_inicio_transporte` |  | `lc_e_decreto` | LC, art. 10, § 1º, I; Decreto, art. 11, § 1º, III |
| 4 | `transporte_carga_inicio_exterior` | `termino_transporte` | `data_termino_transporte` |  | `lc_e_decreto` | LC, art. 10, § 1º, II; Decreto, art. 11, § 1º, IV |
| 5 | `servico_demais` | `termino_servico` | `data_termino_servico` |  | `lc_e_decreto` | LC, art. 10, § 1º, III; Decreto, art. 11, § 1º, V |
| 6 | `bem_sem_documento_idoneo` | `constatacao` | `data_constatacao` |  | `lc_e_decreto` | LC, art. 10, § 1º, IV; Decreto, art. 11, § 1º, VI. É lançamento de ofício, fora do ERP; a linha existe para o catálogo ficar completo |
| 7 | `aquisicao_leilao_licitacao` | `aquisicao` | `data_aquisicao` |  | `lc_e_decreto` | LC, art. 10, § 1º, V; Decreto, art. 11, § 1º, VII |
| 8 | `compra_ente_publico` | `pagamento` | `data_pagamento` |  | `lc_e_decreto` | LC, art. 10, § 2º; Decreto, art. 11, § 2º e art. 439, § 6º |
| 9 | `execucao_continuada` | `primeira_entre_exigibilidade_e_pagamento` | `data_emissao_fatura` (conforme `Criterio_Exigibilidade`) | `data_pagamento` | `lc_e_decreto` | LC, art. 3º, § 3º e art. 10, § 3º (LC 227); Decreto, art. 11, §§ 3º e 4º. O ERP toma a menor das duas datas; `Criterio_Exigibilidade` = `a_definir` |
| 10 | `importacao_bem_despacho_consumo` | `liberacao_despacho_consumo` | `data_liberacao_aduaneira` |  | `lc_e_decreto` | LC, arts. 65 e 67; Decreto, arts. 75 e 78 |
| 11 | `importacao_bem_admissao_temporaria` | `liberacao_admissao_temporaria` | `data_liberacao_aduaneira` |  | `lc_e_decreto` | LC, arts. 65 e 67; Decreto, arts. 75 e 78 |
| 12 | `importacao_bem_lancamento_credito` | `lancamento_credito_tributario` | `data_ato` (a do lançamento) |  | `lc_e_decreto` | LC, arts. 65 e 67; Decreto, arts. 75 e 78 (bagagem, extravio, sem declaração) |

## Anexo B. Carga provisória de `Cad_Cbs_Ajuste_Efeito_Regra` (21 linhas)

Tipo vazio vale para devolução, cancelamento e correção de erro, e a linha com tipo preenchido vence a de tipo vazio. Todas com `Situacao_Dado = provisorio`. As linhas 16 a 21 (correção de erro) só têm o lado do fornecedor; o adquirente usa as linhas 1 a 3. A Q157-C5 confirma isso com o contador.

| Nº | `ID_Tipo_Ajuste` | Lado | Gerou crédito | `Parcela` | Modalidade | `Efeito` | Ordem | Fundamento | `Origem_Regra` |
|---|---|---|---|---|---|---|---|---|---|
| 1 | vazio | adquirente | sim | `credito_a_apropriar` | qualquer | `estorno_credito_a_apropriar` | 1 | Decreto, art. 57, § 2º, I | `lc_e_decreto` |
| 2 | vazio | adquirente | sim | `credito_apropriado_nao_utilizado` | qualquer | `estorno_credito_apropriado_nao_utilizado` | 2 | Decreto, art. 57, § 2º, I | `lc_e_decreto` |
| 3 | vazio | adquirente | sim | `credito_utilizado` | qualquer | `debito_por_credito_utilizado` | 3 | Decreto, art. 57, § 2º, I | `lc_e_decreto` |
| 4 | vazio | fornecedor | sim | `debito_nao_extinto` | qualquer | `estorno_debito_nao_extinto` | 1 | Decreto, art. 57, § 2º, II | `lc_e_decreto` |
| 5 | vazio | fornecedor | sim | `debito_extinto` | `split_payment` | `transferencia_em_dinheiro` | 2 | Decreto, art. 57, § 2º, II (art. 26, III) | `lc_e_decreto` |
| 6 | vazio | fornecedor | sim | `debito_extinto` | `compensacao` | `restabelecimento_credito` | 2 | Decreto, art. 57, § 2º, II (art. 26, I) | `lc_e_decreto` |
| 7 | vazio | fornecedor | sim | `debito_extinto` | `pcont` | `apropriacao_credito` | 2 | Decreto, art. 57, § 2º, II (art. 26, II) | `lc_e_decreto` |
| 8 | vazio | fornecedor | sim | `debito_extinto` | `responsavel` | `apropriacao_credito` | 2 | Decreto, art. 57, § 2º, II (art. 26, V) | `lc_e_decreto` |
| 9 | vazio | fornecedor | sim | `debito_extinto` | `rad` | `transferencia_em_dinheiro` | 2 | Decreto, art. 57, § 2º, II (art. 26, IV (art. 487)) | `lc_e_decreto` |
| 10 | vazio | fornecedor | não | `debito_nao_extinto` | qualquer | `estorno_debito_nao_extinto` | 1 | Decreto, art. 57, § 3º | `lc_e_decreto` |
| 11 | vazio | fornecedor | não | `debito_extinto` | `split_payment` | `transferencia_em_dinheiro` | 2 | Decreto, art. 57, § 3º (art. 26, III); condição do art. 38, II | `lc_e_decreto` |
| 12 | vazio | fornecedor | não | `debito_extinto` | `compensacao` | `restabelecimento_credito` | 2 | Decreto, art. 57, § 3º (art. 26, I); condição do art. 38, II | `lc_e_decreto` |
| 13 | vazio | fornecedor | não | `debito_extinto` | `pcont` | `apropriacao_credito` | 2 | Decreto, art. 57, § 3º (art. 26, II); condição do art. 38, II | `lc_e_decreto` |
| 14 | vazio | fornecedor | não | `debito_extinto` | `responsavel` | `apropriacao_credito` | 2 | Decreto, art. 57, § 3º (art. 26, V); condição do art. 38, II | `lc_e_decreto` |
| 15 | vazio | fornecedor | não | `debito_extinto` | `rad` | `transferencia_em_dinheiro` | 2 | Decreto, art. 57, § 3º (art. 26, IV (art. 487)); condição do art. 38, II | `lc_e_decreto` |
| 16 | `correcao_erro` | fornecedor | sim | `debito_nao_extinto` | qualquer | `estorno_debito_nao_extinto` | 1 | Decreto, arts. 59 e 61 | `decreto` |
| 17 | `correcao_erro` | fornecedor | sim | `debito_extinto` | `compensacao` | `restabelecimento_credito` | 2 | Decreto, art. 59 (compensação) | `decreto` |
| 18 | `correcao_erro` | fornecedor | sim | `debito_extinto` | `split_payment` | `apropriacao_credito` | 2 | Decreto, art. 59 (demais modalidades, sem transferência em dinheiro) | `decreto` |
| 19 | `correcao_erro` | fornecedor | sim | `debito_extinto` | `rad` | `apropriacao_credito` | 2 | Decreto, art. 59 (demais modalidades, sem transferência em dinheiro) | `decreto` |
| 20 | `correcao_erro` | fornecedor | sim | `debito_extinto` | `pcont` | `apropriacao_credito` | 2 | Decreto, art. 59 (demais modalidades, sem transferência em dinheiro) | `decreto` |
| 21 | `correcao_erro` | fornecedor | sim | `debito_extinto` | `responsavel` | `apropriacao_credito` | 2 | Decreto, art. 59 (demais modalidades, sem transferência em dinheiro) | `decreto` |

## Anexo C. Carga provisória de `Cad_Acrescimo_Legal_Hipotese` (28 linhas)

Dos 32 dispositivos do Decreto que citam acréscimos, ficam fora quatro que não são hipótese de incidência (art. 24, responsabilidade; art. 51, vedação de crédito sobre os acréscimos; art. 53, I, compensação; art. 227, § 2º, responsabilidade solidária); os arts. 572 e 574, parágrafo único, são booleanos de `Cad_Acrescimo_Legal_Cbs`. "A conferir" quer dizer que o artigo da LC não foi verificado. A faixa "multa e juros" (**M+J**) é o art. 27, § 2º. Os booleanos `Aplica_Multa`, `Aplica_Juros` e `Aplica_Limite_Multa` ficam verdadeiros na faixa M+J (o limite só se há multa), `Aplica_Juros` na faixa só Selic, e vazios nas faixas genéricas e no afastamento. Todas com `Situacao_Dado = provisorio`.

| Nº | Código | Decreto, art. | Assunto | Faixa | Termo inicial | LC |
|---|---|---|---|---|---|---|
| 1 | `local_operacao_informado_errado` | 12, § 6º | Local da operação: o adquirente informou errado | `acrescimos_genericos` | `nao_definido_no_texto` | LC, art. 11, § 6º |
| 2 | `plataforma_pagamento_fornecedor` | 20, § 11 | Plataforma digital que emite em 30 dias e paga: multa e juros só do fornecedor | `multa_e_juros_art_27` | `nao_definido_no_texto` | LC, art. 22, § 14 |
| 3 | `responsavel_pagamento` | 37 | Responsável paga "no que couber" o art. 27 | `multa_e_juros_art_27` | `vencimento_do_debito` | LC, art. 37 |
| 4 | `estorno_credito_periodo_anterior` | 44, § 2º | Estorno de crédito de período anterior (§§ 2º a 4º, sem o § 5º) | `multa_e_juros_art_27` | `apropriacao_indevida_ou_exigibilidade` | LC, art. 45, § 2º |
| 5 | `exportacao_servico_sem_exportar_bem` | 92, § 4º | Exportação de serviço sem exportar o bem | `multa_e_juros_art_27` | `data_operacao` | LC, art. 80, § 4º |
| 6 | `exportacao_nao_comprovada` | 96, § 5º | Exportação não comprovada no prazo | `acrescimos_genericos` | `nao_definido_no_texto` | a conferir |
| 7 | `comercial_exportadora_pagamento_espontaneo` | 97, § 8º | Comercial exportadora: pagamento espontâneo | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 82, § 7º |
| 8 | `agropecuario_in_natura_180_dias` | 99, § 1º | Produto agropecuário in natura, 180 dias | `multa_e_juros_art_27` | `emissao_documento_fiscal` | LC, art. 82, § 12 |
| 9 | `deposito_alfandegado_certificado` | 157, § 1º | Depósito alfandegado certificado | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 29, § 2º (citado) |
| 10 | `admissao_temporaria_pagamento_apos_prazo` | 160, § 2º | Admissão temporária, pagamento depois do prazo (só Selic, "sem prejuízo dos demais") | `somente_juros_selic` | `vencimento_do_debito` | LC, art. 89, § 2º |
| 11 | `drawback_compromisso_nao_cumprido` | 161, § 9º | Drawback: compromissos não cumpridos | `acrescimos_genericos` | `nao_definido_no_texto` | a conferir |
| 12 | `drawback_destinacao_interna` | 161, § 17 | Drawback: destinação interna 30 dias depois do prazo | `multa_e_juros_art_27` | `nao_definido_no_texto` | LC, art. 90, § 5º |
| 13 | `repetro_destinacao_tres_anos` | 164, §§ 11 e 12 | Repetro: destinação em três anos | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 93, §§ 3º e 7º (o § 7º diz "multa de mora e Selic") |
| 14 | `descumprimento_regime_aduaneiro_especial` | 167 | Descumprimento de regime aduaneiro especial | `acrescimos_genericos` | `liberacao_declaracao_admissao_ou_registro_exportacao` | a conferir |
| 15 | `zpe_uso_em_desacordo` | 179, § 3º | ZPE: uso em desacordo | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 99, § 3º |
| 16 | `zpe_venda_mercado_interno` | 181, I e II | ZPE: venda no mercado interno | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 101 (diz "multa de mora e Selic") |
| 17 | `reporto_transferencia_cinco_anos` | 186, § 3º | Reporto: transferência de bens em cinco anos | `multa_e_juros_art_27` | `nao_definido_no_texto` | LC, art. 105, § 3º |
| 18 | `reidi_bem_nao_utilizado` | 187, § 3º | Reidi: bem não usado ou incorporado | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 106, § 3º |
| 19 | `renaval_descumprimento` | 193, § 1º | Renaval | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 107, § 3º |
| 20 | `bens_capital_sem_ativo_imobilizado` | 196, § 2º | Bens de capital (Anexo IV) sem ativo imobilizado | `multa_e_juros_art_27` | `fato_gerador` | LC, art. 109, § 3º |
| 21 | `automovel_pcd_alienado_antes_prazo` | 231, § 1º | Automóvel de pessoa com deficiência alienado antes do prazo | `acrescimos_genericos` | `nao_definido_no_texto` | LC, art. 155, § 1º |
| 22 | `redutor_ajuste_estimado_diferenca` | 375, § 12, I | Redutor de ajuste estimado: diferença a pagar | `acrescimos_genericos` | `nao_definido_no_texto` | a conferir |
| 23 | `consulta_resposta_pagamento_15_dias` | 446, parágrafo único | Tributo pago conforme resposta de consulta (afasta juros e penalidade, 15 dias) | `afasta_acrescimos` | `nao_se_aplica` | LC, art. 323-C (a conferir) |
| 24 | `credito_presumido_cancelamento_habilitacao` | 526, § 1º e 527, II | Crédito presumido devolvido por cancelamento de habilitação (juros "como nos tributos federais") | `acrescimos_genericos` | `fato_gerador` | LC, art. 315, § 2º |
| 25 | `zfm_importado_remetido_para_fora` | 528, § 3º | ZFM: bem importado remetido para fora | `multa_e_juros_art_27` | `emissao_documento_fiscal` | LC, arts. 443 e 445 |
| 26 | `zfm_nao_internamento_120_dias` | 529, § 6º | ZFM: não internamento em 120 dias | `multa_e_juros_art_27` | `nao_definido_no_texto` | LC, arts. 443 e 445 |
| 27 | `alc_importado_remetido_para_fora` | 536, § 3º | Área de livre comércio: bem importado remetido para fora | `multa_e_juros_art_27` | `emissao_documento_fiscal` | LC, arts. 461 e 463 |
| 28 | `alc_nao_internamento` | 537, § 6º | Área de livre comércio: não internamento | `multa_e_juros_art_27` | `nao_definido_no_texto` | LC, arts. 461 e 463 |

## Anexo D. Matriz de cobertura: dispositivo por dispositivo

"Gancho" quer dizer que o dispositivo espera regulamento ou ato e só tem coluna ou linha preparada.

| Dispositivo | O que diz | Onde fica |
|---|---|---|
| LC, art. 10, caput e § 1º | Momento por tipo de operação | `Cad_Regra_Fato_Gerador` (linhas 1 a 8) |
| LC, art. 10, § 3º (LC 227) | Execução continuada: primeira entre exigibilidade e pagamento | Linha 9; `Data_Exigibilidade`; `Criterio_Exigibilidade` |
| LC, art. 10, § 4º, I, a, 2 (LC 227) | Alíquota da antecipação: a menor data | `Criterio_Data_Aliquota` |
| LC, art. 10, § 4º, II, c (LC 227) | Excesso: pagamento a maior | `Adquirente_Tomou_Credito`, `ID_Perdcomp`; correção de texto do documento 153 |
| LC, art. 10, § 5º (LC 227) | Distrato: regras do cancelamento | `Mov_Cbs_Ajuste_Operacao` (tipo `cancelamento`) ligado a `Mov_Credito_Ajuste_Documento` |
| LC, art. 10, § 6º (LC 227) | Crédito do adquirente na extinção do débito | Pergunta Q157-E3 à equipe |
| LC, art. 10, § 7º (LC 227) | Regra dos 5 dias | **Gancho**: `Prazo_Maximo_Dias_Ate_Fornecimento` e `Periodo_Debito_Antecipacao`, sem carga |
| Decreto, art. 11, §§ 1º, 3º, 4º, 8º e 9º | Fornecimento, exigibilidade, data prevista | `Origem_Regra = decreto` na carga; `Fonte_Data` e `Criterio_Data_Fato_Gerador` |
| Decreto, art. 27 (LC, art. 29) | Multa de mora e juros | `Cad_Acrescimo_Legal_Cbs`, `Cad_Acrescimo_Legal_Hipotese` |
| LC, art. 29, § 5º (LC 227) | Juros sobre multa punitiva | `Juros_Incidem_Sobre_Multa_Punitiva` |
| Decreto, art. 57 (LC, art. 47, §§ 8º, 12 e 13) | Devolução e cancelamento | Três entidades do ajuste; matriz de 21 linhas |
| Decreto, arts. 59 e 61 | Erro de documento com redução da CBS | `correcao_erro`; linhas 16 a 21; aceite do adquirente |
| Decreto, art. 38 | Pagamento a maior e condição do encargo | `Condicao_Art_38`; `Adquirente_Tomou_Credito` |
| Decreto, art. 44, §§ 1º e 2º | Ajustes na apuração e estorno de período anterior | `Competencia_Apuracao` do efeito; hipótese de acréscimo 4 |
| Decreto, art. 364, §§ 7º a 10 (LC, arts. 255 e 256) | Valor de mercado da locação | `Cad_Valor_Mercado_Locacao_Parametro` (**gancho**: carga vazia até o ato conjunto); `Mov_Imovel_Valor_Referencia` |
| Decreto, art. 363, § 3º | Imóvel não oneroso | `Momento_Fato_Gerador_Nao_Oneroso` |
| LC, arts. 343 a 348; Decreto, arts. 464, 465, 582 a 585 | Transição de 2026 e redução de 0,1 ponto | `Mov_Cbs_Transicao_2026_Periodo`; parâmetros do calendário; `Reducao_Transicao_Pontos` |
| LC, art. 348, §§ 3º e 4º (LC 227) | Suprimento de omissão em 2026 | Quatro colunas em `Mov_Auto_Infracao` |
| LC, art. 341-G, § 5º, III (LC 227) | Tributo de referência de 6% e 12% em 2026 | **Gancho**: fora até a Q157-13 |
| Decreto, art. 134 | Entrega do arquivo ao adquirente | `Mov_Documento_Fiscal_Entrega_Xml`; quatro colunas por modelo; prazo vazio |
| Decreto, arts. 104 a 108 | Cadastro, domicílio principal, venda e encerramento | `Mov_Filial_Evento_Cadastral`; `Eh_Domicilio_Principal`; vencimento `comunicacao_cadastral` |
| Decreto, art. 105, § 4º-A e art. 115, § 3º (Decreto 13.075) | Início da inscrição e da emissão da pessoa física | Quatro linhas de calendário; `Cad_Qualificacao_Cbs_Inicio_Obrigacao` |
| Decreto, art. 239 (LC, arts. 164 a 167) | Limite do produtor rural | `Cad_Produtor_Rural_Parametro_Cbs` |
| LC, art. 59, § 5º; art. 60, § 7º; art. 58, §§ 4º e 5º (LC 227) | DTE unificado, documentos consolidados, integração | Sem mudança neste documento |

# Origem: documento 158

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho do B3: compras governamentais e Zona Franca de Manaus e áreas de livre comércio — Documento 158

*Quarto dos seis desenhos que você liberou com o reenvio da LC 214, da LC 227 e do Decreto 12.955 (Q161-4), na ordem que você escolheu (156, 157, 150, 158, 159 e 160). Responde à fila do B3 do documento 94. **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar". Você enviou o MCASP (11ª edição) para ajudar; a seção 3.2 diz o que ele muda e o que não muda.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O B3 do documento 94 reunia dez nomes: o redutor e a regra das compras governamentais e, para a Zona Franca de Manaus (ZFM) e as áreas de livre comércio (ALC), a regra, o produto, o cronograma, a área e seus municípios, o internamento, a importação com suspensão e as ocorrências da Suframa, mais o saldo e a expiração do crédito presumido. Antes de desenhar, conferi o que o dicionário já tem. **Já existem** o grupo de compra governamental na nota (`Mov_Nota_Fiscal_Saida_Compra_Governamental`), o número do processo Suframa por item, o código de tipo de crédito presumido da ZFM, o crédito por item (`Mov_Credito_Presumido_Zfm`), o calendário de transição, as inscrições (inclusive a da Suframa em `Cad_Participante_Inscricao`), a habilitação em regime especial e as quatro hipóteses de acréscimo da ZFM e das ALC (doc. 157, nº 25 a 28). Por isso o documento desenha **só o que falta**.

O desenho acrescenta **10 entidades novas (155 campos)** e altera **5 existentes**, com **9 campos novos**, mais **20 valores de domínio** em `Cad_Classe_Sistema` (seção 6). Tudo na Contabilidade & Fiscal.

| Parte | O que a lei diz | O que o dicionário já tinha | O que este documento acrescenta |
|---|---|---|---|
| **Compras governamentais** (LC, arts. 370 a 372 e 472 a 473; Decreto, arts. 439 a 443 e 601) | O produto da CBS e do IBS vai ao ente contratante: as alíquotas dos outros entes vão a zero e a do ente comprador sobe à soma; o redutor do Senado reduz as alíquotas; há janelas de transição de 2026 a 2033 | O grupo na nota (tipo de ente, redutor, tipo de operação) e o fato gerador no pagamento (doc. 157) | `Cad_Regra_Compra_Governamental` (42 linhas: 6 tipos de ente em 7 janelas), duas marcas na nota (presencial e dispensa de licitação), o redutor como parâmetro do calendário |
| **ZFM e ALC: cadastro** (LC, arts. 440, 442, 458 a 460; Decreto, arts. 433 a 437) | Habilitação por inscrição na Suframa (comércio e serviços) ou com projeto técnico-econômico aprovado (indústria); sete áreas | Inscrição Suframa no cadastro do participante; habilitação em regime especial | `Cad_Area_Incentivada` (7) e seus municípios (12), `Cad_Habilitacao_Suframa`, `Cad_Habilitacao_Suframa_Produto`, `Mov_Habilitacao_Suframa_Ocorrencia` |
| **ZFM e ALC: benefícios** (LC, arts. 443 a 455 e 461 a 468; Decreto, arts. 528 a 542) | Alíquota zero na venda para a área, suspensão na importação, créditos presumidos de IBS e de CBS, IBS de 70% na entrada, fator de transição de 2029 a 2032 | Crédito por item e a série do fator no calendário | `Cad_Zfm_Alc_Regra` (23 linhas), `Mov_Zfm_Credito_Ibs_Periodo` e a extensão do crédito por item para aquisição e importação |
| **ZFM e ALC: controle** (Decreto, arts. 543 a 550) | Internamento em 120 dias (210 com prorrogação), evento da Suframa, desembaraço no destino; suspensão de 48 meses na importação, com conversão em isenção | Hipóteses de acréscimo 25 a 28 | `Mov_Zfm_Alc_Internamento` e `Mov_Zfm_Alc_Importacao_Suspensao` |

**Oito achados que você precisa ler.**

1. **A numeração do Decreto não é a da LC, e o Decreto só trata da CBS.** Compras: LC, arts. 472 e 473 = Decreto, arts. 442 e 439. ZFM: LC, arts. 443 a 452 = Decreto, arts. 528 a 533. ALC: LC, arts. 461 a 468 = Decreto, arts. 536 a 540. Tudo o que é IBS (a alíquota zero do IBS, os créditos de IBS, a incidência de 70%) está **só na LC**: o regulamento do IBS, do Comitê Gestor, não está no Project. Cito sempre os dois e marco `so_lc` onde só a LC fala.
2. **O fator de transição do art. 474 da LC vale só para três créditos** (os dos arts. 447, 449 e 465, de 7,5% e 13,5%), e não para os créditos da produção (arts. 450 e 467). O dicionário ligava `percentual_credito_zfm` (100% até 2028; 90%, 80%, 70% e 60% de 2029 a 2032; 100% em 2033) ao crédito da produção, `Mov_Credito_Presumido_Zfm`. Isso reduziria por engano o crédito da indústria incentivada. Corrijo o texto e passo o fator para os créditos de aquisição (seção 5.5).
3. **O dicionário não tinha o crédito de aquisição nem o de importação para revenda.** `Mov_Credito_Presumido_Zfm` nasce de uma nota de **saída** de estabelecimento aprovado. Os créditos dos arts. 444, 447, 449, 462 e 465 nascem na **entrada** do adquirente habilitado. Estendo a entidade com a origem do crédito e o item de entrada, e ligo cada crédito a `Mov_Credito_Fiscal`, que já guarda a data de apropriação e o último dia de uso (os cinco anos dos arts. 452 e 468, parágrafo único). É o "saldo e expiração" que o documento 94 pedia.
4. **O crédito de IBS da produção (LC, art. 450, §§ 1º e 6º) não é por nota.** O percentual (55%, 75%, 90,25% ou 100%) incide sobre o **saldo devedor do IBS do período**, por grupo de percentual, e a LC 227 acrescentou a transferência de até três dias úteis para o saldo a recuperar. Um valor por item de nota estaria errado. Criei `Mov_Zfm_Credito_Ibs_Periodo` (por empresa, competência e percentual) e deixei o valor por item só para a CBS. O IBS depende do Comitê Gestor, e todo esse desenho é provisório (Q158-9).
5. **A CBS das compras governamentais não segue a mesma janela do IBS.** A LC (art. 372) manda o regime de destinação ao ente comprador valer para o **IBS desde 2027** e para a **CBS só em proporções de 10%, 20%, 30% e 40% de 2029 a 2032, e por inteiro a partir de 2033** (de 2027 a 2028 a CBS fica fora). O Decreto (art. 441, §§ 1º e 2º) repete as janelas, mas só para Estados e Municípios; a LC não distingue o ente. A carga segue a LC para todos os entes e pergunto ao contador (Q158-C1). Com a CBS parcial, a soma que sobe para o ente comprador precisa de uma leitura minha (Q158-C2; exemplo na seção 3.4).
6. **O redutor das compras governamentais não tinha onde morar.** O documento 94 previa `Cad_Redutor_Compra_Governamental`, mas o redutor é um número por ano fixado por **resolução do Senado** no ano anterior (Decreto, art. 601, § 1º): cabe no calendário de transição, que já guarda séries anuais com vigência. Não criei tabela. **A carga fica sem valor**: a Resolução ainda não consta dos documentos que tenho, e uma proposta do TCU (44,16% para 2027, com CBS de 11,3%) só chegou por fonte secundária e depende do Senado. O Motor avisa quando falta (Q158-2).
7. **O texto do grupo da nota cita o artigo errado.** `Percentual_Redutor` diz "art. 473 da LC 214", mas o redutor é do **art. 472**; o art. 473 é a destinação do produto. É correção de texto, sem campo novo.
8. **O MCASP não muda o desenho.** A 11ª edição (e as portarias que a aprovam) trata do lado do ente comprador (empenho, liquidação, pagamento e a contabilidade patrimonial); **não há CBS nem IBS nela**. O desenho aqui é do lado do **fornecedor** (quem emite a nota). O lado comprador fica fora até haver cliente ente público (D-N68; Q158-12).

## 2. Regras que segui

Valem as dos documentos 156, 157 e 150 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória com `Situacao_Dado = provisorio` até o contador validar; o ERP avisa e nunca bloqueia; nomes em português com sublinhado; prefixo `Valor_` só em número, referência, texto e enumeração; o que se deriva não se guarda). Mais estas:

1. **Cito sempre "LC, art. X" e "Decreto, art. Y".** Onde só a LC fala, a linha traz `so_lc`.
2. **Mestre só onde outra tabela aponta para a versão aplicada.** Por isso são mestres a regra de compra governamental, a área incentivada e a regra de ZFM e ALC; as demais tabelas de cadastro usam janela de vigência.
3. **O ERP só registra.** O internamento, a suspensão e o crédito não bloqueiam a emissão da nota; o ERP calcula prazos, avisa e guarda o que o Fisco, a Suframa e o usuário informam. O valor oficial do IBS é o do Comitê Gestor.
4. **Guardo o valor calculado só onde uma mudança de vigência reescreveria a história** (prazo do internamento, saldo devedor e crédito do período). O resto sai de cálculo.
5. **Uma leitura minha é sempre dita como minha** e vai ao contador; a carga sai provisória.

## 3. Compras governamentais (LC, arts. 370 a 372 e 472 a 473; Decreto, arts. 439 a 443 e 601)

### 3.1 O que o texto pede

1. **Destinação do produto** (LC, art. 473; Decreto, art. 439). Nas aquisições da administração direta, das autarquias e das fundações, a arrecadação do IBS e da CBS vai por inteiro ao ente contratante. A União zera o IBS dos outros entes e sobe a CBS à soma de IBS e CBS; o Estado zera a CBS e o IBS municipal e sobe o IBS estadual; o Município zera a CBS e o IBS estadual e sobe o IBS municipal; o Distrito Federal zera a CBS e sobe o IBS distrital. Tudo depois do redutor do art. 472.
2. **Exceção** (LC, art. 473, § 2º; Decreto, art. 439, § 2º): não vale para a aquisição que, **ao mesmo tempo**, é presencial e dispensada de licitação.
3. **Consórcio público** (LC, art. 473, § 4º; Decreto, art. 439, § 3º): equipara-se ao município da sede, o documento sai em nome do consórcio e a arrecadação vai aos entes integrantes na proporção do financiamento, que o consórcio informa ao CGIBS. O Comitê Gestor do IBS recebe o mesmo tratamento (LC, art. 473, § 6º; Decreto, art. 439, § 5º).
4. **Importação** do ente, direta ou por conta e ordem, segue o mesmo regime (LC, art. 473, § 3º; Decreto, art. 440).
5. **Fato gerador no pagamento** (Decreto, art. 439, § 6º), já desenhado no documento 157 (`compra_ente_publico`).
6. **Redutor** (LC, art. 472; Decreto, arts. 442, 443 e 601). Desde 01/01/2027 as alíquotas caem de modo uniforme na proporção do redutor fixado por resolução do Senado, no ano anterior, até 2033; de 2034 em diante vale o nível de 2033. Não vale para a compra presencial dispensada de licitação, para a sujeita a alíquota nacionalmente uniforme e para a do Simples Nacional ou do MEI (LC, art. 472, parágrafo único; Decreto, art. 442, § 1º). O edital deve considerar o redutor na formação de preços (Decreto, art. 442, § 2º).
7. **Transição** (LC, art. 372; Decreto, art. 441). Em 2026 o regime não vale. A partir de 2027 vale por inteiro para o IBS. Para a CBS, não vale de 2027 a 2028, vale em 10%, 20%, 30% e 40% de 2029 a 2032 e por inteiro desde 2033.

### 3.2 O que o dicionário já tem

`Mov_Nota_Fiscal_Saida_Compra_Governamental` guarda o tipo de ente, o redutor e o tipo de operação (1 a 4) na nota emitida, na recebida e na NF-e ABI. O documento 157 deu o fato gerador no pagamento. **Falta** a regra por tipo de ente e janela, as duas marcas que ligam e desligam a exceção da compra presencial dispensada, e o lugar do percentual do redutor.

**O MCASP.** A 11ª edição, a síntese das alterações e as portarias (STN/MF 2.016/2024; conjuntas STN/SRPC 25 e STN/SOF 26, com a retificação) tratam do plano de contas aplicado ao setor público, do empenho e do pagamento. Procurei CBS e IBS e não há. O que aproveito: o pagamento é o marco do fato gerador (já adotado) e o ente comprador é a administração direta, autarquia ou fundação. O restante é do lado comprador.

### 3.3 Desenho

1. **Uma regra por tipo de ente e janela** (`Cad_Regra_Compra_Governamental`): se a destinação da CBS e a do IBS valem, a proporção da CBS, qual tributo recebe a soma, quais alíquotas vão a zero, se o redutor vale e as exceções. O tipo é o `Tipo_Ente` que a nota já traz. A linha vigente na **data do pagamento** decide. São 42 linhas: 6 tipos em 7 janelas (Anexo A.1).
2. **Duas marcas na nota** (`Indicador_Aquisicao_Presencial` e `Indicador_Dispensa_Licitacao`), porque a exceção exige as duas. O Motor lê as duas juntas no critério `aquisicao_presencial_dispensada`.
3. **O redutor é um parâmetro do calendário**: `redutor_compras_governamentais`, uma linha por ano, tipo `percentual`, fundamento "Resolução do Senado, LC art. 370, Decreto art. 601". Sem linha para o ano, o Motor avisa. A nota continua guardando o percentual que foi aplicado (`Percentual_Redutor`).
4. **A soma que sobe para o ente comprador** não é guardada: sai do cálculo (alíquotas do dia, redutor e proporção da CBS). O ERP guarda o que a nota carrega.

### 3.4 Exemplo calculado (leitura provisória; números hipotéticos)

Compra de R$ 100.000,00 por um **Estado**, com pagamento em **2029**. Alíquotas hipotéticas, só para o exemplo: CBS 9%, IBS estadual 17%, IBS municipal 8%; redutor hipotético de 40%. Em 2029 a CBS segue o regime em 10% (LC, art. 372, parágrafo único, I).

| Passo | Cálculo | Resultado |
|---|---|---|
| Alíquotas depois do redutor (LC, art. 472) | CBS 9 × 0,6; IBS estadual 17 × 0,6; IBS municipal 8 × 0,6 | CBS 5,4%; IBS estadual 10,2%; IBS municipal 4,8% |
| Parte da CBS que segue o regime | 5,4% × 10% | 0,54% |
| Alíquota estadual do IBS depois do regime (LC, art. 473, § 1º, II) | IBS estadual + IBS municipal (que vai a zero) + parte da CBS | 15,54% |
| CBS que continua com a União | 5,4% − 0,54% | 4,86% |
| Tributo total | 15,54% do IBS estadual + 4,86% de CBS | R$ 20.400,00 |

O total (R$ 20.400,00) é igual ao que se pagaria sem o regime depois do redutor: o regime só **muda o destinatário** do produto. **Leitura minha**: com a CBS em parte, a soma é IBS + a parte da CBS que segue o regime, e o resto da CBS continua CBS (Q158-C2).

### 3.5 Entidade nova: `Cad_Regra_Compra_Governamental`

A regra de destinação do produto da CBS e do IBS por tipo de ente comprador e por janela de vigência (LC 214, arts. 372, 472 e 473; Decreto 12.955, arts. 439 a 443): quais alíquotas vão a zero, qual tributo recebe a soma, a proporção da CBS que segue o regime na transição, se o redutor se aplica e as exceções (compra presencial dispensada de licitação, alíquota uniforme, Simples e MEI). Uma linha por tipo de ente e período; vale a linha vigente na data do fato gerador (o pagamento, art. 439, § 6º). 42 linhas de carga provisória (Anexo A).

*Tipo: parâmetro com vigência (carga provisória). Mestre: sim. Vigência: sim. Campos: 22.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Regra_Compra_Governamental` | identificador | --- |
| `ID_Regra_Compra_Governamental_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Regra_Compra_Governamental_Versao). A identidade é única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência (Fase 0, seção 2). |
| `Tipo_Ente` | enumeração {uniao, estados, distrito_federal, municipios, consorcio_publico, comite_gestor_ibs} --- identidade | Mesmos valores do grupo da nota (`Mov_Nota_Fiscal_Saida_Compra_Governamental.Tipo_Ente`). Parte da identidade: uma linha vigente por tipo de ente. |
| `Equiparado_A` | enumeração {municipio_sede, consorcio_publico}, opcional | Consórcio público: a aquisição se equipara à do município da sede (LC, art. 473, § 4º, I; Decreto, art. 439, § 3º, I). Comitê Gestor do IBS: recebe o tratamento do consórcio (LC, art. 473, § 6º; Decreto, art. 439, § 5º). Vazio nos demais tipos. |
| `Aplica_Destinacao_Cbs` | booleano | Se, na janela, o regime de destinação da CBS ao ente contratante se aplica (LC, art. 372; Decreto, art. 441). Falso em 2026 e em 2027 e 2028; verdadeiro de 2029 em diante, na proporção de Percentual_Aplicacao_Cbs. |
| `Percentual_Aplicacao_Cbs` | número, opcional | A proporção da CBS que segue o regime na janela: 10, 20, 30 e 40 de 2029 a 2032 (LC, art. 372, parágrafo único; Decreto, art. 441, § 2º) e 100 a partir de 2033. Vazio quando Aplica_Destinacao_Cbs é falso. |
| `Aplica_Destinacao_Ibs` | booleano | Se a destinação integral do IBS se aplica na janela: falso em 2026 e verdadeiro desde 2027 (LC, art. 372, I, a, e II, a). Fonte só a LC; o regulamento do IBS não está no Project. |
| `Tributo_Que_Recebe_O_Total` | enumeração {cbs, ibs_estadual, ibs_municipal, ibs_distrital}, opcional | O tributo cuja alíquota sobe para a soma das alíquotas da CBS e do IBS, depois do redutor (art. 439, § 1º): CBS na União, IBS estadual no estado, IBS municipal no município, IBS distrital no Distrito Federal. |
| `Zera_Cbs` | booleano | A alíquota da CBS vai a zero, na proporção de Percentual_Aplicacao_Cbs (estado, Distrito Federal e município; LC, art. 473, § 1º, II a IV). |
| `Zera_Ibs_Estadual` | booleano | A alíquota estadual do IBS vai a zero (União e município). |
| `Zera_Ibs_Municipal` | booleano | A alíquota municipal do IBS vai a zero (União e estado). |
| `Afasta_Se_Presencial_E_Dispensada` | booleano | Verdadeiro: o regime não se aplica à aquisição que, cumulativamente, é presencial e dispensada de licitação (LC, arts. 472, parágrafo único, I, e 473, § 2º; Decreto, arts. 439, § 2º, e 442, § 1º, I). O Motor lê as duas marcas do grupo da nota. |
| `Aplica_Redutor` | booleano | Se o redutor se aplica na janela: desde 01/01/2027 (LC, art. 472; Decreto, art. 442). O percentual do ano é parâmetro do calendário (`redutor_compras_governamentais`), fixado por resolução do Senado. |
| `Afasta_Redutor_Se_Aliquota_Uniforme` | booleano | Verdadeiro: o redutor não se aplica a aquisição sujeita a alíquota nacionalmente uniforme (LC, art. 472, parágrafo único, II; Decreto, art. 442, § 1º, II). |
| `Afasta_Redutor_Se_Simples_Mei` | booleano | Verdadeiro: o redutor não se aplica a aquisição sujeita ao Simples Nacional ou ao MEI (LC, art. 472, parágrafo único, III; Decreto, art. 442, § 1º, III). |
| `Alcanca_Importacao` | booleano | Verdadeiro: a importação do ente, direta ou por conta e ordem, segue o mesmo regime (LC, art. 473, § 3º; Decreto, art. 440). |
| `Fundamento_Legal` | texto | Artigos da LC e do Decreto que sustentam a linha. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 3.6 Mudanças em entidades existentes (compras governamentais)

| Entidade | Campo | Mudança |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Compra_Governamental` | `ID_Regra_Compra_Governamental` | **Novo.** Referência (Cad_Regra_Compra_Governamental), opcional: a versão da regra aplicada na data do pagamento. |
| `Mov_Nota_Fiscal_Saida_Compra_Governamental` | `Indicador_Aquisicao_Presencial` | **Novo.** Booleano, opcional. Presencial é uma das duas condições da exceção (LC, art. 473, § 2º). |
| `Mov_Nota_Fiscal_Saida_Compra_Governamental` | `Indicador_Dispensa_Licitacao` | **Novo.** Booleano, opcional. A dispensa de licitação é a outra condição. O ERP só registra; quem informa é o usuário. |
| `Mov_Nota_Fiscal_Saida_Compra_Governamental` | `Percentual_Redutor` | **Texto.** O redutor é do art. 472 da LC e dos arts. 442, 443 e 601 do Decreto; o art. 473 é a destinação do produto. O percentual aplicado vem de `redutor_compras_governamentais` no calendário. |
| `Cad_Calendario_Transicao` | parâmetro `redutor_compras_governamentais` | **Novo valor no domínio `parametro_transicao`.** Tipo `percentual`; `Ano` de 2027 a 2033 (de 2034 em diante vale o de 2033, LC, art. 472, II). **Carga vazia** (Q158-2). |

## 4. Zona Franca de Manaus e áreas de livre comércio: cadastro e catálogo de benefícios (LC, arts. 440 a 470; Decreto, arts. 432 a 442 e 528 a 542)

### 4.1 O que o texto pede

| Benefício | LC | Decreto | Mecanismo |
|---|---|---|---|
| Habilitação | 442 (ZFM), 460 (ALC) | 435, 438 | Inscrição na Suframa; indústria incentivada também com projeto técnico-econômico aprovado |
| Suspensão na importação | 443 (ZFM), 461 (ALC) | 528, 536 | CBS e IBS suspensos; vira isenção em 48 meses (consumo, incorporação, depreciação integral ou permanência no ativo); saída para fora antes da conversão obriga a declarar a CBS com acréscimos |
| Crédito de IBS na importação para revenda | 444, 462 | só LC | 50% da alíquota do IBS na importação, deduzido do IBS devido; recolhe com acréscimos se a revenda falhar |
| Alíquota zero na venda para a área | 445, 463 | 529, 537 | Operação originada fora, com bem industrializado nacional, para habilitado em regime regular ou Simples; inscrição citada no documento; internamento em 120 dias |
| IBS de 70% na entrada | 446, 464 | só LC | IBS cobrado do destinatário, com crédito, quando o bem não vai a indústria incentivada |
| Créditos de aquisição | 447, 449, 465 | só LC | 7,5% (Sul e Sudeste, menos ES) ou 13,5% (demais regiões e ES) do valor da operação; 7,5% no intermediário local; fator de 2029 a 2032 (art. 474) |
| Alíquota zero entre indústrias incentivadas | 448 | 530 | Bem intermediário entregue dentro da ZFM |
| Crédito presumido da produção | 450 (ZFM), 467 (ALC) | 531, 539 | IBS: 55%, 75%, 90,25% ou 100% do saldo devedor do período; CBS: 6% (produtos do art. 454 e ALC) ou 2% (demais, ZFM), sobre o valor da operação |
| Alíquota zero na venda dentro da área | 451, 466 | 532, 538 | CBS zero em venda de bem nacional ou serviço físico a destinatário dentro da área |
| Uso do crédito | 452, 468 | 533, 540 | Compensa só o mesmo tributo, sem ressarcimento; extingue em cinco anos da apropriação |
| Bens fora do regime | 441 | 434 | Armas, fumo, bebidas alcoólicas, automóveis, petróleo e derivados, perfumaria (com exceções) |

### 4.2 O que o dicionário já tem e o que falta

Já existem: `Cad_Participante_Inscricao` (inscrição Suframa), `Cad_Habilitacao_Regime_Especial` (titular, número, situação, vigência), `Numero_Processo_Suframa` na nota, `Codigo_Tipo_Credito_Presumido_Zfm` e `Indicador_Zfmalc` na NFS-e, `Mov_Credito_Presumido_Zfm`, os três eventos de que a Suframa participa (`Papel_Autor` = suframa) e as hipóteses de acréscimo 25 a 28. **Faltam**: o catálogo das áreas e dos municípios; o detalhe da habilitação (área, atividade, projeto e produtos); as ocorrências da Suframa; o catálogo dos benefícios com percentual, base, prazo e fonte; e a lista dos bens fora do regime. Esta seção desenha o cadastro; os movimentos ficam na seção 5.

### 4.3 Desenho

1. **A habilitação continua em `Cad_Habilitacao_Regime_Especial`**, com o valor novo `suframa_zfm_alc` no domínio `tipo_regime_especial_federal`. O detalhe da Suframa entra em extensão 1:1 (`Cad_Habilitacao_Suframa`), porque só a minoria das empresas a tem. A inscrição não se repete: aponta para `Cad_Participante_Inscricao`.
2. **O projeto técnico-econômico aprovado decide o crédito** (LC, art. 450: "nos termos do projeto econômico aprovado"). O produto do projeto, com categoria e marca do art. 454, vive em `Cad_Habilitacao_Suframa_Produto`; o percentual vem de `Cad_Zfm_Alc_Regra`.
3. **O catálogo de benefícios é uma tabela só** (`Cad_Zfm_Alc_Regra`), com um domínio aberto de dez tipos (Anexo A.4). Ela substitui `Cad_Regra_Zfm_Alc_Cbs`, `Cad_Zfm_Alc_Produto_Regra` e `Cad_Cronograma_Transicao_Zfm` do documento 94: a série anual do fator já está no calendário.
4. **Bens fora do regime** (LC, art. 441; Decreto, art. 434): lista legal em `Cad_Lista_Legal_Item`, valor novo `zfm_alc_bens_excluidos` em `tipo_lista_legal`, com a exceção do refino por `Eh_Excecao`. **Carga vazia**: a lista de NCM é do contador (Q158-C9).
5. **A ZFM e as ALC têm regras diferentes onde a lei diz.** Só a ZFM tem a alíquota zero entre indústrias, o crédito do intermediário local e o crédito de IBS da produção; a ALC tem o crédito de CBS da produção só de 6%. A coluna `Tipo_Area` e as 23 linhas de carga (Anexo A.5) dizem isso sem código.

### 4.4 Entidade nova: `Cad_Area_Incentivada`

O catálogo das áreas incentivadas: a Zona Franca de Manaus e as seis áreas de livre comércio (Decreto, arts. 433 e 437; LC, arts. 440 e 459). É mestre porque a habilitação, o internamento e a suspensão da importação apontam para a área. Carga provisória de 7 linhas (Anexo A).

*Tipo: cadastro com vigência (mestre; carga provisória). Mestre: sim. Vigência: sim. Campos: 14.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Area_Incentivada` | identificador | --- |
| `ID_Area_Incentivada_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Area_Incentivada_Versao). |
| `Codigo_Area` | código (até 30) --- identidade | ZFM, ALC-TABATINGA, ALC-GUAJARA-MIRIM, ALC-BOA-VISTA-BONFIM, ALC-MACAPA-SANTANA, ALC-BRASILEIA-EPITACIOLANDIA e ALC-CRUZEIRO-DO-SUL. |
| `Nome` | texto | Nome da área como na lei. |
| `Tipo_Area` | enumeração {zfm, alc} | Decide quais benefícios valem (Cad_Zfm_Alc_Regra.Tipo_Area). |
| `ID_Estado` | referência (Cad_Estado) | O estado da área (cada área de livre comércio fica num só estado). |
| `Norma_Criacao` | texto, opcional | A lei ou o decreto que criou ou regulamentou a área (art. 437). |
| `Data_Fim_Beneficios` | data, opcional | Último dia dos benefícios (art. 92-A do ADCT; Decreto, arts. 432 e 436). A carga traz 31/12/2073, provisório (leitura do documento 10, seção 9). |
| `Fundamento_Legal` | texto | Artigo que lista a área. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 4.5 Entidade nova: `Cad_Area_Incentivada_Municipio`

Os municípios de cada área incentivada, com vigência. A Zona Franca de Manaus compreende parte de Manaus, Rio Preto da Eva e Itacoatiara (art. 433, I); cada área de livre comércio traz os seus. Serve ao Motor para decidir se o endereço do destinatário está dentro da área. Tabela de janela de vigência, sem identidade separada. Carga provisória de 12 linhas.

*Tipo: cadastro com janela de vigência (carga provisória). Mestre: não. Vigência: sim. Campos: 10.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Area_Incentivada_Municipio` | identificador | --- |
| `ID_Area_Incentivada` | referência (Cad_Area_Incentivada) --- identidade | A área. |
| `ID_Municipio` | referência (Cad_Municipio) --- identidade | O município. |
| `Eh_Parcial` | booleano | Verdadeiro quando só parte do município está na área (os três da Zona Franca de Manaus). O endereço dentro da parte demarcada é dado do usuário (Q158-E2). |
| `Fundamento_Legal` | texto, opcional | Artigo ou lei. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 4.6 Entidade nova: `Cad_Habilitacao_Suframa`

O detalhe de Suframa da habilitação (`Cad_Habilitacao_Regime_Especial`, com o novo valor `suframa_zfm_alc` no domínio `tipo_regime_especial_federal`): a área, a atividade habilitada, o número da inscrição específica que a nota do remetente tem de citar (art. 529, § 2º) e o projeto técnico-econômico da indústria incentivada (art. 435, II). A habilitação em si (titular, número, situação) continua no cadastro que já existe. Tabela de janela de vigência. Carga vazia: cadastro do usuário.

*Tipo: extensão 1:1 com janela de vigência (carga vazia). Mestre: não. Vigência: sim. Campos: 13.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Habilitacao_Suframa` | identificador | --- |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) --- identidade | A habilitação de tipo `suframa_zfm_alc`; o titular é o participante habilitado. |
| `ID_Area_Incentivada` | referência (Cad_Area_Incentivada) | A área em que o contribuinte está estabelecido. |
| `Atividade_Habilitada` | enumeração {comercial_servicos, industria_incentivada} | Inciso I (inscrição) ou inciso II (inscrição mais projeto aprovado) do art. 435 e do art. 438. |
| `ID_Participante_Inscricao` | referência (Cad_Participante_Inscricao) | A inscrição específica no cadastro da Suframa (`Tipo_Inscricao` = suframa), que a nota do remetente leva em campo próprio (Decreto, art. 529, § 2º). O número fica no cadastro de inscrições, e não aqui. |
| `Numero_Projeto_Tecnico_Economico` | código (até 30), opcional | O projeto aprovado pelo Conselho de Administração da Suframa. Obrigatório na indústria incentivada. |
| `Data_Aprovacao_Projeto` | data, opcional | Data da aprovação do projeto. |
| `Situacao_Convalidacao` | enumeração {nao_aplicavel, pendente, convalidado} | Projeto aprovado antes da LC: permanece válido para a CBS, desde que o Conselho o convalide nos prazos do ato conjunto da RFB, da Suframa e do CGIBS (art. 435, § 6º, II; art. 438, § 7º, II). |
| `Data_Convalidacao` | data, opcional | Quando o Conselho convalidou. |
| `Fundamento_Legal` | texto, opcional | --- |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 4.7 Entidade nova: `Cad_Habilitacao_Suframa_Produto`

O produto do projeto técnico-econômico aprovado: a NCM, o processo produtivo básico e a categoria que decide o percentual do crédito presumido (art. 531; LC, art. 450). O crédito é "nos termos do projeto aprovado": o percentual depende do produto da habilitação, e não só da NCM. Tabela de janela de vigência. Carga vazia.

*Tipo: cadastro com janela de vigência (carga vazia). Mestre: não. Vigência: sim. Campos: 11.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Habilitacao_Suframa_Produto` | identificador | --- |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) --- identidade | A habilitação da indústria incentivada. |
| `ID_Classificacao_Mercadoria` | referência (Cad_Classificacao_Mercadoria) --- identidade | A NCM do produto no projeto. |
| `Numero_Ppb` | código (até 30), opcional | O processo produtivo básico do produto (art. 435, § 6º, III). |
| `Categoria_Credito_Ibs` | enumeração {bem_consumo_final, bem_capital, bem_intermediario, informatica_ou_estimulo_cem}, opcional | Grupo do art. 450, § 1º, da LC: 55%, 75%, 90,25% e 100% (informática e produtos com crédito estímulo de ICMS de 100% até 2023). O percentual vem de Cad_Zfm_Alc_Regra. |
| `Eh_Produto_Art_454` | booleano | Verdadeiro: crédito presumido da CBS de 6% (produto do art. 454 da LC); falso: 2% (art. 531, § 1º). A lista dos produtos é divulgada pelo Poder Executivo (art. 454, § 3º). |
| `Eh_Sem_Similar_Nacional` | booleano | Verdadeiro: bem sem similar nacional instalado na ZFM, com o tratamento do art. 455 da LC. |
| `Descricao_No_Projeto` | texto, opcional | O produto como o projeto o descreve. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 4.8 Entidade nova: `Mov_Habilitacao_Suframa_Ocorrencia`

As comunicações da Suframa sobre a habilitação (art. 435, § 7º; art. 438, § 8º): bloqueio da inscrição, suspensão do licenciamento de importação, suspensão ou cancelamento dos incentivos de um bem, incentivo auferido indevidamente e descumprimento do processo produtivo básico ou dos compromissos do projeto. O ERP registra e avisa; a situação da habilitação é mudada pelo usuário.

*Tipo: movimento. Mestre: não. Vigência: não. Campos: 11.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Ocorrencia_Suframa` | identificador | --- |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) | A habilitação alcançada. |
| `Tipo_Ocorrencia` | enumeração {bloqueio_inscricao, suspensao_licenciamento_importacao, suspensao_incentivos_bem, cancelamento_incentivos_bem, incentivo_indevido, descumprimento_ppb_ou_compromissos} | Os seis incisos do § 7º do art. 435 (ZFM) e do § 8º do art. 438 (ALC). |
| `Data_Comunicacao` | data | Quando a Suframa comunicou. |
| `Data_Inicio_Efeito` | data | Início do efeito: as administrações suspendem os incentivos (I a III) ou cancelam (IV). |
| `Data_Fim_Efeito` | data, opcional | Fim da suspensão, na regularização. |
| `ID_Classificacao_Mercadoria` | referência (Cad_Classificacao_Mercadoria), opcional | O bem, nas ocorrências de suspensão e cancelamento dos incentivos do bem. |
| `Numero_Comunicado` | código (até 40), opcional | O número do comunicado ou do ato. |
| `ID_Documento` | referência (Cad_Documento), opcional | O arquivo da comunicação. |
| `Situacao_Ocorrencia` | enumeração {vigente, regularizada, cancelada} | --- |
| `Observacao` | texto, opcional | --- |

### 4.9 Entidade nova: `Cad_Zfm_Alc_Regra`

O catálogo dos benefícios da Zona Franca de Manaus e das áreas de livre comércio: uma linha por benefício e, quando o percentual difere, por categoria do produto ou região de origem. Guarda o tributo, a forma, a base e o percentual, os prazos (comprovação do internamento, prorrogação, conversão da suspensão, retorno, expiração do crédito) e se o fator de transição do art. 474 se aplica. Substitui os nomes `Cad_Regra_Zfm_Alc_Cbs`, `Cad_Zfm_Alc_Produto_Regra` e `Cad_Cronograma_Transicao_Zfm` do documento 94. É mestre porque o crédito, o internamento e a suspensão apontam para a linha aplicada. 23 linhas de carga provisória (Anexo A).

*Tipo: parâmetro com vigência (mestre; carga provisória). Mestre: sim. Vigência: sim. Campos: 27.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Zfm_Alc_Regra` | identificador | --- |
| `ID_Zfm_Alc_Regra_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Zfm_Alc_Regra_Versao). |
| `Codigo_Regra` | código (até 40) --- identidade | Por exemplo ZFM-CRED-IBS-PRODUCAO-CONSUMO-FINAL. |
| `ID_Tipo_Beneficio` | referência (Cad_Classe_Sistema, domínio = beneficio_zfm_alc) | Domínio novo, aberto, com 10 valores (Anexo A). |
| `Tipo_Area` | enumeração {zfm, alc} | A área a que a linha se aplica. |
| `Tributo_Alcancado` | enumeração {cbs, ibs, cbs_e_ibs} | Onde a linha vale para os dois, o IBS vem só da LC (Fonte_Normativa). |
| `Forma_Beneficio` | enumeração {suspensao, aliquota_zero, credito_presumido, incidencia_ibs_entrada} | O mecanismo. |
| `Categoria_Produto` | enumeração {bem_consumo_final, bem_capital, bem_intermediario, informatica_ou_estimulo_cem, produto_art_454, demais_produtos}, opcional | Quando o percentual depende do produto. Casa com Cad_Habilitacao_Suframa_Produto. |
| `Regiao_Origem` | enumeração {sul_sudeste_exceto_es, demais_regioes_e_es}, opcional | Origem do bem nos créditos de aquisição (7,5% e 13,5%). |
| `Base_Do_Percentual` | enumeração {valor_operacao, saldo_devedor_ibs_periodo, aliquota_ibs_importacao, aliquota_que_incidiria}, opcional | Sobre o que o percentual incide. |
| `Percentual` | número, opcional | O percentual da lei. Vazio na suspensão e na alíquota zero. |
| `Sujeito_Fator_Transicao_Art_474` | booleano | Verdadeiro nos créditos de aquisição dos arts. 447, 449 e 465 da LC, que de 2029 a 2032 caem a 9/10, 8/10, 7/10 e 6/10. Falso nos créditos da produção (arts. 450 e 467). |
| `Exige_Inscricao_Suframa_No_Documento` | booleano | Verdadeiro: a alíquota zero depende da inscrição do destinatário no documento (arts. 529, § 2º, e 537, § 2º). |
| `Exige_Internamento` | booleano | Verdadeiro: a alíquota zero depende do internamento (arts. 529, § 6º, e 537, § 6º; art. 548). |
| `Prazo_Comprovacao_Dias` | número, opcional | 120 dias da emissão do documento. |
| `Prazo_Prorrogado_Dias` | número, opcional | Até 210 dias, com requerimento justificado antes do vencimento (art. 529, § 7º). |
| `Prazo_Conversao_Meses` | número, opcional | 48 meses, da emissão do documento de importação, para a suspensão virar isenção (art. 528, § 2º). |
| `Prazo_Retorno_Dias` | número, opcional | 180 dias para o retorno do bem que saiu para conserto, revisão e semelhantes (art. 528, § 5º). |
| `Prazo_Utilizacao_Meses` | número, opcional | 60 meses, do primeiro dia do mês seguinte ao da apropriação, para usar o crédito presumido (art. 533, parágrafo único; art. 540). |
| `Permite_Ressarcimento` | booleano | Falso nos créditos presumidos: só compensam o mesmo tributo, sem ressarcimento em dinheiro nem compensação com outro tributo (arts. 533 e 540). |
| `Fonte_Normativa` | enumeração {lc_e_decreto, so_lc} | `so_lc`: só a LC 214 (o regulamento do IBS não está no Project). |
| `Fundamento_Legal` | texto | Artigos da LC e do Decreto. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

## 5. Internamento, importação com suspensão e crédito presumido

### 5.1 O que o texto pede

1. **Internamento** (Decreto, arts. 529, §§ 6º e 7º, 543 a 548). A alíquota zero da venda para a ZFM ou ALC depende do internamento: a Suframa registra o evento de internamento no documento, condicionado ao evento de conclusão do desembaraço do destino. O prazo é de 120 dias da emissão, prorrogável para até 210 com requerimento justificado **antes** do vencimento. Sem o evento no prazo, o fornecedor declara a CBS que seria devida, com acréscimos, pelo **evento de não internamento**. O art. 547 lista cinco casos de não comprovação.
2. **Importação com suspensão** (Decreto, art. 528; LC, art. 443). A suspensão vira isenção em 48 meses da emissão do documento de importação (consumo ou incorporação), ou após a depreciação integral ou 48 meses de permanência no ativo imobilizado, o que ocorrer primeiro. A saída para fora antes da conversão obriga a declarar a CBS suspensa com acréscimos desde a emissão. Seis saídas não obrigam (conserto, revisão, limpeza, recondicionamento, demonstração em feira e industrialização por encomenda), com retorno em 180 dias; a industrialização por encomenda fora da ZFM só se o processo produtivo básico autorizar. A importação de procedência estrangeira depende de licença prévia da Suframa (art. 550).
3. **Crédito presumido** (LC, arts. 444, 447, 449, 450, 452, 465, 467, 468 e 474; Decreto, arts. 531, 533, 539 e 540). Os créditos de aquisição caem a 9/10, 8/10, 7/10 e 6/10 de 2029 a 2032 (art. 474). O crédito da produção não tem esse fator. Todos só compensam o mesmo tributo e expiram em cinco anos do mês seguinte ao da apropriação. O crédito de CBS pode ser apropriado desde a emissão do documento (Decreto, art. 531, § 3º).
4. **Comunicações da Suframa** (Decreto, art. 435, § 7º, e art. 438, § 8º): bloqueio da inscrição, suspensão do licenciamento, suspensão ou cancelamento dos incentivos do bem, incentivo indevido e descumprimento do processo produtivo básico.

### 5.2 Entidade nova: `Mov_Zfm_Alc_Internamento`

O controle do internamento da venda com alíquota zero para a ZFM ou a ALC (Decreto, arts. 543 a 548): o protocolo, o evento de internamento da Suframa, o evento de conclusão do desembaraço do destino e o prazo de 120 dias (210 com prorrogação). Sem o evento de internamento no prazo, o fornecedor declara a CBS que seria devida com os acréscimos do art. 27 pelo evento de não internamento. O ERP registra, calcula o prazo, avisa e nunca bloqueia. Um registro por documento.

*Tipo: movimento (um registro por documento). Mestre: não. Vigência: não. Campos: 16.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Internamento` | identificador | --- |
| `ID_Nota` | referência (Mov_Nota_Fiscal_Saida) --- identidade | O documento fiscal da venda. |
| `ID_Area_Incentivada` | referência (Cad_Area_Incentivada) | A área de destino. |
| `ID_Habilitacao_Destinatario` | referência (Cad_Habilitacao_Regime_Especial), opcional | A habilitação do destinatário, de onde vem a inscrição citada no documento. |
| `ID_Zfm_Alc_Regra` | referência (Cad_Zfm_Alc_Regra) | A linha aplicada (os prazos vêm dela). |
| `Situacao_Internamento` | enumeração {aguardando, internado, nao_internado, prorrogado} | `internado` com o evento da Suframa e o do desembaraço (Decreto, art. 548); `nao_internado` na falta do evento depois do prazo (parágrafo único). |
| `Data_Prazo_Final` | data | Calculado e armazenado: emissão mais o prazo da regra, mais a prorrogação. Fica gravado porque uma mudança de vigência não reescreve a venda já feita. |
| `Data_Requerimento_Prorrogacao` | data, opcional | Requerimento à Suframa, feito antes do vencimento do prazo original (§ 7º). |
| `Numero_Protocolo_Suframa` | código (até 40), opcional | O protocolo eletrônico de ingresso (art. 543). |
| `ID_Dfe_Evento_Internamento` | referência (Mov_Dfe_Evento), opcional | O evento de internamento registrado pela Suframa no documento (art. 548). |
| `ID_Dfe_Evento_Desembaraco` | referência (Mov_Dfe_Evento), opcional | O evento de conclusão do desembaraço das administrações do destino. |
| `ID_Dfe_Evento_Nao_Internamento` | referência (Mov_Dfe_Evento), opcional | O evento de não internamento que o fornecedor registra. |
| `Motivo_Nao_Comprovacao` | enumeração {nao_ingressou, nao_desembaracado_destino, prazo_vencido, descumprimento_etapas, vicio_simulacao_fraude}, opcional | Os cinco casos do art. 547. |
| `Valor_Cbs_Declarado_Nao_Internamento` | número, opcional | Informado: a CBS que seria devida sem a alíquota zero, declarada no evento. Os acréscimos seguem Cad_Acrescimo_Legal_Cbs (hipóteses `zfm_nao_internamento_120_dias` e `alc_nao_internamento`). |
| `Data_Conclusao` | data, opcional | Quando o internamento ou o não internamento fechou o controle. |
| `Observacao` | texto, opcional | --- |

### 5.3 Entidade nova: `Mov_Zfm_Alc_Importacao_Suspensao`

A importação com suspensão da CBS por indústria incentivada (Decreto, arts. 528 e 536), por item: o prazo de 48 meses, a conversão em isenção (consumo ou incorporação no processo produtivo, depreciação integral ou permanência de 48 meses no ativo imobilizado, o que ocorrer primeiro) e a saída para fora da área antes da conversão, que obriga a declarar a CBS suspensa com os acréscimos do art. 27 pelo evento no documento de importação. Seis saídas físicas não obrigam (conserto, revisão, limpeza, recondicionamento, demonstração e industrialização por encomenda), com retorno em 180 dias. O ERP registra e avisa.

*Tipo: movimento (um registro por item). Mestre: não. Vigência: não. Campos: 19.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Importacao_Suspensao` | identificador | --- |
| `ID_Duimp_Item` | referência (Mov_Duimp_Item), opcional | O item da Duimp. Exatamente um entre este e o item da nota de entrada. |
| `ID_Nota_Fiscal_Entrada_Item` | referência (Mov_Nota_Fiscal_Entrada_Item), opcional | O item do documento fiscal de importação. |
| `ID_Habilitacao` | referência (Cad_Habilitacao_Regime_Especial) | A habilitação da indústria incentivada importadora. |
| `ID_Area_Incentivada` | referência (Cad_Area_Incentivada) | --- |
| `ID_Zfm_Alc_Regra` | referência (Cad_Zfm_Alc_Regra) | A linha aplicada (prazos de 48 meses e 180 dias). |
| `Numero_Licenca_Suframa` | código (até 30), opcional | A licença prévia da Suframa para a importação de procedência estrangeira (Decreto, art. 550). |
| `Data_Documento_Importacao` | data | A emissão do documento fiscal de importação: de onde correm os 48 meses e os acréscimos. |
| `Valor_Cbs_Suspensa` | número | Informado ou lido da Duimp (`Mov_Duimp_Item_Tributo.Valor_Suspenso`). |
| `Valor_Ibs_Suspenso` | número, opcional | Só pela LC (art. 443); o regulamento do IBS não está no Project. |
| `Situacao_Suspensao` | enumeração {suspensa, convertida_em_isencao, saida_declarada, saida_excecionada, cancelada} | --- |
| `Motivo_Conversao` | enumeração {consumido_ou_incorporado, depreciacao_integral, permanencia_48_meses}, opcional | Os três motivos do § 2º. |
| `Data_Conversao` | data, opcional | --- |
| `ID_Ativo_Imobilizado` | referência (Cad_Ativo_Imobilizado), opcional | O bem no ativo imobilizado, de onde vêm a depreciação integral e a permanência. |
| `Data_Saida_Para_Fora` | data, opcional | A remessa para fora da área antes da conversão. |
| `Motivo_Excecao_Saida` | enumeração {conserto_reparo, revisao, limpeza, recondicionamento, demonstracao_feira, industrializacao_encomenda}, opcional | As seis saídas do § 4º. A industrialização por encomenda fora da área só se o processo produtivo básico autorizar (§ 6º). |
| `Data_Retorno` | data, opcional | Retorno dentro de 180 dias da emissão do documento (§ 5º). |
| `ID_Dfe_Evento_Declaracao` | referência (Mov_Dfe_Evento), opcional | O evento que declara a CBS suspensa com acréscimos no documento de importação (§ 3º). |
| `Observacao` | texto, opcional | --- |

### 5.4 Entidade nova: `Mov_Zfm_Credito_Ibs_Periodo`

A apuração mensal do crédito presumido de IBS da indústria incentivada (LC, art. 450, §§ 1º e 6º): o percentual (55%, 75%, 90,25% ou 100%) incide sobre o saldo devedor do IBS do período de cada grupo, e não sobre cada nota. Uma linha por empresa, competência e percentual. Fonte só a LC 214: o regulamento do IBS não está no Project, e todo o desenho é provisório (Q158-9).

*Tipo: movimento (um registro por empresa, competência e percentual). Mestre: não. Vigência: não. Campos: 12.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Zfm_Credito_Ibs_Periodo` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | A indústria incentivada. |
| `Competencia` | competência --- identidade | O mês de apuração. |
| `Percentual_Incentivo` | número --- identidade | O percentual do grupo (art. 450, § 1º). |
| `ID_Zfm_Alc_Regra` | referência (Cad_Zfm_Alc_Regra) | A linha do percentual. |
| `Valor_Saldo_Devedor_Ibs_Grupo` | número | Calculado e armazenado: o saldo devedor do IBS do período dos débitos do grupo, sem o crédito presumido (§ 6º, I). |
| `Valor_Credito_Presumido_Ibs` | número | Calculado e armazenado: o saldo do grupo vezes o percentual. Vale como compensação do IBS do mesmo contribuinte, sem ressarcimento (art. 452). |
| `Valor_Saldo_A_Recuperar` | número, opcional | O saldo a recuperar do período (art. 45, § 3º), quando há (§ 6º, IV). |
| `Valor_Transferido` | número, opcional | O valor dos débitos extintos transferido à indústria, até o limite do saldo a recuperar, em até 3 dias úteis da conclusão da apuração (§ 6º, IV). |
| `Data_Transferencia` | data, opcional | --- |
| `Situacao_Apuracao` | enumeração {calculada, concluida} | `concluida` quando o período fecha no Comitê Gestor do IBS. |
| `Origem_Calculo` | enumeração {calculado_pelo_erp, informado_comite_gestor} | O ERP calcula para conferir; o valor oficial é o do Comitê Gestor. |

### 5.5 Mudanças em entidades existentes (ZFM e ALC)

| Entidade | Campo | Mudança |
|---|---|---|
| `Mov_Credito_Presumido_Zfm` | `ID_Apuracao_Origem` | **Passa a opcional.** Exatamente um entre este e `ID_Nota_Fiscal_Entrada_Item`: o crédito da produção nasce da saída; o de aquisição e o de importação nascem da entrada. |
| `Mov_Credito_Presumido_Zfm` | `ID_Nota_Fiscal_Entrada_Item` | **Novo.** Referência (Mov_Nota_Fiscal_Entrada_Item), opcional: o item de entrada que gerou o crédito de aquisição (arts. 444, 447, 449, 462 e 465 da LC). Na importação, o item do documento de importação. |
| `Mov_Credito_Presumido_Zfm` | `Origem_Credito` | **Novo.** Enumeração {producao, aquisicao_origem_nacional, aquisicao_intermediario_local, importacao_revenda}. Decide quais campos valem e se o fator do art. 474 se aplica (nas duas aquisições, sim; na produção e na importação para revenda, não). |
| `Mov_Credito_Presumido_Zfm` | `ID_Zfm_Alc_Regra` | **Novo.** Referência (Cad_Zfm_Alc_Regra): a linha aplicada, de onde vêm percentual, base e prazo. |
| `Mov_Credito_Presumido_Zfm` | `ID_Habilitacao` | **Novo.** Referência (Cad_Habilitacao_Regime_Especial): a habilitação do titular do crédito. |
| `Mov_Credito_Presumido_Zfm` | `ID_Credito` | **Novo.** Referência (Mov_Credito_Fiscal), opcional: o crédito gerado, com a data de apropriação (`Data_Apropriacao`) e o último dia de uso (`Data_Limite_Utilizacao`, cinco anos). O saldo e as aplicações ficam em `Mov_Credito_Fiscal_Aplicacao`. |
| `Mov_Credito_Presumido_Zfm` | `ID_Zfm_Credito_Ibs_Periodo` | **Novo.** Referência (Mov_Zfm_Credito_Ibs_Periodo), opcional: o período em que o IBS do crédito da produção foi apurado. |
| `Mov_Credito_Presumido_Zfm` | `Percentual_Credito_Cbs` | **Passa a opcional.** Vazio no crédito de aquisição, que é de IBS. |
| `Mov_Credito_Presumido_Zfm` | `ID_Calendario` | **Passa a opcional e o texto muda.** Só os créditos de aquisição (arts. 447, 449 e 465) apontam para a linha `percentual_credito_zfm` do ano; os da produção e da importação para revenda não têm fator. |
| `Mov_Credito_Presumido_Zfm` | `Tipo_Area e Percentual_Credito_Ibs` | **Texto.** "alc cobre só CBS" vale para a produção (art. 467); o crédito de aquisição da ALC é de IBS (art. 465). Na produção da ZFM, `Percentual_Credito_Ibs` é só o grupo do art. 450, § 1º, e o valor do IBS vem do período; `Valor_Credito` por item é a CBS. |
| `Mov_Credito_Fiscal` | `Origem` | **Valor novo** `presumido_zfm_alc`. |
| `Cad_Habilitacao_Regime_Especial` | `ID_Participante_Titular` | **Texto.** Na habilitação de tipo `suframa_zfm_alc`, o titular é o contribuinte inscrito na Suframa, seja vendedor ou comprador. |
| `Cad_Calendario_Transicao` | `percentual_credito_zfm` | **Texto.** O fator de 2029 a 2032 vale só para os créditos dos arts. 447, 449 e 465 (LC, art. 474). Os valores da série não mudam. |

### 5.6 Exemplo calculado (números hipotéticos)

**Crédito de IBS da produção, mês de 2030.** Indústria incentivada com dois grupos de débitos. Grupo de bens de consumo final: saldo devedor do IBS de R$ 200.000,00 antes do crédito (LC, art. 450, § 6º, I); crédito de 55% = R$ 110.000,00. Grupo de bens de capital: saldo de R$ 80.000,00; crédito de 75% = R$ 60.000,00. São **duas linhas** de `Mov_Zfm_Credito_Ibs_Periodo` (percentuais 55 e 75), sem fator (art. 474 não alcança o art. 450). Se um grupo ficar com saldo a recuperar, a transferência vale em até três dias úteis da conclusão da apuração.

**Crédito de aquisição em 2029.** Compra de R$ 100.000,00 de bem industrializado nacional de São Paulo, para empresa habilitada da ZFM no regime regular. Percentual de 7,5% (Sul e Sudeste, menos ES; LC, art. 447, § 1º, I) × fator 9/10 de 2029 (LC, art. 474, I) = 6,75% = **R$ 6.750,00**. Do Pará, o percentual seria 13,5% × 0,9 = 12,15% = **R$ 12.150,00**. Em 2033 o fator deixa de existir: a LC só o prevê de 2027 a 2032 e a série do calendário volta a 100% (Q158-C5 confirma).

## 6. Motor de Regras e domínios

O Motor (`Cad_Motor_Regra`, `_Criterio` e `_Resultado`) escolhe o cClassTrib. Este documento pede **sete critérios novos** e nenhum tipo de resultado novo. Nenhum código de classificação tributária é criado aqui: as regras são cadastro do usuário e do contador, e a carga é provisória.

| Valor novo em `campo_criterio_regra` | O que lê |
|---|---|
| `tipo_ente_comprador` | O `Tipo_Ente` do grupo `gCompraGov` da nota (LC, art. 473, § 1º). |
| `aquisicao_presencial_dispensada` | As duas marcas da nota juntas: aquisição presencial e dispensada de licitação (LC, art. 473, § 2º). |
| `area_incentivada_do_destinatario` | O destinatário está em município de `Cad_Area_Incentivada_Municipio` na data (LC, arts. 445, 451, 463 e 466). |
| `area_incentivada_do_emitente` | O emitente está em município de área incentivada na data (LC, arts. 450, 451, 466 e 467). |
| `habilitacao_suframa_do_destinatario` | O destinatário tem `Cad_Habilitacao_Suframa` vigente e ativa, e o regime dele (regular ou Simples Nacional) é o que a lei pede (LC, arts. 445 e 463). |
| `habilitacao_suframa_do_emitente` | O emitente tem habilitação de indústria incentivada vigente (LC, arts. 448, 450 e 467). |
| `categoria_produto_suframa` | A categoria e a marca do art. 454 em `Cad_Habilitacao_Suframa_Produto` para a NCM do item (LC, arts. 450 e 454). |

**Outros domínios em `Cad_Classe_Sistema`** (20 valores no total, contando os critérios):

| Domínio | Valores novos |
|---|---|
| beneficio_zfm_alc (domínio novo) | 10 |
| tipo_regime_especial_federal (+ suframa_zfm_alc) | 1 |
| tipo_lista_legal (+ zfm_alc_bens_excluidos) | 1 |
| parametro_transicao (+ redutor_compras_governamentais) | 1 |
| campo_criterio_regra (+ 7 critérios) | 7 |

## 7. O que entra no próximo "consolidar"

**10 entidades novas (155 campos)**, todas na Contabilidade & Fiscal.

| Entidade | Tipo | Campos | Mestre | Vigência | Seção |
|---|---|---|---|---|---|
| `Cad_Regra_Compra_Governamental` | parâmetro por tipo de ente e janela | 22 | sim | sim | 3.5 |
| `Cad_Area_Incentivada` | catálogo das áreas | 14 | sim | sim | 4.4 |
| `Cad_Area_Incentivada_Municipio` | municípios da área | 10 | não | sim | 4.5 |
| `Cad_Habilitacao_Suframa` | extensão 1:1 da habilitação | 13 | não | sim | 4.6 |
| `Cad_Habilitacao_Suframa_Produto` | produto do projeto aprovado | 11 | não | sim | 4.7 |
| `Mov_Habilitacao_Suframa_Ocorrencia` | comunicações da Suframa | 11 | não | não | 4.8 |
| `Cad_Zfm_Alc_Regra` | catálogo dos benefícios | 27 | sim | sim | 4.9 |
| `Mov_Zfm_Alc_Internamento` | controle do internamento | 16 | não | não | 5.2 |
| `Mov_Zfm_Alc_Importacao_Suspensao` | importação com suspensão | 19 | não | não | 5.3 |
| `Mov_Zfm_Credito_Ibs_Periodo` | crédito de IBS por período | 12 | não | não | 5.4 |

**5 entidades alteradas** (9 campos novos; as demais mudanças são valores, textos e campos que passam a opcionais).

| Entidade | O que muda |
|---|---|
| `Mov_Credito_Presumido_Zfm` | 6 campos novos; `ID_Apuracao_Origem`, `ID_Calendario` e `Percentual_Credito_Cbs` passam a opcionais (exatamente um entre `ID_Apuracao_Origem` e `ID_Nota_Fiscal_Entrada_Item`); texto de `Tipo_Area`, `Percentual_Credito_Ibs` e `ID_Calendario` corrigido (seção 5.5) |
| `Mov_Credito_Fiscal` | valor novo `presumido_zfm_alc` em `Origem` |
| `Cad_Habilitacao_Regime_Especial` | valor novo `suframa_zfm_alc` no domínio `tipo_regime_especial_federal` e texto de `ID_Participante_Titular` |
| `Mov_Nota_Fiscal_Saida_Compra_Governamental` | 3 campos novos; texto de `Percentual_Redutor` corrigido (LC, art. 472, e não art. 473) |
| `Cad_Calendario_Transicao` | parâmetro novo `redutor_compras_governamentais` e texto do `percentual_credito_zfm` (o fator do art. 474 vale só para três créditos) |

**Cargas provisórias** (todas com `Situacao_Dado = provisorio` até o contador validar; Anexo A):

| Carga | Linhas | Observação |
|---|---|---|
| `Cad_Regra_Compra_Governamental` | 42 | 6 tipos de ente em 7 janelas (2026; 2027 e 2028; 2029; 2030; 2031; 2032; 2033 em diante), pela LC, art. 372, para todos os entes (Q158-C1) |
| `Cad_Area_Incentivada` | 7 | ZFM e seis ALC; fim dos benefícios em 31/12/2073 (Q158-C10) |
| `Cad_Area_Incentivada_Municipio` | 12 | Três municípios da ZFM (parciais) e nove das ALC |
| `Cad_Zfm_Alc_Regra` | 23 | 15 da ZFM e 8 das ALC |
| `Cad_Classe_Sistema` | 20 | Domínio `beneficio_zfm_alc` (10), os três valores de domínio e os 7 critérios do Motor |
| `Cad_Calendario_Transicao` (`redutor_compras_governamentais`) | 0 | Sem valor até a Resolução do Senado (Q158-2) |
| `Cad_Lista_Legal_Item` (`zfm_alc_bens_excluidos`) | 0 | Lista de NCM do contador (Q158-C9) |
| `Cad_Habilitacao_Suframa` e `_Produto` | 0 | Cadastro do usuário |

**Textos que a consolidação corrige:** `Percentual_Redutor` (art. 472, e não 473), `ID_Calendario`, `Tipo_Area` e `Percentual_Credito_Ibs` de `Mov_Credito_Presumido_Zfm`, e `percentual_credito_zfm` no calendário (seção 5.5). **Nada deste documento mexe** nas hipóteses de acréscimo 25 a 28 (documento 157), na NFS-e nem no fato gerador da compra governamental.

## 8. Perguntas

### 8.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q158-1** | Compras governamentais: `Cad_Regra_Compra_Governamental` (42 linhas: 6 tipos de ente em 7 janelas), `Indicador_Aquisicao_Presencial` e `Indicador_Dispensa_Licitacao` na nota e `ID_Regra_Compra_Governamental` no grupo? O redutor e a regra do documento 94 (`Cad_Redutor_Compra_Governamental`) viram uma regra e um parâmetro do calendário, sem a segunda tabela. | Sim |
| **Q158-2** | Redutor das compras governamentais: parâmetro `redutor_compras_governamentais` no calendário (uma linha por ano, de 2027 a 2033), **sem valor na carga** até a Resolução do Senado, com aviso do Motor quando o ano não tem linha? A proposta do TCU (44,16% em 2027) fica fora porque vem de fonte secundária e depende do Senado. | Sim |
| **Q158-3** | Cadastro da ZFM e das ALC: `Cad_Area_Incentivada` (7 linhas), `Cad_Area_Incentivada_Municipio` (12), `Cad_Habilitacao_Suframa`, `Cad_Habilitacao_Suframa_Produto` e o valor `suframa_zfm_alc` na habilitação em regime especial; a inscrição Suframa continua em `Cad_Participante_Inscricao`? | Sim |
| **Q158-4** | `Cad_Zfm_Alc_Regra` (23 linhas, dez tipos de benefício) como catálogo único, no lugar de `Cad_Regra_Zfm_Alc_Cbs`, `Cad_Zfm_Alc_Produto_Regra` e `Cad_Cronograma_Transicao_Zfm` do documento 94? A série do fator continua no calendário. | Sim |
| **Q158-5** | Crédito presumido: `Mov_Credito_Presumido_Zfm` passa a cobrir também a aquisição e a importação para revenda (campos `Origem_Credito` e `ID_Nota_Fiscal_Entrada_Item`) e liga cada crédito a `Mov_Credito_Fiscal` (valor de origem `presumido_zfm_alc`), onde ficam a apropriação, os cinco anos e o saldo? | Sim |
| **Q158-6** | O fator do art. 474 vale só para os créditos dos arts. 447, 449 e 465 (e não para os da produção): corrijo o texto do calendário e de `ID_Calendario`? | Sim |
| **Q158-7** | `Mov_Zfm_Alc_Internamento` (um por documento, com os três eventos e o prazo gravado) e `Mov_Zfm_Alc_Importacao_Suspensao` (por item, com a conversão e as seis saídas que não obrigam)? O ERP registra, calcula o prazo e avisa; nunca bloqueia. | Sim |
| **Q158-8** | `Mov_Habilitacao_Suframa_Ocorrencia` registra as seis comunicações da Suframa e avisa, sem mudar sozinha a situação da habilitação? | Sim |
| **Q158-9** | Crédito de IBS da produção: `Mov_Zfm_Credito_Ibs_Periodo` (por empresa, competência e percentual), sem valor de IBS por item, **tudo provisório** porque o regulamento do IBS (CGIBS) não está no Project? O ERP calcula para conferir; o valor oficial é o do Comitê Gestor. | Sim |
| **Q158-10** | Bens fora do regime (LC, art. 441; Decreto, art. 434): lista legal `zfm_alc_bens_excluidos` em `Cad_Lista_Legal_Item`, carga vazia até o contador mapear as NCM? | Sim |
| **Q158-11** | Motor: os sete critérios novos da seção 6, sem criar código de classificação tributária? | Sim |
| **Q158-12** | O lado **comprador** do ente público (empenho, liquidação, pagamento e a contabilidade pelo MCASP) fica **fora** até haver cliente ente público (D-N68)? O MCASP não traz CBS nem IBS; o ERP desta fase é o do fornecedor. | Sim |
| **Q158-13** | Aplico tudo no próximo "consolidar", junto com os documentos 156 e 159, se já estiverem prontos? | Sim |

### 8.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q158-C1** | Transição da CBS nas compras (LC, art. 372; Decreto, art. 441): a LC vale para **todos os entes**; o Decreto (§§ 1º e 2º) fala só de Estados e Municípios. Para União e Distrito Federal valem as mesmas janelas (CBS fora em 2027 e 2028; 10%, 20%, 30% e 40% de 2029 a 2032; integral desde 2033)? E o IBS da União em 2027 e 2028, com a CBS fora do regime? | Segue a LC para todos os entes |
| **Q158-C2** | Com a CBS só em parte (2029 a 2032): a alíquota que sobe para o ente comprador é o IBS mais a **parte** da CBS que segue o regime, e o resto da CBS continua CBS da União? O redutor incide antes? | Sim, na ordem do exemplo da seção 3.4 |
| **Q158-C3** | Redutor: um percentual único por ano para a CBS e o IBS? O Decreto (art. 601) calcula o de 2027 e 2028 só sobre a CBS, e o de 2033 sobre CBS e IBS. O que vale para o IBS em 2027 e 2028 (o regulamento do IBS é do Comitê Gestor)? | Um percentual por ano para os dois |
| **Q158-C4** | Data que decide a janela: a do **pagamento** (Decreto, art. 439, § 6º). Em pagamento parcelado, cada parcela vale pela sua data? Pagamento antecipado de um ano e nota de outro? | Cada pagamento pela sua data |
| **Q158-C5** | Fator do art. 474: aplica-se só às percentagens dos arts. 447, § 1º, 449, § 1º, e 465, § 1º, e não à incidência de 70% (arts. 446 e 464) nem à importação para revenda (arts. 444 e 462)? E de 2033 em diante o percentual volta ao cheio? | Só os três artigos; cheio desde 2033 |
| **Q158-C6** | Crédito de IBS da produção (art. 450, §§ 1º e 6º): grupo sem saldo devedor no mês dá crédito zero? O saldo a recuperar e a transferência de três dias úteis dependem do Comitê Gestor, e o ERP só confere? | Crédito zero; só confere |
| **Q158-C7** | Crédito de CBS da produção: a apropriação é da emissão do documento (Decreto, art. 531, § 3º) e os cinco anos correm do primeiro dia do mês seguinte à apropriação (art. 533, parágrafo único)? Vale o mesmo para os créditos de IBS? | Sim, para CBS e IBS |
| **Q158-C8** | Internamento: os 120 dias contam em dias corridos da emissão, com prorrogação até 210 (total, e não 210 a mais)? Os acréscimos do art. 27 correm de quando (hipóteses 26 e 28 do documento 157 estão com termo inicial em aberto, Q157-C7)? | Dias corridos; 210 no total; termo em aberto |
| **Q158-C9** | Bens fora do regime (LC, art. 441): quais NCM entram na lista? As exceções do refino (Decreto, art. 434, §§ 1º a 4º) e da perfumaria (posições 33.03 a 33.07) vão como linhas "exceto"? Quem mantém a lista quando o Executivo publicar a lista do art. 454, § 3º? | Sem carga; o contador monta a lista |
| **Q158-C10** | Fim dos benefícios: `31/12/2073` para a ZFM e as ALC (art. 92-A do ADCT; Decreto, arts. 432 e 436) está certo? E o crédito de aquisição e o de importação para revenda valem até lá? | 31/12/2073 para todos |
| **Q158-C11** | Habilitação com projeto aprovado antes da LC: a convalidação (Decreto, art. 435, § 6º, II, e art. 438, § 7º, II) tem prazo fixado no ato conjunto da RFB, da Suframa e do CGIBS? O ERP mostra a situação `pendente` até lá? | `pendente` até o ato |

### 8.3 Para a equipe

| Nº | Pergunta |
|---|---|
| **Q158-E1** | Os códigos dos eventos fiscais de **internamento**, de **conclusão do desembaraço** e de **não internamento** não estão nos documentos que tenho (vêm de nota técnica). Quando a NT chegar, entram em `Cad_Dfe_Evento_Tipo` com autor `suframa` ou destinatário. Há uma NT em mãos? |
| **Q158-E2** | Manaus, Rio Preto da Eva e Itacoatiara entram só em parte na ZFM (Decreto, art. 433, I). O ERP guarda o município, e não o endereço dentro da parte demarcada. Aceito que o usuário informe a marca `Eh_Parcial` e confirme no cadastro do destinatário? |
| **Q158-E3** | O cadastro de clientes já traz a inscrição Suframa em `Cad_Participante_Inscricao` (`Tipo_Inscricao` = suframa) e a nota já leva o número em campo próprio (Decreto, art. 529, § 2º)? Se não, o cadastro de inscrições é o ponto de entrada. |
| **Q158-E4** | Há hoje cliente na ZFM ou nas ALC? A resposta define a prioridade do internamento e da importação com suspensão na implantação. |

## 9. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **O IBS está só na LC.** O regulamento do IBS (Comitê Gestor) não está no Project; toda linha de IBS marca `so_lc` e a carga é provisória. Se o Comitê Gestor publicar o regulamento, os percentuais, as bases e os prazos do IBS podem mudar sem mudar o desenho.
3. **A Resolução do Senado do redutor não está nos documentos.** A carga do redutor é vazia. O edital que não considerar o redutor é problema do comprador (Decreto, art. 442, § 2º).
4. **A devolução do IBS e da CBS ao turista estrangeiro** (LC, art. 471; ato conjunto do Ministério da Fazenda e do Comitê Gestor) **fica fora**: depende de ato ainda não publicado nos documentos. Vira desenho próprio quando o ato existir.
5. **A contrapartida do Estado do Amazonas** (LC, art. 457: 1,5% do faturamento das indústrias incentivadas, a partir de 2033) **é do Estado**, e não do ERP do fornecedor; não há campo.
6. **A divulgação da lista do art. 454, § 3º, pelo Executivo** ainda não consta; `Eh_Produto_Art_454` é informado.
7. **O lado comprador do ente público** (MCASP) fica fora (Q158-12).
8. **As leituras minhas** (IBS mais a parte da CBS, ordem do redutor, fator só nos três créditos, 120 dias corridos, grupo sem saldo com crédito zero) estão marcadas e vão ao contador; nenhuma vira regra no código.

## Anexo A. Carga provisória (todas com `Situacao_Dado = provisorio`)

### A.1 `Cad_Regra_Compra_Governamental`: 42 linhas (6 tipos de ente × 7 janelas)

As janelas e o que valem em cada uma, iguais para os seis tipos (LC, art. 372; Decreto, art. 441):

| Janela | Início | Fim | Destinação da CBS | Proporção da CBS | Destinação do IBS | Redutor |
|---|---|---|---|---|---|---|
| 2026 | 2026-01-01 | 2026-12-31 | não | — | não | não |
| 2027 e 2028 | 2027-01-01 | 2028-12-31 | não | — | sim | sim |
| 2029 | 2029-01-01 | 2029-12-31 | sim | 10% | sim | sim |
| 2030 | 2030-01-01 | 2030-12-31 | sim | 20% | sim | sim |
| 2031 | 2031-01-01 | 2031-12-31 | sim | 30% | sim | sim |
| 2032 | 2032-01-01 | 2032-12-31 | sim | 40% | sim | sim |
| 2033 em diante | 2033-01-01 | 9999-12-31 | sim | 100% | sim | sim |

O que cada tipo faz, nas janelas em que a destinação vale (LC, art. 473, § 1º):

| Tipo de ente | Equiparado a | Tributo que recebe a soma | Zera a CBS | Zera o IBS estadual | Zera o IBS municipal | Fundamento |
|---|---|---|---|---|---|---|
| União | — | `cbs` | não | sim | sim | LC, art. 473, § 1º, I; Decreto, art. 439, § 1º, I |
| Estados | — | `ibs_estadual` | sim | não | sim | LC, art. 473, § 1º, II; Decreto, art. 439, § 1º, II |
| Distrito Federal | — | `ibs_distrital` | sim | não | não | LC, art. 473, § 1º, IV; Decreto, art. 439, § 1º, IV |
| Municípios | — | `ibs_municipal` | sim | sim | não | LC, art. 473, § 1º, III; Decreto, art. 439, § 1º, III |
| Consórcio público | municipio_sede | `ibs_municipal` | sim | sim | não | LC, art. 473, § 4º; Decreto, art. 439, § 3º |
| Comitê Gestor do IBS | consorcio_publico | `ibs_municipal` | sim | sim | não | LC, art. 473, § 6º; Decreto, art. 439, § 5º |

Nas janelas com destinação, valem também `Afasta_Se_Presencial_E_Dispensada`, `Afasta_Redutor_Se_Aliquota_Uniforme`, `Afasta_Redutor_Se_Simples_Mei` e `Alcanca_Importacao`, todos verdadeiros; em 2026 todos falsos. Em 2027 e 2028 a destinação da CBS é falsa, e as colunas `Zera_Cbs` ficam falsas.

### A.2 `Cad_Area_Incentivada`: 7 linhas

| Código | Nome | Tipo | Estado | Norma |
|---|---|---|---|---|
| `ZFM` | Zona Franca de Manaus | `zfm` | AM | Decreto-Lei 288/1967 (art. 433, I do Decreto) |
| `ALC-TABATINGA` | Tabatinga | `alc` | AM | Lei 7.965/1989 |
| `ALC-GUAJARA-MIRIM` | Guajará-Mirim | `alc` | RO | Lei 8.210/1991 |
| `ALC-BOA-VISTA-BONFIM` | Boa Vista e Bonfim | `alc` | RR | Lei 8.256/1991 |
| `ALC-MACAPA-SANTANA` | Macapá e Santana | `alc` | AP | Lei 8.387/1991, art. 11 |
| `ALC-BRASILEIA-EPITACIOLANDIA` | Brasiléia, com extensão a Epitaciolândia | `alc` | AC | Lei 8.857/1994 |
| `ALC-CRUZEIRO-DO-SUL` | Cruzeiro do Sul | `alc` | AC | Lei 8.857/1994 |

`Data_Fim_Beneficios` = 31/12/2073 em todas, provisório (Q158-C10). Fundamento: LC, arts. 440 e 459; Decreto, arts. 433 e 437.

### A.3 `Cad_Area_Incentivada_Municipio`: 12 linhas

| Área | Município | UF | Parcial |
|---|---|---|---|
| `ZFM` | Manaus | AM | sim |
| `ZFM` | Rio Preto da Eva | AM | sim |
| `ZFM` | Itacoatiara | AM | sim |
| `ALC-TABATINGA` | Tabatinga | AM | não |
| `ALC-GUAJARA-MIRIM` | Guajará-Mirim | RO | não |
| `ALC-BOA-VISTA-BONFIM` | Boa Vista | RR | não |
| `ALC-BOA-VISTA-BONFIM` | Bonfim | RR | não |
| `ALC-MACAPA-SANTANA` | Macapá | AP | não |
| `ALC-MACAPA-SANTANA` | Santana | AP | não |
| `ALC-BRASILEIA-EPITACIOLANDIA` | Brasiléia | AC | não |
| `ALC-BRASILEIA-EPITACIOLANDIA` | Epitaciolândia | AC | não |
| `ALC-CRUZEIRO-DO-SUL` | Cruzeiro do Sul | AC | não |

### A.4 `Cad_Classe_Sistema`

- Domínio `beneficio_zfm_alc` (10 valores): `aliquota_zero_venda_para_area`, `aliquota_zero_intermediario_entre_industrias`, `aliquota_zero_venda_dentro_da_area`, `suspensao_importacao_industria`, `credito_presumido_importacao_revenda`, `incidencia_ibs_entrada_area`, `credito_presumido_aquisicao_origem_nacional`, `credito_presumido_intermediario_local`, `credito_presumido_producao_ibs`, `credito_presumido_producao_cbs`.
- `tipo_regime_especial_federal`: `suframa_zfm_alc`.
- `tipo_lista_legal`: `zfm_alc_bens_excluidos`.
- `parametro_transicao`: `redutor_compras_governamentais`.
- `campo_criterio_regra`: `tipo_ente_comprador`, `aquisicao_presencial_dispensada`, `area_incentivada_do_destinatario`, `area_incentivada_do_emitente`, `habilitacao_suframa_do_destinatario`, `habilitacao_suframa_do_emitente`, `categoria_produto_suframa`.

### A.5 `Cad_Zfm_Alc_Regra`: 23 linhas

| Código | Benefício | Área | Tributo | Forma | Categoria | Origem | Base | % | Fator art. 474 | Fonte | Fundamento |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `ZFM-ALIQ-ZERO-VENDA-PARA-AREA` | `aliquota_zero_venda_para_area` | zfm | cbs_e_ibs | aliquota_zero | — | — | — | — | não | `lc_e_decreto` | LC, art. 445; Decreto, art. 529 |
| `ZFM-ALIQ-ZERO-INTERMEDIARIO-ENTRE-INDUSTRIAS` | `aliquota_zero_intermediario_entre_industrias` | zfm | cbs_e_ibs | aliquota_zero | bem_intermediario | — | — | — | não | `lc_e_decreto` | LC, art. 448; Decreto, art. 530 |
| `ZFM-ALIQ-ZERO-VENDA-DENTRO-DA-AREA` | `aliquota_zero_venda_dentro_da_area` | zfm | cbs | aliquota_zero | — | — | — | — | não | `lc_e_decreto` | LC, art. 451; Decreto, art. 532 |
| `ZFM-SUSP-IMPORTACAO-INDUSTRIA` | `suspensao_importacao_industria` | zfm | cbs_e_ibs | suspensao | — | — | — | — | não | `lc_e_decreto` | LC, art. 443; Decreto, art. 528 |
| `ZFM-CRED-IMPORTACAO-REVENDA-IBS` | `credito_presumido_importacao_revenda` | zfm | ibs | credito_presumido | — | — | aliquota_ibs_importacao | 50 | não | `so_lc` | LC, art. 444, § 1º |
| `ZFM-INCIDENCIA-IBS-ENTRADA-AMAZONAS` | `incidencia_ibs_entrada_area` | zfm | ibs | incidencia_ibs_entrada | — | — | aliquota_que_incidiria | 70 | não | `so_lc` | LC, art. 446, § 1º, III |
| `ZFM-CRED-AQUISICAO-SUL-SUDESTE` | `credito_presumido_aquisicao_origem_nacional` | zfm | ibs | credito_presumido | — | sul_sudeste_exceto_es | valor_operacao | 7,5 | sim | `so_lc` | LC, art. 447, § 1º, I |
| `ZFM-CRED-AQUISICAO-DEMAIS-REGIOES` | `credito_presumido_aquisicao_origem_nacional` | zfm | ibs | credito_presumido | — | demais_regioes_e_es | valor_operacao | 13,5 | sim | `so_lc` | LC, art. 447, § 1º, II |
| `ZFM-CRED-INTERMEDIARIO-LOCAL` | `credito_presumido_intermediario_local` | zfm | ibs | credito_presumido | bem_intermediario | — | valor_operacao | 7,5 | sim | `so_lc` | LC, art. 449, § 1º |
| `ZFM-CRED-PRODUCAO-IBS-CONSUMO-FINAL` | `credito_presumido_producao_ibs` | zfm | ibs | credito_presumido | bem_consumo_final | — | saldo_devedor_ibs_periodo | 55 | não | `so_lc` | LC, art. 450, § 1º, I |
| `ZFM-CRED-PRODUCAO-IBS-BEM-CAPITAL` | `credito_presumido_producao_ibs` | zfm | ibs | credito_presumido | bem_capital | — | saldo_devedor_ibs_periodo | 75 | não | `so_lc` | LC, art. 450, § 1º, II |
| `ZFM-CRED-PRODUCAO-IBS-INTERMEDIARIO` | `credito_presumido_producao_ibs` | zfm | ibs | credito_presumido | bem_intermediario | — | saldo_devedor_ibs_periodo | 90,25 | não | `so_lc` | LC, art. 450, § 1º, III |
| `ZFM-CRED-PRODUCAO-IBS-INFORMATICA` | `credito_presumido_producao_ibs` | zfm | ibs | credito_presumido | informatica_ou_estimulo_cem | — | saldo_devedor_ibs_periodo | 100 | não | `so_lc` | LC, art. 450, § 1º, IV |
| `ZFM-CRED-PRODUCAO-CBS-PRODUTO-ART-454` | `credito_presumido_producao_cbs` | zfm | cbs | credito_presumido | produto_art_454 | — | valor_operacao | 6 | não | `lc_e_decreto` | LC, art. 450, § 2º, I; Decreto, art. 531, § 1º, I |
| `ZFM-CRED-PRODUCAO-CBS-DEMAIS` | `credito_presumido_producao_cbs` | zfm | cbs | credito_presumido | demais_produtos | — | valor_operacao | 2 | não | `lc_e_decreto` | LC, art. 450, § 2º, II; Decreto, art. 531, § 1º, II |
| `ALC-ALIQ-ZERO-VENDA-PARA-AREA` | `aliquota_zero_venda_para_area` | alc | cbs_e_ibs | aliquota_zero | — | — | — | — | não | `lc_e_decreto` | LC, art. 463; Decreto, art. 537 |
| `ALC-ALIQ-ZERO-VENDA-DENTRO-DA-AREA` | `aliquota_zero_venda_dentro_da_area` | alc | cbs | aliquota_zero | — | — | — | — | não | `lc_e_decreto` | LC, art. 466; Decreto, art. 538 |
| `ALC-SUSP-IMPORTACAO-INDUSTRIA` | `suspensao_importacao_industria` | alc | cbs_e_ibs | suspensao | — | — | — | — | não | `lc_e_decreto` | LC, art. 461; Decreto, art. 536 |
| `ALC-CRED-IMPORTACAO-REVENDA-IBS` | `credito_presumido_importacao_revenda` | alc | ibs | credito_presumido | — | — | aliquota_ibs_importacao | 50 | não | `so_lc` | LC, art. 462, § 1º |
| `ALC-INCIDENCIA-IBS-ENTRADA` | `incidencia_ibs_entrada_area` | alc | ibs | incidencia_ibs_entrada | — | — | aliquota_que_incidiria | 70 | não | `so_lc` | LC, art. 464, § 1º, III |
| `ALC-CRED-AQUISICAO-SUL-SUDESTE` | `credito_presumido_aquisicao_origem_nacional` | alc | ibs | credito_presumido | — | sul_sudeste_exceto_es | valor_operacao | 7,5 | sim | `so_lc` | LC, art. 465, § 1º, I |
| `ALC-CRED-AQUISICAO-DEMAIS-REGIOES` | `credito_presumido_aquisicao_origem_nacional` | alc | ibs | credito_presumido | — | demais_regioes_e_es | valor_operacao | 13,5 | sim | `so_lc` | LC, art. 465, § 1º, II |
| `ALC-CRED-PRODUCAO-CBS` | `credito_presumido_producao_cbs` | alc | cbs | credito_presumido | — | — | valor_operacao | 6 | não | `lc_e_decreto` | LC, art. 467; Decreto, art. 539 |

Colunas comuns por tipo de benefício (provisórias; Q158-C5, C7, C8):

| Benefício | Inscrição no documento | Internamento | Prazos |
|---|---|---|---|
| Alíquota zero na venda para a área | sim (Decreto, arts. 529, § 2º, e 537, § 2º) | sim (arts. 529, § 6º, e 548) | 120 dias, até 210 com requerimento antes do vencimento (arts. 529, § 7º, e 537, § 7º) |
| Suspensão na importação | não | não | 48 meses para a conversão; 180 dias para o retorno das saídas excepcionadas (art. 528, §§ 2º e 5º) |
| Créditos presumidos (todos) | não | não | 60 meses de uso (LC, arts. 452 e 468, parágrafo único; Decreto, arts. 533 e 540); sem ressarcimento nem compensação com outro tributo |

## Anexo B. Cobertura dispositivo por dispositivo

| Dispositivo | O que decide | Onde fica |
|---|---|---|
| LC, arts. 370 a 372; Decreto, arts. 441 e 601 | Redutor do Senado e janelas de transição das compras | `redutor_compras_governamentais` (calendário); `Cad_Regra_Compra_Governamental` |
| LC, art. 472; Decreto, arts. 442 e 443 | Redutor e suas exceções | Colunas `Aplica_Redutor` e `Afasta_*` da regra; `Percentual_Redutor` na nota |
| LC, art. 473, §§ 1º a 3º; Decreto, arts. 439, §§ 1º a 2º, e 440 | Destinação por tipo de ente; exceção; importação | `Cad_Regra_Compra_Governamental`; marcas da nota; critério `aquisicao_presencial_dispensada` |
| LC, art. 473, §§ 4º a 6º; Decreto, art. 439, §§ 3º a 5º | Consórcio público e Comitê Gestor | `Equiparado_A`; a proporção entre os entes é do lado comprador (Q158-12) |
| Decreto, art. 439, § 6º | Fato gerador no pagamento | Documento 157 (`compra_ente_publico`) |
| LC, art. 442; Decreto, art. 435 | Habilitação da ZFM | `Cad_Habilitacao_Suframa` (`Atividade_Habilitada`, projeto, convalidação) |
| LC, art. 443; Decreto, art. 528 | Suspensão na importação (ZFM) | `Cad_Zfm_Alc_Regra`; `Mov_Zfm_Alc_Importacao_Suspensao`; hipótese 25 do documento 157 |
| LC, art. 444 | Crédito de IBS na importação para revenda (ZFM) | `Cad_Zfm_Alc_Regra`; `Mov_Credito_Presumido_Zfm` (`importacao_revenda`) |
| LC, art. 445; Decreto, art. 529 | Alíquota zero na venda para a ZFM | `Cad_Zfm_Alc_Regra`; `Mov_Zfm_Alc_Internamento`; hipótese 26 |
| LC, art. 446 | IBS de 70% na entrada no Amazonas | `Cad_Zfm_Alc_Regra` (`incidencia_ibs_entrada`); só LC |
| LC, art. 447 | Crédito de aquisição (ZFM) | `Cad_Zfm_Alc_Regra`; `Mov_Credito_Presumido_Zfm` (`aquisicao_origem_nacional`); fator do calendário |
| LC, art. 448; Decreto, art. 530 | Alíquota zero entre indústrias incentivadas | `Cad_Zfm_Alc_Regra` |
| LC, art. 449 | Crédito do intermediário local | `Cad_Zfm_Alc_Regra`; `Mov_Credito_Presumido_Zfm` |
| LC, art. 450; Decreto, art. 531 | Crédito da produção (IBS por período, CBS por item) | `Cad_Zfm_Alc_Regra`; `Mov_Zfm_Credito_Ibs_Periodo`; `Mov_Credito_Presumido_Zfm` |
| LC, art. 451; Decreto, art. 532 | CBS zero dentro da ZFM | `Cad_Zfm_Alc_Regra`; `Indicador_Zfmalc` na NFS-e (já existe) |
| LC, art. 452; Decreto, art. 533 | Uso do crédito e cinco anos | `Mov_Credito_Fiscal` (`Data_Limite_Utilizacao`); `Cad_Zfm_Alc_Regra.Prazo_Utilizacao_Meses` |
| LC, art. 453; Decreto, art. 534 | Demais operações seguem as regras gerais | Nada a registrar |
| LC, art. 454 | Produtos com IPI reduzido e crédito de 6% | `Cad_Habilitacao_Suframa_Produto.Eh_Produto_Art_454` |
| LC, art. 455 | Bens sem similar nacional | `Eh_Sem_Similar_Nacional` |
| LC, arts. 456 e 457; Decreto, art. 535 | Alíquota de referência; contrapartida do Amazonas | Fora do ERP (limites 5) |
| LC, arts. 458 a 460; Decreto, arts. 436 a 438 | ALC: prazo, áreas e habilitação | `Cad_Area_Incentivada`; `Cad_Habilitacao_Suframa` |
| LC, arts. 461 a 470; Decreto, arts. 536 a 542 | Benefícios das ALC | `Cad_Zfm_Alc_Regra` (8 linhas ALC); `Mov_Zfm_Alc_Internamento`; `Mov_Zfm_Alc_Importacao_Suspensao`; hipóteses 27 e 28 |
| LC, art. 471 | Devolução ao turista estrangeiro | Fora (limites 4) |
| LC, art. 474 | Fator de 2029 a 2032 nos três créditos | `percentual_credito_zfm` no calendário; `Sujeito_Fator_Transicao_Art_474` |
| Decreto, art. 432 | Prazo dos benefícios da ZFM | `Cad_Area_Incentivada.Data_Fim_Beneficios` |
| Decreto, art. 433 | Conceito de ZFM, indústria incentivada, bem intermediário e final | `Cad_Area_Incentivada_Municipio`; `Categoria_Produto` |
| Decreto, art. 434; LC, art. 441 | Bens fora do regime | Lista `zfm_alc_bens_excluidos` (carga vazia) |
| Decreto, arts. 543 a 549 | Internamento, procedimentos e verificações | `Mov_Zfm_Alc_Internamento` (o procedimento do Fisco não é do ERP) |
| Decreto, art. 550 | Licença prévia da Suframa na importação | `Mov_Zfm_Alc_Importacao_Suspensao.Numero_Licenca_Suframa` |
| Decreto, arts. 435, § 7º, e 438, § 8º | Comunicações da Suframa | `Mov_Habilitacao_Suframa_Ocorrencia` |

# Origem: documento 159

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Artigos da LC 227/2026 sem desenho, artigos mal extraídos, consulta, multas, ordem de aplicação e PNCT — Documento 159

> **O que este documento faz.** É o quinto da fila que você escolheu (156, 157, 150, 158, **159** e 160). Ele (1) **reextrai os nove artigos que o documento 138 não conseguiu ler** (14, 22, 28, 41, 59, 60, 195, 243 e 271); (2) **refaz a lista dos artigos "sem desenho"** com o texto da LC 227 e o texto consolidado do Planalto; (3) separa o que **entra em bloco já na fila**, o que já está coberto e o que não tem efeito; e (4) **propõe o desenho** do que é de fato novo: a ordem de aplicação dos institutos (art. 7º-A), a consulta e o contencioso (arts. 323-A a 323-M), as multas (arts. 341 a 341-H) e o PNCT (arts. 471-A a 471-C). **Nada foi aplicado ao dicionário**: continua na revisão 35 (1.138 entidades e 12.769 campos). O que você aprovar entra na revisão 36 no próximo "consolidar".

*Fontes: o texto da LC 227/2026 (Câmara dos Deputados), o texto consolidado da LC 214 do Planalto com as marcas da LC 227 (os dois textos legais que estão na sessão desde 03/11/2026), o dicionário na revisão 35 e os documentos 10, 14, 94, 115, 138, 155, 156, 157 e 158. Conferi cada artigo no texto da lei, e não no decreto.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **Os nove artigos mal extraídos, relidos:** **cinco não foram alterados pela LC 227** (14, 41, 195, 243 e 271 não têm marca da LC 227 nem no texto da lei nem no consolidado; o art. 14 do documento 138 era uma nota do CTN dentro do art. 6º, XII). **Quatro foram alterados e agora estão lidos:** o art. 22 (plataformas, §§ 13 a 15), o art. 28 (energia elétrica), o art. 59 (DTE unificado) e o art. 60 (documentos consolidados).
- **Correção ao documento 138.** A linha "art. 95 (plataformas)" da tabela de impacto ALTO descreve o texto do **art. 22, §§ 13 a 15**. O art. 95 da LC 214 (remessa internacional) **não tem marca da LC 227** em nenhuma das duas fontes. A Q138-6 já mandava o desenho das plataformas para o B7; só o número do artigo estava errado.
- **A lista dos 131 artigos.** O CSV do documento 138 (`conferencia_lc227_por_artigo.csv`, na pasta ERP-Revisao25) foi encontrado e comparado artigo por artigo (Anexo B, seção 9). Os dois têm 131 artigos e **124 coincidem**. O CSV traz sete que a minha lista não traz (7, 14, 41, 95, 195, 243 e 271), todos sem marca da LC 227 nas minhas fontes. A minha lista traz sete que o CSV não traz (3, 6, 7-A, 201, 341, 438 e 471); pesam o 7-A (ordem de aplicação) e o 341 (multa de ofício duplicada no regime especial). Os outros artigos que eu suspeitava ausentes (152, 217, 323-H a 323-M, 341-B, 350 e 493-A) estão no CSV.
- **Dos 131**, o documento 138 classificou 11 como ALTO e 30 como MÉDIO; três desses 41 (95, 195 e 243) não têm marca. **Dos outros 38, só 18 têm desenho ou decisão** (10 nos documentos 156, 157, 150 e 158, 7 na Q138 e o art. 471-C neste documento), 1 é parcial (64) e **19 só têm o destino apontado pelo documento 138, sem desenho** (Anexo B; a versão de 10/11/2026 dava os 38 como encaminhados, o que estava errado). Da minha lista, restam **93 artigos** (tabela da seção 3): **21 vão para desenho neste documento**, 14 entram em blocos já na fila, 13 já estão cobertos, 10 são texto de regra sem campo, 5 só entram com cliente, 23 não têm efeito no ERP e 7 viram pergunta.
- **Desenho proposto:** **5 entidades novas (62 campos)**, **10 campos novos em duas existentes** (`Cad_Cclasstrib` e `Mov_Auto_Infracao`), cinco domínios novos e um valor novo em `programa_conformidade` (`pnct`). Se tudo for aprovado: **1.143 entidades, 12.841 campos, 3.357 campos de referência (FK) e 349 domínios**.
- **A decisão que mais pesa é a das multas (Q159-4).** A D-N284 decidiu que o ERP só **registra** o auto de infração e não calcula multa. Respeitei isso (opção A: 8 campos em `Mov_Auto_Infracao`, sem tabela de multas). A opção B (catálogo das 28 penalidades, UPF e simulação) está descrita só na pergunta Q159-4 e só entra se você quiser rever a D-N284.
- **Perguntas:** Q159-1 a Q159-11 na seção 6, cada uma com recomendação. Dos contadores: Q159-C1 a Q159-C4. Da equipe: Q159-E1.

## 2. Os nove artigos mal extraídos, relidos

Li cada um no texto da LC 227 (parte que altera a LC 214, a partir do art. 174 da lei) e no consolidado do Planalto.

### 2.1 Resultado

| Art. | O que o documento 138 viu | O que o texto mostra | Destino |
|---|---|---|---|
| 14 | "Nota do CTN" | O art. 14 da LC 214 (alíquotas fixadas por lei de cada ente) **não tem marca**. O CTN, art. 14, é citado dentro do art. 6º, XII, alterado | Sem efeito |
| 22 | Alíneas faltando | **Alterado.** Inciso II (responsabilidade solidária da plataforma: não informa o § 5º, ou o fornecedor contribuinte não emite o documento), § 7º (a plataforma não responde pela diferença quando o split é possível e ela informa o que os §§ 5º e 6º pedem), §§ 8º e 9º revogados, § 13 (a plataforma pode optar, com anuência do fornecedor, por ser **substituta tributária**), § 14 (30 dias para emitir o documento; os acréscimos e a multa recaem só no fornecedor), § 15 (alíquota de referência na falta de informação, com acerto depois) | B7 |
| 28 | "Nota da Lei 5.764" | **Alterado.** Quem recolhe o IBS e a CBS da energia elétrica: a distribuidora (ambiente regulado e uso do sistema), o alienante (ambiente livre, ou adquirente fora do regime regular), o comercializador varejista ou o estabelecimento consumidor (compra multilateral) e a transmissora (transmissão e conexão); fornecimento da transmissão no momento do art. 10, § 3º | Pergunta Q159-9 |
| 41 | Conteúdo trocado | **Sem marca.** Define o regime regular | Sem efeito |
| 59 | Truncado | **Alterado:** § 5º, o Domicílio Tributário Eletrônico (art. 332) é **unificado no IBS e obrigatório** para todas as entidades e pessoas jurídicas sujeitas à inscrição no CNPJ | Texto de regra |
| 60 | Truncado | **Alterado:** § 7º, o ato conjunto do § 3º deve permitir **documentos fiscais consolidados** | Pergunta Q159-10 |
| 195 | Truncado | **Sem marca.** Títulos de dívida no regime de serviços financeiros | Sem efeito |
| 243 | Conteúdo era o art. 5º, §§ 9º e 10 | **Sem marca.** Plano de saúde de animais domésticos | Sem efeito |
| 271 | Conteúdo era o art. 7º-A | **Sem marca.** Cooperativas | Sem efeito |

### 2.2 O "art. 95" do documento 138

A tabela do documento 138 (seção 4) descreve o "art. 95" com o § 13 (a plataforma pode ser substituta tributária) e o § 14 (acréscimos só ao fornecedor). Esses parágrafos são do **art. 22**. O art. 95 da LC 214 trata da responsabilidade solidária do fornecedor na remessa internacional com tributação simplificada e **não foi alterado**. Corrijo no documento 14 e no 38: onde se lê art. 95 (plataformas), lê-se art. 22. A conclusão do documento 138 (os três valores de responsabilidade que o documento 70 propôs para `Cad_Participante_Plataforma_Fornecedor`, entidade que ainda não existe no dicionário, não cobrem a substituição tributária nem a alíquota provisória) **vale**, e o B7 a recebe.

## 3. Os artigos da LC 227 depois dos 41 do documento 138

Cada linha traz o assunto lido no texto e o destino. "Já coberto" significa que achei a entidade ou o documento que trata do assunto; **não conferi campo a campo** o texto novo contra a entidade, só o assunto e os números que a LC 227 trouxe (por exemplo, 3,65% do art. 487 e R$ 600 do art. 260).

| Art. | Assunto | Destino | Observação |
|---|---|---|---|
| 3 | § 3º: locação, arrendamento e cessão temporária são fornecimento | Já coberto | Locação já tratada (documentos 34 e 41; D-N33 e D-N60). |
| 4 | §§ 4º e 6º: ativo não circulante e atividade não habitual; pessoa física contribuinte fora da atividade | Texto de regra, sem campo | A qualificação por vigência já guarda a condição (`Cad_Participante_Qualificacao_Cbs`); regra do Motor. |
| 6 | XII: contribuições associativas estatutárias não são fornecimento | Texto de regra, sem campo | Entra como linha de classificação (carga) se o contador confirmar. |
| 7-A | Ordem de aplicação e cumulação dos institutos | Desenho neste documento | Seção 4.1. |
| 12 | § 9º: base da energia elétrica multilateral é a liquidação da CCEE | Já coberto | `Mov_Energia_Ccee_Liquidacao` (documento 156, Q156-9). |
| 22 | §§ 13 a 15: plataforma digital substituta tributária; alíquota de referência na falta de informação | B7 (marketplace e PSP) | É o texto que o documento 138 chamou de "art. 95" (seção 2.2). |
| 28 | Energia elétrica: quem recolhe (distribuidora, alienante, comercializador varejista, estabelecimento consumidor, transmissora) | Pergunta | Q159-9. |
| 34 | V, a: quem segrega e recolhe no split | Texto de regra, sem campo | Depende da volta do split (D-N282). |
| 58 | §§ 4º e 5º: gratuidade do acesso aos mecanismos de integração; custo das transações extras | Sem efeito no ERP | Direito do contribuinte; sem dado a guardar. |
| 59 | § 5º: Domicílio Tributário Eletrônico unificado e obrigatório para todo CNPJ | Texto de regra, sem campo | O ERP já recebe mensagens do DTE (`Mov_Caixa_Postal_Fiscal`); a regra é de aviso. |
| 60 | § 7º: o ato conjunto deve permitir documentos fiscais consolidados | Pergunta | Q159-10. |
| 71 | Alíquota da importação igual à da aquisição no País; ressalva do art. 126, § 6º (RTS) | B1 (comércio exterior) | — |
| 73 | Parágrafo único: responsabilidade excluída por caso fortuito ou força maior | Texto de regra, sem campo | Aviso do Motor; sem campo. |
| 76 | § 3º: pagamento posterior para OEA e para remessas no RTS | B1 (comércio exterior) | Prazo parametrizado no B1. |
| 98 | Abastecimento de aeronave em tráfego internacional é exportação | B1 (comércio exterior) | — |
| 98-A | Regimes aduaneiros especiais aplicados a bens com destino ao exterior | B1 (comércio exterior) | — |
| 98-B | Suspensão vira alíquota zero com a destruição do bem sob controle aduaneiro | B1 (comércio exterior) | — |
| 116 | § 5º vetado | Sem efeito no ERP | — |
| 117 | § 2º, I: o consumo do cashback exclui o que está sujeito ao Imposto Seletivo | Texto de regra, sem campo | Regra do cálculo do cashback; sem campo. |
| 149 | Automóvel para taxista e para pessoa com deficiência ou TEA: limite de R$ 200.000 e benefício até R$ 100.000 (inciso II) | Desenho neste documento | `Cad_Parametro_Legal_Ibs_Cbs` (seção 4.2); o dicionário não tinha esses números. |
| 152 | Intervalo mínimo de 3 anos para o inciso II (2 anos para o táxi) | Desenho neste documento | `Cad_Parametro_Legal_Ibs_Cbs`. |
| 156 | Alíquota zero na pesquisa e desenvolvimento por ICT sem fins lucrativos e fundação de apoio | Texto de regra, sem campo | Linha de classificação (carga); o registro do ICT já cabe em `Numero_Comprovante` da qualificação. |
| 201 | Arrendamento mercantil: base no regime de caixa, na medida do recebimento | B4 (serviços financeiros) | Liga ao arrendamento mercantil previsto no B0b-2 (`Cad_Arrendamento_Mercantil` ainda não existe). |
| 212 | FGTS: alíquotas nacionais uniformes por ano (1,0% em 2027 a 2028 até a regra de 2033) | B4 (serviços financeiros) | Parâmetro com vigência por ano. |
| 214 | §§ 3º e 6º: base do arranjo de pagamento é a remuneração recebida do credenciado, do instituidor ou de outros participantes | B4 (serviços financeiros) | — |
| 217 | Revogado | Sem efeito no ERP | — |
| 218-A | Regulamento: prazos e retenção do instituidor e dos participantes do arranjo | B4 (serviços financeiros) | — |
| 219-A | Programa de fidelização: base é o valor dos pontos emitidos menos o resgatado; sem crédito ao adquirente | B4 (serviços financeiros) | — |
| 231 | Importação de serviço financeiro com alíquota zero (§ 1º, IV; § 3º) | B4 (serviços financeiros) | — |
| 233 | Soma das alíquotas dos serviços financeiros: 10,85% em 2027 e 2028 a 12,50% em 2033 | B4 (serviços financeiros) | Parâmetro com vigência por ano. |
| 238 | Plano de saúde: parágrafo único sobre o crédito do contratante (art. 57, § 3º, IV, f) | B4 (serviços financeiros) | — |
| 252 | Permuta de imóveis: torna tributada; § 5º-A (contribuinte e não contribuinte) | Já coberto | `Mov_Permuta_Imovel` (Bloco 2, revisão 15) já traz `Contraparte_Regime_Regular` e as regras do redutor. |
| 258 | Redutor de ajuste: valor de aquisição; § 10 (manutenção na compra de contribuinte) | Já coberto | `Cad_Imovel_Redutor_Ajuste` (Bloco 2). |
| 260 | Redutor social da locação residencial de R$ 600 por mês | Já coberto | Já no documento 10, seção do Bloco 2. |
| 321 | §§ 2º a 4º: pedido de harmonização da interpretação | Sem efeito no ERP | Órgão público. |
| 322 | Fórum de Harmonização Jurídica das Procuradorias | Sem efeito no ERP | Órgão público. |
| 323-A a 323-F | Consulta tributária | Desenho neste documento | Seção 4.3. |
| 323-G a 323-M | Recurso especial e incidente de uniformização | Desenho neste documento | Seção 4.4. |
| 325 | § 4º: ambiente nacional guarda respostas e documentos entregues à fiscalização | Sem efeito no ERP | Direito do contribuinte; sem dado a guardar. |
| 327-A | Suframa fiscaliza o processo produtivo básico por servidores efetivos | Sem efeito no ERP | Órgão público. |
| 341 | Regime especial de fiscalização duplica a multa de ofício | Desenho neste documento | Campo em `Mov_Auto_Infracao` (seção 4.6). |
| 341-A | Conceito de infração | Texto de regra, sem campo | — |
| 341-B | A multa punitiva se calcula depois do acréscimo do art. 29, § 2º, II | Já coberto | `Cad_Acrescimo_Legal_Cbs.Multa_Punitiva_Apos_Juros` (documento 157). |
| 341-C | UPF de R$ 200,00, atualizada pelo IPCA | Pergunta | Q159-4 (só na opção B). |
| 341-D | Penalidades cumulativas; multa de mora afastada até a notificação | Já coberto | `Cad_Acrescimo_Legal_Cbs.Multa_Mora_Afastada_Com_Multa_Punitiva`. |
| 341-E | As penalidades não excluem cobrança do tributo nem outras medidas | Texto de regra, sem campo | — |
| 341-F | Multa de ofício de 75%, 100% e 150% | Desenho neste documento | Anexo A e seção 4.6. |
| 341-G | 24 penalidades de obrigação acessória (22 incisos; IV e XVII têm duas alíneas), mais 4 de ofício no art. 341-F | Desenho neste documento | Anexo A e seção 4.6. |
| 341-H | Redução da multa por pagamento ou parcelamento (20% a 60%) | Desenho neste documento | Seções 4.2 e 4.6. |
| 344 | Alíquota de referência do IBS para o art. 189, § 2º, e arts. 485 a 487 | Sem efeito no ERP | Cálculo do Senado; a alíquota de referência já é parâmetro. |
| 350 | Receita de referência da União | Sem efeito no ERP | Cálculo das alíquotas de referência. |
| 361 a 365 | Fixação das alíquotas de referência estadual e municipal de 2029 a 2033 | Sem efeito no ERP | Cálculo do Senado. |
| 384 | Compensação dos titulares de benefícios onerosos de ICMS (2029 a 2032) | Só com cliente (D-N68) | Entidade só se houver cliente com benefício oneroso. |
| 392 | A RFB reconhece e paga a compensação em até 60 dias | Só com cliente (D-N68) | Idem. |
| 414 | III, c; VI: Imposto Seletivo, base dos fumígenos e valor de mercado | Pergunta | Q159-11. |
| 424 | I: fabricante é o contribuinte do IS | Pergunta | Q159-11. |
| 434 | § 2º-A: importação de fumígenos, base é a maior entre duas | Pergunta | Q159-11. |
| 438 | Regulamento do IS editado pelo Executivo | Sem efeito no ERP | — |
| 440 | II: indústria incentivada na ZFM habilitada na Suframa | Já coberto | `Cad_Habilitacao_Suframa` (documento 158). |
| 442 | Inscrição e projeto técnico-econômico na Suframa | Já coberto | Idem. |
| 460 | Idem para as áreas de livre comércio | Já coberto | Idem. |
| 471 | Devolução do IBS e da CBS ao turista estrangeiro | Pergunta | Q159-7. |
| 471-A | PNCT instituído; adesão voluntária por critérios do regulamento | Desenho neste documento | Seções 4.5 e 4.7. |
| 471-B | Objetivos do PNCT | Texto de regra, sem campo | — |
| 471-D | Penalidades do prestador de pagamento no split | Só com cliente (D-N68) | Q159-6; B7 (PSP). |
| 471-E | Prática reiterada e penalidades do órgão regulador | Só com cliente (D-N68) | Q159-6. |
| 471-F | Impugnação (20 dias úteis) e recurso hierárquico (10) do prestador | Só com cliente (D-N68) | Q159-6. |
| 475 | §§ 7º e 10: subsídios à avaliação quinquenal | Sem efeito no ERP | — |
| 481 | § 2º: escolha dos representantes municipais no CGIBS provisório | Sem efeito no ERP | Órgão público. |
| 482 | CGIBS provisório | Sem efeito no ERP | Órgão público. |
| 482-A | Mandatos do CGIBS provisório até 31/03/2027 | Sem efeito no ERP | Órgão público. |
| 483 | Custeio do Conselho Superior | Sem efeito no ERP | Órgão público. |
| 484 | Aporte da União de até R$ 3,8 bilhões | Sem efeito no ERP | Órgão público. |
| 485 | Incorporação com patrimônio de afetação: opção pela receita recebida | Já coberto | Documento 10, Bloco 2 (arts. 485, 486 e 488). |
| 486 | Parcelamento do solo: opção pela receita recebida | Já coberto | Idem. |
| 487 | §§ 2º e 12: 3,65% da receita bruta recebida e repartição | Já coberto | Idem; o percentual de 3,65% confere com o texto do Bloco 2. |
| 493-A | Associação pública especial da RFB e do CGIBS | Sem efeito no ERP | Órgão público. |
| 542 | Revogações a partir de 01/01/2027 (LC 7, 17 e 70) | Sem efeito no ERP | A transição do PIS e da Cofins já está na D-N175. |

| Destino | Artigos |
|---|---|
| Desenho neste documento | 21 |
| B1 (comércio exterior) | 5 |
| B4 (serviços financeiros) | 8 |
| B7 (marketplace e PSP) | 1 |
| Já coberto | 13 |
| Texto de regra, sem campo | 10 |
| Só com cliente (D-N68) | 5 |
| Sem efeito no ERP | 23 |
| Pergunta | 7 |
| **Total** | **93** |

**Blocos que recebem artigos.** O B1 recebe 71, 76, 98, 98-A e 98-B; o B4, 201, 212, 214, 218-A, 219-A, 231, 233 e 238; o B7, o 22 (§§ 13 a 15) e, quando vier, o 471-D a 471-F. Isso é leitura minha de **onde cada assunto mora na LC 214** (os arts. 182 a 238 são o título dos serviços financeiros e dos regimes ligados a ele, que o documento 94 pôs no B4); a Q159-8 pede a sua confirmação.

## 4. O desenho proposto

Regras que valem para as cinco entidades e as duas alterações: o ERP **avisa e não bloqueia**; carga provisória até o contador validar (`Situacao_Dado`); domínios abertos em `Cad_Classe_Sistema` (valor novo = linha nova, só carga); parâmetros com vigência; o lado dos órgãos públicos (CGIBS, RFB, Carf, Câmara Nacional) **fica fora** (D-N68).

### 4.1. Cad_Instituto_Beneficio_Ordem

A ordem em que os cinco institutos que mudam a tributação de uma operação se aplicam quando mais de um cabe (LC 214, art. 7º-A, incluído pela LC 227): redução a zero, suspensão com conversão em alíquota zero, isenção, diferimento e redução de alíquota distinta. Cinco linhas de carga. O Motor lê a ordem desta tabela para desempatar regras que se sobrepõem; a `Prioridade` do `Cad_Motor_Regra` continua sendo o desempate dentro do mesmo instituto.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Instituto_Beneficio_Ordem** | *identificador* | — |
| **ID_Instituto_Beneficio_Ordem_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Instituto_Beneficio_Ordem_Versao). ID_Instituto_Beneficio_Ordem é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2. |
| **ID_Instituto** | *referência (Cad_Classe_Sistema, domínio = instituto_beneficio_ibs_cbs) — identidade* | reducao_a_zero, suspensao_com_conversao, isencao, diferimento, reducao_de_aliquota_distinta. Domínio novo, cinco valores. |
| **Ordem** | *número* | 1 a 5, na ordem do art. 7º-A (incisos I a V). Menor número prevalece. |
| **Fundamento_Legal** | *texto* | LC 214, art. 7º-A, incisos I a V. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**10 campos.**

### 4.2. Cad_Parametro_Legal_Ibs_Cbs

Um catálogo único dos números de lei do IBS e da CBS que não pertencem a nenhuma obrigação acessória (os que pertencem ficam em `Cad_Obrigacao_Parametro_Definicao`, documento 155): prazos do processo (consulta, recurso especial, harmonização), limites do automóvel de pessoa com deficiência e do táxi, e os percentuais de redução da multa. Uma linha por número, com vigência; quem precisar de um número novo cria uma linha, e não uma tabela. Carga provisória de 16 linhas (seção 4.2).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Parametro_Legal_Ibs_Cbs** | *identificador* | — |
| **ID_Parametro_Legal_Ibs_Cbs_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Parametro_Legal_Ibs_Cbs_Versao). ID_Parametro_Legal_Ibs_Cbs é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2. |
| **Codigo** | *código (60) — identidade* | Estável, em minúsculas, por exemplo prazo_consulta_pagamento_sem_penalidade. É o que o Motor e as telas leem. |
| **Rotulo** | *texto* | O nome na tela. |
| **Valor_Numerico** | *número* | O valor, na unidade abaixo. |
| **Unidade** | *enumeração {dias_corridos, dias_uteis, anos, reais, percentual}* | Decide como a tela mostra o valor e como o Motor o lê. |
| **Fundamento_Legal** | *texto* | Artigo, parágrafo e inciso de onde vem o número. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**12 campos.**

**Carga proposta (16 linhas, todas provisórias, vigência inicial na da lei):**

| Código | Valor | Unidade | Fundamento |
|---|---|---|---|
| prazo_consulta_pagamento_sem_penalidade | 15 | dias corridos | Art. 323-C, parágrafo único, I |
| prazo_recurso_especial | 10 | dias úteis | Art. 323-G |
| prazo_harmonizacao_decisao | 90 | dias úteis | Art. 321, § 3º |
| prazo_minuta_consulta_outro_orgao | 30 | dias corridos | Art. 323-B, § 1º (prorrogável uma vez por igual período) |
| automovel_pcd_preco_maximo | 200.000 | reais | Art. 149, § 2º, II |
| automovel_pcd_beneficio_maximo | 100.000 | reais | Art. 149, § 2º, II |
| automovel_pcd_intervalo_minimo | 3 | anos | Art. 152, II (redação da LC 227) |
| automovel_taxi_intervalo_minimo | 2 | anos | Art. 152, I (sem mudança; entra por coerência) |
| reducao_multa_pagamento_ate_impugnacao_padrao | 50 | percentual | Art. 341-H, I |
| reducao_multa_parcelamento_ate_impugnacao_padrao | 40 | percentual | Art. 341-H, II |
| reducao_multa_pagamento_apos_impugnacao_padrao | 30 | percentual | Art. 341-H, III |
| reducao_multa_parcelamento_apos_impugnacao_padrao | 20 | percentual | Art. 341-H, IV |
| reducao_multa_pagamento_ate_impugnacao_conformidade | 60 | percentual | Art. 341-H, § 1º (PNCT ou bons antecedentes) |
| reducao_multa_parcelamento_ate_impugnacao_conformidade | 50 | percentual | Art. 341-H, § 1º |
| reducao_multa_pagamento_apos_impugnacao_conformidade | 40 | percentual | Art. 341-H, § 1º |
| reducao_multa_parcelamento_apos_impugnacao_conformidade | 30 | percentual | Art. 341-H, § 1º |

O inciso II do § 1º do art. 341-H manda aplicar o percentual maior a quem tem "bons antecedentes fiscais, **nos termos do regulamento**", e o regulamento não existe. Por isso a tela só **avisa** que a hipótese pode valer; quem decide é o contador.

### 4.3. Mov_Processo_Consulta_Tributaria

A consulta sobre a legislação do IBS e da CBS que a empresa formula (LC 214, arts. 323-A a 323-F, incluídos pela LC 227), 1:1 com o `Cad_Processo` (Tipo_Processo = administrativo, área tributária). O processo guarda número, partes, andamento e prazos; esta extensão guarda o que é próprio da consulta e que decide os efeitos do art. 323-C (nenhum procedimento fiscal sobre a espécie consultada e pagamento sem penalidade em 15 dias) e do art. 323-D (consulta que não produz efeito). A consulta não suspende o prazo de recolhimento (art. 323-D); por isso a estrutura não tem campo de suspensão.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Consulta** | *identificador* | — |
| **ID_Processo** | *referência (Cad_Processo)* | 1:1. O processo administrativo a que a consulta pertence (relação 1:1). |
| **Tributos_Consultados** | *enumeração {cbs, ibs, ibs_e_cbs}* | O art. 323-B prevê a resposta conjunta da RFB e do CGIBS quando há matéria comum. |
| **Orgao_Competente** | *enumeração {rfb, cgibs, conjunto}* | Quem emite a solução (art. 323-B). |
| **Materia_De_Direito** | *texto* | A matéria de direito objeto da dúvida (art. 323-A, § 1º, II). Cada consulta trata de uma só matéria, salvo questões conexas (§ 2º). |
| **Descricao_Do_Fato** | *texto* | O fato determinado, completa e exatamente descrito (art. 323-A, caput). A descrição incompleta tira o efeito da consulta (art. 323-D, II). |
| **Data_Fato_Gerador** | *data, opcional* | Se o fato gerador já ocorreu (art. 323-A, § 1º, III). |
| **Declarou_Procedimento_Fiscal** | *booleano* | A declaração de existência ou não de procedimento fiscal contra o consulente (art. 323-A, § 1º, IV). Consulta feita depois de iniciado o procedimento não produz efeito (art. 323-D, VI). |
| **Data_Protocolo** | *data* | A data do protocolo. Os efeitos do art. 323-C exigem protocolo até o vencimento da obrigação a que a consulta se refere. |
| **Data_Vencimento_Obrigacao** | *data, opcional* | O vencimento da obrigação a que a consulta se refere; com a data do protocolo, o ERP avisa se os efeitos do art. 323-C estão em risco. Aviso, não bloqueio. |
| **Situacao** | *enumeração {protocolada, em_harmonizacao, respondida, ineficaz, revogada}* | em_harmonizacao: a minuta foi ao Comitê de Harmonização e a consulta fica suspensa até a resolução (art. 323-B, § 2º). ineficaz: o motivo vai no campo abaixo. A solução é definitiva e não admite recurso (art. 323-F). |
| **Data_Ciencia_Resposta** | *data, opcional* | A ciência da solução. Dela contam os 15 dias de pagamento sem penalidade (art. 323-C, parágrafo único, I; prazo em Cad_Parametro_Legal_Ibs_Cbs). |
| **Aceitacao_Tacita** | *booleano, opcional* | Verdadeiro quando a solução saiu em conjunto por aceitação tácita de um dos órgãos, passados 30 dias sem manifestação (art. 323-B, § 3º). |
| **ID_Motivo_Ineficacia** | *referência (Cad_Classe_Sistema, domínio = motivo_ineficacia_consulta), opcional* | Só quando Situacao = ineficaz: dados inexatos, fato não descrito exata e completamente, protelatória, exigência formal não suprida, inconstitucionalidade ou negativa de aplicação, formulada após o início de procedimento fiscal (art. 323-D, parágrafo único, I a VI). Domínio novo, seis valores. |
| **Data_Pagamento_Conforme_Resposta** | *data, opcional* | Quando o tributo devido segundo a resposta foi pago. O ERP compara com o prazo de 15 dias e avisa; a perda da isenção de penalidade é conclusão do contador. |
| **Observacao** | *texto, opcional* | — |

**16 campos.**

### 4.4. Mov_Processo_Uniformizacao

O recurso especial e os incidentes de uniformização da jurisprudência administrativa comum ao IBS e à CBS (LC 214, arts. 323-G a 323-M, incluídos pela LC 227), ligados ao `Cad_Processo` em que a decisão foi proferida. A Câmara Nacional de Integração do Contencioso, o CGIBS e o Carf são órgãos públicos e ficam fora (D-N68); a empresa registra só o que ela, ou a Fazenda contra ela, propõe. O efeito sobre a exigibilidade é regra de Tipo, e não campo: o recurso especial suspende a exigibilidade (art. 323-G, § 4º); o incidente de matéria repetitiva não suspende (art. 323-J, parágrafo único); o incidente contra a decisão que deixou de aplicar provimento vinculante suspende (art. 323-L, parágrafo único).

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Uniformizacao** | *identificador* | — |
| **ID_Processo** | *referência (Cad_Processo)* | O processo cuja decisão se ataca ou cujo julgamento gera o incidente. |
| **Tipo** | *enumeração {recurso_especial, incidente_materia_repetitiva, incidente_provimento_vinculante}* | Decide o efeito sobre a exigibilidade do crédito (descrição da entidade). O ERP avisa que a exigibilidade está suspensa; a suspensão é regra do Tipo e não se grava em Mov_Processo_Suspensao (Q159-E1). |
| **Quem_Propos** | *enumeração {fazenda_publica, sujeito_passivo, presidente_de_orgao}* | Arts. 323-G, § 3º, 323-J e 323-L. O sujeito passivo só propõe o recurso especial e o incidente contra a decisão que deixou de aplicar provimento vinculante. |
| **Data_Interposicao** | *data* | — |
| **Data_Ciencia_Decisao_Recorrida** | *data, opcional* | Do recurso especial: o prazo é de 10 dias úteis (art. 323-G; Cad_Parametro_Legal_Ibs_Cbs). O ERP avisa o prazo; não bloqueia. |
| **Numero_Decisao_Paradigma** | *texto, opcional* | A decisão paradigma, cuja ementa a petição deve transcrever (art. 323-G, § 2º). |
| **Situacao** | *enumeração {interposto, admitido, julgado, nao_conhecido}* | — |
| **Data_Julgamento** | *data, opcional* | — |
| **Numero_Sumula** | *texto, opcional* | A súmula de caráter vinculante publicada no DOU, quando o incidente de matéria repetitiva fixa tese (art. 323-H, § 1º). |
| **Observacao** | *texto, opcional* | — |

**11 campos.**

### 4.5. Cad_Programa_Conformidade_Beneficio

O que cada programa de conformidade pode dar a quem participa dele, uma linha por programa e tipo de benefício. Serve ao PNCT (LC 214, arts. 471-A a 471-C, incluídos pela LC 227), cujo art. 471-C diz que o programa "poderá prever" sete tipos de benefício e deixa o resto para ato conjunto do CGIBS e da RFB que ainda não existe; serve também ao Confia, ao Sintonia e ao OEA quando o contador mapear os benefícios deles. A carga fica vazia até o ato sair; as linhas nascem provisórias e o contador valida. A participação da empresa é de `Cad_Empresa_Programa_Conformidade` (programa = pnct).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Programa_Conformidade_Beneficio** | *identificador* | — |
| **ID_Programa_Conformidade_Beneficio_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Programa_Conformidade_Beneficio_Versao). ID_Programa_Conformidade_Beneficio é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2. |
| **ID_Programa** | *referência (Cad_Classe_Sistema, domínio = programa_conformidade) — identidade* | confia, sintonia, oea e, com este documento, pnct. |
| **ID_Tipo_Beneficio** | *referência (Cad_Classe_Sistema, domínio = tipo_beneficio_programa_conformidade) — identidade* | Domínio novo, sete valores do art. 471-C: prazo ampliado de obrigação acessória; prioridade em pedido de ressarcimento; redução de penalidade; análise prioritária de consulta; menos exigência documental; flexibilização da verificação do valor de mercado entre partes relacionadas (art. 5º, § 7º); outro, por regulamento. |
| **Descricao** | *texto* | O benefício como o ato o descreve. |
| **Percentual_Beneficio** | *número, opcional* | Quando o benefício é um percentual (por exemplo, as reduções maiores da multa do art. 341-H, § 1º, que ficam em Cad_Parametro_Legal_Ibs_Cbs). |
| **Ato_Regulamentador** | *texto, opcional* | O ato conjunto que regulamentou o benefício. Vazio enquanto o ato não existe. |
| **Fundamento_Legal** | *texto* | LC 214, art. 471-C, inciso e parágrafo. |
| **Situacao_Dado** | *enumeração {provisorio, validado}* | A carga sai provisória até o contador validar. |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A validação do contador (área validacao_dado_legal). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**13 campos.**

### 4.6 Alterações em existentes

#### Cad_Cclasstrib (+2 campos)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Instituto_Beneficio** | *referência (Cad_Classe_Sistema, domínio = instituto_beneficio_ibs_cbs), opcional* | O instituto que a classificação aplica (redução a zero, suspensão com conversão, isenção, diferimento ou redução distinta). Vazio na classificação de tributação regular. Dá ao Motor a ordem do art. 7º-A por Cad_Instituto_Beneficio_Ordem. |
| **Admite_Cumulacao_Reducao** | *booleano, opcional* | Verdadeiro só quando a lei prevê expressamente a cumulação desta redução com outra (art. 7º-A, parágrafo único, I). Sem previsão, prevalece a maior redução (II). Vazio no que não é redução. |

#### Mov_Auto_Infracao (+8 campos)

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Tipo_Penalidade** | *referência (Cad_Classe_Sistema, domínio = tipo_penalidade_ibs_cbs), opcional* | A penalidade aplicada, entre as 28 dos arts. 341-F e 341-G (anexo A). Registro do que o auto diz; o ERP não calcula a multa (D-N284). |
| **Percentual_Multa_Aplicado** | *número, opcional* | Quando o auto aplica percentual (75, 100 ou 150 no art. 341-F; 33, 66 ou 100 no art. 341-G). |
| **Valor_Penalidade** | *número, opcional* | O valor da penalidade como consta do auto, em reais. |
| **Reincidencia_Especifica** | *booleano, opcional* | O auto aplicou a majoração de 50% do art. 341-G, § 1º. |
| **Em_Regime_Especial_Fiscalizacao** | *booleano, opcional* | A infração foi cometida durante o regime especial de fiscalização; a multa de ofício do IBS e da CBS fica duplicada (art. 341, § 1º). |
| **ID_Hipotese_Reducao** | *referência (Cad_Classe_Sistema, domínio = hipotese_reducao_multa), opcional* | A hipótese do art. 341-H em que a multa foi paga com redução: pagamento ou parcelamento, antes ou depois do prazo de impugnação. Domínio novo, quatro valores. |
| **Percentual_Reducao_Aplicado** | *número, opcional* | O percentual da redução, como o pagamento a aplicou. O ERP compara com o valor de Cad_Parametro_Legal_Ibs_Cbs (50, 40, 30 e 20; ou 60, 50, 40 e 30 com PNCT ou bons antecedentes) e avisa se diferir. |
| **Valor_Penalidade_Paga** | *número, opcional* | O valor efetivamente pago da penalidade, depois da redução. |

**Domínios novos em `Cad_Classe_Sistema`:** `instituto_beneficio_ibs_cbs` (5 valores), `motivo_ineficacia_consulta` (6), `tipo_beneficio_programa_conformidade` (7), `tipo_penalidade_ibs_cbs` (28, anexo A) e `hipotese_reducao_multa` (4). **Valor novo** em `programa_conformidade`: `pnct`, "Programa Nacional de Conformidade Tributária" (LC 214, art. 471-A). Em `Mov_Auto_Infracao`, o campo `Tipo_Registro` continua com os dois valores.

**Regra do Motor (aviso, não programado):** ao pagar uma penalidade com redução, o ERP compara `Percentual_Reducao_Aplicado` com o parâmetro da hipótese e, se a empresa tem participação ativa em `Cad_Empresa_Programa_Conformidade` com programa `pnct` na data, mostra também o percentual de conformidade. O aviso entra no anexo dos avisos do documento 10, como os 18 dos documentos 175 e 176.

### 4.7 O PNCT e a Q116-6

A Q116-6 deixou `Participa_Pnct` esperando o B0b (LC 225). O PNCT, porém, é da **LC 214** (art. 471-A, incluído pela LC 227), e não da LC 225. Proponho que **não exista** o campo `Participa_Pnct`: a participação é uma linha de `Cad_Empresa_Programa_Conformidade` com programa `pnct`, que já tem situação (admitida, em processo de exclusão, excluída), ato de admissão, ato de exclusão, vigência e validação, e dá a mesma resposta pela data. Conferi que **nenhum campo `Participa_Pnct` existe** na revisão 35, então a Q116-6 não deixou nada a desfazer. O art. 471-C, parágrafo único, diz que os benefícios dos incisos II, III e V valem, para o IBS e a CBS, **exclusivamente no âmbito do PNCT**; por isso a tabela de benefícios guarda o programa de cada um.

## 5. Anexo A: as 28 penalidades dos arts. 341-F e 341-G (carga do domínio `tipo_penalidade_ibs_cbs`)

Todas provisórias. "Tributo de referência" é o valor do art. 341-G, § 5º: a alíquota de referência vezes o valor da operação, ainda que imune, isenta, de alíquota zero, reduzida, diferida ou suspensa; em 2026, 6% da operação para a CBS e 12% para o IBS; de 2027 a 2032, para o IBS, o dobro da alíquota de referência da CBS.

| Código | Dispositivo | Penalidade |
|---|---|---|
| oficio_75_tributo_nao_pago | 341-F, I | 75% do tributo não declarado ou declarado a menor e não pago |
| oficio_75_credito_indevido | 341-F, II | 75% do crédito indevido |
| oficio_100_sonegacao_fraude | 341-F, § 1º, I | 100% (sonegação, fraude, simulação ou conluio) |
| oficio_150_reincidente | 341-F, § 1º, II | 150% (reincidência) |
| inscricao_cadastro_nao_feita | 341-G, I | 10 UPF |
| domicilio_principal_nao_atualizado | 341-G, II | 10 UPF por infração |
| estabelecimento_nao_comunicado | 341-G, III | 10 UPF por infração |
| arquivo_atraso_sem_intimacao | 341-G, IV, a | 20 UPF por período de apuração |
| arquivo_atraso_com_intimacao | 341-G, IV, b | 30 UPF por período e por intimação |
| software_fiscal_irregular_uso | 341-G, V | 100 UPF por equipamento |
| software_fiscal_irregular_fornecimento | 341-G, VI | 150 UPF por equipamento |
| medicao_volume_irregular | 341-G, VII | 100 UPF por equipamento |
| inutilizacao_nao_comunicada | 341-G, VIII | 1 UPF por número |
| confirmacao_operacao_omitida | 341-G, IX | 1 UPF por documento |
| embaraco_fiscalizacao | 341-G, X | 50 UPF por evento |
| bem_sem_documento_fiscal | 341-G, XI | 100% do tributo de referência |
| documento_usado_mais_de_uma_vez | 341-G, XII | 100% do tributo de referência |
| documento_nao_idoneo | 341-G, XIII | 66% do tributo de referência |
| documento_falsificado_ou_extraviado | 341-G, XIV | 100% do tributo de referência |
| credito_indevido_nao_estornado | 341-G, XV | 66% do crédito |
| documento_entrada_nao_emitido | 341-G, XVI | 100% do tributo de referência |
| cancelamento_apos_fato_gerador | 341-G, XVII, a | 66% do tributo de referência |
| cancelamento_apos_prazo | 341-G, XVII, b | 33% do tributo de referência |
| dpec_valor_divergente | 341-G, XVIII | 33% do valor da diferença |
| informacao_comercio_exterior_omitida | 341-G, XIX | 100 UPF por informação; teto de 1% do valor da operação, piso de 50 UPF (§ 7º, III) |
| dispositivo_seguranca_violado | 341-G, XX | 10 UPF por dispositivo |
| controle_zfm_alc_descumprido | 341-G, XXI | 66% do tributo de referência |
| instalacao_credenciada_zfm_sem_requisito | 341-G, XXII | 20 UPF por requisito exigido |

Majoração de 50% na **reincidência específica** em qualquer inciso do art. 341-G (mesmo inciso, dentro de 3 anos do lançamento anterior; § 1º e § 2º). Não se aplica o inciso IV a mera falha ou erro material (§ 4º).

## 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q159-1** | Aceita a **lista refeita** dos 131 artigos (seção 3) e a conciliação com o CSV do documento 138 (Anexo B), com os cinco artigos sem marca (14, 41, 195, 243 e 271) e a **correção do "art. 95" para art. 22** (seção 2.2)? | Sim. O CSV do documento 138 foi comparado (Anexo B). |
| **Q159-2** | **Ordem de aplicação (art. 7º-A):** criar `Cad_Instituto_Beneficio_Ordem` (5 linhas, 10 campos) e os dois campos em `Cad_Cclasstrib`, e aplicar a ordem pelo Motor? | Sim. A ordem e a cumulação são regra de lei com vigência; sem a tabela, ficariam escondidas no código. |
| **Q159-3** | **Consulta e contencioso:** criar `Mov_Processo_Consulta_Tributaria` (16 campos), `Mov_Processo_Uniformizacao` (11) e o catálogo único `Cad_Parametro_Legal_Ibs_Cbs` (12 campos, 16 linhas de carga), ligados ao `Cad_Processo` do Jurídico? | Sim. A empresa precisa acompanhar os 15 dias sem penalidade e a suspensão da exigibilidade; o `Cad_Processo` já aceita processo administrativo. |
| **Q159-4** | **Multas:** (A) manter a D-N284 e só **registrar** a penalidade em `Mov_Auto_Infracao` (+8 campos, 28 penalidades como domínio), ou (B) criar o catálogo de penalidades com UPF (`Cad_Infracao_Regra` com 28 linhas e `Cad_Upf_Valor` com vigência) e a **simulação** da multa? | **A.** B reverte parte da D-N284 e só se justifica se um cliente quiser provisionar multa. A opção B custa +3 entidades (cerca de 40 campos) e não muda o que já está desenhado. |
| **Q159-5** | **PNCT:** criar o valor `pnct` em `programa_conformidade` e a tabela `Cad_Programa_Conformidade_Beneficio` (13 campos, carga vazia até o ato conjunto), e **não** criar `Participa_Pnct` (Q116-6)? | Sim. |
| **Q159-6** | **Penalidades do prestador de pagamento (arts. 471-D, 471-E e 471-F):** ficam para o B7 (PSP), junto com a volta do split (D-N282)? | Sim. Só valem para cliente que seja prestador de pagamento (D-N68). |
| **Q159-7** | **Devolução ao turista estrangeiro (art. 471):** registrar como "só com cliente" (varejo com venda a turista), sem entidade agora? O texto depende de ato conjunto do Ministério da Fazenda e do CGIBS que não existe. | Sim. |
| **Q159-8** | Confirma o **destino dos artigos** que entram em bloco (seção 3): 71, 76, 98, 98-A e 98-B no B1; 201, 212, 214, 218-A, 219-A, 231, 233 e 238 no B4; o art. 22 e o 471-D a 471-F no B7? E confirma também que os **19 artigos do Anexo B sem desenho** (11, 16, 31, 32, 80, 89, 106, 126, 142, 172, 182, 183, 192, 197, 330, 408, 422, 517 e 544) seguem cada um para o destino da última coluna do anexo? | Sim. É a ordem do documento 115 (B1, B5, B3, B4, B6, B7). |
| **Q159-9** | **Energia elétrica (art. 28):** entra como texto de regra do Motor (quem recolhe em cada hipótese), sem campo, até haver cliente do setor elétrico? A liquidação da CCEE e o tipo `agente_ccee` já estão desenhados (documento 156). | Sim. As cinco hipóteses são escolha de quem recolhe, e o ERP do contribuinte só precisa saber de que lado está. |
| **Q159-10** | **Documento fiscal consolidado (art. 22, § 13, I; art. 60, § 7º):** esperar o ato conjunto e a nota técnica do leiaute, sem campo agora? | Sim. Sem leiaute, qualquer campo seria palpite. |
| **Q159-11** | **Imposto Seletivo (arts. 414, 424 e 434):** as três mudanças (base dos fumígenos, fabricante como contribuinte no primeiro fornecimento, importação de fumígenos com a maior entre duas bases) entram como texto de regra no desenho do Imposto Seletivo, e eu confiro o dicionário dele no próximo documento? Hoje não há "fumígeno" no dicionário. | Sim. Só confiro; se faltar campo, entra no documento 160 com pergunta própria. |

**Perguntas ao contador.** Ficam só no documento 188 (D-N501), na Parte 7, com campo de resposta.

| Nº | Pergunta | No documento 188 |
|---|---|---|
| **Q159-C1** | Os 16 números da carga de `Cad_Parametro_Legal_Ibs_Cbs` conferem com a LC 214 consolidada? | C229 |
| **Q159-C2** | O que são "bons antecedentes fiscais" (art. 341-H, § 1º, II) enquanto o regulamento não existe? A tela deve avisar a hipótese ou só o PNCT? | C226 |
| **Q159-C3** | A multa de mora do art. 29 e a punitiva do art. 341-F incidem juntas depois da notificação do lançamento de ofício? (O art. 341-D, parágrafo único, só afasta a de mora **até** a notificação.) | C227 |
| **Q159-C4** | Consulta protocolada depois do vencimento da obrigação perde os efeitos do art. 323-C por inteiro, ou só o do inciso I? | C228 |

**Pergunta à equipe.**

| Nº | Pergunta |
|---|---|
| **Q159-E1** | O `Mov_Processo_Suspensao` usa o indicativo de suspensão do **eSocial** (`codigo_suspensao_esocial`) e por isso não serve ao IBS e à CBS. Prefere ampliar essa entidade com um segundo indicativo ou manter a suspensão do IBS e da CBS dentro das duas entidades novas, como proponho? |

## 7. Como conferi e limites

- **Texto da lei.** Separei o trecho da LC 227 que altera a LC 214 (arts. 3º a 544, a partir do art. 174 da lei) e o comparei com o consolidado do Planalto, que marca cada dispositivo alterado. Os 131 artigos vêm da **união** das duas fontes.
- **Dicionário.** Procurei cada assunto no dicionário da revisão 35 e nos documentos do Projeto (palavras-chave e nomes de entidade). "Já coberto" é por assunto; **não conferi campo a campo**.
- **O que não li.** O texto anterior da LC 214 (só existe o novo); regulamentos do PNCT e dos "bons antecedentes" (não existem); o art. 29, § 2º, na versão consolidada completa (usei a descrição do documento 157).
- **O CSV do documento 138.** Usei as colunas Artigo, Impacto, Onde o projeto trata e Observação. A coluna "Onde" é a leitura do documento 138; o que cada documento 156, 157, 150 e 158 desenha conferi pelo número do artigo da LC.
- **Contagens.** Entidades, campos, FK e domínios da seção 1 são a revisão 35 mais os acréscimos deste documento, somados por mim; a conferência pelo gerador do dicionário (auditoria, DDL) só acontece no "consolidar".
- **Nada foi validado pelo contador.** Todas as cargas são provisórias.

## 8. Resultado

Nada aplicado (1.138 entidades e 12.769 campos). Se você aprovar tudo: +5 entidades, +72 campos, 1.143 entidades e 12.841 campos na revisão 36, mais o texto novo dos documentos 14 e 38.
## 9. Anexo B: conciliação dos 131 artigos do CSV do documento 138

O arquivo `conferencia_lc227_por_artigo.csv` (pasta ERP-Revisao25) tem 131 artigos. Comparei cada um com a triagem da seção 3. **124 artigos coincidem** com a minha lista. O CSV tem sete que a minha lista não tem (7, 14, 41, 95, 195, 243 e 271), todos sem marca da LC 227 nas minhas fontes, e a minha lista tem sete que o CSV não tem (3, 6, 7-A, 201, 341, 438 e 471). Desses sete, pesam o 7-A (ordem de aplicação, seção 4.1) e o 341 (multa de ofício duplicada no regime especial, seção 4.6).

Dos 41 que o documento 138 deu como ALTO ou MÉDIO, três não têm marca (95, 195 e 243). Dos outros 38, **18 têm desenho ou decisão** (10 desenhados nos documentos 156, 157, 150 e 158; 7 com decisão da Q138; o art. 471-C, tratado neste documento), **1 é parcial** (64) e **19 só têm o destino apontado pelo documento 138, sem desenho** (11, 16, 31, 32, 80, 89, 106, 126, 142, 172, 182, 183, 192, 197, 330, 408, 422, 517 e 544). A versão deste documento de 10/11/2026 dava os 38 como encaminhados; isso estava errado. A busca foi pelo número do artigo da LC (não do Decreto) nos documentos 156, 157, 150 e 158 e nas respostas da Q138; não conferi campo a campo nem se as decisões da Q138 já foram aplicadas.

| Artigo | Impacto no documento 138 | Situação | Onde está agora |
|---|---|---|---|
| 4º | Sem desenho | Triagem (seção 3) | Texto de regra, sem campo. A qualificação por vigência já guarda a condição (`Cad_Participante_Qualificacao_Cbs`); regra do Motor. |
| 5º | Alto | Desenhado | Documento 156 (arts. 5º, 57 e 12; Q138-4). |
| 7º | Sem desenho | Sem marca | O CSV do documento 138 diz que o texto lido não mostra mudança. A mudança do art. 7º-A está na triagem (seção 4.1). |
| 10 | Médio | Desenhado | Documento 157 (B0a-1, fato gerador e antecipação). |
| 11 | Médio | Sem desenho | Faltam nos critérios do local da operação o adquirente não residente, a compra centralizada (matriz) e a energia. |
| 12 | Sem desenho | Triagem (seção 3) | Já coberto. `Mov_Energia_Ccee_Liquidacao` (documento 156, Q156-9). |
| 14 | Baixo | Sem marca | Relido: sem marca da LC 227 (seção 2). |
| 16 | Médio | Sem desenho | Sem campo novo: confirma a redução por ente (D-N199). A ressalva da alíquota uniforme vai ao contador. |
| 22 | Sem desenho | Triagem (seção 3) | B7 (marketplace e PSP). É o texto que o documento 138 chamou de "art. 95" (seção 2.2). |
| 26 | Alto | Decisão registrada | Q138-5: ajuste no B2 (documento 116). Não conferi se já foi aplicado. |
| 28 | Baixo | Triagem (seção 3) | Pergunta. Q159-9. |
| 29 | Médio | Desenhado | Documento 157 (`Cad_Acrescimo_Legal_Cbs`). |
| 31 | Médio | Sem desenho | Adiado com o split (D-N282); ao reabrir, partir do texto da LC 227. |
| 32 | Médio | Sem desenho | Adiado com o split (D-N282); ao reabrir, partir do texto da LC 227. |
| 33 | Alto | Decisão registrada | Q138-3: corrigir só o texto do documento 10, seção 10, sem campo. |
| 34 | Baixo | Triagem (seção 3) | Texto de regra, sem campo. Depende da volta do split (D-N282). |
| 41 | Baixo | Sem marca | Relido: sem marca da LC 227 (seção 2). |
| 47 | Médio | Desenhado | Documento 157 (ajuste da operação). |
| 57 | Alto | Desenhado | Documento 156 (arts. 5º, 57 e 12; Q138-4). |
| 58 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Direito do contribuinte; sem dado a guardar. |
| 59 | Baixo | Triagem (seção 3) | Texto de regra, sem campo. O ERP já recebe mensagens do DTE (`Mov_Caixa_Postal_Fiscal`); a regra é de aviso. |
| 60 | Baixo | Triagem (seção 3) | Pergunta. Q159-10. |
| 64 | Médio | Parcial | O documento 157 trata só a importação de serviço (art. 64, § 5º, I, a); o resto fica para o B1. |
| 71 | Sem desenho | Triagem (seção 3) | B1 (comércio exterior). |
| 73 | Sem desenho | Triagem (seção 3) | Texto de regra, sem campo. Aviso do Motor; sem campo. |
| 76 | Sem desenho | Triagem (seção 3) | B1 (comércio exterior). Prazo parametrizado no B1. |
| 80 | Médio | Sem desenho | Entra no B1: consumo no exterior definido pelo local da operação. |
| 81-A | Alto | Decisão registrada | Q138-6: desenhar junto do B1. |
| 89 | Médio | Sem desenho | Entra no B1: § 4º, dispensa do pagamento na importação temporária de aeronave. |
| 95 | Alto | Sem marca | O texto que o documento 138 atribuiu ao art. 95 é do art. 22 (seção 2.2). |
| 98 | Baixo | Triagem (seção 3) | B1 (comércio exterior). |
| 98-A | Baixo | Triagem (seção 3) | B1 (comércio exterior). |
| 98-B | Baixo | Triagem (seção 3) | B1 (comércio exterior). |
| 106 | Médio | Sem desenho | Rehidro no REIDI da CBS; a Lei 14.948 não foi lida no projeto (conferir o documento 191, que trata do REIDI). |
| 116 | Baixo | Triagem (seção 3) | Sem efeito no ERP. |
| 117 | Baixo | Triagem (seção 3) | Texto de regra, sem campo. Regra do cálculo do cashback; sem campo. |
| 126 | Médio | Sem desenho | Entra no B1: o regime diferenciado não vale na remessa internacional no RTS (critério do Motor). |
| 142 | Médio | Sem desenho | O tipo de participante e os 20% já estão no B2; resta a carga do Anexo XI (Q137-1 e Q137-2). |
| 146 | Alto | Decisão registrada | Q138-8 a Q138-10: desenho mínimo dos medicamentos. |
| 149 | Sem desenho | Triagem (seção 3) | Desenho neste documento. `Cad_Parametro_Legal_Ibs_Cbs` (seção 4.2); o dicionário não tinha esses números. |
| 152 | Sem desenho | Triagem (seção 3) | Desenho neste documento. `Cad_Parametro_Legal_Ibs_Cbs`. |
| 156 | Baixo | Triagem (seção 3) | Texto de regra, sem campo. Linha de classificação (carga); o registro do ICT já cabe em `Numero_Comprovante` da qualificação. |
| 168 | Alto | Decisão registrada | Q138-6: o crédito presumido vem antes, porque a entidade já está aplicada. |
| 172 | Médio | Sem desenho | A data de início dos incisos IX a XI deve ser parâmetro com vigência; a carga dos combustíveis foi conferida no documento 194. |
| 182 | Médio | Sem desenho | Entra no B4: domínio de espécie de serviço financeiro (liquidação antecipada e proteção patrimonial mutualista). |
| 183 | Médio | Sem desenho | Entra no B4: categorias do prestador (administradora de fidelização não supervisionada). |
| 192 | Médio | Sem desenho | Entra no B4: a perda dedutível na CBS segue a regra do IR; ligar a conta de perda a essa regra. |
| 195 (aviso) | Médio | Sem marca | Relido: sem marca da LC 227 (seção 2). |
| 197 | Médio | Sem desenho | Liga-se ao título em moeda estrangeira (documentos 101, 119 e 121) e ao B4: sem crédito em empréstimo e de associado de cooperativa. |
| 212 | Baixo | Triagem (seção 3) | B4 (serviços financeiros). Parâmetro com vigência por ano. |
| 214 | Sem desenho | Triagem (seção 3) | B4 (serviços financeiros). |
| 217 | Sem desenho | Triagem (seção 3) | Sem efeito no ERP. |
| 218-A | Sem desenho | Triagem (seção 3) | B4 (serviços financeiros). |
| 219-A | Sem desenho | Triagem (seção 3) | B4 (serviços financeiros). |
| 231 (importação de serviços financeiros) | Sem desenho | Triagem (seção 3) | B4 (serviços financeiros). |
| 233 (alíquotas dos serviços financeiros, 2027 a 2033) | Sem desenho | Triagem (seção 3) | B4 (serviços financeiros). Parâmetro com vigência por ano. |
| 238 (planos de saúde, crédito do contratante) | Sem desenho | Triagem (seção 3) | B4 (serviços financeiros). |
| 243 (arquivo; conteúdo é o art. 5º, §§ 9º e 10) | Médio | Sem marca | Relido: sem marca; o conteúdo é o do art. 5º, §§ 9º e 10 (seção 2). |
| 252 (imóveis, incidência e permuta) | Baixo | Triagem (seção 3) | Já coberto. `Mov_Permuta_Imovel` (Bloco 2, revisão 15) já traz `Contraparte_Regime_Regular` e as regras do redutor. |
| 253 (locação até 90 dias, como hotelaria) | Médio | Desenhado | Documento 150 (locação por temporada). |
| 258 (valor inicial do redutor de ajuste) | Baixo | Triagem (seção 3) | Já coberto. `Cad_Imovel_Redutor_Ajuste` (Bloco 2). |
| 260 (redutor social na locação residencial) | Baixo | Triagem (seção 3) | Já coberto. Já no documento 10, seção do Bloco 2. |
| 271 (arquivo; conteúdo é o art. 7º-A, incisos II a V e parágrafo único) | Sem desenho | Sem marca | Relido: sem marca; o conteúdo é o do art. 7º-A, incisos II a V (seção 2). |
| 280 (hotelaria, parques de diversão e temáticos) | Alto | Decisão registrada | Q138-2: corrigir o texto do documento 10, seção 7; o café da manhã e o frigobar ficam para o contador. |
| 293 (SAF, TEF) | Alto | Decisão registrada | Q138-1: o parâmetro parte da LC 227 (CBS 1% e IBS 1%). |
| 321 (Comitê de Harmonização) | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 322 (Fórum de Harmonização Jurídica) | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 323-A (consulta: direito e conteúdo) | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seção 4.3. |
| 323-B (rito da solução de consulta RFB e CGIBS) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.3. |
| 323-C (efeitos da consulta) | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seção 4.3. |
| 323-D (consulta não suspende prazos; casos sem efeito) | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seção 4.3. |
| 323-E (lançamento e revogação) | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seção 4.3. |
| 323-F (sem recurso; solução definitiva) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.3. |
| 323-G (recurso especial; Câmara Nacional) | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 323-H (incidente de uniformização) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 323-I (requisitos do incidente repetitivo) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 323-J (quem suscita o incidente repetitivo) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 323-K (incidente por provimento vinculante não aplicado) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 323-L (quem suscita o incidente do inciso II) | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 323-M (ato conjunto) | Baixo | Triagem (seção 3) | Desenho neste documento. Seção 4.4. |
| 325 (compartilhamento de fiscalização) | Baixo | Triagem (seção 3) | Sem efeito no ERP. Direito do contribuinte; sem dado a guardar. |
| 327-A | Sem desenho | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 330 | Médio | Sem desenho | Liga-se a `Mov_Auto_Infracao` (seção 4.6): o ente autuante no IBS não tem campo. |
| 341-A | Baixo | Triagem (seção 3) | Texto de regra, sem campo. |
| 341-B | Sem desenho | Triagem (seção 3) | Já coberto. `Cad_Acrescimo_Legal_Cbs.Multa_Punitiva_Apos_Juros` (documento 157). |
| 341-C | Sem desenho | Triagem (seção 3) | Pergunta. Q159-4 (só na opção B). |
| 341-D | Sem desenho | Triagem (seção 3) | Já coberto. `Cad_Acrescimo_Legal_Cbs.Multa_Mora_Afastada_Com_Multa_Punitiva`. |
| 341-E | Baixo | Triagem (seção 3) | Texto de regra, sem campo. |
| 341-F | Sem desenho | Triagem (seção 3) | Desenho neste documento. Anexo A e seção 4.6. |
| 341-G | Sem desenho | Triagem (seção 3) | Desenho neste documento. Anexo A e seção 4.6. |
| 341-H | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seções 4.2 e 4.6. |
| 344 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo do Senado; a alíquota de referência já é parâmetro. |
| 348 | Médio | Desenhado | Documento 157 (§ 7.4, aplicação em 2026 e suprimento da omissão em 60 dias no auto). |
| 350 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo das alíquotas de referência. |
| 361 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo do Senado. |
| 362 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo do Senado. |
| 363 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo do Senado. |
| 364 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo do Senado. |
| 365 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Cálculo do Senado. |
| 384 | Sem desenho | Triagem (seção 3) | Só com cliente (D-N68). Entidade só se houver cliente com benefício oneroso. |
| 392 | Sem desenho | Triagem (seção 3) | Só com cliente (D-N68). Idem. |
| 408 | Médio | Sem desenho | A D-N175 já bate com o texto; conferir a citação do § 1º. |
| 414 | Sem desenho | Triagem (seção 3) | Pergunta. Q159-11. |
| 422 | Médio | Sem desenho | Escalonamento de 2029 a 2033 como linhas com vigência; teto de 0,25% como validação, sem campo hoje. |
| 424 | Sem desenho | Triagem (seção 3) | Pergunta. Q159-11. |
| 434 | Sem desenho | Triagem (seção 3) | Pergunta. Q159-11. |
| 440 | Sem desenho | Triagem (seção 3) | Já coberto. `Cad_Habilitacao_Suframa` (documento 158). |
| 442 | Sem desenho | Triagem (seção 3) | Já coberto. Idem. |
| 450 | Alto | Desenhado | Documento 158 (B3, crédito presumido da ZFM; Q138-6). |
| 460 | Sem desenho | Triagem (seção 3) | Já coberto. Idem. |
| 471-A | Sem desenho | Triagem (seção 3) | Desenho neste documento. Seções 4.5 e 4.7. |
| 471-B | Sem desenho | Triagem (seção 3) | Texto de regra, sem campo. |
| 471-C | Médio | Neste documento | Seção 4.5 (`Cad_Programa_Conformidade_Beneficio`). |
| 471-D | Sem desenho | Triagem (seção 3) | Só com cliente (D-N68). Q159-6; B7 (PSP). |
| 471-E | Sem desenho | Triagem (seção 3) | Só com cliente (D-N68). Q159-6. |
| 471-F | Sem desenho | Triagem (seção 3) | Só com cliente (D-N68). Q159-6. |
| 472 | Médio | Desenhado | Documento 158 (B3, compras governamentais). |
| 473 | Médio | Desenhado | Documento 158 (B3, compras governamentais). |
| 475 | Baixo | Triagem (seção 3) | Sem efeito no ERP. |
| 481 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 482 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 482-A | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 483 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 484 | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 485 | Baixo | Triagem (seção 3) | Já coberto. Documento 10, Bloco 2 (arts. 485, 486 e 488). |
| 486 | Baixo | Triagem (seção 3) | Já coberto. Idem. |
| 487 | Baixo | Triagem (seção 3) | Já coberto. Idem; o percentual de 3,65% confere com o texto do Bloco 2. |
| 493-A | Baixo | Triagem (seção 3) | Sem efeito no ERP. Órgão público. |
| 517 | Médio | Sem desenho | Simples: alíquota do crédito informada pelo optante e IBS e CBS na importação (LC 123). |
| 542 | Baixo | Triagem (seção 3) | Sem efeito no ERP. A transição do PIS e da Cofins já está na D-N175. |
| 544 | Médio | Sem desenho | Calendário: o crédito presumido de IBS da ZFM só vale desde 01/01/2029 (art. 450, § 1º). |

# Origem: documento 212

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Marketplace e plataformas digitais: responsabilidade pelo IBS e pela CBS e vínculo plataforma-fornecedor (bloco B7) — Documento 212

> **O que este documento faz.** Você escolheu desenhar o **B7 (marketplace)** e deixar o **PSP** de fora: o prestador de serviço de pagamento e o split continuam adiados para janeiro de 2028 (D-N282 e D-N391). Li os artigos da LC 214 que tratam da plataforma digital (art. 22, com a redação da LC 227, art. 23 e arts. 95 a 97), o que o Decreto 12.955 repete para a CBS (arts. 20, 21, 59, 72, 105, 115 e 172 a 178) e o que o dicionário já tem. Desenhei **três entidades novas, seis campos novos em uma entidade existente, dois valores novos de enumeração e duas linhas de parâmetro**. A responsabilidade da plataforma **não é do cadastro, é da operação**; por isso o vínculo guarda só o que dura (a opção e a anuência) e a operação guarda a responsabilidade.
>
> **Nada foi aplicado ao dicionário.** Ele está na revisão 40 (1.198 entidades e 13.738 campos). Este documento só vale com a sua resposta às Q212-1 a Q212-13.

*Fontes: LC 214/2025, texto compilado do Planalto impresso em 10/11/2026 (com as marcas da LC 227/2026): arts. 22, 23, 26 (§ 10), 32 (§§ 2º e 2º-A), 64 (§ 5º, VIII e IX) e 95 a 97; Decreto 12.955/2026, texto atualizado com o Decreto 13.075/2026: arts. 20, 21, 25 (§ 14), 28 e 32 (só as remissões), 59 (§ 2º), 72, 105 (§ 1º), 115 (VII) e 172 a 178. Dicionário: revisão 40; documentos 70, 94, 115, 116, 159 e 176. **Não li** o ato conjunto da RFB e do CGIBS que o art. 22 manda editar, o regulamento do IBS do Comitê Gestor, nenhuma nota técnica de leiaute de documento fiscal com plataforma e a legislação aduaneira do regime de tributação simplificada.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **A plataforma digital responde pelo tributo em quatro situações do caput e por duas opções.** Pelo caput do art. 22, ela responde **solidariamente com o adquirente e em substituição ao fornecedor** quando o fornecedor está no exterior (inciso I), e **solidariamente com o fornecedor residente no País** quando ela não presta as informações do § 5º (II, "a"), quando o fornecedor é contribuinte e não emite documento fiscal (II, "b") ou quando a operação não é registrada em documento fiscal (II, "c"). Pelas opções, com **anuência do fornecedor**, ela pode **emitir os documentos em nome dele e pagar** (§ 12) ou **ser substituta tributária** (§ 13: emitir, apurar e pagar).
- **Plataforma é quem intermedeia e controla pelo menos um destes elementos: cobrança, pagamento, termos e condições ou entrega** (§ 1º). Quem só dá acesso à internet, só presta serviço de pagamento autorizado pelo Banco Central, só faz publicidade ou só busca e compara fornecedores **sem cobrar pelas vendas** não é plataforma (§ 2º). Sem controle de nenhum elemento na operação, **não há responsabilidade** (§ 11).
- **A responsabilidade muda de operação para operação**, e por isso mora na operação (`Mov_Plataforma_Operacao`): depende de a plataforma controlar um elemento naquela operação, de o fornecedor estar no exterior ou no País, de ser contribuinte, de ter emitido o documento, de a plataforma ter prestado a informação e de ter havido a opção. O documento 70 propôs **três** valores de responsabilidade; a D-N524 mostrou que eles não cobrem a substituição tributária. A enumeração proposta tem **oito** valores (Anexo B).
- **Dois lados, uma entidade de vínculo.** A empresa do ERP pode ser **a plataforma** ou **a fornecedora que vende por ela**. Nos dois casos ela precisa saber se a plataforma optou por emitir e pagar: a plataforma para emitir e pagar, o fornecedor para **não emitir o documento duas vezes**. `Cad_Participante_Plataforma_Fornecedor` serve aos dois lados pelo campo `Papel_Empresa`. O terceiro lado, o adquirente, entra só na operação (diferença de alíquota de referência, art. 23, parágrafo único).
- **A diferença de alíquota de referência é registrada, não calculada à parte.** Quando a plataforma paga pela alíquota de referência (§ 15), a diferença é **paga pelo fornecedor** (alíquota incidente maior) ou **devolvida** (menor). O mesmo desenho vale para o recolhimento no câmbio de quem não se inscreveu (art. 23, parágrafo único), em que a diferença é do **adquirente ou importador**. Uma linha por imposto (CBS e IBS) guarda o valor devido, o pago e a diferença.
- **O split fica de fora, como você decidiu.** A exclusão de responsabilidade pela diferença (§ 7º) depende de o split ser possível e de a plataforma prestar a informação; por isso a operação tem **dois marcadores** (`Split_Disponivel` e `Informacao_Split_Prestada`). O ERP **não calcula nem segrega** valor de split.
- **Proposta:** 3 entidades novas (57 campos, 14 deles de referência), 6 campos novos em `Cad_Empresa_Perfil_Fiscal`, 2 valores novos de enumeração (`plataforma_digital` e `importador` em `Cad_Participante_Classe.Classe`), 2 linhas de parâmetro (o prazo de 30 dias e os 25% do nanoempreendedor), 12 regras provisórias de texto (Anexo A) e 13 avisos do Motor.
- **Contador:** 9 perguntas novas, C287 a C295 (documento 188, Parte 17).

## 2. O que li

| Fonte | O que li | O que tirei |
|---|---|---|
| LC 214, art. 22 (caput e §§ 1º a 15) | O artigo inteiro, na redação da LC 227 (os §§ 8º e 9º estão revogados) | As hipóteses de responsabilidade, o conceito de plataforma, as exclusões, as informações, o split, a exclusão de responsabilidade pela diferença, os débitos, as duas opções, o prazo de 30 dias e a alíquota de referência |
| LC 214, art. 23 | Caput e parágrafo único | A plataforma se inscreve no regime regular; quem no exterior não se inscreve tem o tributo segregado no câmbio, pela alíquota de referência, e a diferença é do adquirente ou do importador |
| LC 214, arts. 64 (§ 5º, VIII e IX), 95, 96 e 97 | Os dispositivos | A plataforma responde pela importação e pela remessa internacional feitas por seu intermédio; o destinatário da remessa é solidário se o fornecedor não se inscreveu ou o tributo não foi pago |
| LC 214, art. 26, § 10 | O parágrafo | Para o enquadramento como nanoempreendedor, a receita bruta do prestador de transporte ou entrega, mesmo intermediado por plataforma, é **25%** do valor bruto mensal |
| LC 214, art. 32 (§§ 2º e 2º-A) | Só as passagens que citam a plataforma | A plataforma informa ao prestador de pagamento as operações feitas por seu intermédio (split); o recebedor pode optar por não transmitir, caso em que o documento fiscal traz o vínculo com a transação |
| Decreto 12.955, arts. 20 e 21 | Os dois artigos inteiros | Repete o art. 22 e o art. 23, parágrafo único, só para a **CBS**, com a numeração dos parágrafos deslocada (Anexo C). **Não repete** o § 3º (dispensa de inscrição do fornecedor no exterior que opera só por plataforma inscrita) nem o § 11 (sem responsabilidade sem elemento essencial) |
| Decreto, arts. 59 (§ 2º), 115 (VII) e 105 (§ 1º) | Os dispositivos | O documento de ajuste e o documento da operação são emitidos pela plataforma quando ela opta pela substituição; a obrigação de emitir alcança a plataforma que emite em nome do fornecedor; a inscrição no CNPJ alcança a plataforma domiciliada no exterior |
| Decreto, arts. 72 e 172 a 178 | Os dispositivos | A importação por plataforma e a remessa internacional; o fallback do courier e do correio quando a plataforma não adere a programa de conformidade (art. 175, II) |
| Dicionário, revisão 40 | `Cad_Participante_Classe`, `Cad_Participante_Qualificacao_Cbs` (B2), `Cad_Participante_Modelo_Intermediacao` (B5), `Mov_Documento_Fiscal`, `Mov_Cbs_Ajuste_Operacao`, `Mov_Nota_Fiscal_Saida` e `Mov_Nota_Fiscal_Entrada` (campos de intermediador), `Mov_Titulo_Baixa` (campos do 1601), `Cad_Empresa_Perfil_Fiscal`, `Cad_Parametro_Legal_Ibs_Cbs` | O que já existe e o que falta (seção 3) |

## 3. O que o dicionário já tem

| Peça | Entidade | Uso no B7 |
|---|---|---|
| Intermediador na nota | `Mov_Nota_Fiscal_Saida` e `Mov_Nota_Fiscal_Entrada`: `Indicador_Intermediador` (`sem_intermediador` ou `plataforma_terceiros`), `ID_Participante_Intermediador` e `Identificador_Cadastro_Intermediador` | **É a origem natural** da linha de operação: quando a nota diz que houve plataforma de terceiros, o Motor propõe a linha (Q212-8) |
| Intermediador na baixa | `Mov_Titulo_Baixa.ID_Participante_Intermediador` e `ID_Participante_Instituicao_Pagamento` (revisão 32, D-N482 e D-N484) | É o 1601 da EFD-ICMS/IPI; **não muda**. O B7 não toca a baixa |
| Qualificação do participante | `Cad_Participante_Qualificacao_Cbs` (B2, 20 campos) | A **inscrição da plataforma no regime regular** (art. 23) é a qualificação com `Indicador_Contribuinte_Cbs` = `contribuinte_regime_regular`; o B7 só lê e avisa. A condição do fornecedor (contribuinte, regime favorecido) também vem daqui e do cadastro do participante |
| Classe do participante | `Cad_Participante_Classe.Classe` (enumeração extensível) | A Q116-3 aprovou `plataforma_digital` e `importador` como classes; **nenhum dos dois está no dicionário** (a classe tem 8 valores, sem eles) |
| Documento fiscal | `Mov_Documento_Fiscal` (40 campos): `ID_Filial` (emitente quando `Papel` = `emitido`) e `ID_Participante_Emitente` | Serve ao documento emitido pela plataforma em nome do fornecedor **sem campo novo** (5.6 e Q212-7) |
| Ajuste da operação | `Mov_Cbs_Ajuste_Operacao.Papel_Emitente_Documento` (`adquirente`, `fornecedor` ou `plataforma_digital`) | **Já cobre** o documento de ajuste emitido pela plataforma (Decreto, art. 59, § 2º); não muda |
| Modelo de intermediação | `Cad_Participante_Modelo_Intermediacao` (B5): `comissao`, `repasse_revenda` ou `taxa_servico_propria` | **É outra coisa**: é como o prestador remunera o intermediário (a agência de turismo), para a base do serviço. Não diz quem paga o tributo. Os dois podem coexistir na mesma operação, sem ligação entre eles |
| Perfil fiscal da empresa | `Cad_Empresa_Perfil_Fiscal` (21 campos, com vigência) | Recebe 6 campos (5.3). Há precedente: `Sujeita_Tef_Saf` e `Atividade_Principal_Family_Office` |
| Parâmetros legais | `Cad_Parametro_Legal_Ibs_Cbs` (12 campos, com código e vigência) | Recebe 2 linhas de carga (prazo de 30 dias e 25% do nanoempreendedor) |
| Imposto | `Cad_Imposto` (9 campos) | A linha de tributo da operação aponta CBS ou IBS |
| Conferência com a Plataforma da CBS | `Mov_Cbs_Apuracao_Espelho_Conta` (32 campos) | A linha de tributo guarda `ID_Espelho_Conta`, como as outras entidades da CBS |
| Título | `Mov_Titulo` (22 campos) | A diferença pode gerar título a pagar ou a receber |
| Split | `Mov_Titulo_Baixa.Valor_Tributo_Split` e `Canal_Split` | Adiado (D-N282). O B7 só põe dois marcadores |

## 4. Achados e leituras minhas

- **(1)** **A LC 214 e o Decreto 12.955 dizem a mesma coisa; só mudam a numeração e duas ausências.** O decreto é só da **CBS** e desloca os parágrafos (o § 12 da lei é o § 9º do decreto). Ele **não repete** o § 3º da lei (dispensa de inscrição do fornecedor no exterior que opera exclusivamente por plataforma inscrita) nem o § 11 (sem responsabilidade quando a plataforma não controla elemento essencial; no decreto isso decorre do § 1º, II). A tabela de correspondência está no Anexo C. O **IBS** só tem o texto da LC; o regulamento do Comitê Gestor não está no Projeto.
- **(2)** **A responsabilidade é da operação, não do vínculo.** A mesma plataforma, com o mesmo fornecedor, pode ser responsável numa venda (o fornecedor não emitiu o documento) e não ser em outra (ele emitiu e a plataforma prestou a informação). O vínculo guarda o que **dura**: a opção da plataforma, a anuência do fornecedor, a condição de contribuinte informada pela administração e o identificador do vendedor.
- **(3)** **O documento 70 propôs três valores e a D-N524 já disse que faltava a substituição tributária.** A lei tem seis fundamentos de responsabilidade (os quatro do caput e as duas opções do § 12 e do § 13) e duas ausências de responsabilidade (§ 11 e a operação que não cai em nenhuma hipótese). A enumeração `Responsabilidade_Plataforma` tem **8 valores** (Anexo B).
- **(4)** **A exclusão do § 7º é só da diferença, não do pagamento.** A plataforma que inicia o pagamento, tem split possível e presta as informações dos §§ 5º e 6º **não responde pelas diferenças** entre o recolhido e o devido pelo fornecedor residente no País. Mas pode continuar responsável pelo pagamento (por exemplo, se o fornecedor não emitiu o documento). Por isso a diferença é um campo próprio (`Responde_Por_Diferenca`) e **não** um valor da responsabilidade.
- **(5)** **"Devolvida" no § 15 não diz a quem.** O art. 23, parágrafo único, diz que a diferença é paga pelo **adquirente ou importador** (ou devolvida a ele). O § 15 diz "paga pelo fornecedor" quando a alíquota incidente é maior e "devolvida" quando é menor, **sem dizer a quem**. A linha de tributo tem `Parte_Da_Diferenca` (`fornecedor` ou `adquirente_ou_importador`) para guardar a resposta, e a pergunta vai ao contador (C289).
- **(6)** **"Inclusive de forma consolidada" não tem leiaute.** Os §§ 12, I, e 13, I, permitem documento consolidado; o ato conjunto não está no Projeto. Mantive a decisão da Q159-10 (documento 159): **sem campo agora**. A estrutura aceita o consolidado de graça, porque **várias linhas de operação podem apontar para o mesmo `ID_Documento_Fiscal`**.
- **(7)** **O documento da plataforma em nome do fornecedor cabe em `Mov_Documento_Fiscal` sem campo novo.** `Papel` é `emitido` e `ID_Filial` é a filial da plataforma (quem transmite); `ID_Participante_Emitente`, hoje descrito só para o documento recebido, passa a apontar **o fornecedor em cujo nome o documento sai**. É leitura minha: o leiaute e o certificado de quem assina não foram lidos (C292). Só a descrição do campo muda (Q212-7).
- **(8)** **A condição de contribuinte do fornecedor não inscrito vem da administração.** O § 4º da lei manda o Comitê Gestor e a RFB informarem à plataforma. Não há como o ERP saber isso sozinho; o vínculo guarda `Condicao_Informada_Administracao` e a data, e o Motor avisa quando falta.
- **(9)** **A inscrição da plataforma não precisa de campo novo.** O art. 23 manda inscrever-se no regime regular; isso já é `Cad_Participante_Qualificacao_Cbs` (B2). O B7 avisa quando a empresa é plataforma e não tem a qualificação vigente. Quanto à plataforma ou ao fornecedor **no exterior** que não se inscrevem, o tributo é segregado no câmbio pela alíquota de referência (art. 23, parágrafo único); a operação guarda só o marcador `Recolhido_Pelo_Cambio`.
- **(10)** **A mesma pessoa pode estar em três posições.** A empresa que é plataforma tem o vínculo com cada vendedor; a empresa que vende por plataforma tem um vínculo por plataforma; a empresa que compra de fornecedor por plataforma tem só a operação. O campo `Papel_Empresa` (`plataforma`, `fornecedor`, `adquirente`) distingue as três, no mesmo padrão de `Mov_Cbs_Ajuste_Operacao`.
- **(11)** **Os 25% do nanoempreendedor são parâmetro do B2 que faltava.** O § 10 do art. 26 da lei (art. 25, § 14, do decreto) manda contar como receita bruta **25%** do valor bruto mensal do prestador de transporte privado de passageiros ou de entrega, inclusive com plataforma. Não achei o número em parâmetro nenhum do dicionário; entra como linha de carga (Q212-9).
- **(12)** **A precedência entre fundamentos é leitura minha** (5.4). Quando mais de um fundamento se aplica (o fornecedor não emitiu o documento **e** a plataforma não prestou a informação, por exemplo), a coluna guarda **um** valor, o primeiro da ordem, e o Motor lista os outros no aviso. A ordem vai ao contador (C290).
- **(13)** **A importação e a remessa internacional só entram pela responsabilidade.** O B7 registra que a plataforma responde (art. 64, § 5º, IX, e art. 96) e a diferença do adquirente; o processo da importação é do B1 e o regime de tributação simplificada **não foi lido**. O fallback do art. 175, II, do decreto (courier e correio, quando a plataforma não adere a programa de conformidade) também é do B1.

## 5. Proposta

### 5.1 Como as peças se encaixam

O ERP **só registra, calcula o que a lei fecha e avisa; não bloqueia** (D-N284). A ordem é:

- **(1)** **Há plataforma?** A nota tem `Indicador_Intermediador` = `plataforma_terceiros`, ou o usuário cria a linha. O Motor propõe a linha de `Mov_Plataforma_Operacao` e o usuário confirma.
- **(2)** **Quem é a empresa na operação?** `Papel_Empresa`: plataforma, fornecedor ou adquirente.
- **(3)** **Há vínculo?** O Motor procura `Cad_Participante_Plataforma_Fornecedor` vigente na data: opção, anuência, condição informada.
- **(4)** **Qual o fundamento?** O Motor aplica a ordem do 5.4 e grava `Responsabilidade_Plataforma`; o usuário pode mudar, e `Origem_Responsabilidade` registra quem decidiu.
- **(5)** **Qual o valor?** Uma linha por imposto (`Mov_Plataforma_Operacao_Tributo`): o devido, o pago pela plataforma, a alíquota usada e a diferença.

| Entidade ou campo | Para quê | Vigência | Campos |
|---|---|---|---|
| `Cad_Participante_Plataforma_Fornecedor` (nova) | O vínculo entre a plataforma e o fornecedor: opção, anuência e condição informada | sim | 17 |
| `Mov_Plataforma_Operacao` (nova) | A operação intermediada e a responsabilidade da plataforma nela | não | 27 |
| `Mov_Plataforma_Operacao_Tributo` (nova) | O devido, o pago e a diferença, por imposto | não | 13 |
| `Cad_Empresa_Perfil_Fiscal`: 6 campos | A empresa é plataforma e o que controla | sim (já tem) | 21 para 27 |

### 5.2 As entidades novas

#### `Cad_Participante_Plataforma_Fornecedor` (Contabilidade & Fiscal, com vigência, 17 campos)

O vínculo entre uma plataforma e um fornecedor, visto da empresa do ERP. Existe porque a opção do § 12 e do § 13 depende da **anuência do fornecedor** e dura no tempo, e porque o fornecedor precisa saber que a plataforma emite e paga em nome dele. Serve aos dois lados: a empresa que **é** a plataforma e a empresa que **vende por** ela. Não guarda a responsabilidade, que é da operação.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante_Plataforma_Fornecedor` | identificador | Chave. |
| `ID_Participante_Plataforma_Fornecedor_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Participante_Plataforma_Fornecedor_Versao). Fase 0, seção 2. |
| `ID_Empresa` | referência (Cad_Empresa) --- identidade | A empresa do ERP: a plataforma ou o fornecedor, conforme `Papel_Empresa`. |
| `Papel_Empresa` | enumeração {plataforma, fornecedor} --- identidade | O lado em que a empresa está neste vínculo. |
| `ID_Participante_Contraparte` | referência (Cad_Participante) --- identidade | A outra ponta: o fornecedor, quando a empresa é a plataforma; a plataforma, quando a empresa é o fornecedor. |
| `Identificador_Na_Plataforma` | código (60), opcional | O código do vendedor cadastrado na plataforma (a nota leva o mesmo dado em `idCadIntTran`; este fica no cadastro). |
| `Condicao_Informada_Administracao` | enumeração {contribuinte, nao_contribuinte}, opcional | LC 214, art. 22, § 4º; Decreto, art. 20, § 3º: a condição do fornecedor residente no País **não inscrito**, informada pela administração à plataforma. Vazia quando o fornecedor está inscrito. |
| `Data_Informacao_Administracao` | data, opcional | Quando a administração informou. |
| `Opcao_Plataforma` | enumeração {nenhuma, emite_e_paga, substituta_tributaria} | `emite_e_paga`: a plataforma emite os documentos em nome do fornecedor e paga o imposto pelo valor da operação (art. 22, § 12). `substituta_tributaria`: emite, apura e paga (§ 13). Padrão `nenhuma`. Vale só para fornecedor residente no País, com anuência. |
| `Data_Anuencia_Fornecedor` | data, opcional | Quando o fornecedor concordou. Obrigatória quando a opção não é `nenhuma`. |
| `ID_Documento_Anuencia` | referência (Cad_Documento), opcional | A anuência do fornecedor. A forma é do ato conjunto, que não li; o ERP guarda e não valida. |
| `Calcula_Por_Aliquota_Referencia` | booleano | A plataforma que optou (§§ 12 a 14) calcula pela alíquota de referência quando não tem a informação das regras do fornecedor (§ 15). A diferença vai em `Mov_Plataforma_Operacao_Tributo`. Padrão falso. |
| `ID_Usuario_Registro` | referência (Cad_Usuario), opcional | Quem registrou. |
| `Fundamento_Legal` | texto, opcional | O artigo ou o ato que sustenta a opção. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale; 31/12/9999 se indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

Regras de conferência: a unicidade é por `ID_Empresa`, `Papel_Empresa` e `ID_Participante_Contraparte` na vigência; `Data_Anuencia_Fornecedor` é obrigatória quando `Opcao_Plataforma` não é `nenhuma`; `Condicao_Informada_Administracao` só se preenche quando o fornecedor não tem inscrição.

#### `Mov_Plataforma_Operacao` (Contabilidade & Fiscal, movimento, 27 campos)

Uma linha por operação intermediada. Guarda quem é quem, o documento fiscal, o fundamento da responsabilidade e o que a lei exige da plataforma naquela operação. Várias linhas podem apontar para o mesmo documento (consolidado).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Plataforma_Operacao` | identificador | Chave. |
| `ID_Empresa` | referência (Cad_Empresa) | A empresa do ERP na operação. |
| `Papel_Empresa` | enumeração {plataforma, fornecedor, adquirente} | O lado da empresa. |
| `ID_Participante_Plataforma` | referência (Cad_Participante), opcional | A plataforma. Vazio quando a empresa é a plataforma. |
| `ID_Participante_Fornecedor` | referência (Cad_Participante), opcional | O fornecedor. Vazio quando a empresa é o fornecedor. |
| `ID_Participante_Adquirente` | referência (Cad_Participante), opcional | O adquirente ou destinatário. Vazio quando a empresa é o adquirente ou quando é consumidor sem cadastro. |
| `ID_Participante_Plataforma_Fornecedor` | referência (Cad_Participante_Plataforma_Fornecedor), opcional | O vínculo vigente na data da operação; vazio quando não há. |
| `Identificador_Pedido_Plataforma` | código (60), opcional | O pedido na plataforma; liga a operação à transação de pagamento (LC 214, art. 32, § 2º-A). |
| `Data_Operacao` | data | A data da operação intermediada. |
| `Tipo_Operacao` | enumeração {interna, importacao, remessa_internacional} | Decide a hipótese: fornecedor no exterior é `importacao` ou `remessa_internacional` (art. 22, I; arts. 64, § 5º, IX, e 96). |
| `Valor_Operacao` | número | O valor da operação intermediada, base do pagamento pela plataforma (§ 12, II). |
| `ID_Documento_Fiscal` | referência (Mov_Documento_Fiscal), opcional | O documento fiscal da operação; vazio quando não foi emitido. Vários registros podem apontar o mesmo (documento consolidado, Q159-10). |
| `Emissor_Documento` | enumeração {fornecedor, plataforma_em_nome_do_fornecedor, nao_emitido} | Quem emitiu (Decreto, art. 115, VII). |
| `Data_Devida_Emissao` | data, opcional | A data em que o fornecedor deveria ter emitido; começa os 30 dias do § 14. Só quando o documento não foi emitido pelo fornecedor no prazo. |
| `Fornecedor_Contribuinte` | enumeração {contribuinte_regime_regular, contribuinte_regime_favorecido, contribuinte_nao_inscrito, nao_contribuinte, nao_informado}, opcional | A condição do fornecedor **naquela data**, gravada na operação (lida da qualificação, do regime e da condição informada). Decide o § 10 e o inciso II, "b". |
| `Controla_Elemento_Essencial` | booleano | A plataforma controla ao menos um dos quatro elementos na operação (§ 1º, II). Vem do perfil da empresa; o usuário muda por operação. Falso: § 11. |
| `Responsabilidade_Plataforma` | enumeração {nao_responsavel_sem_elemento_essencial, nao_responsavel_nenhuma_hipotese, solidaria_fornecedor_exterior, solidaria_sem_informacao, solidaria_sem_documento, solidaria_nao_registrada, por_opcao_emissao_e_pagamento, substituta_tributaria} | O **fundamento principal** (Anexo B). O Motor grava pela ordem do 5.4. |
| `Origem_Responsabilidade` | enumeração {calculado_pelo_sistema, informado_pelo_usuario} | Quem decidiu o valor acima. |
| `Responde_Por_Diferenca` | booleano, opcional | Falso quando o § 7º se aplica (split possível e informações prestadas). Só vale para fornecedor residente no País. |
| `Regra_Apuracao_Debito` | enumeração {regras_do_fornecedor, regime_regular, aliquota_referencia}, opcional | Como o débito foi apurado: pelas regras do fornecedor (§ 10, I), pelo regime regular (§ 10, II) ou pela alíquota de referência (§ 15). |
| `Situacao_Informacao_Operacao` | enumeração {nao_exigida, pendente, prestada} | A informação das operações ao Comitê Gestor e à RFB (§ 5º). Sem prazo nem leiaute nas fontes lidas; o padrão é `nao_exigida`. |
| `Split_Disponivel` | booleano, opcional | Marcador: o split é possível na liquidação (§ 7º, I). O ERP **não calcula** split (D-N282). |
| `Informacao_Split_Prestada` | booleano, opcional | Marcador: a plataforma prestou as informações do § 6º. |
| `Sujeito_Passivo_Acrescimos` | enumeração {nao_se_aplica, fornecedor_exclusivamente, plataforma_e_fornecedor} | De quem se exigem os acréscimos e a penalidade por falta de documento: só do fornecedor quando a plataforma emite em 30 dias e paga (§ 14); dos dois nos demais casos de solidariedade. O ERP só registra (D-N284). |
| `Recolhido_Pelo_Cambio` | booleano, opcional | Marcador do art. 23, parágrafo único, I: o imposto foi segregado na remessa pela instituição de câmbio, pela alíquota de referência. |
| `Situacao` | enumeração {calculado, lancado, cancelado} | O mesmo padrão de `Mov_Cbs_Ajuste_Operacao`. |
| `Observacao` | texto, opcional | Os outros fundamentos que também se aplicam, quando há mais de um (achado 12). |

#### `Mov_Plataforma_Operacao_Tributo` (Contabilidade & Fiscal, movimento, 13 campos)

Uma linha por imposto (CBS ou IBS) da operação: o devido, o pago pela plataforma e a diferença. A base e a alíquota **nunca são digitadas**: vêm da apuração do documento.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Plataforma_Operacao_Tributo` | identificador | Chave. |
| `ID_Plataforma_Operacao` | referência (Mov_Plataforma_Operacao) --- identidade | A operação. |
| `ID_Imposto` | referência (Cad_Imposto) --- identidade | CBS ou IBS. |
| `Valor_Devido_Na_Operacao` | número | O imposto devido na operação, pelas regras do fornecedor ou do regime regular (`Regra_Apuracao_Debito`). |
| `Valor_Pago_Pela_Plataforma` | número, opcional | O que a plataforma pagou ou segregou, pelo valor e pelas informações da operação. |
| `Percentual_Aplicado` | número, opcional | A alíquota usada no pagamento; a de referência, quando a regra é `aliquota_referencia`. |
| `Valor_Diferenca` | número, opcional | O módulo da diferença entre o devido e o pago; o sentido está em `Sentido_Diferenca`. |
| `Sentido_Diferenca` | enumeração {sem_diferenca, a_pagar, a_devolver} | `a_pagar` quando a alíquota incidente é maior que a de referência; `a_devolver` quando é menor (§ 15; art. 23, parágrafo único). |
| `Parte_Da_Diferenca` | enumeração {fornecedor, adquirente_ou_importador}, opcional | Quem paga ou recebe a diferença. O art. 23 diz adquirente ou importador; o § 15 não diz (C289). |
| `ID_Titulo_Diferenca` | referência (Mov_Titulo), opcional | O título a pagar ou a receber da diferença, quando o usuário o gera. |
| `Situacao_Diferenca` | enumeração {nao_se_aplica, aberta, liquidada, cancelada} | O estado da diferença. |
| `Data_Liquidacao_Diferenca` | data, opcional | Quando a diferença foi paga ou devolvida. |
| `ID_Espelho_Conta` | referência (Mov_Cbs_Apuracao_Espelho_Conta), opcional | A linha da Plataforma da CBS que corresponde a este registro, para a conferência (só CBS; o IBS fica sem espelho até haver o regulamento do Comitê Gestor). |

Regra de conferência: a unicidade é por `ID_Plataforma_Operacao` e `ID_Imposto`.

### 5.3 Campos novos na entidade que já existe

| Entidade | Campo | Tipo | Para quê |
|---|---|---|---|
| `Cad_Empresa_Perfil_Fiscal` | `Eh_Plataforma_Digital` | booleano (padrão falso) | A empresa é plataforma digital (LC 214, art. 22, § 1º). Liga os demais campos e o aviso de inscrição (art. 23) |
| `Cad_Empresa_Perfil_Fiscal` | `Controla_Cobranca` | booleano, opcional | O elemento essencial "cobrança" (§ 1º, II, "a"). Vazio quando não é plataforma |
| `Cad_Empresa_Perfil_Fiscal` | `Controla_Pagamento` | booleano, opcional | "Pagamento" (§ 1º, II, "b") |
| `Cad_Empresa_Perfil_Fiscal` | `Controla_Termos_Condicoes` | booleano, opcional | "Definição dos termos e condições" (§ 1º, II, "c") |
| `Cad_Empresa_Perfil_Fiscal` | `Controla_Entrega` | booleano, opcional | "Entrega" (§ 1º, II, "d") |
| `Cad_Empresa_Perfil_Fiscal` | `Atividade_Unica_Excluida` | enumeração {nenhuma, acesso_internet, servico_pagamento, publicidade, busca_comparacao_sem_cobranca_por_venda}, opcional | A única atividade que, sozinha, **tira** a empresa do conceito de plataforma (§ 2º). Vazio quando não é plataforma |

**Valores e carga** (sem campo novo):

| Entidade | Mudança |
|---|---|
| `Cad_Participante_Classe` | **2 valores novos** em `Classe`: `plataforma_digital` e `importador` (Q116-3; o segundo é do B1 e ficou de fora) |
| `Cad_Parametro_Legal_Ibs_Cbs` | **Carga:** `prazo_emissao_plataforma_dias` = 30 (dias corridos; LC 214, art. 22, § 14; Decreto, art. 20, § 11) e `percentual_receita_nanoempreendedor_plataforma` = 25 (percentual; LC 214, art. 26, § 10; Decreto, art. 25, § 14), ambos provisórios (C287 a C295 e o B2) |
| `Mov_Documento_Fiscal` | **Nenhum campo novo:** só a descrição de `ID_Participante_Emitente` passa a dizer que, no documento emitido pela plataforma, ele aponta o fornecedor em cujo nome o documento sai (Q212-7) |
| `Mov_Cbs_Ajuste_Operacao` | **Nenhuma mudança:** `Papel_Emitente_Documento` já tem `plataforma_digital` |
| `Cad_Participante_Qualificacao_Cbs` | **Nenhuma mudança:** a inscrição da plataforma é a qualificação de regime regular |

### 5.4 Como o Motor decide o fundamento

A ordem é fixa e vale só para `Papel_Empresa` = `plataforma` e `fornecedor`; para o `adquirente`, o Motor só preenche a diferença do art. 23.

| Ordem | Condição | `Responsabilidade_Plataforma` | Fundamento |
|---:|---|---|---|
| 1 | `Controla_Elemento_Essencial` falso | `nao_responsavel_sem_elemento_essencial` | LC 214, art. 22, § 11 |
| 2 | `Tipo_Operacao` é `importacao` ou `remessa_internacional` | `solidaria_fornecedor_exterior` | Art. 22, I; art. 64, § 5º, IX; art. 96 |
| 3 | Fornecedor no País e `Situacao_Informacao_Operacao` diferente de `prestada`, **com informação exigida** | `solidaria_sem_informacao` | Art. 22, II, "a" |
| 4 | Vínculo vigente com `Opcao_Plataforma` = `substituta_tributaria` e anuência registrada | `substituta_tributaria` | Art. 22, § 13 |
| 5 | Vínculo vigente com `Opcao_Plataforma` = `emite_e_paga` e anuência registrada | `por_opcao_emissao_e_pagamento` | Art. 22, § 12 |
| 6 | Fornecedor contribuinte (inscrito ou não) e `Emissor_Documento` = `nao_emitido` | `solidaria_sem_documento` | Art. 22, II, "b" |
| 7 | `ID_Documento_Fiscal` vazio | `solidaria_nao_registrada` | Art. 22, II, "c" |
| 8 | Nenhuma das anteriores | `nao_responsavel_nenhuma_hipotese` | Art. 22, caput (sem hipótese) |

**A ordem entre as linhas 3 a 7 é leitura minha** (achado 12; C290). Quando mais de uma linha se aplica, o Motor grava a primeira, escreve as outras em `Observacao` e mostra todas no aviso.

**Débito (`Regra_Apuracao_Debito`).** Fornecedor residente no País e **inscrito** como contribuinte, no regime regular ou em regime favorecido: `regras_do_fornecedor` (§ 10, I). Nos demais casos: `regime_regular`, com alíquotas, regimes diferenciados e regimes específicos do regime regular (§ 10, II). A `aliquota_referencia` só vale se o vínculo tem `Calcula_Por_Aliquota_Referencia`, falta a informação das regras do fornecedor **e** o fundamento é um dos das linhas 4, 5 e 6 (§ 15, que remete aos §§ 12 a 14).

**Diferença.** Se a alíquota incidente é maior que a de referência, `a_pagar`; se é menor, `a_devolver` (§ 15). No art. 23, a parte é o adquirente ou o importador; no § 15 a parte é a pergunta C289.

**`Responde_Por_Diferenca`.** Falso quando `Split_Disponivel` e `Informacao_Split_Prestada` são verdadeiros e `Situacao_Informacao_Operacao` é `prestada`, para fornecedor residente no País (§ 7º). Verdadeiro nos demais casos.

**`Sujeito_Passivo_Acrescimos`.** `fornecedor_exclusivamente` quando o fundamento é `solidaria_sem_documento`, a plataforma emitiu o documento em até `prazo_emissao_plataforma_dias` contados de `Data_Devida_Emissao` e pagou (§ 14); `plataforma_e_fornecedor` nos demais fundamentos de solidariedade; `nao_se_aplica` nos outros.

### 5.5 O que o ERP faz em cada papel

| Papel | O que registra | O que avisa |
|---|---|---|
| **Plataforma** | Uma linha por operação intermediada, com o fundamento, o documento (que ela mesma emite, nas opções), o devido e o pago por imposto, a informação do § 5º e a diferença | Falta de vínculo, de anuência, de inscrição, de elemento essencial; prazo de 30 dias; diferença sem título (avisos 1 a 3, 5, 6, 9 a 13) |
| **Fornecedor** | Uma linha por venda feita pela plataforma, com o que a plataforma assumiu (emitir, pagar, substituir) e a diferença a pagar ou a receber | Documento próprio duplicado de operação que a plataforma emite em nome dele (aviso 4); fornecedor não inscrito sem condição informada (aviso 7) |
| **Adquirente** | A linha da importação ou remessa intermediada, com a diferença do art. 23 e o marcador de recolhimento no câmbio | Diferença do adquirente ou importador em aberto (aviso 8) |

### 5.6 Ligações com os outros blocos

- **B1 (comércio exterior).** A importação e a remessa internacional são do B1. O B7 só diz que a plataforma responde e guarda a diferença do adquirente. O fallback do courier (Decreto, art. 175, II) é do B1.
- **B2 (qualificação).** A inscrição da plataforma e a condição do fornecedor vêm de `Cad_Participante_Qualificacao_Cbs`. A linha de carga dos 25% do nanoempreendedor completa o B2.
- **B0a (ajuste da operação).** O documento de ajuste da operação substituída é emitido pela plataforma (Decreto, art. 59, § 2º) e `Papel_Emitente_Documento` já tem o valor.
- **B5 (agência de turismo).** `Cad_Participante_Modelo_Intermediacao` é a remuneração do intermediário do serviço. Não se confunde com o vínculo do B7.
- **Documento 159 (documento consolidado).** A Q159-10 deixou o consolidado sem campo; o B7 mantém, pela ligação de várias operações a um documento.
- **PSP e split.** Adiados (D-N282 e D-N391). O B7 põe só os dois marcadores. O art. 32, § 2º, II, da lei (a plataforma informa o prestador de pagamento) é do módulo do PSP.
- **EFD-ICMS/IPI, registro 1601.** `Mov_Titulo_Baixa.ID_Participante_Intermediador` e `ID_Participante_Instituicao_Pagamento` continuam como estão. A Q176-E2 (a baixa por cartão ou marketplace chega com a credenciadora?) segue aberta com a equipe.
- **Restaurante e bar.** O art. 274, parágrafo único, II, da lei (art. 399, § 1º, II, do decreto) exclui da base os valores não repassados ao restaurante pelo serviço de entrega e intermediação por plataforma; é do B5 (bar e restaurante) e não está neste desenho.

## 6. Regras de texto: o que o Motor avisa

| N | Aviso | Quando |
|---|---|---|
| 1 | Nota com intermediador sem vínculo cadastrado | `Indicador_Intermediador` = `plataforma_terceiros` e não há vínculo vigente com o participante intermediador |
| 2 | Opção sem anuência | `Opcao_Plataforma` diferente de `nenhuma` e `Data_Anuencia_Fornecedor` vazia |
| 3 | Prazo de 30 dias vencendo ou vencido | `Emissor_Documento` = `nao_emitido`, fornecedor contribuinte, e passaram `prazo_emissao_plataforma_dias` de `Data_Devida_Emissao` (a plataforma perde a limitação do § 14) |
| 4 | Documento duplicado | A empresa é fornecedora, o vínculo tem opção de emitir e a empresa emitiu documento próprio da mesma operação |
| 5 | Plataforma sem elemento essencial | `Eh_Plataforma_Digital` verdadeiro e nenhum `Controla_*` verdadeiro, ou `Atividade_Unica_Excluida` diferente de `nenhuma` |
| 6 | Plataforma sem inscrição no regime regular | `Eh_Plataforma_Digital` verdadeiro e sem `Cad_Participante_Qualificacao_Cbs` vigente com `contribuinte_regime_regular` (art. 23) |
| 7 | Fornecedor não inscrito sem condição informada | Fornecedor residente no País sem inscrição e sem `Condicao_Informada_Administracao` (a plataforma não sabe se ele é contribuinte, § 4º) |
| 8 | Diferença do adquirente ou importador | Operação de importação ou remessa com `Recolhido_Pelo_Cambio` verdadeiro e diferença em aberto |
| 9 | Diferença sem título | `Sentido_Diferenca` diferente de `sem_diferenca`, `Situacao_Diferenca` = `aberta` e `ID_Titulo_Diferenca` vazio |
| 10 | Informação das operações pendente | `Situacao_Informacao_Operacao` = `pendente` (só depois de o ato fixar prazo) |
| 11 | Plataforma responde pela diferença | `Responde_Por_Diferenca` verdadeiro e `Split_Disponivel` ou `Informacao_Split_Prestada` falsos |
| 12 | Fundamento informado diferente do calculado | `Origem_Responsabilidade` = `informado_pelo_usuario` e o Motor calcularia outro valor |
| 13 | Fornecedor em regime favorecido e opção de substituir | `Fornecedor_Contribuinte` = `contribuinte_regime_favorecido` e fundamento `substituta_tributaria` (as regras do Simples dependem da C291) |

## 7. Perguntas

| Id | Pergunta | Recomendação |
|---|---|---|
| Q212-1 | Aprova a entidade **`Cad_Participante_Plataforma_Fornecedor`** (17 campos) como no 5.2, servindo aos dois lados pelo `Papel_Empresa`? | Sim |
| Q212-2 | Aprova **`Mov_Plataforma_Operacao`** (27 campos) e **`Mov_Plataforma_Operacao_Tributo`** (13 campos) como no 5.2? | Sim |
| Q212-3 | Aprova os **6 campos novos** de `Cad_Empresa_Perfil_Fiscal` (5.3)? | Sim |
| Q212-4 | Acrescenta os valores **`plataforma_digital`** e **`importador`** em `Cad_Participante_Classe.Classe` (Q116-3, que ficaram de fora)? | Sim |
| Q212-5 | Aceita que a responsabilidade fique em **um valor** (o fundamento principal, 8 valores) pela **ordem do 5.4**, com os outros fundamentos em `Observacao`? A ordem é leitura minha e vai ao contador (C290) | Sim, provisório |
| Q212-6 | Aceita os dois **marcadores de split** (`Split_Disponivel` e `Informacao_Split_Prestada`), sem cálculo, compatíveis com o split adiado (D-N282)? | Sim |
| Q212-7 | Aceita que o documento emitido pela plataforma em nome do fornecedor use `Mov_Documento_Fiscal` **sem campo novo**, com `ID_Participante_Emitente` apontando o fornecedor, até o ato e o leiaute saírem? | Sim |
| Q212-8 | Aceita que o Motor **proponha a linha de operação** quando a nota traz intermediador de plataforma de terceiros, e o usuário confirme? | Sim |
| Q212-9 | Aprova as **2 linhas de parâmetro** (30 dias e 25% do nanoempreendedor), ambas provisórias até o contador validar? | Sim |
| Q212-10 | Aceita **IBS e CBS na mesma linha de operação** (uma linha de tributo por imposto), embora só o Decreto da CBS tenha sido lido e o regulamento do IBS esteja ausente? | Sim |
| Q212-11 | Mantém o papel **`adquirente`** (art. 23, parágrafo único, e art. 97), ou deixa só plataforma e fornecedor? | Manter |
| Q212-12 | Aprova os **13 avisos** do Motor (seção 6) e as **12 regras** de texto do Anexo A? | Sim |
| Q212-13 | **Há hoje cliente ou empresa do grupo que opere uma plataforma ou venda por plataforma?** A resposta decide a prioridade da implantação do B7 (como a Q158-E4 fez com a ZFM). | Responder |

## 8. O que acontece se você aprovar

- **Tudo (Q212-1 a Q212-13):** 3 entidades novas, **63 campos** (57 nas entidades novas e 6 em `Cad_Empresa_Perfil_Fiscal`), **14 campos de referência** (4 + 6 + 4), nenhum domínio novo, 2 valores novos de enumeração e 2 linhas de parâmetro. Sobre a revisão 40: **1.201 entidades, 13.801 campos, 3.568 campos de referência e 360 domínios**; entidades mestres de 244 para 245. São somas minhas, a conferir no "consolidar".
- **Carga:** 2 linhas de parâmetro (provisórias) e 12 regras de texto (Anexo A). Não há carga de vínculo nem de operação: são dados da empresa.
- **Ao contador:** nove perguntas novas, C287 a C295 (documento 188, Parte 17).
- **Se a Q212-1 vier "não":** a empresa fornecedora não sabe se a plataforma emite e paga em nome dela, e o aviso de duplicidade cai; a plataforma perde onde guardar a anuência.
- **Se a Q212-13 vier "não há":** o desenho fica aprovado e a implantação espera cliente, como o PSP.
- **Nada é aplicado antes de "consolidar".**

## 9. Limites

- **Não li:** o **ato conjunto da RFB e do CGIBS** que o art. 22 manda editar (critérios da opção e da anuência, forma do documento consolidado, informações do § 5º e do split); o **regulamento do IBS** do Comitê Gestor; **nota técnica de leiaute** de documento fiscal com plataforma; os **arts. 31 a 35 da LC 214** (split, só as remissões); e o **regime de tributação simplificada** dos arts. 93 a 95 e da legislação aduaneira.
- **Não achei** na LC nem no Decreto o prazo para a plataforma prestar a informação do § 5º. Por isso `Situacao_Informacao_Operacao` tem o padrão `nao_exigida` e o aviso 10 só passa a valer com o ato.
- **A ordem de precedência do 5.4** (linhas 3 a 7) é leitura minha. A lei lista as hipóteses sem dizer qual prevalece.
- **A anuência do fornecedor** é só guardada. O ERP não valida a forma exigida pelo ato conjunto.
- **A mesma regra para IBS e CBS** é suposição: o texto lido para o IBS é só o da LC.
- **O PSP e o split** continuam fora (D-N282 e D-N391): nenhuma entidade de segregação, recolhimento ou tolerância mensal foi desenhada.
- **O `importador`** entra só como valor da classe; o processo da importação é do B1.
- **Nada foi conferido com a Receita nem com o Comitê Gestor**; as leituras são do texto das normas.

## Anexo A. As 12 regras provisórias do Motor

| Regra | Se | Resultado | Fundamento | Vigência |
|---|---|---|---|---|
| R1 | `Controla_Elemento_Essencial` falso | `nao_responsavel_sem_elemento_essencial` | LC 214, art. 22, § 11 | 01/01/2027 |
| R2 | `Tipo_Operacao` é `importacao` ou `remessa_internacional` | `solidaria_fornecedor_exterior`; débito pelo regime regular; `Recolhido_Pelo_Cambio` quando a plataforma ou o fornecedor no exterior não se inscreveu | Art. 22, I e § 10, II; art. 23, parágrafo único; art. 64, § 5º, IX; art. 96 | 01/01/2027 |
| R3 | Fornecedor no País; informação do § 5º exigida e não prestada | `solidaria_sem_informacao` | Art. 22, II, "a" | 01/01/2027 |
| R4 | Vínculo com `substituta_tributaria` e anuência | `substituta_tributaria`; documento emitido pela plataforma; débito pelo § 10, I ou II | Art. 22, § 13 | 01/01/2027 |
| R5 | Vínculo com `emite_e_paga` e anuência | `por_opcao_emissao_e_pagamento` | Art. 22, § 12 | 01/01/2027 |
| R6 | Fornecedor contribuinte; documento não emitido | `solidaria_sem_documento`; se a plataforma emite em 30 dias e paga, acréscimos só do fornecedor | Art. 22, II, "b", e § 14 | 01/01/2027 |
| R7 | Operação sem documento fiscal | `solidaria_nao_registrada` | Art. 22, II, "c" | 01/01/2027 |
| R8 | Nenhuma das anteriores | `nao_responsavel_nenhuma_hipotese` | Art. 22, caput | 01/01/2027 |
| R9 | Débito do fornecedor residente no País inscrito (regular ou favorecido) | `regras_do_fornecedor`; senão `regime_regular`; `aliquota_referencia` se o vínculo permite, falta a informação e o fundamento é R4, R5 ou R6 | Art. 22, §§ 10 e 15 | 01/01/2027 |
| R10 | Alíquota incidente maior ou menor que a de referência | `a_pagar` ou `a_devolver`; parte: fornecedor (§ 15) ou adquirente ou importador (art. 23) | Art. 22, § 15; art. 23, parágrafo único | 01/01/2027 |
| R11 | Split possível, informação do § 6º prestada e do § 5º prestada, fornecedor no País | `Responde_Por_Diferenca` falso | Art. 22, § 7º | 01/01/2027 |
| R12 | Fornecedor sem inscrição e sem condição informada | Aviso 7; débito pelo regime regular | Art. 22, §§ 4º e 10, II | 01/01/2027 |

A vigência de 01/01/2027 é a do início do IBS e da CBS plenos para o regime regular; a Lei 214 já vale desde 2026, mas a responsabilidade da plataforma só tem efeito com a operação tributada (leitura minha).

## Anexo B. Valores das enumerações novas

**`Responsabilidade_Plataforma` (8 valores):**

| Código | Quando | Fundamento |
|---|---|---|
| `nao_responsavel_sem_elemento_essencial` | A plataforma não controla nenhum dos quatro elementos na operação | Art. 22, § 11 |
| `nao_responsavel_nenhuma_hipotese` | Nenhuma das hipóteses do caput nem das opções se aplica | Art. 22, caput |
| `solidaria_fornecedor_exterior` | Fornecedor no exterior: solidária com o adquirente e em substituição ao fornecedor | Art. 22, I |
| `solidaria_sem_informacao` | Fornecedor no País; a plataforma não presta as informações do § 5º | Art. 22, II, "a" |
| `solidaria_sem_documento` | Fornecedor contribuinte não emite o documento fiscal no valor da operação | Art. 22, II, "b" |
| `solidaria_nao_registrada` | A operação não é registrada em documento fiscal eletrônico | Art. 22, II, "c" |
| `por_opcao_emissao_e_pagamento` | A plataforma optou, com anuência, por emitir em nome do fornecedor e pagar | Art. 22, § 12 |
| `substituta_tributaria` | A plataforma optou, com anuência, por ser substituta (emitir, apurar e pagar) | Art. 22, § 13 |

**Outras enumerações:**

| Campo | Valores |
|---|---|
| `Opcao_Plataforma` | `nenhuma`, `emite_e_paga`, `substituta_tributaria` |
| `Papel_Empresa` (vínculo) | `plataforma`, `fornecedor` |
| `Papel_Empresa` (operação) | `plataforma`, `fornecedor`, `adquirente` |
| `Tipo_Operacao` | `interna`, `importacao`, `remessa_internacional` |
| `Emissor_Documento` | `fornecedor`, `plataforma_em_nome_do_fornecedor`, `nao_emitido` |
| `Fornecedor_Contribuinte` | `contribuinte_regime_regular`, `contribuinte_regime_favorecido`, `contribuinte_nao_inscrito`, `nao_contribuinte`, `nao_informado` |
| `Regra_Apuracao_Debito` | `regras_do_fornecedor`, `regime_regular`, `aliquota_referencia` |
| `Situacao_Informacao_Operacao` | `nao_exigida`, `pendente`, `prestada` |
| `Sujeito_Passivo_Acrescimos` | `nao_se_aplica`, `fornecedor_exclusivamente`, `plataforma_e_fornecedor` |
| `Sentido_Diferenca` | `sem_diferenca`, `a_pagar`, `a_devolver` |
| `Parte_Da_Diferenca` | `fornecedor`, `adquirente_ou_importador` |
| `Situacao_Diferenca` | `nao_se_aplica`, `aberta`, `liquidada`, `cancelada` |
| `Atividade_Unica_Excluida` | `nenhuma`, `acesso_internet`, `servico_pagamento`, `publicidade`, `busca_comparacao_sem_cobranca_por_venda` |
| `Condicao_Informada_Administracao` | `contribuinte`, `nao_contribuinte` |

## Anexo C. LC 214 e Decreto 12.955: correspondência dos dispositivos

| Tema | LC 214 (com a LC 227) | Decreto 12.955 (só CBS) |
|---|---|---|
| Responsabilidade da plataforma (I e II) | Art. 22, caput | Art. 20, caput |
| Conceito de plataforma e elementos essenciais | Art. 22, § 1º | Art. 20, § 1º |
| Quem não é plataforma | Art. 22, § 2º | Art. 20, § 2º |
| Dispensa de inscrição do fornecedor no exterior que opera só por plataforma inscrita | Art. 22, § 3º | **Não repetido** |
| Condição de contribuinte informada pela administração | Art. 22, § 4º | Art. 20, § 3º |
| Informações das operações ao Comitê Gestor e à RFB | Art. 22, § 5º | Art. 20, § 4º |
| Split quando a plataforma inicia o pagamento | Art. 22, § 6º | Art. 20, § 5º (o § 6º define "disponível") |
| Sem responsabilidade pela diferença | Art. 22, § 7º | Art. 20, § 7º |
| Débito pelas regras do fornecedor ou do regime regular | Art. 22, § 10 | Art. 20, § 8º |
| Sem elemento essencial, sem responsabilidade | Art. 22, § 11 | **Não repetido** (decorre do § 1º, II) |
| Emitir documentos em nome do fornecedor e pagar | Art. 22, § 12 | Art. 20, § 9º |
| Substituta tributária | Art. 22, § 13 | Art. 20, § 10 |
| Prazo de 30 dias e acréscimos só do fornecedor | Art. 22, § 14 | Art. 20, § 11 |
| Alíquota de referência e diferença | Art. 22, § 15 | Art. 20, § 12 |
| Inscrição da plataforma | Art. 23, caput | Art. 105, § 1º |
| Não inscritos no exterior: câmbio e diferença | Art. 23, parágrafo único | Art. 21 |
| Importação por plataforma | Art. 64, § 5º, IX | Art. 72 |
| Remessa internacional | Arts. 95, 96 e 97 | Arts. 172, 173 e 178 |
| Documento emitido pela plataforma | Art. 22, §§ 12, I, e 13, I | Art. 59, § 2º; art. 115, VII |
| Nanoempreendedor, 25% da receita | Art. 26, § 10 | Art. 25, § 14 |

## Anexo D. Perguntas ao contador (C287 a C295, documento 188, Parte 17)

| Id | Assunto |
|---|---|
| C287 | A opção do § 12 do art. 22 (emitir os documentos e pagar): as duas partes são independentes ou formam um pacote? A plataforma pode pagar sem emitir em nome do fornecedor? |
| C288 | O que prova que a plataforma "controla" cobrança, pagamento, termos e condições ou entrega (§ 1º, II) e se o controle vale por operação ou por canal de venda |
| C289 | A diferença "devolvida" do § 15: a quem, por qual meio (compensação, split ou restituição), em que prazo e quem calcula; e se o § 15 vale fora das hipóteses dos §§ 12 a 14 |
| C290 | Quando mais de um fundamento se aplica (caput I, II "a", "b" e "c" e as opções), qual prevalece; e se a plataforma optante que não presta a informação do § 5º continua protegida pelo § 7º |
| C291 | Fornecedor em regime favorecido (Simples, MEI, nanoempreendedor): o que significa apurar "pelas regras do fornecedor" na substituição do § 13 e como a plataforma sabe o enquadramento |
| C292 | Documento emitido pela plataforma em nome do fornecedor: quem consta como emitente, qual certificado assina, o que muda na chave de acesso e como o fornecedor recebe o documento; e o prazo do ato do documento consolidado |
| C293 | Informações do § 5º: leiaute, periodicidade e prazo; como a plataforma identifica o fornecedor que não é contribuinte; e desde quando é exigível |
| C294 | Split e § 7º: enquanto o split não existe para o meio de pagamento (Pix, cartão, boleto), a plataforma responde pela diferença? Como vale a fase gradual do split (Decreto, art. 33) |
| C295 | Fornecedor no exterior dispensado de inscrição por operar só por plataforma inscrita (§ 3º): como se prova o "exclusivamente"; e como isso convive com o recolhimento no câmbio do art. 23, parágrafo único |

