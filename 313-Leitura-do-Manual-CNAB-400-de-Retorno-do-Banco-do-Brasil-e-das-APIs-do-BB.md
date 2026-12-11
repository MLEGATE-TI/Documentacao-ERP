# Leitura do Manual CNAB 400 de Retorno do Banco do Brasil e das APIs do BB — Documento 313

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Aprovado em 10/12/2026 («consolidar» de Alberto, D-N863; documento 314, revisão 80; documento 250, versão 54). Onde este documento diz «nada aplicado» ou «a escrever na versão 54», leia-se: as regras e as perguntas propostas aqui entraram no documento 250; o dicionário recebeu só os 7 campos descritos no documento 314 (e só o documento 313 os originou).*

*Alberto enviou, em duas mensagens, quatro PDFs («outros documentos»), sete especificações OpenAPI do portal Developers do Banco do Brasil e o endereço do portal de apoio, mais cinco especificações coladas no texto. Este documento diz o que cada coisa é, compara com o documento 250 (versão 53) e com o 312, e propõe o que mudar. **Nada foi alterado no dicionário nem no documento 250.** São leituras minhas; corrija-me.*

# 1. Resumo

**Duas fontes novas valem muito.** A primeira é o **Manual Técnico «Cobrança BB, Layout de Arquivo Retorno CNAB400/CBR643», de novembro de 2026, para convênios de 7 posições**: é o primeiro manual oficial de CNAB do Banco do Brasil que li (o 250 dizia que os manuais de CNAB do BB «não vieram», Q250-27 item i). A segunda é a API **«Pagamentos em Lote» (versão 1.2.1)**, que **não estava entre os 17 arquivos da versão 7 do 250** e traz o que o 250 dizia faltar no BB: **pagamento de boleto, de guias com código de barras, de DARF, GPS e GRU, de transferência (crédito em conta, TED, poupança, depósito judicial) e de Pix em lote**, com liberação, cancelamento e troca de data.

**Um achado muda uma afirmação do documento 312.** A tabela de recusa do CNAB 400 do BB (comando 03, motivos 01 a 89 e 99) **tem os mesmos números da lista que você me passou, mas outro sentido em todos os que comparei** (68 de 68): no 400, o 09 é «data de vencimento inválida», o 33 é «nosso número já existente», o 63 é «DV do nosso número inválido» e o 99 é «outros motivos». Na sua lista, o 09 é «nosso número duplicado», o 33 «valor do abatimento inválido», o 63 «entrada para título já cadastrado» e o 99 «contrato inexistente». Leitura minha: a sua lista é a do **CNAB 240** do BB (padrão FEBRABAN), e o 400 tem **tabela própria**. Então a regra da R167 («por banco, layout e versão») era certa, mas o tratamento que propus para o 09, o 63 e o 60 **vale só para o 240**.

**Dois dos quatro PDFs são cópias exatas** do que já li: o `…4008-524-0121-layout-cobranca-versao-portugues_1.pdf` é o **Bradesco cobrança 400, v17**, e o `…cobranca_cnab240_1.pdf` é o **Itaú CNAB 240 de janeiro de 2017** (conferi byte a byte). O **SIGCB da Caixa (CNAB 240, abril de 2017)** é uma versão **mais antiga** do que o 250 já leu (67.118 v031); não traz nada que o 250 não tenha.

# 2. O que veio

| Arquivo | O que é | Situação |
|---|---|---|
| `ab7ade8b-…layout-cobranca-versao-portugues_1.pdf` | Bradesco cobrança CNAB 400, v17 (2020) | **Cópia exata** do que está no documento 311 |
| `8cc25999-…cobranca_cnab240_1.pdf` | Itaú CNAB 240 cobrança (janeiro de 2017) | **Cópia exata** do que está no documento 311 |
| `fd2660c2-…sigcb_layout_240.pdf` | Caixa SIGCB, CNAB 240 de cobrança, **abril de 2017**, 79 páginas | **Mais antigo** que o 67.118 v031 do 250; ver seção 6 |
| `1ff0fec5-…Doc2628CBR643Pos7.pdf` | **BB, retorno CNAB 400/CBR643, novembro de 2026**, convênios de 7 posições, 28 páginas | **Novo**; seções 3 a 5 |
| Pagamentos em Lote **1.2.1** | Pagamento em lote de boleto, guia, tributo, transferência e Pix | **Novo**; seção 7 |
| Cobranças **3.2.2**, Pix **2.10.7**, PagBB **1.2.1**, Extratos **2.0.1**, Fundos **1.0.4**, Validação de Contas **1.0.4** | As seis já lidas na versão 7 | **Mesmas versões** que o 250 registra |
| BB Pay **2.2.9** | O 250 registra 2.2.8 | **Uma versão de correção mais nova**; não tenho o arquivo antigo para comparar |
| Serviços de Arrecadação **2.0.9**, Arrecadação Integrada ao Pix **1.0.10**, BB Pay Arrecadação **1.0.1**, Débito Automático **3.0.3** | O 250 guarda só «v2», «v1», «v1» e «v3» | Não sei se mudaram; todas são do lado de **quem arrecada** (R60, fora do desenho) |
| `apoio.developers.bb.com.br/apis` | Portal de apoio do BB | **Não consegui ler**: a página entrega só o esqueleto e carrega a lista por programa (JavaScript) |

# 3. O manual do BB, CNAB 400 de retorno

## 3.1 O que o manual cobre e o que não cobre

Cobre **só o retorno** (nada de remessa) e **só convênios de 7 posições** (1.000.000 a 9.999.999). Não diz como é o retorno dos convênios mais antigos. O título do manual é «Soluções em Recebimentos, Cobrança Integrada BB, Orientações Técnicas». Tem uma lista de alterações em relação à versão anterior: os domínios das ocorrências do QR Code Pix (nota 27), os eventos de duplicata (notas 28 e 29), os campos do **split payment** (nota 30) e o registro opcional dos **1º, 2º e 3º descontos**.

## 3.2 Os registros

| Registro | O que traz |
|---|---|
| **Header** (tipo 0) | Operação 2, serviço 01 «COBRANCA», prefixo da agência, conta, nome do cedente, **«001BANCODOBRASIL»**, data DDMMAA, **sequencial do retorno** (7), **número do convênio** (7), sequência do registro |
| **Detalhe tipo 7** (58 campos) | Número de controle do participante (25), **nosso número (17)**, tipo de cobrança, dias para cálculo, **natureza do recebimento (posições 87 e 88)**, carteira, variação, **comando (109 e 110)**, data de liquidação, «seu número» (10), vencimento, valor do boleto, **banco e agência recebedora**, espécie, **data do crédito**, tarifa, outras despesas, juros e IOF do desconto, abatimento, **desconto concedido**, **valor recebido**, juros de mora, outros recebimentos, valor do lançamento, indicativo de débito ou crédito, valor do ajuste, cobrança compartilhada (333 a 390), **autorização de liquidação parcial (391)**, **canal de pagamento (393 e 394)** |
| **Detalhe tipo 2** (partilha, carteira 17) | Nosso número e, por favorecido, banco, câmara, agência, conta, nome, valor informado e valor partilhado; documentos dos favorecidos |
| **Detalhe tipo 5** (opcionais) | Serviço 01 e-mail do bloqueto; **10 boleto com Pix** (ocorrência do QR Code, URL ou chave, TXID); 08 três descontos; 04 dados do cheque; 06 «seu número» de 15 posições; 09 **eventos de duplicata**; 10 **split payment**; 04 partilha com ISPB |
| **Detalhe tipo 3** | Retorno de Vendor (financiamento ao comprador), com equalização |
| **Trailer** (tipo 9) | Quantidade, valor e número do aviso **por tipo de cobrança** (simples, vinculada, caucionada, descontada, Vendor) |

## 3.3 Os domínios que o manual traz (contagem minha)

O manual diz que **os mesmos dois campos (87 e 88) têm domínios diferentes conforme o comando**. Contei: **47 comandos** (nota 07); recusa do comando 03 com **86 motivos** (01 a 67, 69 a 77, 80 a 87, 89 e 99); natureza da liquidação com 10 códigos, da entrada com 5 e da **baixa com 13**; motivos próprios dos comandos 47 (11), 72 (2), 85 (15), 86 (10) e 93 (3); **canal de pagamento com 12 códigos na liquidação** (01 a 11 e 61 Pix), 2 na confirmação de entrada (00 e 50 DDA) e 8 na baixa operacional; espécie com 17 códigos; ocorrência do QR Code com 13; eventos de duplicata com 10 comandos e 15 ocorrências. O tipo de cobrança tem cinco valores (1 simples, 2 vinculada, 4 descontada, 7 simples da carteira 17, 8 Vendor).

## 3.4 O que muda no motor (leitura minha)

1. **Chave de tradução.** A chave do mapa de ocorrências do BB 400 é o **comando (109 e 110) mais o código das posições 87 e 88**, e, no comando 93, mais o canal (393 e 394). Só o comando não basta. O 250 já prevê `Codigo_Banco` mais `Codigo_Complementar_Banco`; aqui o complementar é o das posições 87 e 88.
2. **Campo de significado duplo.** As posições 280 a 292 são «outros recebimentos» (dinheiro) na liquidação, mas no comando 39 trazem o **prazo limite** (os três primeiros dígitos são os dias; exemplo «0290000000000») e nos comandos 85 e 86 o **agente negativador** (010 Serasa, 011 Quod). O leitor **não pode** tratar esse campo como valor em todo retorno.
3. **Liquidação não é sempre pagamento final.** O comando **07** é «liquidação por conta/parcial» e o **08** «por saldo»; o 06 com natureza 03 ou 11 significa que o **residual foi todo liquidado**. O comando **46** é «pago com cheque, aguardando compensação» e o **44** «pago com cheque devolvido»; as naturezas 04, 10 e 11 também são «cheque a compensar». O R107 diz que só pagamento baixa; leio que **parcial** deixa o título aberto com saldo e **cheque a compensar** não baixa até a compensação.
4. **Baixa de título tem 13 naturezas**, e várias podem ser pagamento por outro meio: **16** «duplicata liquidada por outro meio», **19** «débito automático» e **31** «liquidado anteriormente». Pelo R107 não baixo por pagamento sem uma liquidação; proponho **`alertar`** nesses três.
5. **Baixa operacional (comando 93).** Domínio: **01 baixa operacional BB, 02 baixa operacional outros bancos, 10 cancelamento de baixa operacional**, com canal 01 caixa, 02 TAA, 03 internet, 05 correspondente, 06 central, 07 arquivo, 08 DDA e 61 Pix. **A data do crédito só vem nos comandos 06, 07, 08 e 15** (nota 10), então leio que o 93 é **aviso de pagamento, sem crédito**. Isso **confirma em parte** a leitura da R56 sobre os códigos 1, 2 e 10 do webhook, mas o manual **não diz se o dinheiro já está na conta**: a Q250-27 (b) segue aberta. O código do Pix é **61 no CNAB** e **4 no webhook**: a tradução de canal é por layout.
6. **Tipos de cobrança e partilha.** Cobrança **vinculada (2), descontada (4) e Vendor (8)** são produtos de financiamento; a **partilha da carteira 17** (registros tipo 2 e tipo 5 com ISPB) e a **cobrança compartilhada** (posições 333 a 390) dividem o crédito entre convênios ou favorecidos. Tudo isso é a mesma família do **rateio de crédito**, que o 250 deixou **fora do desenho** (R46, Q250-19 e Q250-44). Leitura minha: retorno desses tipos vai para **`alertar`**, sem baixar.
7. **Nosso número.** O manual dá 17 posições (convênio de 7 mais 10 do sequencial). A API de cobranças usa 20 posições. **Leitura minha:** os 20 são **três zeros mais os 17** do CNAB; **confirmo com o BB** antes de gerar chave de reconciliação.
8. **Dois identificadores do cliente.** O **«número de controle do participante»** (25 posições, comando 41 o altera) e o **«seu número»** (10 posições; 15 posições no registro opcional, devolvido só se a remessa mandou no mínimo 11 caracteres). Leitura minha: o controle do participante é o melhor identificador de casamento do ERP; guardar nos dois lugares o que já existe como `Id_Externo_Banco`.
9. **Split payment no retorno, previsto para junho/2027.** O registro 5 de serviço 10 traz a **chave do documento fiscal**, **CBS e IBS informados, corrigidos, em aberto e segregados**, o **ID do split** (35), o **valor pago menos CBS/IBS segregados**, a **parcela repassada ao novo titular** (boleto negociado) e o **crédito tributário**. O dicionário já tem `Valor_Tributo_Split` e `Canal_Split` na baixa (módulo 08); **não os troco agora**, mas anoto que o retorno do BB vai trazer **onze valores e dois identificadores** (a chave do documento fiscal e o ID do split) que hoje não têm lugar. Fica para quando a Plataforma CBS tiver data (documento 36).
10. **Eventos de duplicata (escrituração).** O registro 5 de serviço 09 e o comando 65 devolvem o ciclo da duplicata escritural (68 a 78 e 15 ocorrências de erro). Não achei esse assunto no 250; **fora do desenho** até você dizer se a Mlegate emite duplicata escritural.
11. **Negativação.** Comandos 85 e 86, com 15 e 10 motivos. O 250 já tem protesto e negativação na cobrança por API; aqui entram como **informativo** (aceita, cancelada, recusada, excluída).

## 3.5 Inconsistências dentro do manual

- O **84** aparece duas vezes na tabela de recusa, com sentidos diferentes («boleto não localizado na existência/baixado por protesto» e «título não localizado na existência»).
- O **81** («data para concessão do desconto inválida») traz os subcódigos **11 e 12** numa página e **13 e 14** na outra; a tabela de 69 a 89 aparece **duas vezes**.
- Na baixa, **46 e 47** têm o mesmo texto («por alteração da variação»).
- O serviço **04** do registro 5 é usado **duas vezes** (partilha com ISPB e dados do cheque) e o serviço **10** também (boleto com Pix e split). Leitura minha: um convênio não mistura os dois, mas o manual não diz como o leitor os distingue.

Nada disso impede a leitura, mas cada ponto vira pergunta ao banco (Q250-85).

# 4. O efeito sobre o documento 312

| O que o 312 dizia | Depois do manual |
|---|---|
| «Os códigos 01 a 67 do BB são o padrão FEBRABAN» | **Vale para a lista que você mandou** (leitura minha: CNAB 240). **O CNAB 400 do BB tem tabela própria**, com os mesmos números e outro sentido |
| 88 «arquivo em duplicidade»; 99 «contrato inexistente» | **Só aparecem na lista do 240.** No 400, o 87 é «código de movimento inválido», o 89 «rejeição da alteração dos dados do pagador» e o 99 «outros motivos»; **não há 88** |
| Tratamento do 09, 63 e 60 (reenvio, R28) | **Só no 240.** No 400, o equivalente é o **33** «nosso número já existente»; o **53** «título já se encontra na situação pretendida» é idempotente (consultar e tratar como confirmação); o **30** «registro de boleto já liquidado» é `alertar` |
| Q250-84 (a) a (d) | (a) a lista é do **240** (leitura minha, o banco confirma); (b) no 400 existem 69 a 89, com sentido diferente; (c) o 88 não existe no 400; (d) o 99 do 400 é «outros motivos». **Falta o manual do 240** |

# 5. Proposta de mapa de ocorrências do BB, CNAB 400 (para você aprovar; a carga não foi feita)

| Comando (109 e 110) | O que é | `Acao_Erp` | `Motivo_Baixa` |
|---|---|---|---|
| 02 | Confirmação de entrada (canal 00 ou 50 DDA) | `confirmar_registro` | |
| 03 | Comando recusado (motivo nas posições 87 e 88) | `rejeitar` (o texto vai para `Motivo_Rejeicao`; exceções na seção 4) | |
| 06 | Liquidação normal | `baixar_titulo` | `pagamento` |
| 07 | Liquidação por conta/parcial | **registrar recebimento parcial**; o título **continua aberto** com saldo (R169) | |
| 08 | Liquidação por saldo | `baixar_titulo` | `pagamento` |
| 15 | Liquidação em cartório | `baixar_titulo` | `pagamento_em_cartorio` |
| 05 | Liquidado sem registro (carteira 17, tipo 4) | `baixar_titulo` **só se o título existe**; senão `alertar` (R10) | `pagamento` |
| 46 | Pago com cheque, aguardando compensação | `informativo` com alerta; **não baixa** | |
| 44 | Pago com cheque devolvido | `estornar_baixa` (se já havia baixa) | |
| 09, 10, 20 | Baixa de título, baixa solicitada, débito em conta (natureza da baixa) | `encerrar_sem_pagamento` conforme a natureza abaixo | conforme a natureza |
| 12, 13, 14, 16, 21, 22, 25, 26, 28, 31 a 39, 41, 42, 47, 72, 73 | Confirmações de instrução (abatimento, vencimento, juros, nome, endereço, «seu número», desconto, multa, indexador, prazo limite, controle do participante, documento do sacado, valor nominal, tipo de cobrança, liquidação parcial) | `confirmar_registro` | |
| 19, 23, 24 | Confirmação de instrução de protesto; encaminhado a cartório; sustar protesto | `informativo` | |
| 11 | Boletos em ser (arquivo de existência) | `informativo` (conciliação) | |
| 61 | Registrado QR Code Pix (ocorrência 000 = registrado; 010 a 095 = recusas) | `confirmar_registro` com 000; `alertar` nas outras | |
| 65 | Eventos de duplicata | `informativo`; **fora do desenho** | |
| 85, 86 | Inclusão e exclusão de negativação | `informativo`; recusas viram `alertar` | |
| 93 | Baixa operacional (01 BB, 02 outros bancos; 10 cancelamento) | `informativo` (aviso de pagamento); o 10 é `estornar_baixa` **se** o ERP baixou por aviso (R56) | |
| 96, 97, 98 | Despesas de protesto, sustação e custas antecipadas | `lancar_tarifa` | |
| Qualquer código sem linha | | `alertar` (R10) | |

**Naturezas da baixa (posições 87 e 88, comandos 09, 10 e 20):** 00 solicitada pelo cliente → `cancelamento_pelo_beneficiario`; 15 protestado → `baixa_por_protesto`; 90 baixa automática, 32 habilitado em processo, 33 incobrável por nosso intermédio, 34 transferido para créditos em liquidação, 51 acerto → `baixa_pelo_banco` (com alerta no 33 e no 34); **16, 19 e 31 → `alertar`** (podem ser pagamento por outro meio); 18, 46 e 47 (alteração de carteira ou variação) → `informativo` com alerta, porque o título pode mudar de nosso número.

# 6. SIGCB da Caixa, abril de 2017

É o leiaute CNAB 240 da cobrança da Caixa, de **abril de 2017**: 26 códigos de remessa e 37 de retorno (contagem feita à mão). **Não tem Pix** (o texto não traz a palavra «Pix» nem QR Code) e o retorno vai só até o código **62**: o 63, que o mapa da Caixa do 250 usa, ainda não existia; o 61 e o 62 já existem. É a **base** de que o 67.118 v031 (que o 250 leu, seção 3.20) é a evolução. **Superado; não muda o 250.** A única informação útil é a trilha de versões: o 61 e o 62 (valor nominal e valor mínimo/máximo) já existiam em 2017.

# 7. A API «Pagamentos em Lote» do BB, versão 1.2.1

## 7.1 O que é

API do BB para **solicitar, consultar, liberar, cancelar e alterar a data** de pagamentos em lote. São **33 operações** e **17 escopos**; há **dois conjuntos de endereços** (os `api.extranet…`, e os `pagamentos-lote.mtls.api…`, que exigem mTLS). A autenticação é a mesma da R53 (token, chave da aplicação na URL, mTLS nos endereços `mtls`).

| Produto | Operação de pedido | Limite por pedido | O que traz de específico |
|---|---|---|---|
| **Boleto** | `POST /lotes-boletos` | 100 | Só **código de barras de 44** (não aceita linha digitável); o **beneficiário (tipo e documento) é obrigatório** no pedido; o banco devolve valor nominal, desconto, mora e multa, **nome do beneficiário, pagador e avalista** |
| **Guia com código de barras** | `POST /lotes-guias-codigo-barras` | 100 | Concessionárias e tributos com código de barras de 44 |
| **DARF normal e preto** | `POST /lotes-darf-normal-preto` | 100 | Código da receita, tipo e número do contribuinte, apuração, referência, principal, multa, juros e vencimento |
| **GPS** | `POST /lotes-gps` | 100 | Código da receita, contribuinte, competência (mmaaaa), valor ao INSS, outras entradas, atualização monetária |
| **GRU** | `POST /pagamentos-gru` | 100 | Código de barras, competência, referência, **desconto, outras deduções, multa, juros e outros acréscimos** |
| **Transferência** | `POST /lotes-transferencias` | **350** | Crédito em conta, **TED**, poupança e **depósito judicial**; COMPE ou ISPB; finalidade da TED; conta pagamento; documento de débito e de crédito |
| **Pix** | `POST /lotes-transferencias-pix` | **320** | Chave (telefone, e-mail, CPF/CNPJ, aleatória) ou dados bancários; descrição do pagamento instantâneo (35); **não há conferência de titularidade da chave** |

O tipo de pagamento dos lotes de transferência e de Pix é **126 fornecedores, 127 salários, 128 diversos**. Leitura minha: o BB paga **folha** por aqui (127), sem layout próprio; o 250 dizia que a folha do BB não tinha documentação.

## 7.2 O ciclo

1. **Número da requisição:** o **cliente escolhe**, de **1 a 9.999.999**, único e «não sequencial». Existe `GET /proximos-numeros-requisicao` (1 a 100 números, **com limite de frequência**). O banco devolve, por lançamento, o **identificador do pagamento** (17 dígitos, de 90000000000000001 a 99999999999999999).
2. **Pedido:** estado da requisição **1 consistente, 2 parte inconsistente, 3 toda inconsistente, 4 pendente de ação do conveniado (falta autorizar), 5 em processamento, 6 processada, 7 rejeitada, 8 preparando remessa não liberada, 9 liberada via API, 10 preparando remessa liberada**; por lançamento, `indicadorAceite` S ou N e **até 10 códigos de erro**.
3. **Liberar:** `POST /liberar-pagamentos` com o número da requisição e o **`indicadorFloat`** (S ou N): concordância em pagar a **tarifa de antecipação de float**, cobrada só se a liberação for **depois** da data de cobrança de float do contrato. **O mesmo lote pode ser liberado mais de uma vez.** Depois da liberação, cada lançamento depende de **saldo até o horário limite** dele, da validação e das regras do contrato. A situação é consultada depois.
4. **Estado do lançamento:** 1 consistente, 2 inconsistente, 3 pendente, 4 agendado, 5 pago, 6 rejeitado, 7 devolvido, 8 cancelado, 9 debitado, 10 bloqueado, 11 aguardando débito.
5. **Cancelar:** `POST /cancelar-pagamentos`, **até 400 lançamentos** por chamada, com resposta S ou N por lançamento.
6. **Trocar a data:** `PUT /{idRequisicao}/data-pagamentos`: pela **data original** (todos os lançamentos daquela data na conta), não por lançamento.
7. **Consultas:** a requisição (300 por página), o lançamento de cada produto, os **devolvidos** (`GET /pagamentos`: janela de até 30 dias, 100 por página, **código, data, valor e sequência da devolução parcial**), os lançamentos por período (até 500 por página; traz o **código de autenticação (16)**, a data do débito e a forma do crédito), e o **comprovante do Pix** (linhas de texto; o banco **desaconselha extrair dados** dele).
8. **Débito na conta:** o `numeroDocumentoDebito` decide. **Sem número, ou o mesmo em todos os lançamentos, o extrato mostra uma linha só, com o total dos válidos; com um número por lançamento, o extrato mostra cada débito.** A modalidade do crédito (`tipoCredito`) vai de 1 a 71: 1 conta, 3 TED, 5 poupança, 13 guia com código, 21 guia sem código, 30 boleto BB, 31 boleto de outro banco, 45 Pix, 71 depósito judicial.

## 7.3 Contra o documento 250

| Ponto | Leitura |
|---|---|
| **Q250-27 (i)**, «manuais de pagamento de boleto, tributo, TED e folha do BB» | **Parte fechada pela API**: boleto, tributo, TED e Pix. **Continuam sem fonte**: o pagamento **por arquivo CNAB** e o **DDA** |
| **R58** (PagBB) | O padrão é o mesmo (incluir, conferir, liberar, acompanhar), mas **aqui o cliente escolhe um número de requisição por lote** e **o lote pode ser liberado de novo**; no PagBB a liberação «não se desfaz». A matriz `Liberacao_Do_Lote` = `pelo_erp_por_api` serve para os dois |
| **Débito do lote inteiro** (R58) | **No Pagamentos em Lote não é fixo**: o ERP escolhe, pelo `numeroDocumentoDebito`, entre **uma linha por lote** e **uma linha por pagamento**. A conciliação do extrato precisa saber qual foi usado |
| `Mov_Remessa_Bancaria_Item_Tributo` | Tem código da receita, contribuinte, apuração, referência, vencimento, principal, multa, juros, atualização monetária e outras entidades. **Faltam** o tipo **GRU** na enumeração `Tipo_Tributo` e três valores da GRU (**desconto, outras deduções e outros acréscimos**). Há ainda o **código identificador do tributo (2 posições)** de DARF e GPS, cujo sentido o arquivo não explica |
| Estados | A remessa já tem `aguardando_liberacao`, `parcialmente_processada`, `processada`, `rejeitada` e `cancelada`; os **estados 1 a 10 da requisição** e **1 a 11 do lançamento** cabem no mapa de ocorrências de pagamento, com **devolvido** reabrindo o título (R11) |
| Folha | A folha por este caminho é **transferência ou Pix com tipo 127**; o item de pagamento da folha (documento 11) não muda, só o canal |

## 7.4 Pontos que o arquivo não diz

O **horário limite** de cada produto; a **data de cobrança de float** e o valor da tarifa; a **lista dos códigos de erro e de devolução** (o arquivo manda para uma página do portal de apoio, que não consegui abrir); se o **contrato** (`codigoContrato`) é obrigatório (no DARF é, nos outros não) e se a requisição **cancelada** libera o número; como o ERP obtém o **documento do beneficiário** do boleto antes de pagar (é obrigatório no pedido); o que acontece com um **lançamento «aguardando débito» ou «bloqueado»**; o **limite diário** por conta.

# 8. Proposta para você decidir (nada foi aplicado)

**Q250-85 (nova, Banco do Brasil, CNAB 400):** (a) o seu convênio tem **7 posições**? Se não, qual manual vale; (b) o manual de **remessa** do 400 e o do **240** do BB; (c) as inconsistências da seção 3.5 (84 duplicado, 81 com 11 a 14, serviços 04 e 10 repetidos); (d) os 20 do nosso número da API são **três zeros mais os 17** do CNAB?; (e) o 93 «baixa operacional» tem crédito na conta?; (f) a Mlegate usa **cobrança vinculada, descontada, Vendor, partilha da carteira 17 ou compartilhada**, ou duplicata escritural?

**Q250-86 (nova, Banco do Brasil, Pagamentos em Lote):** (a) o **contrato** e a conta de débito: a Mlegate tem contrato de pagamento no BB (e qual código)?; (b) a **lista de erros e de devolução** do portal de apoio (o endereço está no arquivo; o portal não abre sem programa, então peço que você copie a página); (c) horário limite, float e limite diário; (d) a Mlegate quer **um débito por lote ou um por pagamento** no extrato?

**Regras propostas para a versão 54 do 250 (junto com R159 a R167):**

- **R168.** **Chave de tradução do BB 400:** comando mais o código das posições 87 e 88 (mais o canal no comando 93); o campo das posições 280 a 292 é lido **conforme o comando** (dinheiro, prazo limite ou agente negativador).
- **R169.** **Liquidação parcial e cheque (BB):** o comando 07 e as naturezas 02 e 10 deixam o título **aberto com saldo**; fecha com o comando 08 ou o 06 com natureza 03 ou 11; o comando 46 e as naturezas 04, 10 e 11 (**cheque a compensar**) **não baixam**; o 44 estorna.
- **R170.** **Fora do desenho no BB 400 (R46):** tipos de cobrança 2, 4 e 8, partilha da carteira 17, cobrança compartilhada e eventos de duplicata; retorno desses tipos vira `alertar`.
- **R171.** **Emenda à R167:** o mesmo número de motivo tem sentidos diferentes **no mesmo banco entre o 240 e o 400** (09, 33, 60, 63 e 99, por exemplo); o tratamento de reenvio do 09, 63 e 60 vale **só no 240**; no 400 vale o 33 e o 53.
- **R172.** **Pagamentos em Lote do BB:** requisição escolhida pelo cliente (1 a 9.999.999); liberação com `indicadorFloat` e **repetível**; a forma do débito no extrato (uma linha por lote ou por pagamento) vem do `numeroDocumentoDebito` e fica gravada na remessa para a conciliação; o comprovante do Pix **não é lido por programa**.
- **R173.** **Boleto por API no BB:** só código de barras (44); o documento do beneficiário do pedido é conferido com o que o banco devolve (nome e documento); divergência **bloqueia a liberação**.

**Efeito no dicionário, se você aprovar:** nenhuma entidade nova. **Até 4 campos e 1 valor de enumeração** em `Mov_Remessa_Bancaria_Item_Tributo` (tipo `gru`, desconto, outras deduções, outros acréscimos e o código identificador do tributo), a confirmar depois da Q250-86; e a forma do débito (uma linha por lote ou por pagamento) na remessa. O split do retorno (seção 3.4, item 9) **fica fora** até a Plataforma CBS ter data.

# 9. O que isto fecha e o que continua aberto

| Pergunta | Efeito |
|---|---|
| **Q250-27 (i)**, manuais de CNAB, pagamento, TED e folha do BB | **Parcial**: veio o **retorno 400** (convênios de 7 posições) e a **API de pagamento em lote**. Faltam a **remessa** do 400 e o **240** do BB, o pagamento por arquivo e o DDA |
| **Q250-27 (b)**, baixas operacionais 1 e 2 | **Parcial**: o CNAB confirma os nomes (BB e outros bancos) e o 10 (cancelamento); **não diz se o dinheiro já está na conta** |
| **Q250-27 (e)**, nosso número repetido | **Parcial**: no CNAB 400 é a recusa 33; para a API continua aberto |
| **Q250-84** (lista de rejeição do BB) | Respondida em parte (seção 4); falta o manual do 240 |
| **Q250-28** (BB Pay e Fundos) | Sem mudança; o BB Pay subiu para 2.2.9 |

# 10. Limites desta leitura

- Li o texto extraído dos PDFs e dos arquivos JSON; **não vi as páginas** como imagem. As contagens (47 comandos e 86 motivos de recusa, por programa; 26 e 37 do SIGCB, à mão) são minhas.
- A comparação da tabela de recusa com a sua lista foi por programa, com texto normalizado: **nenhum** dos 68 códigos em comum teve sentido parecido. Que a sua lista seja do 240 é **leitura minha**, por serem os motivos do padrão FEBRABAN.
- Não tenho o arquivo antigo do BB Pay 2.2.8 nem as versões menores das outras quatro APIs de arrecadação; **não afirmo** que mudaram ou não.
- O portal de apoio do BB e o endereço da lista de erros que está dentro do arquivo **não foram abertos**.
- Os mapas das seções 5 e 7 são **propostas**; a ação de cada código é leitura minha pelo nome, e o banco confirma.
