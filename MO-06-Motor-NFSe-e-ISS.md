# MO-06 Motor de NFS-e e ISS (NFS-e Nacional, NFS-e Via, NFS-e e NFTS de São Paulo, guia de ISS e ISS fixo): destino MO-06

*Mlegate · ERP · 07/12/2026 · versão 2*

*Versão 2 (07/12/2026): você mandou a notícia do **Release 2 das evoluções da NT 009** (portal da NFS-e). Li essa notícia, a do Release 1 e a página de documentação técnica de produção restrita, e registrei na **seção 2.9** o que mudou (a NT agora é a **v1.01**, o **cronograma** dos quatro releases saiu, o campo `vAjusteBCIBSCBSComExt` aparece criado, as operações condominiais e o Simples têm data). **Não li a NT 009 v1.01, o Anexo I v1.01 nem os esquemas de 24/11/2026** (seção 5, limite 10). **Os sete documentos continuam inteiros e sem alteração.***

*Este destino cabe em **um volume só** (cerca de 222 KB, abaixo do limite de 300 KB da Q289-9). Os **sete documentos** são os que o plano (documento 289, versão 10) deu ao MO-06: **35, 41, 55, 227, 228, 230 e 245**. Entram **inteiros e sem alteração** (os títulos descem um nível; a linha de autoria com a data de cada um vem antes do texto). **Os documentos 35 e 41 eu os li na cópia do repositório** (`Documentacao-ERP\documentos`; não estão na pasta `Documentacao-ERP-completa\documentos`), com final de linha do Windows, que normalizei para o do Linux (só o final de linha mudou). **O 55** veio de `Documentacao-ERP-completa\arquivo-project` e **o 227, o 228, o 230 e o 245** de `Documentacao-ERP-completa\documentos`. **Nenhum precisou de conversão do Word.** O maior é o **41** (NFS-e Nacional com a NT 009), com cerca de 68 KB.*

# 1. O que o motor faz

É o **motor que emite, recebe e acompanha a nota fiscal de serviço e o ISS**: a **NFS-e Nacional** (DPS enviada ao ADN, com o leiaute da NT 009 e do Anexo VI v1.04.01 e o IBS e a CBS na nota), a **NFS-e Via** (nota de pedágio, só o lado do adquirente), o **sistema paulistano** (RPS, NFS-e, **NFTS** e **guia de ISS**), o **aceite do tomador** e o **ISS fixo da sociedade uniprofissional (SUP)**. Dos sete documentos: **(1)** o **desenho do canal da Prefeitura de São Paulo** (35: Web Service v3.3.9, NFTS v3.1, manuais do prestador PJ v6.2 e PF v5.1); **(2)** o **desenho da NFS-e Nacional com a NT 009** (41), com a revisão 2 do pacote de schemas de 27/07/2026; **(3)** a **tabela do ISS fixo da SUP 2026** e a **API de Débitos CBS** (55); **(4)** a **conferência do pacote da NFS-e Nacional**, da **NFS-e Via** e do **ADN v1.1** (227); **(5)** as **duas consultas ao Comitê Gestor da NFS-e Nacional** (228 e o texto final, 245); e **(6)** a **comparação das regras de validação da NT 2020.005** da NF-e (230). O que **não** é deste destino: a **emissão e a transmissão dos DF-e** em geral, que o framework do **MO-05** atende (as entidades `Cad_Dfe_*` e `Mov_Dfe_*` ficam lá); o **IBS e a CBS** como tributo (MO-08); as **declarações municipais** (DES-IF e DeSTDA, MO-12) e o **Simples Nacional** (MO-12).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 21 (apuração de ISS e NFS-e): **parcial, 80%** (desenho 85, regras 80, código 70), segundo o documento 246. A parte de **emissão e transmissão** da NFS-e é do nº 17, que mora no MO-05. Os percentuais **não foram recalculados** por esta reunião |
| **No dicionário** | **Aplicado**, salvo o que a seção 3.3 lista (condomínios, o cadastro de prestadores de fora do município e o que depende do Comitê Gestor) |
| **Entidades ligadas ao motor** | **31**, com **481 campos** e **108 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Perguntas em aberto para você** | **O envio da consulta ao Comitê Gestor** (Q228-1, texto final no 245: o canal, o CNPJ e o contato são seus) e **o envio de materiais** (a NT 009 v1.01, o Anexo I v1.01, o Anexo VI e os esquemas de 24/11/2026, seção 2.9; o Manual da NFS-e Via v1.02 e o Anexo IV; o leiaute 2 paulistano; a lista de códigos municipais com alíquotas; o texto das Resoluções CGSN 189 e 191). Todas as demais perguntas dos sete documentos foram respondidas e aplicadas (seção 4) |
| **Perguntas à equipe ou ao Comitê Gestor** | **Q-3, Q-5 e Q-12** (as três do documento 228), a **Q228-2** (erro E2243 do ADN) e as pendências **Q-1 a Q-15 e N-1 a N-11** do documento 41, **sem bloqueio**: o ERP segue o Anexo VI v1.04.01 (D-N65) |
| **Perguntas para o contador** | Só no documento 188: **C22** (o valor da faixa do ISS fixo multiplica o número de profissionais?), **C362** (crédito de IBS e CBS do pedágio na NFS-e Via) e **C363** (NF-e denegada com a rejeição 307). Ligadas ao assunto e de outros documentos: **C18** (SUP: TFE, TRSS e retenção e crédito de ISS em outros municípios) |
| **Decisões** | Documento 14: **D-N2** (os demais contribuintes ficam no sistema paulistano), **D-N25 a D-N32** (documento 35; respostas de 05/10/2026), **D-N58 a D-N65** (documento 41; «como recomendado» em 06/10/2026), **D-N92 e D-N95** (datas e Simples como parâmetro com vigência), **D-N130 e D-N131** (SUP e API de Débitos CBS; 12/10/2026), **D-N594 a D-N597** (documento 227), **D-N598 e D-N599** (documento 230) e **D-N628** (consulta ao Comitê Gestor; 18/11/2026) |
| **O que não está pronto** | O **XSD do leiaute 1.04** da NT 009 (os documentos só tinham o 1.01; o portal publicou **esquemas de produção restrita de 24/11/2026**, que **não li**); o **cronograma** saiu em 07/12/2026 (seção 2.9) e **pode mudar**; as **71 regras vivas sem código de erro**; o **leiaute 2 (IBS e CBS) do sistema paulistano em produção**; a **recepção da NFS-e Via por sistema** (falta o Manual v1.02 e o Anexo IV); **teste com XML e com o Web Service reais** (246); as **cargas** de códigos municipais com alíquotas e da lista de serviços |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo e das respostas registradas no documento 14. **Vale o texto das origens** (abaixo) e, onde houve resposta sua depois, o documento 14.*

## 2.1 Dois canais, uma decisão de roteamento

O ERP fala com **dois canais de NFS-e**: o **Emissor Nacional** (DPS, ADN e Sefin Nacional, autoridades separadas, D-N17) e o **sistema paulistano** (Web Service SOAP próprio, RPS e NFTS). A **D-N2** deixou os «demais contribuintes» no sistema paulistano; a página da Secretaria Municipal da Fazenda de 13/08/2026 diz que o Emissor Nacional é obrigatório para **profissionais liberais e autônomos desde 03/08/2026** e para **empresas do Simples Nacional desde 01/11/2026** (data adiada de 01/09/2026 pela Resolução CGSN nº 191). A sua nota de 05/10/2026 (D-N25) fixou que **o ERP aceita os dois canais e que o roteamento fica em parâmetro** (perfil e data em `Cad_Autoridade_Fiscal_Atendimento`, com o cadastro nacional prevalecendo se divergir); **falta a fonte que confirme qual canal vale para o Simples** a partir de 01/11/2026. Como a Mlegate é tomadora com CNPJ, ela **já recebe NFS-e Nacional de MEI** hoje (o MEI está vedado no sistema paulistano desde 01/09/2023), o que antecipa a recepção pelo ADN. **Ordem de implementação** (D-N31): recepção e manifestação (NFS-e recebida, NFTS, DistDFe) antes da emissão.

## 2.2 O canal paulistano e a NFTS (documento 35)

**121 grupos de campos** do leiaute v3.3.9 (versão 1, com ISS; versão 2, com IBS e CBS): **39 cobertos**, **39** pelas entidades do documento 33, **8 derivados**, **6 só no XML**, **22 lacunas** e **7 a confirmar**. Dois serviços SOAP (`LoteNFe`, síncrono, e `LoteNFeAsync`, assíncrono com protocolo GUID de 32 caracteres), **TLS 1.2 com autenticação mútua**, mensagem de até 500 KB e assinatura por RPS. **Diferenças em relação ao framework:** não há NSU (consulta por período e página, então `Mov_Dfe_Distribuicao` ganha o modo «período e página»); o lote tem **opção atômica** (`Transacao_Atomica` em `Mov_Dfe_Transmissao`); o retorno traz **alertas** além de erros (`Cad_Dfe_Codigo_Retorno` ganha a natureza «alerta»; os 253 códigos de erro e 22 de alerta do manual dão a carga inicial); as **duas versões do leiaute** ficam em duas linhas de `Cad_Dfe_Leiaute`. **RPS:** numeração sequencial, série de até 5 caracteres, conversão em NFS-e até o 10º dia; **um RPS por código de serviço** (D-N30); a regra de substituição paulistana **difere da nacional** (documento 34, P-8). **NFTS** (nota do tomador ou do intermediário): **entra no escopo e o ERP emite** (D-N26), porque a Compras precisa dela quando o prestador não emite nota e o serviço é tributado em São Paulo; `Mov_Nfts` é 1:1 com o documento fiscal, e o ISS retido entra na guia mensal. **Aceite** da NFS-e recebida com ISS retido (`Mov_Nfse_Aceite`): o ERP dá o aceite eletrônico (D-N22), com prazo e aceite tácito, e nota com ISS retido não aceita **bloqueia o título** no Contas a Pagar. **Guia de ISS** (`Mov_Iss_Guia` e `Mov_Iss_Guia_Item`): entidades próprias, com a guia emitida no portal no início (D-N27); vence no dia 10 do mês seguinte e só a natureza normal com incidência em São Paulo entra nela. **Prazo de cancelamento da NFTS:** parâmetro com vigência, sem valor fixo (Q-4, 05/10/2026). **Código de serviço municipal** (`Cad_Servico_Municipal`, com vigência): o manual **não traz a lista com alíquotas**. **Créditos de IPTU** (Nota do Milhão): antecipados (D-N29), `Mov_Nfse_Credito_Tomador`. O **layout 2 (IBS e CBS) ainda é restrito** (só serviços de 2026 em diante, sem Simples até 31/12/2026, e na NFTS só na tributação W); o manual dizia que só o serviço de teste estava disponível (atualização de 13/11/2025).

## 2.3 A NFS-e Nacional com a NT 009 e o leiaute 1.04.01 (documento 41)

A NT SE/CGNFS-e nº 009 (04/06/2026) reorganiza a DPS e a NFS-e em oito pontos: **CNPJ alfanumérico**, **notas de ajuste** de IBS e CBS, **fusão** dos grupos de dedução e de reembolso num só (`vAjusteBC`), evoluções para o **Simples Nacional**, a volta do `indFinal`, a reestruturação do **imóvel** (locação, unidades e ajustes), os **bens móveis** e a **vinculação do pagamento**. Das **450 linhas** do Anexo VI v1.04.01: **139 cobertas**, **142** por propostas do documento 34, **19 derivadas**, **16 só no XML**, **96 agrupadores**, **3 a confirmar** e **35 lacunas novas** (locação, bens móveis, condomínios, Simples, comércio exterior e NFS-e de ajuste). A tabela de **indicador de operação** (`cIndOp`) vai de 26 para **40 códigos**; as regras de negócio de **428 para 478 códigos E**, com **71 regras vivas sem código** (EXXX). **Decisões** (todas «como recomendado», 06/10/2026): **D-N58** `Cad_Indicador_Operacao` como catálogo com vigência (40 códigos); **D-N59** uma entidade de documentos do ajuste (`Mov_Nfse_Ajuste_Bc_Documento`) e um catálogo de tipos (`Cad_Nfse_Tipo_Ajuste_Bc`); **D-N60** desenhar agora a locação, os bens móveis e o comércio exterior e **ativar a emissão só com o cronograma**; **D-N61** condomínios (subitem 99.05) **não criar agora**; **D-N62** indicadores oficiais de CST e de classificação tributária em `Cad_Cst` e `Cad_Cclasstrib`; **D-N63** NFS-e de ajuste sem entidade nova e sem tela até as regras saírem sem tachado; **D-N64** datas (E0855, 01/10/2026; E0163, 01/11/2026) e o Simples como parâmetro com vigência; **D-N65** desenhar sobre o Anexo VI **apesar das divergências entre NT e Anexo** (vale o Anexo), com o código de erro carregado **por versão do leiaute**. **Revisão 2 (11/10/2026):** o pacote de schemas de 27/07/2026 **é o leiaute 1.01** com CNPJ alfanumérico, **não o 1.04**: nenhuma das 15 dúvidas (Q-1 a Q-15) se resolve por ele, e nenhuma das 9 entidades cai; **para validar XML vale o XSD 1.01**, e o Anexo VI continua sendo a base do desenho. Faltam no XSD, entre outros, `finNFSe` fora de `IBSCBS`, `vAjusteBC`, `gIBSCBSAjuste`, `gLocacao`, `regApIBSCBSSN` e `gTribSN`; sobram nele **10 campos legados** sem lugar no desenho 1.04.

## 2.4 O ISS fixo da SUP e a API de Débitos CBS (documento 55)

A **tabela da SUP 2026** (24 códigos, 156 linhas; a conta do PDF confere: ISS trimestral = base mensal × alíquota × 3) mostrou que a faixa é de **quantidade de profissionais habilitados**, **não de receita**, como o documento 46 supôs. **D-N130** (aprovada em 12/10/2026): `Cad_Iss_Fixo_Tabela` ganha a faixa de profissionais (inicial e final), a base mensal por profissional, a alíquota e os indicadores de valor único e de uso restrito (códigos 03380 e 04112); carga de **142 linhas vigentes de 01/01/2026 a 31/12/2026**, **provisórias**, índice IPCA e a Lei 13.701/2003 como ato legal; os dois códigos encerrados (01546 e 01627) entram só com fim de vigência em 31/12/2025. **D-N131:** a **API de Débitos CBS** (leiaute v1.1) confirma o espelho da CBS quase por inteiro; o domínio `origem_debito_cbs` vai a **13 valores**, o espelho ganha quatro campos e nasce **`Mov_Cbs_Solicitacao`** (o tíquete, com o limite de 4 aberturas por dia). **Observação minha:** o espelho e o tíquete da CBS são, por assunto, do **MO-08**, onde as entidades foram contadas; o documento 55 ficou aqui porque o plano 289 o pôs aqui.

## 2.5 NFS-e Via, ADN v1.1 e a NT 2020.005 (documento 227)

O documento 227 conferiu o **pacote da NFS-e Nacional** (oito manuais, anexos A a V e dois pacotes de schemas), os **schemas da NFS-e Via** e a **NT 2020.005** da NF-e. **NFS-e Via** (nota de passagem em via com pedágio; 21 campos próprios e quatro eventos): **só o lado do adquirente** (Q227-1 e Q227-3, D-N595): `Mov_Nfse_Via_Passagem`, três domínios novos, os quatro eventos (101101, 105102, 203202 e 203204) e **11 motivos** de rejeição (a NT 010, lida depois, lista nove: 1 a 8 e 99); emitir NFS-e Via fica fora. A **NT 010** (v1.00, 11/09/2026) e o Manual da NFS-e Via v1.0 foram lidos depois (D-N596): o usuário recebe um **Recibo de Passagem Veicular** (RPV), que **não é documento fiscal**; a proposta de gravar «recibo de passagem veicular» em `Origem_Dados_Entrada` **ficou em espera** (Q229-2, D-N600) até chegarem o Manual v1.02 e o Anexo IV. **ADN v1.1** (03/11/2026): a consulta ganha o modo **«mediante procuração»** (`TipoConsulta`: inscrição do certificado, CNPJ base ou procuração) e os erros **E2243 a E2247**; `Mov_Dfe_Distribuicao` ganha `Documento_Consulta`, `Tipo_Consulta` e `ID_Procuracao` (Q227-2). **NT 2020.005 e C258:** a NT 2020.005 (campos que a NF-e 4.00 já tem: `cBarra`, ICMS-ST desonerado, FCP diferido e efetivo, `indSomaPISST` e `indSomaCOFINSST`; Q227-4) e a potência do veículo em kW (C258, NT 2013/005) são **assunto de NF-e**, não de NFS-e. **Situação:** aplicado na **revisão 47** (documento 229, D-N597).

## 2.6 As consultas ao Comitê Gestor (documentos 228 e 245)

Os dois documentos trazem o **texto pronto para enviar** ao Comitê Gestor da NFS-e Nacional (**o envio é seu**, Q228-1, aprovada em 18/11/2026). São **quatro dúvidas:** **(1)** o **sinal e o alcance de `vAjusteBCIBSCBSComExt`** (o Anexo VI soma o campo à `vBC`; a NT 009, seção 2.3, não o cita); **(2)** o **caminho do grupo `gIBSCBSAjuste`** (`IBSCBS/valores/trib/` na NT e na matriz, contra `.../gIBSCBS/` na aba LEIAUTE); **(3)** quando vale `regApIBSCBSSN` = 2 (CBS pelo Simples e IBS pelo regime regular; a hipótese do excesso do sublimite estadual é **minha**); **(4)** o erro **E2243 do ADN v1.1** («mesmo CNPJ base») contra a consulta por procuração de outra raiz (E2245). **Sem resposta, o ERP segue o Anexo VI v1.04.01** (soma o campo com sinal positivo e usa o caminho com `gIBSCBS`) **e guarda o código de erro como o manual o publica.** O 245 **substitui** o 228 (inclui a quarta dúvida); o 228 fica como histórico. Os dois **não foram aplicados ao dicionário** (nada muda com eles).

## 2.7 As regras de validação da NT 2020.005 (documento 230)

Comparou as **16 regras** da NT 2020.005 v1.20 (junho de 2021) com o dicionário na revisão 47: **8 regras** viram **27 linhas** de `Cad_Dfe_Parametro_Regra` (NA15-10, NA17-10, W16-10, N12-70, N12-80, 3B08-100, I05c-10 e GAP03a-3), **provisórias** até conferir com o MOC atual; as 16 regras dão **23 linhas** (16 códigos) de `Cad_Dfe_Codigo_Retorno` dos modelos 55 e 65; duas regras de **evento que impede o cancelamento** (4P15-30 e 4P15-34) dão 6 tipos de evento, 6 combinações e **1 valor novo** (`rejeitado_se_nao_cancelado`). **Dois achados:** a identidade de `Cad_Dfe_Parametro_Regra` era só (`Codigo_Regra`, `Ambiente`) e passou a incluir o **modelo** e a **UF** (Q230-2); na importação, `Numero_Adicao` passa a opcional (não se informa na DUImp) e `Tipo_Declaracao` ganha a **DIRE** (Q230-5). Aplicado na **revisão 48** (documento 231, D-N599), com as Q230-1 a Q230-5 lidas como «sim». **Assunto de NF-e e NFC-e**, que o plano 289 pôs neste destino; o motor que valida é o do MO-05.

## 2.8 Regras que valem para o motor inteiro

1. **Data, prazo e regra legal são parâmetro com vigência** (D-N19, D-N64, D-N95): E0855 (01/10/2026), E0163 (01/11/2026), prazo de cancelamento da NFTS, prazos de conversão do RPS; **nada fixo no programa**.
2. **Em conflito entre a NT 009 e o Anexo VI, vale o Anexo** (D-N65); **para validar XML, vale o XSD publicado** (hoje o 1.01), e a data de cada versão fica em `Cad_Dfe_Leiaute`.
3. **O código de erro é carregado por versão do leiaute** (Q-15: 17 códigos comuns às duas versões carregam outra regra na v1.04.01); **as 71 regras sem código ficam implementadas e fora da carga** até o código sair.
4. **O ERP aceita os dois canais por contribuinte**, com perfil e data em parâmetro e o cadastro nacional prevalecendo (D-N25).
5. **Quem recebe NFS-e com ISS retido** acompanha o prazo e registra o aceite (D-N28) e, **quando o prestador não emite**, emite a **NFTS** (D-N26).
6. **Tomador pessoa física:** o ERP **força «ISS retido = não»** (Q-3 do documento 35, como recomendado).
7. **A NFS-e Via é só do lado do adquirente** (Q227-1); **o crédito do pedágio depende do contador** (C362).

## 2.9 Atualização de 07/12/2026: Release 2 da NT 009, cronograma e documentação técnica (leitura minha, de páginas do portal)

*Fonte: **três páginas do portal da NFS-e** (notícia do Release 2, de 25/11/2026, atualizada em 27/11/2026; notícia do Release 1, de 20/10/2026, atualizada em 21/10/2026; e a página «Documentação Técnica (Homologação/testes)», atualizada em 25/11/2026), lidas em 07/12/2026 por uma ferramenta de leitura de páginas que devolveu **cópias em cache** do próprio dia e um **resumo**, não o texto das notas técnicas. **Não li** a NT 009 v1.01, o Anexo I v1.01, o Anexo VI nem os esquemas. Tudo abaixo é **leitura minha do resumo** e vale menos que os sete documentos e que o texto oficial.*

**Cronograma dos releases (tabela da notícia do Release 2; «pode mudar», segundo a página):**

| Release | Produção restrita | Produção | O que traz |
|---|---|---|---|
| **1** | 20/10/2026 (implantado) | 07/12/2026 | Item 2.16 da NT 009 (reposicionamento de `CST` e `cClassTrib`); novos fatos geradores 99.02 a 99.04 na API de emissão (NT 007, item 3, e NT 009, itens 2.6 e 2.7); o grupo `vAjusteBC` (item 2.3, fusão de `vDedRed` e `gReeRepRes`) |
| **2** | 24/11/2026 (implantado) | 07/12/2026 | NT 009 **v1.01**, itens **2.9 a 2.14**: `verCalcIBSCBS` (versão da Calculadora de Tributos usada pela Sefin Nacional); validação dos endereços do tomador e do destinatário, com reflexo no local de incidência do subitem 17.05; reorganização do destinatário na DPS; refatoração do grupo `comExt`; **criação do campo `vAjusteBCIBSCBSComExt`** (ajuste da base do IBS e da CBS no comércio exterior); município do evento em hipóteses específicas. Mais: o **Anexo VII (`cIndOp`) v1.03.00**; a **nota do tomador ou do intermediário para importação de serviços** (produção restrita); os **três serviços novos das APIs de Parâmetros Municipais** (todos os serviços parametrizados por um município numa data, primeiro NSU de um município e primeiro NSU de um contribuinte); e a **evolução das regras de retenção do ISSQN**, com mais possibilidades de parametrização pelos municípios (detalhe no Guia do Painel Municipal) |
| **3** | 07/12/2026 | 07/12/2026 | Item 2.15 (**operações condominiais**, fatos geradores **99.02 a 99.05** no emissor web); DANFSe especial (nova versão da NT 008); **série da DPS na chave da NFS-e** e **novo grupo para notas emitidas por terceiros representantes** (os dois, em nova versão da NT 009 a publicar) |
| **4** | 24/12/2026 | 24/12/2026 | Item 2.4 (**evoluções do Simples Nacional**, com reflexos em emissores, DANFSe, leiaute e regras) |

A **procuração e alternância de perfis** está em produção desde 31/10/2026 e passou a existir também em produção restrita. As notas de finalidade de ajuste e os eventos específicos da reforma seguem «conforme cronograma a ser divulgado».

**O que a página oferece** (documentação técnica de produção restrita, atualizada em 25/11/2026): **NT SE/CGNFS-e nº 009 v1.01** (PDF); **Anexo I** (DPS e NFS-e) **v1.01 de 24/11/2026** e **Anexo II** (eventos) **v1.01 de 20/10/2026** (XLSX); **Anexo B** (lista de serviços nacional, NBS) e **Anexo C** (`IndOp`, v1.01 de 22/01/2026); **esquemas XSD de produção restrita de 24/11/2026** (ZIP, sem número de versão no nome); **Guia do Emissor Público Nacional Web v1.4** (24/11/2026), **Guia do Painel Administrativo Municipal v1.4** (23/11/2026), **Manual dos Municípios API ADN v2.1** e **API Emissor Público v1.2** (23/11/2026) e o Guia do Módulo de Apuração Nacional v1.00 (08/04/2026). O **Anexo VI** (v1.04.01, «NT009 v1.01») está na seção RTC, que **não li**.

**O que isso muda para este destino (leituras minhas, nada aplicado ao dicionário):**

1. **Os documentos 41, 228 e 245 citam a NT 009 «v1.0, de 04/06/2026»; o portal agora a publica como v1.01.** A página do Release 2 cita o **Anexo VI v1.04.01** e o **Anexo VII v1.03.00**, os mesmos números dos arquivos que o documento 41 recebeu: **a Q-1 (versões) parece resolvida**, a conferir com o texto da NT.
2. **Q-3 (`vAjusteBCIBSCBSComExt`):** a notícia diz que o campo foi **criado** para ajustes da base do IBS e da CBS **no comércio exterior**, o que confirma o **alcance**; **o sinal não aparece no resumo**, então a dúvida do sinal continua.
3. **Q-13 e N-1 (cronograma):** **o cronograma saiu** (tabela acima). **Conflitos entre as páginas, que registro sem resolver:** a notícia do Release 1 dizia produção em **01/12/2026** e a do Release 2 diz **07/12/2026** para os dois; a regra **E0855** do Anexo VI fala em competência de **01/10/2026**; a notícia do Release 1 liga o item 2.15 aos fatos geradores 99.02 a 99.04, a do Release 2 o liga às operações condominiais. **A data de produção é parâmetro com vigência** (D-N64); nada fixo no programa.
4. **Q-12 (`regApIBSCBSSN` = 2) e o Simples:** as evoluções do Simples estão no **Release 4 (24/12/2026)**; a página não diz quando vale o valor 2. **A dúvida segue em pé.**
5. **D-N61 (condomínios):** o **Release 3** coloca as operações condominiais (99.02 a 99.05) em produção. A decisão «não criar agora, só com cliente» **continua valendo**; o que muda é que o leiaute **já está em produção**. **Se a Mlegate ou algum cliente emitir nota de condomínio, é preciso criar as três entidades condicionais do documento 41, seção 12.**
6. **Pontos novos que os sete documentos não trazem** (conferir contra o texto da NT 009 v1.01 e o dicionário, **que eu não fiz**): `verCalcIBSCBS`; a **validação dos endereços** e o reflexo no local de incidência do 17.05; a **série da DPS na chave** (liga-se à N-2 e à N-6 do documento 41); o **grupo de notas emitidas por terceiros representantes**; a **nota do tomador ou do intermediário na importação de serviços** (a NFTS paulistana já faz algo parecido, documento 35); as **três APIs novas de parâmetros municipais** (liga-se ao cache de parâmetros municipais, D-N19, e a `Cad_Nfse_Parametro_Alvo`); e a **nova estrutura de retenção do ISSQN** (liga-se a `Cad_Nfse_Retencao_Municipal`).
7. **A consulta ao Comitê Gestor (documento 245), que ainda não foi enviada:** antes de enviar, **trocar «versão 1.0, de 04/06/2026» por «v1.01»** e **conferir se as dúvidas 1 (sinal) e 3 (`regApIBSCBSSN` = 2) ainda valem** à luz do item 2.13 e do Release 4; as dúvidas 2 (caminho de `gIBSCBSAjuste`) e 4 (E2243 do ADN) **só se resolvem com o texto da NT, do Anexo VI e do Manual do ADN**. Posso refazer o texto do 245 como versão 2 se você disser.

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades **que os sete documentos criam ou alteram e que só existem para a NFS-e, a NFTS e o ISS**, **inclusive entidades do mesmo assunto que os documentos não citam pelo nome** (os grupos A e D têm entradas assim; cada uma está marcada «não citada» na lista abaixo e o limite 5 da seção 5 diz o que isso significa). **Fora da contagem:** **62 entidades citadas nos documentos e não contadas**, por serem de **outros destinos** ou **compartilhadas**: **(a) Contadas no MO-05 (framework dos DF-e, nota fiscal e apuração do item):** `Cad_Autoridade_Fiscal_Atendimento`, `Cad_Autoridade_Fiscal_Credencial`, `Cad_Autoridade_Fiscal_Servico`, `Cad_Dfe_Codigo_Retorno`, `Cad_Dfe_Emitente_Configuracao`, `Cad_Dfe_Evento_Combinacao`, `Cad_Dfe_Evento_Motivo`, `Cad_Dfe_Evento_Tipo`, `Cad_Dfe_Leiaute`, `Cad_Dfe_Parametro_Regra`, `Cad_Serie_Documento_Fiscal`, `Mov_Apuracao_Tributo_Item`, `Mov_Apuracao_Tributo_Item_Complemento`, `Mov_Dfe_Distribuicao`, `Mov_Dfe_Evento`, `Mov_Dfe_Evento_Item`, `Mov_Dfe_Inutilizacao`, `Mov_Dfe_Transmissao`, `Mov_Dfe_Vinculo_Pagamento`, `Mov_Documento_Fiscal`, `Mov_Nota_Fiscal_Entrada`, `Mov_Nota_Fiscal_Saida`, `Mov_Nota_Fiscal_Saida_Item`. **(b) Contadas no MO-08 (CBS, IBS e IS, locação e imóvel, espelho e tíquete da CBS, indicador de operação):** `Cad_Cclasstrib`, `Cad_Imovel`, `Cad_Imovel_Redutor_Ajuste`, `Cad_Indicador_Operacao`, `Cad_Locacao_Obrigacao_Emissao`, `Cad_Participante_Regime_Ibs_Cbs`, `Mov_Cbs_Apuracao_Espelho`, `Mov_Cbs_Apuracao_Espelho_Conta`, `Mov_Cbs_Solicitacao`, `Mov_Locacao_Faturamento`. **(c) Contadas no MO-10 (ICMS, IPI e EFD):** `Mov_Apuracao_Obrigacao_Recolher`. **(d) Do Simples Nacional (MO-12):** `Cad_Simples_Atividade`, `Cad_Simples_Opcao`, `Mov_Simples_Receita_Mensal`. **(e) Cadastros e movimentos gerais de outros módulos** (participante, empresa, município, estado, CFOP, CEST, CST, classificação de mercadoria, `Cad_Cclasstrib_Modelo`, modelo de documento, procuração, veículo, produto ANP, retenção do título, título, DCTFWeb, obrigação acessória, compensação de prejuízo, `Cad_Classe_Sistema` e outros): `Cad_CFOP`, `Cad_Cclasstrib_Modelo`, `Cad_Cest`, `Cad_Classe_Sistema`, `Cad_Classificacao_Mercadoria`, `Cad_Compensacao_Prejuizo_Parametro`, `Cad_Cst`, `Cad_Empresa`, `Cad_Estado`, `Cad_Locacao_Opcao`, `Cad_Modelo_Documento_Fiscal`, `Cad_Modelo_Documento_Fiscal_Codigo`, `Cad_Municipio`, `Cad_Obrigacao_Acessoria`, `Cad_Participante`, `Cad_Participante_Documento_Fiscal`, `Cad_Participante_Inscricao`, `Cad_Procuracao`, `Cad_Produto_Anp`, `Cad_Redutor_Social_Imobiliario`, `Cad_Veiculo_Transporte`, `Mov_Dctfweb_Darf`, `Mov_Nota_Fiscal_Saida_Item_Importacao_Adicao`, `Mov_Titulo`, `Mov_Titulo_Retencao`.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Catálogos do serviço, do município e da operação: código municipal, código nacional, tipos de ajuste de base, alíquotas, benefícios, retenções, convênios e local da operação | 12 | 170 | 28 |
| B. DPS, RPS e NFS-e emitida: a declaração, o RPS paulistano, o ajuste de base, as unidades, os bens móveis, o comércio exterior, a atividade e evento, e a decisão | 9 | 167 | 43 |
| C. NFS-e recebida e notas especiais: aceite do tomador, crédito do tomador, NFS-e Via e NFTS | 4 | 68 | 20 |
| D. ISS: guia mensal, regime de ISS da empresa e ISS fixo (sociedade uniprofissional) | 6 | 76 | 17 |
| **Total** | **31** | **481** | **108** |

**Entidades por grupo.** **A.** `Cad_Servico_Municipal`, `Cad_Produto_Servico_Codigo_Municipal`, `Cad_Servico_Tributacao_Nacional`, `Cad_Servico_Tributacao_Nacional_Correlacao`, `Cad_Nfse_Tipo_Ajuste_Bc`, `Cad_Nfse_Aliquota_Servico_Municipal`, `Cad_Nfse_Aliquota_Servico_Regime_Especial` (não citada), `Cad_Nfse_Beneficio_Municipal`, `Cad_Nfse_Retencao_Municipal`, `Cad_Nfse_Convenio_Municipal` (não citada), `Cad_Nfse_Parametro_Alvo` (não citada), `Cad_Local_Operacao`. **B.** `Mov_Nfse_Dps`, `Mov_Nfse_Rps`, `Mov_Nfse_Ajuste_Bc_Documento`, `Mov_Nfse_Unidade_Ajuste_Bc`, `Mov_Nfse_Unidade_Imobiliaria`, `Mov_Nfse_Bem_Movel_Locado`, `Mov_Nfse_Comercio_Exterior`, `Mov_Nfse_Atividade_Evento`, `Mov_Nfse_Decisao`. **C.** `Mov_Nfse_Aceite`, `Mov_Nfse_Credito_Tomador`, `Mov_Nfse_Via_Passagem`, `Mov_Nfts`. **D.** `Mov_Iss_Guia`, `Mov_Iss_Guia_Item`, `Cad_Empresa_Regime_Iss` (não citada), `Cad_Iss_Fixo_Tabela`, `Mov_Iss_Fixo_Apuracao`, `Mov_Iss_Fixo_Apuracao_Profissional` (não citada).

**Campos que os documentos acrescentam a entidades que ficaram fora da contagem** não estão contados (por exemplo, os de `Mov_Dfe_Transmissao`, `Mov_Dfe_Distribuicao`, `Cad_Dfe_Codigo_Retorno`, `Cad_Cst` e `Cad_Cclasstrib`, do framework e dos tributos). Os campos acrescentados a entidades **dos grupos A a D** já estão no total.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| Canal paulistano: `Cad_Servico_Municipal`, `Mov_Nfts`, `Mov_Nfse_Aceite`, `Mov_Iss_Guia`, `Mov_Iss_Guia_Item`, `Mov_Nfse_Credito_Tomador` e os campos de `Mov_Nfse_Rps` e do framework (35) | 3 (12/10/2026; relatório 47). O dicionário foi de 543 para 829 entidades na revisão | D-N25 a D-N32, Q-1, Q-4 a Q-6 (respostas de 05 e 12/10/2026) |
| NFS-e Nacional com a NT 009: `Mov_Nfse_Dps` e filhas, `Cad_Indicador_Operacao`, `Cad_Nfse_Tipo_Ajuste_Bc`, ajuste de base, locação, bens móveis e comércio exterior (41) | 3 (12/10/2026) | D-N58 a D-N65 (06/10/2026), D-N92 e D-N95 |
| ISS fixo da SUP e API de Débitos CBS: +6 campos em `Cad_Iss_Fixo_Tabela`, domínio `origem_debito_cbs` com 13 valores, 4 campos no espelho da CBS e `Mov_Cbs_Solicitacao` (55) | 5 (13/10/2026) | D-N130 e D-N131 |
| NFS-e Via, consulta do ADN por procuração e os 8 campos da NT 2020.005: `Mov_Nfse_Via_Passagem`, 3 domínios, 4 eventos e 11 motivos, 3 campos em `Mov_Dfe_Distribuicao` e `Nome_Autor_Informado` (227) | 47 (documento 229) | D-N595 a D-N597 |
| Regras de validação da NT 2020.005: 27 linhas de regra, 23 de código de retorno, 6 tipos de evento e 6 combinações, a nova identidade de `Cad_Dfe_Parametro_Regra`, `Numero_Adicao` opcional e `dire` (230) | 48 (documento 231) | D-N598 e D-N599 |
| Consultas ao Comitê Gestor (228 e 245) | **Não se aplicam** (nada muda no dicionário) | D-N628 (o envio) |

*Leitura minha:* a coluna das revisões vem do registro das consolidações no documento 14; **não conferi entidade por entidade** contra os relatórios de cada revisão.

## 3.3 O que não está no dicionário

- **Condomínios** (subitem 99.05): `Mov_Nfse_Condominio_Cobranca`, `Mov_Nfse_Condominio_Desconto` e `Cad_Nfse_Detalhe_Cobranca_Permitido` **não existem** (D-N61: só com cliente); a data de vencimento fica em `Mov_Nfse_Dps`.
- **`Cad_Cpom_Situacao`** (situação do prestador no Cadastro de Prestadores de Fora do Município; alertas 420 e 473): **opcional do documento 35, não criada**.
- **`Mov_Nfse_Deducao_Documento` e `Mov_Nfse_Reembolso_Documento`**: nomes do documento 34 (P-9), **substituídos** por `Mov_Nfse_Ajuste_Bc_Documento` (D-N59).
- **A emissão de NFS-e de ajuste e a NFS-e do leiaute 1.04 em produção:** a estrutura está, **a tela e a emissão esperam as regras sem tachado e o cronograma** (D-N60 e D-N63); o XSD vigente só aceita `finNFSe` 0.
- **A carga de códigos de serviço municipais com alíquotas** (Q-2 do documento 35): **não há fonte**; o manual paulistano traz só três tabelas de código.
- **A série do ISS fixo da SUP desde 2004** e a **tabela de 2027** (P46-06): só importam para períodos passados ou para o próximo reajuste por IPCA.
- **O leiaute 2 (IBS e CBS) do sistema paulistano em produção:** desenhado para os dois layouts, **depende de nova leitura** quando a Prefeitura o liberar.
- **A recepção da NFS-e Via por sistema** (prazos, efeito da falta de manifestação, regra da chave, erros e cronograma): **só se sabe pelo schema e pela NT 010**; faltam o Manual v1.02 e o Anexo IV.
- **O cálculo do ISS e da guia pelo ERP no Web Service:** a guia é **emitida no portal** no início (D-N27); o ERP só a registra.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você (38, seção 1.44, e 3.2):**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q228-1** | **Enviar ao Comitê Gestor o texto final do documento 245** (quatro dúvidas; **antes, atualizar a versão da NT para v1.01 e rever as dúvidas 1 e 3, seção 2.9, item 7**) e me trazer a resposta ou o protocolo. **Falta:** o envio (o canal, o CNPJ e o contato são seus; não confirmei o canal nem o prazo) | Enviar; sem resposta o ERP segue o Anexo VI v1.04.01 (D-N65) e, para o E2243, o texto da consulta por procuração |
| **Q229-2 / D-N600 (em espera)** | O valor «recibo de passagem veicular» em `Origem_Dados_Entrada` de `Mov_Documento_Fiscal` (leitura minha) fica em espera até chegarem os materiais da NFS-e Via | Decidir quando o **Manual da NFS-e Via v1.02** e o **Anexo IV** (planilha «LeiautesRN_ADN-SNNFSeVia_V1.00.04») chegarem |
| **Envio de materiais novos (seção 2.9)** | A **NT SE/CGNFS-e nº 009 v1.01** (PDF), o **Anexo I v1.01 (24/11/2026)**, o **Anexo VI v1.04.01 (NT009 v1.01)**, o **Anexo VII v1.03.00**, os **esquemas XSD de produção restrita de 24/11/2026**, o **Guia do Painel Administrativo Municipal v1.4** e o **Manual dos Municípios API ADN v2.1** (todos no portal da NFS-e; **eu não consegui baixar os arquivos**, só ler as páginas) | Enviar quando puder; com eles confiro a Q-1, a Q-3, a Q-5, a Q-13 e os pontos novos da seção 2.9, item 6 |
| **Envio de materiais** (38, seção 3.2) | O **Manual da NFS-e Via v1.02** (manifestação do adquirente), o **Anexo IV** e os guias de API; o **texto das Resoluções CGSN nº 189 e nº 191**; o **leiaute 2 do sistema paulistano em produção**; a **lista de códigos de serviço do município com alíquotas**; o **XSD do leiaute 1.04** e o **cronograma** | Enviar quando puder; **não bloqueia** o que já entrou |

**À equipe ou ao Comitê Gestor, sem bloqueio (38, seção 3.1):**

| Nº | Pergunta | Recomendação (o que o ERP faz enquanto isso) |
|---|---|---|
| **Q-3 (doc. 41; Q-3 na consulta)** | Sinal e alcance de `vAjusteBCIBSCBSComExt` (**alcance: comércio exterior, segundo a notícia do Release 2; sinal sem resposta**) | Soma à `vBC` com o sinal positivo, como o Anexo VI |
| **Q-5 (doc. 41)** | Caminho de `gIBSCBSAjuste` | Segue a aba LEIAUTE (com `gIBSCBS`) |
| **Q-12 (doc. 41)** | Quando vale `regApIBSCBSSN` = 2 | Guarda o que o contribuinte declarou |
| **Q228-2 (doc. 245)** | E2243 do ADN contra a consulta por procuração | Guarda o código como o manual o publica |
| **Q-1, Q-2, Q-4, Q-6 a Q-11, Q-13 a Q-15 (doc. 41)** | Versões dos anexos (**Q-1 parece resolvida, seção 2.9**); cronograma (**Q-13: saiu, seção 2.9**); limite de `gAjusteBCLocImoveis` (10 por unidade, em parâmetro); `vReceitaBrutaSN` e `tpRBSN`; matriz de ajuste com caminhos antigos; **71 regras sem código**; erros de digitação da NT; mudanças do Anexo que a NT não descreve; vigência dos tipos; E0163 contra a migração do Simples; cronograma; `cIndOp` (9 códigos sem marca); 17 códigos de erro com outra regra | Tratamento provisório de cada uma está no texto do documento 41, seção 13 |
| **N-1 a N-11 (doc. 41, revisão 2)** | Versão e aceite do ADN a partir de 01/10/2026; padrões de chave, `TSIdNumEvento`, `TSData`, `chNFSeRej` e série; `opSimpNac` 4; campos legados do 1.01; limites de `docDedRed`; tamanhos divergentes; tipos de dedução descontinuados | Usar o menor tamanho; guardar `chNFSeRej` como texto de 50; não validar chave pelo XSD |
| **Q-1 (R-2010 da NFTS), Q-2 e Q-3 (doc. 35)** | Tipo de documento do R-2010 para a NFTS (a tabela 4.1.1 carregada não traz o 03, P46-01); lista de códigos municipais com alíquotas; tomador pessoa física | O COD_MOD é 03 e vira cadastro de modelos (D-N96); a lista **sem fonte**; ISS retido = não |

**Do contador, no documento 188:** **C22** (ISS fixo da SUP: o valor da faixa multiplica o número de profissionais?; as outras duas perguntas do documento 55 ao contador, o que é «uso restrito» nos códigos 03380 e 04112 e por que o PDF lista valores de 2026 para os códigos encerrados, **não conferi se estão na C22**), **C362** (NFS-e Via: o adquirente toma crédito de IBS e CBS do pedágio e com que condição) e **C363** (NF-e denegada com a rejeição 307). **C18** (SUP: TFE, TRSS e retenção e crédito de ISS em outros municípios) liga-se ao assunto. **Limite:** não conferi quais delas o contador já respondeu; **pode haver pergunta com outro título**.

**Perguntas dos documentos que já foram respondidas e aplicadas** (não estão abertas): **Q-4 e Q-6** do documento 35 (05 e 12/10/2026) e **D-N25 a D-N32**; **D-N58 a D-N65** (06/10/2026); **D-N130 e D-N131** (12/10/2026); **Q227-1 a Q227-5** (D-N595); **Q230-1 a Q230-5** (D-N599); **Q228-1 e Q228-2** (D-N628: aprovadas; falta o envio).

*Nenhuma pergunta nova nasceu desta reunião; a versão 2 acrescentou o envio dos materiais novos e a revisão do texto do 245 (seção 2.9).*

# 5. Fontes oficiais lidas e limites

**Lidas nos documentos de origem** (por quem os escreveu): o **Web Service da NFS-e paulistana v3.3.9**, o **da NFTS v3.1**, os **manuais do prestador PJ v6.2 e PF v5.1** e a planilha do novo layout; a **página da Secretaria Municipal da Fazenda de 13/08/2026** («Uso do Emissor Nacional da NFS-e»); a **NT SE/CGNFS-e nº 009** (v1.0, 04/06/2026), o **Anexo VI v1.04.01** e o **Anexo VII v1.03.00**; os pacotes de schemas **v1.01 de 09/02/2026 e de 27/07/2026**; o **pacote da NFS-e Nacional** (oito manuais e os anexos A a V), os **schemas da NFS-e Via v1.01**, a **NT 010** (v1.00, 11/09/2026) e o **Manual da NFS-e Via v1.0**; o **Manual do ADN v1.1** (03/11/2026); a **NT 2020.005 v1.20** (junho de 2021) e a **NT 2013/005**; o **PDF da tabela da SUP 2026** e a página da **API de Débitos CBS v1.1**.

**Limites que valem para tudo acima:**

1. **As leituras de norma são minhas e não foram conferidas** com o contador nem no Diário Oficial, salvo onde o documento de origem diz o contrário. **O texto das Resoluções CGSN nº 189 e nº 191 não foi lido** (o DOU e o LegisWeb não abriram para quem escreveu o documento 35).
2. **Este resumo vem do início de cada documento, das tabelas-resumo e das respostas registradas.** Eu **não reli os cerca de 180 KB de texto** das origens para esta página; vale sempre o texto das origens.
3. **Os documentos 35, 41 e 55 são de outubro de 2026**, de quando o dicionário tinha **543 a 837 entidades**, e várias entidades que eles chamam de «propostas» **já entraram** na revisão 3 e na 5. As contagens deles valem para essa data; as de hoje estão na seção 3.1. O 227 e o 230 trazem no topo a situação em 16/11/2026 (revisões 47 e 48).
4. **O documento 41 não traz o leiaute 1.04 em schema** (só o Anexo VI em planilha): **as dúvidas Q-1 a Q-15 não têm fonte oficial que as resolva** e **o cronograma de produção não foi publicado** até onde os documentos sabem.
5. **A lista de entidades da seção 3.1 é medida por citação** nos sete documentos, **completada por mim** com entidades do mesmo assunto que eles **não citam pelo nome** (`Cad_Nfse_Aliquota_Servico_Regime_Especial`, `Cad_Nfse_Convenio_Municipal` e `Cad_Nfse_Parametro_Alvo`, que vêm do documento 34; `Cad_Empresa_Regime_Iss` e `Mov_Iss_Fixo_Apuracao_Profissional`, do documento 46), e **pode estar incompleta** ou incluir entidade que outro destino também reivindica. **As entidades das declarações do ISS do Distrito Federal** (`Mov_Apuracao_Iss_Df` e outras) **vêm dos documentos 168 e 172** e foram contadas no MO-10; **as da DES-IF** (`Cad_Desif_*`, `Mov_Desif_*`) **são do documento 39**, no MO-12.
6. **Os documentos 227 e 230 e parte do 55 tratam de assuntos de outros motores:** o **230** e as seções 5 e 6 do **227** (NT 2020.005, C258) são de **NF-e e NFC-e** (MO-05); a segunda metade do **55** (API de Débitos CBS e `Mov_Cbs_Solicitacao`) é de **CBS** (MO-08, onde as entidades foram contadas). **Ficaram aqui porque o plano 289 os pôs aqui.** **Se você preferir, levo o 230 e as seções 5 e 6 do 227 ao MO-05 e a segunda metade do 55 ao MO-08**; só mexo se você disser.
7. **O 230 diz que não leu o Anexo I do MOC atual nem a NT 2020.006** e que as 27 linhas de regra são **provisórias** por isso. **O Anexo I e o MOC 7.0 foram enviados por você em 07/12/2026 e eu ainda não os li para este destino**; a conferência das 27 linhas contra eles é o próximo passo natural.
8. **O documento 38, seção 3.2, ainda aguarda** o Manual da NFS-e Via v1.02 e o Anexo IV (`Q229-2` em espera); nada deste destino os trouxe.
10. **A versão 2 (07/12/2026) usa só leitura de páginas do portal** (notícias dos Releases 1 e 2 e a página de documentação de produção restrita), por uma ferramenta que devolveu **cópias em cache do próprio dia** e um **resumo**; **não li a NT 009 v1.01, o Anexo I v1.01, o Anexo VI nem os esquemas de 24/11/2026**, e as **páginas se contradizem** em datas (item 3 da seção 2.9). A página do Release 2 **não traz** códigos de erro, nomes de campos além dos citados nem versão de XSD.
9. **Documentos de NFS-e e ISS que continuam em outros destinos:** o **34** (cobertura dos leiautes, com a NFS-e Nacional na seção 5), no **MO-05**; o **46** (ISS fixo, origem da contabilidade, `Cad_Empresa_Regime_Iss`), no **MO-11**; o **33** (DFe, Simples e DIMOB) e o **39** (DES-IF e DeSTDA), no **MO-12**; as **consolidações das revisões** (47, 229, 231 e outras), nos **R2** e **R3**.

# Origem: documento 35

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Desenho da NFS-e da Prefeitura de São Paulo (RPS, NFTS e guia de ISS) — Documento 35

*Análise dos arquivos oficiais da Prefeitura de São Paulo que Alberto enviou (Web Service da NFS-e v3.3.9, Web Service da NFTS v3.1, manuais do prestador pessoa jurídica v6.2 e pessoa física v5.1 e a planilha do novo layout) contra o dicionário. Propostas de ajuste, nada consolidado: o dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

O sistema paulistano de NFS-e é um canal à parte da NFS-e Nacional: tem Web Service próprio (SOAP), numeração por RPS, regras de ISS do município de São Paulo e uma nota que não existe no padrão nacional, a **NFTS** (nota emitida pelo tomador ou pelo intermediário). A decisão D-N2 manteve os "demais contribuintes" nesse sistema, então o ERP precisa falar com os dois canais.

Conferi **121 grupos de campos** do leiaute v3.3.9 (versão 1, com ISS, e versão 2, com IBS/CBS) contra o dicionário e o documento 33: 39 já cobertos, 39 cobertos pelas entidades novas do documento 33, 8 derivados, 6 só no XML, **22 lacunas** e 7 a confirmar. As lacunas são poucas e concentradas: carga tributária, valor total recebido, retenção de PIS, COFINS e CSLL, obra (CEI, matrícula e encapsulamento), multa e juros, guia de ISS, crédito do tomador, opção do Simples, indicador de operação e o catálogo de serviços do município. Os 253 códigos de erro e 22 de alerta do manual dão a carga inicial de `Cad_Dfe_Codigo_Retorno`.

**Quatro avisos.**

Primeiro: **os manuais paulistanos não citam a migração**, mas a fonte oficial confirma as datas. O PJ v6.2 e o PF v5.1 não mencionam emissor nacional, ADN ou DPS e ainda descrevem o autônomo e o Simples emitindo no sistema paulistano. A página da Secretaria Municipal da Fazenda de 13/08/2026 ("Uso do Emissor Nacional da NFS-e") diz que o Emissor Nacional é obrigatório para **profissionais liberais e autônomos desde 03/08/2026** e para **empresas do Simples Nacional desde 01/11/2026** (data adiada de 01/09/2026 pela Resolução CGSN nº 191, de 04/08/2026; base: Resolução CGSN nº 189, de 23/04/2026), inclusive com opção pendente, em discussão administrativa ou sob impedimento. Depois dessas datas o sistema paulistano serve **só para consulta e emissão retroativa**. A página não trata de RPS, NFTS, ISS retido, guia ou DAMSP, e uma notícia anterior da mesma Prefeitura (19/05/2026) ainda trazia 01/08 e 01/09: vale a página de agosto. A única migração que os manuais descrevem é a do **MEI**, vedado no sistema paulistano desde **01/09/2023** (só emite NFS-e Padrão Nacional quando o tomador tem CNPJ). Falta o texto da Resolução CGSN nº 189 e o da nº 191 (o DOU e o LegisWeb não abriram para mim).

Segundo: como a Mlegate é tomadora com CNPJ, **ela já recebe NFS-e Nacional de MEI hoje**, e não só a partir de 2027 como o documento 33 sugere. Isso antecipa a recepção pelo ADN.

Terceiro: o documento 33 deixou a **NFTS fora do desenho** (§9). É lacuna real para Compras: quando o prestador não emite nota e o serviço é tributado em São Paulo, quem emite é a Mlegate, e o ISS retido entra na guia mensal.

Quarto: a **versão 2 (IBS/CBS) do sistema paulistano ainda é restrita**. Só vale para serviços com fato gerador a partir de 01/01/2026, não é permitida para o Simples até 31/12/2026, e na NFTS só se aplica à tributação W (importação de serviço). O manual do Web Service informa que o ambiente do layout 2 estava com **apenas o serviço de teste** disponível (atualização de 13/11/2025). Desenhei para os dois layouts, mas o layout 2 depende de nova leitura quando a Prefeitura o liberar.

## 2. Fontes lidas

| Fonte | Versão | Uso |
|---|---|---|
| Manual de utilização do Web Service da NFS-e | 3.3.9 | Operações, leiaute v1 e v2, erros e alertas, assinatura, endereços |
| Planilha auxiliar de campos do novo layout | atual | Campos calculados pelo sistema e obrigatoriedade (divergências com o manual anotadas) |
| Manual do Web Service da NFTS | 3.1 (dez/2025) | Operações e campos da NFTS |
| Manual do prestador pessoa jurídica | 6.2 | Regras de ISS, tributação, retenção, aceite, guia, cancelamento e substituição |
| Manual do prestador pessoa física (autônomo) | 5.1 | Regras do autônomo, isento de ISS |
| Não usados | | Partes de parcelamento (PJ pp. 173–193), créditos IPTU (PJ pp. 141–155, só varrido) e aplicativo móvel (PJ pp. 216–221) |

## 3. Arquitetura do canal paulistano

**Dois serviços SOAP.** `LoteNFe` (síncrono: um método por operação; pedido e retorno na mesma conexão) e `LoteNFeAsync` (assíncrono: o envio devolve um **protocolo GUID de 32 caracteres** e o resultado vem por consulta). Os dois exigem **TLS 1.2 com autenticação mútua** por certificado digital ICP-Brasil com CNPJ (versões antigas de TLS foram desativadas), SOAP 1.2 e mensagem de pedido com no máximo **500 KB**. A assinatura é por RPS (e separada no cancelamento). O endereço antigo do serviço síncrono não comporta a versão 2 e será desativado; o novo (`nfews.prefeitura.sp.gov.br`) comporta as versões 1 e 2, e o assíncrono também.

**Operações síncronas:** envio de RPS, envio de lote de RPS, teste de envio de lote, consulta de NFS-e, consulta de NFS-e recebidas, consulta de NFS-e emitidas, consulta de lote, consulta de informações do lote, cancelamento e consulta de CNPJ. **Assíncronas:** envio de lote, consulta de situação do lote, teste de envio de lote, emissão de guia, consulta de situação da guia e consulta da guia.

**Diferenças em relação aos outros canais do framework de envio:**

1. **Não há NSU.** A consulta de notas recebidas e emitidas é por período e página, não por último NSU. `Mov_Dfe_Distribuicao` ganha um modo "período e página" (sem Maior_Nsu e sem Proxima_Consulta_Permitida).
2. **Lote com opção atômica** (`transacao`): verdadeiro, nenhum RPS vira NFS-e se houver erro; falso, aceita parcial. Vira o campo Transacao_Atomica em `Mov_Dfe_Transmissao`, junto com Periodo_Inicio e Periodo_Fim (o lote tem período de emissão, de no máximo 31 dias nas consultas).
3. **Alertas**: o retorno traz erros e **alertas** (que não rejeitam). `Cad_Dfe_Codigo_Retorno` ganha a natureza "alerta" e a identidade passa a incluir a autoridade e a natureza (o mesmo código numérico pode ter sentidos diferentes por autoridade).
4. **Duas versões do leiaute** (1 = ISS; 2 = IBS/CBS) escolhidas por fato gerador: `Cad_Dfe_Leiaute` com duas linhas para a autoridade paulistana.
5. **O papel do certificado**: o remetente do cabeçalho deve coincidir com o CNPJ do certificado (já coberto por `Mov_Dfe_Transmissao.ID_Certificado`).

## 4. Cobertura do leiaute v3.3.9

Legenda como no documento 34. Aqui a unidade é o grupo de campos (uma linha do leiaute pode reunir vários campos).

| Grupo do leiaute | Grupos de campos | Coberto | Entidade nova | Derivado | Só no XML | Lacuna | Confirmar |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cabeçalho e mensagem (todas as operações) | 14 | 1 | 7 | 2 | 1 | 3 | 0 |
| RPS (pedido), campos da v1 mantidos na v2 | 39 | 18 | 9 | 1 | 0 | 9 | 2 |
| RPS, complemento da versão 2 (Reforma Tributária) | 12 | 5 | 3 | 0 | 1 | 2 | 1 |
| IBS/CBS declarado pelo emitente (v2) | 15 | 4 | 7 | 1 | 0 | 2 | 1 |
| NFS-e emitida (retorno), campos da v1 | 15 | 5 | 3 | 0 | 2 | 3 | 2 |
| NFS-e emitida (retorno), complemento v2 calculado pela Prefeitura | 9 | 4 | 1 | 2 | 2 | 0 | 0 |
| Campos só da planilha (o sistema calcula; não estão no manual 3.3.9) | 9 | 2 | 5 | 2 | 0 | 0 | 0 |
| Cancelamento, consultas, CNPJ e guia | 6 | 0 | 3 | 0 | 0 | 3 | 0 |
| Autoridade e roteamento | 2 | 0 | 1 | 0 | 0 | 0 | 1 |
| **Total** | **121** | **39** | **39** | **8** | **6** | **22** | **7** |

As lacunas (em campos novos de `Mov_Nfse_Rps`, salvo indicação):

| Lacuna | Proposta |
|---|---|
| Carga tributária (valor, percentual e fonte) | Valor_Carga_Tributaria, Percentual_Carga_Tributaria e Fonte_Carga_Tributaria |
| Valor total recebido (só subitens 10.08, 33.01 e 17.11) | Valor_Total_Recebido |
| Retenção de PIS, COFINS e CSLL (`tpRetencaoPisCofins`, erros 644 a 646) | ID_Retencao_Pis_Cofins_Csll (domínio novo), derivável de `Mov_Titulo_Retencao` quando o ERP calcula a retenção antes |
| Obra: CEI, matrícula e número de encapsulamento (erros 296, 374 a 390, 1229, 1234) | **`Cad_Local_Operacao`** ganha Codigo_Cei e Matricula_Obra_Municipal (a revisão 2 do documento 34 já usa o local de operação para a obra); Numero_Encapsulamento fica em `Mov_Nfse_Rps` |
| Multa e juros cobrados | Valor_Multa e Valor_Juros_Cobrado (o nome Valor_Juros já existe em `Mov_Dctfweb_Darf`) |
| Opção do Simples (5 códigos, só 0 e 4 vivos) | ID_Opcao_Simples_Sp (domínio novo); o domínio do documento 33 (não optante, MEI, ME/EPP) continua e este fica derivado |
| Guia: número e data de quitação (o cancelamento só é possível se a nota não estiver paga nem em guia) | Numero_Guia_Iss e Data_Quitacao_Guia |
| Crédito do tomador (alerta 337: CPF inválido, sem crédito) | Valor_Credito_Tomador |
| Data do fato gerador (define v1 ou v2; para RPS convertido é a data do RPS) | Data_Fato_Gerador |
| Indicador de operação (`cIndOp`) e indicador de destinatário (`indDest`) | Os mesmos campos da NFS-e Nacional (documento 34, P-8 e P-19): ID_Indicador_Operacao no item e Indicador_Destinatario na nota |
| Código de serviço com regras (retenção, tributação fora de SP, obra, imunidade, evento) | **`Cad_Servico_Municipal`** (item 6) |
| Identificador nacional devolvido pela Prefeitura (v2) | Renomear Id_Nacional_Adn para **Chave_Nota_Nacional**: na NFS-e paulistana quem devolve a chave é a Prefeitura, não o ADN |
| Consulta de CNPJ (descobrir o CCM do tomador, erros 219 e 220) | Sem entidade de retorno; resultado preenche `Cad_Participante_Documento_Fiscal` |

Pontos a confirmar: o campo `ValorCSLL` tem descrição ambígua (erros 644 e 645 o ligam à retenção de PIS/COFINS); `ValorInicialCobrado` aparece no manual como escolha e na assinatura v2, mas o erro 640 diz que não está mais disponível; `indFinal` tem semântica própria (uso ou consumo pessoal) e pode não ser o mesmo campo "consumidor final" da NF-e; `DataFatoGeradorNFe` não deixa claro se é a data de emissão do RPS ou outra. A planilha ainda marca `PagamentoParceladoAntecipado` como obrigatório, o que diverge do manual: não gravar.

## 5. NFTS

A NFTS é a nota do **tomador** (tipo 1) ou do **intermediário** (tipo 2). Há três hipóteses dadas pelo tipo de documento do prestador: dispensado de documento fiscal, com documento autorizado, ou **sem emissão embora obrigado** (o alerta 418 diz que o ISS deverá ser retido). Na rejeição de uma NFS-e recebida por "erro nas informações" ou por NFTS do mesmo fato gerador, o responsável é levado à emissão da NFTS e o prestador fica impedido de cancelar a nota rejeitada.

**Regras que o ERP precisa conhecer** (códigos de erro do manual): a retenção é do tomador **ou** do intermediário, nunca dos dois (3016, 3111, 2029, 2030); código que não permite retenção pelo intermediário (327); NFTS do intermediário exige CPF ou CNPJ e razão social do tomador (e na NFTS do tomador esse campo não se preenche, erro 1511); MEI não tem ISS retido (419); imunidade não admite retenção (437); autônomo não admite imunidade (438); prestador não pode ser o próprio tomador (431); prestador fora do CPOM implica ISS retido (420 e 473); não cancela NFTS que está em guia (428) nem fora do prazo (324); só cancela NFTS gerada por Web Service (1012).

**Operações** (todas síncronas, lote de 1 a 50): envio de NFTS, envio de lote, teste de envio de lote, consulta de NFTS, consulta de lote, consulta de informações do lote, cancelamento e consulta de emissão (devolve os CCM de um CNPJ e se ele já emite NFS-e). O layout 2 (IBS/CBS) só é obrigatório na tributação W (importação de serviço) a partir de 01/01/2026; as demais tributações usam o layout 1.

**Encaixe em Compras.** A nota de entrada de um prestador que não emite NFS-e dispara a NFTS pela Mlegate: o documento fiscal da NFTS fica com papel "emitido", o ISS retido gera uma retenção do tipo "retido pela Mlegate" e entra na guia mensal (vencimento no dia 10 do mês seguinte; o órgão público informa a data do pagamento efetivo e recolhe até o dia 10 do mês seguinte ao pagamento).

**Entidade nova `Mov_Nfts`** (relação 1:1 com `Mov_Documento_Fiscal`): Tipo_Nfts {tomador, intermediário}, Tipo_Documento_Prestador {dispensado, com documento autorizado, sem documento obrigado}, Numero_Nfts, Codigo_Verificacao, Data_Prestacao, Status {normal, cancelada}, Layout_Versao {1, 2}, ID_Tributacao_Nfts (18 valores), Regime_Tributacao_Prestador {normal ou DAMSP, DAS, MEI}, Iss_Retido_Tomador, Iss_Retido_Intermediario, Descumpre_Aliquota_Minima_Lc157, Data_Pagamento (só órgão público), Discriminacao (até 2.000 caracteres), Codigo_Cno, Matricula_Obra, Chave_Nota_Nacional (v2) e Numero_Lote. O documento do prestador (IM de 8 posições na v1 e 12 na v2, série e número; prestador estrangeiro com NIF na v2) fica em colunas de `Mov_Nfts`, **sem entidade filha**.

## 6. Regras da NFS-e paulistana que mudam o desenho

**Quem emite e como.** Todo prestador com CCM é obrigado a emitir, qualquer que seja a receita; são opcionais o MEI (agora vedado), os profissionais liberais e autônomos, o DIF, o Metrô e uma lista de códigos de diversões públicas. O autônomo é **isento de ISS**: sem valor de ISS, sem retenção, sem crédito, sem guia nem substituição.

**RPS.** Numeração sequencial a partir de 1, série de até 5 caracteres por equipamento, 2 vias. A conversão do RPS em NFS-e deve ocorrer até o 10º dia seguinte (até o dia 5 do mês seguinte à prestação, quando o tomador é o responsável tributário). Perder o prazo equivale a não emitir. Conversão retroativa: 4 anos além do corrente para ISS retido, 5 anos para os demais. `Mov_Nfse_Rps` ganha Situacao_Conversao e os prazos viram parâmetro com vigência.

**Uma nota por código de serviço.** Documento do ERP com vários serviços gera um RPS por código (decisão D-N30).

**Tributação e local de incidência.** Local `sp`, `fora_sp` (só nos códigos permitidos, exige município e alíquota digitada) ou exportação. Natureza: normal, imune, isento (exige GBF prévia), isento parcial (alíquota efetiva mínima de 2%) e suspenso (número do processo na discriminação). **Só a natureza normal com incidência em SP e prestador responsável entra na guia.** Isento, imune, suspenso, fora de SP e exportação não geram guia nem crédito. `Mov_Nfse_Rps` ganha Natureza_Operacao e Local_Incidencia.

**Retenção.** O tomador retém se o serviço é tributado em SP e ele é PJ estabelecido em SP, ou se o serviço é tributado fora e ele é PJ. Não há retenção quando o tomador é pessoa física, e os manuais não definem o caso de tomador PF (pergunta Q-3 abaixo). Para o Simples (DAS) com retenção, a alíquota é digitada.

**Cancelamento e substituição.** Cancelar: até 6 meses da emissão e antes do pagamento do ISS; se já há guia, cancelar a guia primeiro; se há ISS retido, quem cancela a guia é o tomador; não cancela nota aceita pelo responsável, em parcelamento ou com serviço não pago. Substituir: até 6 meses do fato gerador; não pode mudar o CNPJ-raiz do tomador, o regime, o CCM ou a data da prestação; não substitui nota com intermediário, nota em guia não quitada ou nota no layout 2. O ISS pago é aproveitado e a diferença segue a tabela do manual. O modelo paulistano de substituição é **diferente do nacional** (documento 34, P-8): `Mov_Nfse_Rps` ganha ID_Nfse_Substituida e ID_Nfse_Substituta (autorreferência).

**Aceite.** A NFS-e recebida com ISS retido é notificada ao responsável (tomador ou intermediário) pelo DEC, com prazo até o último dia do mês seguinte; sem manifestação vale o **aceite tácito**. Rejeitar tem 5 motivos e abre a emissão da NFTS. Entidade nova **`Mov_Nfse_Aceite`**: Tipo_Responsavel, Data_Ciencia, Data_Limite, Situacao {pendente, expresso, tácito, expresso com parcelamento, rejeitada}, Motivo_Rejeicao, ID_Documento_Fiscal_Nfts e a janela de alteração de 180 dias. Liga ao Contas a Pagar: nota com ISS retido não aceita bloqueia o título.

**Guia de ISS.** Vence no dia 10 do mês seguinte e é emitida pelo sistema da NFS-e, **não pelo DAMSP**. Exceções: SUP (sociedade uniprofissional, ISS fixo trimestral, sem retenção e sem crédito), Simples pelo DAS (serviços prestados), DIF, SDPE (diversões públicas) e órgãos públicos. A guia reúne NFS-e emitida, NFS-e recebida com retenção, NFS-e rejeitada e NFTS. Entidades novas **`Mov_Iss_Guia`** (CCM, competência, vencimento, principal, multa, juros, correção, status) e **`Mov_Iss_Guia_Item`** (documento e tipo: NFS-e emitida, NFS-e recebida retida, NFS-e rejeitada, NFTS). A alternativa é especializar `Mov_Apuracao_Obrigacao_Recolher` do documento 33 (decisão D-N27).

**Simples e MEI.** ME e EPP recolhem pelo DAS ou pelo DAMSP (art. 20, §1º, da LC 123); o domínio de perfil do contribuinte em `Cad_Autoridade_Fiscal_Atendimento` ganha sociedade_uniprofissional, simples_damsp e entidade_imune. **Roteamento da D-N2:** a fonte oficial dá um critério por perfil: autônomo (desde 03/08/2026) e optante do Simples (desde 01/11/2026, inclusive com opção pendente ou sob impedimento) emitem pelo Emissor Nacional; o sistema paulistano fica só para consulta e emissão retroativa. Os demais contribuintes seguem no sistema paulistano, como você decidiu. Como o Emissor Nacional também tem o cadastro nacional de contribuintes (CNC), o ERP deve guardar a data de início por contribuinte e deixar o cadastro prevalecer sobre o perfil se divergirem (decisão D-N25). A Resolução CGSN nº 189 veda à ME e à EPP emitir NFS-e em operação sujeita só ao ICMS (segundo a notícia do portal nacional).

**IBS/CBS (layout 2).** Serviços prestados a partir de 01/01/2026; alíquotas simbólicas de 2026 (CBS 0,9% e IBS 0,1%); substituição de nota no layout 2 ainda não existe.

**Créditos de IPTU (Nota do Milhão).** O tomador ganha crédito de 30% do ISS (pessoa física) e de 5% (PJ responsável), com restrições para créditos de 02/03/2017 em diante. Entidade opcional `Mov_Nfse_Credito_Tomador`; recomendo ficar de fora (D-N29).

## 7. Proposta

**Entidades novas (5 recomendadas):**

| Entidade | Vigência | Conteúdo |
|---|---|---|
| `Cad_Servico_Municipal` | sim | Mestre de código de serviço por município, que o dicionário hoje só guarda como texto em `Cad_Produto_Servico_Codigo_Municipal`. Campos: ID_Municipio, Codigo (4 ou 5 dígitos), Descricao, ID_Servico_Tributacao (código nacional), Aliquota_Iss, Aliquota_Iss_Minima, Aliquota_Iss_Maxima, Retencao {não, sim, só fora de SP}, Permite_Tributacao_Fora, Permite_Intermediario, Natureza_Pessoa {física, jurídica}, Caracteriza_Sup, Exige_Cno (códigos 01015, 01023, 01031, 01058, 01090, 01112), Permite_Encapsulamento, Permite_Cei, Permite_Imunidade_Objetiva, Aceita_Atividade_Evento, Regime_Recolhimento {guia da NFS-e, SDPE, DIF, plano de saúde}, vigência e motivo. `Cad_Produto_Servico_Codigo_Municipal` passa a apontar para ele. O manual **não traz a lista com alíquotas** (o sistema exibe a alíquota ao escolher o código) |
| `Mov_Nfts` | não | Item 5 |
| `Mov_Nfse_Aceite` | não | Item 6 |
| `Mov_Iss_Guia` | não | Item 6 |
| `Mov_Iss_Guia_Item` | não | Item 6 |

**Opcionais:** `Cad_Cpom_Situacao` (situação do prestador ou da atividade no Cadastro de Prestadores de Fora do Município; alertas 420 e 473) e `Mov_Nfse_Credito_Tomador`. Com as 103 entidades do documento 33 revisado pelo documento 34, o total passa a **108**; com os dois opcionais, **110**; com o pacote opcional de API e parâmetros municipais do documento 34, **121** (totais de 05/10/2026, sem os documentos 36 e seguintes). Os nomes foram conferidos por script contra o modelo (539 na época; hoje 543, sem colisão), o documento 33 (91) e o conjunto completo do documento 34 (23 entidades).

**Campos novos em entidades existentes.** `Mov_Dfe_Transmissao` (Transacao_Atomica, Periodo_Inicio, Periodo_Fim); `Mov_Nfse_Rps` (os campos da tabela do item 4, mais Tipo_Rps com a série, Situacao_Conversao, Natureza_Operacao, Local_Incidencia, Tipo_Retencao_Federal e as autorreferências de substituição); `Mov_Nota_Fiscal_Entrada` (status "rejeitada" e os modelos NFS-e paulistana e NFTS no domínio de modelo de documento); `Mov_Titulo` (origem guia_iss e nfts); `Mov_Titulo_Retencao` (ID_Guia_Iss e Responsavel {tomador, intermediário}); `Cad_Participante_Inscricao` (Natureza_Cadastro_Municipal {PJ, autônomo}, Indicador_Sup); `Cad_Autoridade_Fiscal_Servico` (tipos de serviço: envio de NFTS, envio e teste de lote de NFTS, consulta de NFTS, consulta de lote, consulta de informações do lote, cancelamento de NFTS e consulta de emissão); `Cad_Obrigacao_Acessoria` (linhas NFTS_SAO_PAULO, GUIA_ISS_NFSE_SP e SDPE_SP); `Cad_Dfe_Codigo_Retorno` (natureza alerta). Domínios novos em `Cad_Classe_Sistema`: tributacao_nfts, tributacao_nfse_sp, opcao_simples_nfse_sp, retencao_pis_cofins_csll_nfse, natureza_operacao_nfse_sp, local_incidencia_nfse_sp, motivo_rejeicao_nfse, situacao_aceite_nfse e tipo_documento_nfts.

## 8. Contradições com os documentos 33 e 34

1. O documento 33 (§3, item 6) e a D-N2 assumem a migração de autônomos e do Simples para o Emissor Nacional; os manuais não a mencionam, mas a página da Prefeitura de 13/08/2026 a confirma com as datas 03/08/2026 e 01/11/2026 (item 1).
2. O documento 33 (§9) deixa a NFTS fora do desenho (item 5).
3. O documento 33 trata o MEI como novidade de 2027; ele já está vedado no sistema paulistano desde 01/09/2023.
4. O documento 34, P-8 (substituição em `Mov_Nfse_Dps`) vale só para o Nacional; o modelo paulistano tem regras próprias.
5. O documento 33 prevê modo assíncrono e recibo para a NFS-e. No canal paulistano isso existe (LoteNFeAsync, protocolo GUID); no Nacional não. O framework precisa dos dois.
6. A planilha do novo layout diverge do manual em pontos isolados (por exemplo, `PagamentoParceladoAntecipado` obrigatório). Prevalece o manual.

## 9. Decisões e perguntas

A numeração continua a do documento 34 (que vai até D-N24).

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N25 | Migração de autônomos (03/08/2026) e do Simples (01/11/2026) para o Emissor Nacional: **fonte oficial recebida** (página da Prefeitura de 13/08/2026). Rotear por perfil, com data de início por contribuinte e o cadastro nacional (CNC) prevalecendo se divergir | Sim. Mantém o ERP aceitando os dois canais por contribuinte, com o perfil como regra padrão. **Nota (05/10/2026): Alberto disse que São Paulo vai fazer o envio ao sistema nacional (não que o Simples emita só pelo Emissor Nacional); a página da Prefeitura de 13/08/2026 diz o contrário, e ele decidiu que o ERP aceita os dois canais e que o roteamento fica em parâmetro (perfil e data em `Cad_Autoridade_Fiscal_Atendimento`). Nenhuma entidade muda; falta a fonte que confirme qual canal vale para o Simples a partir de 01/11/2026.** |
| D-N26 | NFTS no escopo? A Mlegate emitirá a NFTS (aprova `Mov_Nfts`) ou só registrará as emitidas no portal? | Emitir: a Compras precisa dela quando o prestador não emite nota |
| D-N27 | Guia de ISS: entidades próprias (`Mov_Iss_Guia` e item) ou especializar `Mov_Apuracao_Obrigacao_Recolher`? E o ERP baixa a guia pelo Web Service ou só registra a emitida no portal? | Entidades próprias, com a guia emitida no portal no início |
| D-N28 | Aceite e rejeição de NFS-e recebida com ISS retido (`Mov_Nfse_Aceite`): o ERP faz ou só acompanha o prazo? | Só acompanhar o prazo e registrar o aceite tácito no começo |
| D-N29 | Créditos de IPTU (Nota do Milhão): rastrear no ERP? | Não |
| D-N30 | Documento com vários serviços: gerar um RPS por código de serviço (regra paulistana)? | Sim |
| D-N31 | Ordem de implementação: recepção e manifestação (NFS-e recebida, NFTS, DistDFe) antes da emissão? | Sim, em linha com o corte de 01/11/2026 só para recepção |
| D-N32 | No canal paulistano, usar só o serviço síncrono ou também o lote assíncrono? | Síncrono no começo; o framework já comporta o assíncrono |

**Perguntas de confirmação** (sem decisão estrutural):

- **Q-1.** Qual COD_MOD da EFD e qual tipo de documento na Reinf (R-2010) a NFTS usa? Os manuais não dizem. **Respondida em parte por Alberto (12/10/2026): o COD_MOD da nota fiscal de serviço é o 03, mas outros podem aparecer com o tempo; por isso o modelo vira cadastro de modelos, parametrizado pelo tipo de modelo (documento 46, seção 5, D-N96).** O tipo de documento do R-2010 segue sem resposta; a tabela 4.1.1 carregada (versão 7) não traz o 03 (P46-01).
- **Q-2.** De onde vem a lista de códigos municipais com alíquotas (Lei 13.701/03)? O anexo do manual PJ (pp. 232 a 233) traz só três tabelas de código.
- **Q-3.** Tomador pessoa física: os manuais não definem retenção. O ERP deve forçar "ISS retido = não" nesse caso?
- **Q-4.** Prazo de cancelamento da NFTS: o erro 324 indica o prazo, mas o manual do Web Service não o fixa. **Respondida por Alberto (05/10/2026): deixar como parâmetro, porque o prazo pode mudar a cada gestão pública.** O prazo entra nos parâmetros do município com vigência (mesmo mecanismo da D-N19), sem valor fixo no sistema; o erro 324 da Prefeitura continua valendo como trava final.
- **Q-5.** DES-IF, DeSTDA e a declaração mensal não aparecem nos três manuais (só o DIF). **Respondida por Alberto (05/10/2026): ele enviou o pacote oficial da DES-IF (Manual, Modelo Conceitual 3.1, FAQ e 13 anexos) e a página da DeSTDA; o desenho está no documento 39** (DES-IF com modelo nacional e parâmetros por município; DeSTDA com entidades agora e arquivo depois). Contribuinte obrigado à DES-IF é desobrigado da NFS-e, e a emissão eventual não gera crédito ao tomador (art. 81 e 86 do Decreto 53.151/2012).
- **Q-6.** SUP e ISS fixo trimestral: modelar o recolhimento para clientes SUP? **Respondida por Alberto (12/10/2026): sim, desenhado pelo tipo de empresa, com a sociedade uniprofissional entrando como tipo; escolheu o regime de ISS por empresa e município, com vigência (documento 46, seção 4, D-N98).**

## 10. O que ainda falta

O texto das Resoluções CGSN nº 189/2026 e nº 191/2026; o leiaute 2 liberado em produção; a lista de códigos de serviço do município com alíquotas; as declarações municipais além da DES-IF (que veio no documento 39) e da DeSTDA (sem leiaute).

## 11. Fontes e verificação

Os grupos de campos foram classificados lendo o manual v3.3.9 e a planilha (121 grupos) contra o modelo (539 entidades na época; hoje 543) e o documento 33. As regras de NFTS, aceite, guia, cancelamento e substituição vêm dos manuais da NFTS v3.1 e do prestador PJ v6.2 e PF v5.1; conferi diretamente nos manuais que o MEI está vedado no sistema paulistano desde 01/09/2023 e que eles não citam migração de autônomos nem de optantes do Simples; as datas da migração vêm da página da Secretaria Municipal da Fazenda de 13/08/2026. Nenhuma entidade foi criada no dicionário.

# Origem: documento 41

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Desenho da NFS-e Nacional com a NT 009 e o leiaute 1.04.01 — Documento 41

*Análise do novo leiaute da NFS-e Nacional (Nota Técnica SE/CGNFS-e nº 009, Anexo VI v1.04.01 e Anexo VII v1.03.00, que Alberto enviou) contra o dicionário e contra o que o documento 34 já tinha proposto sobre o leiaute v1.01. Propostas de ajuste, nada consolidado: o dicionário só muda depois do seu "consolidar". Revisão 2 em 11/10/2026, com o pacote de schemas de 27/07/2026.*

Mlegate · Alberto Beyeler · Outubro de 2026

## Revisão 2 — pacote de schemas de 27/07/2026 (11/10/2026)

Chegou o pacote `esquemas-nfse-rtc-v1-01-20260727` (10 arquivos: DPS, NFSe, evento, pedido de registro de evento, CNC, tipos simples, complexos, de eventos e de CNC, e xmldsig). **Ele não traz o leiaute 1.04 da NT 009.** É o leiaute 1.01 (Anexo I de 09/02/2026) com CNPJ alfanumérico e correções de padrão: o atributo `versao` só aceita 1.00 ou 1.01; os 416 caminhos da NFS-e são iguais aos 416 do Anexo I v1.01; contra o Anexo VI v1.04.01 (450 linhas) há 306 em comum, 110 que só o XSD tem e 144 que só o Anexo VI tem; faltam todos os nomes-chave da NT 009. Já estão nele o que as NTs 007 e 009 pedem de `tpRetPisCofins` (0 a 9), CNPJ alfanumérico, `xDescServ` de 2.000 posições e `cMotivo` de 2 dígitos. **Nenhuma das 15 dúvidas (Q-1 a Q-15) se resolve por ele, e nenhuma das 9 entidades da seção 12 cai.** Esta revisão não altera o dicionário.

### O que mudou contra o pacote de 09/02/2026

Oito arquivos são idênticos; mudam só `tiposSimples` (18 tipos, todos por padrão regex) e o DOCTYPE do xmldsig. Campos novos ou removidos: nenhum; ocorrências, enumerações e tamanhos: nenhuma mudança. O CNPJ passa a `[0-9A-Z]{14}` (7 caminhos da NFS-e, `CNPJAutor` nos eventos e o CNPJ do CNC); ids e chaves ganham `tpInsc` e letras. A série da DPS no pacote de 09/02 rejeitava qualquer valor (`^` e `$` são literais em XSD; testado) e agora aceita 00000 a 89999. O fuso de `dhEmi` foi corrigido e `xDescServ` e `xOutInf` não podem ser só espaços. Continuam **ausentes dos dois XSD**: `finNFSe` fora de `IBSCBS` e com 1 e 2, `tpNFSeDebito` e `Credito`, `vAjusteBC` e `tpAjusteBC`, `gIBSCBSAjuste`, `gLocacao`, `gUnidImob`, `gAjusteBCLocImoveis`, `bensMoveis`, `condominios`, `gPgtoVinc`, `gPagAntecipado`, `gEstornoCred`, `regApIBSCBSSN`, `gTribSN`, `nDUIMP` e `nDUE`. O XSD ainda tem `IBSCBS/finNFSe` só com 0, `vDedRed` e `gReeRepRes` separados, `nDI` e `nRE`, `opSimpNac` de 1 a 3 e `cIndOp` obrigatório com 6 dígitos.

### Dúvidas Q-1 a Q-15

Nenhuma resolvida. Parciais: Q-9 (confirma o caminho antigo de `dest` e `nDI`/`nRE`), Q-10 (o `tpDedRed` 9 já está no XSD desde 09/02/2026, então "novo" vale só contra o texto do Anexo I), Q-13 (o esquema publicado ainda é o 1.01) e Q-14 (o XSD só exige 6 dígitos em `cIndOp`). Q-2 (limite), Q-3 (sinal), Q-5 (caminho) e Q-8 (digitação) não se resolvem, porque os campos não existem no XSD.

### Campos

Dos 416 caminhos do XSD: nenhuma lacuna nova e 3 a confirmar (`nDFSe`, CAEPF do prestador e `tpRetPisCofins`). As 35 lacunas da seção 11 estão todas fora do XSD, ainda não exigidas. Falta o inverso: **7 itens (10 campos) do XSD vigente sem lugar no desenho 1.04** (`cVerifNFSeMun`, `modNFS`, `serieNFS`, CAEPF e IM do fornecedor, `endExt` do imóvel e `nDI`/`nRE`). `Mov_Nfse_Dps` cobre os 30 campos que o documento liga a ele e os domínios conferem com o XSD; o valor 4 de `opSimpNac` não cabe no XSD.

### Efeito nas decisões

| Decisão | Efeito |
|---|---|
| D-N58, D-N61 e D-N62 | Não mudam. |
| D-N59 (ajuste de base) | O catálogo guarda código e grupo de origem do v1.01; decidir se a entidade guarda os 5 campos legados (`vDedRed`, `gReeRepRes` separados, `nDI`, `nRE` e a verificação municipal). |
| D-N60 (comércio exterior) | Precisa de `nDI` e `nRE` legados enquanto o XSD for o 1.01. |
| D-N63 (NFS-e de ajuste) | `finNFSe` só aceita 0 no XSD vigente: o ajuste fica bloqueado pelo schema. |
| D-N64 (datas e Simples) | `Cad_Dfe_Leiaute` separa a versão do XML, a do XSD e a do Anexo VI; definir o que enviar em `opSimpNac` 4. |
| D-N65 (desenhar sobre o Anexo VI) | Para **validar XML** vale o XSD 1.01; o Anexo VI continua sendo a base do desenho. |

### Correções ao texto deste documento

1. Seção 10: os eventos mudaram (o texto diz que não).
2. `xOutInf` não muda de lugar.
3. `xDescServ` e `cMotivo` já estavam no XSD.
4. `indFinal` nunca saiu.
5. "Leiaute 1.04" não é versão de XML: o `versao` do XML só aceita 1.00 e 1.01.
6. A série da DPS: o pacote anterior rejeitava qualquer série (defeito do padrão), o atual aceita 00000 a 89999.

### Dúvidas novas (N-1 a N-11)

N-1: quando sai o XSD do leiaute 1.04, qual será o `versao` e o que o ADN aceita de DPS hoje e a partir de 01/10/2026? N-2: `TSChaveNFSe` usa 6 + 14 + 30 e o Id usa 9 + 14 + 27; o padrão rejeita chave com letra no 12º caractere do CNPJ (não usar o XSD para validar chave). N-3: `TSIdNumEvento` caiu de 59 para 56 posições; o teste rejeita 59. N-4: `TSData` ainda aceita vírgula no mês. N-5: `chNFSeRej` é numérico no Anexo VI, mas a chave pode ter letras (gravar como texto de 50). N-6: série 90000 a 99999 e 00000 (reservadas ou inválidas?). N-7: o que enviar em `opSimpNac` e `regApTribSN` para o optante pendente (valor 4). N-8: emitir ajuste ou comércio exterior no 1.01 exige 10 campos que o desenho 1.04 descarta. N-9: o XSD permite 1.000 `docDedRed` mais 1.000 de `gReeRepRes`, o Anexo VI unifica em 1.000. N-10: tamanhos do XSD e do Anexo divergem (`xNome` 300 contra 150, fone do emitente, `pTotTrib`, `pAliqAplic`, `tpBM`); usar o menor. N-11: os tipos 1, 3 e 4 de `tpDedRed` são descontinuados no Anexo VI e o XSD 1.01 os aceita. Detalhe no anexo; decisão **D-N92** do documento 44.

## 1. Resumo

A NT 009 (04/06/2026) reorganiza a DPS e a NFS-e em oito pontos: CNPJ alfanumérico, notas de ajuste de IBS/CBS, fusão dos grupos de dedução e de reembolso num só (`vAjusteBC`), evoluções para o Simples Nacional, a volta do `indFinal`, a reestruturação do imóvel (locação, unidades e ajustes), os bens móveis e a vinculação do pagamento. Li a NT, o Anexo VI (7 abas) e o Anexo VII e comparei as 450 linhas do leiaute novo com as 416 do v1.01 e com a classificação do documento 34.

Das 450 linhas, **139 já estão cobertas** pelo dicionário, **142 estão cobertas por propostas do documento 34**, 19 são derivadas (a nota calcula, o ERP não grava), 16 ficam só no XML, 96 são agrupadores sem dado próprio, 3 ficam a confirmar e **35 são lacunas novas**. As lacunas se concentram em locação de imóveis, bens móveis, condomínios, Simples Nacional, comércio exterior e nas NFS-e de ajuste (seção 11). Em relação ao v1.01, 64 linhas são novas, 80 mudaram de lugar, 42 mudaram de conteúdo e 264 ficaram iguais; 111 caminhos do v1.01 deixaram de existir (movidos, renomeados, substituídos ou removidos).

A tabela de indicador de operação (`cIndOp`) vai de 26 códigos para 40 (18 novos e 4 removidos); o documento 34 tinha previsto recarregar 27, mas o Anexo C v1.01 tem 26. As regras de negócio passam de 428 para 478 códigos E: 80 novos e 30 removidos, e 137 dos 398 que ficaram tiveram o texto alterado. Há ainda 71 regras vivas sem código definitivo (EXXX).

**Uma correção ao que se supunha.** `Mov_Nfse_Dps`, `Mov_Nfse_Comercio_Exterior`, `Mov_Nfse_Atividade_Evento`, `Cad_Dfe_Leiaute` e as demais entidades de NFS-e dos documentos 33 e 34 são propostas ainda não consolidadas: não existem no `model.json`. Quando este documento diz que algo está "coberto por proposta do doc 34", é isso. Proponho **9 entidades novas** (uma delas renomeia a do P-9 do documento 34) e campos novos em 12 entidades já existentes ou propostas, com as **decisões D-N58 a D-N65** (seção 14). Nada foi alterado no dicionário.

## 2. Fontes lidas

| Fonte | Versão e data | O que contém | Uso neste documento |
|---|---|---|---|
| NT SE/CGNFS-e nº 009 (PDF) | Versão 1.0, 04/06/2026, 12 páginas | Oito atualizações (2.1 a 2.8) com as tabelas de campos alterados. Diz que o cronograma de implantação será publicado depois | Fonte do porquê de cada mudança; confrontada com o Anexo VI |
| Anexo VI, leiaute das RN do RTC (planilha) | v1.04.01 | 7 abas: LEIAUTE DPS_NFS-e - RT (450 linhas), RN DPS_NFS-e (832 linhas na aba), AJUSTE_BC_REPERCUSSÃO, NFS-e_AJUSTE_LEIAUTE (430 linhas de matriz), RN_RECEPCAO_DPS, EXPORTACAO_EMISSÃO_NFS-e e MUN.INCID_INFO.SERV. | Base da classificação campo a campo e das regras |
| Anexo VII, indicador de operação (planilha) | v1.03.00 | 40 códigos de `cIndOp` com flags por documento e local de incidência do IBS na NFS-e | Seção 8 |
| Anexo I, leiaute v1.01 (planilha) | v1.01, 09/02/2026 | 416 linhas de leiaute e 428 códigos de regra | Base de comparação |
| Anexo C, indicador de operação (planilha) | v1.01 | 26 códigos de seis dígitos | Base de comparação |
| Documentos 33, 34, 35 e 36 do Project e `model.json` | Revisões de outubro de 2026 | Propostas de NFS-e, DF-e e Simples; dicionário com 543 entidades | Cobertura e vocabulário |

**Fora do escopo, já recebidos.** A NT 010 e o Anexo VI do guia de manifestação do adquirente tratam da NFS-e Via (rodovias), que o documento 34 deixou fora do escopo; não foram usados. A NT 2026.009 (CFOP) e a IT 2025.002 v1.70 não foram relidas aqui; usei só as tabelas de CST e de classificação tributária e os domínios `tpNFDebito` e `tpNFCredito` que já estavam extraídos.

Duas fontes divergem em número de versão: a NT cita o Anexo VI v1.04.00 e o Anexo VII v1.02.00, e os arquivos recebidos são v1.04.01 e v1.03.00 (pendência Q-1). Tratei os arquivos recebidos como os valendo.

**O PDF da NT 009 chegou duas vezes.** O arquivo `nt-009-se-cgnfse-v1-0-1.pdf`, que chegou depois, traz no próprio texto "Versão 1.0", de 4 de junho de 2026, com 12 páginas (o metadado do PDF é de 05/06/2026). O "1" a mais está só no nome do arquivo. O texto, extraído com `pdftotext -layout`, é idêntico, linha a linha, ao que eu já tinha usado, e não há outro PDF da NT 009 para comparar: nada mudou no desenho por causa dele. A NT 007 (07/02/2026) também foi consultada, só para a linhagem das versões dos anexos e para o `tpRetPisCofins`. O que a NT 009 diz sobre prazos é pouco: o CNPJ alfanumérico vale "a partir de julho de 2026" e o cronograma de implantação "será publicado nas próximas semanas", sem data. Ela não traz datas de obrigatoriedade do IBS/CBS (a 01/10/2026 da E0855 e a 01/11/2026 da E0163 vêm só do Anexo).

**Conferência.** Um script confirmou que todo nome de entidade e de campo existente citado aqui consta do `model.json`, que as entidades de NFS-e, DF-e e Simples que não constam são propostas dos documentos 33 a 36, que os números deste texto são os da planilha `Anexo_NFSe_NT009_vs_Dicionario.xlsx` (450 campos, 111 removidos, 80 e 30 regras, 157 linhas sem código, 40 códigos de `cIndOp`) e que o texto não tem marcador de pendência em aberto. Lido de verdade, aba por aba, com datas e códigos copiados das planilhas.

## 3. O que mudou do v1.01 para o v1.04.01

A tabela agrupa as 450 linhas por tema. A coluna "Situação" diz se o efeito no dicionário já está coberto, se está coberto por proposta do documento 34 ou se é lacuna nova (proposta deste documento). A NT 009 descreve os temas 1 a 8; o tema 12 (PIS, COFINS e CSLL) vem da NT 007, e os temas 9, 10, 11 e 13 aparecem só no Anexo VI, sem explicação em NT recebida (pendência Q-9).

| Tema | O que mudou | Efeito no dicionário | Situação |
|---|---|---|---|
| 1. CNPJ alfanumérico (NT 2.1) | 6 campos `CNPJ` passam de numérico (N) para caractere (C): emitente, prestador, tomador, intermediário, destinatário e fornecedor do ajuste. Os novos `CNPJReceb` e `CNPJBasePSP` já nascem como caractere | `Cad_Participante.Documento_Principal` já aceita CNPJ alfanumérico. Os campos de terceiros dentro de entidades filhas (fornecedor do ajuste, recebedor do pagamento) seguem como texto de 14 posições | Coberto |
| 2. Notas de ajuste de IBS/CBS (NT 2.2) | `finNFSe` sai de `IBSCBS` e passa a 0 regular, 1 crédito e 2 débito; entram `tpNFSeDebito` (01 a 06), `tpNFSeCredito` (01 e 05) e o grupo `gIBSCBSAjuste`; 28 linhas passam de 1-1 para 0-1 (a maioria para caber as notas de ajuste e o Simples); nova aba NFS-e_AJUSTE_LEIAUTE | Finalidade e tipos de nota de débito e de crédito já foram propostos no P-1 do documento 34 (NF-e). Falta o valor de IBS e CBS a ajustar (2 campos) | Coberto por proposta do doc 34; lacuna nova (2 campos) |
| 3. Fusão de `vDedRed` e `gReeRepRes` em `vAjusteBC` (NT 2.3) | Os dois grupos viram um só, com `pAjusteBCISSQN`, `vAjusteBCISSQN` e até 1.000 documentos (`docAjusteBC`); `tpDedRed` e `tpReeRepRes` viram `tpAjusteBC` com 13 tipos vigentes e 3 descontinuados; `vCalcDR` vira `vCalcAjusteBCISSQN`, `vCalcReeRepRes` vira `vCalcAjusteBCIBSCBS`, `vCalcDedRedIBSCBS` vira `vCalcAjusteBCLocImoveis`; as fórmulas do `vBC` mudam | A entidade única do P-9 do documento 34 passa a se chamar `Mov_Nfse_Ajuste_Bc_Documento` e a finalidade vira o catálogo `Cad_Nfse_Tipo_Ajuste_Bc` (seção 5) | Coberto por proposta do doc 34, com ajustes |
| 4. Simples Nacional (NT 2.4) | `opSimpNac` ganha o valor 4 (optante pendente); entram `regApIBSCBSSN` (1, 2 ou 3), `cAtvSN` (07 a 14 e 90), `vReceitaBrutaSN` e o grupo `gTribSN` (alíquotas e valores de IBS e CBS pelo SN); `vIBSTot`, `gIBSUFTot`, `gIBSMunTot`, `pCredPresCBS`, `vCredPresCBS` e `vCBS` passam a 0-1 | Lacuna nova em 6 campos de entrada e de retorno; `vReceitaBrutaSN` é derivado (seção 7) | Lacuna nova |
| 5. `indFinal` volta (NT 2.5) | Reinserido na DPS (uso ou consumo pessoal, art. 57 da LC 214). No v1.01 vinha marcado como descontinuado | `Mov_Nota_Fiscal_Saida.Indicador_Consumidor_Final` já existe | Coberto |
| 6. Imóveis (NT 2.6) | `imovel` ganha `cMun`, `gLocacao`, `gUnidImob` (até 99 unidades) e `gAjusteBCLocImoveis` (nome novo do `gDedRedIBSCBS`); `vServ`, `vDescIncond` e `vDescCond` seguem fórmulas próprias no subitem 99.03 | Unidades, parcelas de ajuste e 5 campos de locação: lacuna nova; o imóvel e o redutor social já existem no dicionário (seção 6) | Lacuna nova; imóvel coberto |
| 7. Bens móveis (NT 2.7) | `gLocBensMoveis` vira `bensMoveis` e passa a aceitar até 1.000 bens (subitem 99.04.01) | `Mov_Nfse_Bem_Movel_Locado` (3 campos de lacuna) | Lacuna nova |
| 8. Vinculação do pagamento (NT 2.8) | Grupo `gPgtoVinc` com até 99 pagamentos (número, identificador da transação, meio, CNPJ do recebedor e CNPJ base do PSP) | É o mesmo grupo da NF-e (P-13 do documento 34): `Mov_Dfe_Vinculo_Pagamento` | Coberto por proposta do doc 34 |
| 9. Destinatário fora de `IBSCBS` (só no Anexo) | `indDest` e o grupo `dest` (22 linhas) saem de `IBSCBS` e vão para a raiz da DPS, no mesmo nível de `toma` | Só mudam de caminho; o mapeamento para o participante e o endereço continua igual | Coberto |
| 10. Comércio exterior (só no Anexo) | `nDUIMP` (15) e `nDUE` (14) substituem `nDI` e `nRE`; entram `nFatura`, `vFatura` e `nContCambio`; `mdPrestacao` ganha o valor 5; `tpMoeda` deve existir na tabela do Banco Central; `vAjusteBCIBSCBSComExt` entra na base do IBS/CBS; `atvEvento` ganha `cMun` | Lacuna nova em 5 campos, em entidades que o documento 34 propôs | Lacuna nova |
| 11. Condomínios (só no Anexo) | Grupo `condominios` para o subitem 99.05: até 20 cobranças com detalhamento (até 20 por cobrança, 38 tipos) e até 10 descontos | Três entidades condicionais (seção 6) | Lacuna nova |
| 12. PIS, COFINS e CSLL | `tpRetPisCofins` aceita 1 e 2 só enquanto o IBS/CBS não for obrigatório (01/10/2026); `vRetCSLL` passa a somar as contribuições retidas conforme o tipo; o `CST` perde uma nota interna | Domínio com vigência (já previsto no documento 34); o mapeamento da retenção ficou a confirmar | Coberto; 1 campo a confirmar |
| 13. Retorno e pequenos ajustes | `verCalcIBSCBS` novo; `xOutInf` muda de lugar (agora em `infNFSe`, 2.000 posições); `xDescServ` de 1.000 para 2.000; `cMotivo` da substituição com 2 dígitos; o DV do `id` segue válido com CNPJ alfanumérico | Só `verCalcIBSCBS` é lacuna; o resto cabe nos campos existentes ou só vai no XML | Coberto; 1 lacuna |
| 14. Regras e tabelas | 80 regras novas, 30 removidas, 137 com texto alterado; `cIndOp` com 40 códigos | Seções 8 e 9 | Proposta |

Campos novos que o documento 34 já cobria por outras notas técnicas e que agora aparecem no leiaute: `indZFMALC`, `indDoacao`, `gEstornoCred` e `gPagAntecipado`. Estão contados como "coberto por proposta do doc 34". A lista completa de caminhos movidos, renomeados e removidos está na aba Removidos da planilha (111 linhas).

## 4. NFS-e de ajuste

A NFS-e de ajuste é uma nota de IBS/CBS que corrige a apuração, sem ser uma nota de serviço comum. Cada tipo está em `finNFSe` (1 crédito, 2 débito) e no tipo correspondente (`tpNFSeCredito` ou `tpNFSeDebito`). A aba NFS-e_AJUSTE_LEIAUTE da planilha diz, campo por campo, o que cada tipo pode informar. Contei as 430 linhas dessa aba:

| Tipo | finNFSe | Rótulo | Equivalente na NF-e | Família | Campos permitidos (de 430) | O que o leiaute permite |
|---|---|---|---|---|---|---|
| Débito 01 | 2 | Transferência de créditos para cooperativas | tpNFDebito 01 | Família A | 90 | Só apuração: prestador, tomador, CST, classificação e valor de IBS e CBS a ajustar |
| Débito 02 | 2 | Anulação de crédito por saídas imunes ou isentas | tpNFDebito 02 | Família A | 76 | Só apuração: prestador, tomador, CST, classificação e valor de IBS e CBS a ajustar |
| Débito 03 | 2 | Débitos de notas fiscais não processadas na apuração | tpNFDebito 03 | Família A | 101 | Só apuração: prestador, tomador, CST, classificação e valor de IBS e CBS a ajustar |
| Débito 04 | 2 | Multa e juros | tpNFDebito 04 | Família B | 292 | Nota completa, com serviço, valores e IBS/CBS; sem o valor de ajuste de IBS e CBS |
| Débito 05 | 2 | Transferência de crédito na sucessão | tpNFDebito 05 | Família A | 90 | Só apuração: prestador, tomador, CST, classificação e valor de IBS e CBS a ajustar |
| Débito 06 | 2 | Pagamento antecipado | tpNFDebito 06 | Família B | 295 | Nota completa, com serviço, valores e IBS/CBS; sem o valor de ajuste de IBS e CBS |
| Crédito 01 | 1 | Multa e juros | tpNFCredito 01 | Família B | 292 | Nota completa, com serviço, valores e IBS/CBS; sem o valor de ajuste de IBS e CBS |
| Crédito 05 | 1 | Transferência de crédito na sucessão | tpNFCredito 05 | Família A | 90 | Só apuração: prestador, tomador, CST, classificação e valor de IBS e CBS a ajustar |

A **família A** (débito 01, 02, 03 e 05 e crédito 05) não leva serviço nem valores do serviço: informa só quem é o prestador (e o tomador, exceto no débito 02), o CST, a classificação e o valor de IBS e de CBS a ajustar (`gIBSCBSAjuste`). A **família B** (débito 04 e 06 e crédito 01) é uma nota completa, com 292 a 295 campos, que não usa `gIBSCBSAjuste`; o ajuste vai no valor do serviço e nas alíquotas. O débito 06 (pagamento antecipado) é o único que aceita desconto. O débito 03 (notas não processadas na apuração) é o único da família A que aceita a referência às NFS-e de origem (`gRefNFSe`, até 99) e o tomador completo.

**Relação com a NF-e.** A NF-e usa `finNFe` 5 (crédito) e 6 (débito), com `tpNFDebito` de 01 a 08 e `tpNFCredito` de 01 a 06 (NT 2025.002). Os rótulos dos oito tipos da NFS-e são os mesmos dos tipos 01 a 06 de débito e 01 e 05 de crédito da NF-e. Ficam só na NF-e os débitos 07 (perda em estoque) e 08 (desenquadramento do Simples) e os créditos 02, 03, 04 e 06. O código do `finNFSe` (1 e 2) **não é** o do `finNFe` (5 e 6): o dicionário deve guardar o significado (crédito ou débito) e traduzir para o dígito de cada modelo na geração do XML, em parâmetro de `Cad_Dfe_Leiaute`.

**Relação com o dicionário e com `Mov_Nfse_Dps`.** O P-1 do documento 34 já propôs `Mov_Nota_Fiscal_Saida.Tipo_Nota_Debito`, `Mov_Nota_Fiscal_Saida.Tipo_Nota_Credito` e os valores crédito e débito em `Mov_Nota_Fiscal_Saida.Finalidade` (hoje {normal, complementar, ajuste, devolucao}). Os mesmos campos servem à NFS-e: a nota guarda a finalidade e o tipo, e `Mov_Nfse_Dps` guarda o resto da DPS. O valor de IBS e de CBS a ajustar (`gIBSCBSAjuste`) entra como 16º tipo de `Mov_Apuracao_Tributo_Item_Complemento` (hoje com 14 tipos no P-4 e um 15º proposto na seção 7). Não precisa de entidade nova (D-N63).

**Quanto confiar na matriz.** A própria NT diz que as regras das notas de ajuste "ainda estão em evolução": as regras estão tachadas na planilha (86 linhas EXXX riscadas, quase todas sobre as notas de ajuste) e a matriz é "um norteador". Além disso, 30 das 430 linhas da matriz usam caminhos que não existem no leiaute novo (22 do destinatário, que saiu de `IBSCBS`; 2 de `CST` e `cClassTrib`, que subiram um nível; 3 de `gIBSCBSAjuste`, que está um nível abaixo no leiaute; 3 de campos antigos como `nDI` e `nRE`). Desenho a estrutura, não a tela: a emissão de nota de ajuste só deve ser liberada quando as regras forem publicadas sem tachado.

Para o ajuste por grupo do leiaute, veja a aba "Ajuste por grupo" da planilha; os 430 campos estão na aba "Ajuste campos".

## 5. Ajuste de base de cálculo

`vAjusteBC` reúne tudo o que reduz a base de cálculo do serviço: o ajuste por percentual (`pAjusteBCISSQN`), por valor (`vAjusteBCISSQN`) e por documentos (`docAjusteBC`, até 1.000 por NFS-e, com 31 campos de dados cada). A aba AJUSTE_BC_REPERCUSSÃO diz o que cada tipo muda em três bases:

| tpAjusteBC | Descrição | Início da vigência | Reduz a BC do ISSQN | Reduz a BC do IBS/CBS | Reduz a receita bruta do SN | Referência legal |
|---|---|---|---|---|---|---|
| 2 | Materiais | 01/01/2022 | Sim | Não | Não | - |
| 5 | Repasse consorciado | 01/01/2022 | Sim | Não | Não | - |
| 6 | Repasse plano de saúde | 01/01/2022 | Sim | Não | Não | - |
| 7 | Serviços | 01/01/2022 | Sim | Não | Não | - |
| 8 | Subempreitada de mão de obra | 01/01/2022 | Sim | Não | Não | - |
| 9 | Profissional parceiro | 01/01/2022 | Sim | Não | Sim | - |
| 99 | Outras deduções exclusivas do ISSQN | 01/01/2022 | Sim | Não | Não | - |
| 101 | Repasses na intermediação de imóveis (...) | 01/01/2026 | Sim | Sim | Sim | LC 214/2025: Art. 255, § 3º |
| 102 | Repasses na intermediação de agências de turismo | 01/01/2026 | Sim | Sim | Sim | LC 214/2025: Art. 12, § 2º, inciso IV |
| 103 | Reembolso de agência de propaganda e publicidade (...) | 01/01/2026 | Sim | Sim | Sim | LC 214/2025: Art. 12, § 2º, inciso IV |
| 104 | Reembolso de agência de propaganda e publicidade. ref serviço de (...) | 01/01/2026 | Sim | Sim | Sim | LC 214/2025: Art. 12, § 2º, inciso IV |
| 105 | Glosa de Serviços de Saúde | 01/01/2026 | Não | Sim | Sim | LC 214/2025: Art. 130, § único |
| 199 | Outros reembolsos . (...) | 01/01/2026 | Sim | Sim | Sim | LC 214/2025: Art. 12, § 2º, inciso IV |

O ajuste por percentual e o por valor valem desde 01/01/2022, só para o ISSQN, e ficam como campos de `Mov_Nfse_Dps` (`Percentual_Ajuste_Bc_Issqn` e `Valor_Ajuste_Bc_Issqn`). Os tipos 1, 3 e 4 do `tpDedRed` foram **descontinuados**: o 1 (alimentação e bebidas) porque o fornecimento já tem documento fiscal próprio e não pode entrar na NFS-e por causa do IBS/CBS; o 3 (produção externa) porque o 103 o descreve melhor; o 4 (reembolso de despesas) porque os reembolsos com efeito no IBS/CBS estão nos tipos 103, 104 e 199. O reembolso que o município admitir fora desses tipos vai no 99, só com efeito no ISSQN. A planilha traz a coluna "Fim" em branco para todos os tipos; mantenho os três descontinuados no catálogo com fim de vigência, para ler notas antigas.

**O ISSQN depende do município.** O asterisco da planilha diz que o ajuste só reduz a base do ISSQN se o município autorizar, no painel administrativo municipal, a dedução por código de serviço e por forma (percentual, valor ou documentos). No ERP isso é o espelho da parametrização municipal (`Cad_Nfse_Aliquota_Servico_Municipal`, do documento 34), com vigência, e não uma regra fixa.

**Catálogo `Cad_Nfse_Tipo_Ajuste_Bc`.** Uma linha por tipo, com vigência: `Codigo`, `Descricao`, três marcas (`Reduz_Base_Issqn`, `Reduz_Base_Ibs_Cbs` e `Reduz_Receita_Bruta_Sn`), `Exige_Documento_Fiscal` (tipos 101, 103, 104 e 199, E0479), `Exige_Descricao` (99 e 199, E0465), `Referencia_Legal` e o período de vigência. Com as três marcas, o ERP decide o que somar em `vCalcAjusteBCISSQN`, em `vCalcAjusteBCIBSCBS` e em `vReceitaBrutaSN` sem comparar códigos no programa; quando o Comitê Gestor criar um tipo, é uma linha nova.

**Uma entidade ou duas.** O P-9 do documento 34 já propôs uma entidade só para as deduções do ISSQN e para os reembolsos do IBS/CBS (`Mov_Nfse_Deducao_Documento`, com o campo Finalidade {deducao_iss, reembolso_ibscbs}) e citava como alternativa a irmã `Mov_Nfse_Reembolso_Documento`. O leiaute novo decide a questão: os dois grupos viraram um só, a estrutura do documento é a mesma e quem diz o efeito de cada linha é o tipo de ajuste, pelas três marcas do catálogo. Proponho **uma entidade, `Mov_Nfse_Ajuste_Bc_Documento`** (nome novo da do P-9), sem o campo Finalidade, que passa a ser derivado do catálogo, e descarto a irmã. A estrutura muda pouco em relação ao P-9: o tipo passa a ser o do catálogo (`ID_Tipo_Ajuste_Bc`, no lugar da Finalidade) e entram o tipo da chave do DF-e (NFS-e, NF-e, CT-e ou outro) e a data de competência do documento, ambos vindos do antigo `gReeRepRes`.

**Fórmulas que mudam** (derivadas, o ERP não grava): a base do ISSQN passa a ser `vServ - descIncond - (vAjusteBCISSQN + vCalcAjusteBCISSQN) - benefício municipal`; a base do IBS/CBS passa a ser `vServ - descIncond - (vCalcAjusteBCIBSCBS ou vCalcAjusteBCLocImoveis) - vISSQN + vAjusteBCIBSCBSComExt`, menos PIS e COFINS até 2026. A fórmula do IBS/CBS no Anexo tem o termo do comércio exterior que a NT não cita (pendência Q-3). A receita bruta do Simples (`vReceitaBrutaSN`) usa o indicador `tpRBSN` da classificação tributária, que o dicionário não guarda (D-N62).

## 6. Locação de imóveis, bens móveis e condomínios

**O que já existe no dicionário.** `Cad_Imovel` (com `Codigo_Cib`, `Numero_Inscricao_Municipal`, `ID_Municipio` e `Uso_Imovel`), `Cad_Local_Operacao` (endereço do local, hoje com `Tipo_Local` {obra, entrega, prestacao_servico, outro}), `Cad_Locacao_Opcao`, `Cad_Redutor_Social_Imobiliario` (R$ 600 por mês na locação residencial) e `Cad_Imovel_Redutor_Ajuste`. **O que é só proposta dos documentos 33 e 34:** `Cad_Locacao_Obrigacao_Emissao` (limites da pessoa física e data de obrigatoriedade, decisão D-N8), `Mov_Locacao_Faturamento`, `Mov_Nfse_Dps` e o valor `imovel` em `Cad_Local_Operacao.Tipo_Local` (P-11 do documento 34). O documento 34 dizia que o leiaute da locação ainda não existia; agora existe no Anexo VI, mas o cronograma de entrada em produção segue sem data na NT.

| Grupo do leiaute | O que informa | Destino proposto | Situação |
|---|---|---|---|
| `imovel/cMun` | Município do imóvel | `Cad_Imovel.ID_Municipio` | Coberto |
| `gLocacao` (5 campos) | Percentual de copropriedade, valor total da operação, descontos totais e data de vencimento original. No subitem 99.03: `vServ = pCopropriedade x vTotOper`; `vDescIncond` e `vDescCond` seguem o mesmo percentual | Campos de `Mov_Nfse_Dps` (`Percentual_Copropriedade`, `Valor_Total_Operacao_Imovel`, `Valor_Desconto_Incondicionado_Total`, `Valor_Desconto_Condicionado_Total`, `Data_Vencimento_Original`) | Lacuna nova |
| `gUnidImob` (até 99) | Inscrição imobiliária fiscal, CIB e endereço de cada unidade; todas com os mesmos atores, o mesmo município e o mesmo percentual de copropriedade | `Mov_Nfse_Unidade_Imobiliaria`, ligada a `Cad_Imovel` (CIB e inscrição) e a `Cad_Local_Operacao` (endereço) | Coberto na origem; entidade filha nova |
| `gAjusteBCLocImoveis` (até 10 por unidade) | Parcelas que saem da base: 01 tributos (IPTU), 02 emolumento, 03 condomínio, 04 redutor social, 99 outras. Os tipos 01 a 03 só valem para as NBS 1.1002.10.00 e 1.1002.20.00; o 04, só para a 1.1002.10.00 | `Mov_Nfse_Unidade_Ajuste_Bc`; a parcela 04 aponta para `Cad_Redutor_Social_Imobiliario` | Lacuna nova |
| `bensMoveis` (até 1.000) | NCM, descrição e quantidade de cada bem locado (subitem 99.04.01) | `Mov_Nfse_Bem_Movel_Locado`, ligada a `Cad_Classificacao_Mercadoria` | Lacuna nova |
| `condominios` (subitem 99.05) | Data de vencimento, até 20 cobranças (6 tipos), detalhamento (38 tipos) e até 10 descontos; a soma das cobranças é o `vServ` | `Mov_Nfse_Condominio_Cobranca`, `Mov_Nfse_Condominio_Desconto` e `Cad_Nfse_Detalhe_Cobranca_Permitido` (combinações permitidas, com vigência) | Lacuna nova, condicional |

As regras de compatibilidade (que tipo de parcela vale para qual NBS, que detalhamento vale para qual cobrança) são **parâmetros com vigência**, nunca código fixo. A vinculação à obrigação de emitir NFS-e do locador continua em `Cad_Locacao_Obrigacao_Emissao` e na D-N8: o leiaute dá o formato da nota, mas não diz quem é obrigado nem desde quando. O roteamento só pela Sefin Nacional (D-N33) agora tem sustentação na regra E0309, que rejeita o compartilhamento de notas 99.03.xx e 99.04.01 (seção 9). Os condomínios (99.05) não aparecem na NT: só no Anexo, e o documento 34 não os previu. O grupo só vale para o subitem 99.05; sugiro desenhar e **não criar as três entidades** até confirmar que a Mlegate ou algum cliente emite nota de condomínio (D-N61).

## 7. Simples Nacional na NFS-e

| Campo | Valores | Tratamento proposto |
|---|---|---|
| `opSimpNac` | 1 não optante; 2 MEI; 3 ME/EPP; **4 optante pendente (novo)** | `Cad_Simples_Opcao.Situacao` (proposta do documento 33) ganha o valor pendente; o ERP preenche o campo pela situação vigente na competência |
| `regApIBSCBSSN` (novo) | 1 IBS e CBS pelo SN; 2 CBS pelo SN e IBS pelo regime regular; 3 IBS e CBS pelo regime regular | `Mov_Nfse_Dps.Regime_Apuracao_Ibs_Cbs_Sn` guarda o que foi declarado. A fonte da decisão é `Cad_Participante_Regime_Ibs_Cbs` ({unificado, hibrido}) mais o excesso de sublimite de `Mov_Simples_Receita_Mensal` |
| `cAtvSN` (novo) | 07 a 14 e 90, na numeração da LC 123, só as atividades que a NFS-e usa | `Mov_Nfse_Dps.ID_Atividade_Simples` (para `Cad_Simples_Atividade`, documento 33). Só com `opSimpNac` 2, 3 ou 4 |
| `vReceitaBrutaSN` (novo) | Derivado: `vServ - descIncond - vCalcAjusteBCIBSCBS - vCalcAjusteBCISSQN` (este só quando vem do tipo 9) | Não grava na nota; alimenta `Mov_Simples_Receita_Mensal`. Vale zero quando o `tpRBSN` da classificação é 0 |
| `gTribSN` (novo) | `pIBSSN`, `vIBSSN`, `pCBSSN` e `vCBSSN` | 15º tipo `ibs_cbs_simples_nacional` de `Mov_Apuracao_Tributo_Item_Complemento` |

**Cruzamento com o regime híbrido.** O documento 36 e `Cad_Participante_Regime_Ibs_Cbs` só conhecem dois regimes: unificado (IBS e CBS dentro do DAS) e híbrido (regime regular, por fora). A DPS tem três. O valor 1 equivale ao unificado e o 3 ao híbrido. O valor 2 (CBS pelo SN e IBS pelo regime regular) não tem par no dicionário: **hipótese a confirmar**, é o caso do excesso do sublimite estadual, em que o IBS sai do DAS mas a CBS fica (decisão D-N64 e pendência Q-12). Para o profissional parceiro (subitens 6.01 e 6.02 com `tpAjusteBC` 9), as regras sem código mandam subtrair o `vCalcAjusteBCISSQN` da receita bruta quando `regApIBSCBSSN` for 1 ou 2, e não subtrair quando for 3.

## 8. Indicador de operação (cIndOp)

O Anexo VII traz **40 códigos** de seis dígitos baseados no art. 11 da LC 214, contra 26 do Anexo C v1.01 (o documento 34 falava em 27; a planilha antiga tem 26). Há 18 códigos novos e 4 removidos (030103, 030104, 050103, 050104). Em dois códigos o local de incidência mudou: o 030102 e o 050102 eram "endereço do adquirente" e agora são "local da prestação, diverso do estabelecimento do fornecedor". Das 40 linhas, 28 valem para a NFS-e, 2 só para a NF-e (010104 e 010105), 1 só para a NFS-e Via (080101) e 9 não estão marcadas para nenhum desses documentos (010201, 010202, 090101, 090102, 110101, 110201, 120101, 130101, 130201).

| Código | Tipo de operação | Local de incidência do IBS (NFS-e) | NF-e | NFS-e | Via | Situação |
|---|---|---|---|---|---|---|
| 010101 | Bem Móvel Material | Estabelecimento do Prestador/Fornecedor | - | S | - | novo |
| 010102 | Bem Móvel Material | Local da Prestação | - | S | - | novo |
| 010103 | Bem Móvel Material | Endereço do Destinatário | - | S | - | novo |
| 010104 | Bem Móvel Material | - | S | - | - | novo |
| 010105 | Bem Móvel Material | - | S | - | - | novo |
| 010106 | Bem Móvel Material | Endereço do Tomador/Adquirente | - | S | - | novo |
| 010201 | Aquisição de veículo automotor terrestre, aquático ou aéreo | - | - | - | - | novo |
| 010202 | Aquisição de veículo automotor em licitação promovida pelo (...) | - | - | - | - | novo |
| 020101 | Operação com bem imóvel, bem móvel imaterial, inclusive (...) | Localidade do Imóvel | - | S | - | existia |
| 020102 | Operação com bem imóvel, bem móvel imaterial, inclusive (...) | Localidade do Imóvel | - | S | - | novo |
| 020201 | Serviço prestado fisicamente sobre bem imóvel | Localidade do Imóvel | - | S | - | existia |
| 020202 | Serviço prestado fisicamente sobre bem imóvel | Localidade do Imóvel | - | S | - | novo |
| 020301 | Serviço de administração e intermediação de bem imóvel | Localidade do Imóvel | - | S | - | existia |
| 020401 | Serviços de locação, sublocação, arrendamento, direito de (...) | Localidade do Imóvel | - | S | - | novo |
| 030101 | Serviço prestado fisicamente sobre a pessoa ou fruído (...) | Estabelecimento do Prestador/Fornecedor | - | S | - | existia |
| 030102 | Serviço prestado fisicamente sobre a pessoa ou fruído (...) | Local da Prestação | - | S | - | significado mudou |
| 040101 | Serviço de planejamento, organização e administração de feiras, (...) | Local do Evento | - | S | - | existia |
| 050101 | Serviço prestado fisicamente sobre bem móvel material | Estabelecimento do Prestador/Fornecedor | - | S | - | existia |
| 050102 | Serviço prestado fisicamente sobre bem móvel material | Local da Prestação | - | S | - | significado mudou |
| 050201 | Serviços portuários | Local da Prestação | - | S | - | existia |
| 060101 | Serviço de transporte de passageiros | Local da Prestação (Início do Transporte) | - | S | - | existia |
| 070101 | Serviço de transporte de carga | Local da Prestação | - | S | - | existia |
| 070102 | Serviço de transporte de carga | Local da Prestação (Local da Retirada) | - | S | - | existia |
| 080101 | Serviço de exploração de via | Localização do Trecho (NFS-e Via) | - | - | S | existia |
| 090101 | Serviço de telefonia fixa e demais serviços de comunicação (...) | - | - | - | - | novo |
| 090102 | Serviço de telefonia fixa e demais serviços de comunicação (...) | - | - | - | - | novo |
| 100101 | Cessão de espaço para prestação de serviços publicitários, em (...) | Endereço do Tomador/Adquirente | - | S | - | existia |
| 100102 | Cessão de espaço para prestação de serviços publicitários, em (...) | Endereço do Destinatário | - | S | - | existia |
| 100201 | Cessão de espaço para prestação de serviços publicitários, em (...) | Endereço do Destinatário | - | S | - | existia |
| 100301 | Demais serviços, em operações onerosas | Endereço do Tomador/Adquirente | - | S | - | existia |
| 100302 | Demais serviços, em operações onerosas | Endereço do Destinatário | - | S | - | existia |
| 100401 | Demais serviços, em operações não onerosas | Endereço do Destinatário | - | S | - | existia |
| 100501 | Demais bens, em operações onerosas | Endereço do Tomador/Adquirente | - | S | - | existia |
| 100502 | Demais bens, em operações onerosas | Endereço do Destinatário | - | S | - | existia |
| 100601 | Demais bens, em operações não onerosas | Endereço do Destinatário | - | S | - | existia |
| 110101 | Operações com abastecimento de água, gás canalizado e energia (...) | - | - | - | - | novo |
| 110201 | Operações com abastecimento de água, gás canalizado e energia (...) | - | - | - | - | novo |
| 120101 | Nas aquisições de energia elétrica realizadas de forma (...) | - | - | - | - | novo |
| 130101 | Operações de transporte dutoviário de gás natural | - | - | - | - | novo |
| 130201 | Operações de transporte dutoviário de gás natural | - | - | - | - | novo |

A coluna "Característica" e o dispositivo legal de cada código estão na aba cIndOp da planilha.

**`Cad_Indicador_Operacao`, com vigência, no lugar do domínio de `Cad_Classe_Sistema`.** A tabela muda a cada versão (quatro códigos saíram e 18 entraram entre o Anexo C v1.01 e o Anexo VII v1.03.00) e leva três marcas por documento (`Aplica_Nfe`, `Aplica_Nfse`, `Aplica_Nfse_Via`) e um local de incidência. Isso é mais do que um domínio de código e descrição: proponho catálogo próprio, com versão por vigência, e os quatro códigos removidos ficam com fim de vigência. `Mov_Nota_Fiscal_Saida_Item.ID_Indicador_Operacao` (P-19 do documento 34) e `Cad_Servico_Tributacao_Nacional_Correlacao.ID_Indicador_Operacao` passam a apontar para ele.

**Regra de derivação do local de incidência.** Cada código traz o local onde o IBS é devido. O catálogo guarda, em `ID_Criterio_Local_Operacao` (domínio `criterio_local_operacao` de `Cad_Classe_Sistema`), a regra aplicável, e o ERP resolve o município (`Mov_Nota_Fiscal_Saida_Item.ID_Municipio_Incidencia_Ibs`) a partir dela: estabelecimento do fornecedor, local da prestação (inclusive início do transporte e local da retirada), endereço do destinatário, endereço do adquirente, localidade do imóvel ou local do evento. O domínio atual só tem cinco valores genéricos; propõe-se estender com os valores abaixo (a aba cIndOp mostra o valor de cada código).

| Local de incidência no Anexo VII | Valor proposto em `criterio_local_operacao` |
|---|---|
| Estabelecimento do Prestador/Fornecedor | estabelecimento_fornecedor |
| Local da Prestação | local_prestacao |
| Endereço do Destinatário | domicilio_destinatario |
| Endereço do Tomador/Adquirente | domicilio_adquirente |
| Localidade do Imóvel | local_imovel |
| Local do Evento | local_evento |
| Local da Prestação (Início do Transporte) | local_prestacao_inicio_transporte |
| Local da Prestação (Local da Retirada) | local_prestacao_retirada |
| Localização do Trecho (NFS-e Via) | trecho_via (NFS-e Via, fora do escopo) |
| - | não usado na NFS-e |

Por esse caminho o critério deixa de ser digitado e passa a ser derivado do código, como o P-19 do documento 34 já queria. Os códigos do Anexo VII sem marca de NF-e nem de NFS-e ficam no catálogo com as três marcas em "não", prontos para outros documentos que usem o art. 11 da LC 214, sem tocar a NFS-e.

## 9. Regras de negócio

Comparei os códigos E da aba RN DPS_NFS-e: 478 na v1.04.01 e 428 na v1.01. **80 códigos são novos e 30 foram removidos**; dos 398 comuns, 137 têm o texto da regra ou da mensagem alterado: 82 são ajustes de redação (erro de digitação, nome de campo trocado), 38 reescrevem a mesma regra e **17 passam a carregar outra regra com o mesmo código** (por exemplo E0455, E0462, E0901 e E0449). O código de erro, portanto, não é chave estável entre versões do leiaute. Além dos códigos, há 157 linhas com código "EXXX" (sem código definitivo): **71 vivas** e 86 tachadas. As tachadas, quase todas sobre as notas de ajuste, a NT diz que estão em evolução. Cinco linhas com código real também estão tachadas (E0446, E0454, E0675, E1529, E1531).

**Regras novas por tema.**

| Tema | Códigos novos | Regra vira parâmetro ou tratamento no dicionário |
|---|---|---|
| Locação de imóveis (subitem 99.03) | 16 | Campo novo Exige_Grupo_Locacao em Cad_Servico_Tributacao_Nacional (vigência); cIndOp 02xxxx e unidades obrigatórias vêm de Cad_Indicador_Operacao; os valores calculados são derivados. |
| IBS/CBS: indicação de tributação | 12 | Campo novo Indicador_Tributacao_Ibs_Cbs (ind_gIBSCBS) em Cad_Cst, com vigência; o serviço de emissão consulta o indicador do CST/cClassTrib e liga ou desliga os grupos de IBS/CBS. Resultado da calculadora guardado como conferência (D-N36). |
| Ajuste de base de cálculo | 11 | Cad_Nfse_Tipo_Ajuste_Bc (flags e vigência) mais o espelho da parametrização municipal (Cad_Nfse_Aliquota_Servico_Municipal, doc 34). A lista de 51 subitens permitidos a ME/EPP no SN (E0451/E0452) vira campo Permite_Ajuste_Bc_Simples em Cad_Servico_Tributacao_Nacional, com vigência. |
| Retenção do ISSQN por vigência | 8 | Cad_Nfse_Retencao_Municipal (pacote opcional do doc 34, D-N19) com vigência de início e fim, regra e exceção por CNPJ/CPF e serviço. É parâmetro do município; o ERP guarda o espelho em cache. |
| Tomador e destinatário: identificação e endereço | 7 | Regra de emissão que depende de ind_gIBSCBS e de indDest; CEP contra município na tabela do IBGE/Correios (Cad_Municipio). |
| Importação de serviço (emitente tomador ou intermediário) | 5 | Regra de emissão sobre Mov_Nfse_Dps.Tipo_Emitente (2 ou 3): sem CNPJ/CPF do prestador, identifica por NIF, tribISSQN = 1. Estrutural do leiaute, sem parâmetro. |
| Substituição de NFS-e | 5 | Campos que não podem mudar na substituição: regra do serviço de emissão sobre Mov_Nfse_Dps (dCompet, cTribNac, cTribMun, local, tomador, valor). Prazo máximo é parâmetro do município (até 2 anos). |
| Bens móveis (99.04.01) | 4 | Campo novo Exige_Grupo_Bens_Moveis em Cad_Servico_Tributacao_Nacional (vigência); NCM validada em Cad_Classificacao_Mercadoria. |
| Atividade de evento (12.13 e 17.10) | 3 | Exige_Grupo_Evento em Cad_Servico_Tributacao_Nacional (P-20 do doc 34); município do evento validado em Cad_Municipio. |
| Compartilhamento municipal por data | 1 | Parâmetro com vigência em Cad_Dfe_Leiaute: Data_Limite_Compartilhamento_Me_Epp = 01/11/2026. Só vale para o ADN (nota compartilhada pelo município); o emissor nacional não aplica. |
| Novos fatos geradores: compartilhamento | 1 | Campo novo Somente_Sefin_Nacional em Cad_Servico_Tributacao_Nacional (vigência) para 99.03.xx e 99.04.01, e roteamento por Cad_Autoridade_Fiscal_Atendimento (D-N33). Rejeição só no ADN. |
| Obrigatoriedade por data | 1 | Parâmetro com vigência em Cad_Dfe_Leiaute: Data_Inicio_Obrigatoriedade_Ibs_Cbs_Nfse = 01/10/2026 (competência igual ou posterior). Nunca fixar a data no código. |
| IBS/CBS: crédito presumido | 1 | Campo novo Indicador_Credito_Presumido_Operacao (ind_gCredPresOper) em Cad_Cclasstrib e tabela de cCredPres (IT 2025.002). |
| Unicidade da NFS-e | 1 | Chave única em Mov_Documento_Fiscal: município emissor, tipo e inscrição do emitente e número da NFS-e. |
| Benefício municipal | 1 | Cad_Nfse_Beneficio_Municipal (pacote opcional do doc 34): tipo do benefício conforme o número parametrizado pelo município. |
| IBS/CBS: local de incidência | 1 | Local de incidência derivado de Cad_Indicador_Operacao (coluna Local_Incidencia_Ibs) e do tipo de emitente (Mov_Nfse_Dps.Tipo_Emitente). |
| Regra riscada na v1.04.01 | 1 | Sem efeito no desenho: a regra aparece riscada no Anexo VI v1.04.01. |
| Diferimento | 1 | Linha de diferimento em Mov_Apuracao_Tributo_Item_Complemento (P-4): vDifMun obrigatório se pDifMun foi informado. |

**Regras removidas por tema.**

| Tema | Códigos removidos | Substituta na v1.04.01 | Efeito no desenho |
|---|---|---|---|
| Reembolso (IBS/CBS) | 10 | nenhuma | Regra com data (documento anterior a 31/12/2025) deixa de existir; nenhuma data a parametrizar. |
| Dedução/redução do ISSQN | 7 | E0445 | Substituída: mesma regra com vDedRed trocado por vAjusteBC (regime especial de tributação). |
| Retenção do ISSQN | 6 | E0653 a E0665 | Reescrita: a retenção passa a ser regra com vigência parametrizada pelo município (exceções e obrigações por CNPJ/CPF e serviço). |
| Local de incidência e tomador | 2 | nenhuma identificada | A exigência do tomador por cIndOp saiu da lista de códigos antigos (030102, 050102, 030103...). |
| Documento de dedução (chave de NFS-e) | 2 | nenhuma identificada | Sem substituta no Anexo; a conferência da chave (existência e cancelamento) continua como regra do ADN sobre dFeNacional, a confirmar. |
| Imóvel no exterior | 2 | nenhuma | O endereço do imóvel no exterior deixou de existir em gUnidImob. |
| Substituição por rejeição do tomador | 1 | nenhuma | Verificação do evento de rejeição do tomador saiu do bloco. |

**Regras com data ou vigência.** As que dependem de data ou de regime municipal entram como parâmetro com vigência, nunca no programa; as estruturais ficam como regra do serviço de emissão:

| Código | O que diz | Onde fica |
|---|---|---|
| E0855 | É obrigatório declarar as informações de IBS/CBS quando a data de competência for igual ou posterior a **01/10/2026** | `Cad_Dfe_Leiaute`: `Data_Inicio_Obrigatoriedade_Ibs_Cbs_Nfse`, com vigência |
| E0163 | NFS-e de emitente ME/EPP (`opSimpNac` = 3) só pode ser compartilhada pelo município com o ADN se a competência for igual ou menor que **01/11/2026** | `Cad_Dfe_Leiaute`: `Data_Limite_Compartilhamento_Me_Epp`. Vale só para o ADN; o emissor nacional não aplica |
| E0309 | Rejeita o compartilhamento de NFS-e com `cTribNac` 99.03.xx ou 99.04.01 | `Cad_Servico_Tributacao_Nacional.Somente_Sefin_Nacional` (com vigência) e o roteamento da D-N33 |
| E0027, E0086, E0109, E0225 e E0531 | Importação de serviço: se o prestador está no exterior e o local da prestação é no Brasil, o emitente é o tomador ou o intermediário; sem CNPJ ou CPF do prestador, sem nome do tomador (quando o emitente é o tomador) e com `tribISSQN` = 1 | Regra de emissão sobre `Mov_Nfse_Dps.Tipo_Emitente` (2 ou 3). Estrutural do leiaute, sem parâmetro |
| E0653 a E0665 | Retenção do ISSQN proibida ou obrigatória conforme a vigência da regra municipal, o serviço e a exceção por CNPJ ou CPF | `Cad_Nfse_Retencao_Municipal` (pacote opcional do documento 34, D-N19), com início e fim de vigência |

O momento de execução de cada regra (emissor nacional ou ADN, DPS do prestador, do tomador ou por decisão judicial) está na aba "RN novas" da planilha, nas seis colunas de aplicação. As 71 regras vivas sem código estão na aba "RN sem código": o ERP as implementa, mas não consegue carregá-las em `Cad_Dfe_Codigo_Retorno` (D-N65). Os 478 códigos E vão para `Cad_Dfe_Codigo_Retorno` como carga inicial, **por versão do leiaute e com vigência** (o código sozinho não identifica a regra: 17 deles mudaram de sentido).

## 10. Eventos e recepção

Nada novo. A aba RN_RECEPCAO_DPS (17 linhas) só valida o certificado de transmissão (E1200 a E1209), a área de dados (E1225 e E1226) e o tipo de DF-e (E1228, E1229, E1235 e E1242). O texto das regras é igual ao do v1.01, tal como as abas EXPORTACAO_EMISSÃO_NFS-e (117 linhas) e MUN.INCID_INFO.SERV. (341 linhas), que comparei linha a linha depois de normalizar os espaços. O Anexo VI não traz aba de eventos; a NT 009 também não altera os eventos. A classificação de eventos do documento 34 (59 tipos) segue valendo.

## 11. Lacunas versus cobertura

Situação das 450 linhas do leiaute novo:

| Situação | Linhas | Significado |
|---|---|---|
| Coberto | 139 | O dicionário já tem onde gravar |
| Coberto por proposta do doc 34 | 142 | A entidade ou o campo existe como proposta do documento 34, ainda não consolidada |
| Derivado (não grava) | 19 | A nota calcula; o ERP não grava |
| Só no XML | 16 | Descrição, versão e assinatura devolvidas pelo ADN, guardadas com o XML |
| Lacuna nova | 35 | Falta lugar no dicionário e no documento 34 |
| Agrupador (sem dado próprio) | 96 | Grupo ou raiz, sem dado próprio |
| A confirmar | 3 | Falta confirmação da fonte ou do mapeamento |
| Total | 450 |  |

As 35 lacunas novas, por assunto:

| Assunto | Linhas | Destino proposto |
|---|---|---|
| Locação de imóveis (subitem 99.03) | 8 | `Mov_Nfse_Dps` (5 campos novos) e `Mov_Nfse_Unidade_Ajuste_Bc` |
| Locação de bens móveis (subitem 99.04.01) | 3 | `Mov_Nfse_Bem_Movel_Locado` |
| Condomínios (subitem 99.05) | 10 | `Mov_Nfse_Condominio_Cobranca`, `Mov_Nfse_Condominio_Desconto` e `Mov_Nfse_Dps` (data de vencimento) |
| Simples Nacional: IBS e CBS | 6 | `Mov_Nfse_Dps` (regime e atividade) e 15º tipo de `Mov_Apuracao_Tributo_Item_Complemento` |
| Comércio exterior | 4 | `Mov_Nfse_Comercio_Exterior` (3 campos) e `Mov_Nfse_Dps` (ajuste da base) |
| Atividade de evento | 1 | `Mov_Nfse_Atividade_Evento` |
| NFS-e de ajuste (valor de IBS e CBS a ajustar) | 2 | 16º tipo de `Mov_Apuracao_Tributo_Item_Complemento` |
| Retorno: versão da calculadora | 1 | `Mov_Nfse_Dps` |
| Total | 35 |  |

As três linhas a confirmar são `nDFSe` (número do DF-e no ambiente gerador, se vira `Mov_Documento_Fiscal.Nsu` ou outro campo), `CAEPF` do prestador (qual tipo de inscrição em `Cad_Participante_Inscricao`) e `tpRetPisCofins` (mapeamento do domínio 0 a 9 para as retenções em `Mov_Titulo_Retencao`). Um achado fora do leiaute: o dicionário não guarda **nenhum** dos indicadores oficiais das tabelas de CST e de classificação tributária (por exemplo `ind_gRed`, `ind_gDif`, `tpRBSN`, `ind_gEstornoCred`), e 24 linhas de regra da NFS-e citam `ind_gIBSCBS` (ou `ind_IBSCBS`) e `tpRBSN` (D-N62).

## 12. Entidades e campos propostos

Tudo abaixo é proposta. Nada entra no dicionário sem o seu "consolidar".

**Entidades novas** (as nove são nomes novos deste documento; a `Mov_Nfse_Ajuste_Bc_Documento` renomeia a `Mov_Nfse_Deducao_Documento` do P-9):

| Entidade | Tipo | Finalidade | Campos principais | Decisão |
|---|---|---|---|---|
| `Cad_Indicador_Operacao` | Entidade nova (catálogo com vigência) | Catálogo do indicador da operação (cIndOp) da NFS-e e dos demais documentos que usam o art. 11 da LC 214. Substitui o domínio indicador_operacao_nfse de Cad_Classe_Sistema. | ID_Indicador_Operacao; ID_Indicador_Operacao_Versao; Codigo (6); Tipo_Operacao; Caracteristica_Fornecimento; Local_Fornecimento; Dispositivo_Legal; Observacao; Aplica_Nfe; Aplica_Nfse; Aplica_Nfse_Via; ID_Criterio_Local_Operacao (→ Cad_Classe_Sistema, domínio criterio_local_operacao); Local_Incidencia_Ibs; Vigencia_Inicio; Vigencia_Fim; Motivo_Vigencia | D-N58 |
| `Cad_Nfse_Tipo_Ajuste_Bc` | Entidade nova (catálogo com vigência) | Catálogo dos tipos de ajuste de base de cálculo (tpAjusteBC) com a repercussão em ISSQN, IBS/CBS e receita bruta do Simples. | ID_Tipo_Ajuste_Bc; ID_Tipo_Ajuste_Bc_Versao; Codigo (até 3); Descricao; Reduz_Base_Issqn; Reduz_Base_Ibs_Cbs; Reduz_Receita_Bruta_Sn; Exige_Documento_Fiscal; Exige_Descricao; Referencia_Legal; Vigencia_Inicio; Vigencia_Fim; Motivo_Vigencia | D-N59 |
| `Mov_Nfse_Ajuste_Bc_Documento` | Entidade renomeada e unificada (era Mov_Nfse_Deducao_Documento no doc 34, P-9) | Documentos que justificam o ajuste da base de cálculo (até 1.000 por NFS-e): dedução do ISSQN e reembolso, repasse ou ressarcimento do IBS/CBS numa única linha. | ID_Ajuste_Documento; ID_Nfse_Dps; ID_Tipo_Ajuste_Bc; Descricao_Ajuste; Valor_Total_Documento; Valor_Ajuste_Aplicado; Data_Emissao_Documento; Data_Competencia_Documento; Tipo_Chave_Dfe; Descricao_Tipo_Chave_Dfe; Chave_Dfe; ID_Municipio_Documento_Fiscal; Numero_Documento_Fiscal; Descricao_Documento_Fiscal; Numero_Documento_Nao_Fiscal; Descricao_Documento_Nao_Fiscal; dados do fornecedor (documento, NIF, nome, endereço, telefone, e-mail) | D-N59 |
| `Mov_Nfse_Unidade_Imobiliaria` | Entidade nova | Unidades imobiliárias da operação de locação, cessão onerosa ou arrendamento (até 99 por NFS-e, mesmo município). | ID_Unidade_Nfse; ID_Nfse_Dps; ID_Imovel (→ Cad_Imovel); Codigo_Cib; Inscricao_Imobiliaria_Fiscal; ID_Local_Operacao (→ Cad_Local_Operacao, Tipo_Local = imovel) | D-N60 |
| `Mov_Nfse_Unidade_Ajuste_Bc` | Entidade nova | Parcelas que não integram a base do IBS/CBS na locação, por unidade (tributos, emolumento, condomínio, redutor social e outras). | ID_Unidade_Ajuste; ID_Unidade_Nfse; ID_Tipo_Parcela; Descricao_Parcela; Valor_Parcela | D-N60 |
| `Mov_Nfse_Bem_Movel_Locado` | Entidade nova | Bens móveis objeto de locação (subitem 99.04.01), até 1.000 por NFS-e. | ID_Bem_Locado; ID_Nfse_Dps; ID_Classificacao_Mercadoria (→ Cad_Classificacao_Mercadoria); Descricao_Bem; Quantidade | D-N60 |
| `Mov_Nfse_Condominio_Cobranca` | Entidade nova (condicional) | Cobranças de condomínio (subitem 99.05) e seu detalhamento, numa tabela com dois níveis (cobrança e detalhe). | ID_Cobranca; ID_Nfse_Dps; ID_Cobranca_Pai; Nivel {cobranca, detalhe}; ID_Tipo_Cobranca; ID_Tipo_Detalhe; Descricao_Cobranca; Valor_Cobranca | D-N61 |
| `Mov_Nfse_Condominio_Desconto` | Entidade nova (condicional) | Descontos concedidos nas cobranças de condomínio (até 10). | ID_Desconto; ID_Nfse_Dps; Tipo_Desconto {incondicionado, condicionado}; Valor_Desconto; Descricao_Desconto | D-N61 |
| `Cad_Nfse_Detalhe_Cobranca_Permitido` | Entidade nova (condicional, parâmetro com vigência) | Combinações permitidas entre tipo de cobrança e tipo de detalhamento do condomínio (a regra da nota do leiaute sobre tpDetCobranca). | ID_Detalhe_Permitido; ID_Tipo_Cobranca; ID_Tipo_Detalhe; Vigencia_Inicio; Vigencia_Fim; Motivo_Vigencia | D-N61 |

**Campos e valores novos em entidades já existentes ou propostas:**

| Entidade | Situação | Mudança | Por que | Decisão |
|---|---|---|---|---|
| `Cad_Cst` | existente | Campos novos: Indicador_Tributacao_Ibs_Cbs (ind_gIBSCBS), Indicador_Reducao (ind_gRed), Indicador_Diferimento (ind_gDif), Indicador_Transferencia_Credito (ind_gTransfCred) | Indicadores oficiais da tabela de CST do IBS/CBS (IT 2025.002 v1.70). As regras da NFS-e usam o ind_gIBSCBS para decidir a presença dos grupos de IBS/CBS (E1518, E1524, E1562, E0859, E0960 e outras); os demais indicadores vêm da mesma tabela oficial. | D-N62 |
| `Cad_Cclasstrib` | existente | Campos novos: Indicador_Estorno_Credito (ind_gEstornoCred), Indicador_Tributacao_Regular (ind_gTribRegular), Indicador_Credito_Presumido_Operacao (ind_gCredPresOper), Tipo_Receita_Bruta_Sn (tpRBSN), Tipo_Doacao (tpDoacao), Indicador_Duimp (ind_DUIMP) e as marcas de modelo (indNFe, indNFSe, indNFSeVia e outras) | O dicionário não guarda nenhum indicador oficial (zero ocorrências no modelo). tpRBSN decide vReceitaBrutaSN e gTribSN; ind_gEstornoCred decide o grupo de estorno; tpDoacao decide indDoacao. | D-N62 |
| `Cad_Servico_Tributacao_Nacional` | existente (doc 34 já propôs Regra_Local_Incidencia, Exige_Grupo_Obra e Exige_Grupo_Evento) | Campos novos: Exige_Grupo_Locacao (99.03), Exige_Grupo_Bens_Moveis (99.04.01), Exige_Grupo_Condominio (99.05), Somente_Sefin_Nacional, Permite_Ajuste_Bc_Simples. Códigos novos além dos sete do doc 34: 99.05 (condomínios) | Os campos são parâmetros com vigência (a entidade já tem). Somente_Sefin_Nacional atende E0309 e a D-N33. | D-N60 |
| `Cad_Servico_Tributacao_Nacional_Correlacao` | existente | ID_Indicador_Operacao passa a apontar para Cad_Indicador_Operacao; campo novo ID_Atividade_Simples (cAtvSN: 16.01 → 10; 99.04.01 → 11; 7.02 e 7.05 → 12 ou 13) | As regras de cAtvSN do Anexo ainda estão sem código (EXXX) e ligam o código de serviço à atividade do Simples. | D-N58 |
| `Mov_Nfse_Dps` | proposta do doc 34 (não existe no modelo) | Campos novos: Regime_Apuracao_Ibs_Cbs_Sn, ID_Atividade_Simples, Valor_Ajuste_Bc_Ibs_Cbs_Com_Ext, Percentual_Copropriedade, Valor_Total_Operacao_Imovel, Valor_Desconto_Incondicionado_Total, Valor_Desconto_Condicionado_Total, Data_Vencimento_Original, Versao_Calculadora_Ibs_Cbs. Renomeados: Percentual_Deducao → Percentual_Ajuste_Bc_Issqn; Valor_Deducao → Valor_Ajuste_Bc_Issqn | Soma-se aos 23 campos do P-8 do doc 34 e ao Indicador_Zfmalc da seção 5.1. | D-N60 e D-N64 |
| `Mov_Nfse_Comercio_Exterior` | proposta do doc 34 | Campos novos: Numero_Fatura, Valor_Fatura, Numero_Contrato_Cambio. Numero_Duimp (15) e Numero_Due (14) trocam nDI e nRE. O domínio de Modo_Prestacao ganha o valor 5 (consumo concomitante no país e no exterior) | O valor 5 exige emitir NFS-e regular para a parcela consumida no país, e informar em vServ só a parcela exportada ou importada. | D-N60 |
| `Mov_Nfse_Atividade_Evento` | proposta do doc 34 | Campo novo: ID_Municipio_Evento (→ Cad_Municipio) | Só nos subitens 12.13 e 17.10 e quando o local do evento difere do local da prestação. | D-N60 |
| `Mov_Apuracao_Tributo_Item_Complemento` | proposta do doc 34 (14 tipos) | Dois tipos novos no domínio: ibs_cbs_simples_nacional (15º) e valor_ajuste_ibs_cbs (16º) | O 15º guarda gTribSN (alíquota e valor de IBS e CBS pelo SN); o 16º guarda gIBSCBSAjuste das NFS-e de ajuste. O estorno de crédito (gEstornoCred) já era o tipo estorno_credito. | D-N63 e D-N64 |
| `Mov_Nota_Fiscal_Saida` | existente com proposta do doc 34 (P-1) | Finalidade ganha crédito (finNFSe = 1) e débito (finNFSe = 2); Tipo_Nota_Debito e Tipo_Nota_Credito aceitam, na NFS-e, só 01 a 06 e 01 e 05 | Os mesmos campos do P-1 servem à NF-e e à NFS-e; o subconjunto por modelo vira parâmetro em Cad_Dfe_Leiaute. | D-N63 |
| `Cad_Local_Operacao` | existente | Tipo_Local ganha o valor imovel (já proposto no doc 34); uso para o endereço de gUnidImob | Sem campo novo além do que o doc 34 propôs. | - |
| `Cad_Simples_Opcao` | proposta do doc 33 | Situacao ganha o valor pendente | Atende opSimpNac = 4 (optante pendente). | D-N64 |
| `Cad_Dfe_Leiaute` | proposta do doc 34 | **Pela D-N95 (11/10/2026), as duas datas passam para `Cad_Dfe_Parametro_Regra`; ficam aqui só a versão e a data de início.** Parâmetros novos com vigência: Data_Inicio_Obrigatoriedade_Ibs_Cbs_Nfse (01/10/2026), Data_Limite_Compartilhamento_Me_Epp (01/11/2026), versão do leiaute 1.04.01 e dos anexos (VI v1.04.01, VII v1.03.00) | As datas das RN E0855 e E0163 nunca ficam no código. | D-N64 |

Os mesmos dados, com a ligação e a origem de cada entidade, estão na aba "Entidades propostas" da planilha.

## 13. Pendências

Dúvidas das fontes e itens abertos. Nenhuma trava o desenho; todas têm tratamento provisório. A numeração Q-1 a Q-15 é deste documento.

Reli o PDF da NT 009 que chegou depois (arquivo `nt-009-se-cgnfse-v1-0-1.pdf`) e comparei com cada dúvida. Das 15, **nenhuma ficou resolvida só pela NT**, **5 são conflito entre NT e Anexo** e **10 seguem em aberto** (a NT não trata do assunto ou só o confirma). A coluna "O que a NT diz" mostra o que sustenta cada classificação.

| Nº | Dúvida | Onde aparece | Como tratei | Situação | O que a NT diz |
|---|---|---|---|---|---|
| Q-1 | Versões: a NT 009 cita o Anexo VI v1.04.00 e o Anexo VII v1.02.00; os arquivos recebidos são v1.04.01 e v1.03.00 | NT 009, seção 1, e nomes dos arquivos | Usei os arquivos recebidos. A sequência é coerente: a NT 007 citava Anexo VI v1.03.00 e Anexo VII v1.01.00, a NT 009 cita v1.04.00 e v1.02.00, e os arquivos de agora são uma revisão menor posterior. Nenhuma NT recebida cita a v1.04.01 nem a v1.03.00 | Conflito entre NT e Anexo | A NT só confirma os números que ela cita; não explica a revisão posterior |
| Q-2 | `gAjusteBCLocImoveis`: a NT diz 0-1000, o Anexo diz 0-10 por unidade | NT 009, seção 2.6, e aba LEIAUTE | Valeu o Anexo (10), que é a revisão mais nova. O limite fica em parâmetro, não no modelo | Conflito entre NT e Anexo | A NT escreve 0-1000 na tabela do grupo e não comenta o número |
| Q-3 | `vBC` do IBS/CBS: o Anexo soma `vAjusteBCIBSCBSComExt` (o nome sugere redução, e o sinal é positivo); a NT não cita o campo nem o termo na fórmula | NT 009, seção 2.3; aba LEIAUTE | Segui o Anexo. Pedir confirmação do sinal e do alcance | Conflito entre NT e Anexo | A fórmula da NT termina em `vISSQN`, sem o termo do comércio exterior |
| Q-4 | `vReceitaBrutaSN`: o asterisco limita `vCalcAjusteBCISSQN` ao tipo 9, mas o campo também soma o ajuste percentual; e o indicador `tpRBSN` não está no dicionário | NT 009, seção 2.4; aba LEIAUTE e regras sem código | Campo derivado; só o cálculo com os indicadores (D-N62) fecha | Em aberto | A NT traz a mesma fórmula e o mesmo asterisco; não explica o percentual nem cita `tpRBSN` |
| Q-5 | `gIBSCBSAjuste`: a NT e a matriz o põem em `IBSCBS/valores/trib/`; a aba LEIAUTE o põe em `IBSCBS/valores/trib/gIBSCBS/` | NT 009, seção 2.2, matriz e aba LEIAUTE | Segui a aba LEIAUTE | Conflito entre NT e Anexo | A NT dá o caminho sem `gIBSCBS` |
| Q-6 | Matriz de ajuste: 30 das 430 linhas usam caminhos antigos; as regras de ajuste estão tachadas (86 linhas) | Aba NFS-e_AJUSTE_LEIAUTE | Estrutura sim, tela não, até sair sem tachado | Em aberto | A NT explica o tachado (regras "em evolução") e a matriz como "norteador"; não fala dos caminhos antigos |
| Q-7 | **71 regras vivas sem código** (EXXX), sobretudo `vReceitaBrutaSN`, `cAtvSN`, `gTribSN`, condomínios e `gEstornoCred` | Aba RN DPS_NFS-e | Implementar a regra e não carregar em `Cad_Dfe_Codigo_Retorno` até o código sair | Em aberto | A NT não trata de códigos de erro |
| Q-8 | Erros de digitação: `vAjuteAplic` (NT) contra `vAjusteAplic` (Anexo); a descrição de `vDescCondTot` na NT diz "incondicionado"; `xTpDesconto` é 1-1 embora a nota fale de "só quando" | NT 009, seções 2.3 e 2.6; aba LEIAUTE | Segui o Anexo, que corrigiu os dois primeiros. A NT não traz o grupo `condominios`, então o terceiro fica sem confirmação | Conflito entre NT e Anexo | Os dois primeiros erros estão no texto da NT; o grupo de condomínios não consta dela |
| Q-9 | Mudanças do Anexo que a NT 009 não descreve: destinatário fora de `IBSCBS`, condomínios, comércio exterior (DUIMP, DUE, fatura, câmbio), `cMun` do evento. A de `tpRetPisCofins` está na NT 007 (07/02/2026) | Aba LEIAUTE; NT 009 e NT 007 | Aceitei como estão. O `tpRetPisCofins` e o `vRetCSLL` ficam explicados pela NT 007; os demais, não há como conferir a intenção | Em aberto | A NT 009 diz que complementa as NTs anteriores, mas não cita nenhum desses itens; a NT 007 só cobre PIS, COFINS e CSLL |
| Q-10 | Vigência: o tipo 9 é novo mas a tabela dá início em 01/01/2022; os tipos 101 a 199 começam em 01/01/2026, e o IBS/CBS só é obrigatório para competências de 01/10/2026 (E0855) | Aba AJUSTE_BC_REPERCUSSÃO e RN | Copiei as datas da tabela e guardo a obrigatoriedade à parte | Em aberto | A NT não traz datas de vigência dos tipos nem a E0855 |
| Q-11 | E0163 (compartilhamento de ME/EPP até 01/11/2026) coincide com a data de migração do Simples para o Emissor Nacional em São Paulo (D-N25 do documento 35). Não sei se há relação | Aba RN; documento 35 | Parâmetro com vigência, sem inferir | Em aberto | A NT não cita a regra nem a data |
| Q-12 | `regApIBSCBSSN` = 2 (CBS pelo SN, IBS regular): sem par no dicionário; minha hipótese é o excesso do sublimite estadual | NT 009, seção 2.4; documento 36 | Campo guarda o declarado; confirmar a hipótese | Em aberto | A NT confirma os três valores e os textos, sem dizer quando vale o 2 |
| Q-13 | Cronograma: a NT diz que será publicado; a E0855 fala em 01/10/2026 e hoje é 06/10/2026, mas não sei se o leiaute 1.04.01 está em produção | NT 009, seção 1 | Tudo atrás de vigência em `Cad_Dfe_Leiaute` | Em aberto | A NT (04/06/2026) diz que o cronograma sai "nas próximas semanas"; a única data dela é o CNPJ alfanumérico, a partir de julho de 2026 |
| Q-14 | `cIndOp`: 9 códigos sem marca de documento; o 030102 e o 050102 mudaram de significado sem aviso na NT | Anexo VII | Carga com marcas em "não" e vigência; conferir quando houver nota emitida com esses códigos | Em aberto | A NT só cita o Anexo VII (base: art. 11 da LC 214) e não comenta códigos |
| Q-15 | 17 códigos de erro comuns às duas versões carregam outra regra na v1.04.01 (E0031, E0034, E0060, E0124, E0125, E0449, E0455, E0460, E0462, E0464, E0470, E0474, E0476, E0901, E0910, E0940 e E1531) | Aba RN DPS_NFS-e, comparada com a v1.01 | Carga de `Cad_Dfe_Codigo_Retorno` por versão do leiaute; a aba RN alteradas da planilha traz o antes e o depois | Em aberto | A NT não trata de códigos de erro |

## 14. Decisões para Alberto

A numeração continua depois da D-N51 (NF-e ABI, documento 34) e pula a D-N52 a D-N57, que ficam reservadas para a NFCom. A leitura do PDF da NT 009 que chegou depois não mudou nenhuma recomendação nem criou decisão nova (não há D-N65A): o texto é o mesmo que já tinha sido usado.

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N58 | Indicador de operação (`cIndOp`) como catálogo próprio com vigência, `Cad_Indicador_Operacao`, carregado com os 40 códigos do Anexo VII, com as marcas por documento e o critério de local de incidência? Os 4 removidos ficam com fim de vigência | **Sim.** Substitui o domínio de `Cad_Classe_Sistema` e deixa o critério do local derivado do código |
| D-N59 | Ajuste de base de cálculo: uma entidade de documentos (`Mov_Nfse_Ajuste_Bc_Documento`, nome novo da do P-9) e um catálogo de tipos (`Cad_Nfse_Tipo_Ajuste_Bc`) com as três marcas e a vigência? Abandona a alternativa de duas entidades | **Sim.** O leiaute já fundiu os grupos; mantém os tipos 1, 3 e 4 como encerrados |
| D-N60 | Locação de imóveis, bens móveis e comércio exterior novo: desenhar agora (3 entidades e os campos de `Mov_Nfse_Dps`, `Mov_Nfse_Comercio_Exterior` e `Mov_Nfse_Atividade_Evento`) ou esperar o cronograma? A D-N8 (data de obrigatoriedade e limites da pessoa física) fica como está | Desenhar agora e ativar a emissão só com o cronograma. O leiaute existe, e o custo é de modelo, não de tela |
| D-N61 | Condomínios (subitem 99.05): a Mlegate ou algum cliente emite nota de condomínio? Se sim, aprova as três entidades condicionais | Não criar agora. Manter o desenho deste documento e criar só com cliente |
| D-N62 | Guardar os indicadores oficiais de CST e de classificação tributária (`ind_gRed`, `ind_gDif`, `ind_gTransfCred`, `tpRBSN`, `ind_gEstornoCred` e outros) em `Cad_Cst` e `Cad_Cclasstrib`, com vigência, a partir da IT 2025.002 v1.70? | **Sim.** 24 linhas de regra da NFS-e dependem de `ind_gIBSCBS` e `tpRBSN`; sem os indicadores o ERP não decide quais grupos de IBS/CBS informar nem a receita bruta do Simples |
| D-N63 | NFS-e de ajuste: reaproveitar `Finalidade`, `Tipo_Nota_Debito` e `Tipo_Nota_Credito` do P-1 (guardando o significado, não o dígito do XML) e o 16º tipo de complemento, sem entidade nova e sem tela até as regras saírem sem tachado? | Sim |
| D-N64 | Datas e Simples como parâmetro com vigência: E0855 (01/10/2026) e E0163 (01/11/2026) em `Cad_Dfe_Parametro_Regra`, com `Cad_Dfe_Leiaute` só com versão e data de início (D-N95, 11/10/2026); `opSimpNac` 4 como situação pendente em `Cad_Simples_Opcao`; `regApIBSCBSSN` em `Mov_Nfse_Dps`; 15º tipo de complemento para `gTribSN` | Sim, sem data nem código fixos no programa |
| D-N65 | Desenhar sobre o Anexo VI v1.04.01 apesar das divergências entre NT e Anexo (Q-1 a Q-9) e das 71 regras sem código? Em conflito, vale o Anexo. O código de erro passa a ser carregado por versão do leiaute (Q-15) | Sim. Registrar as dúvidas, perguntar ao Comitê Gestor o que for crítico (sinal de `vAjusteBCIBSCBSComExt`, `regApIBSCBSSN` = 2) e atualizar quando sair a v1.04.02 ou o cronograma |

**Posso consolidar?**

# Origem: documento 55

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Tabela do ISS fixo da SUP 2026 e API de Débitos CBS: Leitura e Cruzamento — Documento 55

*Dois materiais que Alberto enviou em 12/10/2026: o PDF "Sociedades Uniprofissionais: Base de cálculo e ISS a pagar (2026)" e a página do leiaute da API de Débitos CBS (`docs.receitafederal.gov.br/apuracao-cbs/debito.html`, com a lista de endereços de débitos, pagamentos e situação). Documento de proposta e controle: nada foi alterado no dicionário. O dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 13/10/2026: as decisões D-N130 e D-N131 (tabela do ISS fixo da SUP e API de Débitos da CBS), respondidas por Alberto, foram aplicadas no dicionário na revisão 5 (documento 58; 846 entidades). Os totais e as contagens deste documento valem para a data em que foi escrito; o que continua provisório está na seção 8 do documento 58.*

## 1. Resumo

**Tabela da SUP 2026.** Fecha a pendência P46-06 só em parte: traz os valores de 2026 e não a série desde 2004. A conta do próprio PDF confere (156 linhas: o ISS trimestral é a base mensal vezes a alíquota vezes 3, com diferença de no máximo 1 centavo). O ponto que muda o desenho: a faixa da tabela é de **quantidade de profissionais habilitados**, e não de receita, como o documento 46 supôs ao ler a página da Prefeitura. `Cad_Iss_Fixo_Tabela` não tem campos para isso. Proposta **D-N130** (seção 3).

**API de Débitos CBS (leiaute v1.1).** Confirma o desenho do espelho da CBS (`Mov_Cbs_Apuracao_Espelho_Conta`) quase por inteiro, com três lacunas: o domínio das origens do débito tem 13 códigos e o dicionário tem 8; três datas e o NI do consumidor não têm campo; e **não existe entidade para o tíquete** (o documento 36 dizia que cabia nos campos de controle da integração, mas o modelo não tem nenhum). Proposta **D-N131** (seção 5).

Somando os documentos 53, 54 e 55, a revisão 5 teria **842 entidades** (837 mais 5 novas) e 11 alteradas **sem** as decisões D-N106 a D-N117, que ainda não estão no dicionário (correção no documento 56, seção 2: com elas, o total passa de 20 alteradas).

## 2. A tabela da SUP 2026: o que o PDF traz

**Fonte.** O arquivo é a impressão de uma planilha ("Consolidado 2026 revisado atualizado fw 27_02_26.xlsx", impresso em 27/02/2026, com um autor pessoa física nas propriedades). O texto não identifica a Prefeitura nem cita lei ou portaria. Trato como **fonte secundária**: a carga entra provisória e o DUC ou o contador confirmam.

**Conteúdo.** 24 códigos de serviço do regime especial da sociedade uniprofissional, 156 linhas:

| Grupo | Códigos | Alíquota | Forma |
|---|---|---|---|
| Engenharia, agronomia, arquitetura e geologia | 01546\*, 01547, 01548, 01549, 01627\*, 01628, 01629 | 5% | 7 faixas de profissionais |
| Auditoria, contador e economistas | 03433, 03620, 03700 | 5% | 7 faixas |
| Advocacia, uso restrito | 03380 | 5% | Valor único por profissional |
| Saúde: medicina e biomedicina, análises clínicas, enfermagem, fisioterapia, fonoaudiologia, terapia ocupacional, obstetrícia, odontologia, ortóptica, próteses, psicologia, veterinária e zootecnia | 04111, 04154, 04359, 04430, 04502, 04553, 04677, 04731, 04901, 05096, 05142, 05410 | 2% | 7 faixas |
| Medicina, uso restrito | 04112 | 2% | Valor único por profissional |

\* Os códigos 01546 e 01627 aparecem como "encerrado em 31/12/2025", e as outras linhas dos mesmos grupos (01547 a 01549 e 01628, 01629) seguem vigentes.

As 7 faixas são de **profissionais habilitados**: até 5, de 6 a 10, de 11 a 20, de 21 a 30, de 31 a 50, de 51 a 100 e a partir de 101. A mesma base mensal vale para todos os códigos; só a alíquota muda.

| Faixa de profissionais | Base de cálculo mensal por profissional | ISS trimestral por profissional a 5% | ISS trimestral por profissional a 2% |
|---|---|---|---|
| Até 5 | R$ 2.413,62 | R$ 362,04 | R$ 144,81 |
| De 6 a 10 | R$ 6.048,39 | R$ 907,25 | R$ 362,90 |
| De 11 a 20 | R$ 12.096,79 | R$ 1.814,51 | R$ 725,80 |
| De 21 a 30 | R$ 24.193,60 | R$ 3.629,04 | R$ 1.451,61 |
| De 31 a 50 | R$ 36.290,39 | R$ 5.443,55 | R$ 2.177,42 |
| De 51 a 100 | R$ 48.387,19 | R$ 7.258,07 | R$ 2.903,23 |
| A partir de 101 | R$ 72.580,80 | R$ 10.887,12 | R$ 4.354,84 |
| Valor único (03380 e 04112) | R$ 2.656,48 | R$ 398,47 | R$ 159,38 |

**Conferência.** Li as 156 linhas por script. Em todas, o ISS trimestral é a base mensal vezes a alíquota vezes 3, com diferença de no máximo 1 centavo (algumas linhas parecem truncadas e não arredondadas, como R$ 159,38 contra 159,39). Isso mostra que o valor trimestral é **derivável** da base, e que a Prefeitura guarda os dois.

**Observação, sem conclusão.** As bases das faixas seguem a proporção de 1; 2,5; 5; 10; 15; 20 e 30 sobre cerca de R$ 2.419,36 (a primeira faixa mostra R$ 2.413,62, que é um pouco menor que esse valor). Pode ser um multiplicador legal por tamanho da sociedade. O cabeçalho diz "por profissional", e o dicionário já calcula `Valor_Devido` como quantidade de profissionais vezes o valor por profissional. **Pergunta para o contador, com o DUC aberto:** o valor da faixa multiplica a quantidade de profissionais, ou a faixa já é o total?

## 3. D-N130: a tabela do ISS fixo por faixa de profissionais

O que existe hoje em `Cad_Iss_Fixo_Tabela` (documento 46): município, serviço municipal, **faixa de receita** (inicial e final), valor por profissional, periodicidade, índice, ato legal, situação do dado e vigência. A tabela de São Paulo não usa receita. Proposta, sem entidade nova:

| Campo | Tipo | Regra |
|---|---|---|
| `Faixa_Profissionais_Inicial` | número, opcional | Primeira quantidade de profissionais da faixa (1, 6, 11, 21, 31, 51, 101) |
| `Faixa_Profissionais_Final` | número, opcional | Última quantidade da faixa; vazio na faixa aberta (a partir de 101) |
| `Base_Calculo_Mensal` | número, opcional | Base mensal por profissional da tabela (R$ 2.413,62 na primeira faixa) |
| `Aliquota` | número, opcional | 5 ou 2 |
| `Valor_Unico_Por_Profissional` | booleano | Verdadeiro nos códigos 03380 e 04112: sem faixa de profissionais |
| `Uso_Restrito` | booleano | Verdadeiro nos mesmos dois códigos; o PDF não explica o que significa (a perguntar ao contador) |

`Valor_Por_Profissional` continua sendo o valor trimestral, gravado como veio na tabela. `Faixa_Receita_Inicial` e `Faixa_Receita_Final` ficam vazios na carga de São Paulo; outros municípios podem usá-los. `ID_Servico_Municipal` passa a ser preenchido em São Paulo, porque o código define a alíquota e a linha. `Mov_Iss_Fixo_Apuracao` não muda: a apuração guarda a linha usada (`ID_Iss_Fixo_Tabela`), a quantidade do trimestre e o valor por profissional gravado.

**Carga.** 142 linhas vigentes de 01/01/2026 a 31/12/2026 (20 códigos com 7 faixas e os 2 de valor único), `Situacao_Dado` = provisório, `Indice_Reajuste` = IPCA, `Ato_Legal` = Lei 13.701/2003 e o arquivo de 27/02/2026. Os dois códigos encerrados (01546 e 01627) entram **só como código com fim de vigência em 31/12/2025**, sem as 14 linhas de valores de 2026, porque a tabela é de 2026 e eles acabaram antes (o motivo de o PDF ainda listar valores para eles fica para o contador).

**Continua faltando.** A série desde 2004 (só importa para períodos passados, se algum cliente precisar) e a tabela de 2027, que a Prefeitura reajusta por IPCA. A pendência P46-06 passa a pedir só isso.

## 4. A API de Débitos CBS: o que a página traz

Leiaute v1.1, endereço na versão 2 da API. Em resumo:

| Ponto | O que a página diz |
|---|---|
| Chamada | POST em `https://api.receitafederal.gov.br/apuracao-cbs/v2/debitos/{cnpj}` (produção) ou `.../apuracao-cbs-prr/v2/debitos/{cnpj}` (produção restrita); CNPJ base de 8 dígitos; cabeçalho `Authorization: Bearer <token>`; corpo com `urlRetorno` (HTTPS pública) |
| Resposta | HTTP 201 com `tiqueteSolicitacao` e `tEASegundos` (tempo estimado para atendimento, em segundos); erros 400, 401, 404 e 500 com `codigoErro` e `mensagemErro` |
| Retorno (webhook) | `tiqueteSolicitacao`, `urlAssinada` e `urlAssinadaExpiraEm`; o arquivo é um JSON |
| Janela | No máximo 8 dias; a primeira consulta devolve desde o dia 1º do mês corrente |
| Arquivo | `ni` (8), `niConsumidor`, `geradoEm`, e por período de apuração (`pa`, mm/aaaa) uma lista de débitos com `origem`, `documento`, `chave` (50), `emissao`, `registro`, `atualizacao` e o grupo `cbs` (`excedente`, `apurado`, `inexigivel`, `suspenso`, `extinto`, `saldoDevedor`, em número 18,2) |
| Origem (13 códigos) | 0 normal; 20, 21 e 22 devolução por PCONT, por RAD e por crédito; 30, 31 e 32 cancelamento de crédito, de RAD e de PCONT; 50 e 51 perecimento no transporte FOB e CIF; 52, 53 e 54 devolução do perecimento CIF por PCONT, por RAD e por crédito; 55 nota de crédito de multa e juros |
| Documento (13 códigos) | 55 NF-e, 57 CT-e, 62 NFCom, 63 BP-e, 64 GTV-e, 65 NFC-e, 66 NF3-e, 67 CT-e OS, 91 NFS-e, 92 NFS-e Via, 93 BP-e TM, 94 DERE, 97 CT-e Simplificado |
| Erro | Só um código de exemplo: APURACAO-001, "Parâmetros inválidos para processamento da solicitação." |

**Inconsistências da própria página** (o Swagger oficial continua em falta): o exemplo do webhook traz a `urlAssinada` malformada; a expiração do payload (26/08/2026) não bate com a embutida na URL (172.800 segundos, com data de 10/09/2026 no trecho final); `documento` aparece como "Tipo/Número" e o domínio só tem tipos; a cardinalidade do grupo `cbs` aparece como "3:7"; a página não define o token. Tratei o leiaute como fonte, e o que ela contradiz fica como pergunta.

**Os endereços que Alberto colou** conferem com `Cad_Autoridade_Fiscal_Servico` (que já tem os tipos `apuracao_cbs_debitos`, `apuracao_cbs_creditos`, `apuracao_cbs_pagamentos`, `apuracao_cbs_recolhimentos` e `apuracao_cbs_situacao`, e os campos `Limite_Diario_Aberturas` e `Janela_Maxima_Dias`). A lista traz débitos, pagamentos e a situação da solicitação (`.../v2/situacao/{tiqueteSolicitacao}`). **Não li** as páginas de pagamentos e da situação: a ferramenta de leitura só abre o endereço que aparece literalmente numa mensagem, e a de débitos foi a única que chegou assim. Se Alberto enviar os dois endereços, leio em seguida.

## 5. D-N131: o que falta no espelho e o controle do tíquete

### 5.1 Cruzamento com `Mov_Cbs_Apuracao_Espelho_Conta`

| Item do leiaute | Dicionário (revisão 4) | Lacuna |
|---|---|---|
| `pa` | `Mov_Cbs_Apuracao_Espelho.Periodo` | Nenhuma |
| `origem` (13 códigos) | `ID_Origem_Debito`, domínio `origem_debito_cbs` com 8 valores (`normal`, `devolucao_pcont`, `devolucao_rad`, `devolucao_credito`, `cancelamento`, `perecimento_transporte_fob`, `perecimento_transporte_cif`, `nota_credito_multa_juros`) | **O domínio é menor**: `cancelamento` é um só (a Receita separa 30, 31 e 32), e faltam as 3 devoluções do perecimento CIF (52, 53 e 54) |
| `documento` | `ID_Modelo_Documento` | Os códigos 91, 92, 93 e 94 são numeração da Plataforma, e a carga de `Cad_Modelo_Documento_Fiscal_Codigo` não os tem (confiro ao consolidar) |
| `chave` | `Chave_Documento` (50) | Nenhuma |
| `cbs.*` (6 valores) | `Valor_Cbs_Apurado`, `_Excedente`, `_Inexigivel`, `_Suspenso`, `_Extinto`, `_Saldo_Devedor` | Nenhuma |
| `emissao`, `registro`, `atualizacao` | Nenhum campo | **Faltam 3 datas e horas.** `atualizacao` é a base da leitura incremental e da conferência de "o que mudou" |
| `niConsumidor` | Nenhum campo | **Falta** o NI do consumidor (o adquirente do documento) |
| `ni` | `Mov_Cbs_Apuracao_Espelho.ID_Empresa` | Nenhuma |
| `tiqueteSolicitacao`, `tEASegundos`, `geradoEm`, `urlAssinada`, `urlAssinadaExpiraEm`, `codigoErro`, `mensagemErro` | Só `Cad_Autoridade_Fiscal_Credencial.Url_Retorno_Webhook` | **Falta a entidade do tíquete** (5.2) |

### 5.2 O que proponho

**(a) Domínio `origem_debito_cbs` com 13 valores**, o código numérico da Receita no campo `Codigo` de `Cad_Classe_Sistema` (que já existe): `normal` (0), `devolucao_pcont` (20), `devolucao_rad` (21), `devolucao_credito` (22), `cancelamento_credito` (30), `cancelamento_rad` (31), `cancelamento_pcont` (32), `perecimento_transporte_fob` (50), `perecimento_transporte_cif` (51), `devolucao_perecimento_cif_pcont` (52), `devolucao_perecimento_cif_rad` (53), `devolucao_perecimento_cif_credito` (54), `nota_credito_multa_juros` (55). O valor `cancelamento` sai (substituído pelos três).

**(b) Quatro campos novos em `Mov_Cbs_Apuracao_Espelho_Conta`, todos opcionais:** `Data_Hora_Emissao`, `Data_Hora_Registro` e `Data_Hora_Atualizacao_Receita` (data e hora), e `NI_Consumidor` (código até 14). Mais `ID_Cbs_Solicitacao` (referência à entidade abaixo, para saber de qual retorno veio cada linha).

**(c) Entidade nova `Mov_Cbs_Solicitacao`**, sem vigência, uma linha por tíquete:

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Cbs_Solicitacao` | identificador | Chave primária |
| `ID_Empresa` | referência (Cad_Empresa) | CNPJ base consultado |
| `ID_Autoridade_Fiscal_Servico` | referência | Qual consulta: débitos, créditos, pagamentos ou recolhimentos; leva o ambiente (produção restrita ou produção) |
| `ID_Credencial` | referência (Cad_Autoridade_Fiscal_Credencial) | Credencial e `urlRetorno` usadas |
| `Tiquete_Solicitacao` | código (até 100), único | `tiqueteSolicitacao` |
| `Data_Hora_Solicitacao` | data e hora | Quando o ERP abriu a consulta (conta o limite de 4 aberturas por dia) |
| `Tempo_Estimado_Segundos` | número, opcional | `tEASegundos` |
| `ID_Situacao` | referência (Cad_Classe_Sistema, domínio = situacao_solicitacao_cbs) | Domínio aberto: pendente, em processamento, concluída e erro, a confirmar com a página da situação, que não li |
| `Codigo_Erro` e `Mensagem_Erro` | código (até 30) e texto, opcionais | `codigoErro` e `mensagemErro` (APURACAO-001, por exemplo) |
| `Data_Hora_Geracao_Arquivo` | data e hora, opcional | `geradoEm` |
| `Url_Assinada_Expira_Em` | data e hora, opcional | `urlAssinadaExpiraEm`; **a URL assinada em si não é guardada** (é credencial temporária de download) |
| `Data_Hora_Download` | data e hora, opcional | Quando o ERP baixou o arquivo |
| `Hash_Arquivo` | código (até 64), opcional | Conferência do arquivo baixado |
| `Referencia_Arquivo_Bruto` | texto, opcional | Onde o JSON original fica guardado, para auditoria |

`Cad_Autoridade_Fiscal_Servico` já guarda o limite diário e a janela; nada muda lá. Isso **revisa a frase do documento 36** (seção 12.1) de que o controle do tíquete cabe nos campos da camada de integração: o modelo de 837 entidades não tem nenhum campo de tíquete, situação de solicitação ou erro de consulta assíncrona.

## 6. Impacto, perguntas e verificação

| Item | Quantidade |
|---|---|
| Entidades novas por D-N131 | 1: `Mov_Cbs_Solicitacao` |
| Entidades alteradas por D-N130 e D-N131 | 2: `Cad_Iss_Fixo_Tabela` e `Mov_Cbs_Apuracao_Espelho_Conta`; `Cad_Classe_Sistema` já está entre as alteradas do documento 53 (o domínio `origem_debito_cbs` muda de 8 para 13 valores) |
| Documentos 53, 54 e 55 somados (sem D-N106 a D-N117; ver documento 56) | 837 mais 5 novas (3 do documento 53, `Cad_Compensacao_Prejuizo_Parametro` e `Mov_Cbs_Solicitacao`) = **842**; **11 alteradas** (9 do documento 54 mais as 2 acima) |

| Id | Pergunta | Recomendação |
|---|---|---|
| D-N130 | Acrescentar à tabela do ISS fixo a faixa por profissionais, a base mensal, a alíquota e os dois indicadores, e carregar as 142 linhas de 2026 como provisórias? | Sim: a tabela de São Paulo não cabe na faixa de receita |
| D-N131 | Ampliar o domínio da origem do débito para 13 valores, acrescentar as 4 colunas e criar `Mov_Cbs_Solicitacao`? | Sim: o leiaute é fonte oficial e o limite de 4 aberturas por dia exige controle |

**Respostas de Alberto (12/10/2026):** D-N130 e D-N131 como propostos. Nada foi consolidado: o dicionário segue com 837 entidades e a revisão 5 (842 entidades e 11 alteradas só com D-N125 a D-N131; a contagem completa está no documento 56) espera o "consolidar" de Alberto.

**Para o contador (não para Alberto):** o valor da faixa multiplica a quantidade de profissionais? O que é "uso restrito" nos códigos 03380 e 04112? Por que o PDF lista valores de 2026 para os códigos encerrados em 31/12/2025?

**Fontes.** PDF da tabela da SUP (24 códigos e 156 linhas, lidas por texto e conferidas por script); página `apuracao-cbs/debito.html` lida em 12/10/2026 pela ferramenta de leitura de páginas (resumo do conteúdo, não o Swagger); lista de endereços colada por Alberto; `model.json` da revisão 4 (837 entidades), para o cruzamento.

**Conferido por mim.** A conta de todas as linhas da SUP; a ausência de campos de tíquete no modelo (busca em todos os campos); os campos de `Cad_Iss_Fixo_Tabela`, `Mov_Iss_Fixo_Apuracao`, `Mov_Cbs_Apuracao_Espelho_Conta` e `Cad_Autoridade_Fiscal_Servico`.

**Não verificado.** A origem oficial da tabela da SUP (o PDF não a identifica); se o valor da faixa multiplica a quantidade de profissionais; as páginas de pagamentos, créditos, recolhimentos e da situação da solicitação; o Swagger da API; a numeração 91 a 94 na carga de modelos de documento.

# Origem: documento 227

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência do Pacote da NFS-e Nacional, a NFS-e Via, o ADN v1.1 e a NT 2020.005 da NF-e — Documento 227

*Você enviou o pacote da NFS-e Nacional (oito manuais, os anexos A a V, dois pacotes de schemas), os schemas da NFS-e Via e a Nota Técnica 2020.005 da NF-e, sem texto, e escolheu o "documento 227 completo". Conferi tudo contra o dicionário (revisão 46) e contra os documentos 34 e 41. **O achado principal é a NFS-e Via**, que o documento 34 deixou fora do escopo e agora tem schema; o resto confirma o que já estava desenhado, com uma mudança real no ADN (consulta por procuração). **Situação em 16/11/2026: aplicado na revisão 47** (documento 229, D-N597), depois das suas respostas (Q227-1 a Q227-5, D-N595) e do "consolidar". O texto abaixo é o desenho como foi proposto; a revisão 3, logo abaixo, traz o que a consolidação corrigiu.*

Mlegate · Alberto Beyeler · Novembro de 2026

**Revisão 2 (16/11/2026): leitura da NT 010.** Depois de aprovar as Q227-1 a Q227-5 (D-N595) você pediu "ler o NT 010". A NT 010 não estava no ambiente, então li a versão oficial publicada no portal da NFS-e do Comitê Gestor (SE/CGNFS-e nº 010, versão 1.00, de **11/09/2026**) e o **Manual para Emissão da NFS-e Via v1.0**. **A NT 010 é curta: traz só duas mudanças**, o código 6 ("Sem cobrança") em `modPagamento` (leiaute da NFS-e Via v1.01) e o leiaute do evento de **manifestação do adquirente**. Os dois confirmam o que o schema já dizia (domínio de `modPagamento` com 6 valores, os 9 motivos de rejeição, `xMotivoRejeita` de 15 a 55 caracteres), **não mudam o desenho aprovado** e respondem em parte ao limite da seção 9. O que ainda falta (como o adquirente recebe a nota, prazos, tributação, chave, cronograma, erros) está em documentos que **não** li: Manual v1.02, Anexo IV (planilha de leiautes e regras) e os guias de API. Ver a seção 3.6.

**Revisão 3 (16/11/2026): consolidação.** Ao aplicar o desenho na revisão 47 conferi quatro afirmações deste documento e três estavam imprecisas: (1) **não há linha nova de `Cad_Modelo_Documento_Fiscal`**: o modelo `NFSE_VIA` já entrou na `Carga45`; os eventos da `Carga47` usam esse modelo; (2) **`Cad_Cclasstrib_Modelo` não trazia "fora do escopo"**: só `Aplica_Nfse_Via` em `Cad_Indicador_Operacao` trazia, e o texto saiu; (3) os **15 códigos do ADN** tiveram o texto oficial lido no Manual v1.1 (estava no ambiente); o **E2243** diz "o CNPJ informado na consulta deve ter o mesmo CNPJ base", o que **não** é a "outra raiz" que a seção 4 escreveu e não combina com a consulta mediante procuração do mesmo manual (a dúvida virou a Q228-2); (4) o motivo do cancelamento (2, serviço não prestado) e o da substituição (1, erro na emissão) vêm do schema, e os eventos levam assinatura. O valor "recibo de passagem veicular" em `Origem_Dados_Entrada` (seção 3.6) **não foi aplicado**: não foi aprovado (Q229-2). A Q227-4 ficou como a seção 5 a descreveu: os 8 campos foram buscados por nome no modelo e nenhum existia.

## 1. Resumo

| Fonte | O que traz | Efeito no dicionário |
|---|---|---|
| **Schemas da NFS-e Via v1.01** (zip "atualizado": NFSeVia, EventoVia, ProcNFSeVia, ProcEventoVia e três tipos) | Documento de passagem em via com pedágio: 21 campos próprios (placa, categoria do veículo, sentido, praça, quilometragem, modalidade de passagem e de pagamento), valores fixos de serviço e quatro eventos (cancelamento, cancelamento por substituição, manifestação do adquirente com aceite e com rejeição) | **Novo.** Proponho desenhar só o lado do adquirente: 1 entidade, 3 domínios, 4 tipos de evento e 11 motivos (Q227-1 e Q227-3) |
| **Manual do ADN v1.1** (03/11/2026) | O `GET /DFe/{NSU}` ganha a consulta do próprio contribuinte, por CNPJ do mesmo CNPJ base e **mediante procuração**; resposta com `TipoConsulta`; erros E2243 a E2247 | **Lacuna real:** `Mov_Dfe_Distribuicao` não guarda de quem é a consulta nem a procuração (Q227-2) |
| **NT 2020.005 v1.20** (06/2021) | Campos que a NF-e 4.00 já tem: `cBarra`, `cBarraTrib`, ICMS-ST desonerado, FCP diferido e efetivo, `indSomaPISST` e `indSomaCOFINSST` | Não achei no dicionário (Q227-4); falta confirmar contra a planilha do documento 34, que não está neste ambiente |
| **XSD da NFS-e Nacional v1.01 (09/02/2026)** e Anexos I a V | Mesmo conteúdo que o documento 41 já analisou; o pacote de 09/02 é o **antigo**, superado pelo de 27/07/2026 | Nada muda. As dúvidas Q-1 a Q-15 do documento 41 continuam abertas (Q227-5) |
| **NT 2013/005 v1.10 e v1.22** (reenvio) | `pot` do `veicProd` só em CV | Fecha a C258 com fonte oficial do layout 3.10 (seção 6) |
| Demais manuais | Versões já conhecidas ou cópias idênticas (seção 2) | Nada |

## 2. Fontes lidas

| Arquivo | Versão e data | Situação |
|---|---|---|
| `schemas_v1-01_atualizado.zip` | NFS-e Via v1.01; 8 XSD | **Novo.** Não existe no pacote de 09/02 nem no de 27/07 |
| `nfse-esquemas_xsd-v1-01-20260209.zip` | NFS-e Nacional v1.01 de 09/02/2026 (pastas 1.00 e 1.01) | **Antigo**: `TSCNPJ` só aceita `[0-9]{14}` e a série da DPS tem o padrão quebrado. O de 27/07/2026 (documento 41, revisão 2) corrige os dois |
| Anexo I (DPS e NFS-e) | v1.01, 09/02/2026 | 416 linhas de leiaute e 428 códigos de regra: **os mesmos números** do documento 41 |
| Anexo II (pedido de registro de evento) | v1.01, 22/01/2026 | 16 tipos de evento da NFS-e |
| Anexos III (CNC), IV (ADN), V (painel municipal) | v1.00, 16/12/2025 | Sem mudança. O Anexo IV traz os erros E2215, E2230, E2240 e E2241, mas **não** os E2243 a E2247 |
| Anexo A (municípios e países), B (NBS e lista nacional), C (cIndOp) | v1.00 de 10/12/2025; v1.01 de 22/01/2026; v1.01 | O Anexo C tem **26 códigos** de seis dígitos, os mesmos do documento 41 |
| Manual do ADN | **v1.1, 03/11/2026**; o arquivo sem versão no nome é a v1.0 de 12/02/2026 | **v1.1 é nova**: ver seção 4 |
| Manual dos Contribuintes (Emissor Público Nacional) v1.2 e Manual dos Municípios (Emissor Público e CNC) v1.2 | v1.0 de 17/03/2025 e 25/03/2025, com revisões de outubro de 2025 | Já conhecidos |
| Manual da emissão por decisão administrativa ou judicial | v1.0, 26/01/2026; **enviado duas vezes** (mesmo hash) | A nota sai com `cStat` 102 e o contribuinte envia a NFS-e completa. `Mov_Nfse_Decisao` já cobre a decisão cadastrada pelo município; não conferi campo a campo |
| NT 2020.005 (regras de validação da NF-e) | v1.20, 06/2021 | Seção 5 |
| NT 2013/005 | v1.10 (2014) e v1.22 (2015); a v1.22 já era conhecida (mesmo hash) | Seção 6 |

**A NT 010 e o manual da NFS-e Via não estavam neste ambiente** na primeira versão deste documento; a revisão 2 (16/11/2026) os leu no portal oficial (seção 3.6). O que continua de fora: o guia de manifestação do adquirente citado no documento 41, o Manual v1.02, o Anexo IV e os guias de API.

## 3. NFS-e Via

### 3.1 O que o schema diz

A NFS-e Via é o documento da **exploração de via**: a concessionária emite uma nota por passagem do veículo em uma praça de pedágio. O schema é bem menor que o da NFS-e Nacional: um fornecedor (a concessionária), um serviço e um bloco de valores.

| Grupo | O que guarda |
|---|---|
| Cabeçalho (`infNFSeVia`) | Ambiente, versão da aplicação, situação `cStat` (100 NFS-e Via, 101 substituição, 102 decisão judicial), data da emissão, data da competência (a passagem), `subst` (chave substituída, motivo 03, 04, 06, 07 ou 99) |
| `fornec` | CNPJ (alfanumérico), nome, município do fornecedor |
| `serv` | Local da operação (o **trecho**), a **praça** (código, nome, quilometragem, município), número (13 dígitos) e série (3), e o grupo `explVia` |
| `explVia` | Categoria do veículo (00 a 12 e 99), **sentido** (0 a 359 graus), **placa**, **código de acesso** de 17 caracteres, modalidade de passagem (1 a 5), código do contrato (4) e informação complementar |
| `valores` | Valor do serviço, **modalidade de pagamento** (1 a 6), descontos, ISSQN (base, alíquota, valor), PIS e COFINS e **IBS e CBS** (base, líquido, total, IBS da UF e do município, CBS) |

No schema atual o código de tributação nacional (`220101`), a NBS (`106042100`), o CST do IBS e da CBS (`000`), a classificação (`000002`) e o indicador da operação (`080101`) são **valores fixos**. Eu não interpretei o significado tributário deles: a pergunta vai ao contador (C362).

Os eventos são quatro: `101101` cancelamento (motivo 2), `105102` cancelamento por substituição (motivo 1 e chave da nota substituta), `203202` manifestação do adquirente **com aceite** e `203204` manifestação **com rejeição**. As duas manifestações trazem o tipo de identificação (CPF ou CNPJ), o documento e o nome do adquirente, e a rejeição leva um dos nove códigos (1 a 8 e 99: duplicidade, não ocorrência da passagem, data da passagem etc.).

### 3.2 O que o dicionário já cobre

O dicionário tem a base pronta, porque a NFS-e Via segue o mesmo padrão das demais notas de entrada: `Mov_Documento_Fiscal` (chave de 50 posições, protocolo, substituição, XML), `Cad_Modelo_Documento_Fiscal` (uma linha por modelo), `Cad_Dfe_Evento_Tipo` e `Cad_Dfe_Evento_Motivo` (eventos e motivos com vigência), `Mov_Dfe_Evento` (já tem `Documento_Autor`, `Indicador_Aceite`, `Codigo_Motivo` e `Justificativa`), `Cad_Veiculo_Transporte` (a placa é a identidade) e `Mov_Apuracao_Tributo_Item` (ISSQN, PIS, COFINS, IBS e CBS do item). O dicionário já tinha o valor "NFS-e Via" nas marcas por modelo da classificação tributária (`Cad_Cclasstrib_Modelo`) e `Aplica_Nfse_Via` em `Cad_Indicador_Operacao`, ambos marcados "fora do escopo".

### 3.3 O que falta

A passagem em si: placa, categoria, sentido, praça, trecho, modalidades e código de acesso não têm campo. Proponho **uma entidade de extensão** do documento fiscal, sem repetir o que o documento já tem.

**`Mov_Nfse_Via_Passagem`** (vigência: não): a passagem informada pela concessionária, uma por NFS-e Via.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| `ID_Nfse_Via_Passagem` | identificador | |
| `ID_Documento_Fiscal` | referência (`Mov_Documento_Fiscal`) | A NFS-e Via. O número (13 dígitos), a série (3), a chave e o protocolo ficam no documento fiscal |
| `ID_Veiculo_Transporte` | referência (`Cad_Veiculo_Transporte`, opcional) | Veículo da empresa, achado pela placa; vazio quando a placa não é de veículo cadastrado. É o que permite apropriar o pedágio por veículo e por ativo |
| `Placa` | código (até 10) | `explVia/placa`, como informada |
| `ID_Categoria_Veiculo` | referência (`Cad_Classe_Sistema`, domínio = `categoria_veiculo_via`) | `categVeic`: 00 a 12 e 99 |
| `Sentido_Graus` | número | `sentido`: ângulo a partir do norte, 0 a 359 |
| `Codigo_Acesso_Pedagio` | código (17) | `codAcessoPed`: identifica a nota para o adquirente |
| `ID_Modalidade_Passagem` | referência (`Cad_Classe_Sistema`, domínio = `modalidade_passagem_via`) | `modPassagem`: 1 fluxo livre, 2 manual, 3 automático, 4 semiautomático, 5 outros |
| `ID_Modalidade_Pagamento` | referência (`Cad_Classe_Sistema`, domínio = `modalidade_pagamento_via`) | `modPagamento`: 1 débito, 2 crédito, 3 dinheiro, 4 eletrônico, 5 posterior, 6 sem cobrança |
| `Codigo_Contrato` | código (4) | `codContrato` |
| `Codigo_Praca` | código (7) | `cPracaEmi` |
| `Nome_Praca` | texto (150) | `xPracaEmi` |
| `Km_Praca` | número | `kmPracaEmi`, até 6 decimais |
| `ID_Municipio_Praca` | referência (`Cad_Municipio`) | `cLocEmi`: município da praça |
| `ID_Municipio_Trecho` | referência (`Cad_Municipio`) | `cLocOper`: local da operação, que para a exploração de via é o trecho da concessão |
| `Nome_Trecho` | texto (150) | `xLocOper`: nome do trecho no cadastro da concessionária |
| `Data_Hora_Passagem` | data e hora | `dhCompet` |
| `Situacao_Via` | enumeração {normal, substituicao, decisao_judicial} | `cStat` 100, 101 e 102 |
| `Informacao_Complementar` | texto, opcional | `xInfComp`, até 2.000 posições |
| `Codigo_Motivo_Substituicao` | código (2), opcional | `subst/cMotivo`: 03, 04, 06, 07 ou 99 |
| `Descricao_Motivo_Substituicao` | texto (255), opcional | `subst/xMotivo`; obrigatório no motivo 99 |

São **21 campos e 7 referências** (3 genéricas para `Cad_Classe_Sistema` e 4 diretas). Os valores de ISSQN, PIS, COFINS, IBS e CBS entram pelo item do documento fiscal e pela apuração do item, sem entidade nova; o CNPJ da concessionária vira o `ID_Participante_Emitente` do documento.

**Domínios novos (3):** `categoria_veiculo_via` (14 valores), `modalidade_passagem_via` (5) e `modalidade_pagamento_via` (6).

### 3.4 Eventos

Sem entidade nova. Entram como **cargas**: 1 linha em `Cad_Modelo_Documento_Fiscal` (NFS-e Via; **não li número de modelo oficial**, então o código fica provisório), 4 linhas em `Cad_Dfe_Evento_Tipo` (101101, 105102, 203202, 203204) e 11 linhas em `Cad_Dfe_Evento_Motivo` (cancelamento: 1; substituição: 1; rejeição: 9). Falta um campo: `Mov_Dfe_Evento` tem o documento do autor, mas não o **nome ou razão social** que a manifestação leva (`xRazaoSocial`, 2 a 60 caracteres): `Nome_Autor_Informado`, texto (60), opcional. O tipo de identificação (CPF ou CNPJ) se deduz do tamanho do documento.

### 3.5 Escopo que proponho

Só o **lado do adquirente**: receber a NFS-e Via, manifestar aceite ou rejeição, apropriar o custo por veículo e tomar o crédito do IBS e da CBS se o contador disser que cabe (C362). **Emitir** NFS-e Via (o papel da concessionária) fica fora, como no documento 34. Se algum cliente da Mlegate for concessionária, é um documento próprio.

### 3.6 O que a NT 010 e o manual dizem (revisão 2)

**NT 010 (SE/CGNFS-e, v1.00, 11/09/2026).** Duas atualizações: (a) o leiaute da NFS-e Via passa a **v1.01** com o valor 6 ("sem cobrança") em `modPagamento`, o mesmo que o schema já tem; (b) o leiaute do evento de **manifestação do adquirente** (códigos 203202, aceite, e 203204, rejeição, grupos mutuamente excludentes). O evento leva o tipo de identificação, o CPF ou CNPJ e o nome ou razão social do adquirente (2 a 60 caracteres); a rejeição leva o motivo (1 a 8 e 99) e uma explicação opcional de 15 a 55 caracteres. A nota cita o Manual para Emissão da NFS-e Via v1.02 e a planilha de leiautes e regras "LeiautesRN_ADN-SNNFSeVia_V1.00.04" (Anexo IV), que não li. **Não traz** prazos, quem pode manifestar, efeito da falta de manifestação, regras de validação, erros, cronograma, chave nem tributação.

**Os nove motivos de rejeição** (para a carga de `Cad_Dfe_Evento_Motivo`): 1 NFS-e Via em duplicidade; 2 não ocorrência da passagem do veículo; 3 data da passagem do veículo; 4 categoria do veículo; 5 placa do veículo; 6 valor do serviço; 7 modo de pagamento; 8 valor das deduções; 99 outros.

**Pequenas diferenças entre a NT 010 e o schema** (valem para a carga e para o desenho): a NT descreve o valor 1 de `modPagamento` como "débito **ou pix**" e o schema só como "débito" (a carga leva o texto da NT, com a nota da diferença); o código de motivo da rejeição chama-se `cMotivo` na NT e `cCodMotivoRejeicao` no schema (o dicionário usa `Codigo_Motivo`, sem efeito); `verAplic` do evento é opcional na NT (0-1) e obrigatório no schema (o ERP preenche sempre); o texto da NT tem erros de digitação evidentes ("CNPF", "Manifestaçao") e o tamanho de `CNPJCPF` escrito de dois jeitos (11 ou 14 no aceite, 11 a 14 na rejeição; o schema aceita CPF de 11 ou CNPJ alfanumérico de 14).

**Manual para Emissão da NFS-e Via v1.0** (guia do Portal de Gestão; a versão não tem data). Quem emite é a **concessionária de rodovia** (serviço 220101), com acesso restrito às cadastradas pelo Comitê Gestor. O manual **não define o adquirente**: fala em "usuário" e "tomador do serviço". O usuário recebe um **Recibo de Passagem Veicular (RPV)**, que **não é documento fiscal**, com os dados da passagem (data e hora, via, sentido, praça com código, município e quilômetro, série por equipamento e pista, modalidade da passagem, placa, categoria, número de eixos, valor pago e forma de pagamento, alíquotas e valores de ISS, CBS e IBS) e o link da **consulta pública** do DANFS-e Via, com a chave, por QR code ou endereço. O RPV diz que a **manifestação do tomador** no ambiente da NFS-e Via "pode gerar direito a crédito de impostos, conforme a lei", sem citar a norma. O manual não menciona API para o adquirente, consulta por placa nem distribuição por NSU, e não traz prazos, chave, valores fixos nem erros. A concessionária cadastra no portal o trecho (extensão em km), as praças (localização em km e município) e os municípios de abrangência com a extensão e a alíquota de cada um.

**Efeito no desenho aprovado:** nenhum campo muda. Dois reflexos: (1) como a única entrada documentada para o adquirente é o **RPV com a chave e a consulta pública**, `Origem_Dados_Entrada` de `Mov_Documento_Fiscal` (que já existe) recebe o valor "recibo de passagem veicular" quando o ERP registrar a nota pela chave lida do QR code; **proponho como leitura minha**, a confirmar quando o Manual v1.02 e o Anexo IV chegarem; (2) o RPV traz **número de eixos** e **nome da via**, que o schema da NFS-e Via não tem; não crio campo para eles, porque o dado fiscal é o do XML.

## 4. ADN v1.1: consulta por procuração

A v1.1 do manual (03/11/2026) reescreve o item `GET /DFe/{NSU}` e acrescenta o item 1.1.2 (mensagens de erro). A v1.0 de 12/02/2026 não tinha nem a consulta por procuração nem a lista de erros.

| Tipo de consulta | Como o ADN autoriza | `TipoConsulta` na resposta |
|---|---|---|
| Do próprio contribuinte | Sem `cnpjConsulta` nem `cpfConsulta`: devolve os documentos do titular do certificado | `InscricaoCertificado` |
| Mesmo CNPJ base | `cnpjConsulta` com 14 dígitos e os 8 primeiros iguais aos do certificado: sem procuração | `CnpjBase` |
| Mediante procuração | CNPJ de outra raiz ou CPF diferente do certificado: a inscrição consultada outorga procuração ao titular do certificado, **cadastrada no Portal de Serviços da Receita** | `Procuracao` |

Erros novos: **E2243** (CNPJ de outra raiz), **E2244** (CNPJ e CPF juntos), **E2245** (sem procuração: "Não há procuração da inscrição {0} para a inscrição {1}"), **E2246** e **E2247** (dígito verificador). A lista inclui também E2210 a E2214, E2220, E2230, E2240, E2241 e E999.

**Efeito:** o ERP de um escritório ou de um grupo com mais de uma raiz de CNPJ consulta documentos de outra inscrição. `Mov_Dfe_Distribuicao` tem o último NSU, o modo e o período, mas **não guarda de quem é a consulta, o tipo de autorização nem a procuração**. Sem isso o NSU de duas inscrições se mistura na mesma linha. Proponho 3 campos em `Mov_Dfe_Distribuicao`: `Documento_Consulta` (código até 14, opcional; vazio = próprio contribuinte), `Tipo_Consulta` (enumeração {inscricao_certificado, cnpj_base, procuracao}, opcional) e `ID_Procuracao` (referência `Cad_Procuracao`, opcional, o mesmo cadastro que o Integra Contador já usa). A carga de `Cad_Dfe_Codigo_Retorno` ganha os 15 códigos da seção 1.1.2 do manual (os que ainda não estiverem lá; **não conferi quais já foram carregados**).

## 5. NT 2020.005 (regras de validação da NF-e, v1.20)

A nota (junho de 2021) cria campos e regras para a NF-e 4.00. Os campos já estão no layout que o documento 34 conferiu (923 campos); a diferença é que **não achei por nome nenhum deles no dicionário (revisão 46)**:

| Campo | O que é | Onde caberia |
|---|---|---|
| `cBarra` e `cBarraTrib` (I03a e I12a) | Código de barras diferente do GTIN, da unidade comercial e da tributável (3 a 30 caracteres, sem validação) | `Mov_Nota_Fiscal_Saida_Item`: hoje só `Gtin` e `Gtin_Tributavel` |
| `vICMSSTDeson` e `motDesICMSST` (N33a e N33b) | Valor e motivo do ICMS-ST desonerado, nos grupos 10, 70 e 90 | `Mov_Apuracao_Tributo_Item`: tem `Valor_Desonerado` e `ID_Motivo_Desoneracao_Icms`, **só do ICMS próprio** |
| `pFCPDif`, `vFCPDif` e `vFCPEfet` (N17d a N17f) | FCP diferido (grupo 51): percentual, valor diferido e valor efetivo | `Mov_Apuracao_Tributo_Item`: sem campo de diferimento do FCP |
| `indSomaPISST` e `indSomaCOFINSST` (R07 e T07) | Se o PIS-ST e a COFINS-ST compõem o total da nota | Nenhum; entram na fórmula do total (W16) |

A mesma nota troca `cAgreg` para alfanumérico (o dicionário já tem `Codigo_Agregacao` como código de até 20, sem tipo numérico) e torna a UF da placa opcional (`ID_Estado_Placa` já é opcional). As regras de validação (rejeições novas) vão para `Cad_Dfe_Parametro_Regra` quando a emissão da NF-e for desenhada; **não as comparei uma a uma**.

Proposta (Q227-4): 8 campos novos: 2 em `Mov_Nota_Fiscal_Saida_Item` (`Codigo_Barras_Comercial` e `Codigo_Barras_Tributavel`, código de 3 a 30, opcionais) e 6 em `Mov_Apuracao_Tributo_Item` (`Valor_Desonerado_St`, `ID_Motivo_Desoneracao_St`, `Percentual_Fcp_Diferido`, `Valor_Fcp_Diferido`, `Valor_Fcp_Efetivo` e `Compoe_Total_Documento`, booleano opcional para PIS-ST e COFINS-ST). **Confirmar antes contra a planilha do documento 34**, porque ela pode já ter esses campos nas 37 lacunas ou nos 55 "a confirmar" da área do ICMS.

## 6. C258: a potência do veículo em kW

O reenvio da NT 2013/005 (v1.10, de 2014, e v1.22, de 2015; layout 3.10) fecha a C258 com fonte oficial: o campo J06 `pot` é "Potência Motor (CV)", "potência máxima do motor do veículo em cavalo vapor (CV)", de 1 a 4 caracteres, ocorrência 1-1. A tabela do `veicProd` (J01 a J17) é igual nas duas versões, e não há "kW" em nenhuma delas nem no Manual da NF-e. **O dicionário não muda** (`Veiculo_Potencia_Cv`). Limite: é o layout 3.10; **o XSD e o leiaute vigentes não foram lidos**, porque o site da Receita bloqueia a consulta automática. Isto complementa a seção 4 do documento 226.

## 7. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| Q227-1 | Desenhar a NFS-e Via só do lado do adquirente, com `Mov_Nfse_Via_Passagem` (21 campos, seção 3.3), os 3 domínios novos e a carga do modelo, tirando "fora do escopo" de `Aplica_Nfse_Via` e das marcas por modelo? | **Sim**, desenho provisório: tem só o schema, sem a NT 010 nem o guia de manifestação |
| Q227-2 | Acrescentar a `Mov_Dfe_Distribuicao` os campos `Documento_Consulta`, `Tipo_Consulta` e `ID_Procuracao`, e carregar os códigos de retorno E2243 a E2247 do ADN v1.1? | **Sim.** Sem eles o NSU de duas inscrições se mistura |
| Q227-3 | Carregar os 4 eventos da NFS-e Via (101101, 105102, 203202, 203204) e os 11 motivos, e criar `Nome_Autor_Informado` em `Mov_Dfe_Evento` para o nome da manifestação? | **Sim**, junto com a Q227-1 |
| Q227-4 | Abrir os 8 campos da NT 2020.005 (código de barras, ICMS-ST desonerado, FCP diferido e efetivo, composição do total pelo PIS-ST e COFINS-ST)? | **Sim**, depois de eu conferir contra a planilha do documento 34 (que preciso que você reenvie, se quiser que eu confirme agora) |
| Q227-5 | Mandar ao Comitê Gestor da NFS-e as dúvidas críticas do documento 41 (Q-3, sinal de `vAjusteBCIBSCBSComExt`; Q-5, caminho de `gIBSCBSAjuste`; `regApIBSCBSSN` = 2), já que este pacote não resolve nenhuma das Q-1 a Q-15? | **Sim**; redijo o texto, o envio é seu |

Para o contador entra uma pergunta nova no documento 188, a **C362**: na NFS-e Via o IBS e a CBS vêm com CST `000`, classificação `000002` e indicador `080101` fixos; o adquirente (empresa com frota) toma crédito de IBS e CBS do pedágio, e com que condição (uso e consumo, atividade, veículo)?

**Contagens se tudo for aprovado** (somar à revisão 46; a Q226 do documento 226, se também aprovada, soma mais 1 entidade, 9 campos, 5 referências e 1 domínio): entidades 1.239 para 1.240; campos 14.365 para 14.398 (+21, +3, +1, +8); referências 3.682 para 3.691 (+7, +1, +1); domínios 370 para 373; tabelas do DDL 1.505 para 1.506.

## 8. Como será aplicado e conferido

Quando você escrever "consolidar" (revisão 47): aplico o que aprovar pelo mesmo mecanismo das revisões anteriores, regero a extração, a normalização, a auditoria, o DDL (PostgreSQL 16 e T-SQL) e os diagramas, gero a carga (modelo, eventos, motivos, domínios e códigos de retorno) e confiro as contagens da seção 7, a execução do DDL e a auditoria sem achados.

## 9. Limites

- **A NFS-e Via vem dos schemas, da NT 010 (v1.00, 11/09/2026) e do Manual v1.0 do portal**, lidos como texto extraído de páginas do portal oficial (6.588 e 9.180 caracteres, sem o tamanho dos arquivos). **Não li** o Manual v1.02 (manifestação do adquirente), o Anexo IV (planilha de leiautes e regras) nem os guias de API: sem eles não sei **como o adquirente recebe a nota por sistema**, os prazos, o efeito da falta de manifestação, a regra de formação da chave, os erros nem o cronograma. Se você me enviar o Manual v1.02 e a planilha do Anexo IV, fecho esses pontos.
- **Não li o texto dos manuais campo a campo** (só o histórico de versões, o item de consulta e os erros do ADN v1.1; o resumo e os campos-chave da emissão por decisão judicial). A comparação com `Mov_Nfse_Decisao` e com o painel municipal não foi feita.
- **O schema e o leiaute vigentes da NF-e não foram lidos**; as seções 5 e 6 usam a NT 2020.005 e a NT 2013/005.
- **A planilha do documento 34 não está neste ambiente**: as lacunas da seção 5 são por nome de campo no modelo, não por conferência com a planilha.
- **Sem validação do contador:** a C362 é pergunta, não resposta. Nada foi aplicado.

# Origem: documento 228

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Consulta ao Comitê Gestor da NFS-e Nacional: sinal do ajuste de base, caminho do grupo de ajuste e o valor 2 do regime do Simples — Documento 228

*Você aprovou a Q227-5 ("sim para todas" as Q227-1 a Q227-5): levar ao Comitê Gestor da NFS-e as três dúvidas do documento 41 que o pacote de schemas não resolve. Este documento traz o **texto pronto para enviar**; o envio é seu. Nada foi aplicado ao dicionário. Enquanto não houver resposta, o ERP segue o Anexo VI v1.04.01, como a D-N65 já decidiu.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| Dúvida | Onde aparece | O que o ERP faz sem resposta |
|---|---|---|
| **Q-3** Sinal e alcance de `vAjusteBCIBSCBSComExt` na base do IBS e da CBS | NT SE/CGNFS-e 009, seção 2.3, e aba LEIAUTE do Anexo VI v1.04.01 | Segue o Anexo: soma o campo à `vBC`, com o sinal positivo |
| **Q-5** Caminho do grupo `gIBSCBSAjuste`: `IBSCBS/valores/trib/` (NT e matriz) ou `IBSCBS/valores/trib/gIBSCBS/` (aba LEIAUTE) | NT 009, seção 2.2, matriz de ajuste e aba LEIAUTE | Segue a aba LEIAUTE (com `gIBSCBS`) |
| **Q-12** Quando vale `regApIBSCBSSN` = 2 (CBS pelo Simples Nacional e IBS pelo regime regular) | NT 009, seção 2.4 | Guarda o que o contribuinte declarou; a hipótese do excesso do sublimite estadual fica registrada como leitura minha |

As três só se resolvem por quem publica o leiaute: **nenhum dos XSD que você enviou traz os grupos da NT 009** (os pacotes de 09/02/2026 e de 27/07/2026 são do leiaute 1.01), então não há schema que possa dizer o caminho nem o sinal.

## 2. Texto para enviar

**Assunto:** Dúvidas sobre o leiaute da DPS e da NFS-e com os grupos do IBS e da CBS (NT SE/CGNFS-e nº 009 e Anexo VI v1.04.01)

Prezados,

Somos a Mlegate, desenvolvedora de sistema de gestão que emitirá e receberá NFS-e pelo padrão nacional. Ao confrontar a Nota Técnica SE/CGNFS-e nº 009 (versão 1.0, de 04/06/2026) com o Anexo VI do leiaute (versão 1.04.01), encontramos três pontos em que o texto da nota e a planilha divergem ou não dizem o suficiente. Pedimos a gentileza de esclarecê-los, indicando, se possível, a versão do leiaute em que a resposta vale.

1. **Sinal e alcance do campo `vAjusteBCIBSCBSComExt`.** No Anexo VI, a base de cálculo do IBS e da CBS (`vBC`) soma esse campo, que no nome sugere uma redução e que tem valor positivo. A seção 2.3 da NT 009 apresenta a fórmula da `vBC` terminando em `vISSQN`, sem citar o campo. A fórmula do Anexo é a vigente? O campo reduz ou aumenta a base, em que sinal deve ser informado e para quais operações (comércio exterior) ele se aplica?

2. **Caminho do grupo `gIBSCBSAjuste`.** A seção 2.2 da NT 009 e a matriz de ajuste do Anexo VI situam o grupo em `IBSCBS/valores/trib/`. A aba LEIAUTE do mesmo Anexo o situa em `IBSCBS/valores/trib/gIBSCBS/`. Qual é o caminho correto no XML?

3. **Valor 2 do campo `regApIBSCBSSN`.** A seção 2.4 da NT 009 confirma os três valores e seus textos, mas não diz em que situação se informa o valor 2 (CBS apurada pelo Simples Nacional e IBS pelo regime regular). Trata-se do contribuinte que ultrapassou o sublimite estadual, ou de outra hipótese? Existe regra de validação que condicione o valor 2 a algum evento ou data?

Aguardamos o retorno e agradecemos a atenção.

Atenciosamente,
Alberto Beyeler
Mlegate · [CNPJ] · [telefone e e-mail de contato]

## 3. Antes de enviar

- **O canal é seu:** não confirmei o canal de atendimento do Comitê Gestor da NFS-e nem o prazo de resposta. O texto serve para e-mail, formulário ou chamado.
- **Preencha** CNPJ e contato; deixei entre colchetes porque não os tenho.
- **Se quiser, acrescente** a Q-13 (cronograma de produção do leiaute 1.04): a NT diz que o cronograma sai "nas próximas semanas" e a regra E0855 fala em 01/10/2026. Não incluí, porque você aprovou três pontos.
- Traga a resposta ou o número do protocolo e atualizo os documentos 41 e 227.

## 4. Limites

- O texto reproduz a minha leitura da NT 009 e do Anexo VI v1.04.01 feita no documento 41; **não reli os dois nesta sessão** (os arquivos não estão neste ambiente).
- A hipótese do excesso do sublimite estadual para o valor 2 é minha e **não** foi colocada na pergunta como fato.

# Origem: documento 230

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Comparação das Regras de Validação da NT 2020.005 v1.20 com o Dicionário — Documento 230

*Você pediu "comparar as regras de validação da NT 2020.005" depois da revisão 47. Li as 16 regras do detalhamento (seção 4 da NT, versão 1.20, junho de 2021) e conferi cada uma contra o dicionário na revisão 47 (`Cad_Dfe_Parametro_Regra`, `Cad_Dfe_Codigo_Retorno`, `Cad_Dfe_Evento_Tipo`, `Cad_Dfe_Evento_Combinacao`, `Cad_CFOP`, `Cad_Cest` e as entidades da nota). **Situação em 16/11/2026: aplicado na revisão 48** (documento 231, D-N599), com as Q230-1 a Q230-5 lidas como Sim e os ajustes das normas novas. O texto abaixo é a proposta como foi escrita; a nota seguinte traz o que mudou na consolidação.*

Mlegate · Alberto Beyeler · Novembro de 2026

**Revisão 2 (16/11/2026): consolidação.** Ao aplicar o documento na revisão 48 conferi as normas novas que você enviou e quatro afirmações mudaram: (1) as **27 linhas viraram 36** (as 2 de São Paulo da 3B08-100 saíram, porque a NT 2023.002 v1.02 riscou a observação de São Paulo e desativou o serviço de inutilização em AC, BA e SP desde 11/11/2026; entraram 6 linhas de serviço ativo, 2 de autorização assíncrona proibida desde 05/04/2027, 1 de lote de NFC-e com 1 nota e 2 do IBS e CBS no total); (2) os **23 códigos viraram 28** (19 distintos: entram o 126, o 129 e o 998); (3) a linha da **GAP03a-3** (rejeição 452) vale só até 04/04/2027, e a NT 2023.002 não cita a regra; (4) o **W16-10** convive com o IBS e CBS no total (fonte de terceiros). Não mudaram a NA15-10, a NA17-10, a 1C17-50, a 5E17-10, a N12-70 e a N12-80. As Q230-1 a Q230-5 saem do documento 38; ficam a Q231-1 a Q231-3. Detalhe no documento 231.*

## 1. Resumo

A NT 2020.005 v1.20 traz **16 regras de validação** (mais a regra I08-90, que saiu desta versão e está na NT 2020.006, que não comparei). O resultado da comparação:

| Destino | Regras | O que faz |
|---|---|---|
| Linhas de `Cad_Dfe_Parametro_Regra` | 8 regras (NA15-10, NA17-10, W16-10, N12-70, N12-80, 3B08-100, I05c-10 e GAP03a-3) | **27 linhas** com fórmula, lista, tolerância ou limite, todas com início em 04/10/2021 (produção da NT) e a rejeição de referência |
| Carga de `Cad_Dfe_Codigo_Retorno` | as 16 regras | **23 linhas** (16 códigos) dos modelos 55 e 65, com o texto oficial da própria NT |
| Eventos que impedem o cancelamento | 4P15-30 e 4P15-34 | 6 tipos de evento, 6 combinações e **1 valor novo** em `Cad_Dfe_Evento_Combinacao.Resultado` |
| Já coberto, sem dado novo | ZD01-10, ZD02-10, ZD07-10, 1C17-50, 5E17-10 e B00 | A estrutura atual atende; a regra é de código (validar o CNPJ, exigir o responsável técnico) ou é da SEFAZ (cadastro centralizado, mensagem SOAP) e o ERP só trata o retorno |

**Dois achados que não são regra:** (1) a **identidade de `Cad_Dfe_Parametro_Regra` é só (`Codigo_Regra`, `Ambiente`)**; o modelo e a UF ficam na versão. Isso não deixa a mesma regra valer para o modelo 55 e para o 65, nem ter uma linha nacional e outra de São Paulo, e só comporta o que o documento 40 pediu (G56, G110, G138 e as 11 regras facultativas da NFCom, por UF) com um código diferente para cada UF. A Q230-2 propõe corrigir; (2) na importação, `Mov_Nota_Fiscal_Saida_Item_Importacao_Adicao.Numero_Adicao` é obrigatório, mas a NT diz que **não se informa na DUImp**, e `Tipo_Declaracao` não tem a **DIRE** que o campo `nDI` lista (Q230-5).

A mudança estrutural total é pequena: **1 valor de enumeração** (Q230-3), **1 campo que passa a opcional** e **1 valor de enumeração** (Q230-5) e, se você aprovar a Q230-2, **2 campos que passam a fazer parte da identidade** de `Cad_Dfe_Parametro_Regra`. O número de entidades (1.240) e de campos (14.398) não muda; o resto é carga.

## 2. Como o dicionário trata uma regra de validação

Três lugares, cada um para um tipo de regra, e foi assim que classifiquei:

| Tipo de regra | Onde mora | Exemplo |
|---|---|---|
| Depende de prazo, limite, tolerância, lista ou fórmula, e muda sem mudar o leiaute | `Cad_Dfe_Parametro_Regra`, com vigência e a rejeição de referência | CT-e: `CTE-CANCELAMENTO-PRAZO`; MDF-e: `MDFE-NAO-ENCERRADO-EMITENTE`; BP-e: `BPE-VTOTDFE-FORMULA` |
| É o código de retorno que a autoridade devolve | `Cad_Dfe_Codigo_Retorno`, com a ação padrão | E2243 do ADN (carga 47) |
| Depende do que já aconteceu com o documento (um evento anterior) | `Cad_Dfe_Evento_Tipo` e `Cad_Dfe_Evento_Combinacao` | cancelamento depois de manifestação, na NFS-e |
| É conferência de formato ou de dígito, ou consulta que só a autoridade faz | Código do ERP e do Motor de Regras, sem tabela | dígito verificador do CNPJ, assinatura, consulta ao cadastro centralizado |

A NF-e (modelos 55 e 65) **ainda não tem nenhuma linha** em `Cad_Dfe_Parametro_Regra` nem em `Cad_Dfe_Codigo_Retorno`: as cargas até a 47 trouxeram CFOP, CST, NCM, ANP, GTIN, mistura de combustíveis, os códigos da NFS-e Via e os do ADN, mas **não a tabela de rejeições da NF-e**. Os 23 códigos desta NT são só os que ela cita; a tabela completa do Anexo I do MOC não está no meu ambiente (seção 8).

## 3. As 16 regras, uma a uma

Legenda: **Obrig.** = a UF tem de aplicar; **Facult.** = a UF decide. O modelo é o da NT (55 = NF-e, 65 = NFC-e). "Msg" é o código da rejeição.

| Regra | Msg | Modelo | O que a NT diz | O que o dicionário já tem | Proposta |
|---|---|---|---|---|---|
| I05c-10 | 446 | 55/65 Obrig. | Se o CEST foi informado, rejeitar CEST inexistente na tabela de apoio. **A NT diz que a regra está desabilitada**, à espera da tabela de CEST válidos. | `Cad_Cest` (código de 7 posições, com vigência) e `ID_Cest` no item da nota. | Duas linhas `NFE-CEST-INEXISTENTE-ATIVA` (55 e 65) com valor 0; o ERP confere o item contra `Cad_Cest` e só bloqueia quando o valor passar a 1. Código 446 na carga. |
| N12-70 | 508 | 55 Obrig. | Destinatário não contribuinte (indIEDest = 9): CST só 00, 20, 40, 41 ou 60. Nove exceções (entrada, CST 50 com CFOP de retorno ou remessa, veículo novo, antes de 01/07/2016, CST 30 interestadual com combustível derivado de petróleo, devolução, CST 51 com 4 CFOP, CST 10 interno a critério da UF, CST 30 em energia no ACL). | `Indicador_IE` em `Cad_Participante_Inscricao` (contribuinte, isento, não contribuinte = 1, 2 e 9); `Tipo_Operacao` (tpNF); `Finalidade` = devolução (finNFe 4); `Veiculo_Tipo_Operacao` no item (veicProd); `Cad_CFOP.Indicador_Retorno` e `Indicador_Remessa`; `Cad_Produto_Anp`. idDest é derivado das UF. | 7 linhas de parâmetro (lista de CST permitidos e as exceções que têm valor). As exceções 1 e 3 (entrada, veículo novo) saem dos campos acima, sem valor. **A exceção 4 (antes de 01/07/2016) não entra**: o ERP não emite nota de 2016. O Motor de Regras passa a só sugerir, para destinatário não contribuinte, CST da lista. |
| N12-80 | 529 | 55 Obrig. | Destinatário contribuinte isento de IE (indIEDest = 2): CST 50 e 51 rejeitados. Exceções: CST 50 com CFOP de conserto, de demonstração ou de industrialização por encomenda (esta é a inclusão da NT, item 2.2.4); data anterior a 01/07/2016; CST 51 interno com destinatário CNPJ, a critério da UF; NFA-e. | Os mesmos campos da N12-70. | 5 linhas (vedados, três listas de CFOP e CST 51 interno). A exceção da data e a da NFA-e (nota avulsa emitida no site da SEFAZ) não entram: o ERP não emite nem uma nem outra. |
| NA15-10 | 815 | 55 Obrig. | Com CST 00 e grupo ICMSUFDest, o vICMSUFDest tem de ser ((vBCUFDest × pICMSUFDest) − (vBC × pICMSInter)) × pICMSInterPart, nunca menor que zero, tolerância de R$ 0,01. **Reativação da regra** (item 2.2.5). | O DIFAL está coberto por campos existentes (documento 34: 84 de 85 campos de IPI, II, PIS, COFINS, ISSQN e DIFAL). | 1 linha com a fórmula e a tolerância de R$ 0,01. |
| NA17-10 | 816 | 55 Obrig. | Idem para vICMSUFRemet: ((vBCUFDest × pICMSUFDest) − (vBC × pICMSInter)) − vICMSUFDest, nunca menor que zero, tolerância de R$ 0,01. | Idem. | 1 linha, igual à anterior. |
| W16-10 | 610 | 55/65 Facult. | O total vNF tem de ser o somatório de 14 componentes; os indicadores `indSomaPISST` e `indSomaCOFINSST` decidem se o PIS-ST e a COFINS-ST entram. Exceções: faturamento direto de veículo novo (fórmula sem vST, vFCPST e vIPIDevol), importação (CFOP 3) e nota em que o vICMSDeson não foi subtraído. | `Mov_Apuracao_Tributo_Item.Compoe_Total_Documento` (os dois indicadores, **entrou na revisão 47**); o total é derivado: o ERP calcula e não grava de novo; `Veiculo_Tipo_Operacao` = faturamento_direto. | 6 linhas: a fórmula (55 e 65), a variante do faturamento direto, a exceção da importação e a da desoneração (55 e 65). **A NT não dá tolerância para o W16**; não inventei uma. |
| ZD01-10 | 972 | 55/65 Facult. | Rejeitar nota sem o grupo do responsável técnico; a UF decide; não vale para a NFA-e. | `Cad_Dfe_Emitente_Configuracao.ID_Participante_Responsavel_Tecnico` e `Identificador_Csrt`. | **Sem linha.** O ERP sempre informa o grupo nos modelos 55 e 65, sem perguntar a UF; a pré-validação barra a emissão se a configuração não tiver o responsável técnico. Só o código 972 na carga. |
| ZD02-10 | 973 | 55/65 Facult. | Se o CNPJ do responsável técnico foi informado, rejeitar zeros, nulo ou dígito inválido. | O tipo de CNPJ (inclusive o alfanumérico) e a validação já estão no framework. | **Sem linha.** Validação do dígito é código. Só o código 973 na carga. |
| ZD07-10 | 975 | 55/65 Facult. | Se o grupo do responsável técnico foi informado, exigir `idCSRT` e `hashCSRT`. | `Identificador_Csrt` e `Referencia_Cofre_Csrt` (o segredo fica no cofre; o hash é calculado com o CSRT e a chave da nota). | **Sem linha.** A pré-validação exige o identificador e a referência do cofre. Só o código 975 na carga. |
| 1C17-50 | 307 | 55 Facult. | Em saída interestadual a consumidor final não contribuinte (indFinal = 1 e indIEDest = 9), a SEFAZ consulta o Cadastro Centralizado de Contribuintes do destino e **denega** a nota se o emitente estiver bloqueado (cSitCNPJ = 10). Opcional por UF (Ajuste SINIEF 33/19); não vale para UF não signatária; a v1.20 incluiu indIEDest = 9. | `Mov_Documento_Fiscal.Status` tem `denegado`; `Cad_Dfe_Codigo_Retorno.Natureza` tem `denegado`. **Não há consulta de cadastro** em `Mov_Dfe_Transmissao.Tipo_Servico`. | **Sem linha.** Só o código 307 (natureza denegado, ação nenhuma) e um aviso do Motor ao fiscal. Não desenhei a consulta de cadastro antes da emissão: é da SEFAZ, e o ERP só trata o retorno. Pergunta ao contador: C363. |
| 3B08-100 | 206 | 55/65 Obrig. | Rejeitar número já inutilizado, nos tipos de emissão 1, 6 e 7; em São Paulo (cUF = 35) também nos tipos 2, 4 e 5. A v1.10 tirou o 2, o 4 e o 5 da regra nacional (item 2.2.10), e a v1.20 devolveu a São Paulo. | `Mov_Dfe_Inutilizacao` (série, faixa e status `registrado`); `Cad_Serie_Documento_Fiscal` dá a numeração sequencial do ERP; `Cad_Estado` para a linha de São Paulo. | 4 linhas: a lista nacional e a de São Paulo, para o modelo 55 e para o 65. A numeração é do ERP e só avança, então a conferência é trivial; o valor da lista serve ao Motor de contingência. |
| 5E17-10 | 233 | 55 Obrig. | Se a IE do destinatário foi informada, ela tem de existir no cadastro da UF; para destinatário identificado por CPF (produtor rural), vale o par CPF e IE no Cadastro Centralizado. **Ativação da regra** (item 2.2.11). A NT avisa que algumas UF ainda não cadastraram o CPF. | `Cad_Participante_Inscricao` (IE, UF e `Indicador_IE`) e o CPF do participante já cobrem o par. | **Sem linha.** Só o código 233 (ação corrigir) e um aviso do Motor quando o destinatário tiver CPF e IE. A consulta de cadastro não foi desenhada (ver 1C17-50). |
| 4P15-30 | 939 | 55 Obrig. | Rejeitar o pedido de cancelamento de NF-e com evento de averbação para exportação (790700). | `Cad_Dfe_Evento_Combinacao` (tipo existente × tipo pedido, resultado e código de retorno). | 1 combinação (790700 → 110111) e o tipo 790700 em `Cad_Dfe_Evento_Tipo`, se ainda não existir (seção 6). |
| 4P15-34 | 940 | 55 Obrig. | Rejeitar o cancelamento de NF-e com evento financeiro (990100, 900120, 900140, 900138 ou 900110). Uma nota pode ter vários desses eventos; **permite cancelar se todos tiverem o seu próprio cancelamento**. | Idem. Só que `Resultado` não tem o caso "rejeitado enquanto houver evento sem cancelamento do próprio evento". | 5 combinações e 5 tipos, com **1 valor novo** em `Resultado`: `rejeitado_se_nao_cancelado` (seção 6). |
| B00 | 242 | 55/65 Obrig. | Mensagem SOAP sem o parâmetro `nfeDadosMsg` ou com o namespace errado: rejeição 242, em vez do 999. O mesmo para os demais serviços. | O ERP monta a mensagem; o erro é de implementação. | **Sem linha.** Só o código 242 (ação corrigir): se aparecer, é defeito do driver, não do usuário. |
| GAP03a-3 | 452 | 65 Obrig. | Pedido de resposta assíncrona (indSinc = 0) para lote com uma só NFC-e é rejeitado; o assíncrono só vale com mais de uma nota. | `Cad_Dfe_Emitente_Configuracao.Envio_Sincrono` (por filial, modelo e ambiente) e `Mov_Dfe_Transmissao.Modo`. | 1 linha `NFCE-LOTE-ASSINCRONO-MINIMO-NOTAS` = 2 notas por lote. Com uma nota só, o ERP envia em modo síncrono, mesmo com `Envio_Sincrono` = não. Código 452 na carga (ação reenviar). |

A regra **I08-90** (CFOP de operação interestadual na anulação de serviço de transporte com tomador e prestador na mesma UF) saiu desta versão: a NT diz que está na NT 2020.006. Não a comparei.

## 4. As 27 linhas propostas de `Cad_Dfe_Parametro_Regra`

Todas com `Ambiente` = ambos, `Vigencia_Inicio` = 04/10/2021 (produção da NT v1.20), `Vigencia_Fim` = 31/12/9999 e `Fonte` = "NT 2020.005 v1.20, regra X". `Aplicacao` e a rejeição de referência estão na tabela. **Provisório:** as NT posteriores a 2021 podem ter alterado estas regras (a do W16, por exemplo, mudou com o IBS/CBS); ver a seção 8.

| # | Codigo_Regra | Modelo | Aplicação | Valor numérico | Valor texto | Unidade | Rejeição | Regra da NT |
|---|---|---|---|---|---|---|---|---|
| 1 | `NFE-VICMSUFDEST-FORMULA` | 55 | obrigatoria | 0,01 | ((vBCUFDest × pICMSUFDest) - (vBC × pICMSInter)) × pICMSInterPart; resultado menor que zero vale 0,00; arredondar a 2 casas | R$ (tolerância, para mais e para menos) | 815 | NA15-10 |
| 2 | `NFE-VICMSUFREMET-FORMULA` | 55 | obrigatoria | 0,01 | ((vBCUFDest × pICMSUFDest) - (vBC × pICMSInter)) - vICMSUFDest; resultado menor que zero vale 0,00; arredondar a 2 casas | R$ (tolerância, para mais e para menos) | 816 | NA17-10 |
| 3 | `NFE-VNF-FORMULA` | 55 | facultativa_por_uf |  | vNF = vProd - vDesc - vICMSDeson + vST + vFCPST + vFrete + vSeg + vOutro + vII + vIPI + vIPIDevol + vServ + vPIS do PIS-ST (se indSomaPISST = 1) + vCOFINS da COFINS-ST (se indSomaCOFINSST = 1) | fórmula | 610 | W16-10 |
| 4 | `NFE-VNF-FORMULA` | 65 | facultativa_por_uf |  | vNF = vProd - vDesc - vICMSDeson + vST + vFCPST + vFrete + vSeg + vOutro + vII + vIPI + vIPIDevol + vServ + vPIS do PIS-ST (se indSomaPISST = 1) + vCOFINS da COFINS-ST (se indSomaCOFINSST = 1) | fórmula | 610 | W16-10 |
| 5 | `NFE-VNF-FORMULA-FAT-DIRETO-VEICULO` | 55 | facultativa_por_uf |  | vNF = vProd - vDesc - vICMSDeson + vFrete + vSeg + vOutro + vII + vIPI + vServ + vPIS do PIS-ST (se indSomaPISST = 1) + vCOFINS da COFINS-ST (se indSomaCOFINSST = 1); sem vST, vFCPST e vIPIDevol; só com tpOp = 2 (faturamento direto de veículo novo) | fórmula | 610 | W16-10, exceção 1 |
| 6 | `NFE-VNF-EXC-IMPORTACAO-CFOP` | 55 | facultativa_por_uf |  | 3 | prefixo do CFOP | 610 | W16-10, exceção 2 |
| 7 | `NFE-VNF-TOLERA-SEM-DESONERACAO` | 55 | facultativa_por_uf | 1 |  | indicador (1 = não rejeita) | 610 | W16-10, exceção 3 |
| 8 | `NFE-VNF-TOLERA-SEM-DESONERACAO` | 65 | facultativa_por_uf | 1 |  | indicador (1 = não rejeita) | 610 | W16-10, exceção 3 |
| 9 | `NFE-CST-NAO-CONTRIBUINTE-PERMITIDOS` | 55 | obrigatoria |  | 00;20;40;41;60 | lista de CST do ICMS | 508 | N12-70 |
| 10 | `NFE-CST-NAO-CONTRIBUINTE-EXC-CST50-CFOP` | 55 | obrigatoria |  | 5949;6949 | lista de CFOP | 508 | N12-70, exceção 2 |
| 11 | `NFE-CST-NAO-CONTRIBUINTE-EXC-DEVOLUCAO` | 55 | obrigatoria |  | 50;51 | lista de CST do ICMS | 508 | N12-70, exceção 6 |
| 12 | `NFE-CST-NAO-CONTRIBUINTE-EXC-CST51-CFOP` | 55 | obrigatoria |  | 5123;5922;6123;6922 | lista de CFOP | 508 | N12-70, exceção 7 |
| 13 | `NFE-CST-NAO-CONTRIBUINTE-EXC-CST10-INTERNA` | 55 | facultativa_por_uf |  | 10 | CST do ICMS | 508 | N12-70, exceção 8 |
| 14 | `NFE-CST-NAO-CONTRIBUINTE-EXC-ENERGIA-ACL` | 55 | obrigatoria |  | 27160000 | NCM | 508 | N12-70, exceção 9 |
| 15 | `NFE-ANP-NAO-DERIVADO-PETROLEO` | 55 | obrigatoria |  | 820101001;820101010;810102001;810102004;810102002;810102003;810101002;810101001;810101003;220101003;220101004;220101002;220101001;220101005;220101006;560101001 | lista de códigos ANP | 508 | N12-70, exceção 5 |
| 16 | `NFE-CST-IE-ISENTA-VEDADOS` | 55 | obrigatoria |  | 50;51 | lista de CST do ICMS | 529 | N12-80 |
| 17 | `NFE-CST-IE-ISENTA-EXC-CST50-CONSERTO` | 55 | obrigatoria |  | 1915;1916;2915;2916;5915;5916;6915;6916 | lista de CFOP | 529 | N12-80, exceção 1 |
| 18 | `NFE-CST-IE-ISENTA-EXC-CST50-DEMONSTRACAO` | 55 | obrigatoria |  | 1912;1913;5912;5913 | lista de CFOP | 529 | N12-80, exceção 1 |
| 19 | `NFE-CST-IE-ISENTA-EXC-CST50-INDUSTRIALIZACAO` | 55 | obrigatoria |  | 1901;2901;5901;6901 | lista de CFOP | 529 | N12-80, exceção 1 (inclusão da NT 2020.005, item 2.2.4) |
| 20 | `NFE-CST-IE-ISENTA-EXC-CST51-INTERNA-PJ` | 55 | facultativa_por_uf |  | 51 | CST do ICMS | 529 | N12-80, exceção 3 |
| 21 | `NFE-INUTILIZACAO-TIPOS-EMISSAO` | 55 | obrigatoria |  | 1;6;7 | lista de tpEmis | 206 | 3B08-100 |
| 22 | `NFE-INUTILIZACAO-TIPOS-EMISSAO` | 65 | obrigatoria |  | 1;6;7 | lista de tpEmis | 206 | 3B08-100 |
| 23 | `NFE-INUTILIZACAO-TIPOS-EMISSAO-SP` | 55 | obrigatoria |  | 1;2;4;5;6;7 | lista de tpEmis | 206 | 3B08-100, observação |
| 24 | `NFE-INUTILIZACAO-TIPOS-EMISSAO-SP` | 65 | obrigatoria |  | 1;2;4;5;6;7 | lista de tpEmis | 206 | 3B08-100, observação |
| 25 | `NFE-CEST-INEXISTENTE-ATIVA` | 55 | obrigatoria | 0 |  | indicador (1 = ativa, 0 = desabilitada) | 446 | I05c-10 |
| 26 | `NFE-CEST-INEXISTENTE-ATIVA` | 65 | obrigatoria | 0 |  | indicador (1 = ativa, 0 = desabilitada) | 446 | I05c-10 |
| 27 | `NFCE-LOTE-ASSINCRONO-MINIMO-NOTAS` | 65 | obrigatoria | 2 |  | notas por lote | 452 | GAP03a-3 |

Descrições (campo `Descricao`) e `Motivo_Vigencia` seguem o texto de cada linha da NT; a carga as traz.

**Duas leituras minhas:** (a) o valor 0 ou 1 de `NFE-CEST-INEXISTENTE-ATIVA` e de `NFE-VNF-TOLERA-SEM-DESONERACAO` usa `Valor_Numerico` como indicador, o que o campo não proíbe, mas não é o uso de limite ou prazo que os documentos 40 e 42 descrevem; (b) o `Valor_Texto` com várias listas separadas por ponto e vírgula segue o que o campo já diz ("lista de CFOP aceitos").

## 5. Carga dos códigos de retorno (NF-e e NFC-e)

**23 linhas** em `Cad_Dfe_Codigo_Retorno`, com a autoridade `AN_NFE` (os códigos são comuns às SEFAZ; leitura minha, porque a identidade do código inclui a autoridade), `Vigencia_Inicio` = 04/10/2021 e o texto da coluna "Descrição Erro" ou da seção 7 da NT. `Natureza` e `Acao_Padrao` são leitura minha.

| Modelo | Código | Descrição oficial | Natureza | Ação padrão |
|---|---|---|---|---|
| 55 | 446 | Rejeição: Informado CEST inexistente [nItem:999] | rejeitado | corrigir |
| 65 | 446 | Rejeição: Informado CEST inexistente [nItem:999] | rejeitado | corrigir |
| 55 | 508 | Rejeição: CST incompatível na operação com Não Contribuinte [nItem: 999] | rejeitado | corrigir |
| 55 | 529 | Rejeição: CST incompatível na operação com Contribuinte Isento de Inscrição Estadual [nItem: 999] | rejeitado | corrigir |
| 55 | 815 | Rejeição: Valor do ICMS Interestadual para UF de Destino difere do calculado [nItem: 999] (Valor Informado: XXX, Valor Calculado:XXX) | rejeitado | corrigir |
| 55 | 816 | Rejeição: Valor do ICMS Interestadual para UF do Remetente difere do calculado [nItem: 999] (Valor Informado: XXX, Valor Calculado:XXX) | rejeitado | corrigir |
| 55 | 610 | Rejeição: Total da NF difere do somatório dos Valores compõe o valor Total da NF. | rejeitado | corrigir |
| 65 | 610 | Rejeição: Total da NF difere do somatório dos Valores compõe o valor Total da NF. | rejeitado | corrigir |
| 55 | 972 | Rejeição: Obrigatória as informações do responsável técnico | rejeitado | corrigir |
| 65 | 972 | Rejeição: Obrigatória as informações do responsável técnico | rejeitado | corrigir |
| 55 | 973 | Rejeição: CNPJ do responsável técnico inválido | rejeitado | corrigir |
| 65 | 973 | Rejeição: CNPJ do responsável técnico inválido | rejeitado | corrigir |
| 55 | 975 | Rejeição: Obrigatória a informação do identificador do CSRT e do Hash do CSRT | rejeitado | corrigir |
| 65 | 975 | Rejeição: Obrigatória a informação do identificador do CSRT e do Hash do CSRT | rejeitado | corrigir |
| 55 | 307 | Denegação: Emitente bloqueado pela UF de destino, em operação com consumidor final | denegado | nenhuma |
| 55 | 206 | Rejeição: Numeração da NF-e já está inutilizada na Base de Dados da SEFAZ | rejeitado | corrigir |
| 65 | 206 | Rejeição: Numeração da NF-e já está inutilizada na Base de Dados da SEFAZ | rejeitado | corrigir |
| 55 | 233 | Rejeição: IE do destinatário não cadastrada | rejeitado | corrigir |
| 55 | 939 | Rejeição: Pedido de Cancelamento para NF-e com evento de Averbação para Exportação | rejeitado | corrigir |
| 55 | 940 | Rejeição: Pedido de Cancelamento para NF-e com evento Financeiro | rejeitado | corrigir |
| 55 | 242 | Rejeição: Mensagem SOAP inválida | rejeitado | corrigir |
| 65 | 242 | Rejeição: Mensagem SOAP inválida | rejeitado | corrigir |
| 65 | 452 | Rejeição: Solicitada resposta assíncrona para Lote com somente 1 (uma) NFC-e | rejeitado | reenviar |

Seis destes (242, 446, 452, 939, 940 e 307) são os que a seção 7 da NT chama de "novos códigos de rejeição"; os outros dez já existiam e a NT só os cita nas regras. Não sei quais já estão na carga das SEFAZ, porque **nenhuma carga anterior trouxe a tabela de rejeições da NF-e**; se algum já existir, a carga o ignora.

## 6. Eventos que impedem o cancelamento (4P15-30 e 4P15-34)

A estrutura existe: `Cad_Dfe_Evento_Combinacao` guarda "tipo já registrado" × "tipo que se quer registrar", o resultado e o código de retorno. O que falta é o caso da exceção da 4P15-34: o cancelamento é permitido quando **cada** evento financeiro tem o seu evento de cancelamento. Hoje `Resultado` tem {permitido, rejeitado, rejeitado_se_mesmo_autor}. Proponho o valor **`rejeitado_se_nao_cancelado`**: rejeita enquanto existir ao menos um evento do tipo existente sem o evento de cancelamento dele (a ligação já existe em `Mov_Dfe_Evento.ID_Evento_Referenciado`; "evento cancelado" é estado derivado, não se grava).

| Tipo existente (nota 55) | Descrição oficial (NT) | Pedido | Resultado | Rejeição |
|---|---|---|---|---|
| 790700 | Registro de Averbação para Exportação | 110111 (cancelamento) | rejeitado | 939 |
| 990100 | Registro de Cessão de Parcela de Fat-e por IMF | 110111 (cancelamento) | rejeitado_se_nao_cancelado | 940 |
| 900120 | Transferência de Parcela de Fat-e por IMF | 110111 (cancelamento) | rejeitado_se_nao_cancelado | 940 |
| 900140 | Ativação de monitoramento de parcela de Fat-e informada por ESF | 110111 (cancelamento) | rejeitado_se_nao_cancelado | 940 |
| 900138 | Envio de Parcela de Fat-e para Cobrança Judicial | 110111 (cancelamento) | rejeitado_se_nao_cancelado | 940 |
| 900110 | Recebível em Avaliação | 110111 (cancelamento) | rejeitado_se_nao_cancelado | 940 |

Os seis tipos entram em `Cad_Dfe_Evento_Tipo` (modelo 55) **se ainda não existirem**: o 790700 já aparece no dicionário (`Mov_Dfe_Evento_Item.Numero_Due`), mas não consegui conferir na carga se o domínio `tipo_evento_dfe` tem os cinco códigos de Fat-e. Proposta provisória para os cinco: `Categoria` = outro, `Somente_Recepcao` = sim (chegam pela distribuição; o ERP não os emite), `Autor_Permitido` = terceiro, `Ambiente_Receptor` = ambiente_nacional, sem assinatura. O texto da NT não diz o autor nem o ambiente; é leitura minha. A NT fala só em "cancelamento": **não sei se vale para o 110112** (cancelamento por substituição da NFC-e), então não propus combinação para ele.

## 7. O que a seção 3 da NT (campos) mostrou

A seção 3 lista os campos novos ou alterados. Os do documento 227 (Q227-4) já entraram na revisão 47; conferi o resto:

| Campo da NT | Situação no dicionário |
|---|---|
| `cBarra` e `cBarraTrib` (I03a, I12a) | Entraram na revisão 47 na nota de saída; a nota de entrada e o cadastro do produto esperam a Q229-1 |
| `vICMSSTDeson`, `motDesICMSST`, `pFCPDif`, `vFCPDif`, `vFCPEfet`, `indSomaPISST`, `indSomaCOFINSST` | Entraram na revisão 47 |
| `tpViaTransp` com os valores 8 a 13 | Coberto: `Via_Transporte` tem os 13 valores |
| `nDraw` alfanumérico, de 1 a 20 | Coberto: `Numero_Drawback` é código de até 20 (no item de exportação e na adição) |
| `cAgreg` alfanumérico | Coberto (documento 227: `Codigo_Agregacao` é código) |
| UF da placa opcional (X20 e X24) | Coberto (`ID_Estado_Placa` é opcional) |
| `modBCST` com o valor 6 (valor da operação) nos grupos 70 e 90 | O domínio `modalidade_base_icms_st` é carga e **não pude conferir se o valor 6 está**; entra na carga se faltar |
| `nAdicao` (I26): ocorrência 0-1, "no caso de DUImp esse campo não deverá ser preenchido" | **Lacuna:** `Numero_Adicao` é obrigatório. Passa a opcional (Q230-5) |
| `nDI` (I19): "DI, DSI, DIRE, DUImp" | **Lacuna:** `Tipo_Declaracao` tem {di, duimp, dsi}. Acrescentar `dire` (Q230-5). A sigla DIRE leio como declaração de importação de remessa expressa; pode ser o mesmo que o **DIR** da Q221-5 (IT 2025.002), mas só o IT define, então **não confirma** |
| `adi` com até 999 ocorrências | Sem limite no dicionário; conferência de tamanho é do XML |

## 8. Limites

- **A NT é de junho de 2021.** As regras abaixo podem ter sido alteradas por NT posteriores (a W16-10, por exemplo, convive hoje com o IBS/CBS e o valor líquido do item; o documento 34 lista 20 NT lidas, mas só pelos campos e prazos, não regra por regra). O MOC 7.0 e o Anexo I que tenho são de novembro de 2020. **Por isso as 27 linhas são provisórias** e a carga as marca assim.
- **O texto da exceção 7 da N12-70 está quebrado pelo PDF** (a frase "nem nas operações internas (idDest=1).de retorno de Mercadoria depositada em depósito fechado ou armazém geral (CFOP 5.906 ou 5.907)" atravessa a quebra de página). A linha leva só os quatro CFOP que a frase cita antes (5.123, 5.922, 6.123 e 6.922); os 5.906 e 5.907 em operação interna ficam de fora até alguém conferir o texto no Anexo I.
- **Não li o Anexo I do MOC atual nem o schema atual da NF-e** (o Portal da NF-e bloqueia a consulta automática e não contornei). As regras ZD, 1C17, 5E17 e B00 ficaram sem linha por decisão de desenho, não por falta de texto.
- **Sem validação do contador:** a C363 é pergunta, não resposta.
- **Natureza, ação padrão, autor e ambiente dos eventos** são leitura minha (seções 5 e 6).

## 9. Perguntas para você

| Id | Pergunta | Recomendação |
|---|---|---|
| Q230-1 | Carregar as **27 linhas** da seção 4 em `Cad_Dfe_Parametro_Regra` (modelos 55 e 65, com início em 04/10/2021, provisórias até conferir com o MOC atual)? | **Sim.** É carga, sem estrutura nova; sem elas o Motor não valida o CST, o DIFAL nem o total antes da SEFAZ |
| Q230-2 | Corrigir a identidade de `Cad_Dfe_Parametro_Regra`: hoje (`Codigo_Regra`, `Ambiente`); passa a ser (`ID_Modelo_Documento`, `Codigo_Regra`, `Ambiente`, `ID_Estado` opcional), como `Cad_Dfe_Leiaute` já faz com `ID_Autoridade` opcional? Os dois campos sobem da versão para o mestre; entidades, campos e chaves estrangeiras não mudam | **Sim.** Sem isso a mesma regra não vale para o 55 e o 65, nem tem linha nacional e de São Paulo, e as regras por UF da NFCom (documento 40) não cabem. A alternativa é um código por modelo e por UF (`NFCE-...`, `...-SP`), que funciona mas espalha a regra |
| Q230-3 | Acrescentar o valor `rejeitado_se_nao_cancelado` a `Cad_Dfe_Evento_Combinacao.Resultado`, carregar os 6 tipos de evento (se faltarem) e as 6 combinações da seção 6? | **Sim.** É o único jeito de a pré-validação do cancelamento seguir a exceção da 4P15-34 |
| Q230-4 | Carregar os **23 códigos de retorno** da seção 5 com a autoridade `AN_NFE`? | **Sim**, provisório. Se preferir um código por SEFAZ, são 27 vezes mais linhas; não recomendo |
| Q230-5 | Tornar `Mov_Nota_Fiscal_Saida_Item_Importacao_Adicao.Numero_Adicao` opcional (vazio na DUImp) e acrescentar `dire` a `Tipo_Declaracao`? | **Sim.** É o que a NT diz; o campo hoje obriga a inventar um número de adição para a DUImp |

Para o contador entra uma pergunta nova no documento 188, a **C363**: se uma NF-e for denegada com a rejeição 307 (emitente bloqueado pela UF de destino em venda interestadual a consumidor final não contribuinte), qual é o efeito na escrituração e na numeração, e como regularizar o bloqueio na UF?

Se você me enviar o **Anexo I do MOC atual** e a **NT 2020.006**, confiro as linhas contra o texto de hoje e fecho a exceção 7 da N12-70.

## 10. Contagens e como será aplicado

**Contagens se tudo for aprovado** (somar à revisão 47): entidades 1.240 (sem mudança); campos 14.398 (sem mudança); referências 3.691 (sem mudança); domínios 373 (sem mudança); tabelas do DDL 1.506 (sem mudança). Mudam: 1 valor de enumeração em `Cad_Dfe_Evento_Combinacao.Resultado`, 1 valor de enumeração em `Tipo_Declaracao` e 1 campo que passa a opcional (`Numero_Adicao`), e, com a Q230-2, as colunas `id_modelo_documento` e `id_estado` passam da tabela de versão para a do mestre, com a chave única de 2 para 4 colunas.

**Carga48 prevista:** 27 linhas de parâmetro, 23 códigos de retorno, 6 tipos de evento (os que faltarem), 6 combinações. Total: **62 linhas**.

Quando você escrever "consolidar" (revisão 48): aplico o que aprovar pelo mesmo mecanismo das revisões anteriores, regero a extração, a normalização, a auditoria, o DDL (PostgreSQL 16 e T-SQL) e os diagramas, gero a carga e confiro as contagens acima, a execução do DDL e a auditoria sem achados.

# Origem: documento 245

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Consulta ao Comitê Gestor da NFS-e Nacional: texto final com quatro dúvidas — Documento 245

*Você escreveu "seguir com as recomendações" (D-N628): a Q228-2 entra e a Q228-1 é sim. Este documento traz o **texto final para enviar**, com as três dúvidas do documento 228 e a quarta, do erro E2243 do ADN v1.1. **O envio é seu.** Nada foi aplicado ao dicionário (continua a revisão 54).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| Dúvida | Onde aparece | O que o ERP faz sem resposta |
|---|---|---|
| **Q-3** Sinal e alcance de `vAjusteBCIBSCBSComExt` na base do IBS e da CBS | NT SE/CGNFS-e 009, seção 2.3, e aba LEIAUTE do Anexo VI v1.04.01 | Segue o Anexo: soma o campo à `vBC`, com o sinal positivo |
| **Q-5** Caminho do grupo `gIBSCBSAjuste`: `IBSCBS/valores/trib/` (NT e matriz) ou `IBSCBS/valores/trib/gIBSCBS/` (aba LEIAUTE) | NT 009, seção 2.2, matriz de ajuste e aba LEIAUTE | Segue a aba LEIAUTE (com `gIBSCBS`) |
| **Q-12** Quando vale `regApIBSCBSSN` = 2 (CBS pelo Simples Nacional e IBS pelo regime regular) | NT 009, seção 2.4 | Guarda o que o contribuinte declarou; a hipótese do excesso do sublimite estadual fica registrada como leitura minha |
| **Q228-2** Erro **E2243** do ADN v1.1: "mesmo CNPJ base" contra a consulta por procuração de outra raiz (E2245) | Manual do ADN v1.1 (03/11/2026), consulta por procuração | Segue o texto da consulta por procuração e guarda o código de erro como o manual o publica |

As três primeiras só se resolvem por quem publica o leiaute: nenhum dos XSD enviados traz os grupos da NT 009 (os pacotes de 09/02/2026 e de 27/07/2026 são do leiaute 1.01). A quarta só se resolve por quem mantém o ADN.

## 2. Texto para enviar

**Assunto:** Dúvidas sobre o leiaute da DPS e da NFS-e com os grupos do IBS e da CBS (NT SE/CGNFS-e nº 009 e Anexo VI v1.04.01) e sobre a consulta do ADN (versão 1.1)

Prezados,

Somos a Mlegate, desenvolvedora de sistema de gestão que emitirá e receberá NFS-e pelo padrão nacional. Ao confrontar a Nota Técnica SE/CGNFS-e nº 009 (versão 1.0, de 04/06/2026) com o Anexo VI do leiaute (versão 1.04.01), e o Manual do ADN (versão 1.1) com ele mesmo, encontramos quatro pontos em que os textos divergem ou não dizem o suficiente. Pedimos a gentileza de esclarecê-los, indicando, se possível, a versão em que a resposta vale.

1. **Sinal e alcance do campo `vAjusteBCIBSCBSComExt`.** No Anexo VI, a base de cálculo do IBS e da CBS (`vBC`) soma esse campo, que no nome sugere uma redução e que tem valor positivo. A seção 2.3 da NT 009 apresenta a fórmula da `vBC` terminando em `vISSQN`, sem citar o campo. A fórmula do Anexo é a vigente? O campo reduz ou aumenta a base, em que sinal deve ser informado e para quais operações (comércio exterior) ele se aplica?

2. **Caminho do grupo `gIBSCBSAjuste`.** A seção 2.2 da NT 009 e a matriz de ajuste do Anexo VI situam o grupo em `IBSCBS/valores/trib/`. A aba LEIAUTE do mesmo Anexo o situa em `IBSCBS/valores/trib/gIBSCBS/`. Qual é o caminho correto no XML?

3. **Valor 2 do campo `regApIBSCBSSN`.** A seção 2.4 da NT 009 confirma os três valores e seus textos, mas não diz em que situação se informa o valor 2 (CBS apurada pelo Simples Nacional e IBS pelo regime regular). Trata-se do contribuinte que ultrapassou o sublimite estadual, ou de outra hipótese? Existe regra de validação que condicione o valor 2 a algum evento ou data?

4. **Erro E2243 na consulta do ADN (versão 1.1).** O Manual do ADN v1.1 diz, no erro E2243, que o CNPJ informado na consulta "deve ter o mesmo CNPJ base" do solicitante. O mesmo manual, porém, autoriza a consulta de outra raiz de CNPJ mediante procuração (erro E2245 para a procuração inválida). Para a consulta por procuração, vale a exigência de mesmo CNPJ base do E2243 ou a regra da procuração? Se o E2243 se aplica só à consulta sem procuração, o texto do erro deve ser entendido assim?

Aguardamos o retorno e agradecemos a atenção.

Atenciosamente,
Alberto Beyeler
Mlegate · [CNPJ] · [telefone e e-mail de contato]

## 3. Antes de enviar

- **O canal é seu:** não confirmei o canal de atendimento do Comitê Gestor da NFS-e nem o prazo de resposta. O texto serve para e-mail, formulário ou chamado.
- **Preencha** CNPJ e contato; deixei entre colchetes porque não os tenho.
- **Se quiser, acrescente** a Q-13 (cronograma de produção do leiaute 1.04): a NT diz que o cronograma sai "nas próximas semanas" e a regra E0855 fala em 01/10/2026. Não incluí, porque você aprovou só os pontos acima.
- Traga a resposta ou o número do protocolo e atualizo os documentos 41, 227 e 229.

## 4. Limites

- O texto reproduz a minha leitura da NT 009, do Anexo VI v1.04.01 e do Manual do ADN v1.1 feita nos documentos 41, 227 e 229; **não reli esses arquivos nesta sessão** (não estão neste ambiente). A redação do item 4 segue a descrição do achado no documento 229; confira o texto exato do E2243 e do E2245 no manual antes de enviar.
- A hipótese do excesso do sublimite estadual para o valor 2 é minha e **não** foi colocada na pergunta como fato.

