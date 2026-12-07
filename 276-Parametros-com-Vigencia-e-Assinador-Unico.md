# Tudo que tem validade vira parâmetro, e um assinador único — Documento 276

*Você respondeu a **Q275-1** com uma **regra permanente**: **tudo que tem validade fica como parâmetro com vigência, nunca travado no código, e o que estiver travado muda**. E respondeu a **Q275-2** pedindo que eu **confira se o assinador da nota fiscal, do eSocial, da DeRE e dos outros é o mesmo** e, se for, **deixe o assinador num lugar único**. **Este documento faz as duas coisas:** (1) **fixa a regra** e mostra **o que a varredura achou travado** e **como cada item passa a parâmetro**; (2) **mostra o resultado da conferência do assinador** e **propõe o serviço único**. **Nada entra no dicionário antes do seu «consolidar».**

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 68 (04/12/2026; documento 278; D-N762): `Cad_Parametro_Vigente` (documento 01, seção 42, com 104 linhas de carga), `ID_Parametro` no Motor de Regras, o serviço de assinatura único (documento 21, seção 20) e a conversão de `Tipo_Jornada` e `Tempo_Parcial` (primeira onda; as demais enumerações de código oficial ficam para as ondas seguintes, Q276-1 b). Onde este documento diz «nada aplicado», leia-se o estado anterior à revisão 68.*

*Versão 4 (04/12/2026): **corrige o item 5 da seção 5 e o D-N755** (documento 277, D-N756). **Li o MOS do S-2200 e do S-2206: a regra de jornada depende da data de admissão ou da alteração, não do fim da vigência do código.** **Contrato existente continua com 3 a 6; só o admitido de 01 a 15/12/2026 com 3 a 6 envia S-2206 (prazo 15/01/2027).** **O aviso `aviso_fim_vigencia_dominio_dias` sai.** **A seção 6.1 (item 4) e o pedido da seção 7 sobre o algoritmo do eSocial também ficam superados: o Manual do Desenvolvedor traz RSA-SHA256 (documento 277, seção 4).** **Nada aplicado.***

*Versão 3 (04/12/2026): **você disse que toda jornada tem vigência de início e fim e que isso resolve a troca dos tipos 3 a 6 pelos códigos 13 a 19** (D-N755). **A pergunta ao RH sobre as escalas saiu** (seção 5, item 5): **cada horário contratual, escala e turno já tem vigência no dicionário**, então **a troca é nova versão, não mapeamento manual**. **Nada aplicado.***

*Versão 2 (04/12/2026): **você respondeu «Q276-1 a 3 seguir com a orientação» (D-N754): as três recomendações estão aprovadas para o próximo «consolidar».** **Q276-1 (b):** conversão das enumerações de código oficial **em ondas** (`Tipo_Jornada` e `Tempo_Parcial` na primeira). **Q276-2 (a):** `Cad_Parametro_Vigente` **ao lado** de `Cad_Calendario_Transicao`. **Q276-3:** **serviço de assinatura único** (3 entidades e 5 domínios; carga dos perfis provisória). **Nenhuma pergunta aberta neste documento.** **Nada aplicado.***

# 1. Resumo

1. **Regra (D-N752).** **Valor, data, limite, lista de códigos ou algoritmo que pode mudar por lei, norma técnica ou decisão da empresa não aparece no código, nem no texto de uma regra, nem numa enumeração fixa.** Vira **parâmetro com vigência** (seção 2). **A vigência se compara com a data de referência do fato** (a do evento, do documento ou da competência), **nunca com a data de hoje**, para que o histórico se reproduza.
2. **Tinha coisa travada, sim** (seção 4). **O dicionário já parametriza quase tudo do lado fiscal** (calendário da transição, alíquotas, cargas com vigência). **O travado está em três lugares:** **(a)** **enumerações que espelham códigos oficiais** (varredura: **1.574 enumerações nos 14 documentos que consegui ler; pelo menos 145 espelham tabela ou lista oficial**; entre elas **`Tipo_Jornada` e `Tempo_Parcial`**); **(b)** **datas e limites escritos dentro do texto da regra** (**38 trechos** achados; os principais estão na seção 4.2); **(c)** **as conferências que eu mesmo propus** nos documentos 263 a 275 (listas de naturezas, datas, valores aceitos).
3. **Mecanismo (seção 3): reaproveita o que já existe.** **Listas de códigos** ficam em **`Cad_Classe_Sistema`** (um domínio, **vigência em cada valor**). **Condições** ficam no **Motor de Regras** (regra com vigência). **Valores, datas e limites** ficam numa **entidade nova e genérica, `Cad_Parametro_Vigente`** (uma linha por parâmetro, chave e vigência). **Uma entidade só para tudo isso, nunca uma por assunto.**
4. **Q275-1 aprovada e aplicada ao desenho** (seção 5): **`Tipo_Jornada` deixa de ser enumeração fixa** e vira **domínio `tipo_jornada_esocial` com vigência por código** (**13 a 19 a partir de 01/12/2026; 3 a 6 até 15/12/2026**); **`Tempo_Parcial` idem**; **as datas (23/11/2026, 01/12/2026, 16/12/2026) e os limites (25, 30, 26 horas) viram linhas de parâmetro**, não texto de regra; **a data de referência do S-2200 inclui a mudança de CPF**.
5. **Assinador (seção 6): o certificado já é único; o assinador não.** **O dicionário tem um cadastro único de certificado** (`Cad_Certificado_Digital` e `Cad_Certificado_Digital_Uso`, documento 21) **que todos os módulos já usam**. **Mas o *como assinar* não está desenhado em lugar nenhum** e **os formatos não são todos iguais**: **XML assinado dentro do documento** (documentos fiscais, eSocial, Reinf), **arquivo assinado inteiro em `.p7s`** (DES-IF, arquivos de escrituração) e **autenticação mTLS** (webservices e bancos). **Dentro do XML assinado, as duas bibliotecas abertas que li *discordam* no algoritmo do eSocial** (`esociallib`: SHA-1; `sped-esocial`: SHA-256), **o que confirma que o algoritmo tem de ser parâmetro com vigência.** **Proponho um serviço único de assinatura com perfis parametrizados** (3 entidades novas; seção 6).
6. **Q275-2:** **fica a opção (b)** (desenhar a leitura do histórico pelo webservice **depois** da transmissão e do certificado). **Este documento é o desenho do certificado e da assinatura** que ela esperava; **se você aprovar a Q276-3, a leitura do histórico passa a poder ser aberta** (documento 277).
7. **Aplicado: nada.** **Entra tudo no próximo «consolidar».**

# 2. A regra, em palavras simples

- **O que “tem validade”:** qualquer coisa que **comece ou acabe numa data**, **possa ser trocada por outro valor** ou **possa ganhar ou perder itens**: data de início ou fim de regra; **limite numérico** (horas, tamanho, quantidade de eventos por lote); **lista de códigos** (tipos, naturezas, classificações); **valor aceito** (ambiente, indicador); **algoritmo e formato** de assinatura; **alíquota e percentual**; **prazo** (dias de aviso, prazos legais).
- **O que não é validade** (continua enumeração): **estado do próprio ERP** (`ativo`, `vencido`, `montada`, `enviada`) e **escolhas de comportamento interno** que nenhuma norma externa controla. **Teste prático:** *“se uma lei, norma técnica ou o RH puder acrescentar, tirar ou trocar um valor, ele é parâmetro”*.
- **Como o texto de regra passa a ser escrito:** **“vale a regra `esocial_tempo_parcial_limite_horas` na data de referência”** e **nunca** “a partir de 23/11/2026, até 25 horas”. **A data e o número moram na linha do parâmetro**, com **fonte (norma, artigo, nota técnica)** e **situação do dado** (validado ou provisório).
- **Para aumentar ou diminuir um valor ou prazo:** **nova linha com nova vigência**, **sem mudar estrutura, sem mexer em código e sem apagar a linha antiga** (o histórico continua reproduzível).

# 3. Onde cada tipo de coisa mora

| O que é | Onde fica | Já existe? |
|---|---|---|
| **Lista de códigos** (tipos de jornada, naturezas barradas, tipos de rubrica) | **`Cad_Classe_Sistema`**, **um domínio por lista**, **vigência em cada valor** | **Sim.** É o padrão do dicionário (“um domínio novo é uma linha nova, nunca uma tabela nova”) e já é usado em `tipo_admissao_esocial`, `categoria_trabalhador_esocial`, `uso_certificado_digital` e outros |
| **Condição de uma regra** (“se X então Y”, com data) | **Motor de Regras** (`Cad_Motor_Regra`, critérios e resultado), **regra com vigência** | **Sim** (critérios `igual`, `diferente`, `em_lista`, `faixa`) |
| **Valor, data, limite ou prazo** (25 horas, 50 eventos, 01/12/2026) | **`Cad_Parametro_Vigente`** (seção 3.1) | **Não: entidade nova** |
| **Calendário da transição tributária** | **`Cad_Calendario_Transicao`** | **Sim, fica como está** (Q276-2) |
| **Algoritmo e formato de assinatura** | **`Cad_Assinatura_Perfil`** (seção 6), com os códigos em domínios de `Cad_Classe_Sistema` | **Não: entidade nova** |

## 3.1 `Cad_Parametro_Vigente` (nova; Fase 0, junto de `Cad_Calendario_Transicao`)

*Vigência: sim (versão própria, como as demais entidades versionadas).*

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Parametro_Vigente** | *identificador* | — |
| **ID_Parametro_Vigente_Versao** | *identificador da versão* | Chave da versão, como nas demais (Fase 0, seção 2). |
| **ID_Parametro** | *referência (Cad_Classe_Sistema, domínio = parametro_vigente) — identidade* | **O nome do parâmetro** (por exemplo `esocial_tempo_parcial_limite_horas`). Domínio **aberto**: parâmetro novo é **linha nova**. |
| **Chave** | *código (até 60), opcional — identidade* | **Qualifica o parâmetro**: o código ao qual o valor se aplica (tempo parcial `1`, `2`, `3`) ou o item de uma lista (a natureza `119-8`). Vazio quando o parâmetro tem **um valor só**. **Lista = várias linhas do mesmo parâmetro, cada uma com a sua chave** (nunca uma lista dentro de um campo). |
| **Tipo_Valor** | *enumeração {inteiro, decimal, data, texto, booleano}* | O mesmo tipo em **todas** as linhas do mesmo parâmetro. **Só o campo de valor desse tipo pode estar preenchido.** (Enumeração de comportamento interno: não é validade.) |
| **Valor_Inteiro**, **Valor_Decimal**, **Valor_Data**, **Valor_Texto**, **Valor_Booleano** | *opcionais* | O valor. |
| **Fonte_Norma** | *texto* | **Norma, artigo, nota técnica ou decisão** que sustenta o valor (obrigatório; sem fonte o valor não entra como validado). |
| **Situacao_Dado** | *enumeração {validado, provisorio}* | Como no resto do dicionário. |
| **Vigencia_Inicio**, **Vigencia_Fim**, **Motivo_Vigencia** | *data, data, texto* | Padrão da Fase 0 (`Vigencia_Fim` sempre preenchida; `31/12/9999` quando aberta). |

**Regras.** (1) **Identidade = parâmetro + chave + vigência, sem sobreposição.** (2) **O motor lê o valor vigente na data de referência do fato**, não na de hoje. (3) **Sem linha vigente na data de referência, a validação falha com ocorrência clara** (“parâmetro sem valor na data”), **nunca assume padrão escondido** no código. (4) **Mudança = linha nova.** (5) **Cada parâmetro tem dono** (RH, fiscal, contábil, TI) **na descrição do domínio**, para saber quem atualiza.

**Ligação com o Motor de Regras.** **`Cad_Motor_Regra_Criterio` ganha um campo opcional `ID_Parametro`**, **alternativo ao `Valor` em texto**: quando preenchido, **o valor de comparação vem do parâmetro vigente** (e a lista, das linhas do parâmetro). **Assim a regra fica sem número e sem data no texto**, e quem muda o valor não mexe na regra. *(O desenho exato do campo é conferido no «consolidar».)*

# 4. O que a varredura achou travado

**Método.** **Li as 14 versões do dicionário que consigo abrir aqui** (documentos 01 a 13 e 21; os demais estão só no seu computador e **não entraram**) e **procurei** (1) enumerações que citam código oficial, (2) datas escritas dentro de regra. **É heurística:** **acho o que parece travado; o «consolidar» confirma um a um.** **Lembrete:** o dicionário é um **desenho**, não código; **“travado” aqui = o valor está escrito na regra ou na enumeração, e não numa linha de parâmetro**.

## 4.1 Enumerações que espelham códigos oficiais

| Documento | Enumerações | Candidatas (cita código, tabela, esquema ou norma) |
|---|---:|---:|
| 01 (Fase 0) | 198 | 9 |
| 03 (Compras) | 13 | 4 |
| 05 (CRM e Vendas) | 28 | 6 |
| 10 (Contabilidade e Fiscal) | 958 | 90 |
| 11 (Folha e RH) | 152 | 31 |
| 21 (Jurídico) | 58 | 5 |
| 02, 04, 06, 07, 08, 09, 12, 13 | 167 | 0 (nenhuma cita código oficial) |
| **Total** | **1.574** | **145** |

**Exemplos confirmados no documento 11:** **`Tipo_Jornada`** (`tpJornada`, valores 2 a 7 e 9), **`Tempo_Parcial`** (`tmpParc`, 0 a 3), **`Indicador_Cooperativa`** (`indCoop`, 0 a 3), **`Indicador_Desoneracao_Folha`** (`indDesFolha`, 0 a 2), **`Indicador_Apuracao`** (S-5011, 1 e 2), **`Existencia_Informacao`** (1 a 3). **No documento 10:** **`Tributacao_Lucro`** (1 a 7), **`Regime_Pis_Cofins`** (1 a 4), **`Tipo_Entidade`** (1 a 4), **`Indicador_Obra`**, **`Indicador_Nif`**, **`Codigo_Retorno`** e outras. **Contra-exemplo: já está certo** (domínio com vigência): `tipo_admissao_esocial`, `categoria_trabalhador_esocial`, `regime_previdenciario`, `uso_certificado_digital`, `parametro_transicao`.

**Tratamento.** **Cada uma vira um domínio de `Cad_Classe_Sistema`, com os mesmos valores** (o nome do valor no dicionário **não muda**; **o campo passa de enumeração a referência** e **ganha vigência por valor**). **Os 145 não precisam ser feitos de uma vez** (Q276-1).

## 4.2 Datas e limites escritos dentro da regra (principais, com o destino)

| Onde | O que está escrito | Vira |
|---|---|---|
| **11**, `Tipo_Jornada` / `Tempo_Parcial` (S-2200, S-2206) | **23/11/2026**; **25, 30 e 26 horas**; **12 x 36 sem tempo parcial** | **Parâmetro `esocial_tempo_parcial_limite_horas`** (chave 1, 2, 3) **e regra do Motor** com vigência (seção 5) |
| **11**, rubrica informativa dedutora; **01**, base da Receita | **23/11/2026** (NT 07/2026) | **Regra do Motor com vigência** (data na regra, não no texto) |
| **11**, PCD (`infoCota`) e `infoMesmoMtv` do S-2230 | **26/10/2026** | **Parâmetros de data** `esocial_infocota_fim_admissao` e `esocial_infomesmomtv_inicio` |
| **11**, S-1000 (`indSiafi`; `indOptRegEletron`) | **14/12/2026** (campo existe só depois); **02/2026** (campo proibido) | **Parâmetro “campo disponível desde” e “campo proibido desde”**, **chave = elemento** (`S-1000.indSiafi`) |
| **11**, `codIncCP` 23, 24, 27 e 28 | **14/12/2026** | Vigência no **domínio** do código |
| **11**, aprendiz 103; `ideEstabVinc`; `matricAnt` | **22/04/2024** | **Parâmetro de data** `esocial_vinculo_regra_2024_inicio` |
| **01** e **11**, estrangeiro (`tmpResid`) | **19/07/2021** | **Parâmetro de data** |
| **11**, DSR sobre hora extra (Tema 9 do TST) | **20/03/2023** | **Parâmetro de data** `tst_tema9_inicio` (**já com texto “a data é parâmetro”**; falta a linha) |
| **11**, FGTS (método do histórico) | **03/2024** | **Parâmetro de data** |
| **10**, Simples caixa (D-N106) | **até 12/2026** (rejeita caixa de 01/2027 em diante) | **Parâmetro de data** `pgdas_caixa_ultima_competencia` |
| **10**, EFD `IND_BENEFICIO` | **a partir de 01/2027** | **Parâmetro de data** |
| **10**, COSIF no ISS (DES-IF) | **10 dígitos desde 01/2025; 8 até 12/2024** | **Parâmetro de inteiro por vigência** (tamanho do código) |
| **10**, NFS-e e leiaute 2 (IBS/CBS) | **a partir de 01/01/2026** | **Parâmetro de data** (e a versão do leiaute escolhida pela data) |
| **10**, transporte aéreo (campos obrigatórios) | **a partir de 01/12/2026** | **Regra do Motor com vigência** |
| **10**, projeto de crédito automotivo | **valores com o ano no nome** (`projeto_aprovado_ate_2024`, `novo_projeto_aprovado_ate_2025`) | **Domínio com vigência**; **o ano sai do nome do valor** |
| **10**, `Exclusao_Icms_Iss_Ate_2032` | **campo com o ano no nome** | **Campo sem o ano** (`Exclusao_Icms_Iss_Transitoria`) **e o ano no calendário/parâmetro** |
| **10**, IVA-ST divulgado pela UF | **SP até 30/09/2026** | **Vigência** na linha da UF (já é cadastro) |
| **03** e **05**, Cadastro Centralizado (GTIN) | **a partir de 01/09/2027** | **Parâmetro de data** |

*A lista completa das 38 ocorrências (documento, linha e trecho) **eu entrego no «consolidar»**, junto com a decisão de cada uma.*

## 4.3 O que **eu** propus e estava travado (documentos 263 a 275)

| Onde | Item | Vira |
|---|---|---|
| **270**, conferências do S-1000 (RM1 a RM11) | **13 naturezas barradas** como empregador (119-8, 212-7, 228-3, 303-4, 310-7, 323-9, 324-7, 329-8, 402-2, 408-1, 409-0, 411-1, 412-0) | **Parâmetro-lista** `s1000_natureza_nao_empregador` (**13 linhas, chave = natureza**) |
| **270** | `classTrib` 70 só para a raiz 07752497; `classTrib` 85 só para o grupo 1; grupo 1 → 80, 85 e 99 | **Domínios com vigência** e **parâmetro-lista** por natureza |
| **270** | `indSiafi` só para as naturezas federais (101-5, 104-0, 107-4, 110-4, 113-9, 116-3, 125-2, 128-7, 131-7, 134-1, 201-1, 203-8); inscrição federal de 14 posições (101-5, 104-0, 107-4, 116-3, 134-1); `indDesFolha` e `indCoop` por natureza (103-1, 106-6, 124-4, 133-3; 214-3) | **Parâmetros-lista** (chave = natureza) |
| **270** | `dtTrans11096` **maior que 21/11/2005**; `tpAmb` **aceito = 1** | **Parâmetros** `esocial_dttrans11096_minima` e `esocial_tpamb_aceito` |
| **270**, **275** | **Data mínima 1890-01-01** (`TS_dt1890`); **CPFs de dependente proibidos** (11111111111 etc.) | **Parâmetros** |
| **263** a **270** | **Lote de no máximo 50 eventos** | **Parâmetro** `esocial_lote_max_eventos` |
| **274**, Q274-1 | **Terceiros 0067, 0071 e 0075 → 0079 desde 05/2026**; **tipo 08 ⇒ FPAS 680 e terceiros 0131** | **Linhas de vigência** nas entidades de consulta (Tabelas 12 e 22) e **parâmetro** |

**Nos documentos 270 e 274 isso entra como nota (versão 7 do 270, quando você aprovar a Q270-10).** **Os desenhos não mudam; muda onde o valor mora.**

# 5. Q275-1 aplicada: tipo de jornada e tempo parcial

**Decisão: aprovada.** **Como fica, sem campo novo no contrato e sem enumeração:**

1. **`Tipo_Jornada` vira referência a `Cad_Classe_Sistema`, domínio `tipo_jornada_esocial`** (campo `ID_Tipo_Jornada`, no `Cad_Vinculo_Horario_Contratual` e na jornada do S-2206). **A vigência de cada valor se compara com a data de referência do evento** (**S-2200:** a maior entre a admissão, a transferência por sucessão ou domínio e **a mudança de CPF**; **S-2206:** a data da alteração).

| Código | Nome no dicionário | Vigência |
|---:|---|---|
| 2 | `doze_por_trinta_e_seis` | sempre |
| 3 | `folga_variavel` | **até 15/12/2026** |
| 4 | `folga_fixa_domingo` | **até 15/12/2026** |
| 5 | `folga_fixa_exceto_domingo` | **até 15/12/2026** |
| 6 | `folga_fixa_outro_dia_com_domingo_periodico` | **até 15/12/2026** |
| 7 | `turno_ininterrupto_revezamento` | sempre |
| 9 | `demais` | sempre |
| 13 | `um_dsr_domingo_e_outro_fixo` | **a partir de 01/12/2026** |
| 14 | `um_dsr_domingo_e_outro_variavel` | **a partir de 01/12/2026** |
| 15 | `dois_dsr_variaveis_com_domingo_periodico` | **a partir de 01/12/2026** |
| 16 | `dois_dsr_fixos_nao_domingo_com_folga_extra_domingo_periodica` | **a partir de 01/12/2026** |
| 17 | `dois_dsr_variaveis_nunca_domingo` | **a partir de 01/12/2026** |
| 18 | `dois_dsr_fixos_nunca_domingo` | **a partir de 01/12/2026** |
| 19 | `regime_compensatorio_diferente_de_5x2` | **a partir de 01/12/2026** (convenção, acordo ou portaria; média mínima de 2 folgas semanais) |

*Os nomes 13 a 19 são **meus**, a partir do texto do esquema oficial; **provisórios** até a conferência com o RH e com o manual.*

2. **`Tempo_Parcial` vira domínio `tempo_parcial_esocial`** (0 a 3), **e os limites de horas saem do texto**: **parâmetro `esocial_tempo_parcial_limite_horas`**, **chave 1 → 25, chave 2 → 30, chave 3 → 26**, **vigência a partir de 23/11/2026**, fonte NT 07/2026, **validado**. **A regra “12 x 36 exige não ser tempo parcial” vira regra do Motor com vigência a partir de 23/11/2026.** **As regras de 01/12/2026 (13 a 19 proibidos antes) e de 16/12/2026 (3 a 6 proibidos depois) deixam de existir como regra**: **são só a vigência dos valores do domínio.** **Dois mecanismos a menos, e o mesmo efeito.**
3. **O texto datado da seção do documento 11** (“Regras datadas… a partir de 23/11/2026…”) **é reescrito** para **citar os parâmetros pelo nome**, **sem data e sem número**.
4. **Intermitente (111):** continua fora das regras de horas (como já estava; **as regras do S-2200 do intermitente não foram conferidas**).
5. **Troca dos tipos 3 a 6 pelos 13 a 19 (Alberto, D-N755: «todas [as jornadas] têm de ter vigência de início e fim, com isso resolve»). *Corrigido na versão 4 (D-N756).*** **O horário contratual, a escala e o turno já têm vigência sem sobreposição**, então **não há mapeamento manual por escala.** **Mas a vigência do valor do domínio se compara com a data do ato que grava a linha (admissão no S-2200, alteração no S-2206), não com hoje:** **contrato existente continua com 3 a 6 depois de 16/12/2026**; **a linha nova com 13 a 19 só nasce numa alteração de jornada a partir de 16/12/2026.** **A única obrigação de S-2206 é para quem foi admitido de 01 a 15/12/2026 com 3 a 6 (prazo 15/01/2027, parâmetro).** **Detalhe no documento 277, seção 2.** ~~O texto anterior (versão 3) dizia que a versão com 3 a 6 termina em 15/12/2026 e que havia aviso de fim de vigência: errado.~~

# 6. Assinador: o que o dicionário já tem e o que falta

## 6.1 O que a conferência achou

**O certificado já é único.** **`Cad_Certificado_Digital`** (titular, modelo A1 ou A3, validade, **referência do cofre**; **a chave e a senha nunca entram no banco**) **e `Cad_Certificado_Digital_Uso`** (para que serve, por empresa e vigência) **ficam na Fase 8 (documento 21)**. **Todos os módulos só apontam para ele:**

| Quem usa | Entidade | Para quê |
|---|---|---|
| **Documentos fiscais eletrônicos** (NF-e, NFC-e, CT-e, MDF-e, NFS-e, NFCom e a **DeRE**, que é um modelo do mesmo cadastro de modelos) | `Cad_Dfe_Emitente_Configuracao`; `Mov_Dfe_Transmissao` | **Assinar e transmitir** (TLS mútuo) |
| **Eventos dos documentos fiscais** | `Cad_Dfe_Evento_Tipo` | Marca **`Exige_Assinatura`** (assinatura XML do pedido) |
| **eSocial** | `Mov_Esocial_Evento` | Certificado que **assinou o envio** |
| **EFD-Reinf** | `Mov_Reinf_Evento` | Certificado que **assinou o evento** |
| **DCTFWeb, Simples, Integra Contador, Cooperativa** | `Mov_Dctfweb_Declaracao`, `Mov_Simples_Apuracao`, `Cad_Integra_Contador_Configuracao`, `Mov_Cooperativa_Listagem_Envio` | **Assinar ou autenticar** |
| **Arquivos SPED, LCDPR, DES-IF** | `Mov_Escrituracao_Arquivo`, `Mov_Lcdpr_Periodo`, `Cad_Desif_Instituicao`, `Mov_Desif_Declaracao` | **Arquivo inteiro assinado em `.p7s`** |
| **Portal Único / autoridades** | `Cad_Autoridade_Fiscal_Credencial` | **Autenticar** com o certificado |
| **Bancos** | `Cad_Conta_Bancaria_Canal` | **mTLS** (e outros modos de autenticação) |
| **Contratos** | `Cad_Gestao_Contrato.Forma_Assinatura` | **Outro assunto** (assinatura de contrato, Lei 14.063): **não entra no assinador fiscal** |

**O que falta: o *como assinar* não existe em nenhum documento.** **Só se diz “assina com o certificado”.** **E os formatos são diferentes:**

1. **XML assinado dentro do documento** (documentos fiscais, eSocial, Reinf): **muda o elemento assinado, a posição da assinatura, o algoritmo e a canonicalização por documento e por versão do leiaute.**
2. **Arquivo assinado inteiro em `.p7s`** (DES-IF e escrituração): **outro formato**, com o conteúdo anexado.
3. **mTLS** (webservices e bancos): **não assina nada**; **o certificado autentica a conexão.**
4. **Evidência de que o algoritmo muda e discorda:** **`esociallib` diz que o governo exige RSA-SHA1 e C14N 1.0**; **`sped-esocial` assina com SHA-256**. **Eu não li o Manual de Orientação do Desenvolvedor**, então **não afirmo qual vale hoje** (**a regra por documento e por data é exatamente o que tem de ser parâmetro**). **O QR Code da NFC-e também usa SHA-1** (campo `Versao_Qrcode`, documento 01).

**Resposta curta à sua pergunta: o certificado é o mesmo e já está num lugar único; o assinador tem a mesma *ferramenta* (assinatura digital ICP-Brasil) mas *perfis diferentes* por documento, e isso hoje não está registrado.** **Deixar num lugar único é possível e recomendável, com perfis.**

## 6.2 Proposta: serviço de assinatura único

**Um componente só, o assinador.** **Nenhum módulo (documentos fiscais, eSocial, Reinf, SPED, DES-IF, bancos) assina por conta própria**: **todos pedem ao assinador** *“assine este conteúdo, para este alvo, com a empresa tal, na data tal”*. **O assinador:** (1) **escolhe o certificado vigente** por empresa e uso (`Cad_Certificado_Digital_Uso`); (2) **escolhe o perfil de assinatura vigente** para o alvo (abaixo); (3) **busca a chave no cofre** (nunca no banco); (4) **assina**; (5) **grava a evidência** e **devolve o conteúdo assinado**. **Os campos `ID_Certificado` que já existem nos módulos ficam** (dizem qual certificado foi usado naquele envio).

**Três entidades novas** (Fase 8, junto de `Cad_Certificado_Digital`; **provisórias** até a conferência com os manuais):

**`Cad_Assinatura_Perfil`** *(vigência: sim)* — **como assinar**: `Codigo_Perfil`; **`ID_Formato`** (domínio `formato_assinatura`: `xml_enveloped`, `cms_p7s_anexado`, `cms_p7s_destacado`, `mtls_transporte`); **`ID_Algoritmo_Digest`** (domínio `algoritmo_digest_assinatura`); **`ID_Algoritmo_Assinatura`** (domínio `algoritmo_assinatura`); **`ID_Canonicalizacao`** (domínio `canonicalizacao_assinatura`); **`Elemento_Assinado`** (a tag cujo `Id` é referenciado, por exemplo o evento ou o lote); **`Posicao_Assinatura`**; **`Inclui_Cadeia_Certificado`** (booleano); **`Fonte_Norma`**; **`Situacao_Dado`**; **vigência**. **Os códigos dos quatro domínios ficam em `Cad_Classe_Sistema`, com vigência por valor** (SHA-1 pode deixar de valer e SHA-256 passar a ser o único, **sem mexer em estrutura**).

**`Cad_Assinatura_Perfil_Alvo`** *(vigência: sim)* — **qual perfil vale para qual alvo**: **`ID_Alvo_Assinatura`** (domínio `alvo_assinatura`: `nfe`, `nfce`, `cte`, `mdfe`, `nfse_nacional`, `nfcom`, `dere`, `evento_dfe`, `esocial_evento`, `esocial_lote`, `reinf_evento`, `reinf_lote`, `sped_arquivo`, `desif_arquivo`, `lcdpr_arquivo`, `mtls_webservice`, `mtls_banco`); **`ID_Assinatura_Perfil`**; **vigência**. **Mudou o algoritmo do eSocial: linha nova com a vigência nova.**

**`Mov_Assinatura`** *(imutável)* — **evidência**: **`ID_Empresa`**, **`ID_Certificado`**, **`ID_Assinatura_Perfil`**, **`ID_Alvo_Assinatura`**, **`Hash_Conteudo_Assinado`** (SHA-256), **`Data_Hora`**, **`Resultado`**, **`Mensagem`**. **Serve de prova de qual perfil e qual certificado assinaram cada envio** e **de auditoria** quando uma regra mudar.

**Regras.** (1) **Sem perfil vigente para o alvo na data, o assinador recusa e avisa**; **nunca assina com padrão escondido.** (2) **O assinador não decide o conteúdo, só assina**; **a validação do conteúdo continua no módulo** (esquema, regras). (3) **A chave privada e a senha ficam no cofre**; **`Mov_Assinatura` guarda só o resumo (hash)**, nunca o conteúdo nem a chave. (4) **A assinatura por token ou cartão (A3) exige um agente no computador onde o dispositivo está** (**ponto aberto do desenho da transmissão**, abaixo). (5) **O provedor de assinatura e autorização do CT-e (PAA)** continua só **guardado** (`Cnpj_Provedor_Paa`): **o ERP não o implementa** (decisão já existente). (6) **A assinatura de contrato** (`Forma_Assinatura`) **não passa por aqui.**

## 6.3 Ponto aberto: A1 e A3

**Certificado A1 (arquivo)** é assinado **no servidor**, com a chave no cofre. **Certificado A3 (token ou cartão)** **não deixa a chave sair do dispositivo**: **assinar exige um agente local** ou **um HSM**. **O dicionário já registra o `Local_Guarda`** (`arquivo_em_cofre`, `token`, `cartao`, `hsm`, `nuvem`). **O desenho do agente (como o ERP em nuvem usa o token na máquina da empresa) fica para o desenho da transmissão** (documento 277, se você aprovar a Q276-3). **Pergunta que trava esse desenho: a Mlegate usa A1 ou A3 hoje?** (Pedido ao responsável; não bloqueia o resto.)

# 7. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q276-1** — RESPONDIDA em 04/12/2026 (D-N754: seguir a recomendação) | **Converter as ≥145 enumerações de código oficial em domínios com vigência: (a)** **todas de uma vez** no próximo «consolidar»; **(b)** **em ondas por módulo**, começando já pelas **da Folha e do eSocial que tenham mudança anunciada** (`Tipo_Jornada` e `Tempo_Parcial` **entram já**), **e as demais junto de cada rodada de desenho do módulo**; **(c)** só quando mudar | **(b).** **(a)** mexe em **mais de 145 campos de uma vez** sem o gerador de DDL (**perdido desde a revisão 66**) e **sem conferir cada lista com a fonte**. **(b) cumpre a sua regra** (nada fica travado **sem estar na fila**) **com conferência a cada onda**. **Cada onda é registrada num documento** (lista de campos, valores e vigências). **Se você quiser (a), faço; o custo é mais risco de erro nas listas.** |
| **Q276-2** — RESPONDIDA em 04/12/2026 (D-N754: seguir a recomendação) | **`Cad_Parametro_Vigente`** (genérica) **ao lado de `Cad_Calendario_Transicao`**: **(a)** **manter as duas** (o calendário tem 27 parâmetros e **chaves estrangeiras de movimentos fiscais**); **(b)** **unificar** o calendário dentro de `Cad_Parametro_Vigente` | **(a) por ora.** **O desenho das duas é o mesmo** (parâmetro, chave ou ano, tipo, valor, vigência), **então a unificação depois é mecânica** e **sem perda**; **fazer agora** mexe em **entidades fiscais já consolidadas**. |
| **Q276-3** — RESPONDIDA em 04/12/2026 (D-N754: seguir a recomendação) | **Serviço de assinatura único** (seção 6.2): **3 entidades** (`Cad_Assinatura_Perfil`, `Cad_Assinatura_Perfil_Alvo`, `Mov_Assinatura`) **e 5 domínios novos**, **perfis com vigência**, **nenhum módulo assina por conta própria** | **Aprovar.** **É o desenho do certificado e da assinatura** que a Q275-2 esperava. **A carga dos perfis fica provisória** até conferir com os manuais (pedido abaixo). |

**Pedido que não bloqueia:** **o Manual de Orientação do Desenvolvedor do eSocial** (e **os manuais de assinatura** dos documentos fiscais, da Reinf e dos arquivos SPED, se tiver): **eu li só esquemas e códigos abertos** e **os dois códigos abertos discordam no algoritmo do eSocial**. **Pergunta ao responsável de TI (não bloqueia):** **A1 ou A3** (seção 6.3).

# 8. O que fica comigo (sem pergunta)

1. **No «consolidar»:** **aplicar a Q275-1 (seção 5)**; **criar `Cad_Parametro_Vigente`** e o domínio `parametro_vigente`; **a carga inicial do que já está confirmado** (tempo parcial, datas da seção 4.2 e **listas do S-1000**, seção 4.3); **reescrever os textos datados** do documento 11 **citando parâmetros**.
2. **Entregar a lista completa** das 38 ocorrências de data escrita na regra e das 145 enumerações candidatas, **com a decisão de cada uma**.
3. **Varrer os documentos que ainda não li** (14 a 20, 22 e seguintes, 33 a 48 e as propostas 49 em diante), **que não consigo abrir aqui**, e **trazer o que mais estiver travado**.
4. **Conferir a carga dos perfis de assinatura** com o manual quando você mandar; **até lá, provisória** (SHA-1 e SHA-256 do eSocial **sem decidir**).
5. **Seguir a D-N751 (CNPJ com letras)** nos parâmetros e listas novos.
6. **Pendências já abertas:** motivo 43; carga de FPAS e terceiros; **regenerar o DDL e a auditoria** (gerador perdido desde a revisão 66; declarado).

# 9. Decisões

- **D-N752 (04/12/2026): tudo que tem validade é parâmetro com vigência; nada travado no código, no texto da regra ou em enumeração fixa; o que estiver travado muda (documento 276).** Alberto respondeu à **Q275-1** aprovando a inclusão dos **tipos de jornada 13 a 19** e **estabelecendo a regra permanente**. **Mecanismo:** listas de códigos em **`Cad_Classe_Sistema` com vigência por valor**; condições no **Motor de Regras** com vigência; valores, datas e limites em **`Cad_Parametro_Vigente`** (nova, genérica); **a vigência se compara com a data de referência do fato**; **sem linha vigente, a validação falha com ocorrência** (**nunca padrão escondido**). **`Tipo_Jornada` e `Tempo_Parcial` passam a domínios**; **as datas 23/11/2026, 01/12/2026 e 16/12/2026 e os limites 25, 30 e 26 horas saem do texto**; **a data de referência do S-2200 inclui a mudança de CPF**. **A conversão das demais enumerações de código oficial é feita em ondas (Q276-1).** **Nada aplicado; entra no próximo «consolidar».**
- **D-N753 (04/12/2026): assinatura digital num lugar único (documento 276; Q275-2).** Alberto pediu para **conferir se o assinador é o mesmo** em nota fiscal, eSocial, DeRE e outros e, se for, **deixá-lo num lugar único**. **Conferência:** **o certificado já é único** (`Cad_Certificado_Digital` e `_Uso`, documento 21); **o *como assinar* não está desenhado** e **os formatos diferem** (XML assinado, `.p7s`, mTLS); **as duas bibliotecas abertas discordam do algoritmo do eSocial (SHA-1 e SHA-256)**. **Proposta:** **um serviço de assinatura** com **3 entidades novas** e **perfis com vigência** (**Q276-3**). **A Q275-2 fica na opção (b)**; **a leitura do histórico pelo webservice abre depois da Q276-3.** **Nada aplicado.**

- **D-N755 (04/12/2026): toda jornada tem vigência de início e fim.** Alberto: «com relação a jornadas todas tem que ter vigencia inicio e fim com isto resolve isto». **A conferência do dicionário vale (vigência sem sobreposição; sem pergunta ao RH); a leitura da troca 3 a 6 por 13 a 19 e o aviso de fim de vigência estavam errados e foram corrigidos no D-N756 (documento 277).** **Nada aplicado.**
- **D-N754 (04/12/2026): Q276-1, Q276-2 e Q276-3 aprovadas.** Alberto: «Q276-1 a 3 seguir com a orientacao». **Aprovado para o próximo «consolidar»:** **(Q276-1 b)** conversão em ondas, com **`Tipo_Jornada` e `Tempo_Parcial` na primeira onda**; **(Q276-2 a)** **`Cad_Parametro_Vigente` nova e `Cad_Calendario_Transicao` mantida** (unificação possível depois, sem perda); **(Q276-3)** **serviço de assinatura único**: **`Cad_Assinatura_Perfil`, `Cad_Assinatura_Perfil_Alvo` e `Mov_Assinatura`** e **5 domínios** (`formato_assinatura`, `algoritmo_digest_assinatura`, `algoritmo_assinatura`, `canonicalizacao_assinatura`, `alvo_assinatura`), perfis com vigência, carga **provisória** até conferir com os manuais. **Efeito previsto no dicionário (a confirmar no «consolidar»): +4 entidades (`Cad_Parametro_Vigente` e as 3 de assinatura).** **Nada aplicado.**

# 10. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

# 11. Fontes e limites

- **Varredura por texto** nos **14 documentos do dicionário que consegui abrir** (01 a 13 e 21); **os outros ficam fora até eu poder abri-los** (item 3 da seção 8). **A contagem de 145 enumerações é heurística** (procura citação de código, tabela, esquema ou norma na descrição); **pode haver mais e pode haver falso positivo.**
- **A comparação SHA-1 e SHA-256** vem **só do código dos dois pacotes** (`assinatura.py` do `esociallib` e `Tools.php` e `Factory.php` do `sped-esocial`); **não li o Manual de Orientação do Desenvolvedor** e **não afirmo o algoritmo vigente**.
- **Os nomes dos tipos de jornada 13 a 19** são **meus**, do texto do esquema; **provisórios**.
- **A DeRE** aparece no dicionário como **modelo de documento fiscal** (`Cad_Modelo_Documento_Fiscal`), **mesmo cadastro dos demais**; **não vi o manual de assinatura dela**.

Próximos números: D-N756, contador C378 (a C377 está proposta no documento 274), documento 277 (leitura do histórico do eSocial pelo webservice, se a Q276-3 for aprovada), seções do doc 38 a partir de 1.59 (sem pergunta aberta de Alberto nos documentos 275 e 276), RM12 e Q270-11 (documento 270), Q274-2 (documento 274).
