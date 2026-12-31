# MO-05 Motor de Documentos Fiscais Eletrônicos (NF-e, NFC-e, CT-e, MDF-e, NFCom, BP-e): destino MO-05

*Mlegate · ERP · 07/12/2026 · versão 3*

*Este destino tem **2 volumes** (destino acima de 300 KB vira volumes, Q289-9). O **volume 1** (este) traz as seções 1 a 5 e o texto inteiro dos documentos 34, 40, 42 (leiautes oficiais, NFCom, CT-e e MDF-e). O **volume 2** traz os documentos 161, 162, 163, 164, 165, 232, 234, 241, 243 (notas e informes de novembro, BP-e, entrada de NFGás e NF3e e as comparações das notas técnicas). Os volumes foram divididos por tamanho e por data.*

*Versão 3 (07/12/2026): você escreveu **«proximo passo»** (D-N813). O **documento 292** (**desenho da NF-e Ouro e da DAO**, a partir do pacote de esquemas XSD v1.00.01, versão 2) estava **sem destino** e é dos documentos fiscais eletrônicos; **entrou no volume 2, inteiro e sem alteração**, como **proposta guardada**. **O que ele diz (resumo meu, vale o texto):** o pacote traz dois documentos novos (a **NF-e Ouro**, cujo grupo de informações **ainda está vazio** no esquema, e a **DAO**, com leiaute completo); o dicionário **não tem nada sobre ouro**, salvo `Mov_Mit_Debito.Codigo_Municipio_Ouro`; o documento propõe **sete entidades novas e dez domínios novos**. **Você respondeu «seguir com a recomendação» à Q292-1 (D-N802):** nenhum cliente ou operação da Mlegate emite ou recebe DAO ou NF-e Ouro por ora, então **nada foi consolidado**; a Q292-2 deixou de valer e as Q292-3 e Q292-4 ficam guardadas, sem ação. **As sete entidades propostas NÃO estão contadas na seção 3** (o dicionário não as tem). **Os outros números e as outras seções deste volume não mudaram.** **Nada foi aplicado ao dicionário** (revisão 74). **Também corrigi** a frase da seção 4 que dizia que as Q-N5-1 a Q-N5-7 não estavam no documento 38: **estão, na seção 1.65.***

*Versão 2 (07/12/2026): você mandou os **novos arquivos das notas fiscais** (NT 2025.002 **v1.60**, NT 2026.011 **v1.00** com os 32 eventos do IBS e da CBS, NT 2026.010 **v1.10** do DANFE da NF-e, NT 2026.005, 2026.006 e 2026.008 com a data de produção movida para 14/12/2026, pacote **PL_010i v1.02**, **Manual do DANFE da NFC-e v6.1** e outros). Li esses arquivos e registrei na **nova seção 2.9** o que mudou, o que o dicionário (revisão 73) **não tem**, as perguntas novas (seção 4) e os limites (seção 5, limites 9 a 13). **Nada foi aplicado ao dicionário.** **Os doze documentos continuam inteiros e sem alteração.***

*Os **doze documentos** deste destino (mais o **292**, acrescentado na versão 3) são os que o plano (documento 289, versão 10) deu ao MO-05: **34, 40, 42, 161, 162, 163, 164, 165, 232, 234, 241 e 243**. Entram **inteiros e sem alteração** (os títulos descem um nível; a linha de autoria com a data de cada um vem antes do texto). Os três primeiros (**34, 40 e 42**) eu os li na cópia do repositório (`Documentacao-ERP\documentos`; não estão na pasta `Documentacao-ERP-completa\documentos`), com final de linha do Windows, que normalizei para o do Linux (só o final de linha mudou); os outros nove vieram da pasta `Documentacao-ERP-completa\documentos`. **Nenhum precisou de conversão do Word.** O **42** (CT-e e MDF-e) é o maior, com cerca de 93 KB. O **34** traz também a parte da **NFS-e Nacional** (seção 5), que o plano deixou aqui por inteiro; o motor da NFS-e é o **MO-06**.*

# 1. O que o motor faz

É o **motor que monta, assina, transmite e acompanha os documentos fiscais eletrônicos e recebe os que chegam**: **NF-e e NFC-e** (modelos 55 e 65), **CT-e** (57) e **MDF-e** (58), **BP-e** (63), **NFCom** (62) e, só como **entrada**, **NFCom, NFAg (75), NFGás (76) e NF3e (66)**. Dos doze documentos: **(1)** a **cobertura dos leiautes oficiais** da NF-e e da NFC-e contra o dicionário (documento 34); **(2)** o **desenho da NFCom** (40) e do **CT-e e do MDF-e** com a NT 2026.004 do IBS e da CBS (42); **(3)** as **notas técnicas e informes de novembro de 2026** (161, 162 e 163: Ato Técnico Conjunto nº 10, tabelas de meios de pagamento, CFOP e NCM, e a NT 2026.005 do Simples Nacional); **(4)** o **BP-e** (164) e a **entrada de NFGás e NF3e** (165); **(5)** a **comparação das notas técnicas** (232), a **revisão 50** (234), os **esquemas ativos** da NF-e (241) e a **conferência do DANFE da NFC-e** (243). O que **não** é deste destino: a **NFS-e** (MO-06), os **tributos** que o documento calcula (CBS, IBS e IS no MO-08; ICMS e IPI no MO-10) e a **escrituração** (MO-10 e MO-11).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 17 (emissão e transmissão de DF-e): **parcial, 80%** (desenho 90, regras 80, código 60); **motor** nº 18 (recebimento de DF-e): **parcial, 80%** (desenho 90, regras 80, código 70), segundo o documento 246. O nº 17 do 246 inclui a **NFS-e**, que é do MO-06. Os percentuais **não foram recalculados** por esta reunião |
| **No dicionário** | **Aplicado.** O que os documentos ainda chamam de proposta **já entrou**, salvo o que a seção 3.3 lista |
| **Entidades ligadas ao motor** | **121**, com **1.814 campos** e **476 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Perguntas em aberto para você** | **Uma pergunta dos doze documentos** (Q234-3, estabelecimento sem Inscrição Estadual, 38, seção 1.48) e **o envio de materiais** (38, seção 3.2: o MOC e as tabelas do BP-e, o texto das NT do RTC e outros). Todas as demais perguntas dos documentos foram respondidas e aplicadas (seção 4) |
| **Perguntas à equipe** | **Q162-E1 e E2, Q163-E1 e E2, Q164-E1 a E3, Q165-E1 a E5** (38, seções 3.3 a 3.5) e as pendências antigas dos documentos 40 e 42 (38, seção 3.1), **sem bloqueio** |
| **Perguntas para o contador** | Só no documento 188: **C93 a C97** (documentos 161 a 163), **C122 a C127** (BP-e) e **C128 a C132** (entrada de NFGás e NF3e). Fora do destino, mas ligada à NFCom: **C34** (NFCom nos registros D500 e D600 da EFD-Contribuições) |
| **Decisões** | Documento 14: D-N12 a D-N33 (os grupos especiais, o desenho de campos e as respostas de 05/10/2026); D-N52 a D-N57 (NFCom) e D-N66 a D-N72 (CT-e e MDF-e), «como recomendado» em 06/10/2026; D-N141 (NFCom e NFAg só de entrada); D-N450 a D-N453, D-N455 e D-N457 (Ato nº 10, ITs, NT 2026.004 e 2026.005 e a entrada de NFGás e NF3e); D-N454, D-N462 e D-N465 (BP-e e `Cad_Cclasstrib`); D-N601 a D-N604 (documentos 232 e 234); D-N621 a D-N628 (documentos 241 e 243 e as respostas de 18/11/2026) |
| **O que não está pronto** | **O DANFE** (de implementação, 246); **teste com XML real** (246); o **texto das NT do RTC** (NT 2026.004 v1.01 e NT 2026.005 de CT-e, NFCom e BP-e) e os **MOCs do BP-e, da NF3e e da NFCom** (só schemas vieram); as **datas das NT** (`BPE-NT-DATAS` e os parâmetros da entrada sem valor); o **evento 412140** (desenho provisório até haver o schema); os **eventos 420110 a 420170** (fora da emissão até haver NT); o **BP-e metropolitano**, a **onda 2 do CT-e** e a **emissão de NFCom** (só estrutura, sem uso; seção 3.3) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo e das respostas registradas no documento 14. **Vale o texto das origens** (volumes 1 e 2) e, onde houve resposta sua depois, o documento 14.*

## 2.1 Onde o motor se apoia

O **framework** dos documentos 33 e 34 atende **qualquer modelo por cadastro** (documento 42, seção 3): um modelo novo é **uma linha** em `Cad_Classe_Sistema` (domínio `modelo_documento_fiscal`), **uma versão** em `Cad_Dfe_Leiaute`, **uma ou mais linhas** em `Cad_Autoridade_Fiscal_Atendimento` e a **configuração do emitente** em `Cad_Dfe_Emitente_Configuracao`. A **regra legal é parâmetro com vigência** (`Cad_Dfe_Parametro_Regra`), **nunca código** (D-N70). A **nota fiscal** emitida é a **nota de saída** com itens; a **recebida**, a **nota de entrada**; e cada modelo ganha uma **extensão 1:1** (`Mov_Cte`, `Mov_Nfcom`, `Mov_Bpe`, `Mov_Nfgas_Entrada` e as outras) **só com o que é próprio dele**. O **MDF-e** fica **fora das notas** (não tem valor fiscal), ligado à Expedição. **NFC-e e NF-e ficam juntas** na mesma estrutura de nota; a diferença está **só no motor**, por modelo (D-N23, 12/10/2026).

## 2.2 A cobertura dos leiautes da NF-e e da NFC-e (documento 34)

Conferência **campo a campo** entre os arquivos oficiais que você enviou desde 04/10/2026 e o dicionário: **923 campos da NF-e e da NFC-e 4.00** (pacote PL_010f), **247 campos da DPS** e **77 do retorno** da NFS-e Nacional, **59 tipos de evento** e o DistDFe. Na NF-e e na NFC-e: **436 cobertos** por campos existentes, **101** pelas entidades novas do documento 33, **80 calculados** na emissão, **22 só no XML**, **63 a confirmar** e **221 lacunas** (IBS e CBS por item além do básico, diferimento, transporte, intermediador, compra governamental, nota de débito e de crédito, unidade tributável e os grupos especiais de item). Corrige a revisão 1 em vários pontos (por exemplo, **`finNFe` 5 é nota de crédito e 6, de débito**) e traz as **decisões D-N12 a D-N33** com as suas respostas de 05/10/2026: **«tudo agora»** para os grupos especiais de item (cerca de 70 campos) e para os complementos de imposto; **emissão de eventos de terceiros pelo ERP**, com **pré-validação** (`Cad_Dfe_Evento_*`); **Sefin Nacional e ADN** como autoridades separadas; **antecipar NFAg, NFCom e créditos de IPTU**; e **NFC-e junto com a NF-e**. **Limite do próprio documento:** o schema da PL_010g (campos das NT 2026.006 e 2026.008) **ainda não tinha chegado** nessa data; ele chegou depois (232).

## 2.3 NFCom (documento 40)

**326 linhas de leiaute** do modelo 62: **123 cobertas**, **69** pelas propostas dos documentos 33 e 34, **44 calculadas**, **13 só no XML**, **7 campos novos** e **70** que pedem entidade nova. A NFCom é **nota de saída** com extensão 1:1 (`Mov_Nfcom` e `Mov_Nfcom_Item`, D-N52), o **assinante** é o contrato da Gestão de Contratos mais código, tipo, serviço e terminais (`Cad_Nfcom_Assinante`, D-N53), e a **fatura** é entidade própria ligada ao título (`Mov_Nfcom_Fatura`). A **NT 2026.004** fixa datas e alíquotas de transição de 2026 a 2028, que entram **como parâmetros com vigência** (D-N56, esclarecida pela D-N95): homologação 13/10/2026 e produção 16/11/2026; ICMS previsto do pagamento antecipado em 01/02/2027 e 01/03/2027 (conflito de datas no texto, **P40-04**). A **IT 2025.002 v1.70** trouxe os **indicadores oficiais** do CST e do `cClassTrib` e o **catálogo de 13 códigos de crédito presumido** (`cCredPres`). **Nota de 13/10/2026 no topo do documento:** por decisão sua (D-N141), a NFCom e a NFAg ficam **só como entrada**; o **desenho de emissão fica como reserva**.

## 2.4 CT-e e MDF-e (documento 42)

**355 linhas folha do MDF-e** e **1.270 do CT-e** (CT-e 57 com o Simplificado, CT-e OS, GTV-e, os modais e os eventos). **MDF-e:** 25 cobertas, 83 por propostas, 34 derivadas, 74 só no XML e **139 lacunas**; **CT-e:** 440 cobertas, 224 por propostas, 121 derivadas, 270 só no XML e **215 lacunas**. Desenho: o **CT-e emitido** é nota de saída com **um item de serviço** mais `Mov_Cte`; o **recebido**, nota de entrada mais `Mov_Cte`; o **MDF-e**, só `Mov_Mdfe` e filhas (**16 entidades novas** no desenho, D-N67). **Primeira onda** (D-N66): o framework dos quatro modelos (57, 58, 64 e 67), o **MDF-e rodoviário**, o **CT-e 57 rodoviário** emitido e recebido e os **eventos** que o ERP emite ou recebe; **a onda 2** (CT-e OS, GTV-e, CT-e Simplificado, aéreo, aquaviário, ferroviário, dutoviário e multimodal) **só com cliente da Mlegate** (D-N68). A **NT 2026.004** (RTC 1.00) elimina **EPEC e FS-DA** no CT-e, traz o valor líquido, a contingência offline, o **evento de crédito presumido do tomador (211110)** e reestrutura o **CT-e Simplificado** (16/11/2026 e 14/12/2026). **A NT se contradiz em três pontos** (datas do ICMS previsto, fórmula do total, redação do 211110), registrados como **Q-5, Q-6 e Q-7**, sem resolver. **Faltou material:** o Anexo I do MOC do CT-e, os pacotes anteriores de schemas e o texto das NT do MDF-e.

## 2.5 As notas e os informes de 03/11/2026 (documentos 161, 162 e 163)

O **161** compara o **Ato Técnico Conjunto nº 10/2026** (DOU de 29/10/2026), que aprova **dez conjuntos de documentação**, e o **IT 2025.002 v1.71** (que quase não muda: ativa o indicador de uso na DIR para os `cClassTrib` 410003 e 410999) com o dicionário: **+2 campos em `Cad_Cclasstrib`** (o grupo da diferença do biocombustível e o código do anexo técnico; Q161-1 e Q161-2, «sim», D-N465) e duas correções de texto. O **162** lê quatro informes: o vínculo de pagamento só aceita os **meios 15, 17, 18, 20, 23 e 24** (outro dá rejeição 1003), o CFOP v2.10 (`indExcIBSCBS`, que já existia), o NCM (uma inclusão de 01/10/2026) e a **NF-e ABI** (Tabela de Códigos v1.01 e o **evento de desfazimento da alienação**, sem campo novo). O **163** lê a **NT 2026.005 v1.00** (Simples Nacional na NF-e e na NFC-e) e a **NT 2026.004 v1.00 e v1.01** (CNPJ alfanumérico): a 2026.005 cria `tpRegimeIBSCBS` (derivável do que já existe), `cAtivSN` (**+1 campo** no item), o grupo `gTribSN` (cabe no complemento da apuração do item) e o **evento 412140** do Fisco (**+1 entidade, `Mov_Dfe_Evento_Simples_Item`**, provisória); produção em **16/11/2026**. **O 163 corrige o 161**, que tinha o Simples da NF-e a partir de 01/01/2027 e o evento sem número. **Há duas NT 2026.004** (a da NF-e, de CNPJ alfanumérico, e a do RTC, para CT-e, NFCom, BP-e, NF3e, NFAg e NFGás, **que não chegou**).

## 2.6 BP-e e entrada de NFGás e NF3e (documentos 164 e 165)

O **164** desenha o **BP-e (modelo 63)** a partir dos schemas de quatro NT: **três leiautes** (`BPe` rodoviário, aquaviário e ferroviário; `BPeTA`, aéreo; `BPeTM`, metropolitano) e oito eventos. É **nota de saída modelo 63 com um item de serviço** (um por trecho no metropolitano) mais `Mov_Bpe`, como o CT-e (D-N67); **os códigos colidem entre modais e entre modelos** (por exemplo, `tpComp` 06 é «serviço de venda integrada» no rodoviário e «bagagem» no aéreo; a forma de pagamento do BP-e tem tabela própria), então os **domínios são por modal e por modelo**. Respostas de 03/11/2026 (Q164-1 a Q164-12, «seguir com todas as recomendações», D-N462): **rodoviário, aquaviário e ferroviário agora, e o metropolitano só com cliente**. O **165** desenha a **entrada de NFGás (76) e NF3e (66)** como nota de entrada com extensão 1:1 por modelo (**15 entidades novas, 159 campos**; Q165-1 a Q165-12, «sim para todas», D-N457), confere **NFAg e NFCom** contra as NT 2026.001 a 2026.005 (NFAg: faturamento agregado e agregador, `tpFat` 4 e 5; **4 campos** em entidades existentes) e registra que a **NT 2026.005 do CT-e** (Simples) **não cria campo**. **Achados do 165:** a finalidade 3 da NF3e está **descontinuada** no schema, que ainda traz o grupo de ajuste; o **MOC da NFAg 1.00l está atrás do schema**; os **motivos de substituição mudam por modelo** (NFGás 01 a 06, NF3e 01 a 05, NFAg 01 a 09).

## 2.7 As notas técnicas da NF-e e da NFC-e (documentos 232, 234, 241 e 243)

O **232** comparou **45 PDFs de NT** (34 notas distintas; a NT 2025.002 de **v1.00 a v1.53**), os manuais e cerca de **40 pacotes de esquemas** (PL_009q e PL_010b a PL_010h) com o dicionário na revisão 48. **Achou** três grupos: o que fecha pontos provisórios dos documentos 230 e 231; o que falta como **carga** (17 linhas de CFOP da NFC-e e da devolução, 66 do `cBenef` por UF segundo a revisão 3 do próprio documento, prazo de 90 dias da manifestação e códigos de retorno) e o que falta como **estrutura**: **1 entidade** (`Mov_Dfe_Evento_Pagamento`, 14 campos, detalhe de pagamento do evento ECONF 110750) e **6 campos** (quatro no grupo de pagamento, um em `Cad_Dfe_Evento_Tipo` e `Indicador_Deduz_Desoneracao` no item). Montou também a **linha do tempo da NT 2025.002** e a **cadeia dos esquemas**. Sua mensagem de 17/11/2026 fixou que **o MOC 7.0 (novembro de 2020), reformado por NT, é a base das regras** (D-N602). O **234** é o **desenho e a consolidação da revisão 50** (só a Q231-2, **3 campos**): emitente **contribuinte exclusivo do IBS e da CBS, sem IE** (NT 2026.007 v1.11, produção desde 16/11/2026), a regra NA01-20 e as cinco 3BA02, o **DFeReferenciado na devolução** (cabeçalho ou item, nunca os dois) e o **fim da denegação** por irregularidade do emitente. O **241** leu os **251 XSD** dos esquemas ativos: **de 1.055 para 1.130 caminhos** entre a PL_010d e a PL_010h (+99 e −24; **87 dos 99 já cobertos**), 44 eventos sem código novo, e levantou **8 pontos** (Q241-1 a Q241-8). O **243** lê o DANFE NFC-e v4.1, o MOC 6.0, o EPEC da NFC-e e o PL_008i2 (**versões históricas**, sem mudança) e abre a **Q243-1**, o **valor aproximado dos tributos** (Lei 12.741).

## 2.8 Regras que valem para o motor inteiro

1. **A regra legal é parâmetro com vigência** em `Cad_Dfe_Parametro_Regra` (D-N70); o **conflito entre textos** fica como parâmetro «a confirmar», e **vale o schema** sobre o MOC e sobre o texto da NT quando divergem.
2. **O ERP só não emite os eventos do Fisco** (D-N622); **emite os de terceiros** (manifestação do destinatário, evento de crédito presumido do tomador 211110) e **pré-valida** pelas três entidades `Cad_Dfe_Evento_*` (D-N16, D-N18, D-N23, D-N71).
3. **NFC-e e NF-e** têm a mesma estrutura de nota; **CT-e e BP-e** seguem o mesmo padrão (**nota de saída com item de serviço mais extensão 1:1**); **NFCom, NFAg, NFGás e NF3e** são **só de entrada** (D-N141).
4. **Domínios que colidem entre modelos ou modais** (BP-e, motivos de substituição, formas de pagamento) são **por modelo e por modal**.
5. **Valor aproximado dos tributos (Lei 12.741):** o **valor vai no item** e o **percentual é parâmetro com vigência**, por **NCM, NBS e filial** (D-N624 e D-N625); **quem mantém é o contador**, que **valida a tabela** e **altera só as linhas que mudaram** (D-N626). A entidade nasce **vazia** até haver a fonte.
6. **Manifestação do destinatário:** prazo de **90 dias** (Ajuste SINIEF 14/26) e **até 2 ocorrências** de cada evento conclusivo (Q232-4).
7. **Estabelecimento sem IE:** o campo `Contribuinte_Exclusivo_Ibs_Cbs` vale para ele, e o Motor só o marca com **CNPJ ativo e sem IE habilitada** (rejeição 163 se a consulta mostrar IE); **falta dizer qual estabelecimento e desde quando** (Q234-3).

## 2.9 Atualização de 07/12/2026: NT 2025.002 v1.60, NT 2026.011 (eventos), DANFE e notas curtas (leitura minha dos arquivos novos)

*Fonte: os arquivos que você mandou em dezembro de 2026, **lidos em texto** (extraí o texto dos PDFs, e dos pacotes de esquemas olhei os nomes e as versões). Tudo abaixo é **leitura minha** e vale menos que o texto oficial e que os doze documentos. **Não comparei campo a campo** a NT 2025.002 v1.60 com a v1.53 (não tenho o texto da v1.53 para isso): usei o **histórico de alterações da própria v1.60**, que lista o que mudou.*

**Os arquivos e o que são:**

| Arquivo | Versão e data | Situação |
|---|---|---|
| NT 2025.002-RTC (leiaute e regras da NF-e e da NFC-e com IBS, CBS e IS) | **v1.60, dezembro de 2026** | **Nova** (a v1.53 era de 10/2026) |
| NT 2026.011-RTC (**eventos** da NF-e e da NFC-e) | **v1.00, dezembro de 2026** | **Nova**: tira os eventos da NT 2025.002 |
| NT 2026.010 (DANFE da NF-e, reforma tributária) | **v1.10, dezembro de 2026** (a v1.00 era de outubro) | **Nova versão** |
| NT 2026.005 (Simples Nacional), 2026.006 (vinculação do pagamento, *split*) e 2026.008 (valor líquido) | v1.01, v1.02 e v1.02, novembro de 2026 | **Só mudou a data de produção** (14/12/2026) |
| Manual do DANFE da NFC-e, proposta IBS, CBS e IS | **v6.1** | **Novo** (o 243 leu a v4.1) |
| Pacotes de esquemas PL_010i (v1.02) e PL_010h (v1.03) | v1.02 e v1.03 | A **PL_010i é nova**; a PL_010h já estava no 232 |
| MOC 7.0 e Anexo I (novembro de 2020), Anexo II (DANFE e código de barras), Anexos III e IV (contingência da NF-e e da NFC-e), manuais de contingência off-line, manual do emissor, manual do usuário da SVRS, manual do SVAN, Manual de Boas Práticas da NFC-e (BP 2018.001) | as versões de sempre | **Reenvio**: pelo nome e pela versão são os que o 232 já listou. **Não consegui comparar o conteúdo** com as cópias de antes, então **não afirmo que são idênticos** |

**1. NT 2025.002 v1.60 (o que o histórico dela diz).** A v1.60 tem **dois degraus**. **Primeiro**, o **esquema com campos novos**: teste em **07/12/2026** e produção em **14/12/2026**. **Segundo**, um **bloco de regras de validação**: teste em **22/02/2027** e produção em **22/03/2027**. As datas de cada regra ficam em `Cad_Dfe_Parametro_Regra` com vigência (D-N70); nada fixo no programa.

- **Grupos criados (7):** `gIdentificacaoAdicional` do emitente (C23) e do destinatário (E21), `gContranotaPR` (C26), `identProd` (LC01), `gRedBC` (UB16a), `gPagAntecipado` (VD01) e `gRefNFe` (VD02).
- **Campos criados (7):** `cCIBObra` (E20), `nDPI` (I07), `indTransicao408` (UB56a), `gTransfCred/competApur` (UB106a), `gEstornoCred/dPerda` (UB118a), `xDecPag` (UB122a) e `DFeReferenciado/indRefPerda` (VC04).
- **Outras mudanças de leiaute:** novo `tpNFDebito` **09** (retorno por recusa parcial na entrega, B25.1); o grupo de **notas de antecipação de pagamento** sai do cabeçalho (BC) e vai para o **item** (VD); o total `vBCIBSCBS` (W35) passa a ser **facultativo**; `indBemMovelUsado` (I17c) ganha as opções **2 e 3**; o `DFeReferenciado` (VC01) aceita **várias ocorrências** na nota de débito de perda em estoque.
- **Regras de validação do primeiro degrau:** **3 criadas** (B25.1-30, UB16a-10 e UB122a-05), **37 alteradas**, **4 removidas** (B25.2-40, B34-10, BB02-10 e W35-10) e 11 só com ajuste de redação (contagem minha na lista da NT). O **segundo degrau** cria e altera **dezenas** de regras (campos de identificação adicional, `gContranotaPR`, `cCIBObra`, `nDPI`, `gRedBC`, `indTransicao408`, `dPerda`, `xDecPag`, `indRefPerda`, notas de antecipação no item e outras); **não contei uma a uma**.
- **Os eventos saíram da NT:** a v1.60 diz que os eventos «serão tratados em NT específica». É a **NT 2026.011** (item 2).

**2. NT 2026.011 v1.00 (os 32 eventos).** A NT **substitui** a parte de eventos da NT 2025.002 e **cria** eventos novos. Lista **32 eventos**; **todos autorizados na SVRS**, **exceto o 211122**, que é autorizado no **Ambiente Nacional**. A NT diz que as datas são as da **disponibilização do serviço**, **não** as da obrigatoriedade; a obrigatoriedade vem da legislação.

- **14 eventos novos em dois lotes.** **Lote 1** (teste em **11/01/2027**, produção em **18/01/2027**): **211122** (apropriação de crédito de CBS de bens recebidos em devolução de vendas anteriores a janeiro/2027), **211134** (aceite de crédito na apuração por nota de débito), **412150** (apresentação para desembaraço fiscal em área incentivada) e **412154** (conclusão do desembaraço). **Lote 2** (teste em **08/03/2027**, produção em **05/04/2027**): **112124** (tributo de bem não internalizado em área incentivada), **112160** (informação de pagamento antecipado), **211114** e **211118** (estorno de crédito presumido, por nota e por evento), **211144** (estorno de crédito de combustível), **211154** e **211158** (estorno de crédito de bens e serviços que dependem de atividade do adquirente, apropriado por solicitação ou automaticamente), **211170** (IBS sobre entrada de bem em área incentivada), **211180** (percentuais de participação em consórcio) e **211190** (estorno de crédito, genérico).
- **11 eventos existentes com campos e regras atualizados:** 110001, 112110, 112130, 112150, 211110, 211124, 211128, 211130, 211140, 211150 e 212120. **Outros 7 só com a descrição mudada:** 112120, 112140, 211140, 211150, 212110, 412120 e 412130. **Não consegui dizer o que mudou nos campos dos 11**, porque o texto das versões anteriores dos eventos não está comigo (limite 10).
- **O 211120 já tinha sido eliminado** na v1.40 da NT 2025.002; **o 211110 teve o leiaute ajustado** na mesma versão.
- **Lote de eventos:** hoje o lote aceita **até 20 eventos**; a NT **orienta não compor lote** para estes eventos (um por requisição) e diz que o lote de eventos **deverá ser eliminado no futuro**. **Para o ERP (leitura minha):** enviar **um evento por transmissão** (`Mov_Dfe_Transmissao` com um item).
- **O evento 110300** (vinculação do pagamento, *split*) segue **especificado na NT 2026.006**, só listado aqui.

**3. As datas de produção das notas curtas.** A **NT 2026.005** (campos do Simples), a **2026.006** (grupo YC e evento 110300) e a **2026.008** (valor líquido do produto) **moveram a produção para 14/12/2026**. Ficam como estavam: a regra **NB01-30** da 2026.008 (teste em 01/02/2027 e produção em 01/03/2027), as regras **VB01-10 e VB01-20** (implementação futura, sem data) e o **evento de tributação do Simples (412140)** da 2026.005 (também implementação futura). **Valem os mesmos três pontos de antes: a data é parâmetro com vigência, o split só opera a partir de 2027 (a NT diz que os campos são «preparatórios») e não há exigência de usar os campos de split em 2026 em produção.**

**4. O DANFE.** **NT 2026.010 v1.10:** cria no DANFE da NF-e um campo para guardar o **preço unitário final anunciado ao adquirente** (o «valor de gôndola»), com impressão dos valores comerciais unitários e totais e **conciliação com `vNFTot` quando informado**; implantação **até 01/2027**. O leiaute traz o bloco **«Total do IBS/CBS/IS»** logo após o total do ICMS e do IPI, com `vCBS`, `vIBSUF`, `vIBSMun`, `vIS` e os quatro valores monofásicos, e a identificação do emitente passa a mostrar o `CRT`; **o «tipo de regime de apuração do IBS e da CBS» no DANFE espera a tag de uma NT futura**. **Manual do DANFE da NFC-e v6.1 (proposta):** o **valor unitário e o valor total do item** impressos passam a ser os do **preço de gôndola**, que **inclui IBS, CBS e IS**, **mesmo que difiram de `vUnCom` e de `vProd` do XML**, até o leiaute da NFC-e ganhar campos para os valores finais; o **bloco «tributos meramente informativos»** (totais de IBS, CBS e IS tirados **do XML**) vem **logo depois do «Valor a Pagar»** e das formas de pagamento; **a exibição por item é facultativa**, e **não se mostra valor fictício, estimado ou de tributo não informado**; no DANFE **resumido** (sem detalhe de itens) não há discriminação por item, **só os totais**. **O valor aproximado dos tributos** (Lei 12.741, `vTotTrib`) **continua separado** desse bloco (documento 243 e D-N624).

**5. O que isso muda nos documentos deste destino (leituras minhas, nada aplicado ao dicionário):**

1. **O documento 232 e o 241 se apoiam na NT 2025.002 até a v1.53** e na PL_010h: **a referência «mais nova» agora é a v1.60 e a PL_010i**. Os números do 241 (1.130 caminhos) **valem para a PL_010h**; **não li a PL_010i** além do nome e da versão (limite 11).
2. **A regra do motor «o ERP não emite os eventos do Fisco e emite os de terceiros» (seção 2.8, item 2) continua valendo**, e **ganha escopo**: dos 32 eventos, a NT dá o **autor** de cada um (**Emitente** nos 112xxx e no 110300; **Emitente ou Destinatário** em 112110, 211110, 211114, 211118 e 211122; **Destinatário** nos demais 2111xx; **Sucessora** nos 212110 e 212120; **Fisco** nos 412xxx; o 110001 segue o autor do evento cancelado). **Quais o ERP emite** depende de a legislação tornar o registro obrigatório; **a NT diz que a obrigatoriedade vem da legislação**.
3. **O catálogo de eventos do dicionário** (`Cad_Dfe_Evento_Tipo`, carga mais recente que li, a **Carga49**, com 54 linhas) **não tem 14 códigos da NT 2026.011: 112124, 112160, 211114, 211118, 211122, 211134, 211144, 211154, 211158, 211170, 211180, 211190, 412150 e 412154**. Os outros 18 já estão (os que mudaram de campos ou de regras **não comparei**).
4. **As regras de validação do dicionário** (`Cad_Dfe_Parametro_Regra_NFe`, 193 linhas na Carga50) **são da v1.53**: **a v1.60 muda** dezenas delas e **remove 4**. A carga precisa de uma nova rodada quando você mandar consolidar.
5. **A NT 2026.007 (emitente sem IE) não mudou**; **o 234 e a Q234-3 seguem como estão**.
6. **O pagamento antecipado** aparece em **três lugares novos**: o grupo VD (item) da v1.60, o evento **112160** e o grupo **NB** (ICMS previsto no pagamento antecipado, NT 2026.008). **No dicionário só achei** `Chave_Dfe_Pagamento_Antecipado` e `Numero_Item_Pagamento_Antecipado` em `Mov_Nota_Fiscal_Entrada_Item` (a nota de saída não aparece na busca por nome).

**6. Conferência com o dicionário (revisão 73), por nome de campo.** Busquei no índice de colunas do dicionário (**7.967 nomes distintos**) o sentido de cada item da v1.60 e das NTs curtas. **Não achei coluna com o mesmo sentido** para: `nDPI` (corrigido em 23/12/2026: é o Demonstrativo de Produto Internado, da Zona Franca, e não a declaração de importação; documento 351), `indTransicao408`, `gContranotaPR`, `dPerda` e `indRefPerda` (perda em estoque), `xDecPag`, `gRedBC`, `gIdentificacaoAdicional` do emitente e do destinatário e `identProd` (só achei `Cad_Operador_Estrangeiro_Identificacao_Adicional`, de outro assunto), o **valor líquido do produto** e o **ICMS previsto** da NT 2026.008, o campo do **preço de gôndola** do DANFE e `vNFTot`. **Achei coluna parecida, a conferir:** `cCIBObra` (há `Codigo_Cib` em `Cad_Imovel`, `Cad_Local_Operacao` e `Mov_Nfeabi_Imovel`), `competApur` (há `Competencia_Apuracao` em `Mov_Credito_Fiscal`), `indBemMovelUsado` com as opções 2 e 3 (`Indicador_Bem_Movel_Usado` já existe no item de entrada e de saída; **os valores não conferi**), `tpNFDebito` 09 (`Motivo_Recusa` em `Mov_Nota_Fiscal_Entrada`) e `cIndOp` (`ID_Indicador_Operacao` no item). **Este cruzamento é por nome, não por sentido campo a campo**: **uma lacuna aqui significa «não achei», não «não existe»**.

**Efeito mais provável (leitura minha):** o desenho do motor **não muda**. Mudam **a carga** (14 códigos de evento, regras da v1.60, códigos de retorno que a v1.60 criar) e **de 15 a 20 campos de estrutura** na nota de saída e de entrada, o que se mede **numa rodada de conferência por campo**, que **eu ainda não fiz** (pergunta Q-N5-5).

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades **que os doze documentos criam ou alteram e que só existem para os documentos fiscais eletrônicos**, mais o **framework** de autoridade, leiaute, regra, evento e transmissão, **inclusive entidades que os documentos não citam pelo nome** (os grupos A, B, D, F, I e J têm entradas assim; cada uma está marcada «não citada» na lista abaixo e o limite 6 da seção 5 diz o que isso significa). **Fora da contagem:** **70 entidades citadas nos documentos e não contadas**, por serem de **outros destinos** ou **compartilhadas**: **(a) NFS-e, ISS e DIMOB (MO-06 e MO-12):** `Cad_Local_Operacao`, `Cad_Nfse_Aliquota_Servico_Municipal`, `Cad_Nfse_Aliquota_Servico_Regime_Especial`, `Cad_Nfse_Beneficio_Municipal`, `Cad_Nfse_Convenio_Municipal`, `Cad_Nfse_Parametro_Alvo`, `Cad_Nfse_Retencao_Municipal`, `Cad_Servico_Tributacao_Nacional`, `Mov_Dimob_Operacao`, `Mov_Iss_Guia`, `Mov_Iss_Guia_Item`, `Mov_Nfse_Aceite`, `Mov_Nfse_Atividade_Evento`, `Mov_Nfse_Comercio_Exterior`, `Mov_Nfse_Decisao`, `Mov_Nfse_Dps`, `Mov_Nfse_Rps`, `Mov_Nfts`. **(b) Contadas no MO-08 (CBS, IBS e IS):** `Cad_Cclasstrib`, `Cad_Credito_Presumido_Ibs_Cbs`, `Cad_Habilitacao_Suframa`, `Cad_Indicador_Operacao`, `Cad_Lista_Legal_Item`, `Cad_Locacao_Obrigacao_Emissao`, `Cad_Participante_Regime_Ibs_Cbs`, `Mov_Nota_Fiscal_Saida_Compra_Governamental`. **(c) Contadas no MO-10 (ICMS, IPI e EFD):** `Cad_Beneficio_Fiscal_Icms`, `Mov_Apuracao_Tributo_Item_Parcela_Icms`, `Mov_Nota_Fiscal_Utilidade`. **(d) Cadastros e movimentos gerais de outros módulos** (participante, filial, município, estado, CFOP, CST, `Cad_Cclasstrib_Modelo` e `Cad_Cclasstrib_Documento`, alíquota, unidade, veículo, contrato, título, expedição, devolução, imobiliário e outros): `Cad_Aliquota`, `Cad_Aliquota_Combustivel`, `Cad_Ativo_Imobilizado`, `Cad_CFOP`, `Cad_Cclasstrib_Documento`, `Cad_Cclasstrib_Modelo`, `Cad_Classe_Sistema`, `Cad_Classificacao_Mercadoria`, `Cad_Combustivel_Mistura_Obrigatoria`, `Cad_Cst`, `Cad_Documento`, `Cad_Empresa_Perfil_Fiscal`, `Cad_Estado`, `Cad_Filial`, `Cad_Filial_Perfil_Fiscal`, `Cad_Gestao_Contrato`, `Cad_Imposto`, `Cad_Municipio`, `Cad_Participante`, `Cad_Participante_Dados_Bancarios`, `Cad_Participante_Documento_Fiscal`, `Cad_Participante_Email`, `Cad_Participante_Endereco`, `Cad_Participante_Inscricao`, `Cad_Participante_Situacao_Cnpj`, `Cad_Simples_Opcao`, `Cad_Unidade_Medida`, `Cad_Veiculo_Transporte`, `Mov_Aquisicao_Imovel`, `Mov_Credito_Fiscal`, `Mov_Devolucao_Compra_Item`, `Mov_Devolucao_Venda_Item`, `Mov_Expedicao_Saida`, `Mov_Expedicao_Trecho`, `Mov_Gestao_Contrato_Consumo`, `Mov_Gestao_Contrato_Medicao`, `Mov_Operacao_Imobiliaria`, `Mov_Reinf_Evento`, `Mov_Titulo`, `Mov_Titulo_Retencao`, `Mov_Transacao_Cartao`.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Framework dos DF-e: autoridades, leiautes, parâmetros de regra, códigos de retorno, séries | 11 | 139 | 34 |
| B. Documento fiscal comum, transmissão, distribuição, contingência, inutilização e consulta de cadastro | 12 | 157 | 40 |
| C. Eventos dos DF-e e vínculo com o pagamento | 9 | 150 | 27 |
| D. NF-e e NFC-e emitidas: nota de saída, item, pagamento, referências, tributo por item e percentual aproximado dos tributos | 14 | 382 | 120 |
| E. Nota fiscal recebida (entrada) e suas referências | 4 | 209 | 53 |
| F. CT-e (modelo 57) e MDF-e (modelo 58) | 27 | 265 | 78 |
| G. BP-e (modelo 63) | 4 | 55 | 12 |
| H. NFCom (modelo 62) emitida: assinante, fatura, item e processos (emissão em reserva, D-N141) | 8 | 90 | 21 |
| I. Entrada de utilidades e comunicação: NFCom, NFAg, NFGas e NF3e, e ponto de serviço | 23 | 241 | 60 |
| J. NF-e ABI (modelo 77): origem nos documentos 62 e 63, fora deste destino | 9 | 126 | 31 |
| **Total** | **121** | **1814** | **476** |

**Entidades por grupo.** **A.** `Cad_Autoridade_Fiscal`, `Cad_Autoridade_Fiscal_Atendimento`, `Cad_Autoridade_Fiscal_Servico`, `Cad_Autoridade_Fiscal_Credencial` (não citada), `Cad_Dfe_Leiaute`, `Cad_Dfe_Parametro_Regra`, `Cad_Dfe_Codigo_Retorno`, `Cad_Dfe_Driver` (não citada), `Cad_Dfe_Emitente_Configuracao`, `Cad_Serie_Documento_Fiscal`, `Mov_Serie_Documento_Controle` (não citada). **B.** `Mov_Documento_Fiscal`, `Mov_Documento_Fiscal_Entrega_Xml` (não citada), `Mov_Dfe_Tarefa`, `Mov_Dfe_Transmissao`, `Mov_Dfe_Transmissao_Documento`, `Mov_Dfe_Distribuicao`, `Mov_Dfe_Distribuicao_Nsu`, `Mov_Dfe_Contingencia`, `Mov_Dfe_Inutilizacao`, `Mov_Dfe_Status_Servico` (não citada), `Mov_Consulta_Cadastro_Externo`, `Mov_Consulta_Cadastro_Externo_Campo`. **C.** `Cad_Dfe_Evento_Tipo`, `Cad_Dfe_Evento_Motivo`, `Cad_Dfe_Evento_Combinacao`, `Mov_Dfe_Evento`, `Mov_Dfe_Evento_Item`, `Mov_Dfe_Evento_Pagamento`, `Mov_Dfe_Evento_Adquirente`, `Mov_Dfe_Evento_Simples_Item`, `Mov_Dfe_Vinculo_Pagamento`. **D.** `Mov_Nota_Fiscal_Saida`, `Mov_Nota_Fiscal_Saida_Item`, `Mov_Nota_Fiscal_Saida_Pagamento`, `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Nota_Fiscal_Saida_Local`, `Mov_Nota_Fiscal_Saida_Autorizado_Xml`, `Mov_Nota_Fiscal_Saida_Agropecuario`, `Mov_Nota_Fiscal_Saida_Item_Observacao`, `Mov_Nota_Fiscal_Saida_Item_Referencia`, `Mov_Nota_Fiscal_Saida_Retencao_Transporte`, `Mov_Nota_Fiscal_Saida_Transporte_Veiculo`, `Mov_Apuracao_Tributo_Item`, `Mov_Apuracao_Tributo_Item_Complemento`, `Cad_Percentual_Tributos_Aproximados` (não citada). **E.** `Mov_Nota_Fiscal_Entrada`, `Mov_Nota_Fiscal_Entrada_Item`, `Mov_Nota_Fiscal_Entrada_Referenciada`, `Mov_Nota_Fiscal_Entrada_Fatura`. **F.** `Mov_Cte`, `Mov_Cte_Carga_Quantidade`, `Mov_Cte_Complemento`, `Mov_Cte_Componente_Valor`, `Mov_Cte_Documento_Anterior`, `Mov_Cte_Documento_Transportado`, `Mov_Cte_Entrega`, `Mov_Cte_Ordem_Coleta`, `Mov_Cte_Passagem`, `Mov_Mdfe`, `Mov_Mdfe_Ciot`, `Mov_Mdfe_Condutor`, `Mov_Mdfe_Contratante`, `Mov_Mdfe_Documento`, `Mov_Mdfe_Municipio`, `Mov_Mdfe_Pagamento_Componente`, `Mov_Mdfe_Pagamento_Frete`, `Mov_Mdfe_Pagamento_Parcela`, `Mov_Mdfe_Percurso`, `Mov_Mdfe_Reboque` (não citada), `Mov_Mdfe_Seguro`, `Mov_Mdfe_Seguro_Averbacao`, `Mov_Mdfe_Vale_Pedagio`, `Mov_Dfe_Lacre`, `Mov_Dfe_Observacao`, `Mov_Dfe_Produto_Perigoso`, `Mov_Dfe_Unidade_Transporte`. **G.** `Mov_Bpe`, `Mov_Bpe_Viagem`, `Mov_Bpe_Componente`, `Mov_Bpe_Evento`. **H.** `Mov_Nfcom`, `Mov_Nfcom_Fatura`, `Mov_Nfcom_Item`, `Mov_Nfcom_Item_Processo`, `Mov_Nfcom_Item_Processo_Numero`, `Cad_Nfcom_Assinante`, `Cad_Nfcom_Assinante_Terminal`, `Cad_Nfcom_Classificacao_Servico`. **I.** `Cad_Ponto_Servico_Utilidade`, `Cad_Ponto_Servico_Identificador`, `Mov_Nfcom_Entrada` (não citada), `Mov_Nfcom_Entrada_Item`, `Mov_Nfag_Entrada`, `Mov_Nfag_Entrada_Item`, `Mov_Nfag_Entrada_Medidor` (não citada), `Mov_Nfag_Entrada_Item_Medicao` (não citada), `Mov_Nfgas_Entrada`, `Mov_Nfgas_Entrada_Item`, `Mov_Nfgas_Entrada_Item_Tarifa`, `Mov_Nfgas_Entrada_Medidor`, `Mov_Nfgas_Entrada_Item_Medicao`, `Mov_Nfgas_Entrada_Volume_Contratado`, `Mov_Nf3e_Entrada`, `Mov_Nf3e_Entrada_Item`, `Mov_Nf3e_Entrada_Item_Tarifa`, `Mov_Nf3e_Entrada_Item_Bandeira`, `Mov_Nf3e_Entrada_Grandeza_Contratada`, `Mov_Nf3e_Entrada_Medidor`, `Mov_Nf3e_Entrada_Item_Medicao`, `Mov_Nf3e_Entrada_Scee_Geradora`, `Mov_Nf3e_Entrada_Scee_Saldo`. **J.** `Mov_Nfeabi`, `Mov_Nfeabi_Parte` (não citada), `Mov_Nfeabi_Imovel` (não citada), `Mov_Nfeabi_Pagamento` (não citada), `Mov_Nfeabi_Corretagem` (não citada), `Mov_Nfeabi_Tributacao` (não citada), `Mov_Nfeabi_Referenciada` (não citada), `Mov_Nfeabi_Autorizado_Xml` (não citada), `Mov_Nfeabi_Evento_Parcela` (não citada).

**Campos que os documentos acrescentam a entidades que ficaram fora da contagem** não estão contados: os de `Cad_Cclasstrib` (documento 161), de `Cad_Filial_Perfil_Fiscal` (`Numero_Tar`, BP-e, documento 164) e de `Cad_CFOP` (`Indicador_Cte`, documento 42). Os campos acrescentados a entidades **dos grupos D e E** (por exemplo `Mov_Nota_Fiscal_Saida_Item.ID_Atividade_Simples`, `Indicador_Deduz_Desoneracao` em `Mov_Apuracao_Tributo_Item` e os dois campos do valor aproximado dos tributos) **já estão no total**.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| Framework dos DF-e, nota de saída e de entrada, CT-e, MDF-e e NFCom: entidades e campos dos documentos 33 a 46 (34, 40 e 42) | 3 (12/10/2026; relatório 47). O dicionário foi de 543 para 829 entidades na revisão | D-N12 a D-N33, D-N52 a D-N57 e D-N66 a D-N72 (respostas de 05 e 06/10/2026) |
| NF-e ABI (modelo 77) e o aceite do adquirente (documentos 62 e 63, fora deste destino) | 6 (13/10/2026) | D-N148 a D-N152 |
| Entrada de NFCom e NFAg, ponto de serviço e fatura (documentos 59, 60 e 64, fora deste destino) | 7 (13/10/2026) | D-N140 a D-N147 |
| Ato nº 10, ITs, NT 2026.004 e 2026.005 e a entrada de NFGás e NF3e: `Mov_Dfe_Evento_Simples_Item`, `ID_Atividade_Simples`, 15 entidades de NFGás e NF3e, domínios e textos (161, 162, 163 e 165) | 29 (relatório 166) | D-N450 a D-N453, D-N455, D-N457 e D-N458 |
| BP-e: `Mov_Bpe`, `Mov_Bpe_Viagem`, `Mov_Bpe_Componente` e `Mov_Bpe_Evento` (164); e os dois campos de `Cad_Cclasstrib` (161) | 30 (relatório 169) | D-N454, D-N462, D-N465 e D-N467 |
| Notas técnicas da NF-e e da NFC-e: `Mov_Dfe_Evento_Pagamento` e 20 campos, mais 107 linhas de regra e 31 de código de retorno em carga (232) | 49 | D-N601 a D-N603 |
| Emitente sem IE, NA01-20 e 3BA02, DFeReferenciado na devolução e fim da denegação do emitente: 3 campos (234) | 50 (a própria consolidação é o documento 234) | D-N604 |
| Esquemas ativos: consulta de GTIN no CCG, eventos Suframa, resposta do Fisco à prorrogação, hash, modos de consulta, diferença do biocombustível e monofásico ad valorem: 9 campos (241) | 53 (documento 242) | D-N621 e D-N622 |
| Valor aproximado dos tributos: `Cad_Percentual_Tributos_Aproximados` (vazia) e dois campos no item da nota de saída (243) | 54 (documento 244) | D-N623 a D-N627 |

*Leitura minha:* a coluna das revisões vem do registro das consolidações no documento 14; **não conferi entidade por entidade** contra os relatórios de cada revisão.

## 3.3 O que não está no dicionário

- **O BP-e metropolitano** (`BPeTM`: viagem, trecho e componente do metropolitano, com contadores de catraca): **só com cliente** (D-N462, Q164-1). O **aéreo entrou junto** (`Mov_Bpe` tem os campos do bilhete e `Mov_Bpe_Viagem`, o voo e os aeroportos); a sua leitura sobre o aéreo («pedi confirmação», D-N462) **não está registrada** como confirmada.
- **A onda 2 do CT-e**: **CT-e OS, GTV-e e os modais aéreo, aquaviário, ferroviário, dutoviário e multimodal** só com cliente (D-N68); o CT-e Simplificado tem a estrutura mínima de escrituração (`Mov_Cte_Simplificado_Prestacao`, contada no MO-10).
- **A emissão de NFCom e NFAg**: as entidades existem, **sem uso por ora** (D-N141); o ERP só **recebe**.
- **Recebimento de CT-e por NSU**: **não há schema de distribuição do CT-e** (Q-12 do documento 42); entra por chave informada ou por XML anexado.
- **Os parâmetros sem valor**: datas das NT do BP-e e da entrada (`BPE-NT-DATAS` e outros), as **alíquotas da CBS de 2027 e do IBS de 2029 em diante** (Q-4 do 42) e as tabelas de classificação do item (`cClass` de NFCom, NFGás e NF3e; `cClassTrib` do BP-e), **vazias** até as fontes chegarem.
- **O evento 412140**: `Mov_Dfe_Evento_Simples_Item` é **provisória** até o schema `e412140`. **Os eventos 420110 a 420170** ficam **fora da lista de emissão** até existir uma NT (D-N623).
- **O cálculo do monofásico ad valorem** e o **da diferença do biocombustível**: o dicionário **só guarda o que vem no XML** (Q241-6 e Q241-7); o texto da NT sobre o cálculo **não foi lido**.
- **O percentual aproximado dos tributos**: a entidade está **vazia** até haver a fonte da tabela (D-N627).
- **Da versão 2 (seção 2.9):** os **14 códigos de evento da NT 2026.011** (a lista está no item 3 da seção 2.9), os **campos e grupos novos da NT 2025.002 v1.60**, o **valor líquido**, o **ICMS previsto** e o **preço de gôndola** (NT 2026.008 e NT 2026.010 v1.10). **São lacunas por nome**; não medi campo a campo.
- **O DANFE**, a **assinatura de terceiros** (NFF e PAA, só se guarda o que aconteceu, D-N69) e **a transmissão em ambiente real** (nada foi testado com XML real, 246).

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você (38, seções 1.48 e 3.2):**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q234-3** | **Qual estabelecimento da Mlegate emite NF-e sem IE** (contribuinte exclusivo do IBS e da CBS), **desde quando**, e se ele tem alguma IE habilitada em outra UF? Você já confirmou que **existe** (D-N605) | Informar o estabelecimento (CNPJ ou filial) e a data; o Motor só marca o campo com CNPJ ativo e sem IE habilitada |
| **Q164-12 (envio)** | **O MOC do BP-e, o DABPE, o texto da NT 2026.004 v1.01 e das NT 2026.005 do BP-e e a tabela de `cClassTrib` do BP-e** (você respondeu que envia) | Enviar quando puder; sem eles os parâmetros do BP-e ficam sem valor (Q164-11) e o desenho dos domínios vale só pelo schema |
| **Q162-4 e Q163-5 (envio)** | As **notas que faltam** e as **tabelas** (CFOP v2.10, NCM em uso, Tabela de Códigos da NF-e ABI); você respondeu «sim» e **ainda não chegaram** (38, seção 3.2) | Enviar quando puder; sem pressa, só conferem o que li |
| **Texto das NT do RTC** (documento 165, Q165-12, e seção 3.2 do 38) | O **texto** da NT 2026.004 v1.01 e das NT 2026.001, .002, .004 e .005 de NFAg, NFGás, NF3e, NFCom e CT-e, os **MOCs da NF3e e da NFCom**, as tabelas de `cClass` do gás e da energia, o **Anexo I do MOC do CT-e** e a **tabela `cClass` e as URLs da NFCom** | Enviar quando puder; **não bloqueia** o que já entrou |

**À equipe, sem bloqueio:**

| Nº | Pergunta | Recomendação (o que o ERP faz enquanto isso) |
|---|---|---|
| **Q162-E1 e E2** | Conferir a **carga de NCM** contra o histórico do IT 2024.001 v2.40 (faltam as sucessões 1 de vários da v2.30; a data do NCM 85181020 foi conferida em 16/11/2026) e se o domínio `tPag` já tem os **códigos 23 (Pix automático) e 24 (TEF)** | Carga como publicada na tabela do portal; 23 e 24 provisórios no domínio do vínculo |
| **Q163-E1 e E2** | **Datas da NT 2026.004 da NF-e** (teste até 15/06/2026 na v1.01 e produção 01/07/2026, contra 06/04 e 06/07/2026 do documento 34) e **valores dos domínios** `tipo_receita_bruta_sn` e da atividade do Simples | Vale a data da v1.01, com vigência; carga como publicada |
| **Q164-E1** | **Datas das NT do BP-e** (homologação e produção) e a marca de 01/12/2026 do BP-e aéreo | `BPE-NT-DATAS` sem valor; a marca de 01/12/2026 fica como leitura anterior, não confirmada |
| **Q164-E2** | Conferir no DDL se `xPag` e `xBand` já existem em `Mov_Nota_Fiscal_Saida_Pagamento` | Contados como novos até a conferência |
| **Q164-E3** | O `indFornecimento` do BP-e metropolitano dispensa o «evento de confirmação de embarque», que não está nos schemas: ele existe? | Sem desenho |
| **Q165-E1** | Conferir no DDL se já existem os campos de nota antecipada em `Mov_Nota_Fiscal_Entrada_Item` e de nota em papel em `Mov_Nota_Fiscal_Entrada_Referenciada` | Contados como novos até a conferência |
| **Q165-E2** | **Eventos dos MOCs da NFGás e da NFAg** além de cancelamento, vínculo e Simples: ler e desenhar | Sem desenho |
| **Q165-E3** | O MOC da NFAg 1.00l **não cita `tpFat` 4 e 5** e o MOC da NFGás tem inconsistência sobre o `tpFat` (G47 e G60): confirmar com o autorizador | Vale o schema |
| **Q165-E4** | **Mapear classe, fase e tensão** às tabelas SPED 4.4.5, 4.4.2 e 4.4.3 usadas em `Mov_Nota_Fiscal_Utilidade` | Domínios por modelo até o mapa |
| **Q165-E5** | **Datas das NT** de NFAg, NFGás, NF3e, NFCom e CT-e (2026.001, .002, .004 e .005) | Sem valor em `Cad_Dfe_Leiaute` e nos parâmetros |
| **P40-04, P40-05, Q-5 e Q-6** (documentos 40 e 42; 38, seção 3.1) | **Conflito das datas e do total do documento** na NT 2026.004 (ICMS previsto; `vTotDFe`; data de obrigatoriedade do município do terminal principal) | Perguntar à Receita ou ao ENCAT; fórmula por ano em parâmetro «a confirmar» (em 2026 todas as leituras dão `vTPrest`) |
| **Q-N1 a Q-N11** (documento 40) | **MOC da NFCom**: versão nova, `cClass`, URLs por UF e divergências internas | Os domínios entram só com o código até o MOC |
| **Q-4, Q-8, Q-9, Q-10 e Q-15** (documento 42) | Alíquotas da CBS de 2027 e do IBS de 2029 em diante; `tpEmis` 4 e 5 ainda na tabela depois de eliminados; `procEmi` 3 como «aplicativo do SEBRAE» ou «do Fisco»; modelo 64 nos eventos 240180 e 240181; **série de evento 890 a 899** (rejeição 670) | Vale o texto da NT (eliminação); parâmetro sem valor; `CTE-SERIE-EVENTO-RESERVADA` **não criado** por falta de significado |

**Novas da versão 2 (leitura de dezembro de 2026; nenhuma delas bloqueia o que já entrou):**

| Nº | Pergunta | Recomendação (o que o ERP faz enquanto isso) |
|---|---|---|
| **Q-N5-1** | **Quais dos 32 eventos da NT 2026.011 o ERP emite?** A NT diz que o registro é obrigatório só **quando a legislação mandar**; a regra do motor é emitir os de terceiros (D-N622) | Levar ao contador no documento 188 (**só se você disser**; hoje nenhuma pergunta nova foi escrita lá). Até lá, **só o catálogo** (`Cad_Dfe_Evento_Tipo`), sem emissão |
| **Q-N5-2** | **Mandar o texto da NT 2025.002 v1.53 com os eventos**, ou autorizar comparar **só com o schema** dos 11 eventos que a NT 2026.011 atualiza | Enviar quando puder; sem o texto, **os 11 ficam como estão na carga** e o desenho dos 14 novos usa o texto da NT 2026.011 (que li) |
| **Q-N5-3** | **Registrar os 14 códigos de evento novos** e as datas de disponibilização (lote 1: teste 11/01/2027 e produção 18/01/2027; lote 2: teste 08/03/2027 e produção 05/04/2027) **na próxima consolidação?** | Sim, como **linhas de carga com vigência**, **após o «consolidar»**; **sem emissão** antes da produção |
| **Q-N5-4** | **Ler o texto dos 14 eventos novos em detalhe** (campos de cada um) antes de criar entidade, porque **só li a lista, as datas e as descrições** da NT 2026.011 | Rodada própria depois do «consolidar»; **só o que não couber** em `Mov_Dfe_Evento_*` vira estrutura nova |
| **Q-N5-5** | **Fazer a conferência campo a campo** da NT 2025.002 v1.60 e das NTs curtas contra a revisão 73 (**15 a 20 campos prováveis**, a seção 2.9, item 6) | Sim, **numa rodada separada**, antes de qualquer consolidação de campos; **por sentido**, não por nome |
| **Q-N5-6** | **Respondida em 10/12/2026 (D-N864): sim, emite NFC-e.** *(Pergunta original:)* **Mlegate ou algum cliente emite NFC-e?** O **DANFE NFC-e v6.1** (preço de gôndola no item e bloco «tributos meramente informativos») só importa se houver emissão | Se **não**, o DANFE da NFC-e fica **sem desenho** (como hoje). Se **sim**, guardar o **preço anunciado** no item e imprimir o bloco com os **totais do XML**; **sem valor estimado** |
| **Q-N5-7** | **Respondida em 10/12/2026 (D-N865): «guardar e calcular»; desenho no documento 315 (proposta).** *(Pergunta original:)* **O preço de gôndola** (NT 2026.010 v1.10 e DANFE NFC-e v6.1) **precisa de campo no dicionário**, ou o ERP o **recalcula** a partir de `vUnCom` e dos tributos? A NT 2026.010 diz que o DANFE da NF-e **cria um campo** para preservá-lo; o da NFC-e diz **«até a adequação do leiaute»** | Guardar como **campo do ERP** (não vai no XML), no item da nota de saída; **depende da Q-N5-6** para a NFC-e |

**Do contador, no documento 188:** **C93** (alíquotas padrão do IT v1.71), **C94** (desfazimento da alienação na NF-e ABI), **C95 a C97** (NT 2026.005: regime normal com opção pelo Simples indeferida e em discussão, o regime `hibrido_somente_cbs` sem linha na tabela da NT, e a compra governamental em 2027 e 2028); **C122 a C127** (BP-e: regime específico do transporte coletivo de passageiros, base de cálculo internacional, excesso de bagagem, `vTotDFe`, `vINSSRet` e o metropolitano); **C128 a C132** (entrada de NFGás e NF3e: crédito quando o emitente é do Simples, PIS e Cofins efetivos da NF3e, nota em papel referenciada, faturamento agregado e agregador, e os créditos do SCEE). **Limite:** não conferi quais delas o contador já respondeu; vale o 188. **Para os documentos 34, 40, 42, 232, 234, 241 e 243 não achei pergunta própria no 188** (busca por número do documento e por nome do assunto; **pode haver pergunta com outro título**).

**Perguntas dos documentos que já foram respondidas e aplicadas** (não estão abertas): **Q161-1 e Q161-2** (D-N465); **Q161-3** (fechada, «já foi enviada», D-N453); **Q162-1 a Q162-4** e **Q163-1 a Q163-5** (D-N453); **Q164-1 a Q164-12** (D-N462); **Q165-1 a Q165-12** (D-N457); **Q232-1 a Q232-11** (D-N603); **Q234-1 e Q234-2** (D-N605 e D-N606); **Q241-2 a Q241-8** (D-N622); **Q232-9** e a queda da **Q241-1** (documento 243, D-N623); **Q243-1 a Q243-3** (D-N624 a D-N626).

*Nenhuma pergunta nova nasceu da reunião que originou a versão 1. **A versão 2 acrescentou as sete perguntas Q-N5-1 a Q-N5-7** (acima), a partir dos arquivos de dezembro de 2026. **Estão agora no documento 38, seção 1.65** (registradas em 07/12/2026, depois desta versão).*

# 5. Fontes oficiais lidas e limites

**Lidas nos documentos de origem** (por quem os escreveu): os **schemas** da NF-e e da NFC-e (PL_009q e PL_010b a PL_010h, 251 XSD nos esquemas ativos), os pacotes de **BP-e** (quatro NT), **NFGás, NF3e, NFAg e NFCom** (NT 2026.001, .002, .004 e .005), **CT-e 4.00** (NT 2026.004, RTC 1.00, 47 XSD) e **MDF-e 3.00b** (três pacotes); o **MOC 7.0** da NF-e (Anexo I e Visão Geral, novembro de 2020), o **MOC 3.00b** do MDF-e, o **MOC 4.00** do CT-e, os **MOCs** da NFGás (1.00g) e da NFAg (1.00l) e a **v1.00a** da NFCom; **45 PDFs de NT** da NF-e e da NFC-e (NT 2025.002 de v1.00 a v1.53), o **Ato Técnico Conjunto nº 10/2026**, os **ITs 2025.002 v1.71, 2026.001, 2023.002, 2024.001 e 2026.003**, a **NT 2026.004 v1.00 e v1.01** e a **NT 2026.005 v1.00** da NF-e, a **NT 2026.005** do CT-e (PDF), o **Decreto 12.955/2026** (colado) e o **DANFE NFC-e v4.1**, o **MOC 6.0** e o **PL_008i2**.

**Lidas só por mim na versão 2 (dezembro de 2026):** a **NT 2025.002 v1.60**, a **NT 2026.011 v1.00**, a **NT 2026.010 v1.10**, as **NT 2026.005 v1.01, 2026.006 v1.02 e 2026.008 v1.02** e o **Manual do DANFE da NFC-e v6.1**, em texto; o **PL_010i v1.02** e o **PL_010h v1.03**, só pelos nomes e pelas versões.

**Limites que valem para tudo acima:**

1. **As leituras de norma são minhas e não foram conferidas** com o contador nem no Diário Oficial, salvo onde o documento de origem diz o contrário.
2. **Este resumo vem do início de cada documento, das tabelas-resumo e das respostas registradas.** Eu **não reli os cerca de 390 KB de texto** das origens para esta página; vale sempre o texto das origens.
3. **Os documentos 34, 40 e 42 são de outubro de 2026**, de quando o dicionário tinha **543 entidades** (e as entidades de CT-e, MDF-e e DF-e eram **propostas**, não existiam no `model.json`). As contagens deles valem para essa data; as de hoje estão na seção 3.1. Os de 03/11/2026 (161 a 165) trazem «revisão 28» no topo e os de 17 e 18/11/2026 (232, 234, 241 e 243), as revisões 48 a 53; **cada um traz no topo o que foi aplicado depois**.
4. **A cobertura por área** (221 lacunas da NF-e no documento 34; 139 e 215 nos CT-e e MDF-e do 42) **vale para o dia em que foi medida** e foi, em boa parte, **resolvida nas revisões 3 e seguintes**; **não refiz** a conferência contra a revisão 73.
5. **O documento 241 diz que a Q232-9 «segue aberta» e que a Q241-1 pede o pacote da NFC-e; o 243 fecha as duas** (D-N623): **vale o 243**. **O documento 161 tem dois pontos que o 163 corrige** (a data do Simples na NF-e, que era 01/01/2027 e é 16/11/2026, e o número do evento, que é 412140). **Os números de campos do 34 (923) e do 241 (1.130 caminhos) não se comparam**: o 241 diz que contou de outro modo.
6. **A lista de entidades da seção 3.1 é medida por citação** nos doze documentos, **completada por mim** com as entidades do mesmo assunto que eles **não citam pelo nome** (marcadas na lista como `(não citada)`), e **pode estar incompleta** ou incluir entidade que outro destino também reivindica. **As entidades da NF-e ABI (grupo J) e da entrada de NFCom e NFAg (parte do grupo I) vêm dos documentos 59 a 64**, que **não estão neste destino** (os números 59 a 83 são do conjunto «não achados» do plano, seção 5 do 289); por isso o desenho dessas partes **não está no texto abaixo**, só os efeitos delas nos documentos 162 e 165.
7. **O 38, seção 3.2, ainda lista como «não chegaram»** a **NT 2025.002 v1.53**, a **PL_010g** e as **NT 2026.007 e 2026.008** (**e agora também chegaram a v1.60, a NT 2026.011 e a PL_010i**); o documento 232 (17/11/2026, seções 2 e 11) registra que **chegaram**. **Leitura minha: a linha do 38 está desatualizada nesses itens; não a alterei** (o documento 38 só é atualizado com a referência a este destino).
8. **Documentos de DF-e que continuam em outros destinos:** a **NFS-e** (35, 41, 55, 227, 228, 230 e 245), no **MO-06**; as **tabelas externas do SPED** (43) e o **CNPJ alfanumérico** (50), no **MO-07**; o **DFe, o Simples e a DIMOB** (33), no **MO-12**; o **CBS e o IBS** que a nota carrega (36, 153, 156 a 158 e outros), no **MO-08**; as **consolidações das revisões** (166, 169, 233, 242, 244 e outras), nos **R2** e **R3**.

9. **A versão 2 (07/12/2026) lê textos e não valida nada contra o ambiente**: nenhum XML foi testado, e as datas de teste e de produção das NTs são **as dos arquivos**, que **podem mudar** (as notas curtas já tiveram a produção movida de 16/11/2026 para 14/12/2026).
10. **Não tenho o texto da NT 2025.002 v1.53 nem das versões anteriores dos eventos.** Por isso **não sei o que mudou nos campos dos 11 eventos atualizados** da NT 2026.011, e a v1.60 foi lida **pelo histórico dela**, não por comparação.
11. **Não li o PL_010i v1.02**: só o nome e a versão. **Não comparei** o esquema novo com a PL_010h do documento 241.
12. **Os reenvios** (MOC 7.0, Anexo I, Anexos II a IV, manuais de contingência, do emissor, da SVRS e do SVAN e BP 2018.001) **foram comparados com o que o 232 listou só pelo nome e pela versão**: **não afirmo que o conteúdo é o mesmo**.
13. **O cruzamento com o dicionário (seção 2.9, item 6) é por nome de coluna**, no índice de 7.967 nomes distintos da revisão 73: **uma ausência ali é «não achei»**.

# Origem: documento 34

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Cobertura dos Leiautes Oficiais (NF-e, NFC-e e NFS-e Nacional) contra o Dicionário — Documento 34 (revisão 2.5)

*Conferência campo a campo entre os arquivos oficiais que Alberto enviou (04/10/2026 em diante) e o que o dicionário já guarda, mais o que o documento 33 propôs. Revisão 2: incorpora as 20 Notas Técnicas, o pacote NFS-e Nacional v1.01 e as APIs do contribuinte. Revisão 2.1 (05/10/2026): incorpora a NT SE/CGNFS-e nº 007/2026 (seção 5.1) e registra as respostas de Alberto às decisões (seção 9). Revisão 2.2 (05/10/2026): triagem do reenvio de schemas e Notas Técnicas, o MOC da NF-e ABI (modelo 77), a NT conjunta do CNPJ alfanumérico e a NT 2021.002 da Nota Fiscal Fácil (seções 2, 7, 9 e 10). Revisão 2.4 (11/10/2026): chegaram o Anexo I e a Visão Geral do MOC da NFCom (v1.00a, de 01/2023), os schemas da NFS-e nacional de 27/07/2026 (leiaute 1.01, sem o 1.04) e o Guia da EFD-Contribuições; ver a seção 10 e os documentos 40, 41, 43 e 44. Revisão 2.3 (06/10/2026): Alberto respondeu a D-N51 ("só o framework agora") e os pacotes que chegaram depois resolveram boa parte da seção 10: NFCom (documento 40), NFS-e Nacional NT 009 (documento 41), CT-e e MDF-e (documento 42) e tabelas externas do SPED (documento 43); a IT 2025.002 passou à versão 1.70. Revisão 2.5 (13/10/2026): correções de texto pedidas pelos documentos 60 e 62, já consolidados no dicionário (revisões 6 e 7): NFAg é a Nota Fiscal de Água e Saneamento (modelo 75) e fica só como entrada (D-N141); a NF-e ABI passa a ter três eventos, `Site_Autorizador` já existe e a entidade de conteúdo foi desenhada pelo schema (D-N149, que supera a D-N51). Os números e as propostas das demais seções não mudam. Propostas de ajuste, nada consolidado: o dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

Esta revisão substitui a anterior. Ela confere **923 campos da NF-e e da NFC-e 4.00** (pacote PL_010f v1.04, mais os campos criados pelas NTs 2026.006 e 2026.008, cujo schema ainda não chegou), **247 campos da DPS** e **77 campos do retorno da NFS-e Nacional v1.01**, **59 tipos de evento** (26 clássicos da NF-e, 16 do IBS/CBS, 1 de split payment e 16 da NFS-e; 58 com schema) e as mensagens do DistDFe. A planilha que acompanha (Anexo_Leiautes_NFe_NFSe_vs_Dicionario_rev2.xlsx) traz cada campo com tipo, tamanho, ocorrência, valores válidos, descrição oficial e situação no dicionário, além de uma aba com as 20 NTs lidas.

**NF-e e NFC-e (923 campos):** 436 cobertos por campos existentes, 101 pelas entidades novas do documento 33, 80 calculados na emissão, 22 só no XML, 63 a confirmar e **221 lacunas reais**. As lacunas se concentram nos mesmos pontos da revisão 1 (IBS/CBS por item além do básico, diferimento, transporte, intermediador, compra governamental, nota de débito e de crédito, unidade tributável e grupos especiais de item), mais três que as NTs de 2026 trouxeram: a vinculação com a transação de pagamento (split payment), o valor líquido do item e o ICMS previsto no pagamento antecipado.

**NFS-e Nacional v1.01 (DPS, 247 campos):** 105 cobertos, 1 por entidade nova, 10 derivados, 129 lacunas e 2 a confirmar. Em relação à v1.00 a DPS ganhou 65 campos, perdeu 13 e alterou 21; o retorno passou de 39 para 77 campos. A maior parte do crescimento é o grupo IBSCBS. **O retorno (77 campos)** tem 35 cobertos, 9 derivados, 12 só no XML, 20 lacunas e 1 a confirmar.

**O que mudou em relação à revisão 1.** Corrigi erros da revisão 1 e incorporei fontes novas. A tabela abaixo lista cada correção, para você saber o que não vale mais.

| Ponto | Revisão 1 | Revisão 2 |
|---|---|---|
| Finalidade da NF-e (finNFe) | 5 = débito e 6 = crédito | **5 = nota de crédito e 6 = nota de débito** (conferido no schema PL_010f) |
| Evento 211120 | "Schema pendente" | **Eliminado pela NT 2025.002 v1.52.** Os eventos do IBS/CBS são 16 |
| Evento 110300 (split payment) | Não constava | Criado pela NT 2026.006 (vinculação da transação de pagamento). Schema e110300 ainda não recebido |
| Autor dos eventos da NFS-e | 105102 "Prestador"; 205204 "Sistema"; 305102 com lista de eventos | 105102 é gerado pelo sistema em nome do **município emissor**; 205204 é do **município de incidência**; 305102 leva **um único** codEvento |
| Formato de impressão (tpImp) | "Só no XML" | **Lacuna**: `tpImp = 6` (DANFE Simplificado Tipo 2) dispara cerca de 60 regras e é pré-requisito de `tpEmis = 9` na NF-e 55 |
| Unidade tributável (cEANTrib) | Mapeado em `Item.Gtin` | **Lacuna**: é outro GTIN (Gtin_Tributavel) |
| Segundo benefício do ICMS (cBenefRBC) | Mapeado em valor de desoneração | **Lacuna**: é um segundo código de benefício |
| QR Code da NFC-e | Só a versão 2.00 | A **versão 3** (NT 2025.001) não usa CSC; a assinatura só existe na contingência |
| Contingência | 8 valores em `tpEmis`, 4 formas | `tpEmis` tem 8 valores; o modelo 55 com DANFE Tipo 2 também pode usar `tpEmis = 9` (off-line) |
| NFS-e Nacional | v1.00, sem IBS/CBS | **v1.01** (fevereiro de 2026), com IBS/CBS, NIF e reembolso |
| Obra da NFS-e | Entidade nova `Mov_Nfse_Obra` | **Não criar**: `Cad_Local_Operacao` já guarda obra (código, CIB, inscrição imobiliária e endereço) |
| Evento de atividade (D-N13) | "Adiar" | Obrigatório para alguns serviços (item 12 da lista); passa para a decisão D-N21 |
| Código de serviço 99.03.01 | Documento 33: suposto por fonte secundária; revisão 2: "não consta na lista" | **Existe**: a NT 007/2026 lista 99.02.01, 99.03.01 a 99.03.05 e 99.04.01 (criados pela NT 005 de 19/11/2025). Ainda não estão na lista nacional da v1.01 nem liberados na plataforma |
| Início da locação na NFS-e Nacional | Documento 33: "a plataforma nacional opera desde 09/02/2026" | **Não**: 09/02/2026 é só a data da atualização de PIS/COFINS. A NT 007 diz que o layout e os emissores para os novos fatos geradores "ainda não estão disponíveis" e que o cronograma sairá no portal |

**Três avisos que ainda valem.** Primeiro, **o MOC 7.0 e o Anexo I da NF-e são de novembro de 2020** e anteriores à reforma; usei-os para regras gerais e o schema PL_010f para os campos. Segundo, a **NT 007/2026 chegou em 05/10/2026** (seção 5.1), mas não traz o leiaute da locação: ela confirma os códigos de serviço e diz que a evolução do layout ainda não está disponível. A nota do aluguel, que você decidiu que terá nota própria, só pode ser desenhada pelos campos genéricos da v1.01 (grupo `imovel`, `tpOper`, `gRefNFSe`) e pelos novos códigos de tributação, até chegar o anexo de locação.01 (grupo `imovel`, `tpOper`, `gRefNFSe`). Terceiro, os arquivos do **NFS-e Via** (rodovias) e os schemas antigos da NF-e (2008 a 2011) não foram usados: fora do escopo.

## 2. Fontes lidas e o que cada uma permitiu

| Fonte enviada | Versão | Uso |
|---|---|---|
| Schemas PL_010f (NF-e e NFC-e 4.00, com IBS/CBS), PL_010e (vale até 02/11/2026), PL_010d | v1.04, v1.02, v1.03 | Campos. **A PL_010f passa a ser obrigatória em produção em 03/11/2026**; a 010e deixa de valer em 02/11/2026 |
| 20 Notas Técnicas da NF-e (aba "Notas técnicas" da planilha) | 2014 a 2026 | Regras de validação, prazos, QR Code v3, contingência off-line, DANFE Tipo 2, split payment, valor líquido, contribuinte exclusivo do IBS/CBS |
| Eventos RTC (16 schemas) e pacotes de eventos clássicos | v1.00 a v1.02 | Campos de cada evento |
| NT SE/CGNFS-e nº 007, versão 1.0 (PDF de 10 páginas, 07/02/2026) | v1.0 | Campo `indZFMALC`, regras de PIS/COFINS, novos fatos geradores, numeração e NFS-e Via (seção 5.1). Os Anexos VI v1.03.00 e VII v1.01.00 que ela cita não chegaram |
| PL_NFeDistDFe_104, CCC (consulta de cadastro v2.00) | v1.01 | Distribuição por NSU e consulta de contribuintes |
| PL_NFAg 1.00b, 1.00c e 1.00d (Nota Fiscal de Água e Saneamento, NFAg, modelo 75) | v1.00 | Só leitura; **antecipada** junto com a NFCom (decisão D-N24: Alberto respondeu em 05/10/2026 "antecipar"); em 13/10/2026 a D-N141 limitou as duas à **entrada** (documento 60) |
| NFS-e Nacional v1.01: manuais do contribuinte (emissor público, APIs ADN, decisão administrativa e judicial, guia web), Anexos A, B, C, I a V e XSD 1.01 | v1.01 (02/2026) | DPS, retorno, eventos, API, parâmetros municipais |
| Página das APIs da NFS-e (atualizada em 20/08/2026) | atual | URLs de produção e produção restrita |
| MOC 7.0, Anexos I a IV, DANFE e QR Code da NFC-e, contingência off-line, SVRS, SVAN | 2020 a 2025 | Chave, contingência, QR Code 2.00 |
| **MOC NF-e ABI, Visão Geral** (modelo 77, Alienação de Bens Imóveis) | v1.00a (agosto/2026) | Chave, serviços, evento de cancelamento e regras da NF-e ABI (seção 7). **O Anexo I (leiaute e regras de validação) não veio** |
| **DFe NTCJ 2025.001, CNPJ alfanumérico** | v1.00 (homologação 06/04/2026, produção 06/07/2026) | Cálculo do DV da chave com CNPJ alfa, expressões regulares e código de barras (seção 7) |
| **NT 2021.002, Nota Fiscal Fácil** | v1.12 | Chave, faixas de série e grupos `infProdNFF`, `infProdEmb` e `infSolicNFF`; os campos já estavam na planilha como "só no XML" |
| BT 2019.001 v1.23, Eventos do Fisco | v1.23 | Schemas dos eventos de Insucesso de Entrega do CT-e (610190, 610191) e Registro de Passagem Automático do MDF-e (510630): **adiados com CT-e e MDF-e** |
| PL_NFeDistDFe_102 | v1.01 | Igual ao 104 salvo o atributo `NSU`, que é obrigatório no 102 e opcional no 104; vale o 104 |
| Reenvio de 05/10/2026 (cerca de 60 arquivos) | | **Triagem por hash e por número de NT:** eventos clássicos e GTIN são duplicados; PL_009g a 009q, PL_010b v1.00/1.20/1.30 e PL_010c são versões antigas já superadas pela PL_010f; as NTs 2025.002 v1.10/1.34/1.51, 2026.001 v1.02a, 2026.002 v1.10a e 2026.007 v1.00 são versões anteriores às que a planilha já usa. O schema do evento 211110 v1.40 (`gCredPresOper`, autor 1 ou 2) é o vigente, conforme a NT 2025.002 v1.52; a cópia do pacote Eventos_RTC com `gCredPres` e `gIBS` é a estrutura anterior |
| Não usados | | NFS-e Via; schemas NF-e 2008 a 2011 |

## 3. NF-e e NFC-e 4.00: cobertura por área

Legenda: **Coberto** = já existe campo no dicionário; **Entidade nova** = coberto pelas entidades do documento 33; **Derivado** = calculado na emissão, não grava; **Só no XML** = fica no XML autorizado, sem coluna; **Lacuna** = falta campo ou entidade; **Confirmar** = o campo parece existir, mas o mapeamento precisa da sua confirmação.

| Área | Campos | Coberto | Entidade nova | Derivado | Só no XML | Lacuna | Confirmar |
|---|---:|---:|---:|---:|---:|---:|---:|
| Identificação (ide) | 53 | 13 | 20 | 7 | 1 | 12 | 0 |
| Emitente (emit) | 21 | 21 | 0 | 0 | 0 | 0 | 0 |
| Locais, autorizados e avulsa | 45 | 0 | 34 | 0 | 11 | 0 | 0 |
| Destinatário (dest) | 20 | 20 | 0 | 0 | 0 | 0 | 0 |
| Item: produto (prod) | 67 | 18 | 26 | 2 | 5 | 14 | 2 |
| Item: grupos especiais (veículo, medicamento, arma, combustível, papel) | 53 | 0 | 0 | 0 | 0 | 53 | 0 |
| Item: IPI, II, PIS, COFINS, ISSQN e DIFAL | 85 | 84 | 0 | 1 | 0 | 0 | 0 |
| Item: ICMS (e ICMS-ST, FCP, monofásico) | 282 | 190 | 0 | 0 | 0 | 37 | 55 |
| Item: Imposto Seletivo | 8 | 8 | 0 | 0 | 0 | 0 | 0 |
| Item: IBS e CBS | 106 | 60 | 0 | 0 | 0 | 46 | 0 |
| Item: demais (info adicional, referências, devolução) | 8 | 0 | 0 | 1 | 0 | 7 | 0 |
| Totais | 74 | 7 | 0 | 67 | 0 | 0 | 0 |
| Transporte | 29 | 1 | 7 | 0 | 0 | 15 | 6 |
| Cobrança e pagamento | 26 | 7 | 14 | 0 | 0 | 5 | 0 |
| Demais grupos (intermediador, exportação, compra, cana, info adicional, responsável técnico, QR Code…) | 46 | 7 | 0 | 2 | 5 | 32 | 0 |
| **Total** | **923** | **436** | **101** | **80** | **22** | **221** | **63** |

Dois pontos de leitura. O ICMS tem 55 campos em "Confirmar": são os da substituição tributária (base, MVA, alíquota, valor, retido anteriormente, substituto). A linha de apuração (`Mov_Apuracao_Tributo_Item`) já tem base de ST, MVA e valor de ST retido, mas não marquei como coberto sem a sua confirmação do mapeamento linha a linha. E "Totais" tem 67 campos derivados porque todos são somas dos itens: o ERP calcula e não grava de novo.

## 4. Lacunas da NF-e e proposta para cada uma

As propostas usam as convenções do dicionário (vigência, texto com código, referência genérica). A numeração P-n é local deste documento.

| Nº | Lacuna (campos do XML) | Proposta |
|---|---|---|
| P-1 | Dados que a nota não tem: data de previsão de entrega, tipo de nota de débito e de crédito, indicador e participante intermediador, transportadora, informações complementares e do Fisco, empenho, pedido e contrato de compra pública, UF de saída e locais de exportação | Novos campos em `Mov_Nota_Fiscal_Saida`: Data_Previsao_Entrega, Tipo_Nota_Debito, Tipo_Nota_Credito, Indicador_Intermediador, ID_Participante_Intermediador, ID_Participante_Transportadora, Informacoes_Complementares, Informacoes_Fisco, Numero_Nota_Empenho, Numero_Pedido_Compra, Numero_Contrato, UF_Saida_Pais, Local_Exportacao e Local_Despacho. O domínio de Finalidade ganha **nota de crédito (5) e nota de débito (6)** |
| P-2 | Compra governamental e antecipação de pagamento (gCompraGov e gPagAntecipado) | Entidade nova `Mov_Nota_Fiscal_Saida_Compra_Governamental` (tipo do ente, percentual redutor, tipo da operação). O tipo de ente (`tpEnteGov`) e o tipo de operação (`tpOper`) também existem na NFS-e: na DPS ficam como campos de `Mov_Nfse_Dps` (P-8). Em `Mov_Nota_Fiscal_Saida_Referenciada`, o tipo de referência ganha compra_governamental_anterior e pagamento_antecipado |
| P-3 | Item: unidade, quantidade e valor tributáveis; **GTIN tributável**; bem móvel usado; pedido e item do cliente; FCI; doação; informação adicional; IPI devolvido | Novos campos em `Mov_Nota_Fiscal_Saida_Item`: Unidade_Tributavel, Quantidade_Tributavel, Valor_Unitario_Tributavel, **Gtin_Tributavel**, Indicador_Bem_Movel_Usado, Numero_Pedido_Cliente, Item_Pedido_Cliente, Numero_Fci, Indicador_Doacao, Informacoes_Adicionais_Item, Percentual_Devolvido e Valor_Ipi_Devolvido. A NT 2021.003 v1.50 valida os dois GTIN contra o Cadastro Centralizado (grupo V a partir de 01/09/2027) |
| P-3b | Item: observações do contribuinte e do Fisco (até 10) e documento fiscal referenciado por item | Entidades novas `Mov_Nota_Fiscal_Saida_Item_Observacao` e `Mov_Nota_Fiscal_Saida_Item_Referencia` |
| P-4 | Imposto por item sem lugar na linha de apuração: diferimento (ICMS e IBS/CBS), operação original, devolução de tributo (cashback), ICMS efetivo, crédito do Simples, tributação regular, tributação de compra governamental, crédito presumido da operação, alíquota zero da CBS na Zona Franca, transferência de crédito, ajuste de competência, estorno de crédito, **segundo benefício de ICMS (cBenefRBC)** e **ICMS previsto no pagamento antecipado (NT 2026.008)** | Uma entidade nova, **`Mov_Apuracao_Tributo_Item_Complemento`**, com uma linha por tipo de complemento (domínio fechado de **14 tipos**: diferimento, operação original, devolução de tributo, tributação regular, tributação de compra governamental, ICMS efetivo, crédito presumido da operação, crédito presumido de ICMS do produto, alíquota zero da CBS na Zona Franca, transferência de crédito, ajuste de competência, estorno de crédito, crédito do Simples e ICMS previsto no pagamento antecipado) e os campos Percentual, Base_Calculo, Valor, ID_Cst, ID_Cclasstrib, Competencia, Codigo_Classificacao, Numero_Processo e Condicao_Suspensiva. O segundo benefício de ICMS vira o campo `ID_Beneficio_Fiscal_Icms_Rbc` na linha de apuração |
| P-5 | Transporte: veículo, reboque, vagão, balsa e retenção de ICMS sobre o transporte | Entidades novas `Mov_Nota_Fiscal_Saida_Transporte_Veiculo` (liga a `Cad_Veiculo_Transporte` ou guarda placa, UF e RNTC) e `Mov_Nota_Fiscal_Saida_Retencao_Transporte` |
| P-6 | Agropecuário: guia de trânsito e receituário agronômico (NT 2024.003 v1.10: vários agrotóxicos por nota) | Entidade nova `Mov_Nota_Fiscal_Saida_Agropecuario`. Ver decisão D-N12 |
| P-7 | Grupos especiais de item: veículo novo (24 campos), combustível com ANP, encerrante e CIDE (21), medicamento (3), armamento (4), papel imprensa (1) e cana-de-açúcar (11) | Não proponho entidades agora. Ver decisão D-N12 |
| P-13 | **Vinculação com a transação de pagamento** (NT 2026.006, grupo YC `pag/gPgtoVinc` e evento 110300): número do pagamento, identificador da transação, meio de pagamento, CNPJ do recebedor e CNPJ base do PSP. Uso efetivo a partir de 2027; produção em 03/11/2026 | Entidade nova **`Mov_Dfe_Vinculo_Pagamento`** (ligada ao documento fiscal, com os campos do grupo e a chave do evento 110300 quando enviado). Não substitui o detPag (grupo YA) nem o intermediador (YB). A tabela de meios de pagamento (IT 2026.001) não chegou: o domínio fica aberto |
| P-14 | **Valor líquido do item** (NT 2026.008: vUnComLiq, vProdLiq e o total vProdLiqTot) | Campos novos em `Mov_Nota_Fiscal_Saida_Item`: Valor_Unitario_Liquido e Valor_Total_Liquido. O total é derivado. Produção em 03/11/2026 (regra NB01-30 em 01/03/2027) |
| P-15 | **DistDFe: resumo da NF-e** (resNFe), que chega antes do XML completo | `Mov_Documento_Fiscal` ganha Tipo_Conteudo (resumo ou completo), Situacao_Informada_Autoridade, Valor_Total_Informado, Identificacao_Emitente (CNPJ ou CPF, nome e IE) e ID_Participante_Emitente (opcional, para fornecedor ainda não cadastrado) |
| P-16 | **Formato de impressão, off-line e autorização com alerta** (NT 2026.002, 2026.003 e 2025.001): `tpImp`, `tpEmis = 9`, cStat 120 com até 5 alertas (grupo PR13), limite de NFC-e sem destinatário por UF, QR Code v3 | `Mov_Documento_Fiscal.ID_Formato_Impressao`; domínio de Tipo_Emissao com **off-line**; em `Mov_Dfe_Transmissao_Documento`, Codigo_Alerta (até 5) ou entidade filha (D-N23); `Cad_Dfe_Leiaute.Versao_Qrcode`; limite por UF em parâmetro com vigência |
| P-17 | **Contribuinte exclusivo do IBS/CBS** (NT 2026.007): emite NF-e 55 sem IE, autorizada só na SVRS, com validação na lista centralizada da RFB e no CCC | `emit/IE` passa a opcional na nota; `Cad_Autoridade_Fiscal_Atendimento` ganha o perfil "exclusivo IBS/CBS" apontando para a SVRS. Exemplos da própria NT: alienação de ativo imobilizado e transferência de bens entre estabelecimentos |

**O que já fica coberto sem mudança:** a CRT e o regime do emitente, o destinatário com indicador de IE, os locais de retirada e entrega, o pagamento (detPag), os volumes e lacres, a importação com adições, a exportação por item, o rastro, as referências a outras notas, o PIS, a COFINS, o IPI, o Imposto de Importação, o ISSQN, o DIFAL e o FCP, o Imposto Seletivo, o IBS e a CBS básicos (base, alíquota, redução, valor) e a monofasia. O QR Code e a chave de consulta saem de `Mov_Documento_Fiscal` e de `Cad_Autoridade_Fiscal_Servico`.

**Monofasia reformulada (NT 2025.002 v1.50).** O leiaute de combustíveis passou a ter **quatro componentes** (IBS e CBS monofásicos próprios e por retenção). O DANFE da NT 2026.010 imprime os quatro totais. Isso reforça a decisão D-N14: colunas ou complemento.

## 5. NFS-e Nacional v1.01 (DPS e retorno)

A v1.01 (fevereiro de 2026) alterou a estrutura em relação à v1.00 que usei na revisão 1. A DPS foi de 195 para 247 campos, com **65 campos novos**, **13 removidos** (por exemplo `opConsumServ` e o grupo de rodovias `lsadppu`) e 21 alterados. Os principais acréscimos: o grupo **IBSCBS** (finalidade, indicador de consumidor final, indicador de operação, tipo de operação e ente governamental, destinatário, imóvel, valores de reembolso e ressarcimento, CST e classificação tributária, diferimento, tributação regular e crédito presumido), o **NIF** do tomador, do prestador e do intermediário (até 40 posições), o código do imóvel no Cadastro Imobiliário Brasileiro (CIB) e o motivo de emissão por terceiro. Os domínios `tribISSQN` e `mdPrestacao` foram renumerados.

| Área | Campos | Coberto | Entidade nova | Derivado | Só no XML | Lacuna | Confirmar |
|---|---:|---:|---:|---:|---:|---:|---:|
| Identificação da DPS | 11 | 8 | 0 | 1 | 0 | 2 | 0 |
| Substituição | 3 | 1 | 0 | 0 | 0 | 2 | 0 |
| Prestador | 22 | 19 | 0 | 0 | 0 | 2 | 1 |
| Tomador | 19 | 17 | 0 | 0 | 0 | 2 | 0 |
| Intermediário | 19 | 0 | 0 | 0 | 0 | 19 | 0 |
| Serviço, obra e evento | 45 | 17 | 0 | 0 | 0 | 28 | 0 |
| Valores do serviço | 4 | 1 | 0 | 0 | 0 | 3 | 0 |
| Deduções e reduções | 36 | 0 | 0 | 0 | 0 | 36 | 0 |
| Tributação do ISSQN | 28 | 14 | 0 | 8 | 0 | 5 | 1 |
| IBS/CBS: identificação e imóvel | 34 | 26 | 1 | 1 | 0 | 6 | 0 |
| IBS/CBS: valores, reembolso e tributação | 26 | 2 | 0 | 0 | 0 | 24 | 0 |
| **Total** | **247** | **105** | **1** | **10** | **0** | **129** | **2** |

A identificação, o prestador, o tomador, o ISSQN, o PIS e a COFINS, as retenções, a obra (já tratada por `Cad_Local_Operacao`) e o imóvel estão cobertos. As lacunas e as propostas:

| Nº | Lacuna | Proposta |
|---|---|---|
| P-8 | Substituição (motivo e descrição), país do resultado, imunidade com tipo, benefício municipal (número de 14 dígitos), dedução total, valor recebido pelo intermediário, documentos de responsabilidade técnica, informações complementares, descontos, tipo de operação e ente governamental, destinatário, motivo de emissão por terceiro e nota rejeitada | Novos campos em `Mov_Nfse_Dps`: Codigo_Motivo_Substituicao, Descricao_Motivo_Substituicao, Pais_Resultado_Servico, Tipo_Imunidade, Numero_Beneficio_Municipal, Valor_Reducao_Base_Beneficio, Percentual_Reducao_Base_Beneficio, Percentual_Deducao, Valor_Deducao, Valor_Recebido_Intermediario, ID_Participante_Intermediario, Documento_Responsabilidade_Tecnica, Documento_Referencia, Informacoes_Complementares, Valor_Desconto_Condicionado, Valor_Desconto_Incondicionado, Tipo_Operacao_Pagamento (1 a 5), Tipo_Ente_Governamental, Indicador_Destinatario, ID_Participante_Destinatario, Motivo_Emissao_Ti, ID_Documento_Fiscal_Rejeitado e Chave_Nfse_Rejeitada. **Saem da proposta anterior** Local_Consumo_Servico (o campo `opConsumServ` deixou a DPS) e Tipo_Beneficio_Municipal (só existe no retorno) |
| P-9 | Documentos que justificam a dedução ou redução do ISSQN (34 campos por documento) e documentos do reembolso e ressarcimento do IBS/CBS (`gReeRepRes`, até 1000 por nota) | **Uma entidade só**, `Mov_Nfse_Deducao_Documento`, com o campo Finalidade {deducao_iss, reembolso_ibscbs}: as duas estruturas são parecidas (chave de NF-e ou NFS-e, nota municipal, documento fiscal de outro município, documento não fiscal, fornecedor com NIF, datas, tipo e valor). A alternativa é manter uma entidade irmã `Mov_Nfse_Reembolso_Documento`; recomendo unificar para não crescer o modelo |
| P-10 | Comércio exterior de serviços (10 campos) | Entidade nova `Mov_Nfse_Comercio_Exterior` |
| P-11 | Obra (CNO, CIB, inscrição imobiliária fiscal, endereço) | **Não criar `Mov_Nfse_Obra`.** `Cad_Local_Operacao` já guarda o local com Tipo_Local = obra, Codigo_Obra, Codigo_Cib e endereço; ganha só Inscricao_Imobiliaria_Fiscal e o valor `imovel` no tipo de local |
| P-12 | Atividade de evento (artístico, cultural, esportivo): nome, datas, identificador ou endereço | Entidade nova, renomeada para **`Mov_Nfse_Atividade_Evento`** (para não confundir com `Mov_Dfe_Evento`). O grupo é obrigatório conforme o código de tributação (item 12 da lista de serviços, como espetáculos teatrais). Ver D-N21 |
| P-18 | NIF (número de identificação fiscal estrangeiro, até 40 posições) e motivo de não informação | `Cad_Participante_Documento_Fiscal` com Tipo = nif e valor de até 40 posições (hoje 20) e Motivo_Nao_Nif {não informado, dispensado, não exigido} |
| P-19 | IBS/CBS na DPS e no retorno: CST, classificação, diferimento, tributação regular, tributação de compra governamental, crédito presumido, percentual redutor, indicador de operação (cIndOp, 6 dígitos) | Reaproveita `Mov_Apuracao_Tributo_Item` (CST e classificação) e `Mov_Apuracao_Tributo_Item_Complemento` (P-4): os 20 campos do retorno que hoje são lacuna viram linhas de complemento. `Mov_Nota_Fiscal_Saida_Item` ganha ID_Indicador_Operacao (a mesma tabela de 27 códigos do Anexo C) e o critério de local de operação passa a derivado |
| P-20 | Catálogo e parâmetros municipais: regra do local de incidência por serviço, exigência dos grupos de obra e de evento, localidades especiais (águas marítimas, exterior) | `Cad_Servico_Tributacao_Nacional` ganha Regra_Local_Incidencia {estabelecimento do prestador, local da prestação, estabelecimento do tomador, domicílio do emitente}, Exige_Grupo_Obra e Exige_Grupo_Evento (aba MUN.INCID_INFO.SERV. do Anexo B). `Cad_Municipio` aceita os códigos 0000000 (águas marítimas) e 999999 (exterior, só IBS/CBS) |
| fora | Infraestrutura e exploração de rodovia (lsadppu, explRod) | Saíram da DPS v1.01; ficam só no XML quando houver |

O retorno da NFS-e (77 campos) está coberto na maior parte: número, data de processamento, alíquota aplicada, valor do ISSQN e do líquido saem de campos existentes; as descrições devolvidas pelo ADN, o ambiente gerador, o processo de emissão e a versão do aplicativo ficam no XML autorizado. Os 20 campos de IBS/CBS do retorno (total de diferimento, crédito presumido, tributação regular e tributação de compra governamental) viram linhas de `Mov_Apuracao_Tributo_Item_Complemento`. O `nDFSe` (número do documento por ambiente) liga a `Mov_Documento_Fiscal.Nsu`, a confirmar.

**Tabelas externas da v1.01** (aba própria da planilha): lista nacional de serviços (338 códigos de 6 dígitos), NBS 2.0 (1.210 linhas), indicador de operação (27), países ISO2 (250), municípios IBGE (5.570) e localidade geral. Todas têm destino no dicionário. **Código de serviço 99.03.01:** a lista da v1.01 não o traz (só o 99.01.01), mas a NT 007/2026 confirma a criação dos códigos de locação e de bens imateriais (seção 5.1). Eles entram em `Cad_Servico_Tributacao_Nacional` quando a plataforma os liberar.

**5.1 NT SE/CGNFS-e nº 007/2026, versão 1.0 (07/02/2026).** Li o PDF que você enviou. As mudanças de PIS/COFINS ficaram disponíveis em produção e produção restrita em 09/02/2026. A NT cita dois anexos (VI v1.03.00, com o leiaute do IBS/CBS e as regras de negócio, e VII v1.01.00, com o indicador de operação) que não chegaram; o pacote v1.01 que analisei já traz o grupo IBSCBS e o domínio 0 a 9 de `tpRetPisCofins`, mas não traz o `indZFMALC`.

| Item da NT | O que diz | Efeito no dicionário (proposta) |
|---|---|---|
| `indZFMALC` | Campo novo da DPS, em `IBSCBS` (0 a 1 ocorrência, 1 posição, 0 = não e 1 = sim), declarado pelo emitente: enquadramento nos arts. 451 e 466 da LC 214/2025, com CBS à alíquota zero | Lacuna nova: campo `Indicador_Zfmalc` em `Mov_Nfse_Dps` |
| `vPis` e `vCofins` | Só valores devidos (débitos de apuração própria), nunca retidos. Informar retido ali reduzia indevidamente a base do IBS/CBS (art. 12, § 2º, V, da LC 214) | Regra de validação na emissão; o dicionário já separa devido e retido (`Mov_Titulo_Retencao` guarda retenção por tributo) |
| Arredondamento | Bancário (half-even) e tolerância de R$ 0,01 em `vPis` e `vCofins` | Regra de cálculo do serviço de emissão; método e tolerância como parâmetros com vigência em `Cad_Dfe_Leiaute` |
| `CST` do PIS/COFINS | Domínio atualizado: 00, 01 a 09, 49, 50 a 56, 60 a 67, 70 a 75, 98 e 99 | Conferir com a tabela de CST de PIS/COFINS que o dicionário já usa na NF-e |
| `tpRetPisCofins` | Domínio 0 e 3 a 9 (retenção por tributo: PIS, COFINS e CSLL); os valores 1 e 2 seguem aceitos até o IBS/CBS ser obrigatório e depois saem do schema. O Anexo I fala em quatro valores (1 a 4), mas o schema só aceita 1 e 2 | Domínio em `Cad_Classe_Sistema` com vigência: o ERP envia 0 e 3 a 9 quando o grupo IBSCBS existir |
| `vRetCSLL` | PIS, COFINS e CSLL retidos são **somados** nesse campo, conforme `tpRetPisCofins`; a EFD-Reinf não muda | Na emissão, somar as retenções por tributo. Na NFS-e recebida só chega a soma: decompor pelo tipo de retenção e pelas alíquotas do cadastro e conferir na EFD-Reinf |
| Anexo VII (`cIndOp`) | Nova versão da tabela de indicador de operação, baseada no art. 11 da LC 214, com códigos para os novos fatos geradores; a mesma codificação pode valer em outros documentos | Recarregar a tabela de indicador de operação (hoje 27 códigos) quando o anexo chegar |
| Novos fatos geradores | `cTribNac` 99.02.01 (bens imateriais não classificados), 99.03.01 (locação de imóveis), 99.03.02 (cessão onerosa), 99.03.03 (arrendamento), 99.03.04 (servidão, cessão de uso ou de espaço, quando não for ISSQN), 99.03.05 (permissão de uso ou direito de passagem, idem) e 99.04.01 (locação de bens móveis). O 99.01.01 só vale quando incide IBS/CBS sem ISSQN e fora desses casos | Sete códigos novos em `Cad_Servico_Tributacao_Nacional`, com vigência a definir |
| Onde autorizar | Esses documentos só podem ser autorizados pela Sefin Nacional (API, Emissor Web ou aplicativo), nunca em sistema municipal próprio: o ADN rejeita o compartilhamento. Todo CPF e todo CNPJ pode emitir, mesmo que o município não use o emissor nacional | Regra de roteamento por tipo de operação em `Cad_Autoridade_Fiscal_Atendimento`: código de novo fato gerador vai sempre à Sefin Nacional, antes do perfil e da parametrização municipal. Vale para contribuinte de São Paulo (decisão D-N33) |
| Número da NFS-e | `nNFSe` é atribuído pela Sefin Nacional ao processar a DPS. Números reservados podem não virar nota (timeout, falha, indisponibilidade, concorrência), e os "pulos" não são irregularidade | `Numero_Nfse` é retorno, não sequência local. A conferência de lacunas e a inutilização não se aplicam à NFS-e Nacional; correlacionar pelo identificador da DPS, sobretudo com envio concorrente |
| NFS-e Via | Apuração do ISSQN e arrecadação seguem a lei municipal até o Módulo de Apuração Nacional (MAN), de adesão voluntária | Fora do escopo; rever só se algum cliente for concessionária de rodovia |
| Cronograma | O layout e os emissores para os novos fatos geradores "ainda não estão disponíveis"; o cronograma será publicado no portal | Aguardar. Fontes secundárias (a conferir nas oficiais): a locação de imóveis foi adiada sem nova data em 15/07/2026, e o Ato Conjunto RFB/CGIBS nº 4, de 30/07/2026, fixa 01/12/2026 para a obrigatoriedade na locação de bens móveis e imóveis |

Efeito sobre a nota do aluguel: o código 99.03.01 e a emissão só pela Sefin Nacional resolvem o canal (a nota do locador não passa pelo sistema paulistano), mas o leiaute específico da locação ainda não existe. A tabela de limites da pessoa física (`Cad_Locacao_Obrigacao_Emissao`) e a data de obrigatoriedade seguem como D-N8.

## 6. Eventos (59 tipos)

A lista completa, com o código, quem registra, os campos e a proposta, está na aba "Eventos" da planilha. Os tipos são 26 clássicos da NF-e, 16 do IBS/CBS (o 211120 foi eliminado), 1 de split payment (110300) e 16 da NFS-e (a v1.01 não criou tipos novos). O que muda no desenho:

1. **`Mov_Dfe_Evento` ganha os 12 campos** que se repetem entre eventos (Codigo_Motivo, Indicador_Aceite, Numero_Processo_Administrativo, Cpf_Agente_Tributario, ID_Evento_Referenciado, Protocolo_Evento_Referenciado, Chave_Documento_Referenciado, Data_Hora_Fato, Latitude, Longitude, Hash_Comprovante e Numero_Tentativa) e, pela NFS-e v1.01, mais: Ambiente_Geracao {sistema municipal, Sefin Nacional, ADN}, Identificador_Evento_Dfe, Identificador_Pedido_Registro, Documento_Autor, ID_Tipo_Evento_Bloqueado e Numero_Ocorrencia (cada evento conclusivo de manifestação pode ocorrer duas vezes). O nome Identificador_Evento não serve porque já existe em `Mov_Reinf_Evento`. "Solicitação pendente" e "bloqueio vigente" são estados derivados: não gravar.
2. **Entidade nova `Mov_Dfe_Evento_Item`** para os eventos que listam itens (até 990): perecimento, imobilização, crédito presumido, crédito de combustível, importação em ZFM, fornecimento não realizado, prorrogação de ICMS e averbação. Os eventos da NFS-e não listam itens.
3. **O domínio `tipo_evento_dfe` de `Cad_Classe_Sistema` recebe os 59 códigos** (lista aberta: o Anexo II da NFS-e cita um "evento de tributos recolhidos" do Módulo de Apuração Nacional sem leiaute, então o domínio precisa aceitar códigos que ainda não conhecemos). O papel do autor ganha: Fisco, RFB, empresa sucessora, sistema, Suframa, prestador, tomador, intermediário, município emissor, município de incidência, apuração nacional e responsável tributário.
4. **Regras de combinação entre eventos** (aba RN EVENTOSxEVENTOS do Anexo II): cancelamento, substituição, deferido e ofício são estados finais; com análise fiscal pendente, são rejeitados novo cancelamento, substituição, nova solicitação e ofício; manifestação é uma por autor; bloqueio só dos cinco eventos de cancelamento e um vigente por tipo. A proposta é guardar essas regras em três entidades de catálogo com vigência (`Cad_Dfe_Evento_Tipo`, `Cad_Dfe_Evento_Motivo` e `Cad_Dfe_Evento_Combinacao`) e **pré-validar** antes de enviar; se divergir da autoridade, vale a autoridade. Decisão D-N18.
5. **Fora da emissão:** o ECONF, a averbação, as respostas do Fisco à prorrogação, os eventos da Suframa e os eventos de ofício da NFS-e só chegam ao ERP (recepção). Registrar e guardar o XML; só o que interessa à Compras, ao Fiscal e ao Contas a Receber vira campo. Um cancelamento de ofício que chegue por distribuição atualiza `Mov_Documento_Fiscal` e reverte título e escrituração.
6. **Prazos da NFS-e** não estão no evento: são parâmetros do município (prazo de cancelamento, valor máximo, tomador não identificado, tributos recolhidos, prazo de substituição).
7. **Prazo da manifestação do destinatário:** a NT 2020.001 v1.60 reduziu de 180 para **90 dias** (produção em 01/06/2026). Vira parâmetro com vigência.

## 7. DistDFe, contingência, QR Code e APIs

**DistDFe.** O pedido por NSU, por NSU específico e por chave, e o retorno com `ultNSU` e `maxNSU` já estão cobertos por `Mov_Dfe_Distribuicao` e `Mov_Dfe_Tarefa`. Falta o resumo da NF-e (P-15). No ADN da NFS-e, cada chamada devolve no máximo 50 DF-e; com `ultNSU = maxNSU`, esperar uma hora. Homologação e produção têm NSU independentes (`Mov_Dfe_Distribuicao` ganha Ambiente) e o ADN avisa quando há NSU gerado sem documento, então a sequência recuperada precisa ser contínua (entidade `Mov_Dfe_Distribuicao_Nsu`, com situação com documento, sem documento ou pendente). **O ADN não devolve ao emitente a NFS-e nem os eventos que ele mesmo gerou.**

**Contingência.** O campo `tpEmis` tem 8 valores: 1 normal, 2 FS, 3 regime especial NFF, 4 EPEC, 5 FS-DA, 6 SVC-AN, 7 SVC-RS e 9 off-line (NFC-e e NF-e com DANFE Simplificado Tipo 2). O domínio de Tipo_Emissao, em `Mov_Documento_Fiscal` e em `Mov_Dfe_Contingencia`, passa a ter: normal, fs, nff, epec, fs_da, svc_an, svc_rs, offline e nao_eletronico. Na SVC não existe inutilização nem carta de correção, e só se cancelam as notas autorizadas na própria SVC; as demais ações ficam **represadas** até a SEFAZ de origem voltar (`Mov_Dfe_Tarefa.Situacao` ganha "represada"). O EPEC não vale para contribuintes das SEFAZ PR e PB (NT 2014.001 v1.40): regra por autoridade. **A NFS-e Nacional não tem contingência:** a Sefin Nacional "não serve de contingência", então `Mov_Dfe_Contingencia` não se aplica; indisponibilidade significa fila e reenvio, com `dhEmi` menor ou igual a `dhProc`.

**QR Code da NFC-e.** A versão 2.00 usa o CSC e o hash SHA-1. A **versão 3** (NT 2025.001, produção em 03/11/2025) elimina o CSC e passa a assinar campos do QR Code **apenas na contingência**; a eliminação definitiva do CSC está prevista sem data. É calculado e cabe em `Mov_Documento_Fiscal.Url_Qrcode` e `Cad_Dfe_Emitente_Configuracao`. `Cad_Dfe_Leiaute` ganha Versao_Qrcode. A lista de endereços de consulta por UF alimenta `Cad_Autoridade_Fiscal_Servico`.

**Autorização com alerta.** A NT 2026.002 criou o resultado "autorizado com alerta" (cStat 120, inicialmente só na NFC-e), com até 5 códigos de alerta no grupo PR13 do protocolo. Decisão D-N23, respondida em 12/10/2026: NFC-e e NF-e ficam juntas na mesma estrutura de nota (`Mov_Nota_Fiscal_Saida` e itens, `Mov_Documento_Fiscal`); a diferença está no motor de emissão, por modelo (55 e 65): QR Code e CSC em `Cad_Dfe_Emitente_Configuracao`, `tpEmis` 9 e DANFE Tipo 2, limite de NFC-e sem destinatário por UF e alerta cStat 120 como regra por modelo em `Cad_Dfe_Leiaute` e `Cad_Dfe_Parametro_Regra`.

**CNPJ alfanumérico (NT 2026.004 e NT conjunta DFe 2025.001).** O dicionário já tem esse tipo lógico (Fase 0); as entidades novas dos documentos 33 e 34 usam o tipo, e **nada muda no modelo de dados**. A NT conjunta traz regras para o código (parâmetros, não estrutura): o CNPJ passa a ter 12 posições alfanuméricas e 2 dígitos numéricos; o DV usa o módulo 11 com o valor de cada caractere igual ao código ASCII menos 48 (A=17, B=18...); a chave de acesso de 44 posições tem o mesmo cálculo, aplicado aos 44 caracteres; a expressão regular da chave é `[0-9]{6}[A-Z0-9]{12}[0-9]{26}`; e o código de barras do documento auxiliar passa a ser híbrido, CODE-128C com troca para o CODE-128A quando houver letra (o DANFE e demais auxiliares precisam suportar isso). A NT diz que algumas letras (I, O, U, Q e F) podem ser vedadas, **o que ainda depende de confirmação da Receita**; por isso a lista de letras aceitas fica como parâmetro. Homologação em 06/04/2026 e produção em 06/07/2026. Efeito de implementação: validação de CNPJ, de chave e de código de barras no ERP; os campos CNPJ e chave de acesso existentes (tamanho 14 e 44) já comportam.

**NF-e ABI, modelo 77 (MOC Visão Geral v1.00a, agosto de 2026).** Documento fiscal eletrônico da **alienação de bens imóveis**, criado pela LC 214/2025 para documentar operação sujeita a IBS/CBS; obrigatório pelo cronograma da Receita em **01/12/2026**. O que o MOC define: namespace `http://www.portalfiscal.inf.br/nfeabi`, SOAP 1.2, mTLS e assinatura XML-DSig enveloped (RSA-SHA1, A1 ou A3, como a NF-e); quatro serviços **síncronos** (autorização, consulta de protocolo limitada a 180 dias da emissão, status do serviço com espera mínima de 3 minutos entre consultas e registro de evento); **chave de 44 posições** com a mesma ordem da NF-e, mas com 7 posições de código numérico e **1 posição nova, `nSiteAutoriz`** (site do autorizador que recebeu a nota), entre a forma de emissão e o código numérico; protocolo de 15 posições (tipo do autorizador, UF, ano e sequencial de 10); chave natural com UF, emitente, série, número, modelo, ambiente e site (duplicidade rejeitada); status 100 (autorizado), 110 (denegado), 150 (autorizado fora do prazo), 101 (cancelamento homologado) e 155 (cancelamento fora do prazo); **o MOC Visão Geral descreve só o cancelamento (110111)** (sequencial 1, justificativa de 15 a 255 caracteres e prazo definido pela legislação), mas **o pacote de schemas tem três eventos** (cancelamento, apropriação de crédito e pagamento de parcela; documento 62): vale o schema; DANFE-ABI (auxiliar) por Nota Técnica futura; há modalidade de contingência, ainda sem detalhe; consulta completa só para as partes citadas e resumida para os demais. **O que o dicionário já cobre:** o framework do documento 33 atende o modelo por cadastro (linha em `modelo_documento_fiscal`, em `Cad_Dfe_Leiaute` e em `Cad_Autoridade_Fiscal_Atendimento`), `Mov_Documento_Fiscal` guarda chave, protocolo, status e arquivos, e `Mov_Dfe_Evento` guarda o cancelamento. **O que falta:** (a) `nSiteAutoriz` tem campo: `Mov_Documento_Fiscal.Site_Autorizador` já existe (documentos 40 e 62); (b) a **entidade de conteúdo** da nota (imóvel, partes, valores, IBS/CBS) foi desenhada pelo schema no documento 62 (D-N149); do **Anexo I**, que não chegou, faltam só as tabelas de código; (c) a relação com o Cadastro Imobiliário Brasileiro (`Cad_Local_Operacao.Codigo_Cib`, já existente) e com `Mov_Dimob_Operacao`, que o Anexo I vai definir. Decisão D-N51 (seção 9).

**API da NFS-e Nacional para o contribuinte.** Autenticação por **mTLS com certificado ICP-Brasil A1 ou A3** (não há token no caminho do contribuinte), mensagens em JSON com XML em GZip e Base64. A emissão é **síncrona** (`POST /nfse` devolve a nota ou o erro); a recepção de lote, o CNC e o Painel Municipal são do município. Recuperação de resposta perdida: reenviar o mesmo número de DPS gera erro de duplicidade (E0014), então consulta por `HEAD /dps/{id}`, `GET /dps/{id}` e `GET /nfse/{chave}`. Eventos por `POST /nfse/{chave}/eventos`, enviados ao ambiente que gerou a nota (E0831): em nota emitida pelo sistema paulistano, o cancelamento vai à Prefeitura de São Paulo, não à Sefin Nacional. Emissão por tomador ou intermediário (`tpEmit` 2 ou 3) é rejeitada na v1.01.

Endereços (página das APIs, atualizada em 20/08/2026): ADN produção `https://adn.nfse.gov.br/` e restrita `https://adn.producaorestrita.nfse.gov.br/`, com os serviços docs, municípios, contribuintes, cnc, parametrização e danfse; Sefin Nacional produção `https://sefin.nfse.gov.br/SefinNacional/docs/index` e restrita `https://sefin.producaorestrita.nfse.gov.br/API/SefinNacional/docs/index`; Painel Municipal em `www.nfse.gov.br/PainelMunicipal` (e `www.producaorestrita.nfse.gov.br/PainelMunicipal`). **O Swagger dos dois hosts não pôde ser aberto neste ambiente** (o acesso foi negado e não contornei), então as rotas dos parâmetros municipais, os códigos HTTP e os limites de uso ficam em aberto.

**Decisão administrativa ou judicial.** É um fluxo de exceção: o município cadastra a decisão e o contribuinte emite a NFS-e completa (cStat 102, sem cálculo da plataforma) por `POST /decisao-judicial/nfse`. Das 429 regras do Anexo I, 241 não rodam nesse fluxo. A proposta é `Mov_Nfse_Decisao`, ligada ao módulo Jurídico, e os campos Codigo_Status_Nfse, Fluxo_Emissao e ID_Nfse_Decisao em `Mov_Nfse_Dps`. Só entra se você confirmar o uso (D-N20).

**Framework de envio (documento 33).** `Cad_Autoridade_Fiscal.Tipo` separa `sefin_nfse` (emissão, DPS, eventos, parâmetros) de `adn_nfse` (distribuição, DANFSe e eventos consultados); são hosts diferentes. `Cad_Autoridade_Fiscal_Servico` ganha Metodo_Http, Modelo_Caminho, Tipo_Autenticacao, Formato_Mensagem, Limite_Itens_Resposta e Intervalo_Minimo_Consulta_Minutos; o domínio de tipo de serviço ganha emissao_dps, emissao_decisao, consulta_nfse, consulta_dps, verificacao_dps, registro_evento, consulta_eventos, distribuicao_nsu, consulta_dfe_nsu, danfse e parametros_municipais. **O documento 33 previa modo assíncrono e número de recibo para a NFS-e; para o contribuinte tudo é síncrono, sem recibo nem lote**, então `Mov_Dfe_Transmissao_Documento` não se usa na NFS-e Nacional. `Cad_Dfe_Codigo_Retorno` é semeada com os códigos E dos anexos.

**Cadastro do participante.** `Cad_Participante_Inscricao` (tipo municipal) ganha Indicador_Registro_Cnc, Data_Inscricao_Municipal, Data_Autorizacao_Emissor_Nacional e Situacao_Habilitacao_Emissao_Nfse; `Cad_Serie_Documento_Fiscal` ganha Tipo_Numeracao (documento, dps, nfse_decisao), pois a série da DPS emitida pelo ERP fica na faixa 00001 a 49999.

**NFAg (modelo 75).** Li os três pacotes (1.00b, 1.00c e 1.00d) e propus adiar junto com a NFCom, mas você decidiu em 05/10/2026 (D-N24) **antecipar** a NFAg, a NFCom e os créditos de IPTU; a NFCom está desenhada no documento 40. **Em 13/10/2026 (D-N141) as duas ficaram só como entrada**: a NFAg é a Nota Fiscal de Água e Saneamento (modelo 75) e a entrada das duas está no documento 60; o desenho de emissão da NFCom fica como reserva.

## 8. Proposta consolidada

Se você aprovar tudo, o documento 33 passa de 91 para **103 entidades novas**. As 12 deste documento são: Mov_Nota_Fiscal_Saida_Compra_Governamental, Mov_Nota_Fiscal_Saida_Item_Referencia, Mov_Nota_Fiscal_Saida_Item_Observacao, Mov_Apuracao_Tributo_Item_Complemento, Mov_Nota_Fiscal_Saida_Transporte_Veiculo, Mov_Nota_Fiscal_Saida_Retencao_Transporte, Mov_Nota_Fiscal_Saida_Agropecuario, Mov_Dfe_Evento_Item, Mov_Nfse_Deducao_Documento, Mov_Nfse_Comercio_Exterior, Mov_Nfse_Atividade_Evento e Mov_Dfe_Vinculo_Pagamento (a revisão 1 tinha Mov_Nfse_Obra no lugar desta última; saiu). Há ainda um **pacote opcional de 11 entidades** para a API e os parâmetros municipais, que só vale se você aprovar D-N18, D-N19 e D-N20: Cad_Dfe_Evento_Tipo, Cad_Dfe_Evento_Motivo, Cad_Dfe_Evento_Combinacao, Cad_Nfse_Convenio_Municipal, Cad_Nfse_Aliquota_Servico_Municipal, Cad_Nfse_Aliquota_Servico_Regime_Especial, Cad_Nfse_Retencao_Municipal, Cad_Nfse_Beneficio_Municipal, Cad_Nfse_Parametro_Alvo, Mov_Nfse_Decisao e Mov_Dfe_Distribuicao_Nsu. Com o pacote, o total seria **114**. Os nomes foram conferidos por script: nenhum colide com as 543 entidades existentes (539 quando este documento foi escrito) nem com as 91 do documento 33.

Campos novos em `Mov_Nota_Fiscal_Saida`, `Mov_Nota_Fiscal_Saida_Item`, `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Apuracao_Tributo_Item`, `Mov_Nfse_Dps`, `Mov_Dfe_Evento`, `Mov_Dfe_Tarefa`, `Mov_Dfe_Distribuicao`, `Mov_Dfe_Transmissao_Documento`, `Cad_Dfe_Leiaute`, `Cad_Autoridade_Fiscal`, `Cad_Autoridade_Fiscal_Servico`, `Cad_Autoridade_Fiscal_Atendimento`, `Cad_Participante_Inscricao`, `Cad_Participante_Documento_Fiscal`, `Cad_Serie_Documento_Fiscal`, `Cad_Local_Operacao`, `Cad_Servico_Tributacao_Nacional`, `Cad_Municipio` e `Mov_Documento_Fiscal`, e domínios ampliados (Tipo_Emissao, tipo_evento_dfe, papel do autor, tipo de serviço e os domínios renumerados da NFS-e v1.01). **As contas oficiais de entidades, campos, tabelas físicas e ondas só mudam na consolidação.**

## 9. Decisões que preciso de você

**Respostas já recebidas (05/10/2026).** Nada foi consolidado: elas definem o que a revisão 3 vai desenhar.

| Decisão | Resposta de Alberto | Consequência |
|---|---|---|
| D-N12 e D-N14 | Tudo agora: grupos especiais de item (veículo novo, medicamento, armamento, combustível, papel imprensa, cana, agropecuário) e complementos de imposto | Desenhar cerca de 70 campos de item, mais o complemento de imposto de 14 tipos |
| D-N16, D-N18 e D-N23 | Tudo, inclusive emissão de eventos de terceiros pelo ERP | Pré-validação (`Cad_Dfe_Evento_*`), emissão de manifestação e demais eventos de terceiros, e campos para alerta (cStat 120), `tpEmis` 9 e DANFE Tipo 2. A NFC-e não tem desenho próprio: em 12/10/2026 Alberto confirmou que NFC-e e NF-e ficam juntas, na mesma estrutura de nota, e a diferença está só no motor de emissão (D-N23) |
| D-N17 e D-N19 | Separar Sefin Nacional e ADN; cache dos parâmetros municipais | Dois tipos de autoridade e as entidades de parâmetro municipal com vigência |
| D-N20 e D-N21 | Os dois entram | `Mov_Nfse_Decisao` (ligada ao Jurídico) e `Mov_Nfse_Atividade_Evento` saem do pacote opcional |
| D-N24 e D-N29 | Antecipar NFAg, NFCom e créditos de IPTU | NFAg tem schema lido; **o schema da NFCom chegou em 06/10/2026 e foi desenhado no documento 40** (D-N52 a D-N57) |
| Documento 35 | D-N26 NFTS emitida pelo ERP; D-N27 e D-N28 guia de ISS e aceite em entidades próprias, guia emitida no portal; D-N30 a D-N32 e Q-3 como recomendado | Entram `Mov_Nfts`, `Mov_Iss_Guia`, `Mov_Iss_Guia_Item` e `Mov_Nfse_Aceite` |
| D-N13 | Sem resposta: segue como recomendado | Confirmar na revisão 3 |
| D-N15 e D-N22 | Respondidas por Alberto em 05/10/2026: D-N15 **sim**, as notas recebidas guardam os mesmos campos novos; D-N22 o ERP **dá o aceite eletrônico** como tomador de NFS-e (confirmação e rejeição), em vez de só receber | `Mov_Nota_Fiscal_Entrada` ganha todos os campos novos da NF-e (e não só os de crédito); a manifestação do tomador sai de "quando o Contas a Pagar pedir" e passa a ser função do desenho, assinada como o leiaute exigir |
| D-N25 (documento 35) | Resolvida pela fonte: a página da Prefeitura de 13/08/2026 confirma autônomos em 03/08/2026 e Simples em 01/11/2026 no Emissor Nacional, e o sistema paulistano só para consulta e emissão retroativa | Rotear por perfil, com data de início por contribuinte e o CNC prevalecendo |

A tabela abaixo é a lista original (D-N12 a D-N24); a D-N33 é nova, vinda da NT 007, e a D-N51, vinda do MOC da NF-e ABI.

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N12 | Grupos especiais de item (veículo novo, medicamento, armamento, combustível, papel imprensa, cana e agropecuário): desenhar agora ou só quando um cliente exigir? | Só quando um cliente exigir (cerca de 70 campos, 8% da NF-e, e dependem do ramo) |
| D-N13 | NFS-e: obra (já coberta por Cad_Local_Operacao), comércio exterior e deduções agora | Sim. O evento de atividade passa para D-N21 |
| D-N14 | Complementos de imposto: uma entidade de complemento (P-4, agora com 14 tipos) ou colunas novas na linha de apuração | Entidade de complemento: quase todos os tipos são raros por linha. A monofasia de combustíveis (4 componentes) pode ficar em colunas se a Mlegate vender combustível |
| D-N15 | Notas recebidas: guardar os mesmos campos novos em `Mov_Nota_Fiscal_Entrada`? | ~~Só os de crédito (intermediador, compra governamental, complementos de imposto, vinculação de pagamento)~~ **Respondida por Alberto (05/10/2026): sim, os mesmos campos novos** |
| D-N16 | Eventos só de recepção (ECONF, averbação, resposta do Fisco, Suframa, ofício da NFS-e): registrar só o XML, sem campos? | Registrar e guardar o XML; campo só para o que Compras, Fiscal e Contas a Receber usam |
| D-N17 | Separar Sefin Nacional e ADN como autoridades distintas? | Sim: são hosts diferentes |
| D-N18 | Pré-validar eventos pelas três entidades `Cad_Dfe_Evento_*` ou deixar a autoridade rejeitar? | Pré-validar |
| D-N19 | Parâmetros municipais da NFS-e: cache local atualizado por consulta, ou consulta online a cada emissão? | Cache, só dos municípios onde as filiais emitem |
| D-N20 | A Mlegate emitirá por decisão administrativa ou judicial? Se sim, aprova `Mov_Nfse_Decisao` ligada ao Jurídico | Se não, adiar |
| D-N21 | A Mlegate presta serviços do item 12 da lista (diversões, eventos)? Se sim, antecipar a atividade de evento | Se não, adiar |
| D-N22 | Como tomador de NFS-e, o ERP emite confirmação e rejeição (202201 e semelhantes) ou só recebe? Assinar sempre? | ~~Só receber no começo; emitir manifestação quando o Contas a Pagar pedir~~ **Respondida por Alberto (05/10/2026): tem que dar o aceite eletrônico** |
| D-N23 | NFC-e, DANFE Simplificado Tipo 2, emissão off-line e autorização com alerta (cStat 120): desenhar agora ou só como tipos de documento? | ~~Só como domínios e campos de P-16; sem desenho de NFC-e~~ **Respondida por Alberto (12/10/2026): NFC-e e NF-e ficam juntas** (a estrutura é bem próxima); a diferença está só na emissão, no motor, por modelo (55 e 65). Sem desenho próprio de NFC-e |
| D-N24 | NFAg (modelo 75) e NFCom: adiar? | ~~Adiar as duas~~ **Respondida por Alberto (05/10/2026): antecipar NFAg, NFCom e créditos de IPTU** |
| D-N51 | **Respondida por Alberto (06/10/2026): só o framework agora.** NF-e ABI (modelo 77, alienação de bens imóveis): há cliente da Mlegate que alienará imóveis a partir de 01/12/2026 (incorporação, loteamento, compra e venda de imóveis próprios)? Se sim, desenhar a entidade de conteúdo quando o Anexo I chegar; até lá, só o framework | Só o framework agora (modelo 77 como linha de cadastro, mais o campo do site do autorizador), e a entidade de conteúdo quando o Anexo I chegar. A D-N24 (antecipar) superou a D-N6 **Superada em 13/10/2026 pela D-N149** (documento 62): a entidade de conteúdo foi desenhada pelo schema, sem esperar o Anexo I |
| D-N33 | Roteamento por tipo de operação: os novos fatos geradores (códigos 99.02.01, 99.03.01 a 99.03.05 e 99.04.01) vão sempre pela Sefin Nacional, inclusive para contribuinte de São Paulo e de município sem adesão | Sim: é exigência da NT 007 (a autorização em sistema municipal é rejeitada no ADN). Muda a D-N2 do documento 33 só para esses códigos |

**Cronograma oficial da Receita Federal.** Li a página "Orientações da Reforma Tributária" (seção de 01/01/2027) em 05/10/2026. Ela cita o Ato Conjunto RFB/CGIBS nº 4/2026 e lista os documentos por data de início da obrigatoriedade. O resumo veio da leitura automática da página; a lista completa de cada data não apareceu, então confira nas fontes oficiais antes de fixar prazos.

| Data | Documentos citados | Efeito no desenho |
|---|---|---|
| 03/08/2026 | 10 documentos (entre eles BP-e, CT-e, NF-e e NFC-e) | Já em vigor; a página não lista os dez |
| 01/10/2026 | NFS-e geral, NFCom, DIR e DeRE 1ª fase | Já vencida. A NFCom, que você antecipou, está nesta data; o schema chegou e está no documento 40 |
| 15/11/2026 | DeRE 2ª fase | Fora do escopo atual |
| 01/12/2026 | 10 documentos (BP-e aéreo, NF-e ABI, **NFAg**, NFGás, NFS-e de plataformas e outros) | A NFAg, antecipada, cai nesta data. A locação na NFS-e é 01/12/2026 pela fonte secundária |
| 01/01/2027 | Documentos do **Simples Nacional** (NF-e, NFC-e, CT-e, NFS-e e outros; leiaute previsto para 01/09/2026), Duimp (leiaute previsto para 03/11/2026), NF-e Importação, DeRE 3ª fase e NF-e Combustíveis (tributação monofásica) | O IBS/CBS dos optantes do Simples começa aqui. NF-e Importação e NF-e Combustíveis (monofásica) são variantes da NF-e que preciso conferir contra o PL_010f; Duimp, NFGás e NFS-e de plataformas não têm material enviado |

## 10. O que ainda falta para fechar o desenho de campos

1. **NFS-e Nacional:** *(06/10/2026: os Anexos VI v1.04.01 e VII v1.03.00 e a NT 009 chegaram e estão no documento 41; falta o schema XSD do leiaute 1.04; 11/10/2026: o pacote de schemas de 27/07/2026 chegou e é o leiaute 1.01, sem os grupos da NT 009)*. Segue faltando o Ato Conjunto RFB/CGIBS nº 4/2026; o Swagger JSON dos dois hosts; o texto das Resoluções CGSN nº 189/2026 e nº 191/2026 (o DOU não abriu para mim).
2. **NF-e/NFC-e:** o pacote PL_010g (campos das NTs 2026.006 e 2026.008), o XSD e110300, a IT 2026.001 (tabela de meios de pagamento) e a tabela de CFOP *(06/10/2026: os códigos de CFOP chegaram pela tb15236 do SPED, documento 43; os indicadores do Portal da NF-e seguem em falta, P43-14)*.
3. **CT-e, MDF-e e NFCom:** *(06/10/2026: os schemas chegaram — NFCom 1.00 em sete pacotes, CT-e 4.00 e MDF-e 3.00b em três pacotes — e estão nos documentos 40 e 42; faltam o Anexo I do MOC do CT-e e os pacotes mais antigos; 11/10/2026: o Anexo I e a Visão Geral da NFCom chegaram na v1.00a, de 01/2023, e faltam a tabela `cClass`, as URLs e a IT DFe 2026.001)*. Antes disso, `Mov_Cte` e `Mov_Mdfe` estavam em nível de entidade. Chegaram só os eventos de Insucesso de Entrega do CT-e e de Registro de Passagem Automático do MDF-e (BT 2019.001), adiados com os modelos.
3a. **NF-e ABI:** o **Anexo I** (tabelas de código e regras de validação) e a Nota Técnica do DANFE-ABI. *(13/10/2026: o pacote de schemas chegou e o conteúdo da nota foi desenhado no documento 62; sem o Anexo I os códigos ficam como domínios abertos.)*
3b. **CNPJ alfanumérico:** a confirmação da Receita sobre as letras vedadas (I, O, U, Q e F).
4. **PGDAS-D e DAS (Integra Contador), EFD ICMS/IPI e DIMOB:** nenhum arquivo chegou.
5. **Erro a corrigir no documento 10:** ele cita "NT versão 1.60 de junho de 2026" para a reforma; a NT 2025.002 estava na versão 1.52 (setembro de 2026) e a IT 2025.002 chegou em 06/10/2026 na versão 1.70 (vale até 16/10/2026) e a 1.60 é a NT 2020.001 (manifestação). Isso não altera o dicionário.

## 11. Fontes e verificação

A classificação foi feita por regras sobre os caminhos do XML dos schemas enviados (923, 247 e 77 campos) e conferida contra o modelo do dicionário (539 entidades na época; hoje 543) e o documento 33. "Coberto" só foi usado quando existe campo ou entidade correspondente; onde o mapeamento depende de decisão, ficou "Confirmar". Cada linha da planilha é rastreável ao caminho do XML. As correções da revisão 1 estão na tabela do item 1.

# Origem: documento 40

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Desenho da NFCom (Modelo 62) contra o Dicionário — Documento 40

*Leitura do pacote da Nota Fiscal Fatura de Serviços de Comunicação Eletrônica que Alberto enviou em 05/10/2026 (sete pacotes de schemas v1.00, NT 2026.004, MOC Anexo II do DANFE-COM e a Instrução Técnica 2025.002 v1.70 com a tabela cCredPres) e o que ele pede do dicionário. Este documento é um relatório: não altera o dicionário. Revisão 2 em 11/10/2026, com o MOC v1.00a.*

Mlegate · Alberto Beyeler · Outubro de 2026

> **Nota de 13/10/2026.** Por decisão de Alberto (D-N141, documento 60), a NFCom e a NFAg ficam só como **entrada**: o desenho de emissão deste documento (`Mov_Nfcom` e entidades filhas) fica como **reserva**, sem uso por ora, e a entrada está no **documento 60**. Os números e as propostas abaixo não mudam.

## Revisão 2 — MOC v1.00a (11/10/2026)

Chegaram o Anexo I (leiaute e regras de validação, 38 páginas) e a Visão Geral (59 páginas) do MOC da NFCom, ambos na versão **1.00a, de janeiro de 2023**. Eles são anteriores a todas as Notas Técnicas do pacote que o documento tomou por base, e por isso só confirmam o leiaute-base: **99 das 326 linhas** (59 da NT 2025.001, 11 da 2026.002, 9 da 2026.004, 7 da 2024.002, 5 da 2024.001, 5 da 2026.001 e 3 do leiaute-base: `indNotaEntrada`, `cPais` e `xPais`) não existem nele. Onde o MOC diverge do schema, vale o schema. A classificação das 326 linhas não mudou de situação (123 cobertas, 69 propostas dos documentos 33 e 34, 44 derivadas, 13 só no XML, 7 de campo novo e 70 de entidade nova); mudam o destino e a condição de algumas. Esta revisão não altera o dicionário e substitui, onde houver conflito, o texto das seções 2, 3, 5 e 10 a seguir.

### Pendências

| Nº | Estado | O que o MOC resolveu |
|---|---|---|
| P40-01 | Parcial | Domínios: `tpFat` 0, 1 e 2; `tpAssinante` 1 a 8 e 99, com a base legal de cada um; `tpServUtil` 1 a 7; `uMed` minuto, MB, GB e UN; `finNFCom` 0, 3 e 4; `motSub` 01 a 05; `tpRessarc` 1, 2 e 99; `tpProc` sefaz, justiça federal e justiça estadual. Abertos: o `motSub` 06 existe na tabela do Anexo e não na descrição; e **a tabela `cClass` não veio** (só a regra de sinal: código iniciado por 5 deduz, por 0 soma). |
| P40-02 | Parcial | Contingência (só off-line, `tpEmis` 2, só para nota normal), prazos e eventos. Não resolvido: URLs dos serviços (só o portal nacional) e nada sobre São Paulo. |
| P40-03 | Aberta | O MOC é anterior ao vínculo de pagamento. |
| P40-04 | Aberta | Não há `vTotDFe` nem IBS/CBS. O `vNF` é o `vProd` menos retenções (G137) e ICMS, PIS e COFINS não são somados: indício a favor da leitura da introdução da NT 2026.004, sem prova. |
| P40-05 | Aberta | Sem a regra 434, sem as regras 409 e 410 e sem `cMunPrinc`. Há G36a e G36b: a UF do terminal tem de ser a UF de autorização. |
| P40-06 | Parcial | Emitente: só o evento 110111. Fisco: 240140, 240150, 240151, 240160, 240161, 240162 e 240170. Consulta de situação definida (180 dias). **Não existe evento de cancelamento por substituição**: substituir é emitir nova nota (`finNFCom` 3) e o Fisco marca a original. Não há distribuição por NSU. |

### Regras de validação

O Anexo I traz **152 regras** (141 obrigatórias e 11 facultativas por UF) e a Visão Geral mais 70, 222 no total. Nenhum cStat coincide com as 15 regras da NT 2026.004: só três tratam da mesma grandeza (1050, 1054 e 365 contra G86, G136 e G137) e as outras 12 são novas. Proponho **35 parâmetros com vigência** em `Cad_Dfe_Parametro_Regra`, entre eles os prazos (atraso de emissão 120 horas, substituição 5 anos, contingência até o fim do primeiro dia útil seguinte, cancelamento 120 horas com texto ambíguo, consulta 180 dias, chave antiga 6 meses, status a cada 3 minutos), os limites (5 minutos de tolerância, R$ 0,05 no item, R$ 0,10 nos tributos, 1.024 KB, 990 itens, limites de ICMS e de `vNF` por UF) e as listas (UF que não aceitam isento: AM, BA, CE, GO, MG, MS, MT, PE, RN, SE e SP; 18 CFOP; URLs de QR Code por UF; tabela `cClass`; municípios; data de obrigatoriedade por UF, G56).

**O D-N70 (documento 42) precisa de duas extensões:** `ID_Estado` opcional e `Aplicacao` {obrigatoria, facultativa_por_uf}, mais unidade em dia útil. Sem isso não cabem G56, G110 e G138 nem as 11 regras facultativas por UF.

### Entidades: o que muda

As sete entidades da seção 5 ficam; mudam as regras e uma entidade nova entra:

| Entidade | Mudança |
|---|---|
| `Cad_Nfcom_Classificacao_Servico` (nova, **oitava**) | O `cClass` deixa de ser domínio de `Cad_Classe_Sistema` e vira catálogo com vigência: código de 7 dígitos, descrição, `Natureza_Valor` {soma, deducao}, `Indicador_Pre_Pago`, `Indicador_Faturamento_Centralizado`, `Indicador_Cofaturamento`, `Indicador_Ressarcimento` e `Indicador_Tributavel`. O `cClass` dispara as regras G87 a G98 e o grupo de ressarcimento, e as 31 linhas de totais dependem dele e do `indDevolucao`. `Mov_Nfcom_Item.ID_Classificacao_Servico` passa a apontar para ele. |
| `Mov_Nfcom` | Sem campo novo. `Indicador_Pre_Pago` deriva dos itens (G87); `Indicador_Cessao_Meios_Rede` só em nota normal ou de substituição com `tpFat` 0 e dispensa a fatura; `Cnpj_Centralizador` com o mesmo CNPJ-base (G82); os quatro campos de fidelidade são tudo ou nada. `Indicador_Nota_Entrada` e `Tipo_Pagamento_Antecipado` não têm definição no MOC. |
| `Cad_Nfcom_Assinante` | `Codigo_Assinante` com até 30 posições (o MOC diz 15; vale o schema). Contrato e data de início obrigatórios quando `tpFat` for 0 ou 1 (G34a); terminal principal de 7 a 12 dígitos e UF igual à UF de autorização. |
| `Mov_Nfcom_Fatura` | 0 ou 1 por nota: obrigatória com `tpFat` 0 (exceto pré-pago e cessão de meios de rede), proibida em ajuste e cofaturamento; no faturamento centralizado a nota leva `gFatCentral` no lugar. |
| `Mov_Nfcom_Item` | `Cnpj_Operadora_Ld` obrigatório se o `cClass` for de cofaturamento e proibido nos demais (G96 a G98); grupo de ressarcimento só em `cClass` de ressarcimento. |
| `Mov_Nfcom_Item_Processo_Numero` | `Tipo_Processo` ganha o domínio {sefaz, justica_federal, justica_estadual}, de 1 a 10 por item. |
| Fora das sete | Protocolo de **16 posições** (o campo da nota é "até 15"); CFOP opcional no item sem CST (obrigatório com CST, proibido sem, G105a e G105b) e `Cad_CFOP.Indicador_Nfcom` para a lista de 18 CFOP; `finNFCom`: o dicionário já tem normal e ajuste e falta o valor `substituicao` (0, 3 e 4 são código do XML, não valor do domínio); `idOutros` aceita RG, não só NIF, de 2 a 20 posições, sem IE (G24); sete tipos novos de evento do Fisco em `Mov_Dfe_Evento`, e o ERP consulta antes de oferecer o cancelamento (bloqueado se a nota for de substituição ou estiver referenciada por ajuste ou cofaturamento autorizado, L07 a L09). |

### Visão Geral e modelagem nova

O **DANFE-COM é gerado, não gravado**: sempre com QR Code, protocolo com data e hora, e "EMITIDA EM CONTINGÊNCIA" quando for o caso. A **contingência** é só off-line e só para nota normal; a retransmissão mantém a chave e o `cNF`; o QR Code leva o `sign`. O **assinante** é identificado por CNPJ, CPF ou `idOutros`; no `idOutros` a IE vai vazia (há conflito sobre CNPJ com zeros para estrangeiro). **Faturamento centralizado e cofaturamento** o MOC define pelas regras G67 a G98, não por texto: a nota `tpFat` 1 é emitida pelo estabelecimento que presta o serviço, com tributação e sem fatura, apontando o centralizador (mesmo CNPJ-base); o centralizador emite a nota `tpFat` 0 com itens de `cClass` centralizado, sem tributação, cada um referenciando a nota anterior; no cofaturamento a operadora de longa distância emite `tpFat` 2 apontando a nota da operadora local. Os **serviços** do modelo 62 são autorização, consulta de situação, status e evento; não há inutilização nem distribuição por NSU, então `Mov_Dfe_Inutilizacao` e `Mov_Dfe_Distribuicao` não se aplicam ao modelo 62 nesta versão.

### Correções ao texto deste documento

1. Seção 2 e pendências: o Anexo I e a Visão Geral foram enviados (acima).
2. Seção 3: os eventos são **dez** (três do emitente e sete do Fisco), não três.
3. Seção 5: a finalidade "com os valores 0, 3 e 4" é código do XML; no dicionário entra só o valor `substituicao`; e `Mov_Nfcom_Item.ID_Classificacao_Servico` aponta para o catálogo próprio.
4. Seção 6, NT 2024.002: a substituição já tinha a competência de emissão e o hash do Convênio 115 no leiaute-base; a NT só os estendeu ao cofaturamento e criou o indicador de nota anterior em papel.
5. Seção 4: `idOutros` aceita RG; o protocolo tem 16 posições; o máximo é 990 itens (o schema dizia 9990 até a NT 2024.002); o tempo de contingência é o fim do primeiro dia útil seguinte.
6. D-N57 ("carregar os domínios só com o código até o MOC chegar") está cumprida em parte: os significados já podem ser carregados; só o `cClass` e o `motSub` 06 ficam sem descrição.

### Dúvidas novas (Q-N1 a Q-N11)

Há MOC mais novo ou só os textos das NTs (99 linhas dependem disso)? Alberto pode exportar do portal nacional a tabela `cClass`, as URLs e o WSDL por UF, a tabela de CFOP e a IT DFe 2026.001 (o acesso do ambiente foi bloqueado)? São Paulo autoriza a NFCom sozinho ou pela SEFAZ Virtual RS? "120 horas do mês anterior" (L11) é prazo da autorização ou corte no mês? Divergências internas do MOC: ano da chave 2022 ou 2021, G65 com `tpFat` 1 para "normal", produção em 05 ou 06/2023. Destinatário estrangeiro: CNPJ com zeros ou validado (ER9 contra G22)? Significado de `indNotaEntrada`, `tpPagAnt`, `cMunFG` e `motSub` 06. A Mlegate teria assinantes fora da UF do emitente (G36a e G36b)? O cadastro do assinante é vivo ou cópia do momento da emissão? A inscrição tipo 4 existe em `Cad_Participante_Inscricao` (exceção de G03)? Qual calendário de dias úteis vale para a contingência? Detalhe: abas "Rev2" do anexo e documento 44, decisão **D-N91** (`cClass` como catálogo, UF e marca facultativa no D-N70, schema acima do MOC).

## 1. Resumo

O pacote traz **326 linhas de leiaute** (campos, atributos e grupos, das quais 13 são da assinatura digital). O dicionário já cobre **123** delas, **69** estão cobertas pelas propostas dos documentos 33 e 34 (IBS/CBS por item, substituição, cofaturamento, compra governamental, pagamento antecipado e vínculo com o pagamento), **44** são calculadas na emissão, **13** só existem no XML assinado, **7** pedem campo novo em entidade existente e **70** pedem entidade nova. O modelo 62 é, portanto, um caso de **reaproveitamento**: o que é próprio da telecomunicação (assinante, fatura, ressarcimento, processo referenciado, pontos de fidelidade) cabe em **sete entidades novas**, e o resto entra nas entidades da NF-e de saída que o documento 34 já propôs.

**Cinco pontos que mudam o desenho.** Primeiro, a NFCom é uma **nota de saída** (`Mov_Nota_Fiscal_Saida` e `Mov_Nota_Fiscal_Saida_Item`) com uma extensão 1:1 `Mov_Nfcom`, no mesmo padrão que o documento 42 propõe para o CT-e. Segundo, o **assinante** é o contrato da Gestão de Contratos acrescido de código, tipo, serviço e terminais: vira `Cad_Nfcom_Assinante`, ligado a `Cad_Gestao_Contrato` e a `Cad_Participante`. Terceiro, a **fatura** do documento (competência, vencimento, linha digitável, débito automático e QR Code do PIX) é entidade própria ligada ao título de contas a receber. Quarto, a **NT 2026.004** fixa datas e alíquotas de transição de 2026 a 2028, que devem entrar como parâmetros com vigência (homologação 13/10/2026 e produção 16/11/2026; ICMS previsto do pagamento antecipado em 01/02/2027 e 01/03/2027). Quinto, a Instrução Técnica 2025.002 v1.70 traz **indicadores oficiais** das tabelas de CST e de classificação tributária e o **catálogo de 13 códigos de crédito presumido** (cCredPres), que o dicionário não guarda; a decisão sobre os indicadores já foi proposta no documento 41 (D-N62) e o catálogo de crédito presumido no documento 42, e aqui só aponto o que a NFCom usa.

**O que ficou fora.** *(Superado pela Revisão 2: o Anexo I e a Visão Geral do MOC chegaram em 11/10/2026; o resto do parágrafo vale.)* O **Anexo I do MOC da NFCom** (leiaute e regras de validação, com o significado dos códigos) e a **Visão Geral** não foram enviados. Por isso os domínios do schema (tipo de faturamento, de assinante, de serviço utilizado, unidade de medida, motivo de substituição, tipo de ressarcimento) entram só com o código, e a tabela de classificação do item (`cClass`, sete posições) fica como domínio vazio. Também faltam a IT DFe 2026.001 (meios de pagamento) e as URLs dos serviços.

## 2. Fontes lidas e o que cada uma permitiu

| Fonte enviada | Versão | Uso |
|---|---|---|
| Schemas `PL_NFCOM_1.00` de sete Notas Técnicas | v1.00 (NT 2023.002 rev 1.01, 2024.001, 2024.002 rev 1.00, 2025.001 RTC 1.14, 2026.001 RTC vínculo de pagamento 1.01, 2026.002 RTC 1.01 e 2026.004 RTC 1.00) | Todos os campos, versão em que cada um entrou e os três eventos |
| Nota Técnica 2026.004 RTC, versão 1.00 (setembro de 2026) | v1.00 | Valores líquidos, ICMS previsto, alíquotas 2026 a 2028, doação, total geral, município do terminal e cronograma |
| MOC NFCom, Anexo II, DANFE-COM | v1.00 | Impressão do documento (conferência dos campos que o DANFE mostra; sem efeito novo no dicionário) |
| IT 2025.002 v1.70 (PDF e planilha cCredPres) | v1.70 | Tabelas de CST, classificação tributária e crédito presumido, com os indicadores por modelo |
| Não enviados | | MOC NFCom Anexo I e Visão Geral; IT DFe 2026.001; schemas de consulta de distribuição |

## 3. Framework e modelo 62

A decisão D-N6 definiu o framework de documentos fiscais eletrônicos (cadastro de modelo, configuração do emitente, autoridade, ambiente, contingência e eventos, desenhado nos documentos 33 e 34) e a D-N51 fixou que o modelo 77 (NF-e ABI) entra só como linha de cadastro mais o campo do site autorizador. A NFCom segue a mesma linha, mas com conteúdo, porque a D-N24 pediu para antecipar NFAg e NFCom e o pacote chegou completo.

| Ponto | Tratamento proposto |
|---|---|
| Modelo | Linha nova `62` no domínio de modelo de documento fiscal de `Cad_Classe_Sistema`, com versão de leiaute 1.00 e as marcas de IBS/CBS por modelo |
| Chave de acesso | 44 posições, como a NF-e: UF, AAMM, CNPJ, modelo, série, número, tipo de emissão, **site do autorizador** (`nSiteAutoriz`) e código numérico, mais o dígito. O CNPJ alfanumérico entra pela mesma regra do documento 34. O campo `Mov_Documento_Fiscal.Site_Autorizador` serve à NFCom e à NF-e ABI |
| Emissão | Sempre síncrona (a autorização devolve o protocolo na própria resposta); contingência `tpEmis` 1 (normal) e 2 (contingência), tratada por `Mov_Dfe_Contingencia` |
| Eventos | Três: 110111 cancelamento, 110300 vinculação do pagamento e 110301 cancelamento da vinculação, todos em `Mov_Dfe_Evento` |
| Documento e extensão | `Mov_Nota_Fiscal_Saida` e `_Item` guardam o comum; `Mov_Nfcom` e `Mov_Nfcom_Item` guardam o que só a NFCom tem |
| Origem do faturamento | O assinante vem de `Cad_Gestao_Contrato`; o consumo do item vem de `Mov_Gestao_Contrato_Consumo` e `Mov_Gestao_Contrato_Medicao`; a fatura gera o título em `Mov_Titulo` |

## 4. Cobertura campo a campo

A tabela mostra as linhas do leiaute por área e por situação. A planilha anexa lista cada uma das 326 linhas com caminho, ocorrência, tipo, domínio, versão em que entrou e destino.

| Área | Linhas | Coberto | Proposta dos docs 33/34 | Derivado | Só no XML | Campo novo | Entidade nova |
|---|---|---|---|---|---|---|---|
| Identificação | 19 | 6 | 1 | 7 | 0 | 1 | 4 |
| Compra governamental e pagamento antecipado | 7 | 0 | 6 | 0 | 0 | 0 | 1 |
| Emitente | 17 | 17 | 0 | 0 | 0 | 0 | 0 |
| Destinatário (assinante) | 19 | 19 | 0 | 0 | 0 | 0 | 0 |
| Assinante | 11 | 0 | 0 | 0 | 0 | 0 | 11 |
| Substituição, cofaturamento e faturamento centralizado | 17 | 0 | 10 | 0 | 0 | 5 | 2 |
| Itens | 21 | 9 | 5 | 0 | 0 | 1 | 6 |
| ICMS | 41 | 37 | 1 | 3 | 0 | 0 | 0 |
| PIS, COFINS, FUST, FUNTTEL e retenções | 19 | 19 | 0 | 0 | 0 | 0 | 0 |
| IBS e CBS | 47 | 10 | 37 | 0 | 0 | 0 | 0 |
| Processo referenciado e ressarcimento | 23 | 0 | 0 | 0 | 0 | 0 | 23 |
| Vínculo com o pagamento | 5 | 0 | 5 | 0 | 0 | 0 | 0 |
| Totais | 31 | 0 | 0 | 31 | 0 | 0 | 0 |
| Fidelidade | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| Fatura | 19 | 0 | 0 | 0 | 0 | 0 | 19 |
| Demais grupos | 26 | 6 | 4 | 3 | 13 | 0 | 0 |
| **Total** | 326 | 123 | 69 | 44 | 13 | 7 | 70 |

**O que está coberto.** O emitente (17 linhas) vem de `Cad_Filial`, `Cad_Participante_Inscricao` e `Cad_Empresa_Perfil_Fiscal`. O destinatário (19 linhas) vem de `Cad_Participante` e `Cad_Participante_Endereco`; quem não tem CNPJ nem CPF usa `Cad_Participante_Documento_Fiscal` com tipo "outros" e NIF (P-18 do documento 34). O ICMS (41 linhas) usa `Mov_Apuracao_Tributo_Item` com CST, benefício fiscal, desoneração, FCP e partilha. PIS, COFINS, FUST e FUNTTEL (19 linhas, com as retenções) usam a mesma entidade, com **FUST e FUNTTEL como linhas novas de `Cad_Imposto`** (dado, não estrutura), e as retenções ficam em `Mov_Titulo_Retencao`.

**O que o documento 34 já propôs e a NFCom reaproveita.** O IBS/CBS por item (47 linhas) entra por `Mov_Apuracao_Tributo_Item` (CST, classificação, base, alíquota e valor) e por `Mov_Apuracao_Tributo_Item_Complemento` (diferimento, devolução, redução, zona de livre comércio, tributação regular, estorno de crédito e compra governamental: P-4). A substituição e o cofaturamento usam `Mov_Nota_Fiscal_Saida_Referenciada` (tipos `substituicao` e `cofaturamento`), a compra governamental usa `Mov_Nota_Fiscal_Saida_Compra_Governamental` (P-2), a nota de antecipação usa `Mov_Nota_Fiscal_Saida_Item_Referencia` (P-3b), o vínculo com o pagamento usa `Mov_Dfe_Vinculo_Pagamento` (P-13) e os autorizados a baixar o XML usam `Mov_Nota_Fiscal_Saida_Autorizado_Xml`. O valor líquido do item (NT 2026.004) usa `Valor_Unitario_Liquido` e `Valor_Total_Liquido` do P-14.

**O que é calculado.** Os 31 campos de totais e os campos da chave, da versão, do QR Code e da UF de emissão não são gravados: saem dos itens e da configuração. Os 13 campos da assinatura digital ficam só no arquivo XML assinado em `Mov_Documento_Fiscal`.

## 5. Entidades e campos propostos

As sete entidades abaixo são novas. Todas são propostas, e as colunas e ligações estão na planilha anexa, na aba "Entidades propostas".

| Entidade | Para que serve | Campos principais |
|---|---|---|
| `Mov_Nfcom` | Extensão 1:1 de `Mov_Nota_Fiscal_Saida`: tipo de faturamento (normal, centralizado ou cofaturamento), indicadores de serviço pré-pago, de cessão de meios de rede e de nota de entrada, tipo de pagamento antecipado, centralizador (CNPJ e UF) e pontos de fidelidade (saldo, resgate e datas) | Tipo_Faturamento, Indicador_Pre_Pago, Indicador_Cessao_Meios_Rede, Indicador_Nota_Entrada, Tipo_Pagamento_Antecipado, Cnpj_Centralizador, Saldo_Pontos, Pontos_Resgatados |
| `Cad_Nfcom_Assinante` | O assinante: código único, tipo, tipo de serviço, contrato e terminal principal (número, UF e município, este último exigido pela NT 2026.004) | Codigo_Assinante, Tipo_Assinante, Tipo_Servico_Utilizado, ID_Gestao_Contrato, Numero_Terminal_Principal, ID_Municipio_Terminal |
| `Cad_Nfcom_Assinante_Terminal` | Terminais adicionais, um por linha | Numero_Terminal, ID_Estado |
| `Mov_Nfcom_Fatura` | Fatura do documento: competência, vencimento, período de uso, linha digitável, débito em conta, endereço de correspondência e QR Code do PIX | Competencia, Data_Vencimento, Linha_Digitavel, Url_Qrcode_Pix, ID_Titulo |
| `Mov_Nfcom_Item` | Extensão 1:1 do item: classificação do serviço, unidade básica de medida, CNPJ da operadora de longa distância e da cobrança de terceiro, validade do crédito, devolução e ressarcimento (tipo, data, processo, protocolo e observação) | ID_Classificacao_Servico, Unidade_Basica_Medida, Cnpj_Cobranca_Terceiro, Tipo_Ressarcimento |
| `Mov_Nfcom_Item_Processo` | Valores do item **sem** a aplicação do processo judicial: quantidade, valor, desconto, ICMS, PIS, COFINS, FCP e, desde a NT 2026.004, base, IBS e CBS | Base_Icms, Valor_Icms, Base_Ibs_Cbs, Valor_Ibs_Uf, Valor_Cbs |
| `Mov_Nfcom_Item_Processo_Numero` | Números dos processos (tipo e número, vários por item) | Tipo_Processo, Numero_Processo |

**Campos novos em entidades existentes ou propostas.** `Mov_Documento_Fiscal.Site_Autorizador` (compartilhado com a NF-e ABI); `Mov_Nota_Fiscal_Saida_Referenciada.Competencia_Emissao`, `Hash_Convenio_115` e `Motivo_Substituicao` (seis códigos, o 06 criado pela NT 2026.002); `Mov_Nota_Fiscal_Saida_Item_Referencia.Indicador_Nota_Anterior_Papel`. **Linhas novas de dado:** modelo 62 no domínio de modelos; FUST e FUNTTEL em `Cad_Imposto`; finalidade da nota com os valores 0 (normal), 3 e 4; tipos de referência `substituicao` e `cofaturamento`; e os domínios de `Cad_Classe_Sistema` para tipo de faturamento, de assinante, de serviço utilizado, unidade básica de medida, tipo de processo e de ressarcimento.

## 6. Histórico dos schemas

O schema da NFCom é o mesmo arquivo `nfcom_v1.00.xsd` em sete versões. A tabela mostra o que cada Nota Técnica acrescentou e quantas linhas do leiaute atual entraram em cada uma.

| Nota Técnica | O que trouxe | Linhas que entraram |
|---|---|---|
| NT 2023.002 rev 1.01 | Leiaute base 1.00: identificação, emitente, destinatário, assinante, itens com ICMS, PIS, COFINS, FUST, FUNTTEL, retenções, fatura, totais, substituição, cofaturamento, faturamento centralizado, fidelidade, processo referenciado, ressarcimento, autorizados a baixar o XML, informações adicionais, responsável técnico e QR Code | 230 |
| NT 2024.001 | ICMS90 ganha desoneração, código de benefício e FCP; FCP no processo referenciado | 5 |
| NT 2024.002 | Substituição e cofaturamento com competência de emissão e hash do Convênio 115; indicador de nota anterior em papel no faturamento centralizado | 7 |
| NT 2025.001 (RTC 1.14) | Primeira versão da reforma tributária: grupos de IBS e CBS por item (CST, classificação, IBS UF e município, CBS, diferimento, devolução, redução, tributação regular, crédito presumido, zona de livre comércio), compra governamental e totais de IBS/CBS | 59 |
| NT 2026.001 (vínculo de pagamento 1.01) | Grupo de vínculo com o pagamento (meio de pagamento, recebedor, instituição, número e identificador da transação) e os eventos 110300 e 110301 | 5 |
| NT 2026.002 (RTC 1.01) | Tipo de pagamento antecipado, referência à nota de antecipação, chave do documento anterior da compra governamental, CNPJ de cobrança de terceiro, percentual de devolução do tributo, alíquota e valor efetivos sem redução da zona de livre comércio, inscrição Suframa | 11 |
| NT 2026.004 (RTC 1.00) | Valores líquidos do item e do total, ICMS previsto do pagamento antecipado, IBS e CBS no processo referenciado, município do terminal principal, regras de alíquota 2026 a 2028 e de doação, total geral do documento | 9 |

Essa história importa por um motivo prático: a emissão precisa escolher o schema pela **data de emissão e pelo ambiente**, não por uma versão fixa. O `Cad_Dfe_Leiaute` com vigência (D-N6) já cobre isso; o que a NFCom acrescenta é que **o mesmo número de versão (1.00) tem sete pacotes**, então a chave de vigência é o pacote da Nota Técnica, não só o número do leiaute.

## 7. NT 2026.004 (reforma tributária)

**Cronograma.** Homologação em **13/10/2026** e produção em **16/11/2026** para os valores líquidos do item e do total, o IBS e a CBS no processo referenciado, a regra do total geral e as regras de alíquota. O grupo de **ICMS previsto do pagamento antecipado** (`gICMSPrevistoPagtoAntecip`, regras 1051 a 1053) tem datas próprias: homologação em **01/02/2027** e produção em **01/03/2027**. A obrigatoriedade do município do terminal principal (regra 434) é "implementação futura", sem data.

**Regras com data ou valor que viram parâmetro** (nada disso entra em código):

| cStat | Regra | Data ou valor | Tratamento |
|---|---|---|---|
| 1050 | Valor líquido do item (vProdLiq) difere de vItemLiq x qFaturada | NT 2026.004 | Regra de cálculo da emissão |
| 1051 | Grupo do ICMS previsto no pagamento antecipado informado fora de compra governamental ou pagamento antecipado | Homologação 01/02/2027; produção 01/03/2027 | Validação condicionada a data (parâmetro com vigência) |
| 1052 | Grupo do ICMS previsto informado sem tpPagAnt 1 ou 2 e sem tpOperGov 4 | Homologação 01/02/2027; produção 01/03/2027 | Idem |
| 1053 | Grupo do ICMS previsto ausente quando tpPagAnt é 1 ou 2, ou tpOperGov é 4 | Homologação 01/02/2027; produção 01/03/2027 | Idem |
| 1054 | Total líquido (total/vProdLiq) difere da soma dos itens | NT 2026.004 | Cálculo derivado |
| 316 | Alíquota de IBS da UF: 0,1% em 2026 (art. 343 da LC 214); 0,05% em 2027 e 2028 (art. 344); depois, alíquota de referência ou específica da UF. Zero quando o cClassTrib tem indicador de tributação regular. Em homologação (tpAmb=2) aceita as alíquotas de 2026 e de 2027 | 2026 a 2028 | Parâmetro em Cad_Aliquota e Cad_Cronograma_Transicao_Tributaria |
| 321 | Alíquota de IBS do município: 0% em 2026; 0,05% em 2027 e 2028; depois, alíquota do município. Zero com indicador de tributação regular | 2026 a 2028 | Idem |
| 326 | Alíquota da CBS: 0,90% em 2026 (art. 346 da LC 214). Zero com indicador de tributação regular, ou em zona incentivada (Manaus 1302603, Rio Preto da Eva 1303569, Itacoatiara 1301902, e municípios pares das cinco áreas de livre comércio) quando o cClassTrib permite alíquota zero. Até a publicação da alíquota de referência de 2027 vale a de 2026 | 2026 | Parâmetro; lista de municípios em tabela com vigência |
| 1055 | Doação (indDoacao=1) com destinatário pessoa jurídica de mesmo CNPJ-base do emitente | NT 2026.004 | Validação |
| 1056 | cClassTrib com indicador que veda doação e indDoacao informado | NT 2026.004 | Depende do indicador do cClassTrib (D-N62 do documento 41) |
| 1057 | cClassTrib com indicador que exige doação e indDoacao ausente | NT 2026.004 | Idem |
| 365 | vTotDFe: em 2026 repete vNF; a partir de 2027 é vNF + IBS + CBS (a introdução da NT diz que IBS e CBS já compõem vProd e não devem ser somados de novo: conflito interno do texto) | 2026 e 2027 | Derivado; regra com vigência |
| 434 | Município do terminal principal obrigatório | Regra de implementação futura, sem data | Parâmetro de obrigatoriedade com vigência |
| 409 | Município do terminal principal diverge da UF do terminal | NT 2026.004 | Validação |
| 410 | Município do terminal principal inexistente na tabela do IBGE | NT 2026.004 | Validação |

**Efeito sobre os valores.** A introdução da NT diz que o IBS e a CBS "compõem o vProd" a partir de 2027, e que por isso **não devem ser somados de novo** ao total. A seção 5 da mesma NT, porém, manda calcular `vTotDFe = vNF + IBS + CBS` a partir de 2027 e só repetir `vNF` em 2026. Os dois textos se contradizem; o dicionário não precisa escolher (o total é derivado), mas a regra de cálculo tem de nascer com vigência e ser conferida com o MOC quando ele chegar (pendência P40-04). O documento 42 registrou o mesmo conflito no CT-e (Q-6).

**Valor líquido.** `vItemLiq` e `vProdLiq` guardam o valor do serviço antes dos tributos (`vProdLiq = vItemLiq × qFaturada`; regra 1050) e `total/vProdLiq` a soma (regra 1054). Já estão no P-14 do documento 34.

## 8. IT 2025.002 v1.70: indicadores e crédito presumido

A tabela de classificação tributária da v1.70 traz, para cada CST e cClassTrib, indicadores que dizem **onde o código vale e o que ele exige**: tributação regular, crédito presumido da operação, monofasia padrão, estorno de crédito, tipo de receita bruta do Simples, tipo de doação e a marca de cada modelo (NF-e, NFC-e, CT-e, NFS-e, NFS-e Via, NFCom e NF-e ABI). Para a NFCom, as regras 1056 e 1057 (doação) e as exceções de alíquota zero (tributação regular) dependem desses indicadores, e o dicionário hoje não guarda nenhum. A solução já está proposta no documento 41 (D-N62): campos de indicador em `Cad_Cst` e `Cad_Cclasstrib`, mais as marcas por modelo, com vigência. A NFCom só precisa de **uma linha de marca a mais** (`indNFCom`).

**Novos cClassTrib na v1.70:** 000006, 200055, 200056, 400003, 400004 e 550026 a 550029. Os códigos e a vigência da versão (HML e PROD até 16/10/2026, quando a v1.70 é substituída) entram como dado em `Cad_Cclasstrib`, sem mudança de estrutura.

**Crédito presumido (cCredPres).** A planilha traz **13 códigos** (de 01 a 13), cada um com o artigo da LC 214/2025, se apropria por nota ou por evento, os indicadores de CBS e IBS, as alíquotas (calculada e divulgada por ano, fixa ou efetiva), o cClassTrib da nota referenciada, a vigência separada de CBS e IBS (vários códigos começam em 01/01/2027), a declaração de pagamento (`indDecPag`) e as marcas de modelo (NF-e, NFC-e, CT-e e NFS-e). A segunda aba descreve a base e a fórmula de cada código (valor líquido, valor da operação de aquisição, de venda ou de apuração). O catálogo `Cad_Credito_Presumido_Ibs_Cbs`, proposto no documento 42, **passa a ter fonte**: o documento 42 o dava como vazio por falta do anexo, mas a planilha agora enviada o preenche (o documento 42 já foi corrigido). A NFCom não tem coluna própria na planilha, o que quer dizer que, pelo catálogo, **nenhum código de crédito presumido é apropriado por NFCom** (a conferir no MOC).

## 9. Eventos

| Código | Evento | Schema | Campos | Destino no dicionário |
|---|---|---|---|---|
| 110111 | Cancelamento | evCancNFCom | descEvento, nProt, xJust | Mov_Dfe_Evento (já cobre; só o modelo 62) |
| 110300 | Vinculação do pagamento | evVincPgto | descEvento, nProt, pgto (meio, recebedor, instituição, número e identificador) | Mov_Dfe_Evento e Mov_Dfe_Vinculo_Pagamento (P-13 do documento 34) |
| 110301 | Cancelamento da vinculação do pagamento | evCancVincPgto | descEvento, nProt, nProtVincPgto | Mov_Dfe_Evento (referência ao evento 110300) |

## 10. Pendências

| Código | Pendência | Efeito |
|---|---|---|
| P40-01 | MOC NFCom, Anexo I: leiaute, regras e significado dos códigos (tpFat, tpAssinante, tpServUtil, uMed, finNFCom, motSub, tpRessarc) e tabela de classificação `cClass` | Os domínios entram só com o código; `cClass` fica vazio |
| P40-02 | MOC NFCom, Visão Geral: URLs dos serviços, contingência e prazos | Falta o endereço do modelo 62 em `Cad_Autoridade_Fiscal_Atendimento` |
| P40-03 | IT DFe 2026.001: tabela de meios de pagamento | `tpMeioPgto` fica como código aberto |
| P40-04 | Conflito do texto da NT 2026.004 sobre o total geral (seção 7) | A regra do total nasce com vigência e é conferida com o MOC |
| P40-05 | Data de obrigatoriedade do município do terminal principal (regra 434) | Parâmetro de obrigatoriedade com vigência, sem data |
| P40-06 | Schemas de consulta de distribuição e de cancelamento por substituição | Só os três eventos do pacote entram |

## 11. Decisões para Alberto

Os números D-N52 a D-N57 são deste documento. Os documentos 41 (D-N58 a D-N65), 42 (D-N66 a D-N72) e 43 (D-N73 a D-N80) usam as faixas seguintes.

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N52 | A NFCom é nota de saída (`Mov_Nota_Fiscal_Saida` e `_Item`) com extensão 1:1 `Mov_Nfcom` e `Mov_Nfcom_Item`, no mesmo padrão do CT-e (documento 42)? | Sim |
| D-N53 | Criar `Cad_Nfcom_Assinante` e `Cad_Nfcom_Assinante_Terminal`, ligados a `Cad_Gestao_Contrato` e `Cad_Participante`, em vez de campos soltos no participante? | Sim |
| D-N54 | Criar agora as sete entidades da seção 5 (mais a oitava, `Cad_Nfcom_Classificacao_Servico`, da Revisão 2), só como estrutura (sem telas), já que a D-N24 pediu para antecipar a NFCom? | Sim |
| D-N55 | Indicadores da IT 2025.002 v1.70 em `Cad_Cst` e `Cad_Cclasstrib` (D-N62 do documento 41) e crédito presumido em `Cad_Credito_Presumido_Ibs_Cbs` (documento 42), carregado com a planilha cCredPres (13 códigos), com marca `indNFCom`? | Sim |
| D-N56 | Datas e alíquotas da NT 2026.004 (13/10/2026, 16/11/2026, 01/02/2027 e 01/03/2027; IBS UF 0,1%, município 0%, CBS 0,9% em 2026; 0,05% e 0,05% em 2027 e 2028; municípios da zona de livre comércio) como parâmetros com vigência em `Cad_Aliquota`, `Cad_Cronograma_Transicao_Tributaria` e `Cad_Dfe_Leiaute`? | Sim. **Esclarecido pela D-N95 (11/10/2026):** alíquotas e cronograma ficam em `Cad_Aliquota` e `Cad_Cronograma_Transicao_Tributaria`; `Cad_Dfe_Parametro_Regra` guarda a regra de validação e aponta para eles; `Cad_Dfe_Leiaute` guarda só a versão e a data de início |
| D-N57 | Carregar os domínios do schema só com o código até o MOC (Anexo I e Visão Geral) chegar, e atualizar os significados depois? | Sim. Peço o envio do Anexo I, da Visão Geral e da IT DFe 2026.001 |

**Posso consolidar?**

# Origem: documento 42

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Desenho do CT-e e do MDF-e, modelos 57 e 58, com a NT 2026.004 — Documento 42

*Análise dos leiautes oficiais do MDF-e (modelo 58, schemas 3.00b e MOC) e do CT-e (modelos 57, 67 e 64, schemas 4.00 com a NT 2026.004 de IBS e CBS) que Alberto enviou, contra o dicionário e contra o que os documentos 33 a 41 já tinham proposto. Propostas de ajuste, nada consolidado: o dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

Li os três pacotes de schemas do MDF-e 3.00b (NT 2024.001, 2024.002 e 2025.001), o MOC 3.00b (Visão Geral e Anexo I), o DAMDFE, o pacote de schemas do CT-e 4.00 (NT 2026.004, RTC 1.00 com 47 XSD), o MOC 4.00 e a própria NT 2026.004, e comparei campo a campo com o dicionário e com a classificação dos documentos 33 e 34. São 355 linhas folha do MDF-e e 1.270 do CT-e (CT-e 57 com o Simplificado, CT-e OS, GTV-e, os modais e os eventos).

No MDF-e, **25 linhas já estão cobertas** pelo dicionário, 83 por propostas dos documentos 33 e 34, 34 são derivadas, 74 ficam só no XML e **139 são lacunas** (67 campos novos e 72 que pedem entidade nova). No CT-e, **440 estão cobertas**, 224 por propostas, 121 derivadas, 270 só no XML e **215 são lacunas** (84 campos novos e 131 em entidade nova). Pouco do MDF-e está coberto porque o dicionário não tem nada de manifesto: o que existe é a proposta A.5 do documento 33.

**Uma correção ao que se supunha.** `Mov_Cte`, `Mov_Mdfe` e as demais entidades da seção A.5 do documento 33, e também `Mov_Documento_Fiscal`, `Mov_Dfe_Evento` e o framework, são propostas ainda não consolidadas: o `model.json` tem 543 entidades e nenhuma de CT-e, MDF-e ou DF-e. Quando este documento diz "proposta dos docs 33/34", é isso. O desenho que proponho trata o CT-e emitido como nota de saída (com um item de serviço) mais `Mov_Cte`, o CT-e recebido como nota de entrada mais `Mov_Cte`, e o MDF-e fora das notas, só com `Mov_Mdfe` e filhas, ligado à Expedição. São **16 entidades novas**, 22 ajustes a entidades existentes ou propostas, 12 domínios novos e 35 parâmetros com vigência, além de três correções à proposta do documento 33: o CT-e não tem "anulação", o CIOT é do MDF-e e o CST do ICMS é por item.

**Datas que pesam.** A NT 2026.004 entra em homologação em 13/10/2026 e em produção em 16/11/2026: valores líquidos, fim da EPEC e da FS-DA, contingência offline e o evento de crédito presumido do tomador. A nova estrutura do CT-e Simplificado entra em 16/11/2026 e 14/12/2026. A NT se contradiz em três pontos que o desenho registra sem resolver (datas do ICMS previsto, fórmula do total do documento e redação do evento 211110). Em ambos os leiautes, prazo, alíquota, data e lista são parâmetro com vigência (`Cad_Dfe_Parametro_Regra`), nunca código.

Faltou material: o Anexo I do MOC do CT-e, os pacotes anteriores de schemas e os textos das NTs do MDF-e (seção 2). Por isso o histórico de versões é medido só no MDF-e (seção 5). Proponho as **decisões D-N66 a D-N72** (seção 11). Nada foi alterado no dicionário.

## 2. Fontes lidas

| Fonte | Versão e data | O que contém | Uso neste documento |
|---|---|---|---|
| Schemas do MDF-e 3.00b, pacote da NT 2024.001 | PL_MDFe_300b_NT012024_v1.02; 41 XSD | Leiaute do MDF-e antes das duas NTs seguintes. Não há pacote anterior a este | Linha de base da comparação de versões (seção 5) |
| Schemas do MDF-e 3.00b, pacote da NT 2024.002 | PL_MDFe_300b_NT022024_1.02; 41 XSD | Acrescenta a prestação parcial e amplia `xSolic` | Comparado com o pacote da NT 2024.001 |
| Schemas do MDF-e 3.00b, pacote da NT 2025.001 | PL_MDFe_300b_NT012025_1.04 (a pasta interna chama-se "1.05"); 41 XSD | CNPJ alfanumérico e ajustes do pagamento, do vale-pedágio, do produto predominante e do aquaviário | Leiaute vigente: base da classificação campo a campo (355 linhas) |
| MOC do MDF-e 3.00b, Visão Geral | Agosto de 2022; 82 páginas | Serviços, contingência, uso indevido, eventos (tabela 3.7.1 e capítulo 6), QR Code, regras por evento | Regras de negócio e prazos da seção 4; todos os prazos viram parâmetro |
| MOC do MDF-e 3.00b, Anexo I (leiaute e regras de validação) | Agosto de 2022; 45 páginas | Todas as regras de validação com código de rejeição (grupos F, G, K) | Regras de negócio e prazos da seção 4 |
| DAMDFE (documento Word) | Datado "agosto (2021)"; 119 linhas | Impressão do manifesto | Só como referência de impressão; não cria campo |
| Schemas do CT-e 4.00, pacote da NT 2026.004 (RTC 1.00) | PL_CTe_400_NT2026.004 RTC_1.00; 47 XSD | CT-e (57), CT-e OS (67), GTV-e (64), CT-e Simplificado, os sete leiautes de modal (rodoviário, rodoviário OS, aéreo, aquaviário, ferroviário, dutoviário e multimodal) e 14 eventos | Base da classificação campo a campo (1.270 linhas) |
| MOC do CT-e 4.00, Visão Geral | Agosto de 2022; 102 páginas (anterior às NTs da reforma) | Serviços, contingência, tabela 3.7.1 de eventos, capítulos 12 e 13 (CFOP e campos impedidos de carta de correção) | Eventos e prazos do CT-e (seções 3 e 6) |
| NT 2026.004 do CT-e, Reforma Tributária do Consumo | Versão 1.00, setembro de 2026; 16 páginas | Valores líquidos, ICMS previsto, alíquotas de transição, vTotDFe, fim da EPEC e da FS-DA, emissão offline, estrutura do CT-e Simplificado e evento 211110 | Seção 6 inteira |
| Pacote de evento "Insucesso do CT-e" (pasta bt) | Evento_InsucessoCTe_PL_v1.01 | Eventos 610190 e 610191, registrados no ambiente nacional sobre o CT-e | Documento 38 já os deixa adiados; aqui só conferidos |
| Pacote de evento "Registro de Passagem Automático originado no MDF-e" (pasta bt) | Evento_RegPasAutoMDFe_PL_v1.01 | Evento 510630 | Documento 38 já o deixa adiado; o MOC do MDF-e lista o 510620 (conflito na pendência Q-13) |

**Material que não chegou.** Cada item abaixo limita uma parte da análise e consta também na aba "Pendências" da planilha.

| Nº | O que faltou | O que há no lugar | Efeito |
|---|---|---|---|
| F-1 | Anexo I do MOC do CT-e (leiaute e regras de validação campo a campo) | Não foi enviado. As regras do CT-e que conheço vêm da Visão Geral, da NT 2026.004 e dos schemas; as dos grupos de documentos, do ICMS e das validações por modal não foram vistas | Regra de negócio do CT-e fica incompleta; a classificação de campos não depende dele |
| F-2 | Schemas do CT-e anteriores ao pacote da NT 2026.004 e as NTs do CT-e anteriores | Só há um pacote do CT-e | Não foi possível fazer a comparação de versões do CT-e; só o histórico do MDF-e (seção 5) tem diferenças medidas |
| F-3 | Pacote do MDF-e anterior à NT 2024.001 e os textos das três NTs do MDF-e | Só os schemas das três NTs chegaram | A NT 2024.001 não pode ser descrita por diferença (é a linha de base); o motivo de cada mudança é inferido do próprio schema |
| F-4 | Schemas de envio, retorno e distribuição DF-e do CT-e | O pacote do CT-e traz recepção do CT-e, eventos e consultas, mas não a distribuição | Recepção do CT-e emitido por terceiro (frete comprado) fica sem a mensagem de distribuição lida; ver Q-12 |
| F-5 | Tabela de crédito presumido (cCredPres) | **Resolvida em parte.** A planilha `IT 2025.002 v.1.70 - cCredPres.xlsx` (13 códigos, com marca para NF-e, NFC-e, CT-e e NFS-e) chegou em 05/10/2026 no pacote da NFCom (documento 40). Falta só conferir se coincide com o Anexo IV citado pela NT 2026.004 do CT-e, que não foi lido | O catálogo `Cad_Credito_Presumido_Ibs_Cbs` pode ser carregado com os 13 códigos e as vigências da planilha; o ERP valida localmente as regras 1061 a 1071 |
| F-6 | Tabelas do MOC do MDF-e (embarcações, portos, terminais) e a tabela de cClassTrib aplicável ao CT-e | Não foram enviadas | Aquaviário fica fora da primeira onda; cClassTrib do CT-e reaproveita `Cad_Cclasstrib` e `Cad_Cclasstrib_Documento` |
| F-7 | Lista de CFOP aceitos no CT-e (capítulo 12 do MOC) conferida com a NT de CFOP de 2026 | O MOC de 2022 traz a lista; a NT de CFOP não foi enviada | A lista vai para carga com vigência, e não para o código (Q-11) |

## 3. Framework: como entram os modelos 57, 58, 64 e 67

O framework dos documentos 33 e 34 já atende qualquer modelo por cadastro: um modelo novo é uma linha em `Cad_Classe_Sistema` (domínio `modelo_documento_fiscal`), uma versão em `Cad_Dfe_Leiaute`, uma ou mais linhas em `Cad_Autoridade_Fiscal_Atendimento` e a configuração do emitente em `Cad_Dfe_Emitente_Configuracao`. O que a D-N6 deixa para quando houver cliente e leiaute oficial é só a entidade de conteúdo; para o CT-e e o MDF-e o leiaute oficial chegou e o documento 33 já propôs o conteúdo (A.5). A D-N1 (chave e protocolo no Documento Fiscal e na nota) vale para o CT-e emitido e recebido, e a D-N51 (tipo de autorizador no protocolo) vale com as posições da tabela abaixo: a chave do CT-e e do MDF-e tem 44 posições e não carrega o site do autorizador.

Duas regras guiam o desenho: regra legal é parâmetro com vigência e nunca código; e o ERP não limita o tipo de cliente (o evento 211110, por exemplo, vale para qualquer tomador de transportador autônomo ou MEI, e não só para um perfil de empresa).

| Item do framework | CT-e 57 | CT-e OS 67 | GTV-e 64 | MDF-e 58 |
|---|---|---|---|---|
| Linha em `Cad_Classe_Sistema` (domínio `modelo_documento_fiscal`) | 57 (inclui o CT-e Simplificado, que tem raiz própria e `tpCTe` 5 e 6) | 67 | 64 | 58 |
| Raiz do XML e versão do leiaute em `Cad_Dfe_Leiaute` | `CTe` e `CTeSimp`; 4.00 (NT 2026.004, RTC 1.00) | `CTeOS`; 4.00 | `GTVe`; 4.00 | `MDFe`; 3.00 (MOC 3.00b), pacote da NT 2025.001 |
| Autoridade em `Cad_Autoridade_Fiscal_Atendimento` | SEFAZ da UF do emitente, ou SVRS e SVSP (SEFAZ Virtual) quando a UF delega; contingência pela SVC-RS (tpEmis 7) e SVC-SP (tpEmis 8) | Igual ao 57 | Igual ao 57 (tpEmis só 1 e 2) | Ambiente Nacional (SVRS) único; não há roteamento por UF |
| Prefixo do protocolo (1 posição, D-N51) | 1 normal, 2 alternativo, 3 SEFAZ Virtual-RS, 5 SEFAZ Virtual-SP, 7 SVC-RS, 8 SVC-SP | Igual ao 57 | Igual ao 57 | 9 Ambiente Nacional, 2 site alternativo |
| Formas de emissão em `Tipo_Emissao` | 1 normal, 2 contingência offline, 3 regime especial NFF, 7 e 8 SVC. A NT 2026.004 elimina 4 (EPEC) e 5 (FS-DA) e aceita o 2 de imediato | 1, 2, 7, 8 | 1 e 2 | 1 normal, 2 contingência offline, 3 NFF |
| Processo de emissão (`procEmi`) | 0 aplicativo do contribuinte, 3 aplicativo do SEBRAE, 4 PAA | 0 e 3 (no CT-e OS o 3 é "aplicativo do Fisco" no schema; Q-9) | Não existe no GTV-e | 0 e 4 (PAA); o 4 entrou na NT 2025.001 |
| Contingência em `Mov_Dfe_Contingencia` | Offline: 168 h para transmitir; atraso maior só é aceito se emitido em offline (cStat 150) | Igual | Igual | Offline: 168 h (MOC, cap. 11); mesma chave e mesmo `cMDF`; o MOC recomenda pular um número |
| Série em `Cad_Serie_Documento_Fiscal` | Zero para série única | Igual | Igual | Faixa 920 a 969 reservada a pessoa física com inscrição estadual (F69 e F70, rej. 232 e 233) |
| Certificado e assinatura em `Cad_Dfe_Emitente_Configuracao` | Certificado do emitente; NFF e PAA: ver abaixo | Igual | Igual | Certificado do emitente; NFF e PAA: ver abaixo |
| Chave de acesso | 44 posições; CNPJ alfanumérico `[0-9]{6}[A-Z0-9]{12}[0-9]{26}` | Igual | Igual | Igual (NT 2025.001) |

**Nota Fiscal Fácil (`tpEmis` 3).** Quem assina e transmite é a SVRS com o e-CNPJ dela: no CT-e valem as regras A08, A09, A10 e E04 (rejeições 900, 906, 904 e 901) e no MDF-e as regras A08 e A09 (rejeições 900 e 904). O ERP do emitente não assina esses documentos e `Cad_Dfe_Emitente_Configuracao` não exige certificado para eles. Várias regras do MDF-e abrem exceção para `tpEmis` 3 (F81, F85 a F88, F91 a F93 e F110: duplicidade, não encerramento, seguro e situação do RNTRC), por isso `Tipo_Emissao` precisa distinguir o valor.

**Provedor de Assinatura e Autorização, PAA (`procEmi` 4).** O grupo `infPAA` identifica o provedor. O PAA atende pessoa física e MEI, que se vinculam ao provedor no portal DFe da SVRS pelo gov.br; o evento gerado por PAA obriga a SEFAZ a conferir a situação do CNPJ no cadastro MEI. O evento de prestação em desacordo (610110) pode ser assinado com o certificado da SVRS/PROCERGS quando o tomador está identificado pelo gov.br (regra E03, exceção 2). O ERP guarda o processo de emissão e o CNPJ do provedor, mas não implementa a assinatura do PAA.

**Contingência EPEC e FS-DA.** A NT 2026.004 elimina `tpEmis` 4 e 5 do CT-e, o evento 110113 e o 240160 (a NT escreve "24160"; a tabela 3.7.1 do MOC diz 240160). Eventos desses tipos passam a ser rejeitados com 629. A exceção é a SEFAZ de Minas Gerais, que mantém a redação das regras G103, G215 e G217 e a rejeição 928. O ERP não implementa EPEC nem FS-DA para o CT-e; o valor `epec` do domínio fica para a NF-e.

**Quatro modelos, três famílias de conteúdo.** CT-e, CT-e OS e GTV-e têm cabeçalho, tomador e valores parecidos e compartilham `Mov_Cte`; o MDF-e é um manifesto de carga sem valor fiscal e não é nota. A seção 7 mostra como cada um se liga ao modelo existente.

## 4. MDF-e: campos, eventos e regras de negócio

### 4.1 O que o MDF-e é para o ERP

O manifesto agrupa os documentos de uma viagem (CT-e, NF-e e outros MDF-e) e não tem valor fiscal próprio: não é escriturado, não gera título e não tem item. Por isso **o MDF-e não vira nota**: o conteúdo fica em `Mov_Mdfe` e filhas (proposta A.5 do documento 33, com os ajustes da seção 9), e o dado do documento (chave, protocolo, status, XML) fica em `Mov_Documento_Fiscal`. A ligação com o transporte próprio é `Mov_Expedicao_Saida` (existente), e quando há mais de um modal, `Mov_Expedicao_Trecho`. O tipo de emitente (`tpEmit`) distingue o prestador de serviço de transporte (1), o transportador de carga própria (2) e o prestador que emitirá CT-e globalizado (3); o schema manda preencher 2 para emitentes de NF-e que transportam carga própria. O tipo de transportador (`tpTransp`) é ETC (1), TAC (2) ou CTC (3).

O modal rodoviário concentra o que a Mlegate precisa agora: 72 linhas de RNTRC, vale-pedágio, contratante, pagamento do frete, veículos e condutores. Os modais aéreo, aquaviário e ferroviário somam 38 linhas e ficam só no XML até haver cliente (D-N68), cada um com esboço de entidade na planilha.

### 4.2 Cobertura por área

| Grupo | Área | Linhas | Cob. | Prop. | Der. | XML | Campo | Ent. | Destinos principais |
|---|---|---|---|---|---|---|---|---|---|
| MDF-e: documento | Identificação | 19 | 0 | 9 | 6 | 0 | 4 | 0 | `Mov_Documento_Fiscal`, `Mov_Mdfe`, `Cad_Serie_Documento_Fiscal` |
|  | Percurso e municípios | 5 | 0 | 5 | 0 | 0 | 0 | 0 | `Mov_Mdfe_Municipio`, `Mov_Mdfe_Percurso` |
|  | Emitente | 15 | 15 | 0 | 0 | 0 | 0 | 0 | `Cad_Filial`, `Cad_Participante_Endereco`, `Cad_Participante_Email` |
|  | Modal | 2 | 0 | 0 | 2 | 0 | 0 | 0 | `Mov_Mdfe`, `Cad_Dfe_Leiaute` |
|  | Documentos transportados | 12 | 0 | 2 | 0 | 0 | 10 | 0 | `Mov_Mdfe_Documento` |
|  | Unidades e lacres | 25 | 0 | 0 | 0 | 0 | 0 | 25 | `Mov_Dfe_Unidade_Transporte`, `Mov_Dfe_Lacre` |
|  | Produtos perigosos | 18 | 0 | 0 | 0 | 0 | 0 | 18 | `Mov_Dfe_Produto_Perigoso` |
|  | Seguro | 7 | 0 | 4 | 0 | 0 | 2 | 1 | `Mov_Mdfe_Seguro`, `Mov_Mdfe_Seguro_Averbacao` |
|  | Produto predominante | 10 | 0 | 0 | 0 | 0 | 10 | 0 | `Mov_Mdfe`, `Cad_Classificacao_Mercadoria` |
|  | Totais | 6 | 0 | 2 | 3 | 0 | 1 | 0 | `Mov_Mdfe`, `Mov_Mdfe_Documento`, `Cad_Unidade_Medida` |
|  | Demais grupos | 31 | 6 | 2 | 3 | 18 | 2 | 0 | `Mov_Documento_Fiscal`, `Cad_Dfe_Emitente_Configuracao`, `Mov_Nota_Fiscal_Saida_Autorizado_Xml` |
| MDF-e: modais | Rodoviário: ANTT | 5 | 0 | 1 | 0 | 0 | 1 | 3 | `Mov_Mdfe_Ciot`, `Mov_Mdfe` |
|  | Rodoviário: vale-pedágio | 7 | 0 | 2 | 0 | 0 | 5 | 0 | `Mov_Mdfe_Vale_Pedagio` |
|  | Rodoviário: contratante e pagamento | 26 | 0 | 6 | 0 | 0 | 8 | 12 | `Mov_Mdfe_Pagamento_Frete`, `Mov_Mdfe_Contratante`, `Mov_Mdfe_Pagamento_Componente` |
|  | Rodoviário: veículos | 33 | 4 | 25 | 0 | 0 | 4 | 0 | `Cad_Veiculo_Transporte`, `Cad_Participante`, `Cad_Participante_Inscricao` |
|  | Unidades e lacres | 1 | 0 | 0 | 0 | 0 | 0 | 1 | `Mov_Dfe_Lacre` |
|  | Outros modais (onda 2) | 38 | 0 | 0 | 0 | 38 | 0 | 0 | `Mov_Mdfe_Modal_Aquaviario`, `Mov_Mdfe_Vagao`, `Mov_Mdfe_Modal_Aereo` |
| MDF-e: eventos | Evento: envelope | 30 | 0 | 5 | 7 | 18 | 0 | 0 | `Mov_Dfe_Evento`, `Mov_Documento_Fiscal`, `Cad_Classe_Sistema` |
|  | Evento 110111: cancelamento | 3 | 0 | 1 | 2 | 0 | 0 | 0 | `Cad_Dfe_Evento_Tipo`, `Mov_Documento_Fiscal`, `Mov_Dfe_Evento` |
|  | Evento 110117: confirmação do serviço de transporte | 2 | 0 | 0 | 2 | 0 | 0 | 0 | `Cad_Dfe_Evento_Tipo`, `Mov_Documento_Fiscal` |
|  | Evento 110112: encerramento | 6 | 0 | 0 | 2 | 0 | 4 | 0 | `Mov_Mdfe`, `Cad_Dfe_Evento_Tipo`, `Mov_Documento_Fiscal` |
|  | Evento 110114: inclusão de condutor | 3 | 0 | 2 | 1 | 0 | 0 | 0 | `Mov_Mdfe_Condutor`, `Cad_Dfe_Evento_Tipo` |
|  | Evento 110115: inclusão de DF-e | 7 | 0 | 5 | 2 | 0 | 0 | 0 | `Mov_Mdfe_Municipio`, `Mov_Mdfe_Documento`, `Cad_Dfe_Evento_Tipo` |
|  | Eventos 110116 e 110118: pagamento da operação | 44 | 0 | 12 | 4 | 0 | 16 | 12 | `Mov_Mdfe_Pagamento_Frete`, `Mov_Mdfe_Pagamento_Componente`, `Mov_Mdfe_Pagamento_Parcela` |

Cob. = coberto; Prop. = proposta dos docs 33/34; Der. = derivado; XML = só no XML; Campo = campo novo; Ent. = entidade nova. Os significados estão na seção 8; as 355 linhas campo a campo estão na aba "MDF-e campos".

O bloco **Emitente** (15 linhas) está todo coberto por `Cad_Filial` e pelas tabelas de participante. **Unidades de transporte, lacres e produtos perigosos** somam 44 linhas e viram três entidades genéricas que o CT-e também usa (`Mov_Dfe_Unidade_Transporte`, `Mov_Dfe_Lacre` e `Mov_Dfe_Produto_Perigoso`). O **pagamento do frete** é a maior lacuna: 70 linhas entre o MDF-e e os eventos 110116 e 110118, que viram contratante, CIOT, componentes e parcelas (parcela com ligação opcional ao título a pagar).

### 4.3 Eventos do MDF-e

Os sete eventos do schema foram conferidos, um a um, contra o MOC (capítulo 6 e tabela 3.7.1). Os eventos do Fisco e de terceiros que a tabela lista sem schema (310620, 510620, 310112, 240170 e a família 900120 a 900137 do FAT-e) o ERP só recebe, quando chegam na consulta de situação; ficam como linha do domínio `tipo_evento_dfe`, sem tela. As regras que dependem do estado do manifesto (já cancelado, já encerrado, circulação registrada, carregamento posterior) o ERP verifica antes de enviar, com a rejeição da SEFAZ como confirmação.

| Código | Evento | Quem registra | Situação | Proposta |
|---|---|---|---|---|
| 110111 | Cancelamento | Emitente | Proposta dos docs 33/34 | Mov_Dfe_Evento (Justificativa, Protocolo_Evento); `Mov_Documento_Fiscal.Status` passa a cancelado. Prazo em `MDFE-CANCELAMENTO-PRAZO` |
| 110112 | Encerramento | Emitente (ou terceiro, com `indEncPorTerceiro`) | Campo novo | Mov_Mdfe.Data_Encerramento, ID_Estado_Encerramento, ID_Municipio_Encerramento e Indicador_Encerrado_Por_Terceiro |
| 110114 | Inclusão de condutor | Emitente | Proposta dos docs 33/34 | Mov_Mdfe_Condutor com ID_Dfe_Evento (campo novo) |
| 110115 | Inclusão de DF-e | Emitente | Proposta dos docs 33/34 | Mov_Mdfe_Municipio e Mov_Mdfe_Documento com ID_Dfe_Evento |
| 110116 | Pagamento da operação de transporte | Emitente que contratou o TAC | Entidade nova | Mov_Mdfe_Pagamento_Frete (ID_Dfe_Evento_Origem), Mov_Mdfe_Pagamento_Componente e Mov_Mdfe_Pagamento_Parcela |
| 110117 | Confirmação do serviço de transporte | Contratante (autor 4) | Derivado | Mov_Dfe_Evento com Papel_Autor contratante e ID_Participante_Autor; só é emitido pelo ERP quando a Mlegate é contratante |
| 110118 | Alteração no pagamento do serviço de transporte | Emitente | Entidade nova | Mesmas entidades do 110116; o evento anterior fica preservado (histórico por evento) |
| 310620 | Registro de passagem | Fisco | Só no XML | Evento recebido na consulta; vira linha de domínio `tipo_evento_dfe`, sem tela |
| 510620 | Registro de passagem automático | Outros (ONE) | Só no XML | Idem. O pacote da pasta bt traz o 510630 com outro nome (Q-13) |
| 310112 | Encerramento do Fisco | Fisco (SVRS) | Só no XML | Recebido; atualiza o encerramento do MDF-e (Data_Encerramento) com marca de origem Fisco |
| 240170 | Liberação do prazo de cancelamento | Fisco do emitente (via WS ou Extranet) | Só no XML | Recebido; libera cancelamento fora do prazo em `MDFE-CANCELAMENTO-PRAZO` |
| 900120 a 900137 (900120, 900121, 900134, 900135, 900136, 900137) | FAT-e: cessão de ônus de gravame, pagamento total e baixa de ativo financeiro em garantia, e os cancelamentos | SVBA (autor 9) | Só no XML | Fora do escopo; ficam como linhas de domínio se um dia chegarem pela consulta |

As regras conferidas de cada evento, com os códigos de rejeição, estão na aba "Eventos".

### 4.4 Regras de negócio e prazos

Tudo o que depende de prazo, limite, faixa ou formato vira parâmetro com vigência em `Cad_Dfe_Parametro_Regra` (seção 9), com o código da rejeição como referência. Os valores abaixo foram copiados do MOC 3.00b de agosto de 2022; como o MOC é anterior às NTs de 2024 e 2025, cada prazo precisa ser conferido antes de ativar (Q-18).

| Código da regra | Regra | Valor | Unidade | Rejeição ou fonte | Observação |
|---|---|---|---|---|---|
| MDFE-CANCELAMENTO-PRAZO | Prazo para cancelar o MDF-e depois da autorização | 24 | horas | K04, rej. 220 | Exceção: carregamento posterior sem evento de inclusão de DF-e. O Fisco libera o prazo pelo evento 240170 |
| MDFE-EMISSAO-ATRASO | Atraso máximo da data de emissão em relação à recepção (emissão normal) | 24 | horas | F80, rej. 228 | Só para `tpEmis` 1 |
| MDFE-EMISSAO-FUTURA-TOLERANCIA | Tolerância quando a data de emissão é maior que a de recebimento | 5 | minutos | F79, rej. 212 | Hora local do emissor |
| MDFE-CONTINGENCIA-PRAZO | Prazo para transmitir o MDF-e emitido em contingência offline | 168 | horas | MOC, cap. 11 | Mantém a mesma chave e o mesmo `cMDF` |
| MDFE-CARREGA-POSTERIOR-PRAZO | Prazo para o evento de inclusão de DF-e num MDF-e com carregamento posterior; vencido, o emitente é bloqueado | 168 | horas | F25, rej. 712 | Bloqueia nova emissão do mesmo emitente |
| MDFE-NAO-ENCERRADO-EMITENTE | MDF-e não encerrado há mais de N dias bloqueia o emitente | 30 | dias | F86, rej. 686 | Não vale para `tpEmis` 3 |
| MDFE-NAO-ENCERRADO-PLACA | MDF-e não encerrado há mais de N dias para a placa, com no máximo 2 UF de percurso | 5 | dias | F87, rej. 462 | Modal rodoviário; não vale para `tpEmis` 3 |
| MDFE-USO-INDEVIDO-COTA | Rejeições de bloqueio (462, 610, 611 e 686) permitidas por hora antes da punição | 5 | rejeições por hora | MOC, item 8.3 | Da sexta rejeição em diante, a SEFAZ suprime a chave e o protocolo no retorno |
| MDFE-USO-INDEVIDO-PUNICAO | Duração da punição por uso indevido | 1 | hora | MOC, item 8.3 | Contada a partir da sexta rejeição |
| MDFE-CONSULTA-JANELA | Janela da consulta de situação, contada da emissão | 180 | dias | MOC, item 4.3.3 |  |
| MDFE-CHAVE-ANTIGA | Consulta a chave com mais de N meses de atraso | 6 | meses | G02, rej. 460 |  |
| MDFE-TOLERANCIA-SOMA | Tolerância na soma dos componentes e das parcelas do pagamento | 0,01 | R$ | K11 e K15, rej. 746 e 738; F52 a F66 | Para mais ou para menos |
| MDFE-EVENTO-SEQUENCIA-MAXIMA | Número sequencial máximo do evento, por tipo | 1 ou 1 a 99, conforme o evento | ocorrências | K01, rej. 636; GP12 | Cancelamento, encerramento e pagamento da operação: 1. Inclusão de condutor, inclusão de DF-e, confirmação do serviço e alteração do pagamento: até 99 |
| MDFE-SERIE-PESSOA-FISICA | Faixa de série reservada a pessoa física com inscrição estadual | 920 a 969 | série | F69 e F70, rej. 232 e 233 |  |
| MDFE-PLACA-PADRAO | Padrão da placa do veículo | [A-Z]{3}[0-9][0-9A-Z][0-9]{2} | expressão regular | F89, rej. 646 | Cobre a placa antiga e a Mercosul |
| MDFE-QRCODE-VIGENCIA | Data em que o QR Code passa a ser exigido | a combinar entre Fisco e empresas | data | MOC, cap. 9 | Sem data nas fontes; não grava valor inventado |

Outras regras do MOC que o ERP valida antes de enviar, sem parâmetro numérico:

- **Carregamento posterior** (`indCarregaPosterior` 1): um município de carregamento e um de descarregamento, iguais (F21, rej. 703); mesma UF e diferente de EX (F22, 704); só modal rodoviário (F23, 705); só tipo de emitente 2, transporte próprio (F24, 707); sem documentos no ato da emissão (F27, 706); cancelamento vedado depois de incluir DF-e em outro município (K08, 710); encerramento exige inclusão de DF-e (K10, 715).
- **Seguro da carga**: obrigatório no modal rodoviário quando `tpEmit` é 1 ou 3 (F91, rej. 698), com seguradora, apólice e averbação completas (F92, 699) e responsável informado quando for o contratante (F93, 542). A emissão pela Nota Fiscal Fácil dispensa o grupo, a averbação e o responsável.
- **RNTRC**: situação válida (F110, rej. 682), associado ao transportador pelo CNPJ-base (F111, 687) e vinculado à placa de tração (F112, 683). As três são facultativas na tabela do MOC.
- **Placa**: formato `[A-Z]{3}[0-9][0-9A-Z][0-9]{2}` quando as UFs de carregamento e descarregamento diferem (F89, rej. 646).
- **Série**: faixa 920 a 969 reservada a pessoa física com inscrição estadual (F69 e F70, rej. 232 e 233).
- **Tomadores**: o grupo de informações dos tomadores é obrigatório para o prestador de serviço de transporte no modal rodoviário (F94, rej. 578).
- **Soma dos componentes e das parcelas** do pagamento igual ao valor do contrato, com tolerância de R$ 0,01 (K11 e K15, rej. 746 e 738).
- **Nota Fiscal Fácil** (`tpEmis` 3): exceção às regras F81, F85 a F88, F91 a F93 e F110.
- **QR Code**: obrigatório só depois de data a combinar entre Fisco e empresas; a URL é a do portal da SVRS com `chMDFe` e `tpAmb`, mais `sign` na contingência.

## 5. Histórico das três NTs do schema 3.00b

Medi o histórico comparando os três pacotes de schemas entre si (campo, tipo, ocorrência, tamanho, valores e descrição) e os tipos básicos. Deu **52 diferenças de leiaute e 7 de tipos**, todas na aba "Histórico de versões MDF-e". Não há pacote anterior à NT 2024.001 e os textos das NTs não foram enviados, então a NT 2024.001 só pode ser descrita contra o Anexo I do MOC de 2022, e o porquê de cada mudança é inferido do próprio schema (F-3).

| NT | Tamanho da mudança | O que mudou | Impacto no dicionário |
|---|---|---|---|
| NT 2024.001 | Linha de base (pacote anterior não enviado) | Comparado com o Anexo I de 2022, o único campo que o pacote traz a mais é `indEncPorTerceiro` no evento de encerramento (comparação por nome de tag). O motivo de a NT existir não pode ser lido dos schemas | Mov_Mdfe.Indicador_Encerrado_Por_Terceiro |
| NT 2024.002 | 2 campos novos e 1 ampliação (5 diferenças) | Prestação parcial: `indPrestacaoParcial` e o grupo `infNFePrestParcial` (com `chNFe`) no CT-e de cada município de descarregamento. `xSolic` do grupo `infSolicNFF` passa de 2.000 para 8.000 posições, no MDF-e e no evento | Mov_Mdfe_Documento.Indicador_Prestacao_Parcial e linha filha com ID_Mdfe_Documento_Pai |
| NT 2025.001 | 47 diferenças de leiaute e 7 de tipos | CNPJ alfanumérico em todos os campos de CNPJ, nas três chaves, no Id do evento e no QR Code, e remoção de `TCnpjVar`; `TStat` passa a 3 ou 4 dígitos; `procEmi` ganha 4 (PAA); `tpCarga` ganha 12; produto predominante cita a Resolução ANTT 5.867/2020; MMSI no aquaviário; CIOT passa a opcional; `nCompra` vira IDVPO; `tpValePed` fica com 01 e 04; CNPJ do contratante deixa de aceitar valor vazio; pagamento do frete vira pagamento do contrato; `tpComp` ganha 04 (Frete), no MDF-e e nos eventos 110116 e 110118 | Modelo de CNPJ alfanumérico (documento 34); Processo_Emissao; Tipo_Carga; Mov_Mdfe_Vale_Pedagio; Mov_Mdfe_Pagamento_Componente |
| MOC 3.00b (agosto de 2022) | Anterior às três NTs | SOAP Header opcional (homologação em 04/2023 e produção em 06/2023), `nSeqEvento` ampliado a 3 posições e desuso das rejeições 226 e 249 | Sem campo; só configuração do serviço em Cad_Autoridade_Fiscal_Servico |

O ponto de maior consequência é o CNPJ alfanumérico: a chave de 44 posições passa a ser `[0-9]{6}[A-Z0-9]{12}[0-9]{26}` e o CNPJ `[A-Z0-9]{12}[0-9]{2}`, o que obriga a chave de acesso, o CNPJ do participante e da filial e o identificador do evento a aceitar letras (o documento 34 já registra a regra do dígito verificador). A ampliação de `TStat` para 3 ou 4 dígitos importa porque o CT-e da NT 2026.004 já usa códigos de quatro dígitos (1051 a 1071): `Cad_Dfe_Codigo_Retorno.Codigo` precisa caber quatro posições.

## 6. CT-e: eventos, regras de negócio e a NT 2026.004 de IBS e CBS

### 6.1 Os quatro leiautes do CT-e

O pacote 4.00 traz quatro raízes: `CTe` (modelo 57, 401 linhas), `CTeSimp` (CT-e Simplificado, também modelo 57 e `tpCTe` 5 e 6, 271), `CTeOS` (modelo 67, 233) e `GTVe` (modelo 64, 151), mais os sete leiautes de modal e 14 eventos. O cabeçalho, o tomador, o ICMS, o IBS/CBS, a cobrança e as referências são quase iguais nas quatro raízes e saem na mesma classificação; o que muda é o miolo de cada serviço (carga e documentos transportados no 57, pessoas e valores no 67 e 64). O CT-e OS, a GTV-e e os modais não rodoviários ficam na onda 2 (D-N68).

| Grupo | Área | Linhas | Cob. | Prop. | Der. | XML | Campo | Ent. | Destinos principais |
|---|---|---|---|---|---|---|---|---|---|
| CT-e 57 | Identificação | 31 | 7 | 5 | 13 | 0 | 6 | 0 | `Mov_Documento_Fiscal`, `Mov_Cte`, `Cad_Municipio` |
|  | Tomador | 20 | 18 | 0 | 0 | 0 | 2 | 0 | `Cad_Participante_Endereco`, `Mov_Cte`, `Cad_Participante_Inscricao` |
|  | Compra governamental e pagamento antecipado | 6 | 0 | 5 | 0 | 0 | 1 | 0 | `Mov_Nota_Fiscal_Saida_Compra_Governamental`, `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Cte` |
|  | Complemento | 26 | 0 | 1 | 0 | 0 | 0 | 25 | `Mov_Cte_Complemento`, `Mov_Dfe_Observacao`, `Mov_Cte_Passagem` |
|  | Emitente | 17 | 17 | 0 | 0 | 0 | 0 | 0 | `Cad_Filial`, `Cad_Participante_Endereco`, `Cad_Participante_Inscricao` |
|  | Remetente, expedidor, recebedor, destinatário e tomador | 66 | 66 | 0 | 0 | 0 | 0 | 0 | `Cad_Participante_Endereco`, `Cad_Participante`, `Cad_Participante_Inscricao` |
|  | Valores da prestação | 5 | 1 | 4 | 0 | 0 | 0 | 0 | `Mov_Cte_Componente_Valor`, `Mov_Nota_Fiscal_Saida`, `Mov_Nota_Fiscal_Saida_Item` |
|  | ICMS | 48 | 38 | 4 | 2 | 0 | 4 | 0 | `Mov_Apuracao_Tributo_Item`, `Cad_Cst`, `Mov_Apuracao_Tributo_Item_Complemento` |
|  | IBS e CBS | 47 | 10 | 37 | 0 | 0 | 0 | 0 | `Mov_Apuracao_Tributo_Item_Complemento`, `Mov_Apuracao_Tributo_Item`, `Mov_Nota_Fiscal_Saida_Item` |
|  | Totais | 1 | 0 | 0 | 1 | 0 | 0 | 0 | sem destino (fica no XML) |
|  | Vínculo com o pagamento | 5 | 0 | 5 | 0 | 0 | 0 | 0 | `Mov_Dfe_Vinculo_Pagamento` |
|  | Carga | 7 | 0 | 5 | 0 | 0 | 2 | 0 | `Mov_Cte`, `Mov_Cte_Carga_Quantidade` |
|  | Documentos transportados | 26 | 0 | 2 | 0 | 0 | 24 | 0 | `Mov_Cte_Documento_Transportado` |
|  | Unidades e lacres | 36 | 0 | 0 | 0 | 0 | 0 | 36 | `Mov_Dfe_Unidade_Transporte`, `Mov_Dfe_Lacre` |
|  | Documentos anteriores | 11 | 0 | 0 | 0 | 0 | 0 | 11 | `Mov_Cte_Documento_Anterior` |
|  | Modal | 2 | 0 | 0 | 2 | 0 | 0 | 0 | `Mov_Cte`, `Cad_Dfe_Leiaute` |
|  | Veículos novos (onda 2) | 6 | 0 | 0 | 0 | 6 | 0 | 0 | `Mov_Cte_Veiculo_Novo` |
|  | Cobrança | 7 | 7 | 0 | 0 | 0 | 0 | 0 | `Mov_Titulo` |
|  | Referências | 5 | 0 | 3 | 0 | 0 | 2 | 0 | `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Cte`, `Mov_Cte_Complemento` |
|  | Demais grupos | 29 | 6 | 2 | 3 | 18 | 0 | 0 | `Mov_Documento_Fiscal`, `Cad_Dfe_Emitente_Configuracao`, `Mov_Nota_Fiscal_Saida_Autorizado_Xml` |
| CT-e OS 67 | Identificação | 28 | 7 | 5 | 13 | 0 | 3 | 0 | `Mov_Documento_Fiscal`, `Mov_Cte`, `Cad_Municipio` |
|  | Tomador | 1 | 1 | 0 | 0 | 0 | 0 | 0 | `Cad_Participante_Inscricao` |
|  | CT-e OS (onda 2) | 17 | 0 | 0 | 0 | 17 | 0 | 0 | `Mov_Cte_Os`, `Mov_Cte_Os_Documento_Referenciado`, `Mov_Cte_Os_Gtve` |
|  | Compra governamental e pagamento antecipado | 6 | 0 | 5 | 0 | 0 | 1 | 0 | `Mov_Nota_Fiscal_Saida_Compra_Governamental`, `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Cte` |
|  | Complemento | 8 | 0 | 1 | 0 | 0 | 0 | 7 | `Mov_Dfe_Observacao`, `Mov_Cte_Complemento`, `Mov_Nota_Fiscal_Saida` |
|  | Emitente | 16 | 16 | 0 | 0 | 0 | 0 | 0 | `Cad_Filial`, `Cad_Participante_Endereco`, `Cad_Participante_Inscricao` |
|  | Remetente, expedidor, recebedor, destinatário e tomador | 17 | 17 | 0 | 0 | 0 | 0 | 0 | `Cad_Participante_Endereco`, `Cad_Participante`, `Cad_Participante_Inscricao` |
|  | Valores da prestação | 5 | 1 | 4 | 0 | 0 | 0 | 0 | `Mov_Cte_Componente_Valor`, `Mov_Nota_Fiscal_Saida`, `Mov_Nota_Fiscal_Saida_Item` |
|  | ICMS | 41 | 32 | 3 | 2 | 0 | 4 | 0 | `Mov_Apuracao_Tributo_Item`, `Cad_Cst`, `Mov_Apuracao_Tributo_Item_Complemento` |
|  | Tributos federais (CT-e OS, onda 2) | 5 | 5 | 0 | 0 | 0 | 0 | 0 | `Mov_Apuracao_Tributo_Item`, `Mov_Titulo_Retencao` |
|  | IBS e CBS | 47 | 10 | 37 | 0 | 0 | 0 | 0 | `Mov_Apuracao_Tributo_Item_Complemento`, `Mov_Apuracao_Tributo_Item`, `Mov_Nota_Fiscal_Saida_Item` |
|  | Totais | 1 | 0 | 0 | 1 | 0 | 0 | 0 | sem destino (fica no XML) |
|  | Vínculo com o pagamento | 5 | 0 | 5 | 0 | 0 | 0 | 0 | `Mov_Dfe_Vinculo_Pagamento` |
|  | Modal | 2 | 0 | 0 | 2 | 0 | 0 | 0 | `Mov_Cte`, `Cad_Dfe_Leiaute` |
|  | Referências | 2 | 0 | 2 | 0 | 0 | 0 | 0 | `Mov_Nota_Fiscal_Saida_Referenciada` |
|  | Cobrança | 7 | 7 | 0 | 0 | 0 | 0 | 0 | `Mov_Titulo` |
|  | Demais grupos | 25 | 6 | 2 | 4 | 13 | 0 | 0 | `Mov_Documento_Fiscal`, `Cad_Dfe_Emitente_Configuracao`, `Mov_Nota_Fiscal_Saida_Autorizado_Xml` |
| CT-e Simplificado | Identificação | 26 | 7 | 3 | 11 | 0 | 5 | 0 | `Mov_Documento_Fiscal`, `Mov_Nota_Fiscal_Saida`, `Mov_Cte` |
|  | Compra governamental e pagamento antecipado | 6 | 0 | 5 | 0 | 0 | 1 | 0 | `Mov_Nota_Fiscal_Saida_Compra_Governamental`, `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Cte` |
|  | Complemento | 11 | 0 | 1 | 0 | 0 | 0 | 10 | `Mov_Cte_Complemento`, `Mov_Dfe_Observacao`, `Mov_Cte_Passagem` |
|  | Emitente | 17 | 17 | 0 | 0 | 0 | 0 | 0 | `Cad_Filial`, `Cad_Participante_Endereco`, `Cad_Participante_Inscricao` |
|  | Tomador | 2 | 1 | 0 | 0 | 0 | 1 | 0 | `Mov_Cte`, `Cad_Participante_Inscricao` |
|  | Remetente, expedidor, recebedor, destinatário e tomador | 17 | 17 | 0 | 0 | 0 | 0 | 0 | `Cad_Participante_Endereco`, `Cad_Participante`, `Cad_Participante_Inscricao` |
|  | Carga | 7 | 0 | 5 | 0 | 0 | 2 | 0 | `Mov_Cte`, `Mov_Cte_Carga_Quantidade` |
|  | CT-e Simplificado (onda 2) | 13 | 2 | 4 | 0 | 7 | 0 | 0 | `Mov_Cte_Item`, `Mov_Nota_Fiscal_Saida_Item`, `Mov_Cte_Item_Documento_Anterior` |
|  | IBS e CBS | 47 | 10 | 37 | 0 | 0 | 0 | 0 | `Mov_Apuracao_Tributo_Item_Complemento`, `Mov_Apuracao_Tributo_Item`, `Mov_Nota_Fiscal_Saida_Item` |
|  | Documentos transportados | 3 | 0 | 1 | 0 | 0 | 2 | 0 | `Mov_Cte_Documento_Transportado` |
|  | Unidades e lacres | 12 | 0 | 0 | 0 | 0 | 0 | 12 | `Mov_Dfe_Unidade_Transporte`, `Mov_Dfe_Lacre` |
|  | Modal | 2 | 0 | 0 | 2 | 0 | 0 | 0 | `Mov_Cte`, `Cad_Dfe_Leiaute` |
|  | Cobrança | 7 | 7 | 0 | 0 | 0 | 0 | 0 | `Mov_Titulo` |
|  | Referências | 2 | 0 | 1 | 0 | 0 | 1 | 0 | `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Cte` |
|  | ICMS | 48 | 38 | 4 | 2 | 0 | 4 | 0 | `Mov_Apuracao_Tributo_Item`, `Cad_Cst`, `Mov_Apuracao_Tributo_Item_Complemento` |
|  | Vínculo com o pagamento | 5 | 0 | 5 | 0 | 0 | 0 | 0 | `Mov_Dfe_Vinculo_Pagamento` |
|  | Totais | 17 | 0 | 0 | 17 | 0 | 0 | 0 | sem destino (fica no XML) |
|  | Demais grupos | 29 | 6 | 2 | 3 | 18 | 0 | 0 | `Mov_Documento_Fiscal`, `Cad_Dfe_Emitente_Configuracao`, `Mov_Nota_Fiscal_Saida_Autorizado_Xml` |
| GTV-e 64 | Identificação | 21 | 7 | 3 | 9 | 0 | 2 | 0 | `Mov_Documento_Fiscal`, `Mov_Nota_Fiscal_Saida`, `Mov_Cte` |
|  | Tomador | 1 | 1 | 0 | 0 | 0 | 0 | 0 | `Cad_Participante_Inscricao` |
|  | GTV-e (onda 2) | 47 | 0 | 0 | 0 | 47 | 0 | 0 | `Mov_Gtve`, `Mov_Gtve_Especie` |
|  | Complemento | 8 | 0 | 1 | 0 | 0 | 0 | 7 | `Mov_Dfe_Observacao`, `Mov_Cte_Complemento`, `Mov_Nota_Fiscal_Saida` |
|  | Emitente | 15 | 15 | 0 | 0 | 0 | 0 | 0 | `Cad_Filial`, `Cad_Participante_Endereco`, `Cad_Participante_Inscricao` |
|  | Remetente, expedidor, recebedor, destinatário e tomador | 34 | 34 | 0 | 0 | 0 | 0 | 0 | `Cad_Participante_Endereco`, `Cad_Participante`, `Cad_Participante_Inscricao` |
|  | Demais grupos | 25 | 6 | 2 | 4 | 13 | 0 | 0 | `Mov_Documento_Fiscal`, `Cad_Dfe_Emitente_Configuracao`, `Mov_Nota_Fiscal_Saida_Autorizado_Xml` |
| CT-e: modais | Modal rodoviário | 9 | 0 | 1 | 0 | 0 | 0 | 8 | `Mov_Cte_Ordem_Coleta`, `Mov_Cte` |
|  | Outros modais (onda 2) | 74 | 0 | 0 | 0 | 74 | 0 | 0 | `Mov_Cte_Modal_Aereo` |
| CT-e: eventos | Evento: envelope | 16 | 0 | 5 | 6 | 5 | 0 | 0 | `Mov_Dfe_Evento`, `Mov_Documento_Fiscal`, `Cad_Classe_Sistema` |
|  | Demais grupos | 14 | 0 | 0 | 1 | 13 | 0 | 0 | `Mov_Documento_Fiscal` |
|  | Evento: descrição | 14 | 0 | 0 | 14 | 0 | 0 | 0 | `Cad_Dfe_Evento_Tipo` |
|  | Evento 211110: apropriação de crédito presumido | 7 | 0 | 0 | 0 | 0 | 7 | 0 | `Mov_Credito_Fiscal`, `Mov_Dfe_Evento_Item`, `Cad_Credito_Presumido_Ibs_Cbs` |
|  | Evento 110110: carta de correção | 5 | 0 | 0 | 1 | 0 | 4 | 0 | `Mov_Dfe_Evento_Item`, `Cad_Dfe_Evento_Tipo` |
|  | Evento: protocolo | 7 | 0 | 0 | 7 | 0 | 0 | 0 | `Mov_Documento_Fiscal` |
|  | Eventos 110180 e 110181: comprovante de entrega | 8 | 0 | 0 | 0 | 0 | 1 | 7 | `Mov_Cte_Entrega`, `Mov_Dfe_Evento_Item` |
|  | Eventos de cancelamento de evento | 4 | 0 | 0 | 0 | 0 | 4 | 0 | `Mov_Dfe_Evento` |
|  | Evento 110111: cancelamento | 1 | 0 | 1 | 0 | 0 | 0 | 0 | `Mov_Dfe_Evento` |
|  | Evento 110113: EPEC (eliminado) | 15 | 0 | 0 | 0 | 15 | 0 | 0 | sem destino (fica no XML) |
|  | Evento 110170: informações da GTV (onda 2) | 22 | 0 | 0 | 0 | 22 | 0 | 0 | `Mov_Gtve` |
|  | Eventos 110190 e 110191: insucesso de entrega | 9 | 0 | 0 | 0 | 0 | 1 | 8 | `Mov_Cte_Entrega`, `Mov_Dfe_Evento_Item` |
|  | Evento 610110: prestação em desacordo | 2 | 0 | 1 | 1 | 0 | 0 | 0 | `Cad_Dfe_Evento_Tipo`, `Mov_Dfe_Evento` |
|  | Evento 110160: registro multimodal (onda 2) | 2 | 0 | 0 | 0 | 2 | 0 | 0 | sem destino (fica no XML) |
|  | Eventos 110300 e 110301: vínculo de pagamento | 5 | 0 | 5 | 0 | 0 | 0 | 0 | `Mov_Dfe_Vinculo_Pagamento` |

### 6.2 Eventos do CT-e

Os 14 eventos do schema 4.00 foram conferidos contra a tabela 3.7.1 e o capítulo 6 do MOC. O MOC de 2022 não lista 110190, 110191, 110300, 110301 e 211110; os códigos vêm do cabeçalho de cada schema. Entre os eventos do Fisco que o ERP só recebe, os de **marcação** (310610 e 310611) são gerados na autorização do MDF-e e travam o cancelamento do CT-e enquanto houver MDF-e autorizado (rej. 528): o ERP precisa conhecer o vínculo antes de oferecer o cancelamento.

| Modelo | Código | Evento | Quem registra | Situação | Proposta |
|---|---|---|---|---|---|
| CT-e | 110110 | Carta de correção | Emitente | Campo novo | Mov_Dfe_Evento_Item (Grupo_Alterado, Campo_Alterado, Valor_Alterado e Numero_Item_Alterado); condição de uso fixa no catálogo do evento |
| CT-e | 110111 | Cancelamento | Emitente | Proposta dos docs 33/34 | Mov_Dfe_Evento. Prazos em `CTE-CANCELAMENTO-PRAZO` e `GTVE-CANCELAMENTO-PRAZO`. As vedações exigem consultar Mov_Mdfe_Documento e os eventos do próprio CT-e antes de enviar |
| CT-e | 110113 | EPEC (emissão prévia em contingência) | Emitente | Só no XML | Não entra no dicionário |
| CT-e | 110160 | Registros do multimodal | Emitente | Só no XML | Fica no XML até haver cliente (D-N68) |
| CT-e OS | 110170 | Informações da GTV | Emitente | Só no XML | Fica no XML até haver cliente (D-N68) |
| CT-e | 110180 | Comprovante de entrega | Emitente | Entidade nova | Mov_Cte_Entrega (Tipo_Entrega comprovante) e Mov_Dfe_Evento_Item.Chave_Documento |
| CT-e | 110181 | Cancelamento do comprovante de entrega | Emitente | Campo novo | Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado (autorreferência, campo novo) |
| CT-e | 110190 | Insucesso na entrega | Emitente | Entidade nova | Mov_Cte_Entrega (Tipo_Entrega insucesso, motivo em domínio novo) |
| CT-e | 110191 | Cancelamento do insucesso de entrega | Emitente | Campo novo | Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado |
| CT-e | 110300 | Vinculação do pagamento ao DF-e | Emitente | Proposta dos docs 33/34 | Mov_Dfe_Vinculo_Pagamento |
| CT-e | 110301 | Cancelamento da vinculação do pagamento | Emitente | Campo novo | Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado |
| CT-e | 610110 | Prestação do serviço em desacordo | Tomador (autor 6) | Proposta dos docs 33/34 | Mov_Dfe_Evento (Justificativa, Papel_Autor tomador). Prazo em `CTE-DESACORDO-PRAZO` |
| CT-e | 610111 | Cancelamento da prestação em desacordo | Tomador | Campo novo | Mov_Dfe_Evento.ID_Dfe_Evento_Cancelado |
| CT-e | 211110 | Apropriação de crédito presumido | Tomador do serviço prestado por TAC (NFF ou PAA) ou por MEI | Campo novo | Cad_Credito_Presumido_Ibs_Cbs; Mov_Dfe_Evento.Texto_Declaracao; crédito em Mov_Credito_Fiscal e Mov_Dfe_Evento_Item (D-N71) |
| CT-e | 310610 e 310611 | MDF-e autorizado e MDF-e cancelado (marcação no CT-e) | Fisco (Ambiente Nacional do CT-e) | Só no XML | Recebido na consulta; atualiza o vínculo CT-e e MDF-e que o ERP já tem em Mov_Mdfe_Documento |
| CT-e | 310620 e 510620 | Registro de passagem e registro de passagem automático | Fisco | Só no XML | Recebido; sem tela |
| CT-e | 240130, 240131, 240140 | Fisco do emitente: CT-e complementar autorizado e cancelado; CT-e de substituição | Fisco do emitente | Só no XML | Recebidos; reforçam a referência já guardada em Mov_Nota_Fiscal_Saida_Referenciada |
| CT-e | 240160 | Liberação de EPEC | Fisco do emitente | Só no XML | Não entra |
| CT-e | 240170 | Liberação do prazo de cancelamento | Fisco do emitente | Só no XML | Recebido; libera o cancelamento fora do prazo |
| CT-e | 240180 e 240181 | CT-e OS autorizado e cancelado | Fisco do emitente | Só no XML | Recebido; sem tela |
| CT-e | 440130, 440140, 440150, 440160 | Autorizado redespacho, redespacho intermediário, subcontratação e serviço vinculado a multimodal | Fisco da chave relacionada | Só no XML | Recebidos quando outro transportador cita a chave do CT-e da Mlegate; ficam em Mov_Dfe_Evento |
| NF-e | 610190 e 610191 | Insucesso na entrega e cancelamento (registrados sobre a NF-e) | Ambiente Nacional | Só no XML | Continuam adiados (Q-13) |
| NF-e | 510630 | Registro de passagem automático originado no MDF-e | Ambiente Nacional | Só no XML | Continua adiado (Q-13) |

### 6.3 Regras de negócio e prazos do CT-e

| Código da regra | Modelo | Regra | Valor | Rejeição ou fonte |
|---|---|---|---|---|
| CTE-CANCELAMENTO-PRAZO | 57 e 67 | Prazo para cancelar o CT-e | 168 | Evento 110111, rej. 220 |
| GTVE-CANCELAMENTO-PRAZO | 64 | Prazo para cancelar a GTV-e | 45 | Evento 110111, rej. 876 |
| CTE-DESACORDO-PRAZO | 57 | Prazo para o tomador registrar prestação em desacordo (610110) | 45 | Rej. 787 |
| CTE-EMISSAO-ATRASO | 57, 67 e 64 | Atraso máximo da emissão em relação à recepção (G103 e H077) | 168 | G103, H077, rej. 228 |
| CTE-CONSULTA-JANELA | 57 | Janela da consulta de situação | 180 | MOC do CT-e |
| CTE-EVENTO-SEQUENCIA-MAXIMA | 57 e 67 | Número sequencial máximo do evento, por tipo | 1 ou 1 a 20, conforme o evento | O01 de cada evento, rej. 636 |
| CTE-CFOP-ACEITOS | 57 | Lista de CFOP que o CT-e aceita (capítulo 12 do MOC) | 5.351 a 5.360; 5.601 a 5.606; 5.932; 5.949; 6.351 a 6.360; 6.603; 6.932; 6.949; 7.358; 7.949 | MOC do CT-e, cap. 12 |
| CTE-CREDITO-PRESUMIDO-SEQUENCIA | 57 | Número sequencial máximo do evento 211110 | 1 | Regra 01 do evento, rej. 636 |
| CTE-TOLERANCIA-CREDITO-PRESUMIDO | 57 | Tolerância no cálculo do crédito presumido (base vezes percentual) | 0,01 | Regras 10 e 13, rej. 1066 e 1069 |
| CTE-IBS-UF-ALIQUOTA | 57, 67 e 64 | Alíquota do IBS da UF | 0,1% em 2026; 0,05% em 2027 e 2028; depois a de referência ou a específica da UF | Regra 316 (art. 343 e 344 da LC 214/25) |
| CTE-IBS-MUN-ALIQUOTA | 57, 67 e 64 | Alíquota do IBS do Município | 0% em 2026; 0,05% em 2027 e 2028; depois a de referência ou a específica do Município | Regra 321 (art. 343 e 344 da LC 214/25) |
| CTE-CBS-ALIQUOTA | 57, 67 e 64 | Alíquota da CBS | 0,90% em 2026; 2027 a publicar | Regra 326 (art. 346 da LC 214/25) |
| CTE-CBS-ZERO-ZFM | 57, 67 e 64 | Municípios da Zona Franca de Manaus em que a CBS pode ser zero | 1302603 Manaus; 1303569 Rio Preto da Eva; 1301902 Itacoatiara | Regra 326, exceção 2 |
| CTE-CBS-ZERO-ALC | 57, 67 e 64 | Pares de municípios das cinco Áreas de Livre Comércio em que a CBS pode ser zero | 1: Tabatinga. 2: Guajará-Mirim. 3: Boa Vista e Bonfim. 4: Macapá e Santana. 5: Brasileia, Epitaciolândia e Cruzeiro do Sul | Regra 326, exceção 2 |
| CTE-VTOTDFE-FORMULA | 57, 67 e 64 | Fórmula do total do documento (vTotDFe) | 2026: vTPrest. A partir de 2027: vTPrest + vIBS + vCBS | Regra 365 |
| CTE-TOTAL-LIQUIDO | 57, 67 e 64 | Total líquido da prestação confere com a soma dos itens | igualdade | Regra 1054 |
| CTE-ICMS-PREVISTO-VIGENCIA | 57 | Datas do grupo ICMS previsto no pagamento antecipado | hom. 01/02/2027; prod. 01/03/2027 (nota da seção) ou hom. 13/10/2026; prod. 16/11/2026 (cronograma) | Regras 1051 a 1053 |
| CTE-NT2026004-GERAL | 57, 67 e 64 | Primeiro bloco da NT 2026.004 | hom. 13/10/2026; prod. 16/11/2026 | Cronograma da NT, linha 1 |
| CTE-NT2026004-SIMPLIFICADO | 57 (CT-e Simplificado) | Estrutura nova do CT-e Simplificado | hom. 16/11/2026; prod. 14/12/2026 | Cronograma da NT, linha 2 |

O cancelamento do CT-e é vedado quando o CT-e é de substituição (rej. 574), tem CT-e de substituição ou complementar associado (576 e 660), carta de correção (523), MDF-e autorizado (528) ou comprovante de entrega autorizado (862). O ERP consulta essas relações em `Mov_Nota_Fiscal_Saida_Referenciada`, `Mov_Mdfe_Documento` e `Mov_Dfe_Evento` antes de enviar. O capítulo 13 do MOC lista os campos que a carta de correção não pode alterar, e o capítulo 12 a lista de CFOP aceitos; as duas listas vão para carga com vigência (Q-11).

**Nota de 11/10/2026 (D-N95).** As linhas CTE-IBS-UF-ALIQUOTA, CTE-IBS-MUN-ALIQUOTA e CTE-CBS-ALIQUOTA não guardam o valor: apontam para `Cad_Aliquota` e `Cad_Cronograma_Transicao_Tributaria`, que já existem no dicionário. As demais linhas da tabela ficam como estão.

### 6.4 NT 2026.004: cronograma

Em 06/10/2026, a NT tem duas linhas de implantação. A primeira (valores líquidos, exceção de alíquotas em homologação, ajuste do valor total, previsão de ICMS, eliminação da EPEC e da FS-DA, emissão offline e evento 211110) entra em homologação em **13/10/2026** e em produção em **16/11/2026**. A segunda, a nova estrutura do CT-e Simplificado, em **16/11/2026** em homologação e **14/12/2026** em produção. Cada versão do leiaute entra em `Cad_Dfe_Leiaute` com a data de implantação como vigência, e as datas ficam também em `Cad_Dfe_Parametro_Regra` (`CTE-NT2026004-GERAL` e `CTE-NT2026004-SIMPLIFICADO`).

**Conflito de datas (Q-5).** A nota da seção sobre o ICMS previsto diz "homologação em 01/02/2027 e produção em 01/03/2027", mas o cronograma da página 3 põe a previsão de ICMS na primeira linha (13/10/2026 e 16/11/2026). Não sei qual vale; a carga usa a data da seção, marcada "a confirmar", e as regras 1051 a 1053 ficam atrás da vigência.

### 6.5 Campos novos e regras de validação

| Item | Regra ou cStat | O que diz | Destino no dicionário |
|---|---|---|---|
| Valor líquido da prestação | vTPrestLiq em vPrest (CT-e e CT-e OS), 0-1, 13v2 | Valor líquido total da prestação SEM tributos | Mov_Nota_Fiscal_Saida_Item.Valor_Total_Liquido (P-14 do documento 34) |
| Valor líquido no CT-e Simplificado | vPrestLiq em det e vTPrestLiq em total, 0-1, 13v2 | Valor líquido da prestação sem tributos, por item e no total | Item: Valor_Total_Liquido; total: derivado |
| Total líquido | cStat 1054 | Total líquido da prestação sem tributos difere do somatório dos itens (vPrestLiq) | Validação local antes de enviar (`CTE-TOTAL-LIQUIDO`) |
| ICMS previsto no pagamento antecipado | gICMSPrevistoPagtoAntecip/vICMSPrevisto em imp/ICMS, 0-1, 13v2 | Valor do ICMS a incidir no momento do fornecimento futuro; informar 0 quando não houver ICMS devido | Mov_Apuracao_Tributo_Item_Complemento (14º tipo do P-4) |

| Item | Regra ou cStat | O que diz | Destino no dicionário |
|---|---|---|---|
| Grupo indevido | cStat 1051 | Grupo do ICMS previsto informado indevidamente: DF-e que não é de compra governamental nem de pagamento antecipado | Validação local |
| Grupo indevido | cStat 1052 | Mesma mensagem: `tpPagAnt` diferente de 1 e `tpOperGov` diferente de 4, com o grupo informado | Validação local |
| Grupo obrigatório | cStat 1053 | Grupo DEVE ser informado quando `tpPagAnt` for 1 ou `tpOperGov` for 4 e o grupo não vier | Validação local |
| Alíquota do IBS da UF | cStat 316 | 0,1% em 2026 (art. 343 da LC 214/25); 0,05% em 2027 e 2028 (art. 344); depois a de referência ou a específica da UF. Zero se o cClassTrib tem indicador de tributação regular. Em 2026, a homologação aceita as alíquotas de 2026 e de 2027 | `CTE-IBS-UF-ALIQUOTA` |
| Alíquota do IBS do Município | cStat 321 | 0% em 2026; 0,05% em 2027 e 2028; depois a de referência ou a específica do Município. Mesmas exceções | `CTE-IBS-MUN-ALIQUOTA` |
| Alíquota da CBS | cStat 326 | 0,90% em 2026 (art. 346 da LC 214/25). Exceção 1: tributação regular, zero. Exceção 2: zero na Zona Franca de Manaus (1302603, 1303569, 1301902) e nas cinco ALC. Até a publicação de 2027, usa-se a de 2026 também em homologação | `CTE-CBS-ALIQUOTA`, `CTE-CBS-ZERO-ZFM` e `CTE-CBS-ZERO-ALC` |
| Doação: emitente igual ao tomador | cStat 1055 | Com indDoacao 1, o CNPJ-Base ou CPF do emitente deve ser diferente do tomador | Validação local; campo Indicador_Doacao (P-3) |
| Doação vedada pelo cClassTrib | cStat 1056 | O cClassTrib com indicador que veda doação não admite indDoacao | Indicador no catálogo `Cad_Cclasstrib` (D-N62 do documento 41) |
| Doação exigida pelo cClassTrib | cStat 1057 | O cClassTrib com indicador que exige doação obriga indDoacao | Idem |
| Total do documento | cStat 365 | vTotDFe = vTPrest + vIBS + vCBS. Exceção: em 2026 não somar IBS e CBS; vTotDFe repete vTPrest | `CTE-VTOTDFE-FORMULA`; vTotDFe fica derivado |

**Conflito do total (Q-6).** A introdução da NT diz que o IBS e a CBS já compõem `vTPrest` e "não deverão ser adicionados novamente" ao `vTotDFe`; a regra 365 diz o contrário a partir de 2027 (`vTotDFe = vTPrest + vIBS + vCBS`), e em 2026 `vTotDFe` repete `vTPrest`. Como o ERP deriva o total dos itens, guardo a fórmula por ano como parâmetro (`CTE-VTOTDFE-FORMULA`) e não grava o total; em 2026 a dúvida não tem efeito.

### 6.6 Alíquotas de transição e exceções (regras 316, 321 e 326)

As regras 316, 321 e 326 fixam as alíquotas por ano de emissão (IBS da UF 0,1% em 2026 e 0,05% em 2027 e 2028; IBS do Município 0% em 2026 e 0,05% em 2027 e 2028; CBS 0,90% em 2026) e abrem exceções: tributação regular zera a alíquota; em 2026 a homologação aceita também as de 2027; e a CBS pode ser zero na Zona Franca de Manaus (1302603, 1303569 e 1301902) e nas cinco Áreas de Livre Comércio quando emitente e fato gerador estão em municípios pares da mesma área. Tudo isso é parâmetro com vigência (seis linhas em `Cad_Dfe_Parametro_Regra`); a alíquota de 2027 da CBS e as de IBS de 2029 em diante ainda não foram publicadas (Q-4).

### 6.7 cClassTrib, tributação regular, compra governamental e doação

O grupo de IBS e CBS do CT-e 57 tem 47 linhas: 10 já cobertas por `Mov_Apuracao_Tributo_Item` (CST, cClassTrib, base, alíquota, valor, diferimento e devolução) e as demais pelo `Mov_Apuracao_Tributo_Item_Complemento` do P-4 do documento 34, que já tem tipo para tributação regular (8 linhas em `gTribRegular`), compra governamental (6 em `gTribCompraGov`) e estorno de crédito. Nada disso pede entidade nova: é o mesmo desenho da NFCom e da NFS-e (D-N72). O cClassTrib permitido por documento vem de `Cad_Cclasstrib_Documento`, que precisa ter linhas para os modelos 57, 67 e 64; os indicadores que as regras 1056 e 1057 consultam (doação vedada ou exigida) são os do D-N62 do documento 41. O pagamento vinculado (evento 110300) é o P-13, `Mov_Dfe_Vinculo_Pagamento`. A tabela de cClassTrib do CT-e não foi enviada (Q-14).

### 6.8 Formas de emissão, EPEC e FS-DA

| Item | Regra ou cStat | O que diz | Destino no dicionário |
|---|---|---|---|
| Formas de emissão | tpEmis | Deixa de aceitar 4 (EPEC) e 5 (FS-DA); aceita 2 (contingência offline) de imediato; 1, 3, 7 e 8 permanecem | Mov_Documento_Fiscal.Tipo_Emissao e `Mov_Dfe_Contingencia` |
| Contingência: data e justificativa | cStat 586 e 587 (G008, G009, H004, H005) | dhCont e xJust só para contingência offline; texto da regra ainda cita FS-DA | Mov_Dfe_Contingencia (Data_Hora_Inicio e Justificativa) |
| FS-DA | cStat 928 (G008a e H004a) | Rejeita tpEmis 5; exceção para a SEFAZ de Minas Gerais | Sem dado |
| Atraso da emissão | cStat 228 (G103 e H077) | Atraso superior a 168 horas é rejeitado, salvo emitido em offline (cStat 150: autorizado fora de prazo). A redação antiga fica só na SEFAZ MG | `CTE-EMISSAO-ATRASO` |
| QR Code de contingência | cStat 853 e 855 (G215, G217, H131 e H133) | Redação antiga mantida somente na SEFAZ MG | Sem dado |
| Regras do EPEC | G184 a G192 (cStat 720, 640 a 645, 697 e 756) | Excluídas da autorização do CT-e 57 | Sem dado |

| Item | Regra ou cStat | O que diz | Destino no dicionário |
|---|---|---|---|
| EPEC e liberação | cStat 629 | EPEC (110113) e Liberação de EPEC (240160) passam a ser rejeitados com "tpEvento inválido" | Sem dado |
| SVC | cStat 530 (N09) | Na SVC só se aceitam EPEC, liberação e cancelamento; a regra ainda cita o EPEC | Sem dado |

O ERP não implementa EPEC nem FS-DA para o CT-e. A forma de emissão offline (`tpEmis` 2) passa a ser aceita de imediato e usa `Mov_Dfe_Contingencia`, com data e justificativa de entrada (regras 586 e 587). A SEFAZ de Minas Gerais mantém a redação antiga (Q-8).

### 6.9 CT-e Simplificado reestruturado

O IBS e a CBS saem do corpo do documento e vão para o item `det`, de modo que cada viagem tenha a sua tributação, e o ICMS continua centralizado. A regra G101a (rej. 370, município de fim igual em todos os itens) é revogada. O novo grupo `total/IBSCBSTot` soma os itens (rej. 348 a 359, 305 e 306). Para o dicionário, cada `det` vira um item da nota de saída e o total é derivado.

| Item | Regra ou cStat | O que diz | Destino no dicionário |
|---|---|---|---|
| IBS e CBS no item | det/nItem | Descentraliza imp/IBSCBS para o item `det`, mantendo o ICMS centralizado | Mov_Nota_Fiscal_Saida_Item (um item por det) e Mov_Apuracao_Tributo_Item |
| Revogação | cStat 370 (G101a) | Revoga: "o município de fim da prestação em todos os itens deve ser igual" | Mov_Cte_Complemento guarda o município de destino por item |
| Totais de IBS e CBS | cStat 348 e 349 | IBSCBSTot só deve ser informado se houver IBS/CBS nos itens, e deve se houver | Derivado dos itens |
| Totais do IBS UF | cStat 350, 351, 352 | Diferimento, devolução e valor do IBS UF conferem com a soma dos itens | Derivado |
| Totais do IBS Municipal | cStat 353, 354, 355 | Diferimento, devolução e valor do IBS Municipal conferem com a soma dos itens | Derivado |
| Total do IBS | cStat 356 | vIBS igual a vIBSUF mais vIBSMun | Derivado |
| Totais da CBS | cStat 357, 358, 359 | Diferimento, devolução e valor da CBS conferem com a soma dos itens | Derivado |
| Estorno de crédito | cStat 305 e 306 | Total de IBS e de CBS estornados confere com a soma dos itens | Derivado; item em Mov_Apuracao_Tributo_Item_Complemento |

### 6.10 Evento de apropriação do crédito presumido (211110)

O tomador de serviço de transportador autônomo (TAC) emitido pela Nota Fiscal Fácil ou pelo PAA, ou de MEI, registra o evento para apropriar o crédito presumido de IBS e de CBS. A autorização é exclusiva da SVRS e o sucesso devolve cStat 135. O ERP emite o evento quando a Mlegate é a tomadora (decisão D-N71); o crédito vira linha de `Mov_Credito_Fiscal` com origem no evento. O catálogo `Cad_Credito_Presumido_Ibs_Cbs` é novo e pode ser carregado com os 13 códigos da planilha cCredPres da IT 2025.002 v1.70, enviada junto do pacote da NFCom (F-5).

| Item | Regra ou cStat | O que diz | Destino no dicionário |
|---|---|---|---|
| Autor e modelo | Seção 8 | Gerado pelo tomador do serviço de TAC em CT-e com `tpEmis` 3 ou `procEmi` 4, ou de MEI (CRT 4); modelo 57; exige CT-e autorizado; autorização exclusiva na SVRS | Mov_Dfe_Evento (Papel_Autor tomador) |
| Sequência, cancelamento e substituição | cStat 636, 218 e 664 | Sequência máxima 1; CT-e cancelado; CT-e com substituição associada | Validação local |
| Quem pode | cStat 1060 | Só CT-e emitido por TAC (NFF ou PAA) ou MEI | Validação local sobre Tipo_Emissao, Processo_Emissao e regime do emitente |
| Código de crédito presumido | cStat 1061, 1062, 1063 | Código existente, que aceita apropriação por evento e que é permitido para CT-e | Cad_Credito_Presumido_Ibs_Cbs (indicadores e vigência) |
| Grupo do IBS | cStat 1064, 1065, 1066 | Grupo não permitido, exigido e valor igual à base vezes o percentual, com tolerância de 0,01 | Validação local (`CTE-TOLERANCIA-CREDITO-PRESUMIDO`) |
| Grupo da CBS | cStat 1067, 1068, 1069 | Mesmo para a CBS | Idem |
| Declaração de pagamento | cStat 1070 e 1071 | xDecPag exigida ou vedada conforme o indicador do código; dois literais (com e sem acento) | Mov_Dfe_Evento.Texto_Declaracao |
| Fim do processamento | cStat 135 | Evento homologado devolve 135 | Codigo_Retorno do evento |

A NT tem quatro inconsistências neste evento (Q-7): os grupos se chamam `gCredPresIBS` e `gCredPresCBS` nas regras e `gIBSCredPres` e `gCBSCredPres` no schema; `xDecPag` é 0-1 na NT e 1-1 no schema; a numeração das regras pula de 13 para 17; e a regra 1052 repete a mensagem da 1051. Vale o schema.

## 7. Como o CT-e e o MDF-e se ligam ao dicionário

| Fato | Onde fica no dicionário | Por quê |
|---|---|---|
| CT-e emitido | `Mov_Nota_Fiscal_Saida` (modelo 57 ou 67 em `ID_Modelo_Documento`, tomador em `ID_Participante_Cliente`, `Valor_Total` e `Valor_Frete`), um item de serviço em `Mov_Nota_Fiscal_Saida_Item` (no CT-e Simplificado, um por `det`), `Mov_Cte` com os dados próprios e `Mov_Documento_Fiscal` com chave, protocolo e XML (D-N1). Tributos em `Mov_Apuracao_Tributo_Item` com `Origem_Tipo` nota_fiscal_saida, e título a receber em `Mov_Titulo` | O CT-e é um documento fiscal de venda de serviço; reaproveita tributação, cobrança e escrituração da nota |
| CT-e recebido (frete comprado) | `Mov_Nota_Fiscal_Entrada` mais `Mov_Cte`, que alimenta o Bloco D da EFD. Crédito de IBS e CBS pelo mesmo caminho da nota de entrada | Já era a decisão registrada na Expedição (documento 33) |
| Partes do CT-e | `Cad_Participante` com `_Endereco`, `_Inscricao` (indicador de IE do tomador) e `_Email`; o tomador é um dos cinco papéis e `Mov_Cte.Papel_Tomador` diz qual | As 66 linhas de remetente, expedidor, recebedor, destinatário e tomador do CT-e 57 estão todas cobertas |
| MDF-e | `Mov_Mdfe` e filhas, com `Mov_Documento_Fiscal`; ligado a `Mov_Expedicao_Saida` e, quando há trecho, `Mov_Expedicao_Trecho`. Veículos em `Cad_Veiculo_Transporte`, que se liga a `Cad_Ativo_Imobilizado` quando o veículo é da empresa. Condutor, seguro, vale-pedágio, contratante, CIOT e pagamento em entidades próprias | Manifesto de carga: sem valor fiscal, sem escrituração, sem título |
| Eventos | `Mov_Dfe_Evento` e `Mov_Dfe_Evento_Item`; comprovante e insucesso de entrega em `Mov_Cte_Entrega`; vínculo de pagamento em `Mov_Dfe_Vinculo_Pagamento` | Um registro por evento, como no documento 33 |
| Contingência | `Mov_Dfe_Contingencia` (offline, 168 horas) e `Mov_Dfe_Tarefa` para o reenvio | Sem EPEC nem FS-DA no CT-e |
| CFOP do CT-e | `Cad_CFOP.Indicador_Cte` (campo novo) e o CFOP no item da nota (`ID_CFOP_Saida`) | A lista de CFOP aceitos é carga com vigência (Q-11) |

## 8. O que o dicionário cobre e o que é lacuna

| Situação | Significado |
|---|---|
| Coberto | O dado já tem campo no `model.json` (543 entidades) |
| Proposta dos docs 33/34 | O dado cabe em entidade ou campo que os documentos 33 e 34 propuseram e que ainda não existem |
| Derivado | A autoridade calcula ou devolve e o ERP não grava (descrição fixa do evento, versão do aplicativo, totais) |
| Só no XML | Fica no XML guardado; ou é assinatura, ou é de modelo e modal da onda 2, ou foi eliminado |
| Campo novo | Pede um campo novo numa entidade que existe ou foi proposta |
| Entidade nova | Pede uma entidade nova (as 16 da seção 9) |

| Situação | MDF-e | CT-e | Total |
|---|---|---|---|
| Coberto | 25 | 440 | 465 |
| Proposta dos docs 33/34 | 83 | 224 | 307 |
| Derivado | 34 | 121 | 155 |
| Só no XML | 74 | 270 | 344 |
| Campo novo | 67 | 84 | 151 |
| Entidade nova | 72 | 131 | 203 |
| Total | 355 | 1270 | 1625 |

As **354 lacunas** (139 no MDF-e e 215 no CT-e) se concentram em unidades de transporte e lacres, complemento do CT-e, pagamento do frete, documentos transportados e documentos anteriores. A tabela abaixo mostra quantas linhas de cada leiaute alimentam cada entidade nova.

| Entidade nova | Linhas dos dois leiautes |
|---|---|
| `Mov_Cte_Complemento` | 31 |
| `Mov_Cte_Passagem` | 2 |
| `Mov_Dfe_Observacao` | 16 |
| `Mov_Cte_Documento_Anterior` | 11 |
| `Mov_Cte_Ordem_Coleta` | 8 |
| `Mov_Cte_Entrega` | 15 |
| `Mov_Dfe_Unidade_Transporte` | 54 |
| `Mov_Dfe_Lacre` | 20 |
| `Mov_Dfe_Produto_Perigoso` | 18 |
| `Cad_Dfe_Parametro_Regra` | nenhuma (cadastro de regra) |
| `Cad_Credito_Presumido_Ibs_Cbs` | nenhuma (catálogo) |
| `Mov_Mdfe_Contratante` | 6 |
| `Mov_Mdfe_Ciot` | 3 |
| `Mov_Mdfe_Pagamento_Componente` | 9 |
| `Mov_Mdfe_Pagamento_Parcela` | 9 |
| `Mov_Mdfe_Seguro_Averbacao` | 1 |

Das 344 linhas "só no XML", o motivo é:

| Motivo | Linhas |
|---|---|
| Modelos e modais da onda 2 | 213 |
| Assinatura digital, responsável técnico, PAA e solicitação NFF (já tratados pela infraestrutura) | 116 |
| Eliminado pela NT 2026.004 (EPEC) | 15 |

## 9. Entidades e campos propostos

**16 entidades novas.** Nenhuma colide com as 543 do `model.json` nem com as dos documentos 33 a 41; os nomes foram conferidos por script. Todas são da onda 1; o que é da onda 2 não é proposta: os nomes que aparecem nas tabelas das seções 4 e 6 para esses leiautes (`Mov_Cte_Os`, `Mov_Cte_Os_Documento_Referenciado`, `Mov_Cte_Os_Gtve`, `Mov_Gtve`, `Mov_Gtve_Especie`, `Mov_Cte_Item`, `Mov_Cte_Item_Documento_Anterior`, `Mov_Cte_Veiculo_Novo`, `Mov_Cte_Modal_Aereo`, `Mov_Mdfe_Modal_Aereo`, `Mov_Mdfe_Modal_Aquaviario` e `Mov_Mdfe_Vagao`) são só rótulos de esboço, indicam onde o dado cairia, e ficam na coluna de destino da planilha até haver cliente (D-N68).

| Entidade | Vigência | Para que serve e por que é nova | Campos principais |
|---|---|---|---|
| `Mov_Cte_Complemento` | não | Dados opcionais do CT-e que não cabem no cabeçalho: CT-e globalizado, retirada da mercadoria, características adicionais, funcionário emissor, fluxo, entrega programada e origem e destino do cálculo do frete. Uma linha por CT-e. São 24 elementos raros e opcionais. Em `Mov_Cte` eles viram colunas quase sempre vazias; separados, o cabeçalho continua legível. | ID_Cte (→Mov_Cte, identidade); Indicador_Globalizado; Observacao_Globalizado; Indicador_Retira; Detalhe_Retira; Caracteristica_Adicional_Transporte; Caracteristica_Adicional_Servico; Funcionario_Emissor; Origem_Fluxo; Destino_Fluxo; Rota_Fluxo; Tipo_Periodo_Entrega {sem_data, na_data, ate_a_data, a_partir_da_data, no_periodo}; Tipo_Hora_Entrega {sem_hora, no_horario, ate_o_horario, a_partir_do_horario, no_intervalo}; Data_Programada_Entrega; Data_Inicio_Entrega; Data_Fim_Entrega; Hora_Programada_Entrega; Hora_Inicio_Entrega; Hora_Fim_Entrega; Origem_Calculo_Frete; Destino_Calculo_Frete |
| `Mov_Cte_Passagem` | não | Pontos de passagem previstos do fluxo da carga (`fluxo/pass`), na ordem informada. É repetição (0 a n); não cabe em `Mov_Cte_Complemento`, que tem uma linha por CT-e. | ID_Cte (→Mov_Cte); Sequencia; Descricao_Passagem |
| `Mov_Dfe_Observacao` | não | Observações em pares campo e texto do contribuinte e do fisco (`ObsCont` e `ObsFisco`, até 10 de cada). Serve ao CT-e e também à NF-e, que tem a mesma estrutura. O P-1 do documento 34 guarda um texto único (Informacoes_Complementares, Informacoes_Fisco), mas o CT-e envia pares nomeados e o Fisco pode devolvê-los separados; o par nomeado não cabe num texto sem perder a estrutura. | ID_Documento_Fiscal (→Mov_Documento_Fiscal); Tipo_Observacao {contribuinte, fisco}; Sequencia; Nome_Campo (até 20); Texto (até 160 para o contribuinte e 60 para o fisco) |
| `Mov_Cte_Documento_Anterior` | não | Documentos de transporte anteriores (redespacho e subcontratação): o emitente anterior e o documento, em papel ou CT-e eletrônico. `Mov_Cte_Documento_Transportado` guarda o que a carga leva; este guarda o documento do trecho anterior, que tem outro emitente e outros tipos (códigos 07 a 13 do schema). | ID_Cte (→Mov_Cte); ID_Participante_Emitente_Anterior (→Cad_Participante); Tipo_Documento_Anterior {cte_eletronico, atre, dta, conhecimento_aereo_internacional, carta_porte_internacional, conhecimento_avulso, tif, bl}; Chave_Cte_Anterior; Serie; Subserie; Numero_Documento; Data_Emissao; ID_Documento_Fiscal_Anterior (→Mov_Documento_Fiscal, opcional) |
| `Mov_Cte_Ordem_Coleta` | não | Ordens de coleta associadas ao CT-e rodoviário (`rodo/occ`). Repetição própria do CT-e rodoviário, sem par em nenhuma entidade existente. | ID_Cte (→Mov_Cte); Serie; Numero_Ordem_Coleta; Data_Emissao; ID_Participante_Emitente (→Cad_Participante); Codigo_Interno_Emitente; Telefone_Emitente |
| `Mov_Cte_Entrega` | não | Comprovante de entrega (110180) e insucesso de entrega (110190), com data, recebedor, geolocalização e hash da imagem. As NF-e entregues ficam em `Mov_Dfe_Evento_Item.Chave_Documento`. São dados do fato da entrega, que `Mov_Dfe_Evento` (genérico) não comporta; a imagem em si vai para `Cad_Documento`. | ID_Dfe_Evento (→Mov_Dfe_Evento, identidade); Tipo_Entrega {comprovante, insucesso}; Data_Hora_Entrega; Numero_Tentativa; Motivo_Insucesso {recebedor_nao_encontrado, recusa_do_recebedor, endereco_inexistente, outros}; Justificativa_Motivo (só para outros); Numero_Documento_Recebedor; Nome_Recebedor; Latitude; Longitude; Hash_Entrega; Data_Hora_Hash |
| `Mov_Dfe_Unidade_Transporte` | não | Unidades de transporte (veículo, balsa, vagão e outros) e unidades de carga (contêiner, ULD, pallet) de um documento do CT-e ou do MDF-e, com rateio. Dois níveis na mesma tabela. A estrutura se repete em três lugares do MDF-e (CT-e, NF-e e MDF-e transportados) e em quatro do CT-e (NF, NF-e e outros do CT-e 57, mais a NF-e do Simplificado); uma tabela só evita sete cópias. | ID_Unidade_Transporte; Origem_Tipo {cte_documento, mdfe_documento}; ID_Origem (→Mov_Cte_Documento_Transportado ou →Mov_Mdfe_Documento); ID_Unidade_Transporte_Pai (autorreferência; carga dentro do transporte); Nivel {transporte, carga}; Tipo_Unidade (domínio por nível); Identificacao; Quantidade_Rateada |
| `Mov_Dfe_Lacre` | não | Lacres de uma unidade, do veículo rodoviário ou do documento. Mesma razão: o lacre aparece em 20 caminhos do leiaute. | Origem_Tipo {unidade, documento, rodoviario}; ID_Origem; Numero_Lacre |
| `Mov_Dfe_Produto_Perigoso` | não | Produtos perigosos de um documento transportado pelo MDF-e (número ONU, nome apropriado, classe de risco, grupo de embalagem e quantidades). Repetição por documento, com obrigatoriedade legal de transporte de carga perigosa; o `Origem_Tipo` permite reaproveitar para o CT-e aéreo e aquaviário (onda 2). | Origem_Tipo {mdfe_documento}; ID_Origem (→Mov_Mdfe_Documento); Numero_Onu; Nome_Apropriado_Embarque; Classe_Risco; Grupo_Embalagem; Quantidade_Total_Produto; Quantidade_Tipo_Volume |
| `Cad_Dfe_Parametro_Regra` | sim, histórico | Catálogo das regras de negócio dos DF-e que dependem de prazo, limite, alíquota, data ou lista, cada uma com vigência. Cobre os 35 parâmetros das seções 4 e 6. `Cad_Dfe_Leiaute` tem uma linha por modelo e versão, e os documentos 34 e 41 já puseram nele seis campos de parâmetro. Uma alíquota que muda por ano ou um prazo que muda sem mudar o leiaute não cabe em campo de leiaute; uma tabela de regra com vigência atende sem alterar tabela quando a lei mudar. | ID_Modelo_Documento (→Cad_Classe_Sistema, domínio modelo_documento_fiscal); Codigo_Regra (identidade); Descricao; Valor_Numerico; Valor_Texto; Unidade; Ambiente {producao, homologacao, ambos}; Codigo_Retorno_Referencia (→Cad_Dfe_Codigo_Retorno); Fonte; Vigencia_Inicio; Vigencia_Fim; Motivo_Vigencia |
| `Cad_Credito_Presumido_Ibs_Cbs` | sim, histórico | Catálogo do código de crédito presumido (cCredPres) com os indicadores que as regras 1061 a 1071 consultam. O doc 41 (D-N62) põe só a marca de crédito presumido no `Cad_Cclasstrib`; o código e os indicadores por documento e por evento precisam de tabela própria. Os campos foram deduzidos das regras da NT, e a planilha cCredPres da IT 2025.002 v1.70 (documento 40) confirma e completa a lista: acrescenta o artigo da LC 214/2025, o indicador de dedução (`indDeduzCredPres`), o cClassTrib da nota referenciada, o percentual de redução de transição do IBS, a vigência separada de CBS e de IBS (vários códigos começam em 01/01/2027) e a fórmula de cálculo. Esses campos entram na revisão desta entidade. | Codigo (2, identidade); Descricao; Indicador_Uso_Cte; Indicador_Apropriacao_Por_Evento; Indicador_Credito_Ibs {nao_permite, permite, exige}; Indicador_Credito_Cbs {nao_permite, permite, exige}; Indicador_Declaracao_Pagamento {nao_permite, exige}; Percentual_Referencia_Ibs; Percentual_Referencia_Cbs; Vigencia_Inicio; Vigencia_Fim; Motivo_Vigencia |
| `Mov_Mdfe_Contratante` | não | Contratantes do serviço de transporte (`infContratante`, 0 a n) e o contrato a que se ligam. O `Mov_Mdfe_Pagamento_Frete` do doc 33 tem um contratante só; o leiaute admite vários, e o evento 110117 só aceita autor que conste entre eles (rej. 748). | ID_Mdfe (→Mov_Mdfe); ID_Participante_Contratante (→Cad_Participante; cobre CPF, CNPJ e identificador estrangeiro); Numero_Contrato; Valor_Contrato_Global |
| `Mov_Mdfe_Ciot` | não | CIOT do MDF-e (0 a n), com o responsável. Passou a opcional na NT 2025.001. O CIOT é do MDF-e, não do CT-e: o schema 4.00 do CT-e rodoviário não o tem. O doc 33 o colocou em `Mov_Cte`; o desenho corrige. | ID_Mdfe (→Mov_Mdfe); Numero_Ciot; ID_Participante_Responsavel (→Cad_Participante) |
| `Mov_Mdfe_Pagamento_Componente` | não | Componentes do valor do contrato de frete (vale-pedágio, impostos, despesas, frete e outros), no MDF-e e nos eventos 110116 e 110118. O doc 33 coloca "componentes" dentro de `Mov_Mdfe_Pagamento_Frete`, mas são 1 a n e a soma deve igualar o contrato (rej. 746). | ID_Mdfe_Pagamento_Frete (→Mov_Mdfe_Pagamento_Frete); Tipo_Componente {vale_pedagio, impostos, despesas, frete, outros}; Valor_Componente; Descricao_Componente |
| `Mov_Mdfe_Pagamento_Parcela` | não | Parcelas do pagamento a prazo do frete (número, vencimento e valor), ligadas ao título a pagar quando ele existir. A soma das parcelas deve igualar o contrato (rej. 738) e o vencimento precisa gerar título; a ligação opcional evita duplicar o contas a pagar. | ID_Mdfe_Pagamento_Frete (→Mov_Mdfe_Pagamento_Frete); Numero_Parcela; Data_Vencimento; Valor_Parcela; ID_Titulo (→Mov_Titulo, opcional) |
| `Mov_Mdfe_Seguro_Averbacao` | não | Números de averbação do seguro da carga (`nAver`, 0 a n). O doc 33 tem um Numero_Averbacao único em `Mov_Mdfe_Seguro`; o leiaute aceita vários por apólice. | ID_Mdfe_Seguro (→Mov_Mdfe_Seguro); Numero_Averbacao |

**Campos e valores novos em entidades existentes ou propostas** (22 linhas):

| Entidade | Situação | Mudança | Por que | Decisão |
|---|---|---|---|---|
| `Mov_Cte` | proposta do doc 33 (A.5) | Tipo_Cte sem "anulação": domínio {normal, complemento, substituicao, simplificado, substituicao_simplificado}, com `gtve` quando a onda 2 entrar. Ciot e ID_Cst saem. Campos novos: Papel_Tomador {remetente, expedidor, recebedor, destinatario, outros}; ID_Municipio_Envio; Tipo_Pagamento_Antecipado {pagamento_antecipado, fornecimento_pago_anteriormente}; Indicador_Altera_Tomador; Outras_Caracteristicas_Carga; Valor_Carga_Averbacao | O schema 4.00 só tem `tpCTe` 0, 1 e 3 (57 e 67), 4 (GTV-e), 5 e 6 (simplificado). O CIOT é do MDF-e. O CST do ICMS é por item, em `Mov_Apuracao_Tributo_Item` | D-N67 |
| `Mov_Cte_Documento_Transportado` | proposta do doc 33 (A.5) | Tipo_Documento {nfe, nf_papel, dce, outros}; campos do documento em papel (série, número, emissão, valores, CFOP, peso); Pin_Suframa; Data_Prevista_Entrega | O leiaute admite NF em papel, declaração e outros além da NF-e | D-N67 |
| `Mov_Mdfe` | proposta do doc 33 (A.5) | Mantém ID_Expedicao e ganha ID_Trecho (→Mov_Expedicao_Trecho, opcional). Campos novos: Indicador_Canal_Verde; Indicador_Carrega_Posterior; Tipo_Carga; Descricao_Produto_Predominante; Gtin_Produto_Predominante; ID_Classificacao_Mercadoria; CEP, latitude e longitude do carregamento e do descarregamento (6 campos); ID_Unidade_Medida; Data_Encerramento; ID_Estado_Encerramento; ID_Municipio_Encerramento; Indicador_Encerrado_Por_Terceiro; Codigo_Agendamento_Porto; Informacoes_Complementares; Informacoes_Fisco | O MDF-e liga ao transporte próprio pela Expedição; o trecho diz qual modal e transportadora do trecho. Os demais vêm do `ide`, do `prodPred`, do `tot` e do evento de encerramento | D-N67 |
| `Mov_Mdfe_Documento` | proposta do doc 33 (A.5) | Tipo_Documento ganha `mdfe`; campos novos: Indicador_Reentrega; Indicador_Prestacao_Parcial; Quantidade_Total_Entrega e Quantidade_Parcial_Entrega; Segundo_Codigo_Barras; ID_Mdfe_Documento_Pai (as NF-e entregues numa prestação parcial viram linhas filhas); ID_Dfe_Evento (quando entrou por inclusão de DF-e) | Prestação parcial veio com a NT 2024.002; MDF-e pode transportar MDF-e (`infMDFeTransp`) | D-N67 |
| `Mov_Mdfe_Condutor` | proposta do doc 33 (A.5) | Campos novos: Nome_Condutor; Cpf_Condutor; ID_Dfe_Evento | O condutor do MDF-e não é participante cadastrado (nome e CPF); entra também por evento | D-N67 |
| `Mov_Mdfe_Seguro` | proposta do doc 33 (A.5) | Campo novo: ID_Participante_Responsavel (→Cad_Participante) | O responsável pelo seguro (`infResp`) pode ser o contratante | D-N67 |
| `Mov_Mdfe_Vale_Pedagio` | proposta do doc 33 (A.5) | Numero_Comprovante é substituído por Identificador_Vpo (IDVPO); campos novos: Tipo_Vale_Pedagio {tag, leitura_de_placa}; Categoria_Combinacao_Veicular; ID_Participante_Pagador | A NT 2025.001 trocou o número do comprovante pelo IDVPO e fixou o tipo em 01 e 04 | D-N67 |
| `Mov_Mdfe_Pagamento_Frete` | proposta do doc 33 (A.5) | Campos novos: Indicador_Alto_Desempenho; Valor_Adiantamento; Indicador_Antecipa_Adiantamento; Tipo_Antecipacao_Parcelas {nao_permite, permite, permite_com_confirmacao}; ID_Participante_Dados_Bancarios (→Cad_Participante_Dados_Bancarios: banco, agência e chave PIX); Cnpj_Ipef; Quantidade_Viagens; Numero_Viagem; ID_Dfe_Evento_Origem | Cobre o grupo `infPag` do MDF-e e dos eventos 110116 e 110118 | D-N67 |
| `Cad_Veiculo_Transporte` | proposta do doc 33 (A.5) | Campos novos: Codigo_Interno; Tipo_Proprietario {tac_agregado, tac_independente, outros} | O `tpProp` decide a regra 723 do evento 110116 | D-N67 |
| `Mov_Documento_Fiscal` | proposta do doc 33 (A.2) | Tipo_Emissao ganha `nota_fiscal_facil`. Campo novo: Processo_Emissao {aplicativo_contribuinte, aplicativo_sebrae, aplicativo_fisco, paa}. Em `Cad_Dfe_Emitente_Configuracao`, certificado deixa de ser exigido quando `nota_fiscal_facil` | NFF e PAA mudam quem assina e quais regras valem (seção 3) | D-N69 |
| `Mov_Nota_Fiscal_Saida_Referenciada` | proposta do doc 34 (A.4) | Tipo_Referencia ganha cte_substituido, cte_complementado e cte_multimodal | O CT-e de complemento, substituição e serviço vinculado a multimodal referencia o CT-e original | D-N67 |
| `Mov_Nota_Fiscal_Saida_Autorizado_Xml` | proposta do doc 34 (P-2) | Campo novo opcional: ID_Documento_Fiscal | O CT-e emitido tem `autXML` e a nota de saída do CT-e é a mesma entidade | D-N67 |
| `Mov_Dfe_Evento` | proposta do doc 33 (A.2) | Campos novos: Texto_Declaracao (declaração de pagamento do 211110); ID_Dfe_Evento_Cancelado (autorreferência dos eventos de cancelamento 110181, 110191, 110301 e 610111) | Os cancelamentos apontam para o evento que cancelam, e não para o documento | D-N67 |
| `Mov_Dfe_Evento_Item` | proposta do doc 34 (A.2) | Campos novos: Grupo_Alterado; Campo_Alterado; Valor_Alterado; Numero_Item_Alterado (carta de correção); Chave_Documento (NF-e entregue); Base_Credito_Presumido, Percentual e Valor de IBS e de CBS | A carta de correção, a entrega e o crédito presumido listam itens | D-N67 e D-N71 |
| `Mov_Apuracao_Tributo_Item` | existente | Campo novo opcional: ID_Estado_Devedor (→Cad_Estado) para o `ICMSOutraUF` | A apuração estadual é por UF; o grupo do CT-e não traz a UF (é a UF de início da prestação), então o campo é gravado na emissão | D-N72 |
| `Mov_Apuracao_Tributo_Item_Complemento` | proposta do doc 34 (P-4) | Sem tipo novo: o ICMS previsto é o 14º; tributação regular, compra governamental e estorno de crédito já estavam previstos | A classificação cabe nos 16 tipos dos documentos 34 e 41 | D-N72 |
| `Mov_Credito_Fiscal` | existente | Origem ganha `evento_dfe`; campo novo opcional ID_Dfe_Evento_Origem (→Mov_Dfe_Evento) | O crédito presumido do 211110 não nasce de uma linha de nota de entrada; nasce do evento homologado (cStat 135). Alternativa: registrar como `cadastro_manual` | D-N71 |
| `Cad_CFOP` | existente | Campo novo: Indicador_Cte (booleano) | O CT-e aceita uma lista fixa de CFOP (capítulo 12 do MOC); os indicadores atuais cobrem NF-e e comunicação, não o CT-e | D-N72 |
| Cad_Cclasstrib e Cad_Cst | existentes, com os campos do doc 41 (D-N62) | Sem campo novo; o CT-e usa os mesmos indicadores (`ind_gTribRegular`, `ind_gEstornoCred`, doação) e a tabela `Cad_Cclasstrib_Documento` precisa de linhas para os modelos 57, 67 e 64 | Reaproveita a classificação da NFCom e da NFS-e | D-N72 |
| `Cad_Participante_Documento_Fiscal` | existente | Valor novo no domínio `tipo_documento_fiscal`: rntrc | O RNTRC identifica o transportador e é validado na ANTT (F108 a F113) | D-N67 |
| `Cad_Dfe_Leiaute` | proposta do doc 34 | Linhas novas para CT-e 4.00 (NT 2026.004, RTC 1.00) e MDF-e 3.00 (NT 2025.001) com as datas de implantação da NT como vigência | Cada versão é uma linha; as datas não ficam no código | D-N70 |
| `Cad_Classe_Sistema` | existente | Valores novos em `modelo_documento_fiscal` (57, 58, 64, 67, se faltarem) e em `tipo_evento_dfe` (os códigos da seção 6); 12 domínios novos, listados abaixo | Domínios de pequeno vocabulário seguem o padrão do dicionário | D-N67 |

**Domínios novos** em `Cad_Classe_Sistema` (12), todos de vocabulário pequeno e fechado pelo schema:

| Domínio | Valores | Origem |
|---|---|---|
| tipo_unidade_transporte | 1 rodoviário tração; 2 rodoviário reboque; 3 navio; 4 balsa; 5 aeronave; 6 vagão; 7 outros | MDF-e `tpUnidTransp` e CT-e (o do CT-e tem outro vocabulário e é onda 2) |
| tipo_unidade_carga | 1 contêiner; 2 ULD; 3 pallet; 4 outros | MDF-e `tpUnidCarga` |
| tipo_carga_antt | 01 a 12 (granel sólido, granel líquido, frigorificada, conteinerizada, carga geral, neogranel, perigosas em cinco formas e granel pressurizada) | Resolução ANTT 5.849/2019; o 12 entrou na NT 2025.001 |
| tipo_rodado | 01 truck; 02 toco; 03 cavalo mecânico; 04 van; 05 utilitário; 06 outros | `tpRod` |
| tipo_carroceria | 00 não aplicável; 01 aberta; 02 fechada ou baú; 03 graneleira; 04 porta contêiner; 05 sider | `tpCar` |
| categoria_combinacao_veicular | 02, 04, 06, 07, 08, 10, 11, 12, 13 e 14 (veículo comercial por número de eixos e combinações) | `categCombVeic` |
| tipo_componente_pagamento_frete | 01 vale-pedágio; 02 impostos, taxas e contribuições; 03 despesas; 04 frete; 99 outros | `tpComp`; o 04 entrou na NT 2025.001 |
| tipo_vale_pedagio | 01 TAG; 04 leitura de placa | `tpValePed`; o 02 e o 03 saíram na NT 2025.001 |
| tipo_documento_anterior | cte_eletronico; 07 ATRE; 08 DTA; 09 conhecimento aéreo internacional; 10 carta de porte internacional; 11 conhecimento avulso; 12 TIF; 13 BL | `idDocAntPap/tpDoc` do CT-e |
| tipo_periodo_entrega | 0 sem data; 1 na data; 2 até a data; 3 a partir da data; 4 no período; e os de hora (0 a 4) | `compl/Entrega` do CT-e |
| motivo_insucesso_entrega | 1 recebedor não encontrado; 2 recusa do recebedor; 3 endereço inexistente; 4 outros (exige justificativa) | `tpMotivo` do evento 110190 |
| tipo_antecipacao_parcelas | 0 não permite; 1 permite; 2 permite mediante confirmação | `tpAntecip` |

**Cadastro de regras com vigência.** `Cad_Dfe_Parametro_Regra` guarda os 35 parâmetros das seções 4 e 6 e tem estes campos:

| Campo | Conteúdo |
|---|---|
| ID_Modelo_Documento | Modelo a que a regra se aplica (→ `Cad_Classe_Sistema`, domínio `modelo_documento_fiscal`); uma regra para vários modelos vira várias linhas |
| Codigo_Regra | Identificador estável da regra, como os da tabela acima (identidade, junto com a vigência) |
| Descricao | Texto da regra |
| Valor_Numerico | Valor numérico quando a regra é um limite, prazo, alíquota ou tolerância |
| Valor_Texto | Valor quando é expressão regular, fórmula ou lista |
| Unidade | horas, dias, minutos, meses, ocorrências, percentual, R$, expressão regular |
| Ambiente | Produção, homologação ou ambos (a regra 316 difere nos dois) |
| Codigo_Retorno_Referencia | Rejeição que a SEFAZ devolve (→ `Cad_Dfe_Codigo_Retorno`) |
| Fonte | Documento e regra de origem (MOC, regra G103, NT 2026.004 regra 316...) |
| Vigencia_Inicio, Vigencia_Fim, Motivo_Vigencia | Padrão de vigência do dicionário; a regra nunca é código fixo |

A tabela completa de parâmetros, com valor, unidade, rejeição e observação, está na aba "Parâmetros e prazos" da planilha.

## 10. Pendências

O que ficou sem resposta nas fontes ou que as fontes contradizem. Cada uma tem um tratamento provisório, que não altera o dicionário.

| Nº | Dúvida ou conflito | Onde está | Tratamento proposto |
|---|---|---|---|
| Q-1 | O Anexo I do MOC do CT-e (leiaute e regras de validação campo a campo) não foi enviado | F-1; pasta de materiais | Classifico pelos schemas; as regras de documento transportado, de ICMS e de modal ficam para quando o Anexo chegar |
| Q-2 | Faltam o pacote do MDF-e anterior à NT 2024.001, os schemas do CT-e anteriores ao 4.00 desta NT e os textos das quatro NTs | F-2 e F-3 | Histórico do MDF-e só mede o que os três pacotes mostram; o da NT 2024.001 é só a linha de base |
| Q-3 | A Mlegate ou algum cliente emite CT-e OS, GTV-e, CT-e Simplificado ou usa modal aéreo, aquaviário, ferroviário, dutoviário ou multimodal? | D-N6; documento 33 | Sem resposta, onda 2 só como esboço (D-N68) |
| Q-4 | A alíquota da CBS de 2027 e as de IBS de 2029 em diante ainda não foram publicadas | NT 2026.004, regras 316, 321 e 326 | Parâmetro sem valor até a publicação; em homologação aceita-se a de 2026 |
| Q-5 | As datas do ICMS previsto no pagamento antecipado se contradizem: 13/10/2026 e 16/11/2026 no cronograma, 01/02/2027 e 01/03/2027 na nota da seção 3 | NT 2026.004, páginas 3 e 6 | Carga com a data da seção e marca "a confirmar"; as regras 1051 a 1053 ficam atrás da vigência |
| Q-6 | vTotDFe: a introdução da NT diz que IBS e CBS não se somam de novo ao total; a regra 365 manda somar a partir de 2027 e o campo traz "vTPrest + total do IBS + total da CBS" | NT 2026.004, seções 1 e 5 | Fórmula por ano em parâmetro; em 2026 todas as leituras dão vTPrest, então o conflito só aparece em 2027 |
| Q-7 | Redação do evento 211110 e de regras vizinhas: nomes dos grupos (gCredPresIBS e gCredPresCBS nas regras; gIBSCredPres e gCBSCredPres no schema); xDecPag 0-1 na NT e 1-1 no schema; regras numeradas de 1 a 13 e depois 17 e 18; G008, G009, H004 e H005 com texto truncado; regras 1051 e 1052 com a mesma mensagem | NT 2026.004, seções 3, 6 e 8 | Vale o schema para o nome e a obrigatoriedade; perguntar ao ENCAT se a 1052 deveria ter outra mensagem |
| Q-8 | A tabela de `tpEmis` da NT ainda lista 4 e 5 depois de eliminá-los; a regra N09 (SVC) ainda cita o EPEC; o evento de liberação de EPEC aparece como "24160" | NT 2026.004, seções 6 e 3 | Vale o texto (eliminação); EPEC e FS-DA fora do domínio do CT-e |
| Q-9 | `procEmi` 3 no CT-e é "aplicativo do SEBRAE" no CT-e 57 e no CT-e Simplificado e "aplicativo do Fisco" no CT-e OS | Schemas 4.00 | Domínio `aplicativo_sebrae` e `aplicativo_fisco` separados; confirmar se são o mesmo |
| Q-10 | A tabela 3.7.1 do MOC do CT-e dá modelo 64 aos eventos 240180 e 240181 ("CT-e OS"), que é o 67 | MOC do CT-e, item 3.7.1 | Trato como 67; sem impacto enquanto o CT-e OS for onda 2 |
| Q-11 | A lista de CFOP aceitos no CT-e (capítulo 12 do MOC) é de 2022 e não foi conferida com a NT de CFOP de 2026 | MOC do CT-e, cap. 12; F-7 | Carga com vigência em `Cad_CFOP.Indicador_Cte`; conferir quando a NT de CFOP chegar |
| Q-12 | Não há schema de distribuição DF-e do CT-e, então o ERP não tem como receber CT-e de frete comprado por NSU | F-4 | Recebimento por chave informada ou XML anexado até o schema chegar |
| Q-13 | Eventos 610190 e 610191 (insucesso do CT-e na NF-e) e 510630 (passagem automática originada no MDF-e) seguem adiados; o MOC do MDF-e lista o 510620 e a pasta bt traz o 510630 | Documento 38; pasta bt | Continuam adiados; conferir o código com o ENCAT antes de desenhar |
| Q-14 | Tabelas externas não enviadas: cClassTrib aplicável ao CT-e, embarcações, portos e terminais do MOC do MDF-e, tabela de meios de pagamento do evento 110300 (IT 2026.001) | F-5 e F-6 | Catálogos nascem vazios (o de crédito presumido já tem fonte: a planilha cCredPres); cada um vira carga com vigência quando a tabela chegar |
| Q-15 | A regra N03 do CT-e rejeita eventos em série 890 a 899 (rej. 670) sem dizer o que a faixa significa | MOC do CT-e, regra N03 | Parâmetro `CTE-SERIE-EVENTO-RESERVADA` não criado por falta de significado; perguntar |
| Q-16 | O `vTotTrib` (valor aproximado de tributos) não tem lugar no dicionário | CT-e `imp/vTotTrib` | Derivado, como o doc 34 fez para a NF-e; sem entidade |
| Q-17 | Erros de documentação nos schemas: enumeração duplicada no modal da GTV-e (01, 06, 01, 06); no MDF-e a longitude descrita como "Latitude", `indAntecipaAdiant` com o texto de `indAltoDesemp` e `respSeg` com "22" no texto e valores 1 e 2 na enumeração | Schemas | Vale a enumeração, não o texto; registrado |
| Q-18 | O pacote da NT 2025.001 do MDF-e chama-se "1.04" e a pasta interna "1.05"; o DAMDFE é de agosto de 2021 e o MOC de agosto de 2022; os dois MOCs são anteriores às NTs recentes | Pacotes e MOCs | Uso o schema como verdade e o MOC como contexto; cada prazo do MOC vira parâmetro que se confere antes de ativar |

## 11. Decisões para Alberto

A numeração continua depois da D-N65 do documento 41; as D-N52 a D-N65 ficam reservadas aos documentos da NFCom, da NFS-e e de outros materiais.

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N66 | Escopo da primeira onda: o framework dos quatro modelos (57, 58, 64, 67), o MDF-e rodoviário, o CT-e 57 rodoviário emitido e recebido e os eventos que o ERP emite ou recebe (cancelamento, carta de correção, encerramento, inclusão de condutor e de DF-e, pagamento, comprovante e insucesso de entrega, vinculação de pagamento, desacordo e crédito presumido). O restante (CT-e OS, GTV-e, CT-e Simplificado, aéreo, aquaviário, ferroviário, dutoviário e multimodal) fica na onda 2 | **Sim.** O doc 33 já ligava o CT-e e o MDF-e à Expedição, que é rodoviária. A onda 2 reúne 38 linhas do MDF-e e 774 do CT-e (CT-e OS, GTV-e, CT-e Simplificado e os modais), todas já classificadas, com esboço de entidade onde o dado não tem lugar |
| D-N67 | Modelagem: CT-e emitido como nota de saída (`Mov_Nota_Fiscal_Saida` com um item de serviço) mais `Mov_Cte`; CT-e recebido como nota de entrada mais `Mov_Cte`; MDF-e fora das notas (só `Mov_Mdfe` e filhas); as 16 entidades novas (seção 9) e os ajustes às propostas do doc 33 (sem "anulação", CIOT no MDF-e, sem ID_Cst em `Mov_Cte`, IDVPO)? | **Sim.** Reaproveita a tributação por item, o título a receber e a escrituração que a nota já tem; o MDF-e não tem valor fiscal e não vira nota. Os ajustes seguem o schema 4.00 e o MOC |
| D-N68 | Conteúdo da onda 2 (CT-e OS, GTV-e, CT-e Simplificado, modais não rodoviários): desenhar só quando houver cliente da Mlegate e leiaute oficial (D-N6)? Esta rodada já leu os leiautes, então o desenho existe como esboço | Só com cliente. O CT-e Simplificado merece prioridade se algum cliente transportar para um tomador só, porque a NT 2026.004 o reestrutura em 14/12/2026 |
| D-N69 | Domínios de forma e processo de emissão: `Tipo_Emissao` ganha `nota_fiscal_facil`, `epec` continua só para a NF-e e o CT-e não usa EPEC nem FS-DA; `Processo_Emissao` novo {aplicativo_contribuinte, aplicativo_sebrae, aplicativo_fisco, paa}; certificado não exigido em `nota_fiscal_facil` | **Sim.** A NT 2026.004 elimina EPEC e FS-DA no CT-e; NFF e PAA mudam quem assina. O ERP guarda o que aconteceu, sem implementar a assinatura de terceiro |
| D-N70 | Regras que dependem de data, prazo, limite ou lista em `Cad_Dfe_Parametro_Regra`, com vigência, em vez de campos em `Cad_Dfe_Leiaute` ou código fixo: os 35 parâmetros das seções 4 e 6, inclusive as datas da NT 2026.004, as alíquotas de transição, a lista ZFM e ALC e os conflitos Q-5 e Q-6 como parâmetro "a confirmar"? Proponho também mover para lá os parâmetros que os documentos 34 e 41 puseram em `Cad_Dfe_Leiaute` (data do IBS/CBS da NFS-e, compartilhamento ME/EPP) | **Sim** para os 35. Mover os dos documentos 34 e 41 é opcional e só vale se você quiser um lugar único; sem mover, os dois convivem sem conflito. **Esclarecido pela D-N95 (11/10/2026):** as datas dos documentos 34 e 41 passam para `Cad_Dfe_Parametro_Regra`; as alíquotas e o cronograma (CTE-IBS-UF-ALIQUOTA, CTE-IBS-MUN-ALIQUOTA, CTE-CBS-ALIQUOTA) ficam em `Cad_Aliquota` e `Cad_Cronograma_Transicao_Tributaria`, e a regra só aponta para eles |
| D-N71 | Crédito presumido do tomador (evento 211110): o ERP emite o evento quando a Mlegate for tomadora de TAC ou MEI; catálogo `Cad_Credito_Presumido_Ibs_Cbs`; crédito escriturado em `Mov_Credito_Fiscal` com Origem `evento_dfe`. Você já respondeu "tudo, inclusive emissão de eventos de terceiros pelo ERP" (D-N16, D-N18 e D-N23, ainda não consolidadas) | **Sim.** Com o catálogo carregado pela planilha cCredPres, o ERP valida localmente as rejeições 1061 a 1071; sem ele, o evento sai e a SVRS devolve a rejeição. Se preferir não mexer em `Mov_Credito_Fiscal`, registrar como `cadastro_manual` |
| D-N72 | Reaproveitar a classificação da NFCom e da NFS-e para ICMS, IBS/CBS, CST, cClassTrib, pagamento vinculado, doação e crédito presumido, com três ajustes: `Mov_Apuracao_Tributo_Item.ID_Estado_Devedor`, `Cad_CFOP.Indicador_Cte` e `tpPagAnt` em `Mov_Cte.Tipo_Pagamento_Antecipado`? | **Sim.** No CT-e, 440 linhas já estão cobertas e 224 são propostas dos documentos 33 e 34; só os três ajustes são de fato novos |

**Posso consolidar?**

