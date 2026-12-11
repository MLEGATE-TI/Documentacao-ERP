# Conferência da Emissão da NFC-e contra o Dicionário — Documento 316

*Mlegate · ERP · Dicionário de dados · 10/12/2026 · versão 1*

*Você escolheu «Conferir a emissão de NFC-e» depois de responder «sim emite NFC-e» (D-N864) e de fechar o preço de gôndola (documento 315). Este documento compara **o que a emissão da NFC-e exige** com **o dicionário na revisão 80**. É **proposta**: **nada foi aplicado**. Tudo que digo sobre o dicionário é **leitura minha**; **«não achei» não quer dizer que não existe**.*

# 1. Resumo

O dicionário **já cobre quase tudo** que a emissão da NFC-e pede. Conferi **36 exigências** das fontes e **só 4 pedem mudança**: **3 campos**, **2 valores de enumeração** e **1 ajuste de texto** (sem campo), todos pequenos e ligados à **contingência off-line** e aos **endereços por UF**. Há ainda **1 conferência da carga** (a data de início do `vItem` e do `vNFTot`) e **1 regra nova** para o preço de gôndola (a GD8, que entra no documento 315, versão 4).

**Pontos que merecem sua atenção:**

1. **A contingência off-line não liga o documento ao período.** O XML da NFC-e em contingência leva a data-hora de entrada (`dhCont`) e a justificativa (`xJust`), e as Boas Práticas dizem que **ninguém pode mudar a data-hora depois**. O dicionário guarda o período (`Mov_Dfe_Contingencia`), mas o documento (`Mov_Documento_Fiscal`) **não aponta** para ele (achei só `Tipo_Emissao`). Proposta: 1 campo (L1).
2. **O endereço do QR Code e o da consulta por chave não têm lugar de cadastro.** As fontes mandam buscar esses endereços **por UF** no Portal da NFC-e; o cadastro de endereços por autoridade (`Cad_Autoridade_Fiscal_Servico`) **não tem tipo de serviço** para eles. Proposta: 2 valores de enumeração (L3), sem campo novo.
3. **O preço de gôndola fecha com o pagamento.** Quando o `vNFTot` é informado, a NT 2025.002 v1.60 compara a **soma dos pagamentos** com o `vNFTot` (e não com o `vNF`). Proposta: regra **GD8** no documento 315 (seção 5).

# 2. O que li

| Fonte | O que usei |
|---|---|
| **MOC 7.0, visão geral** | NFC-e (item 2.2.3), cancelamento por substituição (3.5 e 5.9), eventos |
| **MOC 7.0, Anexo I (leiaute e regras)** | Regras com modelo 65 (B06 a B25b, C, E, I, LA, N, O a T, W16, X, YA, ZX) e a seção 3.3 (URL do QR Code) |
| **MOC 7.0, Anexo IV** | Contingência off-line da NFC-e, lida inteira |
| **Manual de Boas Práticas da NFC-e (BP 2018.001)** | Os itens numerados (1 a 34) e o anexo com as 50 maiores rejeições |
| **Manual do DANFE NFC-e e QR Code v6.1 (proposta)** | Divisões do DANFE, QR Code versões 2 e 3, CSC, consulta pública |
| **NT 2025.002 v1.60 e NT 2026.008 v1.02** | `vItem`, `vNFTot` e as regras de pagamento |

**Limites.** O **Anexo II** do MOC é o DANFE da NF-e (modelo 55) e não trata a NFC-e. O **manual do DANFE NFC-e v6.1 é proposta**, ainda sujeito a mudança. Não li as tabelas **por UF** do Portal da NFC-e (endereços, limites, prazos): cada UF decide, e o dicionário as trata como **parâmetro por UF**. Os documentos **34, 232, 241 e 243** já tinham comparado parte das fontes; aqui só repito o que era preciso para fechar a emissão.

# 3. O quadro da conferência

*Legenda: **Cobre** = o campo ou a entidade existe; **Em parte** = existe, mas falta algo; **Não achei** = não encontrei lugar; **Motor** = é regra de cálculo ou de impressão, não campo.*

## 3.1 Antes da emissão

| # | O que a fonte pede | Onde está no dicionário (revisão 80) | Veredito |
|---|---|---|---|
| 1 | Ambiente de homologação separado, configurável no emissor (BP 2) | `Cad_Dfe_Emitente_Configuracao.Ambiente` (identidade) e `Mov_Documento_Fiscal.Ambiente` | **Cobre** |
| 2 | Emitente cadastrado com CNPJ, razão, fantasia e endereço (BP 3); NFC-e não sai para pessoa física (rejeição 337) | `Cad_Filial`; a rejeição é regra de validação | **Cobre** |
| 3 | Certificado A1 ou A3, com **aviso 1 mês antes** do vencimento (BP 8) | `Cad_Certificado_Digital` (renovação por `ID_Certificado_Substituto`); `Dias_Aviso_Vencimento` segue o mesmo padrão na tesouraria | **Cobre** (não li o campo na entidade do certificado; confirmo na carga) |
| 4 | **CSC e identificador** (idToken), até 2 CSC válidos por CNPJ-base e UF, CSC de produção diferente do de homologação, **não emitir sem CSC** no QR Code v2 | `Identificador_Csc` e `ID_Segredo_Csc` por filial, modelo e ambiente, **com vigência** (a troca de CSC é uma versão nova); o texto já diz que o v3 dispensa o CSC | **Cobre** |
| 5 | **CSRT** do responsável técnico (`infRespTec`) | `Identificador_Csrt`, `ID_Segredo_Csrt`, `ID_Participante_Responsavel_Tecnico` | **Cobre** |
| 6 | Séries e numeração, **sem reutilizar** número de NFC-e já transmitida | `Cad_Serie_Documento_Fiscal`, `Mov_Documento_Fiscal.Numero`; a proibição é regra | **Cobre** (regra: Motor) |
| 7 | Autorização **síncrona** (`indSinc=1`) para lote de 1 NFC-e (BP 31) | `Envio_Sincrono` | **Cobre** |
| 8 | Tempo de espera da resposta, 20 a 50 segundos, até 3 tentativas (BP 28) | `Cad_Autoridade_Fiscal_Servico.Timeout_Segundos`; `Mov_Dfe_Tarefa` (`Tentativas`, `Proxima_Execucao`, `Chave_Idempotencia`) | **Cobre** |
| 9 | Endereço do **QR Code** e da **consulta por chave** de cada UF, produção e homologação, **cadastrados e não fixos no código** (Anexo I, ZX02 e ZX03; DANFE 4.4 e 5.1) | `Cad_Autoridade_Fiscal_Servico` guarda endereços por autoridade, modelo e ambiente, mas o `Tipo_Servico` **não tem** valor para o QR Code nem para a consulta por chave | **Em parte** → **L3** |

## 3.2 O conteúdo da NFC-e

| # | O que a fonte pede | Onde está no dicionário | Veredito |
|---|---|---|---|
| 10 | Venda **sem identificar** o consumidor; CPF, CNPJ ou identificação de estrangeiro (BP 4 e 5; DANFE, divisão VI) | `Mov_Nota_Fiscal_Saida.Documento_Consumidor` (até 20) e `Nome_Consumidor`; `ID_Participante_Cliente` vazio na NFC-e avulsa | **Cobre** (o tipo do documento sai do formato: 11 dígitos, 14 dígitos ou outro; **não achei** campo de tipo) |
| 11 | Total acima de **R$ 10.000** exige identificar o consumidor (rejeições 750 a 752); limite máximo de **R$ 200.000** (780); valores **por UF** | `Cad_Dfe_Parametro_Regra` por modelo, UF e vigência (`Aplicacao` = facultativa por UF) | **Cobre** pelo desenho; **não achei** o código do parâmetro entre os `NFCE-` que li (`NFCE-CFOP-…`, `NFCE-LOTE-…`): entra na carga |
| 12 | Só **9 CFOP** na NFC-e (5.101, 5.102, 5.103, 5.104, 5.115, 5.405, 5.656, 5.667, 5.933), CST e CSOSN permitidos, exceções por UF | `NFCE-CFOP-PERMITIDOS`, `NFCE-CFOP-CST-PERMITIDOS`, `NFCE-CFOP-CSOSN-PERMITIDOS`, `NFCE-CFOP-EXC-UF` (documento 232) | **Cobre** |
| 13 | Grupos **proibidos** na NFC-e: IPI, II, PIS-ST, COFINS-ST, ICMS de outra UF, veículo novo, armamento, RECOPI, transporte sem entrega, NF referenciada, `indFinal=0`, `finNFe` diferente de 1, `idDest` diferente de 1 | Os campos existem na nota; a proibição é validação | **Motor** |
| 14 | **Formas de pagamento obrigatórias**, `tPag`, `vPag`, **troco**, cartão (`tpIntegra`, CNPJ da credenciadora, bandeira, `cAut`) | `Mov_Nota_Fiscal_Saida_Pagamento` (inclui `Valor_Troco`, `Tipo_Integracao_Cartao`, `ID_Participante_Credenciadora`, `Bandeira`, `Numero_Autorizacao`, `ID_Transacao_Cartao`) | **Cobre** |
| 15 | **Encerrante** na venda de combustível (LA11-10, regra opcional por UF) | `Combustivel_Numero_Bico`, `_Bomba`, `_Tanque`, `_Encerrante_Inicial`, `_Encerrante_Final` no item (arquivos 03 e 05) | **Cobre** (a obrigação por UF é parâmetro) |
| 16 | **Entrega a domicílio** (`indPres=4`): identificação, **endereço** e transportador do consumidor obrigatórios (rejeições 786 a 788) | `ID_Indicador_Presenca` cobre o `indPres`; o consumidor cadastrado tem endereço no participante; **não achei** endereço do consumidor **avulso** | **Em parte** → **Q316-5** |
| 17 | `indPres` só 1 ou 4; `tpImp` só 4 ou 5 (rejeições 709 e 717) | `ID_Indicador_Presenca`; `ID_Formato_Impressao` (valores 4 e 5 já no domínio `formato_impressao_dfe`) | **Cobre** |
| 18 | `cNF`, chave de 44 posições, dígito verificador, `idDest`, `indFinal` | `Chave_Acesso` (o `cNF` sai das posições 36 a 43); o resto é cálculo | **Cobre** |
| 19 | **Tributos aproximados** (Lei 12.741) no DANFE | `Valor_Tributos_Aproximados` (documento 243, Q243-1) | **Cobre** |
| 20 | **Preço de gôndola**, `vNFTot`, bloco «tributos meramente informativos» | Documento 315 (proposta; D-N865 a D-N867) | **Em parte** → fecha na seção 5 |

## 3.3 O QR Code e o DANFE

| # | O que a fonte pede | Onde está no dicionário | Veredito |
|---|---|---|---|
| 21 | QR Code **versões 2 e 3**, online e off-line; **v3 sem CSC**, com assinatura dos parâmetros | `Cad_Dfe_Leiaute.Versao_Qrcode` e `Mov_Documento_Fiscal.Url_Qrcode` (a URL calculada e guardada) | **Cobre** |
| 22 | Parâmetros do QR Code off-line (dia da emissão, `vNF`, `digVal`) | Saem de `Data_Hora_Emissao`, do total da nota e do `DigestValue` do XML assinado (`ID_Documento_Xml_Assinado`) | **Cobre** (derivado) |
| 23 | `qrCode` e `urlChave` no XML (grupo ZX) | `Url_Qrcode` cobre o `qrCode`; a `urlChave` **não achei** guardada: sai do endereço por UF da linha 9 | **Em parte** → **L3** |
| 24 | **Impressão do DANFE NFC-e**: divisões I a IX, «CONSUMIDOR NÃO IDENTIFICADO», data-hora convertida ao horário local, chave em 11 blocos de 4, QR de no mínimo 25 mm, texto de homologação, **protocolo suprimido em contingência** | Derivam de `Tipo_Emissao`, `Ambiente`, `Protocolo_Autorizacao` e do XML; `ID_Documento_Impresso` guarda a impressão | **Motor** |
| 25 | Impressão **completa ou resumida**, sempre com QR Code (BP 11); envio ao consumidor por **e-mail ou SMS** (BP 13; DANFE 4.7) | `ID_Documento_Impresso`; o aviso ao consumidor cabe na notificação do sistema; **não achei** e-mail ou telefone do consumidor **avulso** na nota | **Em parte** → **Q316-5** |
| 26 | **XML autorizado e assinado** guardados; exportação ao contador (BP 25); consulta e nova impressão (BP 21) | `ID_Documento_Xml_Assinado`, `ID_Documento_Xml_Autorizado` (GED), `Hash_Xml` | **Cobre** |

## 3.4 Autorização, rejeição, cancelamento e inutilização

| # | O que a fonte pede | Onde está no dicionário | Veredito |
|---|---|---|---|
| 27 | **Histórico e status** de cada NFC-e; rejeitada guarda o motivo até novo status (BP 10); `cStat 120` (autorizado com alerta) | `Mov_Documento_Fiscal.Status`, `Mov_Dfe_Transmissao_Documento` (código e motivo), `Autorizado_Com_Alerta` | **Cobre** |
| 28 | **Não reenviar em laço** a mesma NFC-e rejeitada, sob pena de bloqueio (BP 27) | `Mov_Dfe_Tarefa` (`Chave_Idempotencia`, `Status` = falha); a regra «rejeição não tenta de novo sozinha» é do motor | **Cobre** (regra: Motor) |
| 29 | **Prazos**: emissão com atraso de até 5 minutos (704); contingência transmitida no 1º dia útil seguinte; fora de 24 horas volta `cStat 150`; dhCont até 30 dias antes (569) | `Cad_Dfe_Parametro_Regra` e `Cad_Dfe_Codigo_Retorno` (150 e 569) | **Cobre** (por UF, com vigência) |
| 30 | **Cancelamento** da NFC-e com prazo (fora do prazo rejeita com 501) | `Mov_Dfe_Evento` (110111); prazo em `Cad_Dfe_Parametro_Regra` | **Cobre** |
| 31 | **Cancelamento por substituição** (evento 110112): chave da NFC-e substituta (`chNFeRef`), até **168 horas**, a cancelada tem de ser de emissão normal (rejeição 920) | `110112` já está em `tipo_evento_dfe`; `Mov_Dfe_Evento.Chave_Documento_Referenciado`; `Status` = substituido; `ID_Documento_Fiscal_Substituido` (o **texto** só cita a NFS-e) | **Cobre** (ajuste de texto → **L4**) |
| 32 | **Inutilização** de numeração; **NFC-e em contingência não pode ser inutilizada** (BP 18, Anexo IV) | `Mov_Dfe_Inutilizacao`; a proibição é regra | **Cobre** (regra: Motor) |

## 3.5 Contingência off-line (`tpEmis=9`)

| # | O que a fonte pede | Onde está no dicionário | Veredito |
|---|---|---|---|
| 33 | Emitir em contingência **só quando houver impossibilidade real**; entrar depois de timeout confirmado (BP 15, 29) | `Mov_Dfe_Status_Servico` (alimenta a decisão), `Mov_Dfe_Contingencia` (filial, modelo, `Tipo_Emissao`, `Motivo`, início, fim, `Justificativa`), `Tipo_Emissao` = offline | **Cobre** |
| 34 | **`dhCont` e `xJust` em cada NFC-e** em contingência; a data-hora de entrada **não pode ser alterada** depois (BP 33; Anexo I B28 e B29; rejeições 556 a 558 e 569) | O período está em `Mov_Dfe_Contingencia`; o **documento não aponta** para ele | **Não achei** → **L1** |
| 35 | **Fila «NFC-e pendente de retorno»**; ao voltar, consultar a situação: se **autorizada**, **cancelar**; se **inexistente**, **inutilizar**; depois transmitir as de contingência (BP 29 e 30; Anexo IV) | Documento `em_transmissao` + tarefa `consultar_retorno` (`Mov_Dfe_Tarefa`); `Mov_Dfe_Evento` (cancelamento); `Mov_Dfe_Inutilizacao`; `Status` | **Cobre** (leitura minha: o «pendente de retorno» é o documento em transmissão sem resposta; a sequência é regra do motor) |
| 36 | **Segunda via** do DANFE («Via do Estabelecimento») até a autorização **ou** guarda eletrônica do XML por **termo no livro modelo 6** (a UF pode dispensar) | A guarda do XML está em `Mov_Documento_Fiscal`; **não achei** registro da **opção** da filial | **Não achei** → **L2** |

**Contagem do quadro:** 36 linhas; **cobrem** 27 (nelas, as linhas 6, 28 e 32 deixam a regra para o motor, a 11 entra na carga e a 31 só pede ajuste de texto); **motor** 2 (13 e 24); **em parte** 5 (9, 16, 20, 23 e 25); **não achei** 2 (34 e 36). As mudanças L1 a L4 saem das linhas 9, 23, 31, 34 e 36; as linhas 16 e 25 dependem da Q316-5, e a 20 fecha na seção 5.

# 4. As mudanças propostas

*Nenhuma entidade nova. **3 campos**, **2 valores de enumeração** e **1 ajuste de texto**. Nada é aplicado antes do seu «consolidar».*

| Id | Onde | O que entra | Por quê |
|---|---|---|---|
| **L1** | `Mov_Documento_Fiscal` | `ID_Dfe_Contingencia` (referência a `Mov_Dfe_Contingencia`, opcional) | Liga a NFC-e (e a NF-e com `tpEmis` 2, 4, 5 ou 9) ao **período** em que foi emitida. O `dhCont` e o `xJust` saem do período, **iguais para todos os documentos dele**, e **ninguém os altera depois**. Sem o vínculo, só dá para adivinhar o período pela data |
| **L2** | `Cad_Dfe_Emitente_Configuracao` | `Guarda_Eletronica_Contingencia` (booleano, opcional) e `ID_Documento_Termo_Guarda` (referência a `Cad_Documento`, opcional) | Registra, por filial e **com vigência**, que ela **optou pela guarda eletrônica** do XML em vez da segunda via impressa, e o termo (livro modelo 6 ou declaração da UF). É prova para a fiscalização |
| **L3** | `Cad_Autoridade_Fiscal_Servico.Tipo_Servico` | Dois valores novos: `qrcode_nfce` e `consulta_chave_nfce` | Os endereços do QR Code e da consulta por chave de cada UF ficam **cadastrados, com vigência**, e não no código. Reaproveita `Url`, `Ambiente` e `ID_Autoridade` |
| **L4** | `Mov_Documento_Fiscal.ID_Documento_Fiscal_Substituido` | Só o **texto**: vale também para a **NFC-e emitida em contingência** que substitui a NFC-e normal cancelada por substituição (110112) | Hoje o texto cita só a NFS-e. **Sem campo novo**; o `Status` `substituido` já existe |

**Regras do motor** (não são campo; leitura minha, a confirmar quando o motor da NFC-e for desenhado):

| Id | Regra | Fonte |
|---|---|---|
| **NC1** | A NFC-e em contingência entra com **número novo, em sequência**; a chave e o `cNF` **não mudam** na transmissão posterior | Anexo IV |
| **NC2** | A NFC-e que ficou **sem resposta** vai para a fila de pendentes; na volta, consultar: autorizada → cancelar (por substituição, se houver a de contingência, em até 168 horas); inexistente → inutilizar | BP 29 e 30; MOC 3.5 |
| **NC3** | **Não inutilizar** número de NFC-e emitida em contingência | BP 18 |
| **NC4** | A data-hora de emissão e a de entrada em contingência **não mudam** no reenvio | BP 33 |
| **NC5** | O DANFE em contingência traz «EMITIDA EM CONTINGÊNCIA Pendente de autorização» em **dois lugares**, **sem protocolo** e, na via do estabelecimento, o texto «Via do Estabelecimento» | DANFE v6.1, 3.1.8 |
| **NC6** | Em homologação o DANFE traz «EMITIDA EM AMBIENTE DE HOMOLOGAÇÃO – SEM VALOR FISCAL» | DANFE v6.1, 3.1.8 |
| **NC7** | O ERP **não tem caminho de venda no varejo sem documento fiscal** | BP 19 |
| **NC8** | Validar **localmente** as regras básicas antes de enviar (item contra quantidade × valor unitário, imposto contra base × alíquota) | BP 22 |
| **NC9** | O envio ao consumidor por e-mail ou SMS depende do consentimento dele; sem envio, a chave de acesso basta | BP 13 |

# 5. Fechamento com o documento 315 (preço de gôndola)

Duas leituras novas, ambas **da NT 2025.002 v1.60 (27/11/2026)** e da **NT 2026.008 v1.02**:

1. **O pagamento é comparado com o `vNFTot`.** Quando o `vNFTot` é informado, a regra YA03-10 (rejeição 865) exige que a **soma dos `vPag`** não seja **menor** que o `vNFTot`; a YA03-20 (866) exige **troco** se a soma for **maior**; a YA09-10 (869) confere o **troco**. Para o modelo 55 a regra YA03-10 é «implementação futura»; **para o 65 o texto não diz «futura»** (leitura minha: vale quando o `vNFTot` é informado). **Proposta GD8** (entra no documento 315, versão 4): na NFC-e e na NF-e, se `Valor_Total_Final_Nf` está preenchido, **a soma dos pagamentos e o troco se conferem com ele**, e não com o `vNF`; **aviso** até a vigência da obrigação, **bloqueio** depois (parâmetro com vigência, como a GD4).
2. **O `vItem` e o `vNFTot` já existem no XML.** O `vItem` (VB01) é o valor total do item **com todos os tributos**, e o `vNFTot` (W60) é a **soma dos `vItem`**. O documento 232 decidiu que **não viram campo** (são derivados), e a sua resposta «sim guarda do vNFTot» (D-N867) fez o `vNFTot` voltar como `Valor_Total_Final_Nf`. **O `vItem` continua derivado**: ele **não é** o preço de gôndola (`Valor_Total_Gondola` é antes dos descontos e acréscimos do item; o `vItem` é depois). Isto **não muda** o desenho do documento 315, mas o **limite** da seção 7 daquele documento («não li o MOC com os campos de valor final») **fica respondido**: o campo oficial **existe** (`vItem`, `vNFTot`), e o DANFE continua a seguir o preço de gôndola até a NT mudar.

**Para a carga (leitura minha, a conferir).** A carga da revisão 49 deu **01/01/2027** como início das regras VB01-05, VB01-10, W60-05 e W60-10. A v1.60 mostra **29/03/2027 (homologação)** e **26/04/2027 (produção)** para a **W60-05, a W60-10 e a VB01-05**, e as outras (VB01-10 e VB01-20) continuam «implementação futura», sem data. A divergência é de **carga**, sem campo (Q316-4).

# 6. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| **Q316-1** | Ligar o documento ao período de contingência (**L1**: `ID_Dfe_Contingencia` em `Mov_Documento_Fiscal`)? | **Sim.** Sem o vínculo, o `dhCont` pode divergir entre notas do mesmo período |
| **Q316-2** | Registrar a **opção de guarda eletrônica** da filial (**L2**, 2 campos opcionais)? | **Sim.** É barato e é prova. O contador confirma o termo na UF (vai ao documento 188 quando o desenho for aprovado) |
| **Q316-3** | Cadastrar os endereços do **QR Code** e da **consulta por chave** por UF (**L3**, 2 valores em `Tipo_Servico`) e ajustar o texto do **L4**? | **Sim.** Evita endereço fixo no código |
| **Q316-4** | Corrigir na carga a **data de início** da W60-05, W60-10 e VB01-05 para **29/03/2027 (homologação) e 26/04/2027 (produção)**? | **Sim, na carga**, depois de eu reler a NT no momento de carregar |
| **Q316-5** | A Mlegate vai emitir NFC-e **com entrega a domicílio** (`indPres=4`) ou **enviar o DANFE por e-mail** a consumidor **sem cadastro**? Se sim, faltam **endereço** e **e-mail** do consumidor avulso na nota (2 campos opcionais em `Mov_Nota_Fiscal_Saida`) | **Só se houver o caso.** Sem resposta, **não proponho campo** |

**Para o contador (documento 188):** nenhuma pergunta nova **agora**. A do termo da guarda eletrônica (Q316-2) e a fórmula do preço de gôndola (Q315-4) entram **quando o desenho for aprovado**.

# 7. Efeito se você aprovar

**Dicionário:** nenhuma entidade nova; **3 campos** (`Mov_Documento_Fiscal.ID_Dfe_Contingencia`, `Cad_Dfe_Emitente_Configuracao.Guarda_Eletronica_Contingencia` e `ID_Documento_Termo_Guarda`), **2 valores** em `Tipo_Servico` e **1 texto**. Somados ao documento 315 (até 4 campos e 1 parâmetro), a **revisão 81** teria **até 7 campos**, **2 valores de enumeração** e **1 parâmetro**. **Documento 38:** nada entra agora (as perguntas são de proposta ainda não aprovada). **Documento 188:** a Q316-2, quando houver desenho aprovado.

# 8. Limites

- As **tabelas por UF** do Portal da NFC-e (endereços, limites, prazos, contingência aceita) **não foram lidas**: o dicionário as trata como parâmetro por UF.
- O **manual do DANFE NFC-e v6.1 é proposta**.
- A conferência cobre **o que as fontes pedem**; **não valida** o desenho do **motor** da NFC-e (documento 246, motor nº 35), que fica para a rodada própria.
- O campo `Cad_Certificado_Digital` (linha 3) eu **não li campo a campo**; confirmo na carga.
- **«Não achei» não quer dizer que não existe**: se você souber de um campo que eu não vi, a linha muda.
