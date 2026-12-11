# Leitura dos Códigos de Cobrança do Itaú e do Bradesco (CNAB 240 e 400) — Documento 311

*Mlegate · ERP · Dicionário de dados · 10/12/2026*

*Aprovado em 10/12/2026 («consolidar» de Alberto, D-N863; documento 314, revisão 80; documento 250, versão 54). Onde este documento diz «nada aplicado» ou «a escrever na versão 54», leia-se: as regras e as perguntas propostas aqui entraram no documento 250; o dicionário recebeu só os 7 campos descritos no documento 314 (e só o documento 313 os originou).*

*Alberto mandou seis PDFs («codigo do bradesco e itau»): o do Santander é o mesmo que ele mandou antes (documento 310) e os outros cinco são manuais de cobrança do **Itaú** (CNAB 240 e CNAB 400 de janeiro de 2017 e CNAB 400 com mensagem de março de 2012) e do **Bradesco** (240 de dezembro de 2024, versão 04, e 400 de setembro de 2020, versão 17). Este documento tira os **códigos** (comandos da remessa, ocorrências do retorno, motivos, tarifas, canais de liquidação), compara com o que o documento 250 já guarda e propõe o **mapa de ocorrências** do Itaú e do Bradesco, como o 250 já fez para a Caixa (seção 3.20.4). **Nada foi alterado no dicionário nem no documento 250.** São leituras minhas de manuais oficiais; onde digo «leitura minha», corrija-me. O que a Mlegate contratou (carteira, convênio, serviços) só o banco confirma.*

# 1. Resumo

**Os cinco manuais já estavam na lista do 250 (seções 3.17 e 3.18.2), mas o 250 guardou a estrutura e só uma parte dos códigos.** Hoje ele tem, para o Itaú, as ocorrências 06, 08, 09, 10, 32, 47 e o código da agência cobradora; para o Bradesco CNAB, o ciclo e os canais, **sem o mapa de ocorrências**. A Caixa já tem o mapa proposto (3.20.4). Esta leitura completa os dois bancos que faltavam.

**O que os manuais trazem e o 250 ainda não tinha (por leitura minha; «não encontrei» não é «não há»):**

1. **Itaú, 240:** **17 comandos de remessa**, **73 ocorrências de retorno** e **10 tabelas de motivo** (entrada rejeitada com 48 códigos, alteração rejeitada com 24, instrução rejeitada com 35, baixa rejeitada com 5, alegações do pagador com 31, protesto sustado com 90, mensagens informativas, negativação expressa rejeitada e informacional). **Itaú, 400:** **24 comandos**, **81 ocorrências** e as mesmas tabelas, mais as instruções de cobrança de dois dígitos impressas no boleto. A tabela de **canal de liquidação** do 240 (24 códigos, de `AA` caixa eletrônico a `ST` Seltec) diz se o crédito fica **«disponível» ou «a compensar»**.
2. **Bradesco, 240:** **39 comandos de remessa** (34 marcações «**não tratado pelo banco**» nas tabelas de remessa e de retorno), **58 movimentos de retorno**, motivos de rejeição de `01` a `99` e `A1` a `C1`, `P1` a `P8` (Pix), 20 tarifas e os códigos de liquidação e baixa. **Bradesco, 400 (2020):** 40 ocorrências de retorno, com até cinco motivos por título nas posições 319 a 328.
3. **Dois movimentos que mudam a regra de baixa:** no Bradesco 240 o retorno **`66` = «título baixado por pagamento via Pix»** e, nos dois bancos, os **códigos de cheque** (Itaú 400: 65 aguardando compensação, 69 devolvido, 76 compensado; Bradesco 240: 44 devolvido, 45 compensado, 50 pendente de liquidação). O ERP só baixa por pagamento efetivo (R107), então cheque pendente não baixa e cheque devolvido estorna.

**O que não fecha:** o manual do Itaú de 2017 e o do Bradesco de 2020 **são anteriores ao Pix no boleto** (que começou em novembro de 2020), então **não confirmam nem negam** o movimento 71 do Itaú 400 com Pix, que um pacote de terceiros descreve (Q250-79, documento 308). O Bradesco 240 de dezembro de 2024 tem o Pix (`P1` a `P8`, o movimento `66`).

# 2. O que é cada arquivo

| Arquivo | Banco, produto, data | Já estava no 250? | Serve? |
|---|---|---|---|
| `H7817_...V_2_23_Portugues.pdf` | Santander, CNAB 240 de cobrança, out/2026 | Sim, **idêntico** ao do documento 310 | Já lido |
| `cobranca_cnab240.pdf` | Itaú, cobrança FEBRABAN 240, **janeiro de 2017** | Sim (3.18.2) | **Sim**: é a fonte do Itaú 240 |
| `layout_cobranca_400bytes_cnab_itau.pdf` | Itaú, cobrança CNAB 400, **janeiro de 2017** | Sim (3.18.2) | **Sim**: é a fonte do Itaú 400 |
| `layout_cobranca_400bytes_cnab_itau_mensagem.pdf` | Itaú, cobrança com **mensagem** CNAB 400, **março de 2012** | O 250 cita «com mensagem, janeiro de 2017» e a «outra versão de setembro de 2015» | **Antigo**: tem **menos códigos** (não tem 65, 74 a 93). O 250 já deixa a mensagem fora do desenho (Q250-50); fico com a de 2017 |
| `MPO-Troca-Arquivos-Layout-240P.pdf` | Bradesco, troca de arquivos 240 posições, **versão 04, dezembro de 2024** (padrão FEBRABAN 240 v6.0) | Sim (3.17, «240 versão 04») | **Sim**: é a fonte do Bradesco 240 |
| `562105f6-4008-524-0121-...pdf` | Bradesco, cobrança CNAB 400, **versão 17, revisado em 28/09/2020** (manual 4008.524.0121) | O 250 leu a de **março de 2023** | **Antigo**: **não tem Pix**; vale só para conferir códigos antigos. A de 2023 prevalece |

Uma observação sobre data: o 250 lista o Itaú «com mensagem» como de janeiro de 2017, mas o arquivo recebido hoje traz **março de 2012** em todas as páginas. Pode ser que o 250 tenha lido outro; não afeta o desenho.

# 3. Itaú: os códigos

## 3.1 Remessa

**CNAB 240 (17 comandos):** 01 remessa (entrada), 02 pedido de baixa, 04 e 05 abatimento (conceder e cancelar), 06 alteração do vencimento, 09 protestar, 10 não protestar (inibe o protesto automático), 18 sustar protesto, 31 alteração de outros dados, 38 beneficiário não concorda com a alegação do pagador, 41 exclusão de sacador avalista, 49 alteração de dados extras (multa), **66 entrada em negativação expressa, 67 não negativar, 68 excluir negativação (até 15 dias corridos), 69 cancelar negativação** e 93 descontar títulos encaminhados no dia.

**CNAB 400 (24 comandos):** os mesmos, mais **07 alteração do uso da empresa, 08 alteração do seu número, 11 protesto para fins falimentares, 30 exclusão de sacador avalista, 34 baixa por ter sido pago diretamente ao beneficiário, 35 cancelamento de instrução, 37 alteração do vencimento e sustar protesto, 47 dispensa de juros**; o 41 do 240 não existe no 400 (o 30 faz o papel).

**Regras de comando que o motor precisa (leitura minha):**
- Instruções de protesto, não protesto e negativação **só valem antes de iniciar o processo**; se já começou, é preciso **sustar o protesto** ou **excluir a negativação** e depois comandar a nova instrução (as duas podem ir no mesmo arquivo). A **baixa** sustenta o protesto e cancela a negativação sozinha.
- O **prazo** de protesto e negativação vai nas posições 222 e 223 (240) e 392 e 393 (400), **a partir do vencimento**; com `00`, o processo começa **2 dias corridos** depois.
- Campo de protesto no 240: `0` sem instrução, `1` protestar dias corridos, `2` dias úteis, `3` não protestar, `7` negativar dias corridos, `8` não negativar. **O Itaú aceita dias úteis** (o Bradesco, no 250, só depois de 3 dias úteis do vencimento).
- Campo de baixa: `0` sem instrução, `1` baixar em N dias, `2` baixar após 365 dias; sem instrução vale o padrão de 120 dias (já em R108).
- **Alterar o valor do título** tem de ir **sozinho** no registro, sem outra alteração.
- **Multa** de título já registrado: comando 49 com os segmentos P, Q e R, **informando sempre código, data e valor**; se algum vier a zeros, a multa é **cancelada**.

## 3.2 Retorno (ocorrências)

O 240 tem **73 ocorrências** e o 400 **81** (o 400 acrescenta 07, 59, 64, 65, 69, 71, 72, 73 e 76; o 94 só existe no 240). Por grupo:

| Grupo | Códigos (240 e 400) |
|---|---|
| Entrada | 02 confirmada (pode trazer mensagem, tabela 8), 03 rejeitada (tabela 1), 60 rejeitada de carnê |
| Liquidação | 06 liquidação normal, 08 liquidação em cartório |
| Baixa | 09 baixa simples, 10 baixa por ter sido liquidado, 32 baixa por ter sido protestado, 47 baixa com transferência para desconto |
| Alteração e instrução | 04 e 05 (acatadas), 12 e 13 (abatimento), 14 (vencimento), 15 (baixa rejeitada), 16 (instrução rejeitada), 17 (alteração rejeitada), 18 (cobrança contratual rejeitada ou pendente), 57 (instrução cancelada) |
| Protesto | 19, 20, 21 (confirmações), 23 (enviado a cartório), 24 (instrução sustada, 90 motivos), 25 (**alegação do pagador**, 31 motivos), 63 (título sustado judicialmente) |
| Tarifas e custas | 26 a 30, 33 a 46, 48, 51 a 56, 61, 62 (**valor no segmento T, posições 199 a 213**, no 240) |
| Negativação expressa | 74 (rejeitada), 75, 77, 78 (confirmações), 79 (informacional, **30 códigos de retorno dos Correios**), 80, 82, 83 (tarifas), 91 a 93 (tarifas mensais), 94 (não negativar, só no 240) |
| Cobrança ativa eletrônica | 85 a 90 (tarifas de boleto, e-mail e SMS) |
| **Só no 400** | **07 liquidação parcial (cobrança inteligente, B2B)**, **59 baixa por crédito em conta corrente através do SISPAG**, 64 entrada confirmada com rateio, **65 pagamento com cheque, aguardando compensação, 69 cheque devolvido, 76 cheque compensado**, 71 entrada registrada aguardando avaliação, **72 baixa por crédito via SISPAG sem título correspondente**, 73 entrada na cobrança simples não aceita na contratual |
| Outros | 11 «em ser» (só no retorno mensal) |

**Pontos do retorno que mudam o motor:**
- **Desconto e abatimento na liquidação voltam somados no campo desconto** (400, nota 19; o 240 repete a regra no segmento U); o banco separa os dois mediante **cadastro prévio** (indicador 36.4 das condições personalizadas). Se concedidos na entrada, o campo volta **zerado** apesar de registrado. Igual ao que o Santander faz (documento 310).
- **Código de liquidação (240, nota 29)** diz o **canal do pagamento**: `AA` caixa eletrônico Itaú, `AC` cartório automatizado, `AO` acerto on-line, `BC` bancos correspondentes, `BF` Bankfone, `BL` Bankline, `B0` a `B7` outros bancos (off-line, código de barras, linha digitável, autoatendimento, lotérica, correspondente, telefone, **arquivo eletrônico**), `CC` agência com cheque de outro banco, `CI` correspondente Itaú, **`CK` SISPAG**, `CP` agência por débito em conta, cheque ou dinheiro, `DG`, `LC` cartório com cheque, `EA` terminal de caixa, **`Q0` agendamento liquidado na data**, `RA` realimentação automática e `ST` Seltec. Cada canal diz se o recurso fica **disponível** ou **a compensar**: o `Recurso` decide a **data de crédito** que a conciliação espera (o 250 já guarda canal e forma de liquidação no item do retorno).
- **Nosso número:** a partir de 2017 o reaproveitamento só vale **1 dia corrido depois da baixa** do título anterior (baixa por pagamento ou sem pagamento). O motor não reutiliza nosso número no mesmo dia.
- O campo «uso da empresa» **volta no retorno** em qualquer movimento, com o conteúdo da entrada, e **não é consistido** pelo Itaú. Serve de chave de volta para o ERP.

# 4. Bradesco: os códigos

## 4.1 Remessa (240, versão 04, dezembro de 2024)

**39 comandos:** 01 entrada, 02 pedido de baixa, 03 protesto para fins falimentares, 04 e 05 abatimento, 06 vencimento, 07 concessão de desconto, 09 protestar, **10 sustar protesto e baixar**, 11 sustar protesto e manter em carteira, 12 a 15 (juros de mora e multa: alterar, dispensar), 16 alteração do valor de desconto, 18 alteração do valor de abatimento, 21 alterar número do título dado pelo beneficiário, 22 alterar número de controle do participante, 23 alterar dados do pagador, 24 alterar dados do beneficiário final, 25 a 27 (cadastro de pagador de débito automático), 31 outros dados, 33 e 34 rateio de crédito, 35 cancelamento do agendamento do débito automático, 42 alteração de espécie, **45 negativação sem protesto, 46 baixa de título negativado sem protesto, 47 excluir negativação e manter pendente**.

**O manual marca como «não tratado pelo banco»** (o Bradesco **ignora** ou rejeita): remessa **08** (cancelamento de desconto), **17** (não conceder desconto), **19 e 20** (prazo limite de recebimento), **30** (recusa da alegação do pagador), **40** (alteração de carteira), **41** (cancelar protesto), **43** e **44** (transferência de carteira e alteração de contrato). **Leitura minha:** o driver do Bradesco **não pode oferecer esses comandos**, ao contrário do Santander (que aceita o 41) e do Itaú. É uma regra por banco e versão (R164 proposta).

## 4.2 Retorno (240) e motivos

**58 movimentos.** Os que importam: 02 entrada confirmada, 03 rejeitada, **06 liquidação**, **09 baixa** (com motivo), 12 a 14 (abatimento e vencimento), **17 liquidação após baixa ou de título não registrado**, 19 e 20 (protesto), 23 (remessa a cartório), 24 (retirada de cartório), **25 protestado e baixado**, 26 e 30 (instrução e alteração rejeitadas), 27 e 40 a 43 (confirmações de alteração), 28 (tarifas e custas), 29 (ocorrências do pagador, «não tratar DDA»), 33 a 35 (rateio e débito automático), **44 título pago com cheque devolvido, 45 com cheque compensado, 50 com cheque pendente de liquidação**, 51 a 53 (DDA, marcados «não tratados»), 54 (baixa de título negativado), **66 título baixado por pagamento via Pix** e 73 (negativação).

- **Motivos de rejeição (C047-A):** `01` a `99` (os mesmos do padrão FEBRABAN, mais as marcações «não tratado»), `A1` a `A6`, `B3`, `B7` a `B9` (cadastro de pagador), `C0` e `C1`, e **Pix: `P1` registrado com QR Code, `P2` sem QR Code, `P3` chave inválida, `P4` chave sem cadastro no DICT, `P5` chave incompatível com o CPF ou CNPJ, `P6` TXID em duplicidade, `P7` TXID inválido ou não encontrado, `P8` alteração não permitida com QR Code concluído ou removido**. O **`P9`** do Santander (cancelamento não permitido) **não aparece no Bradesco**.
- **Tarifas (C047-B), 20 códigos**; «quando há mais de uma tarifa para o mesmo título, só devolvemos o valor da primeira». O motor não pode somar as tarifas do título a partir do retorno (leitura minha): precisa da conta de tarifas do extrato.
- **Liquidação e baixa (C047-C):** liquidação `03` guichê em dinheiro, `04` compensação eletrônica, `08` cartório, `18` **pagamento parcial**; baixa `09` comandada pelo banco, `10` pelo cliente por arquivo, `11` pelo cliente on-line, `12` decurso de prazo (cliente), `13` decurso de prazo (banco), `14` protestado, `15` excluído («não tratado»). Os canais `01`, `02`, `05` a `07`, `30` a `37` aparecem marcados «não tratado pelo banco»: o Bradesco **não informa** por qual canal o pagador pagou, só `03`, `04` e `08`.

## 4.3 Bradesco 400 (versão 17, 2020)

**40 ocorrências** de retorno, com **até cinco motivos** nas posições 319 a 328: 02 entrada confirmada, 03 rejeitada, **06 liquidação normal**, 07 e 08 (cadastro de pagador de débito), **09 baixado automaticamente via arquivo** (motivo 10, baixa comandada pelo cliente), **10 baixado pelo banco** (motivos: `00` conforme instruções da agência, `14` protestado, `16` decurso de prazo, `20` transferido para desconto), 11 em ser, 12 a 14 (abatimento e vencimento), **15 liquidação em cartório** e **17 liquidação após baixa** (as duas com motivo `00` crédito disponível ou `15` crédito indisponível), **16 título pago em cheque, vinculado**, 18 acerto de depositária, 19 e 20 (protesto), 21, **22 título com pagamento cancelado**, 23 entrada em cartório, 24 rejeitada por CEP irregular, 25 protesto falimentar, 27 baixa rejeitada, **28 débito de tarifas e custas**, 29 ocorrências do pagador, 30, 31, 32 (instrução rejeitada), 33, **34 retirado de cartório**, 35, 37 a 39, **40 estorno de pagamento**, **55 sustado judicial**, 68 e 69 (rateio), 73 e 74 (negativação).

**Novo para o 250:** o **40 estorno de pagamento** e o **22 título com pagamento cancelado** são os códigos do Bradesco que o motor deve ligar ao `estornar_baixa` (R56); o 250 só trazia o estorno da Caixa. No 400 não há `66` nem Pix (o manual de 2020 é anterior); o de março de 2023, já lido, é o que vale.

# 5. Proposta do mapa de ocorrências (para você aprovar; a carga não foi feita)

Segue o formato da seção 3.20.4 do 250. As ações são as do 250 (`confirmar_registro`, `rejeitar`, `baixar_titulo`, `encerrar_sem_pagamento`, `estornar_baixa`, `lancar_tarifa`, `informativo`, `alertar`).

| Ocorrência | Itaú (240 e 400) | Bradesco 240 | Bradesco 400 | Ação (`Acao_Erp`) | Motivo da baixa |
|---|---|---|---|---|---|
| Entrada confirmada | 02 | 02 | 02 | `confirmar_registro` | |
| Entrada ou instrução rejeitada | 03, 60, 15, 16, 17, 18 | 03, 26, 30 | 03, 24, 27, 30, 32 | `rejeitar` (o motivo vai para `Motivo_Rejeicao`) | |
| Confirmação de alteração | 04, 05, 12, 13, 14, 57 | 12, 13, 14, 27, 33, 34, 40 a 43 | 12, 13, 14, 33 | `confirmar_registro` | |
| **Liquidação** | 06 | 06 (canais 03, 04) | 06 | `baixar_titulo` | `pagamento` |
| Liquidação em cartório | 08 | 06 com canal 08 | 15 | `baixar_titulo` | `pagamento_em_cartorio` |
| **Pagamento por Pix** | (Itaú 400 com Pix: **Q250-79**) | **66** | (2023, já lido) | `baixar_titulo` se não houve 06 antes; `informativo` se houve (**leitura minha, Q250-82 a**) | `pagamento` |
| Baixa pedida pelo ERP | 09 com agência cobradora 7744 | 09 com baixa 10 ou 11 | 09 com motivo 10 | `encerrar_sem_pagamento` | `cancelamento_pelo_beneficiario` |
| Baixa pelo banco | 09 com 7777 | 09 com baixa 09 | 10 com motivo 00 | `encerrar_sem_pagamento` e `alertar` | `baixa_pelo_banco` |
| Decurso de prazo | 09 com 7788 | 09 com baixa 12 ou 13 | 10 com motivo 16 | `encerrar_sem_pagamento` | `decurso_de_prazo` |
| Protestado e baixado | 32 | 25, e 09 com baixa 14 | 10 com motivo 14 | `encerrar_sem_pagamento` | `baixa_por_protesto` |
| Transferência para desconto | 47 | 04, 05 (não tratado) | 10 com motivo 20 | `encerrar_sem_pagamento` | `transferencia_para_desconto` |
| **Pago com cheque, pendente** | 65 (só 400) | 50 | 16 (leitura minha: «vinculado» pode ser outra coisa) | **não baixa**: `informativo` | |
| Cheque compensado | 76 (só 400) | 45 | | `baixar_titulo` (leitura minha) | `pagamento` |
| **Cheque devolvido, estorno ou pagamento cancelado** | 69 (só 400) | 44 | **22 e 40** | `estornar_baixa` | |
| Liquidação após baixa | 10 se já houve 06 ou 08 (R109); senão `alertar` | 17 | 17 | pagamento depois de baixa: R107 (3), tratamento de prioridade alta | `pagamento` |
| **Baixa por crédito via SISPAG** | **59** (só 400); **72** sem título correspondente | | | 59 `baixar_titulo` com alerta (**leitura minha, Q250-83 b**); 72 `alertar` | `pagamento` |
| **Liquidação parcial** | **07** (só 400, cobrança inteligente) | 06 com liquidação 18 | | `alertar` até a Mlegate dizer se usa pagamento parcial (**Q250-83 a**) | |
| Remessa e retirada de cartório, sustação | 19, 20, 21, 23, 24, 63 | 19, 20, 23, 24 | 19, 20, 23, 34, 55 | `informativo` (muda a situação da cobrança) | |
| **Alegação do pagador** | 25 (31 motivos) | 29 | 29 | **`alertar`** (decisão humana; o comando 38 do Itaú responde) | |
| Débito de tarifas e custas | 26 a 30, 33 a 46, 48, 51 a 56, 61, 62, 80, 82, 83, 85 a 93 | 28 (tabela B) | 28 | `lancar_tarifa` | |
| Negativação expressa | 74 (rejeitada), 75, 77, 78 (confirmações), 79 (informacional), 94 | 54, 73 | 73, 74 | 74 `rejeitar`; confirmações `confirmar_registro`; 79 `informativo` | |
| DDA, banco de pagadores, e-mail e SMS | | 51 a 53 e 36, 37 (não tratados) | 76 (motivo) | `informativo` | |
| Qualquer **código sem linha** | | | | `alertar` (R10) | |

# 6. O que isto fecha e o que continua aberto

| Pergunta | Efeito |
|---|---|
| Mapa de ocorrências do Itaú e do Bradesco (R107) | **Proposto** (seção 5), antes só havia o do Itaú em seis códigos. Precisa da sua aprovação; **a carga não foi feita**. |
| Q250-79 (Itaú CNAB 400 com Pix, movimento 71) | **Continua aberta**: o manual oficial de 2017 não tem Pix. No 400, o 71 oficial é «entrada registrada, aguardando avaliação»; o do pacote de terceiros pode ser outro uso do mesmo número (leitura minha). |
| Q250-24 (certificados do Bradesco) | **Não muda** (é de API). |
| Q250-49 (código 10 do Itaú) | **Sem mudança**: os dois manuais só dizem «baixa por ter sido liquidado». A leitura do R109 continua sendo minha. |
| Q250-63 e R150 (layout do Itaú por carteira) | O 400 tem 24 comandos e o 240 tem 17, e o 41 existe só no 240: **o layout da carteira muda os comandos disponíveis**. O motor deve consultar a lista do layout antes de oferecer o comando. |

# 7. Propostas para você decidir (nada foi aplicado)

**Q250-82 (nova, Bradesco, cobrança).** (a) No Bradesco 240, o retorno `66` «baixado por pagamento via Pix» vem **junto** com a liquidação `06` ou **no lugar** dela, e traz o valor pago no segmento U? (b) a Mlegate usa o Bradesco em **CNAB 240** ou **400** para a cobrança (ou os dois, como na Caixa, R154)? (c) a cobrança do Bradesco está com **débito automático** e **DDA** (os manuais os marcam «não tratados»)?

**Q250-83 (nova, Itaú, cobrança).** (a) a Mlegate usa **cobrança inteligente** (liquidação parcial, código 07 do 400)? (b) pode receber boleto de cliente pelo **SISPAG** do próprio Itaú (código 59 do 400 e canal `CK` do 240)? (c) o convênio do Itaú tem **desconto e abatimento separados** no retorno (indicador 36.4) ou somados? (d) usa **negativação expressa** (comandos 66 a 69)?

**Regras para o motor, a escrever no 250 na versão 54 quando você aprovar (junto com as R159 a R163 do documento 310):**
- **R164.** Bradesco 240: **não oferecer** os comandos que o manual marca «não tratado pelo banco» (08, 17, 19, 20, 30, 40, 41, 43 e 44); a lista de comandos é **por banco, layout e versão**.
- **R165.** Itaú e Santander: **desconto e abatimento voltam somados** no retorno da liquidação; o motor lê o total e **não separa** a menos que o convênio tenha o retorno separado.
- **R166.** **Cheque:** cheque pendente (Itaú 65, Bradesco 50 e 16) **não baixa**; cheque compensado (Itaú 76, Bradesco 45) baixa; cheque devolvido ou pagamento cancelado (Itaú 69, Bradesco 44, 22 e 40) **estorna a baixa**.

**Efeito no dicionário:** nenhuma entidade nem campo novo; o mapa de ocorrências, o canal e a forma de liquidação, o motivo da baixa e a agência cobradora **já existem** no 250. A carga das tabelas do Itaú e do Bradesco (seções 3 a 5) entra como **dado de domínio** quando o módulo for implantado e só para os bancos e layouts que a Mlegate usar.

# 8. Limites desta leitura

- Li o texto dos cinco manuais por extração; **não vi figuras**, e as tabelas do Itaú foram lidas por trechos (as 10 tabelas de motivo foram **contadas e amostradas**, não transcritas código a código: entrada rejeitada tem 48 códigos, alteração 24, instrução 35, baixa 5, alegações 31, protesto sustado 90, negativação 7 e 30).
- A contagem de códigos é minha e pode errar por um ou dois onde a página quebrou a tabela.
- Os manuais do Itaú (2012 e 2017) e do Bradesco 400 (2020) são **antigos**: o Bradesco e o Itaú podem ter mudado códigos depois. Só o Bradesco 240 (dezembro de 2024) é recente. O Santander 2.23 (outubro de 2026) é o único dos três bancos com manual deste ano.
- O mapa da seção 5 é **proposta minha**: quem confirma a leitura de cada código é o banco.
