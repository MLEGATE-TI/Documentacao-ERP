# Proposta: importar o S-1010 (tabela de rubricas) para cadastrar as verbas — Documento 263 (versão 5)

*Revisão 72 (07/12/2026; documento 290, D-N786): a regra **RM10** do documento 270 (Q270-8) vale também para este documento: evento com `tpAmb` diferente de 1 (2, 7, 8 ou 9) é **barrado** como `xml_fora_do_esquema`. Não se importa nada da produção restrita.*

*Na **Q259-8 (c)** você aprovou que o **S-1010** ficasse como **proposta minha, depois**, e no **«próximo passo»** pedi para começar por ela. Este documento é essa **proposta**: **foi aplicado ao dicionário na revisão 64** (01/12/2026, depois do seu «consolidar»; documento 264). Li o esquema XSD do evento S-1010 (`evtTabRubrica`, S-1.3) **nos três pacotes** e o `Cad_Rh_Verba`. **Resumo:** o S-1010 entra pelo **mesmo lote da folha externa**, **sem entidade nova e sem campo novo** (só **8 valores de enumeração**); ele **cadastra e atualiza as verbas** com os campos do eSocial **já prontos**, e **a parte contábil continua do contador** (`Contabilizavel` vazio até ele classificar). **Nenhuma pergunta aberta** (as dez foram aprovadas na versão 4).*

*Versão 5 (01/12/2026): você escreveu **«consolidar»** e a **revisão 64** aplicou ao dicionário o desenho da versão 4: **8 valores de enumeração** (`xml_s1010`, `sem_apuracao`, `cadastro_aplicado` e cinco ocorrências) e as descrições do lote e de `Cad_Rh_Verba`; **nenhuma entidade, campo ou Carga** (**1.289 entidades, 15.168 campos e 3.846 referências**, sem mudança; documento 264, D-N724). Sem pergunta nova e sem mudança de desenho.*

*Versão 4 (01/12/2026): você respondeu **«Q263-1 a Q263-10, seguir com as orientações»**. **Decidido (D-N723): as dez recomendações estão aprovadas**, **para o próximo «consolidar»**: o S-1010 entra **pelo lote da folha externa** (Q263-1); **inclusão cria, alteração cria nova versão, exclusão só avisa** (Q263-2); **`tpRubr` vira `Tipo`** e os **valores de criação são fixos, também na pendência** (Q263-3); **verba existente com conteúdo diferente barra** (Q263-4); **processo só no arquivo, com aviso** (Q263-5); **o RH importa e o contador classifica** (Q263-6); **valida-se só o conteúdo do evento** (Q263-7); **o ERP lê o envio de lote** (Q263-8); **leiaute 2.x é barrado** (Q263-9); **o alcance é só o S-1010 agora** e as outras tabelas (S-1000, S-1005, S-1020 e S-1030) ficam como **proposta minha, uma por vez, depois** (Q263-10). **Nenhuma pergunta aberta** neste documento. **Para o próximo «consolidar»:** **8 valores de enumeração**, nenhuma entidade, nenhum campo, nenhuma Carga (1.289 / 15.168 / 3.846). **Nada foi aplicado ainda.***

*Versão 3 (01/12/2026): você mandou **24 arquivos XML** (12 eventos do eSocial, cada um solto e em **envio de lote**) e o endereço da página «**todos os layouts**» (leiautes do eSocial, versão **S-1.0 consolidada até a NT 05/2022**, junho de 2022). **Li os 24 arquivos e o índice da página** (seção 3.7). **O que mudam no desenho do S-1010:** (a) os arquivos são do **leiaute 2.2.2 (2017)**, **antigo**: o S-1010 deles **não tem `ideTabRubr`** e **tem cinco campos que o S-1.3 não tem** (`codIncSIND`, `repDSR`, `rep13`, `repFerias` e `repAviso`); (b) metade dos arquivos é **envio de lote** (`envioLoteEventos`: **vários eventos, cada um assinado**), então o ERP precisa **ler o lote**. **Três perguntas novas** (Q263-8 a Q263-10): ler o envio de lote, o que fazer com o leiaute antigo e **o alcance** (só o S-1010 ou também as outras tabelas e eventos). **Sem mudança nos números.***

*Versão 2 (01/12/2026): você mandou **dois XML de exemplo do S-1010** (uma rubrica de **salário base** e uma de **desconto de INSS**), que eu tinha pedido como material. **Testei os dois** contra o esquema S-1.3 e contra o mapeamento da seção 3.2 (nova seção 3.6). **O que confirmam:** o `Id` de 36 caracteres tem mesmo a **data e hora** e o **sequencial** (a ordenação da RS2 d vale; os dois têm a mesma hora e sequenciais 1 e 2, e o desempate pelo sequencial é o que resolve), e o **mapeamento fecha campo a campo** (os dois cadastrariam sem ocorrência). **O que mudam:** os dois arquivos **não passam no esquema S-1.3 como estão**: o **espaço de nomes** é `http://esocial.gov.br` (o oficial é `http://www.esocial.gov.br/schema/evt/evtTabRubrica/v_S_01_03_00`) e **falta a assinatura digital** (`ds:Signature`, obrigatória no esquema). Com a versão 1 da RS2 (a), **o ERP barraria os dois**. **Nova pergunta Q263-7** (validar só o conteúdo do evento). **Sem mudança nos números** (8 valores de enumeração; 1.289 / 15.168 / 3.846).*

Mlegate · Alberto Beyeler · Novembro de 2026

# 1. Resumo

1. **O problema que o S-1010 resolve.** Na folha externa, a **verba nova** abre uma **pendência** e o **contador preenche à mão** os campos do eSocial (natureza da rubrica, cinco códigos de incidência, teto, observação; R17 e R23 do documento 259). Com 100 ou 200 rubricas isso é **trabalho repetido e sujeito a erro**, e **a folha externa já mandou essas informações ao eSocial**: elas estão no **S-1010**, que o sistema de folha **guarda**.
2. **O que proponho.** Importar o **XML do S-1010** (um por rubrica, ou uma **pasta compactada**, como o S-5003 do documento 252) e, **na confirmação**, **criar ou atualizar** a verba em `Cad_Rh_Verba` com **tudo o que o evento traz** (seção 3.2). **A verba nasce com `Contabilizavel` vazio**: o ERP não decide o que se contabiliza (R18); o contador classifica **depois**, e a pendência do documento 259 passa a **mostrar os campos do eSocial já preenchidos**.
3. **Sem entidade nova e sem campo novo.** O S-1010 usa **o lote da folha externa** (`Mov_Rh_Folha_Externa_Lote`): o hash, o arquivo guardado, o usuário, as ocorrências e o «tudo ou nada» servem como estão. **Custo:** **8 valores de enumeração** (3 no lote, 5 nas ocorrências). **Continua 1.289 entidades, 15.168 campos e 3.846 referências.** Nenhuma Carga. *(Na Q259-8 c eu disse «+1 formato»: **faltavam 2 valores**, porque o lote foi desenhado em torno de uma competência e de um título, e a tabela de rubricas **não tem competência**.)*
4. **Três operações do evento, três regras** (seção 3.3): **inclusão** cria a verba; **alteração** cria uma **nova versão** (o ERP **nunca sobrescreve**, Fase 0, seção 2); **exclusão** **não apaga nada** no ERP (só **aviso**), porque a verba pode já ter folha, lançamento e título.
5. **Ordem e «tudo ou nada».** O pacote é **ordenado pela data e hora do `Id` do evento** e **simulado na memória** (a inclusão e as alterações da mesma rubrica no mesmo pacote **se dobram numa versão só**); **qualquer ocorrência** deixa o lote em `com_ocorrencia` e **nenhuma verba é criada ou alterada**.
6. **O que o eSocial não traz** e a verba do ERP exige (fórmula, origem, os três indicadores de média e reflexo): **valores de criação fixos** (Q263-3 b), **os mesmos para a verba da pendência** — o que **fecha uma lacuna que a R17 deixou** (ela só falava da fórmula).
7. **Achado nos esquemas:** o pacote de **01/12/2026** **não tem 4 códigos de incidência previdenciária** (`23`, `24`, `27` e `28`, salário-paternidade) que os de **14/12/2026** e **18/01/2027** têm; de resto o S-1010 é **idêntico nos três**. O ERP valida pelo **cadastro de códigos** (`Cad_Rh_Codigo_Incidencia`, com vigência), não pelo esquema.
8. **Seus dois XML de exemplo (versão 2):** o mapeamento fecha, o `Id` confirma a ordenação, mas **o esquema oficial os rejeitaria** (espaço de nomes diferente e sem assinatura); proponho **validar só o conteúdo do evento** (RS2 a; Q263-7).
9. **Seus 24 arquivos e a página dos leiautes (versão 3):** são **exemplos do leiaute 2.2.2 de 2017** (produção restrita); o S-1010 deles é **diferente do S-1.3**; metade vem em **envio de lote** com vários eventos assinados; a página é o leiaute **S-1.0 consolidado até a NT 05/2022**, e **o S-1.3 que eu li nos esquemas é mais novo**. Proponho **ler o lote** (Q263-8), **barrar o leiaute 2.2.2 com mensagem clara** (Q263-9) e **manter só o S-1010 por enquanto** (Q263-10).
10. **Para você:** **nenhuma pergunta aberta** (Q263-1 a Q263-10 aprovadas pelas recomendações, D-N723). **Material que ajuda (não bloqueia):** um S-1010 de **alteração**, de **exclusão** e de rubrica **com data de fim**, no leiaute S-1.x, de uma folha real. **Para o contador:** nada novo (a **C376** do documento 188 já cobre a classificação; seção 7).

# 2. O que o dicionário já tem

- **`Cad_Rh_Verba`** (mestre com vigência, par identidade/versão): já tem **todos os campos do eSocial** do S-1010: `Codigo_Rubrica`, `Identificador_Tabela_Rubrica`, `ID_Natureza_Rubrica`, os cinco `ID_Incidencia_*` (previdenciária, IRRF, FGTS, RPPS e PIS/PASEP), `Sujeita_Teto_Remuneratorio` e `Observacao_Esocial`, mais `Nome`, `Tipo` e a vigência. **Incide_Inss, Incide_Fgts e Incide_Irrf** são **calculados e armazenados** a partir dos códigos.
- **`Cad_Rh_Codigo_Incidencia`** (Tabela 21 e as demais de incidência, com vigência e **`Restrito_Ao_Tipo_Rubrica`**) e o domínio `natureza_rubrica_esocial` (Tabela 3): **já existem**; o S-1010 só os **referencia pelo código**.
- **`Mov_Rh_Folha_Externa_Lote`** e **`_Lote_Ocorrencia`** (documentos 252 e 259): o lote com hash, arquivo, usuário e situação; as ocorrências por linha; o **tudo ou nada**; **empresa pela raiz do CNPJ** (R4 do documento 259).
- **A pendência de classificação** (R17): hoje abre quando a verba **não existe**; com o S-1010 ela passa a abrir também quando a verba **existe com `Contabilizavel` vazio** (seção 3.4; a R24 do documento 259 já dizia que **vazio = ainda não parametrizada**).

# 3. Desenho

## 3.1 O leiaute conferido (esquemas XSD S-1.3, pacotes de 01/12/2026, 14/12/2026 e 18/01/2027)

O evento é `evtTabRubrica` (S-1010). **Um evento = uma rubrica** (`infoRubrica` escolhe **uma** entre `inclusao`, `alteracao` e `exclusao`). Estrutura:

| Grupo | Campos | Observação |
|---|---|---|
| `ideEvento`, `ideEmpregador` | `tpAmb`, `procEmi`, `verProc`; `tpInsc` e `nrInsc` | O empregador: o ERP confere a **raiz do CNPJ** (8 dígitos) com a empresa do lote (R4 do documento 259) |
| `ideRubrica` (nas três operações) | `codRubr` (até 30), `ideTabRubr` (até 8), `iniValid` e `fimValid` (opcional), **AAAA-MM** | A **chave da rubrica** e o **mês de início e de fim** da validade |
| `dadosRubrica` (inclusão e alteração) | `dscRubr` (até 100), `natRubr`, `tpRubr`, `codIncCP`, `codIncIRRF`, `codIncFGTS`, `codIncCPRP` (opc.), `codIncPisPasep` (opc.), `tetoRemun` (opc., S/N), `observacao` (opc.) | O conteúdo da rubrica |
| `ideProcessoCP`, `ideProcessoIRRF`, `ideProcessoFGTS`, `ideProcessoPisPasep` (opc., até 99) | `tpProc`, `nrProc`, `extDecisao`, `codSusp` | **Processo** que suspende a incidência (códigos 9X) |
| `novaValidade` (só na alteração) | `iniValid`, `fimValid` | O **novo período** da rubrica |

**`tpRubr`:** 1 vencimento, provento ou pensão; 2 desconto; 3 informativa; 4 informativa dedutora. **O `Id` do evento** (36 caracteres) traz a **data e hora do envio**, e é por ele que o ERP **ordena** o pacote (RS2).

## 3.2 O que vira o quê (inclusão e alteração)

| Campo do S-1010 | Campo do ERP (`Cad_Rh_Verba`) | Como |
|---|---|---|
| `codRubr` | `Codigo_Rubrica` | Igual |
| `ideTabRubr` | `Identificador_Tabela_Rubrica` | Igual |
| `iniValid` | `Vigencia_Inicio` | **Primeiro dia** do mês |
| `fimValid` | `Vigencia_Fim` | **Último dia** do mês; **ausente = 31/12/9999** (convenção da Fase 0) |
| `dscRubr` | `Nome` | Igual |
| `natRubr` | `ID_Natureza_Rubrica` | Pelo **código** no domínio `natureza_rubrica_esocial`; código que o domínio não tem = ocorrência `natureza_rubrica_desconhecida` |
| `tpRubr` | `Tipo` | 1 = `provento`, 2 = `desconto`, 3 = `informativa`, 4 = `informativa_dedutora` (**Q263-3 a**) |
| `codIncCP` | `ID_Incidencia_Previdenciaria` | Pelo **código**, na tabela de incidência previdenciária **vigente em `iniValid`**; ocorrência `codigo_incidencia_invalido` se o código não existe, **não vigora naquele mês** ou **é restrito a outro tipo de rubrica** (`Restrito_Ao_Tipo_Rubrica`) |
| `codIncIRRF` | `ID_Incidencia_Irrf` | Idem |
| `codIncFGTS` | `ID_Incidencia_Fgts` | Idem |
| `codIncCPRP` | `ID_Incidencia_Rpps` | Idem; **ausente = vazio** |
| `codIncPisPasep` | `ID_Incidencia_Pis_Pasep` | Idem; **ausente = vazio** (o esquema diz «presume 00» só para quem tributa o PIS/PASEP sobre a folha; o ERP **não presume**) |
| `tetoRemun` | `Sujeita_Teto_Remuneratorio` | S = sim; **ausente = não** |
| `observacao` | `Observacao_Esocial` | Igual |
| (derivado) | `Incide_Inss`, `Incide_Fgts`, `Incide_Irrf` | **Calculados** pelo ERP a partir dos códigos, como no cadastro manual |
| `ideProcesso*` | — | **Não viram campo** (RS7; Q263-5) |

**O que o evento não traz e a verba exige** (**valores de criação**, Q263-3 b; **iguais na pendência**): `Origem` = `interna`; `Formula` = «folha externa» (R17); `Compoe_Media_Ferias`, `Compoe_Media_Decimo_Terceiro` e `Reflete_Dsr` = **falso**; `ID_Verba_Dsr_Reflexo`, `Ordem_Calculo`, `ID_Categoria_Remuneratoria` e `Fundamento_Legal` **vazios**; **`Contabilizavel` vazio**; `Motivo_Vigencia` = «Importação do S-1010, lote *n*, evento *Id*».

## 3.3 Inclusão, alteração e exclusão

- **Inclusão.** A verba **não existe** (empresa + `Codigo_Rubrica` + `Identificador_Tabela_Rubrica`): o ERP cria a **identidade** e a **primeira versão** com a vigência do evento. A verba **existe** com **o mesmo conteúdo**: **sem mudança** (não é erro: reenviar o mesmo pacote não duplica). A verba **existe com conteúdo diferente** no mesmo período: ocorrência **`rubrica_divergente`** (RS5).
- **Alteração.** O ERP procura a verba; **não achando**, ocorrência **`rubrica_nao_cadastrada`**. Achando, cria uma **nova versão** a partir do `iniValid` (ou de `novaValidade/iniValid`, se vier), **encerra a anterior no dia anterior** e **copia da versão anterior tudo o que o S-1010 não traz** (`Contabilizavel`, fórmula, indicadores de média; o Motor de Regras não muda, porque aponta para a **identidade**). Se **já existe uma versão com o mesmo início** (a Fase 0 exige início único por registro), ocorrência **`versao_mesmo_inicio`**: o usuário corrige pelo cadastro ou pede ao remetente uma alteração com início posterior.
- **Exclusão.** No eSocial, a exclusão **apaga o período da tabela**, e só se a rubrica nunca foi usada em evento. No ERP, a verba **pode ter folha, linha de verba, lançamento e título**: **o ERP não apaga e não encerra a versão**; mostra um **aviso** («o eSocial excluiu a rubrica *X* de *aaaa-mm*; a verba continua no ERP») e **segue**. Encerrar a vigência é decisão do usuário, no cadastro.

## 3.4 O passo a passo

1. **Importar.** O usuário escolhe a **empresa** e o formato **`xml_s1010`** e envia o XML (ou a pasta compactada). O ERP guarda o arquivo e o hash (o mesmo hash já importado e não cancelado **barra**, R20 a do documento 252).
2. **Conferir (tudo ou nada, RS2).** Valida o esquema, a empresa, o `Id`; **ordena** os eventos; **simula** o resultado; lista as ocorrências. **Com ocorrência:** `com_ocorrencia`, nada é gravado; o usuário **corrige a origem e reenvia** (ou cancela).
3. **Mostrar.** Sem ocorrência: lote `conferido`, com a **lista do que vai acontecer** (verbas a criar, versões a criar, sem mudança, avisos de exclusão e de processo).
4. **Confirmar.** O usuário confirma; o ERP **grava tudo numa transação** e o lote vira **`cadastro_aplicado`**. Não há título nem lançamento.
5. **Classificar (contador).** As verbas criadas têm **`Contabilizavel` vazio**. Elas aparecem na **leitura «verbas ainda não parametrizadas»** (sem tabela, seção 3.5) e, quando uma **folha externa** usa a verba, a **pendência** (R17) abre **com os campos do eSocial já preenchidos**: o contador só responde **contabiliza ou não** e **como** (R24 e R25 do documento 259).

## 3.5 O que muda nas entidades que já existem (proposto)

| Onde | O que muda | Por quê |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote`** (17 campos; **+3 valores**) | `Formato_Arquivo` ganha **`xml_s1010`**; `Indicador_Apuracao` ganha **`sem_apuracao`** (lote de cadastro, **sem competência e sem ano**: `Competencia` e `Ano_Referencia` **vazios**); `Situacao` ganha **`cadastro_aplicado`**. A descrição de `Competencia`, `Ano_Referencia` e `Quantidade_Registros` passa a dizer o que valem no lote de cadastro (eventos lidos) | O lote serve ao cadastro de rubricas |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia`** (**+5 valores**) | `Codigo_Ocorrencia` ganha **`rubrica_divergente`**, **`rubrica_nao_cadastrada`**, **`versao_mesmo_inicio`**, **`natureza_rubrica_desconhecida`** e **`codigo_incidencia_invalido`** | As conferências do S-1010 (RS3 a RS5) |
| **`Cad_Rh_Verba`** (**só descrição**) | `Motivo_Vigencia` passa a citar o S-1010 como origem possível; **nenhum campo novo** | Rastrear de que lote veio a versão |

**Leitura sem tabela:** «**verbas ainda não parametrizadas**» = `Cad_Rh_Verba` vigente com **`Contabilizavel` vazio**, por empresa, com **quantas linhas de folha externa** já a usam. Serve ao contador para **classificar antes** de a folha chegar.

**Depois do «consolidar», se aprovado:** **1.289 entidades, 15.168 campos e 3.846 referências (sem mudança)**; **8 valores de enumeração**; Carga: **nenhuma**.

## 3.6 O teste com as suas duas amostras (versão 2)

| Item | Amostra 1 (`Id` …0001) | Amostra 2 (`Id` …0002) |
|---|---|---|
| Operação, rubrica e período | **Inclusão**, `codRubr` 0001, tabela `TAB1`, válida de 2026-12 (sem fim) | **Inclusão**, `codRubr` 0201, tabela `TAB1`, válida de 2026-12 (sem fim) |
| Vigência no ERP | 01/12/2026 a 31/12/9999 | 01/12/2026 a 31/12/9999 |
| Nome | SALARIO BASE MENSAL | DESCONTO INSS SOBRE SALARIO |
| `natRubr` | 1000 | 9201 |
| `tpRubr` → `Tipo` | 1 → provento | 2 → desconto |
| Incidências (CP, IRRF, FGTS) | 11, 11, 11 (base de cálculo; o código 11 da CP é o salário de contribuição, o do FGTS é a base mensal) | 31, 41, 00 (o 31 da CP é a **contribuição descontada do segurado**; o 00 do FGTS é «não é base») |
| Não vieram | RPPS, PIS/PASEP, teto, observação, processos: **ficam vazios** (teto = não) | Idem |
| Empregador | `nrInsc` 12345678 (raiz do CNPJ), `tpInsc` 1 | Idem |
| Ordem (RS2 d) | 1º (mesma hora, sequencial 00001) | 2º (sequencial 00002) |
| Resultado esperado no ERP | Verba criada com `Contabilizavel` vazio e valores de criação (RS6) | Idem |

**Conferências que fiz:** (1) o `Id` casa com o padrão do esquema (`ID`, 1 dígito de tipo, 12 caracteres da inscrição, 21 dígitos) e se lê como `tpInsc` 1, inscrição `12345678` com zeros até 14 dígitos, data e hora `20261201094500` e sequencial `00001`; (2) os códigos usados **existem no esquema** (CP 00, 11 e 31; FGTS 00 e 11; IRRF aceita 1 a 4 dígitos, e o ERP confere o 11 e o 41 no `Cad_Rh_Codigo_Incidencia`); (3) a regra «natureza 9253 exige `tpRubr` 2» **não se aplica** (as naturezas são 1000 e 9201). **Contra o esquema S-1.3 completo** (os mesmos que li nos três pacotes), **as duas falham por dois motivos que não são do conteúdo:** (a) o **espaço de nomes** do arquivo é `http://esocial.gov.br`, e o oficial é `http://www.esocial.gov.br/schema/evt/evtTabRubrica/v_S_01_03_00`; (b) **não há `ds:Signature`**, que o esquema exige depois do `evtTabRubrica`. **Trocando só o espaço de nomes, o único erro que sobra é a assinatura ausente**: o conteúdo do evento está conforme. **Não conferi** o que a carga do ERP tem para os códigos 31 e 41 (se `Incide` é verdadeiro ou falso nesses códigos): **a derivação de `Incide_Inss` e `Incide_Irrf` da amostra 2 segue o que a carga disser**.

**Leitura minha:** o arquivo que o sistema de folha **guarda ou exporta** costuma ser o evento **sem o envelope e sem a assinatura**, e o ERP **não transmite** o S-1010 (ele só lê). Por isso a Q263-7 propõe validar **o conteúdo**, não o envelope. **Se os arquivos reais da folha da Mlegate forem assim**, a regra evita rejeitar tudo; **se forem os XML assinados do eSocial**, a validação completa também passa.

## 3.7 Os 24 arquivos e a página dos leiautes (versão 3)

**O que são.** 12 eventos, cada um em **dois arquivos**: o **evento solto** (`SXXXX.xml`) e o **envio de lote** (`SXXXX_EnvioLote.xml`, com o evento **assinado** dentro de `envioLoteEventos/eventos/evento`). Todos têm **`tpAmb` 2** (produção restrita), **`verProc` «QuartaRH eSocial 1.0»**, **espaço de nomes `.../v02_02_02`** (leiaute **2.2.2**), `Id` com data de **24 a 28/08/2017** e **dados genéricos** (empregador «NOME DO EMPREGADOR», CPF `12345678909`, empregador `12345678`). Um deles se chama «RemoverEmpregadorDaBaseDeDadosDaProducaoRestrita». **Leitura minha:** são **os exemplos do ambiente de produção restrita do eSocial da época**, **não dados da Mlegate**. As assinaturas estão **cortadas** (`[...]`): **não dá para validá-las**.

| Evento | O que é | Arquivos | Eventos no lote |
|---|---|---|---|
| S-1000 | Informações do empregador (inclusão; mais o «remover empregador») | 4 | 1 e 1 |
| S-1005 | Tabela de estabelecimentos | 2 | 1 |
| **S-1010** | **Tabela de rubricas** (**o desta proposta**) | 2 | **2** (`codRubr` 9 «HORAS EXTRAS 50%», natureza 1003, provento; `codRubr` 166 «FALTAS INJUSTIFICADAS», natureza 9209, desconto) |
| S-1020 | Tabela de lotações tributárias | 2 | 1 |
| S-1030 | Tabela de cargos | 2 | **4** (cargos 1 a 4, com CBO) |
| S-1050 | Tabela de horários e turnos | 2 | 2 |
| S-2100 | Cadastro inicial do trabalhador | 2 | 1 |
| S-2190 | Registro preliminar de trabalhador | 2 | 1 |
| S-2200 | Admissão | 2 | 1 |
| S-2205 | Alteração de dados cadastrais | 2 | 1 |
| S-2206 | Alteração de contrato de trabalho | 2 | 1 |
| S-3000 | Exclusão de evento | 2 | 1 |

**O S-1010 dos exemplos contra o S-1.3** (os três pacotes de esquemas de 2026): (1) **não tem `ideTabRubr`** (no S-1.3 é obrigatório; no 2.2.2 a tabela única vem de `multTabRubricas` = N no S-1000); (2) **tem `codIncSIND`** (incidência para a contribuição sindical) **e `repDSR`, `rep13`, `repFerias` e `repAviso`** (a rubrica reflete no DSR, no 13º, nas férias e no aviso prévio), **que o S-1.3 não tem** (conferi: nenhum dos cinco nomes aparece no `evtTabRubrica` dos três pacotes). **Leitura minha:** `repDSR`, `repFerias` e `rep13` **se parecem** com os indicadores da verba do ERP (`Reflete_Dsr`, `Compoe_Media_Ferias` e `Compoe_Media_Decimo_Terceiro`), **mas não são a mesma coisa** («reflete» ≠ «compõe a média»); **como o leiaute atual não os traz, a proposta não os lê** (Q263-9). **Os códigos de incidência 11 e a natureza 9209 existem no S-1.3**; o 11 da CP, do IRRF e do FGTS **é o mesmo** das suas duas amostras anteriores.

**O envio de lote.** Estrutura: `eSocial` (espaço de nomes `.../lote/eventos/envio/v1_1_1`) > `envioLoteEventos` > `ideEmpregador`, **`ideTransmissor`** (quem transmite: aqui um CNPJ de 14 dígitos) e `eventos` > **`evento` (com o mesmo `Id` do evento)** > `eSocial` > o evento + **`Signature`**. **Cada evento tem a sua assinatura**. No lote do S-1010, os dois `Id` têm horas diferentes (03:57:12 e 03:57:39); no do S-1030, **três eventos caem no mesmo segundo ou perto (05:04:29 e 05:04:33, este com os sequenciais 3 e 7)**: **a ordem por data e hora e, no empate, por sequencial (RS2 d) continua valendo, e o sequencial **não** é consecutivo**. **Não li o esquema do envio de lote** (não veio nos pacotes): só os exemplos.

**A página «todos os layouts».** É o manual **«eSocial versão S-1.0 – Leiautes», consolidado até a NT 05/2022 (junho de 2022)**, aprovado pela Portaria Conjunta 82/2020. Índice de **41 eventos** (tabelas S-1000, S-1005, S-1010, S-1020 e S-1070; periódicos S-1200, S-1202, S-1207, S-1210, S-1260, S-1270, S-1280, S-1298 e S-1299; não periódicos S-2190 a S-2420; exclusão S-3000; totalizadores S-5001, S-5002, S-5003, S-5011 e S-5013; baixa S-8299). **O S-1010 é uma âncora na própria página** (`#evtTabRubrica`). **Não li** a seção do S-1010 nem as regras de negócio (só o índice e o cabeçalho), e a página **não diz qual é a versão atual**. **Limite:** o leiaute que eu li nos esquemas XSD de 2026 é o **S-1.3**, **mais novo** que o da página; **onde forem diferentes, vale o esquema**.

**O que o dicionário já tem para esses eventos** (conferi só os **nomes**, não campo a campo): S-1000 → `Cad_Rh_Empregador_Esocial`; S-1005 → `Cad_Rh_Estabelecimento_Esocial`; S-1020 → `Cad_Rh_Lotacao_Tributaria`; S-1030 → `Cad_Rh_Cargo` (com `ID_Cbo`); S-1010 → `Cad_Rh_Verba`. **Importação de XML que o ERP já desenhou:** S-1200 (verbas, documento 259), S-1210 (só leitura do esquema), S-5001, S-5002, S-5011 e S-5012 (documento 259) e S-5003 (documento 252). **Sem importação desenhada:** S-1000, S-1005, S-1020, S-1030, S-1050, S-1070, S-2100, S-2190, S-2200, S-2205, S-2206 e S-3000.

# 4. Regras

- **RS1.** **O S-1010 entra pelo lote da folha externa (D-N720; Q263-1).** `Formato_Arquivo` = `xml_s1010`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; **um XML por rubrica ou pasta compactada**; o lote guarda o **arquivo**, o **hash**, o **usuário** e a **data e hora**; `Quantidade_Registros` = eventos lidos; `Valor_Total_Base`, `Valor_Total_Deposito`, `ID_Titulo` e `ID_Layout` ficam **vazios**. **O XML do eSocial não é configurável** (R21). O lote de S-1010 **não gera título, lançamento nem retorno**.
- **RS2.** **Conferência, tudo ou nada.** O ERP (a) **lê** o arquivo como **evento solto**, **envio de lote** (`envioLoteEventos`, vários eventos; Q263-8) ou **pasta compactada** com os dois, e **valida o conteúdo de cada `evtTabRubrica`** contra o **esquema S-1.3**, **sem exigir** a assinatura digital (`ds:Signature`) nem o espaço de nomes oficial (**Q263-7**; as suas duas primeiras amostras só têm esses dois desvios); **a versão do leiaute vem do espaço de nomes** (`v_S_01_xx_xx`): **sem versão** (como em `http://esocial.gov.br`) vale o **S-1.3**; **leiaute `v02_xx_xx` (2.x, de 2017) é barrado** com a mensagem «leiaute antigo não suportado» (**Q263-9**); evento **de outro tipo** no lote (por exemplo `evtTabCargo`) e erro de **estrutura, tipo, tamanho ou valor** de qualquer campo são `xml_fora_do_esquema`; **`tpAmb` 2** (produção restrita) gera **aviso**; o **`ideTransmissor`** do lote **não é conferido**; (b) confere o **empregador** (`nrInsc`, **raiz do CNPJ**, igual à da empresa do lote: `empresa_divergente`); (c) barra **hash** já importado e **`Id` repetido** no pacote (`arquivo_duplicado`, `chave_repetida`); (d) **ordena** os eventos pela **data e hora do `Id`** (e pelo sequencial, no empate) e **simula** o resultado **na memória**, evento a evento; (e) **dobra** os eventos da **mesma rubrica e do mesmo `iniValid`** do pacote numa **versão só** (a inclusão seguida de alteração vira a versão final, **sem** `versao_mesmo_inicio`, porque nada foi gravado ainda); (f) confere cada campo (3.2). **Qualquer ocorrência** deixa o lote `com_ocorrencia` e **nada é gravado**; sem ocorrência o usuário **confirma** e o lote vira `cadastro_aplicado` (R9 do documento 259 não se aplica: **não há o que estornar**).
- **RS3.** **Inclusão (D-N720; Q263-2).** Cria a identidade e a primeira versão (3.2); **verba igual = sem mudança**; **verba diferente no mesmo período = `rubrica_divergente`** (Q263-4). A verba criada tem **`Contabilizavel` vazio** (R24 do documento 259).
- **RS4.** **Alteração = nova versão, nunca sobrescrita (D-N720; Q263-2).** `rubrica_nao_cadastrada` se a verba não existe; **nova versão** a partir do `iniValid` (ou `novaValidade`); a anterior **encerra no dia anterior**; **tudo o que o S-1010 não traz é copiado** da versão anterior (inclusive `Contabilizavel` e a ligação com o Motor de Regras). **Início igual ao de uma versão existente = `versao_mesmo_inicio`.** `fimValid` ausente = 31/12/9999.
- **RS5.** **Exclusão não apaga (D-N720; Q263-2).** O ERP **não apaga e não encerra** a verba: **aviso** na tela do lote e **segue**. **Verba existente com conteúdo diferente** (RS3) **não é sobrescrita**: o usuário vê a **diferença campo a campo** na ocorrência e **corrige o cadastro** (ou o remetente corrige o XML) e reenvia (Q263-4).
- **RS6.** **Valores de criação, iguais na pendência (D-N720; Q263-3).** Os campos que o evento **não traz** e a verba **exige** (3.2) recebem **valores fixos**: `Origem` = `interna`, `Formula` = «folha externa», `Compoe_Media_Ferias`, `Compoe_Media_Decimo_Terceiro` e `Reflete_Dsr` = **falso**. **A verba criada pela pendência (R17) recebe os mesmos valores.** Isso **fecha uma lacuna da R17** (ela só dizia que a fórmula recebe «folha externa»; **os três indicadores e a origem ficavam sem regra**) e **não contraria a R23** («o ERP não inventa valor padrão»: o valor é **fixo, único e escrito na regra**, e o contador **pode mudá-lo** pelo cadastro, com nova versão). **Folha calculada no ERP:** a verba assim criada **não calcula** (não tem fórmula): o RH a **completa** antes de usá-la na folha do ERP.
- **RS7.** **Processo fica no arquivo (D-N720; Q263-5).** Os grupos `ideProcesso*` (decisão judicial ou administrativa que **suspende a incidência**; códigos de incidência 9X) **não viram campo**. Rubrica **com processo** gera **aviso** («tem processo de suspensão no S-1010; veja o XML guardado no lote») e **segue**. Quem trabalha com essas rubricas decide caso a caso (fora desta fase).
- **RS8.** **Quem faz o quê (leitura minha, D-N720).** **O RH importa e confirma** o S-1010 (é cadastro de verba, e a `Origem` `interna` segue a permissão que o dicionário já tem para verba interna); o **contador classifica** (R17 e R18) e **o Financeiro não participa**. **Cancelar:** o lote **só se cancela antes da confirmação** (`importado`, `com_ocorrencia` ou `conferido`); depois de `cadastro_aplicado` **as versões já existem** e se mudam pelo cadastro (nova versão), **como qualquer verba**. **Reenviar o mesmo pacote** é seguro (RS3: sem mudança).

# 5. O que fica fora

- **Webservice do S-1010** (consulta ou envio pelo ERP): fora; o ERP **não envia** o S-1010 (a folha é externa).
- **Enviar o S-1010 ao eSocial a partir do ERP** (folha calculada no ERP): **já é assunto do módulo de eventos de tabela**, não desta proposta; o cadastro `Cad_Rh_Verba` tem os campos para isso.
- **Os processos** (`ideProcesso*`): só no arquivo (RS7).
- **Importar de planilha** a lista de verbas: continua pelo **arquivo de verbas** da folha externa (documento 259, 3.7), que **cria a pendência**; **S-1010 e pendência convivem**.
- **Outras tabelas e eventos do eSocial** (S-1000, S-1005, S-1020, S-1030, S-1050, S-1070 e os S-2xxx e S-3000 dos seus exemplos): **fora desta proposta** (Q263-10); o mecanismo (lote de cadastro por XML, tudo ou nada) **serviria de modelo**.
- **Contabilização das verbas:** só o contador (C376).

# 6. Perguntas para você

**Respondidas em 01/12/2026 (D-N723): Q263-1 a Q263-10, «seguir com as orientações».** Efeito de cada uma:

| Nº | O que ficou decidido |
|---|---|
| Q263-1 | O S-1010 usa o **lote da folha externa** (`xml_s1010`, `sem_apuracao`, `cadastro_aplicado`); **sem entidade nova** |
| Q263-2 | **Inclusão** cria a verba; **alteração** cria **nova versão** (nada é sobrescrito); **exclusão** não apaga nem encerra (**aviso**); alteração com **o mesmo início** de versão existente é ocorrência (`versao_mesmo_inicio`) |
| Q263-3 | (a) **`tpRubr` vira `Tipo`**; (b) **valores de criação fixos** (`Origem` interna, fórmula «folha externa», `Compoe_Media_Ferias`, `Compoe_Media_Decimo_Terceiro` e `Reflete_Dsr` falsos), **os mesmos na verba criada pela pendência** (fecha a lacuna da R17 do documento 259) |
| Q263-4 | Verba existente **com conteúdo diferente barra** (`rubrica_divergente`, com a diferença campo a campo); **igual não é erro** |
| Q263-5 | **Processo** (`ideProcesso*`) **só no arquivo**, com **aviso**; sem campo novo |
| Q263-6 | **O RH importa e confirma**; **o contador classifica** (`Contabilizavel`); o Financeiro não participa |
| Q263-7 | Valida-se **só o conteúdo do evento**: **sem exigir assinatura nem o espaço de nomes oficial**; o empregador (raiz do CNPJ) e o `Id` **continuam conferidos** |
| Q263-8 | O ERP **lê o envio de lote** (`envioLoteEventos`): processa cada `evtTabRubrica` na ordem do `Id` e **ignora** a assinatura e o `ideTransmissor`; evento de **outro tipo** no lote é `xml_fora_do_esquema` |
| Q263-9 | **Leiaute 2.x (2017) é barrado** com a mensagem «leiaute antigo não suportado»; **não** se leem `codIncSIND`, `repDSR`, `rep13`, `repFerias` e `repAviso` |
| Q263-10 | **Só o S-1010 agora.** As outras tabelas (**S-1000, S-1005, S-1020 e S-1030**) **uma por vez, depois**, como **proposta minha**; os **eventos do trabalhador (S-2xxx e S-3000)** pedem **desenho próprio** |

**Nenhuma pergunta aberta.** **Material que ajuda (não bloqueia):** um S-1010 de **alteração**, de **exclusão** e de rubrica **com data de fim**, no leiaute **S-1.x**, de uma folha real. **Do meu lado:** a proposta das **outras tabelas do eSocial** (começando pelo cargo e pela lotação, de que a folha precisa depois das verbas).

# 7. Para o contador (documento 188)

**Nenhuma pergunta nova.** A **C376** continua como está (contas, lançamentos, chaves e dimensões por verba). O S-1010 só **adianta** os campos do eSocial: **o contador responde menos, não mais**.

# 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N720 | **Proposta de Alberto aprovada na Q259-8 (c) e iniciada no «próximo passo» (30/11/2026): importar o S-1010 para cadastrar as verbas.** **Proposta (documento 263, versão 1):** XML do S-1010 pelo **lote da folha externa** (+3 valores: `xml_s1010`, `sem_apuracao`, `cadastro_aplicado`); **inclusão cria, alteração cria nova versão, exclusão só avisa**; ordem pelo `Id` e **dobra** no pacote; verba criada com **`Contabilizavel` vazio**; **valores de criação fixos** (também na pendência); processo só no arquivo; **RH importa, contador classifica**. **Efeito se aprovado:** **8 valores de enumeração** (3 no lote, 5 nas ocorrências), **nenhuma entidade, nenhum campo, nenhuma Carga** (1.289 / 15.168 / 3.846); **6 perguntas** (Q263-1 a Q263-6); **sem pergunta nova ao contador**. **Nada aplicado** | Proposta |
| D-N721 | **Amostras do S-1010 enviadas por Alberto (01/12/2026): dois XML de inclusão (salário base e desconto de INSS), sem texto.** **Leitura minha:** são o material de exemplo que pedi na versão 1. **Resultado do teste (seção 3.6):** o mapeamento da seção 3.2 **fecha** nos dois; o `Id` confirma a ordenação (data e hora mais sequencial); os dois **não passam no esquema S-1.3** por dois motivos que não são do conteúdo (**espaço de nomes** `http://esocial.gov.br` e **ausência de `ds:Signature`**). **Proposto:** **RS2 (a)** passa a validar **só o conteúdo do evento** (**Q263-7**); `tpAmb` 2 gera aviso. **Efeito:** nenhuma mudança nos números (8 valores de enumeração; 1.289 / 15.168 / 3.846); **1 pergunta nova** (Q263-7). **Nada aplicado** | Material enviado |
| D-N722 | **24 arquivos XML do eSocial e a página «todos os layouts» (01/12/2026), sem texto.** **Leitura minha:** o material de exemplo e a referência do leiaute. **Resultado:** os arquivos são **exemplos do leiaute 2.2.2 (2017, produção restrita)** de 12 eventos (S-1000, S-1005, S-1010, S-1020, S-1030, S-1050, S-2100, S-2190, S-2200, S-2205, S-2206 e S-3000), cada um **solto** e em **envio de lote** (vários eventos, cada um assinado); o S-1010 deles **não tem `ideTabRubr`** e **tem cinco campos que o S-1.3 não tem**; a página é o leiaute **S-1.0 até a NT 05/2022** (41 eventos), **mais antigo que o S-1.3** dos esquemas. **Proposto:** ler o **envio de lote** (Q263-8), **barrar o leiaute 2.x** com mensagem clara (Q263-9) e **manter o alcance no S-1010** (Q263-10). **Efeito:** nenhuma mudança nos números (8 valores de enumeração; 1.289 / 15.168 / 3.846); **3 perguntas novas** (Q263-8 a Q263-10). **Nada aplicado** | Material enviado |
| D-N723 | **Respostas de Alberto (01/12/2026): «Q263-1 a Q263-10, seguir com as orientações».** **Decidido:** as **dez recomendações** (seção 6): S-1010 pelo **lote da folha externa**; **inclusão cria, alteração cria versão, exclusão só avisa**; **`tpRubr` vira `Tipo`** e **valores de criação fixos, também na pendência**; **divergente barra**; **processo só no arquivo**; **RH importa, contador classifica**; **só o conteúdo do evento é validado**; **lê o envio de lote**; **leiaute 2.x é barrado**; **alcance só o S-1010** (outras tabelas, uma por vez, depois). **Efeito:** **aprovado para o próximo «consolidar»**: **8 valores de enumeração**, nenhuma entidade, campo ou Carga (1.289 / 15.168 / 3.846); **nenhuma pergunta aberta**. **Nada aplicado** | Resposta |
| D-N724 | **Consolidação da revisão 64 (01/12/2026).** Pedido de Alberto (01/12/2026): **«consolidar»**. **Decidido (leitura minha):** aplicar ao dicionário **o desenho do documento 263, versão 4** (D-N720 a D-N723): o **XML do S-1010** (tabela de rubricas) entra **pelo lote da folha externa** e cadastra as verbas (`Cad_Rh_Verba`); **8 valores de enumeração** (`xml_s1010` em `Formato_Arquivo`, `sem_apuracao` em `Indicador_Apuracao`, `cadastro_aplicado` em `Situacao` e cinco ocorrências: `rubrica_divergente`, `rubrica_nao_cadastrada`, `versao_mesmo_inicio`, `natureza_rubrica_desconhecida` e `codigo_incidencia_invalido`) e as descrições do lote e de `Cad_Rh_Verba` (`Motivo_Vigencia`, `Origem`, `Formula`, `Contabilizavel`); **nenhuma entidade, nenhum campo e nenhuma Carga**. **Efeito:** **1.289 entidades, 15.168 campos e 3.846 referências** (sem mudança); 277 mestres e 376 domínios; Folha & RH na revisão 36 (Fase 0 continua na 104); DDL com 1.566 tabelas, 4.123 chaves estrangeiras, 4.211 índices e 12.851 comentários, executado em PostgreSQL 16 sem erro; T-SQL com 22.752 comandos (só lido); auditoria com 0 achados em aberto (documento 264) | Pedido |

# 9. O que foi aplicado

**Tudo, na revisão 64 (01/12/2026; documento 264).** O dicionário passou da revisão 63 para a **64** e **não mudou de tamanho** (1.289 entidades, 15.168 campos, 3.846 referências). Entraram **8 valores de enumeração** (`Formato_Arquivo` = `xml_s1010`; `Indicador_Apuracao` = `sem_apuracao`; `Situacao` = `cadastro_aplicado`; `Codigo_Ocorrencia` = `rubrica_divergente`, `rubrica_nao_cadastrada`, `versao_mesmo_inicio`, `natureza_rubrica_desconhecida` e `codigo_incidencia_invalido`) e as descrições do lote (`Competencia`, `Ano_Referencia`, `Quantidade_Registros`) e de `Cad_Rh_Verba` (`Motivo_Vigencia`, `Origem`, `Formula`, `Contabilizavel`). **Nenhuma entidade, campo ou Carga.** Folha & RH foi para a revisão 36; o DDL rodou em PostgreSQL 16 sem erro e a auditoria fechou com 0 achados.

# 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes de 24/11/2026; vigências 01/12/2026, 14/12/2026 e 18/01/2027): li `evtTabRubrica` (S-1010) **nos três**. **Os de 14/12/2026 e 18/01/2027 são idênticos entre si; o de 01/12/2026 só difere em 4 valores de `codIncCP`** (`23`, `24`, `27` e `28`, salário-paternidade, que ele não tem). Os nomes, os tamanhos e a estrutura do evento valem para os três.
- **Não li o manual de orientação do eSocial** para o S-1010 (só o esquema): as **regras de preenchimento** (por exemplo, quais códigos de incidência cabem em cada natureza de rubrica, ou a obrigatoriedade do código `31` do FGTS na natureza `9253`) **não são conferidas pelo ERP** além do que `Cad_Rh_Codigo_Incidencia` já guarda (vigência e `Restrito_Ao_Tipo_Rubrica`).
- **A ordenação pelo `Id`** (RS2 d) é **leitura minha**: o `Id` de 36 caracteres traz a data e hora do envio (padrão `AAAAMMDDHHMMSS` mais sequencial), **mas o esquema só fixa o formato do `Id`**; **confirmo no primeiro pacote real**.
- **A «dobra» da inclusão com alteração de mesmo início** (RS2 e) e a **cópia do que o S-1010 não traz** (RS4) são **leituras minhas** do que a Fase 0 permite (**início único por registro**, versões que **não se sobrepõem**, nada sobrescrito).
- **Tenho só duas amostras do S-1010 (01/12/2026)**, ambas de **inclusão** e **sem assinatura nem o espaço de nomes oficial** (seção 3.6): **não vi** alteração, exclusão, `novaValidade`, `fimValid`, rubrica com `ideProcesso*`, `codIncCPRP`, `codIncPisPasep`, `tetoRemun` nem pacote com muitos eventos. O que escrevi para esses casos vem **do esquema**, não de arquivo real. **Não sei se as amostras são de um sistema de folha real** (os dados parecem de exemplo: inscrição `12345678`); **se os arquivos reais forem assinados e no espaço de nomes oficial, a validação completa também serve** (Q263-7). **Mais amostras ajudam**: uma **alteração**, uma **exclusão** e uma rubrica **com data de fim**.
- **Versão 3 (01/12/2026):** os 24 arquivos são **todos do leiaute 2.2.2 (2017)** e **todos de inclusão ou de evento único**: **continuo sem ver um S-1010 do S-1.3 de um sistema de folha real** nem uma alteração ou exclusão de rubrica. **Li só o índice da página dos leiautes** (S-1.0, NT 05/2022), **não a seção do S-1010**; o que escrevo do S-1.3 vem **dos esquemas XSD**. **O esquema do envio de lote não veio nos pacotes**: a leitura do lote (RS2 a) é **só pelos exemplos**. A relação dos eventos com as entidades do dicionário (3.7) é **só por nome**.
- **A lacuna da R17** (RS6) é **minha** (o documento 259 não definiu `Origem` e os três indicadores da verba criada pela pendência); a proposta a fecha **para os dois caminhos**, mas **depende da sua resposta à Q263-3 (b)**.

- **Correção (01/12/2026, documento 265):** a lista «S-1000, S-1005, S-1020 e S-1030» deste documento **tinha um evento que não existe**: o **S-1030 (cargos) não está no esquema S-1.3** (só S-1000, S-1005, S-1010, S-1020 e S-1070). As outras tabelas, uma por vez, são **S-1020, S-1005, S-1070 e S-1000**; o cargo vem do evento do contrato.

Próximos números: D-N725, contador C377, RS9 e Q263-11 (deste documento; as regras RS1 a RS8 estão aprovadas e aplicadas na revisão 64, e as perguntas Q263-1 a Q263-10 respondidas), R28 e Q259-17 (do documento 259), Q252-12, R159 (do documento 250), Q250-79, Q251-9.
