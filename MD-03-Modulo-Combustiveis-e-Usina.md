# MD-03 Módulo Combustíveis e Usina (regime da CBS dos combustíveis, alíquota por unidade, programas de apoio e subvenção, carga da Portaria MF 3.074, Bloco 1 da EFD-ICMS/IPI e usina de açúcar e álcool): destino MD-03

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximos passos»** e, depois do MD-02, do MD-05 e do MD-06, entreguei o **MD-03**. Ele reúne os **cinco documentos** do plano para este assunto, **inteiros e sem alteração**: **170** (o desenho dos combustíveis: regime, alíquota específica por unidade, autorização da ANP), **171** (os programas de apoio aos combustíveis por período, **substituído em parte pelo 173**), **173** (a revisão do 171 com os textos oficiais: MPs, decretos e portaria), **194** (a conferência da carga contra a Portaria MF 3.074 e a Portaria Conjunta 14) e **218** (o Bloco 1 da EFD-ICMS/IPI: o livro de movimentação de combustíveis do posto e a produção da usina). **As decisões já estão no dicionário** (seção 3.2), **com uma exceção que o próprio desenho prevê**: as **5 entidades «de quem recebe a subvenção»** do 173 **não entraram**, porque você decidiu que entram só quando houver cliente (D-N68). **Nada foi aplicado ao dicionário agora** (revisão 74) e os documentos de origem **não mudaram**. O módulo é **parte do nº 31** do inventário (regimes setoriais); a outra parte (o setor automotivo) é o **MD-02**.*

*Este destino tem **1 volume** (os cinco documentos somam cerca de 263 KB).*

# 1. Resumo

É o **módulo do ramo de combustíveis**: tudo o que **só existe para quem produz, distribui, revende ou importa combustível**, e que **usa os motores** (apuração de CBS e IBS, EFD-ICMS/IPI, catálogo de parâmetros) **sem ser um motor**. Dos cinco documentos: **(1)** o **regime próprio da LC 214** (arts. 172 a 180) e do Decreto 12.955 (arts. 259 a 268 e 471 a 478): a CBS incide **uma única vez**, sobre a **quantidade** (litro, quilograma ou metro cúbico) por **alíquota específica em reais por unidade**, e quem compra para revender não toma crédito: o catálogo de regimes, o vínculo com os códigos da ANP e da NCM, a **alíquota por unidade** (com a carga das **8 linhas** da Portaria MF 3.074/2026) e a **autorização da ANP** do participante (170); **(2)** os **programas de apoio** por período (subvenções, descontos e equivalência a tributos das MPs 1.340, 1.349, 1.358, 1.363 e 1.391 e dos decretos), com o **valor por período**, o **repasse do distribuidor**, o **etanol hidratado** e o **imposto de exportação** (171, substituído em parte pelo 173); **(3)** a **conferência** da carga contra o texto oficial da Portaria MF 3.074 e da Portaria Conjunta MF/CGIBS 14 (194); e **(4)** o **Bloco 1 da EFD-ICMS/IPI** (o LMC do posto, com tanque, bomba, bico e lacre, e a produção diária da usina) (218).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Módulo**, **parte do nº 31** (regimes setoriais): **parcial, 75%** (desenho 85, regras 70, código 55), segundo o documento 246. O 246 lista, para o nº 31, os documentos 170, 173, 215, 216 e 218; **os percentuais não foram recalculados** por esta reunião |
| **Origens** | **5 documentos inteiros**: 170, 171, 173, 194 e 218 (cerca de 263 KB) |
| **No dicionário** | **Aplicado**, nas **revisões 31** (170 e 173, D-N477), **35 e 36** (a carga conferida no 194; D-N522 e D-N527) e **44** (218, D-N585) (seção 3.2). A seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao módulo** | **18**, com **257 campos** e **47 chaves estrangeiras** (medido na revisão 73; seção 3.1), em três grupos. **Mais 5 entidades desenhadas no 173 que não existem no dicionário** (seção 3.3) |
| **Perguntas em aberto para você** | **Nenhuma pergunta de desenho.** Ficam **pedidos de material** (os textos oficiais que faltam, na Q173-E3, e o Ajuste SINIEF 14/2025 e o 01/92, na Q218-8) e **perguntas à equipe** que só você ou a equipe respondem sobre os clientes (**Q170-E1 a E6, Q173-E1 a E6 e Q218-E1 a E9**, documento 38, seção 3); **nenhuma bloqueia o dicionário** (seção 4) |
| **Perguntas para o contador** | No documento 188: **parte 22** (218: o Ajuste SINIEF, a norma da ANP, perda e ganho, estoque de abertura, tanques interligados, bico e bomba, intervenção e outras) e **partes 4 e 6** (170, 173 e 194, incluindo a **C161** e a **C225**) |
| **Decisões** | Documento 14: **D-N470 a D-N477** (170, 171 e 173), **D-N520 a D-N523** (194) e **D-N581 a D-N585** (218), aplicadas nas D-N477, D-N522, D-N527 e D-N585 |
| **O que não está pronto** | **O lado de quem recebe a subvenção** (5 entidades, só quando houver cliente), **a lista dos textos oficiais que faltam** (Q173-E3), **o Ajuste SINIEF 14/2025 lido só em fonte não oficial**, **a validação do contador** de tudo, **o LMC como relatório da ANP** (sem entidade, Q218-17) e **o código e a tela** |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início, das tabelas-resumo, das seções «o que entra no consolidar», das perguntas e das fontes dos cinco documentos. **Não conferi linha a linha** as tabelas de campos, as 8 linhas de alíquota, as 70 linhas de carga dos programas nem os registros do Guia da EFD. **Vale o texto das origens** e, onde houve resposta sua depois, o documento 14.*

## 2.1 O regime, o catálogo, a alíquota e a autorização da ANP (documento 170)

O desenho acrescentou **4 entidades**: **`Cad_Combustivel_Regime`** (o catálogo dos incisos I a XI do art. 172 da LC 214, com 11 linhas; o inciso XII entra por cadastro; os incisos IX a XI só valem a partir de 01/01/2033), **`Cad_Combustivel_Produto_Vinculo`** (liga o regime ao código da ANP e à NCM, sem carga), **`Cad_Aliquota_Combustivel`** (a alíquota **específica por unidade**, com vigência, e a carga provisória da Portaria MF 3.074) e **`Cad_Participante_Autorizacao_Anp`** (a autorização da ANP do participante, exigida para a inscrição). O item da apuração **já guardava** `Forma_Tributacao = especifica_por_unidade`, `Quantidade_Tributada` e `Valor_Especifico_Unidade`, e a nota de saída **já levava** os campos de combustível do leiaute; entraram **três tipos de complemento** para os grupos monofásicos do leiaute, o limite do crédito do art. 267, § 4º, e o domínio `agente_cadeia_combustiveis`. **A alíquota de 2027 já saiu:** a Portaria MF 3.074 (09/10/2026) fixou a CBS por unidade para **oito combustíveis**, com efeito a partir do **91º dia da publicação (08/01/2027)**, e o Decreto 13.133 mudou os arts. 471 e 476; **o IBS dos combustíveis só entra em 2029**, então não há linha de IBS em 2027 e 2028.

## 2.2 A conferência da carga (documento 194)

O 194 conferiu a carga contra o **texto oficial** da Portaria MF 3.074 e da Portaria Conjunta MF/CGIBS 14 (02/10/2026): **os oito valores estão certos** e **nenhuma entidade nem campo novo é pedido**; a carga continua `provisorio` até o contador validar, mas deixa de ser «fonte secundária». **Achado:** o etanol (EAC e EHC) tem alíquota de R$ 0,1922 contra R$ 0,7925 da gasolina, razão de **24,25%**, **abaixo do piso de 40%** que a LC 214 (art. 175, § 1º) e o Decreto põem para os biocombustíveis; **o ERP não confere a faixa nas alíquotas oficiais** e a dúvida foi à Receita (pergunta 29; a resposta, D-N521). A janela de 01/01 a 07/01/2027 e o IBS do EAC e do B100 na mistura obrigatória (C225) vão ao contador.

## 2.3 Os programas de apoio por período (documentos 171 e 173)

Você alertou que **combustíveis podem ter subsídios por período, e nesse período a tributação é diferente**. O 171 desenhou o programa (por período e por papel do beneficiário) a partir de notícias; o **173 o revisou com os textos oficiais** e **substitui as listas de campos do 171** (o 171 «continua valendo no que não é alterado»). O desenho final tem **10 entidades**: **5 de parâmetro** (`Cad_Combustivel_Programa_Apoio`, 29 campos, com `Tipo_Apoio` de quatro valores; `Cad_Combustivel_Programa_Valor`, 18, com o papel do beneficiário; **`Cad_Combustivel_Programa_Periodo`**, 13, com os **45 períodos**; **`Cad_Combustivel_Programa_Tributo_Equivalente`**, 13, a MP 1.358 como subvenção equivalente a tributo; e **`Cad_Imposto_Exportacao_Aliquota`**, 15, o imposto de exportação) e **5 de quem recebe** (a adesão do participante ao programa, o item da nota, o requerimento e o pagamento, e a **entrada** e o **repasse** do distribuidor). Mais **2 valores novos** no domínio de agentes, 2 linhas novas em `Cad_Imposto` (a Cide-Combustíveis e a `IE`), o critério `adesao_programa_do_emitente` do Motor e uma **carga provisória de 70 linhas, só de texto oficial**, com **quatro leituras minhas** (fim do etanol em 15/10/2026, a MP 1.391, a MP 1.358 sem fim e o imposto de exportação de 50% até 31/12/2026).

**O que entrou e o que não entrou (D-N476, Q173-8):** **o que é parâmetro entrou** (as 5 de parâmetro); **o lado de quem recebe e o repasse do distribuidor só entram quando houver cliente** (D-N68), e **hoje não existem no dicionário**.

## 2.4 O Bloco 1 da EFD-ICMS/IPI e a usina (documento 218)

O Bloco 1 é o **Livro de Movimentação de Combustíveis (LMC) dentro da EFD-ICMS/IPI**: o posto informa, por dia e por produto, o estoque que tinha, o que recebeu, o que vendeu pelos contadores das bombas e o que mediu no tanque; a diferença entre o escritural e o medido é a **perda ou o ganho do dia**. A usina de açúcar e álcool tem um registro parecido, mais simples (1390 e 1391). O desenho: **9 entidades novas** (`Cad_Lmc_Tanque`, `Cad_Lmc_Bomba`, `Cad_Lmc_Bomba_Lacre` e `Cad_Lmc_Bico`; `Mov_Lmc_Tanque_Dia`, `Mov_Lmc_Bomba_Intervencao` e `Mov_Lmc_Bico_Leitura`; `Mov_Nota_Fiscal_Entrada_Item_Tanque`, o C171; e `Mov_Usina_Producao_Dia`) e **2 valores novos** no domínio `modulo_fiscal_opcional` (`efd_combustivel_lmc_1300` e `efd_usina_1390`, **nenhum ligado**; a empresa liga por filial, com vigência). **O dia é a unidade e o tanque é a menor peça:** só o tanque é gravado por dia, e o produto (1300) e os totais são somados na geração; o **volume de vendas vem do contador da bomba**, e o ERP **sugere** a leitura a partir das notas; a **intervenção do técnico quebra o dia em trechos** (uma linha por trecho); **tanques interligados viram um só** (o tanque representante). A cadeia usina, distribuidor, posto e grande consumidor (**papel derivado da autorização da ANP**, sem entidade nova para o distribuidor) e a **Resolução ANP 884/2022** (que revogou a Portaria DNC 26/1992) foram incorporadas nas versões 2 a 2.2. **A norma que pode ter tornado o bloco obrigatório** é o **Ajuste SINIEF 14/2025** (efeitos de 01/09/2025), lido **só em fonte não oficial**.

## 2.5 Regras que valem para o módulo inteiro

- **Provisório até o contador:** as cargas (as 8 linhas de alíquota, as 70 dos programas) e as leituras minhas estão **provisórias**; **a carga não foi executada num banco**.
- **O que decide o cálculo da CBS** (a base em quantidade a 20 °C, a alíquota por unidade, o crédito) é do **motor de apuração (MO-08)**; este módulo traz as **regras e os cadastros do ramo**.
- **O ramo é opcional:** o Bloco 1 só vale para quem tem posto ou usina, e o **lado de quem recebe a subvenção** só nasce quando houver cliente.
- **Fora do módulo:** a apuração da CBS e do IBS (MO-08), a EFD-ICMS/IPI como arquivo (MO-10) e as tabelas oficiais (MO-07).

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao módulo (medido na revisão 73)

O critério é meu: contei **as entidades que os documentos criam para o ramo de combustíveis e usina e que existem hoje no dicionário** (as 4 do 170, as 5 de parâmetro do 173 e as 9 do 218) **e que não foram contadas em outro destino**. **Fora da contagem:** **as entidades que o módulo só lê ou altera**, contadas em outro destino: no **MO-07**, `Cad_Produto_Anp`, `Cad_Produto_Servico_Dados_Produto`, `Cad_Imposto`, `Cad_Classe_Sistema` (os valores novos de `modulo_fiscal_opcional`), `Cad_Cclasstrib`, `Cad_Classificacao_Mercadoria`, `Cad_Unidade_Medida` e `Cad_Modelo_Documento_Fiscal`; no **MO-05**, as notas e os itens (`Mov_Nota_Fiscal_Saida_Item`, `Mov_Nota_Fiscal_Entrada_Item`) e `Mov_Apuracao_Tributo_Item` e o seu complemento; no **MO-08**, `Cad_NCM_Imposto_Seletivo` e `Cad_Participante_Qualificacao_Cbs`; no **MO-10**, `Cad_Efd_Codigo_Estadual` (a tabela 5.8 da usina), `Cad_Empresa_Modulo_Opcional` e `Mov_Nota_Fiscal_Saida_Item_Exportacao`; no **MO-11**, `Cad_Subvencao_Investimento`. **Citadas e sem destino de motor ou de outro módulo:** `Cad_Aliquota`, `Mov_Apuracao_Tef`, `Cad_Participante`, `Cad_Filial`, `Cad_Local_Estoque` e `Mov_Ordem_Producao`. **Desenhadas e que não existem no dicionário (só entram com cliente, D-N68):** `Cad_Participante_Adesao_Programa`, `Mov_Combustivel_Subvencao_Item`, `Mov_Combustivel_Subvencao_Requerimento`, `Mov_Combustivel_Subvencao_Entrada_Item` e `Mov_Combustivel_Subvencao_Repasse_Item`. **Não contei** as linhas de carga (as 8 de alíquota, as 70 dos programas, as 11 de regime), **nem** as regras e os avisos do Motor. 

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Regime, catálogo, alíquota por unidade e autorização da ANP (documento 170) | 4 | 62 | 15 |
| B. Programas de apoio por período, valor, tributo equivalente e imposto de exportação (documentos 171 e 173) | 5 | 88 | 14 |
| C. Bloco 1 da EFD-ICMS/IPI (LMC do posto) e produção da usina (documento 218) | 9 | 107 | 18 |
| **Total** | **18** | **257** | **47** |

**Entidades por grupo.** **A.** `Cad_Combustivel_Regime`, `Cad_Combustivel_Produto_Vinculo`, `Cad_Aliquota_Combustivel`, `Cad_Participante_Autorizacao_Anp`. **B.** `Cad_Combustivel_Programa_Apoio`, `Cad_Combustivel_Programa_Valor`, `Cad_Combustivel_Programa_Periodo`, `Cad_Combustivel_Programa_Tributo_Equivalente`, `Cad_Imposto_Exportacao_Aliquota`. **C.** `Cad_Lmc_Tanque`, `Cad_Lmc_Bomba`, `Cad_Lmc_Bomba_Lacre`, `Cad_Lmc_Bico`, `Mov_Lmc_Tanque_Dia`, `Mov_Lmc_Bomba_Intervencao`, `Mov_Lmc_Bico_Leitura`, `Mov_Nota_Fiscal_Entrada_Item_Tanque`, `Mov_Usina_Producao_Dia`.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| **O regime, o catálogo, a alíquota e a autorização da ANP** (4 entidades e 60 campos; 2 entidades alteradas) (170) | **31** (documento 174) | D-N470, D-N471 (Q170-1 a Q170-10) e D-N477 |
| **Os programas de apoio, por período** (as 5 de parâmetro; o 171 substituído pelo 173) (171 e 173) | **31** (documento 174) | D-N472, D-N473, D-N475, D-N476 (Q171-1 a Q171-8, Q173-1 a Q173-11) e D-N477 |
| **A carga conferida contra o texto oficial** (só texto: a observação da carga das 8 linhas) (194) | **36** (documento 197; a revisão 35 deixou o 194 de fora) | D-N520, D-N521, D-N523 (Q194-1, Q194-3, Q194-4 e Q194-5 «sim») e D-N527 |
| **O Bloco 1 da EFD-ICMS/IPI e a usina** (9 entidades e 107 campos; 2 valores de `modulo_fiscal_opcional`) (218) | **44** (documento 219) | D-N581 (Q218-1 a Q218-17) e D-N585 |

*Leitura minha:* a coluna das revisões e das decisões vem do registro das consolidações no documento 14. **Conferi no dicionário** que existem hoje as **18 entidades** da seção 3.1 e que **as 5 do lado de quem recebe não existem** (nem `Cad_Participante_Adesao_Programa` nem `Mov_Combustivel_Subvencao_*`). **Não conferi** campo a campo, nem as cargas, que são **arquivos**.

## 3.3 O que não está no dicionário

- **O lado de quem recebe a subvenção** (`Cad_Participante_Adesao_Programa`, `Mov_Combustivel_Subvencao_Item`, `Mov_Combustivel_Subvencao_Requerimento`, `Mov_Combustivel_Subvencao_Entrada_Item` e `Mov_Combustivel_Subvencao_Repasse_Item`, **66 campos** no 173): **só entra quando houver cliente** (D-N68, Q173-8). **Pergunta à equipe** (Q173-E2): algum cliente ou fornecedor da Mlegate é produtor, refinaria, importador ou distribuidor de diesel, GLP ou etanol?
- **Os textos oficiais que faltam** (Q173-E3): a Portaria MF 2.813 e a prorrogação de 26/10/2026, o ato do Ministro da MP 1.358, os atos da ANP (adesão, períodos e planilha da MP 1.391 e do etanol), a LC 235, o Decreto 13.116 e os Decretos 12.883, 12.942, 12.974 e 12.992 em arquivo próprio.
- **O Ajuste SINIEF 14/2025 e o 01/92:** lidos só em fonte não oficial (Q218-8); **sem pressa**, só conferem o que li.
- **A folha do LMC da ANP** (campos 1 a 13 do Anexo da Resolução 884) como **relatório** dos mesmos dados, **sem entidade nova** (Q218-17).
- **A fórmula da perda e do ganho** e o estoque do início do dia: o Guia não os dá; a leitura é **minha** e vai ao contador (C337, C338, C342 e C348).
- **A validação do contador** de qualquer carga e o **código e a tela**: o módulo tem **desenho e dicionário**, sem protótipo.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você ou com a equipe (documento 38, seção 3; nenhuma bloqueia o dicionário):**

| Nº | Assunto | Recomendação |
|---|---|---|
| **Q173-E3** | Mandar os textos oficiais que faltam (a lista da seção 3.3) | **Enviar, sem pressa**: só travam a carga dos programas, e a carga já sai de texto oficial |
| **Q218-8** | Mandar o Ajuste SINIEF 14/2025 e o 01/92 (CONFAZ ou Diário Oficial) | **Enviar, sem pressa**: só conferem o que li |
| **Q170-E1 a E6, Q173-E1 a E6 e Q218-E1 a E9** | Perguntas de conferência com a equipe e sobre os clientes (se há posto ou usina, como chegam as leituras e a medição dos tanques, se o distribuidor envia dados à ANP, se o contas a receber tem título de subvenção, entre outras) | **Responder quando houver caso real**: o ramo é opcional e o dicionário já cobre o que está aprovado |

*Todas as perguntas de desenho dos cinco documentos foram **respondidas** (Q170-1 a Q170-10, Q171-1 a Q171-8, Q173-1 a Q173-11, Q194-1, Q194-3, Q194-4 e Q194-5, e Q218-1 a Q218-17); não há resposta pendente do tipo «aprovar o desenho».*

**Do contador (só no 188; sem bloqueio):** a **parte 22** (218), as **partes 4 e 6** (170, 173 e 194), com destaque para a **C161** (a contagem do 91º dia: 07/01 ou 08/01/2027) e a **C225** (o IBS do etanol e do B100 fora da mistura obrigatória). **Enquanto isso, o ERP avisa e usa o padrão visível.**

# 5. Fontes e limites

**Fontes:** os cinco documentos, que se apoiam na LC 214 (arts. 172 a 180) e na LC 227, no Decreto 12.955 (arts. 259 a 268 e 471 a 478) e no Decreto 13.133, na **Portaria MF 3.074/2026** e na **Portaria Conjunta MF/CGIBS 14/2026** (lidas no texto oficial pelo 194), nas **MPs 1.340, 1.349, 1.358, 1.363 e 1.391** e nos Decretos 12.878, 12.930 e 12.995 e na Portaria MF 2.946 (o 173), no **Guia Prático da EFD-ICMS/IPI 3.2.4** (30/07/2026; registros 1300 a 1391 e C171), na **Resolução ANP 884/2022** (Diário Oficial) e na **Cartilha do Posto Revendedor da ANP** (7ª edição, maio de 2026). **Limites que os próprios documentos declaram:** o 170 leu **só notícias e quadros de sites** sobre a Portaria 3.074 (o 194 leu depois o texto oficial); o 173 diz que **faltam** os textos da Q173-E3; o 218 leu o **Ajuste SINIEF 14/2025 só em fonte não oficial** e tem **três pontos em que o Guia se contradiz ou não dá a fórmula**, lidos de um jeito meu; e **nada passou por validação do contador**. **Limites desta reunião:** li o início, as tabelas-resumo, as seções de consolidação e as perguntas dos cinco documentos, **mas não conferi linha a linha** as tabelas de campos, as cargas nem os registros do Guia; **a contagem do módulo** (seção 3.1) é do dicionário, **por nome de entidade**, e o critério é meu; os percentuais do inventário **não foram recalculados**; **as revisões e as decisões** da seção 3.2 vêm do documento 14. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Cinco origens inteiras (170, 171, 173, 194 e 218), com pedidos de material e perguntas à equipe que não bloqueiam; as decisões estão no 14 e entraram nas revisões 31, 36 e 44; as 5 entidades do lado de quem recebe a subvenção seguem fora do dicionário até haver cliente; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 170

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho dos combustíveis: catálogo, alíquota específica por unidade e regime monofásico da CBS — Documento 170

*Responde à Q140-7 (`Cad_Aliquota_Combustivel`: "Desenhar", 04/11/2026) e à Q150-11 (combustíveis é desenho próprio). Parte dos textos que você reenviou (LC 214 com a LC 227 e Decreto 12.955, Q161-4) e da pesquisa de hoje sobre a alíquota de 2027. **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar", junto com os documentos 157 e 150, que você aprovou com "Sim" em todas as perguntas.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

Os combustíveis têm regime próprio na LC 214 (arts. 172 a 180) e no Decreto 12.955 (arts. 259 a 268 e 471 a 478): a CBS incide **uma única vez**, sobre a **quantidade** (litro, quilograma ou metro cúbico), por **alíquota específica em reais por unidade**, e quem compra para revender não toma crédito. Antes de desenhar, conferi o que o dicionário já tem. **Tem mais do que parecia**: o item da apuração já guarda `Forma_Tributacao = especifica_por_unidade`, `Quantidade_Tributada` e `Valor_Especifico_Unidade`; a nota de saída já leva os campos de combustível do leiaute; o `Cad_Cclasstrib` já tem os indicadores dos grupos monofásicos; `Credito_Vedado_Adquirente` já existe. Falta o que a lei trata como parâmetro: **o catálogo dos combustíveis, a tabela de alíquotas por unidade, o vínculo com os códigos da ANP e da NCM, a autorização da ANP e o limite do crédito**.

O desenho acrescenta **4 entidades novas (60 campos)**, altera **2 existentes** (3 campos novos e 3 valores novos em uma enumeração) e cria 2 grupos de valores de domínio (seção 10). As três tabelas de parâmetro ficam nos Motores Transversais (ao lado de `Cad_Aliquota` e `Cad_Produto_Anp`) e a autorização do participante, na Contabilidade & Fiscal.

| Peça | O que a lei diz | O que o dicionário já tinha | O que este documento acrescenta |
|---|---|---|---|
| **Catálogo** (LC, art. 172; Decreto, art. 259) | 12 incisos; IX a XI adiados para 01/01/2033 | Só `Cad_Produto_Anp` (código da ANP) | `Cad_Combustivel_Regime` e o vínculo com ANP e NCM (`Cad_Combustivel_Produto_Vinculo`) |
| **Alíquota** (LC, arts. 174 e 175; Decreto, arts. 471 a 478) | Específica por unidade, uniforme, divulgada por ato, majoração só depois de 90 dias | `Cad_Aliquota` (só percentual) | `Cad_Aliquota_Combustivel` com a carga provisória da Portaria MF nº 3.074/2026 |
| **Apuração** (LC, art. 173; Decreto, art. 260) | Base = quantidade a 20 °C × alíquota | Item com forma de tributação específica, quantidade e valor por unidade | Três tipos de complemento para os grupos monofásicos do leiaute e o limite do crédito (art. 267, § 4º) |
| **Quem participa** (LC, arts. 176 e 180; Decreto, arts. 263 e 268) | Contribuintes por tipo de agente; inscrição exige autorização da ANP | `Cad_Participante_Qualificacao_Cbs` | `Cad_Participante_Autorizacao_Anp` e o domínio `agente_cadeia_combustiveis` |

**Seis achados que você precisa ler.**

1. **A alíquota de 2027 já saiu.** A Portaria MF nº 3.074, de 09/10/2026, fixou a CBS por unidade para oito combustíveis, com efeito a partir do 91º dia da publicação (**08/01/2027**), e o Decreto 13.133, da mesma data, mudou os arts. 471 e 476 e revogou o 477. **Só li notícias e quadros de sites; o texto da portaria eu não li.** A carga sai provisória e pergunto na Q170-9 se você manda o texto.
2. **Há uma janela sem alíquota: 01/01/2027 a 07/01/2027.** A LC exige 90 dias entre a publicação e a majoração (art. 174, II). O ERP não deixa valor escondido: nesses sete dias a consulta não acha linha e o ERP avisa. O que vale na janela é decisão do contador (Q170-C1).
3. **O gás natural processado, o biometano e o GNV só entram em 01/01/2033.** Quem adia é o Decreto (art. 259, § 4º); a LC (art. 172, § 3º) só autoriza adiar por ato conjunto do CGIBS e do Poder Executivo. Marquei `Origem_Regra = decreto` na carga e pergunto ao contador se o decreto basta (Q170-C2).
4. **O leiaute da nota já tem os grupos monofásicos** (gMonoPadrao, gMonoReten e gMonoRet no TMonofasia do XSD da NT 2026.004). Os valores são quantidade, alíquota por unidade e valor do tributo: cabem no complemento da apuração que já existe, com **três valores novos em `Tipo_Complemento` e dois campos**. Nenhuma tabela nova por grupo.
5. **Não dá para conferir a faixa de 40% a 90% dos biocombustíveis só com os números da portaria.** A razão bruta da CBS é 24,25% (EAC sobre gasolina) e 42,11% (B100 sobre diesel); a lei manda considerar a equivalência energética (art. 175, § 2º, I), cujo fator não li em lugar nenhum. Criei o campo do fator, vazio, e a conferência só roda quando ele existir.
6. **O texto de `Quantidade` e de `Valor_Especifico_Unidade` do complemento diz "diferido" (qBCMonoDif e adRemICMSDif).** Ao reaproveitar os campos para os grupos monofásicos, o texto precisa dizer isso; entra em "Textos que a consolidação corrige" (seção 11).

## 2. Regras que segui

Valem as dos documentos 156, 157 e 150 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória com `Situacao_Dado = provisorio` até o contador validar; o ERP avisa e nunca bloqueia; "O ERP só registra"; nomes em português com sublinhado). Mais estas:

1. **Cito sempre "LC, art. X" e "Decreto, art. Y".** A numeração do Decreto não é a da LC: LC, arts. 172 a 180 = Decreto, arts. 259 a 268; LC, arts. 174 e 175 = Decreto, arts. 471 a 478.
2. **Só desenho o que o cliente usa ou o que a nota já exige** (D-N68). A ponta do produtor (retenção do EAC na gasolina A e mistura a mais ou a menos) fica em **esboço** na seção 9, sem entidade, até você dizer que há cliente (Q170-8).
3. **O que o leiaute já leva não vira campo novo.** Os grupos monofásicos reaproveitam o complemento (seção 7).
4. **Valor derivado não se guarda.** Os totais do item (vTotIBSMonoItem, vTotCBSMonoItem) são soma; o ERP não os guarda. Guardo só o limite do crédito (`Valor_Limite_Credito`), porque a tabela de alíquotas pode ser corrigida depois e a conta precisa dar o mesmo resultado.
5. **A alíquota percentual e a específica não se misturam.** `Cad_Aliquota` continua só com percentual; a específica por unidade vive em `Cad_Aliquota_Combustivel`.
6. **Uma leitura minha é sempre dita como minha** e vai ao contador.

## 3. O que os textos pedem

**Incidência.** A CBS incide uma única vez, qualquer que seja a finalidade, sobre 12 incisos (Decreto, art. 259): gasolina e correntes, EAC, óleo diesel e correntes, B100, GLP (inclusive GLGN), EHC, QAV, óleo combustível, gás natural processado, biometano, GNV e "outros combustíveis especificados e autorizados pela ANP", que o ato conjunto relacionar (inciso XII). A incidência é no fornecimento pelos contribuintes do art. 263 ou na importação (§ 1º). O § 4º posterga para 01/01/2033 os incisos IX, X e XI.

**Base.** A quantidade de combustível na unidade própria (Decreto, art. 260, §§ 1º e 3º): litro para gasolina, EAC, diesel, B100, EHC e QAV; quilograma para GLP e óleo combustível; metro cúbico para gás natural processado, biometano e GNV. O líquido por volume é convertido a **20 °C** (§ 2º). O ato do inciso XII especifica a unidade de cada combustível que relacionar (§ 4º). A nota sai com a unidade da seção (art. 261, § 2º) e o cálculo considera os códigos da **ANP e da NCM/SH** (art. 261, § 1º).

**Alíquota.** Uniforme no País, específica por unidade, diferenciada por produto (LC, art. 174, I); reajustada no ano anterior ao da vigência, com anterioridade nonagesimal para a majoração (II); divulgada pelo Ministro da Fazenda quanto à CBS (Decreto, art. 471, III, com a redação do Decreto 13.133) e pelo Comitê Gestor quanto ao IBS. A CBS de 2027 não pode passar da carga dos tributos federais extintos, calculada pelas regras do art. 474 do Decreto (LC, art. 174, §§ 1º e 2º); o IBS entra só em 2029, em degraus de 10%, 20%, 30%, 40% e 100% da carga (§ 4º). Os biocombustíveis têm alíquota **entre 40% e 90%** da do fóssil comparado (LC, art. 175, § 1º; Decreto, art. 476), os pares do art. 472, parágrafo único: gasolina com EAC, gasolina C com EHC e diesel com B100. O EHC tem ainda um diferencial mínimo (LC, art. 175, §§ 3º a 5º; Decreto, art. 478), e o Executivo pode reduzir a do B100 feito com matéria-prima da agricultura familiar (§ 6º).

**Sujeição passiva.** São contribuintes o produtor nacional de biocombustíveis, a refinaria e suas bases, a CPQ, a UPGN, o formulador, o importador (inclusive o distribuidor quando importa) e o agente produtor autorizado pela ANP e pelo CGIBS (Decreto, art. 263; LC, art. 176). O adquirente é solidariamente responsável, salvo se a liquidação tiver split payment (art. 264, § 1º, I).

**Crédito.** Fica vedado nas aquisições para distribuição, comercialização ou revenda (art. 267). O contribuinte do regime regular aproveita o crédito nos demais casos, e o exportador o mantém (§§ 1º e 2º). Os documentos fiscais da cadeia trazem a CBS recolhida antecipadamente, em reais por unidade (§ 3º), e o crédito fica **limitado à quantidade vezes a alíquota vigente na data da incidência monofásica** (§ 4º).

**Cadastro.** Todos os participantes da cadeia se inscrevem no cadastro único, e a inscrição exige **autorização da ANP** (art. 268, § 1º); a inscrição pode ser suspensa por ato conjunto da RFB e do CGIBS (§ 2º).

## 4. O que o dicionário já tem e o que falta

| Peça | O que faz | O que falta |
|---|---|---|
| `Cad_Produto_Anp` | O código COD_COMB da ANP, com vigência | Ligar o código ao combustível do regime |
| `Cad_Produto_Servico_Dados_Produto.ID_Produto_Anp` | O produto aponta para a ANP | Nada; o vínculo parte daqui |
| `Mov_Nota_Fiscal_Saida_Item` (`Combustivel_Codigo_Anp`, `Combustivel_Quantidade_Temperatura_Ambiente` e os demais campos `Combustivel_*`) | O que a nota exige do item de combustível | Nada |
| `Mov_Apuracao_Tributo_Item` | `Forma_Tributacao` com `especifica_por_unidade`, `Quantidade_Tributada`, `Valor_Especifico_Unidade`, `Credito_Vedado_Adquirente`, `Gera_Credito` | De onde veio a alíquota específica (auditoria) |
| `Mov_Apuracao_Tributo_Item_Complemento` | 16 tipos de complemento da nota (diferimento, transferência de crédito, ajustes e outros) | Os três grupos monofásicos; o limite do crédito |
| `Cad_Cst.Indicador_Tributacao_Monofasica` e `Cad_Cclasstrib.Indicador_Mono_Padrao`, `_Reten`, `_Ret` e `_Dif` | Quais grupos o código de tributação exige | Nada |
| `Cad_Participante_Qualificacao_Cbs` | A qualificação do participante perante a CBS (30 tipos, `Numero_Comprovante`, `Data_Validade`) | Número e situação da autorização da ANP e vários tipos de agente por participante |
| `Cad_Motor_Regra` e filhos | Escolhem o cClassTrib por critérios | Três critérios novos (seção 10) |
| `Cad_Aliquota` | Percentual com vigência por tributo e ente | Nada: a específica não cabe aqui |

## 5. Catálogo: `Cad_Combustivel_Regime`

O catálogo é a lista do art. 259, com a unidade da base, o início do regime e, nos biocombustíveis, o fóssil comparado e a faixa. Uma linha por combustível, com vigência: o ato do inciso XII entra por cadastro, sem mexer no código. A carga tem 11 linhas (incisos I a XI; Anexo A.1).

Por que o fóssil comparado é campo e não regra no código: o par vem do art. 472, parágrafo único, I, e muda se o ato mudar. A gasolina é uma linha só (inciso I, "gasolina e suas correntes"); o Decreto compara o EAC com a gasolina A e o EHC com a gasolina C, e essa distinção vive no produto e na nota, não no catálogo (Q170-C3).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Regime` | identificador | --- |
| `ID_Combustivel_Regime_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Combustivel_Regime_Versao). ID_Combustivel_Regime é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `Codigo` | código (até 30) --- identidade | Por exemplo `GASOLINA`, `OLEO_DIESEL`, `EAC`, `EHC`, `B100`, `GLP`, `QAV`, `OLEO_COMBUSTIVEL`, `GAS_NATURAL_PROCESSADO`, `BIOMETANO`, `GNV`. |
| `Descricao` | texto | O nome do combustível como o art. 259 o escreve. |
| `Inciso_Art_259` | código (até 4) | O inciso do art. 259 do Decreto (I a XII); o mesmo do art. 172 da LC. |
| `ID_Unidade_Medida` | referência (Cad_Unidade_Medida) | A unidade da base de cálculo: litro, quilograma ou metro cúbico (Decreto, art. 260, § 3º). O documento fiscal sai com ela (art. 261, § 2º). |
| `Origem_Combustivel` | enumeração {fossil, biocombustivel} | Decide se a faixa de 40% a 90% se aplica. |
| `ID_Combustivel_Fossil_Comparado` | referência (Cad_Combustivel_Regime), opcional | Só no biocombustível: o fóssil com que se compara (EAC com a gasolina, EHC com a gasolina e B100 com o diesel; Decreto, art. 472, parágrafo único, I). |
| `Percentual_Minimo_Sobre_Fossil` | número, opcional | 40 nos biocombustíveis (LC, art. 175, § 1º; Decreto, art. 476). |
| `Percentual_Maximo_Sobre_Fossil` | número, opcional | 90 nos biocombustíveis. |
| `Fator_Equivalencia_Energetica` | número, opcional | O fator de equivalência energética contra o fóssil comparado (LC, art. 175, § 2º, I). Vazio até o ato dizer qual; sem ele o ERP não confere a faixa (Q170-C2). |
| `Inicio_Regime` | data | Quando o regime específico passa a valer para o combustível: 01/01/2027 nos oito primeiros e 01/01/2033 no gás natural processado, no biometano e no GNV (Decreto, art. 259, § 4º). |
| `Origem_Regra` | enumeração {lei, decreto, ato_conjunto} | `decreto` no início de 2033 (a LC, art. 172, § 3º, só permite adiar por ato conjunto do CGIBS e do Poder Executivo). |
| `Fundamento_Legal` | texto | LC, art. 172 e Decreto, art. 259. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

## 6. Vínculo com a ANP e a NCM: `Cad_Combustivel_Produto_Vinculo`

O Decreto manda considerar "os códigos da ANP e da NCM/SH" no cálculo (art. 261, § 1º). O ERP descobre o combustível do item por esta ordem: (1) o `Combustivel_Codigo_Anp` da nota, que leva a `Cad_Produto_Anp`; (2) o `ID_Produto_Anp` do cadastro do produto; (3) a NCM do produto, de qualquer nível, valendo para os descendentes. O vínculo guarda **um dos dois** (ANP ou NCM) por linha, com vigência. A carga fica **vazia**: depende da tabela da ANP carregada e da conferência do contador (Q170-C4). Sem vínculo, o item de combustível cai no regime geral com aviso, como em D-N427.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Produto_Vinculo` | identificador | --- |
| `ID_Combustivel_Produto_Vinculo_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Combustivel_Produto_Vinculo_Versao). ID_Combustivel_Produto_Vinculo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Combustivel_Regime` | referência (Cad_Combustivel_Regime) --- identidade | O combustível do regime. |
| `ID_Produto_Anp` | referência (Cad_Produto_Anp), opcional --- identidade | O produto da ANP (COD_COMB). Pelo menos um entre este e a NCM. |
| `ID_Classificacao_Mercadoria` | referência (Cad_Classificacao_Mercadoria), opcional --- identidade | A NCM, de qualquer nível (vale para os descendentes). |
| `Observacao` | texto, opcional | --- |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

## 7. Alíquota específica: `Cad_Aliquota_Combustivel`

A tabela guarda a alíquota **em reais por unidade**, por combustível, tributo e ente, com vigência. O que separa esta tabela de `Cad_Aliquota`: a unidade (a do combustível, não percentual), a divulgação por ato (`Ato_Divulgacao` e `Data_Publicacao`) e a ressalva do que a portaria deixa de fora (GLP de uso doméstico até 13 kg; B100 de agricultura familiar, LC, art. 175, § 6º). **O que fica de fora não tem alíquota aqui**: quem decide é o Motor pelo cClassTrib, e o ERP não inventa um valor (Q170-C5).

**Avisos, nunca bloqueios.** (1) Se `Vigencia_Inicio` fica antes do 91º dia da `Data_Publicacao`, o ERP avisa que a majoração não pode ter efeito ainda (LC, art. 174, II). (2) Se o item é de combustível e a consulta não acha linha vigente na data da operação, o ERP avisa e o item fica com `Status = pendente_decisao`. (3) Para o biocombustível, se houver `Fator_Equivalencia_Energetica`, o ERP compara a alíquota com a do fóssil comparado e avisa quando sai da faixa; sem o fator, não compara.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Aliquota_Combustivel` | identificador | --- |
| `ID_Aliquota_Combustivel_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Aliquota_Combustivel_Versao). ID_Aliquota_Combustivel é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Combustivel_Regime` | referência (Cad_Combustivel_Regime) --- identidade | O combustível. |
| `ID_Imposto` | referência (Cad_Imposto) --- identidade | CBS ou IBS. |
| `Ente_Competente` | enumeração {uniao, estado, municipio} --- identidade | `uniao` na CBS; no IBS, as partes estadual e municipal, distribuídas pelas alíquotas de referência (LC, art. 174, § 10). |
| `Valor_Aliquota_Por_Unidade` | número | Reais por unidade de medida do combustível, com quatro casas (a mesma precisão do `adRem` do leiaute). |
| `ID_Natureza_Aliquota` | referência (Cad_Classe_Sistema, domínio = natureza_aliquota) | Efetiva ou de teste, como em `Cad_Aliquota`. |
| `Ressalva_Aplicacao` | enumeração {nenhuma, exceto_glp_uso_domestico_ate_13kg, exceto_biodiesel_agricultura_familiar} | O que a portaria deixa de fora da alíquota da linha. O que fica de fora não tem alíquota aqui: o Motor decide pelo cClassTrib (Q170-C3). |
| `Ato_Divulgacao` | texto | O ato que divulga a alíquota, por exemplo "Portaria MF nº 3.074, de 09/10/2026". |
| `Data_Publicacao` | data | A publicação do ato. A majoração só vale depois da anterioridade nonagesimal (LC, art. 174, II): se `Vigencia_Inicio` fica antes do 91º dia da publicação, o ERP avisa; não bloqueia. |
| `Origem_Valor` | enumeração {ato_ministro, ato_cgibs, calculo_provisorio} | Quem fixou o valor. `calculo_provisorio` é para a linha que o usuário preenche antes do ato. |
| `Fundamento_Legal` | texto | LC, arts. 174 e 175; Decreto, arts. 471 a 478. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

**Exemplo calculado** (alíquotas provisórias da Portaria MF nº 3.074/2026; as quantidades são minhas):

| Operação | Quantidade | Alíquota por unidade | CBS |
|---|---|---|---|
| Gasolina | 10.000 l | 0,7925 | 7.925,00 |
| Óleo diesel | 20.000 l | 0,3515 | 7.030,00 |
| GLP | 5.000 kg | 0,1677 | 838,50 |
| Óleo combustível | 3.000 kg | 0,3403 | 1.020,90 |
| **Total** | | | **16.814,40** |

**A janela de 01/01 a 07/01/2027.** Publicação em 09/10/2026 mais 90 dias é 07/01/2027, e o efeito começa no 91º dia, 08/01/2027. Uma linha com `Vigencia_Inicio` em 01/01/2027 dispara o aviso do item (1); com 08/01/2027, não. Nos sete dias de 01/01 a 07/01 a consulta não acha linha e o item fica pendente (Q170-C1).

**Faixa dos biocombustíveis.** Com os valores da portaria, EAC sobre gasolina dá 0,1922 ÷ 0,7925 = 24,25% e B100 sobre diesel dá 0,1480 ÷ 0,3515 = 42,11%. A razão bruta do EAC fica abaixo de 40%, mas a lei manda comparar com a equivalência energética (LC, art. 175, § 2º, I): **a razão bruta não prova que a alíquota está fora da faixa**, e o ERP não conclui nada sem o fator (Q170-C6).

## 8. Apuração monofásica no complemento

O leiaute da nota tem três grupos que importam ao ERP: **gMonoPadrao** (a tributação monofásica própria do emitente), **gMonoReten** (a retenção do tributo de um terceiro, como o EAC misturado na gasolina A) e **gMonoRet** (o tributo recolhido anteriormente, que o adquirente lê na nota de entrada). Cada um traz quantidade, alíquota por unidade e valor do IBS ou da CBS. O dicionário já tem o complemento com o mesmo desenho (`Quantidade`, `Valor_Especifico_Unidade`, `Valor`), usado pelo diferimento. **O desenho reaproveita:** uma linha de complemento por item e tributo, com o tipo dizendo o grupo.

**`Mov_Apuracao_Tributo_Item_Complemento`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| Valor novo em `Tipo_Complemento` | `monofasia_padrao`, `monofasia_retencao` e `monofasia_retida_anteriormente` | Os grupos gMonoPadrao, gMonoReten e gMonoRet do leiaute. Cada linha de apuração (item e tributo) tem o seu: `Quantidade` guarda o qBCMono, `Valor_Especifico_Unidade` guarda o adRem e `Valor` guarda o valor do IBS ou da CBS monofásica. Nenhum campo novo para isso. O diferimento (gMonoDif) já tem o tipo `diferimento`. |
| `Data_Incidencia_Monofasica` | data, opcional | Só em `monofasia_retida_anteriormente`: o dia em que o fornecedor da cadeia recolheu a CBS. É com a alíquota desta data que se mede o limite do crédito (Decreto, art. 267, § 4º). Provisório (Q170-C4). |
| `Valor_Limite_Credito` | número, opcional | Só em `monofasia_retida_anteriormente`: a quantidade vezes a alíquota específica vigente em `Data_Incidencia_Monofasica`. Guardado porque a tabela de alíquotas pode ser corrigida depois. O crédito não passa dele; passando, o ERP avisa. |

**`Mov_Apuracao_Tributo_Item`**

| Campo ou valor | Tipo | Descrição |
|---|---|---|
| `ID_Aliquota_Combustivel` | referência (Cad_Aliquota_Combustivel), opcional | Só na tributação monofásica: a linha e a versão da alíquota específica aplicada, para a auditoria. A `Aliquota_Nominal` do item continua sendo a percentual; no regime monofásico vale `Valor_Especifico_Unidade`. |

| Grupo do leiaute | `Tipo_Complemento` | `Quantidade` | `Valor_Especifico_Unidade` | `Valor` |
|---|---|---|---|---|
| gMonoPadrao | `monofasia_padrao` | qBCMono | adRemIBS ou adRemCBS | vIBSMono ou vCBSMono |
| gMonoReten | `monofasia_retencao` | qBCMonoReten | adRemIBSReten ou adRemCBSReten | vIBSMonoReten ou vCBSMonoReten |
| gMonoRet | `monofasia_retida_anteriormente` | qBCMonoRet | adRemIBSRet ou adRemCBSRet | vIBSMonoRet ou vCBSMonoRet |

**A conta do crédito (Decreto, art. 267, § 4º).** O adquirente do regime regular que usa o combustível (por exemplo, uma transportadora com diesel para a frota) lê na nota o gMonoRet. O crédito é o valor da nota, **limitado à quantidade vezes a alíquota vigente na data da incidência**. O ERP calcula o limite com a linha de `Cad_Aliquota_Combustivel` vigente em `Data_Incidencia_Monofasica`, guarda o resultado em `Valor_Limite_Credito` e avisa se o valor da nota o excede.

*Exemplo calculado:* 5.000 l de diesel; a nota traz CBS recolhida de 1.800,00; a alíquota vigente na incidência era 0,3515. Limite = 5.000 × 0,3515 = **1.757,50**; o crédito é 1.757,50 e o ERP avisa que a nota excede o limite em 42,50. Se a tabela for corrigida depois (por exemplo, para 0,3600 hipotético), o limite guardado continua 1.757,50, porque a data da incidência não mudou; a nova alíquota entra por versão e vale só para as operações seguintes.

**Quem não toma crédito.** O distribuidor, o posto e o revendedor (art. 267, *caput*) ficam com `Credito_Vedado_Adquirente` e `Gera_Credito = falso`. O Motor decide pelo cClassTrib e pelo agente do destinatário (critério `agente_cadeia_do_destinatario`, seção 10); não há campo novo. O exportador mantém o crédito (§ 2º); não verifiquei se o dicionário já o cobre (Q170-E4).

## 9. Autorização da ANP: `Cad_Participante_Autorizacao_Anp`

A inscrição no cadastro único da cadeia exige autorização da ANP (Decreto, art. 268, § 1º), e o tipo de agente decide se o participante é contribuinte do regime (art. 263) ou comprador que não toma crédito (art. 267). O dicionário já tem `Cad_Participante_Qualificacao_Cbs`, mas ele guarda **uma qualificação** com comprovante e validade, e o agente da cadeia de combustíveis tem mais de um tipo por participante (o importador que também distribui), número da autorização, validade e **situação** (suspensa por ato conjunto, art. 268, § 2º). Por isso a entidade é própria; o domínio é `agente_cadeia_combustiveis` (11 valores, Anexo A.3).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante_Autorizacao_Anp` | identificador | --- |
| `ID_Participante_Autorizacao_Anp_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Participante_Autorizacao_Anp_Versao). ID_Participante_Autorizacao_Anp é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Participante` | referência (Cad_Participante) --- identidade | Quem tem a autorização. |
| `ID_Tipo_Agente` | referência (Cad_Classe_Sistema, domínio = agente_cadeia_combustiveis) --- identidade | O tipo de agente (domínio aberto, seção 7.2). |
| `Numero_Autorizacao` | código (até 30) | O número da autorização na ANP. |
| `Data_Autorizacao` | data, opcional | Quando a ANP autorizou. |
| `Data_Validade` | data, opcional | O fim da validade, quando a autorização vence. |
| `Situacao` | enumeração {ativa, suspensa, cancelada} | `suspensa` quando o ato conjunto da RFB e do CGIBS suspende a inscrição (art. 268, § 2º, que depende de ato ainda sem texto). |
| `Motivo_Situacao` | texto, opcional | Por que está suspensa ou cancelada. |
| `ID_Documento_Comprovante` | referência (Cad_Documento), opcional | O arquivo da autorização. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

**O tipo de agente não decide o regime sozinho.** O Motor lê o tipo (critérios `agente_cadeia_do_emitente` e `agente_cadeia_do_destinatario`) junto com o combustível do item (`combustivel_do_item`). O ERP só registra a autorização; a decisão de quem é contribuinte continua do Motor, com regras de cadastro do contador.

**Esboço da ponta do produtor (não entra no consolidar).** A LC e o Decreto têm duas obrigações que só existem para quem produz ou mistura: (1) a refinaria, a CPQ, o formulador e o importador retêm a CBS do EAC na saída da gasolina A pela fórmula VRBM = [QTDA ÷ (1 − IM)] × IM × ALIQ (Decreto, art. 265, § 1º); (2) a distribuidora que mistura EAC a mais recolhe sobre o excesso e a que mistura a menos tem direito a ressarcimento (art. 266). Com o índice de mistura hipotético de 30% (o índice real é do órgão regulamentador), 10.000 l de gasolina A dão uma gasolina C de 14.285,71 l, um EAC de 4.285,71 l e um VRBM de 823,71 (= 4.285,71 × 0,1922). O que um desenho precisaria guardar: a nota da gasolina A, QTDA, IM, ALIQ do EAC, VRBM e o excesso ou a falta de mistura. **Não desenhei**: D-N68 manda entidade só quando há cliente (Q170-8).

## 10. Motor de Regras e domínios

O Motor decide o cClassTrib dos combustíveis; este documento pede **três critérios novos** e um domínio novo, e nenhum código de classificação tributária.

| Valor novo em `campo_criterio_regra` | O que lê |
|---|---|
| `combustivel_do_item` | O combustível do regime a que o item pertence, pelo vínculo da seção 6 (ou nenhum). |
| `agente_cadeia_do_emitente` | O tipo de agente em `Cad_Participante_Autorizacao_Anp` vigente do emitente na data da operação. |
| `agente_cadeia_do_destinatario` | O mesmo, do destinatário (para a revenda sem crédito, art. 267). |

**Domínio novo em `Cad_Classe_Sistema`:** `agente_cadeia_combustiveis` (11 valores: `produtor_biocombustiveis`, `refinaria`, `cpq`, `upgn`, `formulador`, `importador`, `distribuidor`, `transportador_revendedor_retalhista`, `posto_revendedor`, `comercializador_etanol` e `outro_produtor_autorizado`). De `produtor_biocombustiveis` a `importador` vêm do art. 263, I a VI; `distribuidor`, do § 1º do mesmo artigo; `outro_produtor_autorizado`, do inciso VII; e `transportador_revendedor_retalhista`, `posto_revendedor` e `comercializador_etanol`, do art. 268, § 2º, II.

## 11. O que entra no próximo "consolidar"

**4 entidades novas (60 campos).**

| Entidade | Tipo | Campos | Vigência | Módulo | Capítulo |
|---|---|---|---|---|---|
| `Cad_Combustivel_Regime` | catálogo (11 linhas) | 19 | sim | Motores Transversais | 5 |
| `Cad_Combustivel_Produto_Vinculo` | vínculo (carga vazia) | 11 | sim | Motores Transversais | 6 |
| `Cad_Aliquota_Combustivel` | parâmetro (8 linhas provisórias) | 17 | sim | Motores Transversais | 7 |
| `Cad_Participante_Autorizacao_Anp` | cadastro do participante (carga vazia) | 13 | sim | Contabilidade & Fiscal | 9 |

**2 entidades alteradas** (3 campos novos e 3 valores novos em uma enumeração).

| Entidade | O que muda |
|---|---|
| `Mov_Apuracao_Tributo_Item_Complemento` | `Tipo_Complemento` + `monofasia_padrao`, `monofasia_retencao`, `monofasia_retida_anteriormente`; `Data_Incidencia_Monofasica`; `Valor_Limite_Credito` |
| `Mov_Apuracao_Tributo_Item` | `ID_Aliquota_Combustivel` |

**Domínios e valores novos.**

| Onde | O que entra |
|---|---|
| `Cad_Classe_Sistema.Dominio` | `agente_cadeia_combustiveis` (11 valores) |
| `campo_criterio_regra` | 3 valores: `combustivel_do_item`, `agente_cadeia_do_emitente`, `agente_cadeia_do_destinatario` |

**Cargas provisórias** (todas com `Situacao_Dado = provisorio` até o contador validar; Anexo A):

| Carga | Linhas | Observação |
|---|---|---|
| `Cad_Combustivel_Regime` | 11 | Incisos I a XI; IX a XI com início em 01/01/2033 e `Origem_Regra = decreto` |
| `Cad_Aliquota_Combustivel` | 8 | CBS da Portaria MF nº 3.074/2026, vigência 08/01/2027, **fonte secundária** (texto não lido); nenhuma linha de IBS |
| `Cad_Combustivel_Produto_Vinculo` | 0 | Depende da tabela da ANP e do contador |
| `Cad_Participante_Autorizacao_Anp` | 0 | Cadastro do usuário, por participante |
| `Cad_Classe_Sistema` | 14 | 11 agentes e 3 critérios do Motor |

**Textos que a consolidação corrige.** Em `Mov_Apuracao_Tributo_Item_Complemento`: `Quantidade` passa a dizer "quantidade tributada diferida (qBCMonoDif) **ou** a base monofásica (qBCMono, qBCMonoReten, qBCMonoRet)"; `Valor_Especifico_Unidade` passa a dizer "alíquota ad rem do imposto diferido (adRemICMSDif) **ou** a alíquota específica da CBS ou do IBS monofásico (adRemCBS, adRemIBS e variantes)"; `Valor` passa a incluir "vIBSMono e vCBSMono". **Nada deste documento mexe** nos regimes de B5 (documento 150), no TEF nem na apuração do Simples.


## 12. Perguntas

### 12.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q170-1** | Catálogo `Cad_Combustivel_Regime` com 11 linhas de carga (incisos I a XI), o XII por cadastro, e o início de 01/01/2033 nos incisos IX a XI com `Origem_Regra = decreto`? | Sim |
| **Q170-2** | `Cad_Combustivel_Produto_Vinculo` (combustível ligado à ANP ou à NCM, com vigência), com a carga **vazia** até a tabela da ANP e o contador? | Sim |
| **Q170-3** | `Cad_Aliquota_Combustivel` com a alíquota específica por unidade, por combustível, tributo e ente, e os avisos da seção 7 (noventena, janela sem linha, faixa dos biocombustíveis)? | Sim |
| **Q170-4** | Carga provisória de 8 linhas de CBS da Portaria MF nº 3.074/2026 (vigência 08/01/2027, fonte secundária) e nenhuma linha de IBS? | Sim |
| **Q170-5** | Monofasia no complemento da apuração: três tipos novos de `Tipo_Complemento`, `Data_Incidencia_Monofasica`, `Valor_Limite_Credito` e `ID_Aliquota_Combustivel` no item, sem tabela por grupo? | Sim |
| **Q170-6** | `Cad_Participante_Autorizacao_Anp` com o domínio `agente_cadeia_combustiveis` (11 valores), carga vazia? | Sim |
| **Q170-7** | Motor: os três critérios novos (`combustivel_do_item`, `agente_cadeia_do_emitente`, `agente_cadeia_do_destinatario`) e nenhum código de classificação tributária criado neste documento? | Sim |
| **Q170-8** | A ponta do produtor (retenção do EAC na gasolina A e mistura a mais ou a menos, Decreto, arts. 265 e 266) fica só em esboço, **sem entidade**, até haver cliente refinaria, formulador, importador ou distribuidora? Existe esse cliente hoje? | Sim, só esboço |
| **Q170-9** | Você me envia o texto da Portaria MF nº 3.074/2026 e o da Portaria conjunta MF/CGIBS nº 14/2026 (metodologia), para eu conferir a carga e a faixa dos biocombustíveis? | Sim |
| **Q170-10** | Aplico tudo no próximo "consolidar", junto com os documentos 157 e 150? | Sim |

### 12.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q170-C1** | De 01/01/2027 a 07/01/2027, a LC já vale (art. 174, II exige 90 dias só para a **majoração**), mas a portaria só tem efeito no 91º dia. Qual alíquota específica vale nos sete dias? Há norma de transição? | Nenhuma linha; o ERP avisa e o item fica pendente |
| **Q170-C2** | O Decreto, art. 259, § 4º, posterga os incisos IX a XI para 01/01/2033, e a LC, art. 172, § 3º, só autoriza adiar por **ato conjunto do CGIBS e do Poder Executivo**. O decreto basta? | O decreto basta; `Origem_Regra = decreto` |
| **Q170-C3** | O Decreto compara o EAC com a gasolina A e o EHC com a gasolina C (art. 472, parágrafo único, I). Basta uma linha de catálogo para a gasolina, com a distinção na nota e no produto? Qual é o par do biometano? | Uma linha; biometano sem par |
| **Q170-C4** | Os códigos da ANP e da NCM de cada combustível (Decreto, art. 261, § 1º): há tabela de correspondência oficial ou o vínculo é do contador? E o "gasolina e suas correntes" (art. 259, § 2º) inclui quais códigos? | Vínculo vazio |
| **Q170-C5** | Ressalvas da portaria: como se identifica na nota o GLP de uso doméstico até 13 kg e o B100 com matéria-prima da agricultura familiar (LC, art. 175, § 6º)? Pelo cClassTrib ou por outro dado do documento? | Pelo cClassTrib, escolhido pelo Motor |
| **Q170-C6** | Faixa de 40% a 90%: qual é o **fator de equivalência energética** de cada par e quem o publica? O diferencial mínimo do EHC (LC, art. 175, §§ 3º a 5º) é conferido pelo ERP ou só pelo ato? | `Fator_Equivalencia_Energetica` vazio; o ERP não confere |
| **Q170-C7** | Limite do crédito (Decreto, art. 267, § 4º): a **data da incidência monofásica** é a da saída do contribuinte do art. 263 ou a do fato gerador? Como o adquirente a conhece (campo do documento fiscal)? | A data do documento do contribuinte do regime, informada |
| **Q170-C8** | IBS dos combustíveis em 2027 e 2028: o art. 174, § 4º, fixa o IBS só a partir de 2029. Nos dois anos anteriores não há IBS específico? Qual alíquota vale? | Nenhuma linha de IBS |
| **Q170-C9** | Autorização da ANP (Decreto, art. 268, § 1º): basta o número e a validade, ou o ERP precisa conferir a situação na ANP? O que acontece com a nota do participante com autorização suspensa? | Só registro; a suspensão é informada, e o ERP avisa |
| **Q170-C10** | Responsabilidade solidária do adquirente (Decreto, art. 264): o ERP precisa de campo para o caso sem split payment? Quando se aplica o § 1º, III (participante que "concorreu para o não pagamento")? | Fora deste desenho |

### 12.3 Para a equipe

| Nº | Pergunta |
|---|---|
| **Q170-E1** | A conversão do volume a 20 °C (Decreto, art. 260, § 2º) já vem feita do PDV ou do sistema do posto? O item tem `Combustivel_Quantidade_Temperatura_Ambiente`; confirmar que `Quantidade_Tributada` recebe a quantidade já convertida. |
| **Q170-E2** | O cadastro de unidades de medida (`Cad_Unidade_Medida`) tem litro, quilograma e metro cúbico com os símbolos do leiaute? A nota de combustível sai com a unidade da seção (art. 261, § 2º). |
| **Q170-E3** | A tabela da ANP (`Cad_Produto_Anp`) já está carregada com vigência? O vínculo da seção 6 depende dela. |
| **Q170-E4** | O exportador de combustíveis mantém o crédito (Decreto, art. 267, § 2º). Não verifiquei se o dicionário já cobre isso nos documentos de exportação: confirmar. |
| **Q170-E5** | A nota de entrada com gMonoRet chega pelo XML? Confirmar que o ERP lê o grupo e grava uma linha de complemento por item e tributo. |
| **Q170-E6** | Há cliente ou fornecedor que seja refinaria, formulador, importador ou distribuidora com mistura de EAC? Isso responde à Q170-8. |

## 13. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **A alíquota de 2027 é de fonte secundária.** Li notícias e quadros de sites; o texto da Portaria MF nº 3.074/2026 não foi lido. Os oito valores carregam `Situacao_Dado = provisorio` até o contador validar com o texto.
3. **Não crio código de classificação tributária.** Os cClassTrib da monofasia são cadastro do Motor, validado pelo contador.
4. **A ponta do produtor está em esboço** (retenção do EAC e mistura): sem entidade até haver cliente (Q170-8).
5. **Não desenhei a responsabilidade solidária** (Decreto, art. 264) **nem a suspensão da inscrição por ato conjunto** (art. 268, § 2º): dependem de texto que ainda não existe (Q170-C9 e Q170-C10).
6. **Não conferi a faixa dos biocombustíveis**: o fator de equivalência energética não foi encontrado (Q170-C6). O campo existe, vazio.
7. **As leituras minhas** (a data da incidência, a janela de 01/01 a 07/01/2027, o vínculo por ANP ou NCM) estão marcadas e vão ao contador; nenhuma vira regra no código.

## Anexo A. Carga provisória (todas com `Situacao_Dado = provisorio`)

### A.1 `Cad_Combustivel_Regime`: 11 linhas

| `Codigo` | Inciso | Descrição | Unidade | `Origem_Combustivel` | Fóssil comparado | Faixa (%) | `Inicio_Regime` | `Origem_Regra` |
|---|---|---|---|---|---|---|---|---|
| `GASOLINA` | I | Gasolina e suas correntes | litro | `fossil` | vazio | vazio | 01/01/2027 | `lei` |
| `EAC` | II | Etanol anidro combustível | litro | `biocombustivel` | `GASOLINA` | 40 a 90 | 01/01/2027 | `lei` |
| `OLEO_DIESEL` | III | Óleo diesel e suas correntes | litro | `fossil` | vazio | vazio | 01/01/2027 | `lei` |
| `B100` | IV | Biodiesel | litro | `biocombustivel` | `OLEO_DIESEL` | 40 a 90 | 01/01/2027 | `lei` |
| `GLP` | V | GLP, inclusive o derivado de gás natural (GLGN) | quilograma | `fossil` | vazio | vazio | 01/01/2027 | `lei` |
| `EHC` | VI | Etanol hidratado combustível | litro | `biocombustivel` | `GASOLINA` | 40 a 90 | 01/01/2027 | `lei` |
| `QAV` | VII | Querosene de aviação | litro | `fossil` | vazio | vazio | 01/01/2027 | `lei` |
| `OLEO_COMBUSTIVEL` | VIII | Óleo combustível | quilograma | `fossil` | vazio | vazio | 01/01/2027 | `lei` |
| `GAS_NATURAL_PROCESSADO` | IX | Gás natural processado | metro cúbico | `fossil` | vazio | vazio | 01/01/2033 | `decreto` |
| `BIOMETANO` | X | Biometano | metro cúbico | `biocombustivel` | vazio | vazio | 01/01/2033 | `decreto` |
| `GNV` | XI | Gás natural veicular | metro cúbico | `fossil` | vazio | vazio | 01/01/2033 | `decreto` |

`Fator_Equivalencia_Energetica` vazio nas três linhas de biocombustível (Q170-C6); biometano sem fóssil comparado (Q170-C3); `Situacao_Dado = provisorio`; vigência até 31/12/9999; `Fundamento_Legal` "LC, art. 172; Decreto, art. 259" (e "art. 259, § 4º" nos incisos IX a XI).

### A.2 `Cad_Aliquota_Combustivel`: 8 linhas de CBS

Todas com `ID_Imposto` = CBS, `Ente_Competente` = `uniao`, `ID_Natureza_Aliquota` = efetiva, `Ato_Divulgacao` = "Portaria MF nº 3.074, de 09/10/2026", `Data_Publicacao` = 09/10/2026, `Origem_Valor` = `ato_ministro`, `Vigencia_Inicio` = 08/01/2027, `Vigencia_Fim` = 31/12/9999 e `Fundamento_Legal` = "LC, art. 174; Decreto, art. 471". **Fonte secundária**: o texto da portaria não foi lido.

| Combustível | Unidade | `Valor_Aliquota_Por_Unidade` (R$) | `Ressalva_Aplicacao` |
|---|---|---|---|
| `GASOLINA` | litro | 0,7925 | nenhuma |
| `EAC` | litro | 0,1922 | nenhuma |
| `EHC` | litro | 0,1922 | nenhuma |
| `OLEO_DIESEL` | litro | 0,3515 | nenhuma |
| `B100` | litro | 0,1480 | `exceto_biodiesel_agricultura_familiar` |
| `GLP` | quilograma | 0,1677 | `exceto_glp_uso_domestico_ate_13kg` |
| `QAV` | litro | 0,0712 | nenhuma |
| `OLEO_COMBUSTIVEL` | quilograma | 0,3403 | nenhuma |

Nenhuma linha de gás natural processado, biometano ou GNV (adiados para 2033) nem de IBS (a alíquota é de 2029).

### A.3 `Cad_Classe_Sistema`

`agente_cadeia_combustiveis`: `produtor_biocombustiveis` (Produtor nacional de biocombustíveis), `refinaria` (Refinaria de petróleo ou suas bases), `cpq` (Central de matéria-prima petroquímica), `upgn` (Unidade de processamento de gás natural), `formulador` (Formulador de combustíveis), `importador` (Importador), `distribuidor` (Distribuidor de combustíveis), `transportador_revendedor_retalhista` (Transportador revendedor retalhista), `posto_revendedor` (Posto revendedor varejista), `comercializador_etanol` (Empresa comercializadora de etanol), `outro_produtor_autorizado` (Outro agente produtor autorizado pela ANP e pelo CGIBS). `campo_criterio_regra`: os três da seção 10.

## Anexo B. Cobertura dispositivo por dispositivo

| Dispositivo | Assunto | Onde está |
|---|---|---|
| LC, art. 172 e Decreto, art. 259 | Combustíveis do regime; adiamento de IX a XI | `Cad_Combustivel_Regime` (`Inicio_Regime`, `Origem_Regra`) |
| LC, art. 172, § 3º | Ato conjunto pode adiar | Pergunta ao contador (Q170-C2) |
| Decreto, art. 259, § 2º | Correntes | Vínculo com ANP e NCM; o contador define os códigos (Q170-C4) |
| Decreto, art. 259, § 3º | Suspensão para nafta e petroquímica | Sem campo novo: suspensão via Motor e cClassTrib; ato conjunto sem texto |
| LC, art. 173 e Decreto, art. 260 | Base: quantidade na unidade própria, a 20 °C | `ID_Unidade_Medida` do catálogo; `Quantidade_Tributada` (item); Q170-E1 |
| Decreto, art. 261 | Valor = base × alíquota; códigos ANP e NCM | `Cad_Aliquota_Combustivel`; `Cad_Combustivel_Produto_Vinculo` |
| LC, art. 174 e Decreto, arts. 471, 473 a 475 | Alíquota uniforme, específica, noventena, divulgação | `Cad_Aliquota_Combustivel` (`Ato_Divulgacao`, `Data_Publicacao`, aviso de noventena) |
| LC, art. 175 e Decreto, arts. 472, 476 e 478 | Biocombustíveis: faixa de 40% a 90%; EHC | `Cad_Combustivel_Regime` (par, faixa e fator); conferência só com o fator (Q170-C6) |
| LC, art. 175, § 6º | B100 da agricultura familiar | `Ressalva_Aplicacao`; Q170-C5 |
| LC, art. 176 e Decreto, art. 263 | Contribuintes do regime | `Cad_Participante_Autorizacao_Anp` (tipo de agente) e Motor |
| LC, art. 177 e Decreto, art. 264 | Responsabilidade solidária do adquirente | **Fora** deste desenho (Q170-C10) |
| LC, art. 178 e Decreto, art. 265 | Retenção do EAC na gasolina A | **Esboço** (seção 9), grupo gMonoReten já tem lugar no complemento |
| LC, art. 179 e Decreto, art. 266 | Mistura a mais ou a menos | **Esboço** (seção 9) |
| LC, art. 180 e Decreto, art. 267 | Crédito vedado na revenda; limite do crédito | `Credito_Vedado_Adquirente` (já existe); `Valor_Limite_Credito` e `Data_Incidencia_Monofasica` |
| Decreto, art. 267, § 3º | Documento da cadeia traz a CBS por unidade | `monofasia_retida_anteriormente` no complemento |
| Decreto, art. 268 | Inscrição e autorização da ANP | `Cad_Participante_Autorizacao_Anp` |
| Decreto, art. 268, § 2º | Suspensão da inscrição | `Situacao = suspensa`; ato conjunto sem texto (Q170-C9) |

# Origem: documento 171

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho dos programas de apoio aos combustíveis por período: subvenção, devolução de tributo e redução temporária — Documento 171

*Complementa o documento 170, a partir da sua resposta de 04/11/2026: "Q170-1 a Q170-10 - Sim para Todos", com o alerta de que **combustíveis podem ter subsídios por período, e nesse período a tributação é diferente da dos outros combustíveis**. O documento 170 está aprovado e entra no próximo "consolidar"; este documento 171 fecha o que o alerta pede. **Nada entra no dicionário agora.***

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

Os subsídios existem de fato em 2026 e têm exatamente a forma que você descreveu: **valor por litro (ou por quilograma), por combustível, com período, alterado por ato**. Os textos da LC 214 e do Decreto 12.955 não falam deles (procurei "subvenção" e "subsídio" nos três textos e só achei usos sem relação com combustíveis), então a base deste desenho são **notícias, o resumo do Senado sobre a MP 1.363 e o comunicado do Ministério da Fazenda**. **Não li o texto de nenhuma medida provisória, portaria ou decreto do programa.** Por isso nenhum valor entra na carga (Anexo A mostra só o que li, para conferência).

O desenho acrescenta **5 entidades novas (75 campos)**, altera **1 existente** (2 campos novos) e cria 1 valor novo de critério do Motor.

**Seis achados que você precisa ler.**

1. **Há dois mecanismos diferentes, e o dicionário tratava só de um.** (a) **Tributação diferente por período**: a alíquota do tributo zerada ou reduzida por prazo (PIS/Cofins do diesel foi zerado até 31/05/2026; o do QAV e o do biodiesel tiveram a desoneração prorrogada). Isso **já cabe no dicionário**: é uma linha com vigência na tabela de alíquotas (PIS/Cofins por unidade, que já existe, e a `Cad_Aliquota_Combustivel` do documento 170 para a CBS). (b) **Subvenção**: dinheiro que a União paga ao produtor ou importador por unidade vendida, com a obrigação de dar o mesmo valor de desconto ao comprador. Isso **não existia** no dicionário (a `Cad_Subvencao_Investimento` é de outra natureza: incentivo de investimento recebido de ente público).
2. **O valor muda por ato e por período.** Só do diesel, li cinco valores ao longo de 2026: R$ 0,32 (MP 1.340), R$ 0,80 nacional e R$ 1,20 importado (MP 1.349), R$ 1,12 (MP 1.363) e R$ 2,12 (R$ 1,12 mais R$ 1,00 da Portaria MF 2.813, mantido pela Portaria MF 2.946, de 25/09/2026). A MP 1.363 permite ao Ministro mudar o valor a cada dois meses, com 15 dias de aviso. **Por isso o valor é parâmetro com vigência, nunca campo do combustível.**
3. **No regime específico a base é a quantidade, então o desconto no preço não muda a base da CBS** (nem a do PIS/Cofins por unidade e a do ICMS ad rem). **Essa é leitura minha**: não achei nenhuma norma que diga como o desconto da subvenção entra na base, e levo ao contador (Q171-C2).
4. **O beneficiário tem obrigações que o ERP precisa registrar**: aderir por termo, dar o desconto exato, destacá-lo na NF-e e requerer o pagamento à ANP, que paga em até 30 dias. Desenhei adesão, item e requerimento (seção 7), mas **só entram no consolidar quando houver cliente beneficiário** (Q171-3, D-N68).
5. **Não achei se a subvenção continua em 2027.** O desenho funciona nos dois casos: sem programa vigente, nenhuma linha de valor existe e o ERP não calcula subvenção.
6. **Houve também "devolução de tributo" (cashback):** em 1º/06/2026 um desconto de R$ 0,35 no diesel A, pago como devolução do imposto de refinarias e importadores, compensou a volta do PIS/Cofins. Modelei como terceiro tipo de apoio (`devolucao_de_tributo`), porque a mecânica de pagamento difere (a MP 1.358, que o criou, não li).

## 2. Regras que segui

Valem as dos documentos 156, 157, 150 e 170 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória; "O ERP só registra"; avisa e nunca bloqueia; D-N68: entidade de regime só quando há cliente). Mais estas:

1. **O período é a vigência.** Cada valor por período é uma linha com `Vigencia_Inicio` e `Vigencia_Fim`; mudar o valor é versão ou linha nova. O ERP não renova sozinho: quando o programa acaba sem linha nova, avisa "sem valor vigente".
2. **A tributação diferente não é copiada para a subvenção.** Quem decide o código de tributação (cClassTrib) continua sendo o Motor, pela data e pelo combustível; a subvenção só acrescenta o critério de adesão (seção 8).
3. **Valor derivado não se guarda**, salvo o que um evento posterior pode mudar: guardo o valor por unidade aplicado no item, porque a tabela pode ser corrigida.
4. **Nenhum valor, período ou condição vai escrito no código.** Tudo isso é cadastro.
5. **Uma leitura minha é sempre dita como minha** e vai ao contador.

## 3. O que li sobre 2026 (e o que não li)

Todas as fontes abaixo são secundárias (notícias, resumo do Senado e o comunicado do Ministério da Fazenda); **nenhum texto de lei, medida provisória, portaria ou decreto foi lido**.

| Medida | O que as fontes dizem |
|---|---|
| MP 1.340 (12/03/2026) | Subvenção ao diesel de R$ 0,32 por litro, até 31/05/2026 |
| MP 1.349 (07/04/2026) | Diesel: R$ 0,80 por litro nacional e R$ 1,20 importado (o importado custeado meio a meio com os estados, segundo a notícia); GLP importado, R$ 850 por tonelada; dois meses, prorrogáveis; até 31/05/2026 |
| MP 1.358 (2026) | "Cashback" (devolução do tributo pago), usado primeiro na gasolina; texto não lido |
| MP 1.363 (DOU de 30/05/2026) | Diesel de uso rodoviário, R$ 1,12 por litro, de 01/06/2026 a 31/12/2026; beneficiários: produtores e importadores autorizados pela ANP; adesão por termo, desconto exato no preço, destaque na NF-e, compartilhamento de dados RFB–ANP; a ANP paga em até 30 dias; o Ministro pode interromper ou alterar o valor a cada dois meses, com 15 dias de aviso; quem participa das MPs 1.340 e 1.349 precisa sair delas |
| MP 1.391 (11/09/2026) | Autoriza o Ministério da Fazenda a definir o valor por ato próprio |
| Portarias MF 2.813 e 2.946 | Mais R$ 1,00 por litro (data não lida) e total de R$ 2,12; a de 25/09/2026 mantém os R$ 2,12 e passa a base de 27/09/2026 para a MP 1.391 |
| Tributos federais, 2026 | PIS/Cofins do diesel zerados até 31/05/2026; desconto de R$ 0,35 no diesel A a partir de 01/06/2026; desoneração do QAV e do biodiesel prorrogada (valores não lidos) |
| GLP | Subvenção prorrogada até o fim de julho de 2026; equivale a R$ 11 por botijão de 13 kg (Casa Civil) |
| Portaria conjunta MF/CGIBS nº 14/2026 | Metodologia da CBS de 2027: nos combustíveis cuja alíquota caiu entre março e junho de 2026, a referência é a de fevereiro de 2026 nos meses da redução |

**O que não achei:** os textos das medidas, os Decretos 12.878, 12.930 e 12.995; a periodicidade das renovações (as fontes divergem: 30 dias, dois meses, até 31/12/2026); o valor para o QAV; qualquer efeito da subvenção na nota, na base ou no tributo; e a continuidade em 2027. Os valores das notícias e os da MP 1.363 **não batem entre si**, e preferi o resumo do Senado e o comunicado do Ministério.

## 4. O que o dicionário já tem e o que falta

| Peça | O que faz | O que falta |
|---|---|---|
| `Cad_Natureza_Receita_Pis_Cofins_Aliquota` | PIS/Cofins por percentual ou por unidade (`Forma_Aliquota = por_unidade`), com vigência e a nota "no período de alíquota zero usar CST 06" | Nada: a tributação por período do PIS/Cofins vem da tabela oficial |
| `Cad_Aliquota_Combustivel` (documento 170) | CBS por unidade, com vigência | Marcar a linha temporária e ligá-la ao programa |
| `Mov_Apuracao_Tributo_Item` | Tributo do item, inclusive específico por unidade | Nada |
| `Mov_Nota_Fiscal_Saida_Item.Valor_Desconto_Item` | Desconto do item | Não uso: o desconto da subvenção é de natureza própria e o contador decide como entra na base (Q171-C2) |
| `Cad_Subvencao_Investimento` e `Mov_Subvencao_Investimento_Periodo` | Incentivo de investimento recebido de ente público, com crédito (Lei 14.789) | Outra natureza; a subvenção de custeio ao combustível não cabe nela (Q171-C1) |
| `Cad_Motor_Regra` e filhos | Escolhem o cClassTrib por critérios, com vigência | Um critério novo (adesão) |
| `Mov_Titulo` | Título a receber | A ligação com o requerimento (Q171-E4) |
| Padrão do `Mov_Apuracao_Tef` | `Status` {calculada, pendente_decisao, confirmada} | Nada; reaproveito |

## 5. O programa e o valor por período

`Cad_Combustivel_Programa_Apoio` é o cabeçalho: o ato que criou o programa, o tipo de apoio, as obrigações do beneficiário (adesão, desconto exato, destaque), o prazo de pagamento e o aviso prévio de alteração. `Cad_Combustivel_Programa_Valor` guarda **um valor por combustível, por tipo de agente e origem, por período**: é nesta tabela que o diesel pode ter um valor em junho e outro em outubro.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Programa_Apoio` | identificador | --- |
| `ID_Combustivel_Programa_Apoio_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Combustivel_Programa_Apoio_Versao). ID_Combustivel_Programa_Apoio é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `Codigo` | código (até 30) --- identidade | O programa pelo ato que o criou, por exemplo `SUBVENCAO-DIESEL-MP-1363`. |
| `Descricao` | texto | O nome do programa. |
| `Tipo_Apoio` | enumeração {subvencao_por_unidade, devolucao_de_tributo, reducao_temporaria_de_tributo} | `subvencao_por_unidade`: a União paga ao produtor ou importador um valor por litro ou quilograma vendido (o diesel da MP 1.363). `devolucao_de_tributo`: devolve parte do tributo pago (o "cashback" das notícias). `reducao_temporaria_de_tributo`: zera ou reduz a alíquota por período (PIS/Cofins do QAV em 2026); esse tipo **não gera pagamento**, o efeito vive em `Cad_Aliquota_Combustivel` (seção 6). |
| `Ato_Instituidor` | texto | A medida provisória, o decreto ou a portaria que criou o programa. |
| `Orgao_Pagador` | texto, opcional | Quem paga ao beneficiário (a ANP, na MP 1.363). |
| `Exige_Adesao` | booleano | Verdadeiro quando o beneficiário precisa aderir por termo (MP 1.363, art. 3º: adesão e desistência voluntárias). |
| `Exige_Desconto_No_Preco` | booleano | Verdadeiro quando o beneficiário precisa repassar o valor exato da subvenção como desconto no preço de venda (MP 1.363, art. 2º). |
| `Exige_Destaque_Na_Nota` | booleano | Verdadeiro quando o desconto deve aparecer destacado na NF-e (MP 1.363, art. 2º). Qual campo da nota leva o destaque é a Q171-E1. |
| `Veda_Cumulacao_Com_Outros_Programas` | booleano | Verdadeiro quando quem participa de outro programa precisa sair dele para aderir (MP 1.363, art. 5º). O ERP só registra; o aviso lê as adesões ativas. |
| `Prazo_Pagamento_Dias` | número, opcional | Dias entre o protocolo do requerimento e o pagamento (30 na MP 1.363). Parâmetro: o ERP calcula a data prevista e avisa o atraso; não guarda a data. |
| `Aviso_Previo_Alteracao_Dias` | número, opcional | Dias de aviso prévio exigidos para alterar o valor (15 na MP 1.363, segundo o resumo do Senado). Quando o valor novo começa antes disso, o ERP avisa. |
| `Fundamento_Legal` | texto | O artigo do ato. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Programa_Valor` | identificador | --- |
| `ID_Combustivel_Programa_Valor_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Combustivel_Programa_Valor_Versao). ID_Combustivel_Programa_Valor é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) --- identidade | O programa. |
| `ID_Combustivel_Regime` | referência (Cad_Combustivel_Regime) --- identidade | O combustível. O programa pode atingir só um deles (o diesel), e o mesmo combustível pode ter valores diferentes em períodos diferentes. |
| `ID_Tipo_Agente` | referência (Cad_Classe_Sistema, domínio = agente_cadeia_combustiveis), opcional --- identidade | Quem recebe: produtor, refinaria ou importador. Vazio quando o valor vale para todos. |
| `Origem_Produto` | enumeração {nacional, importado, qualquer} --- identidade | Em abril de 2026 o diesel nacional e o importado tinham valores diferentes (notícia; a MP 1.363 usa um valor só). |
| `Valor_Por_Unidade` | número | Reais por unidade de medida do combustível (litro, quilograma ou metro cúbico), com quatro casas. Em `devolucao_de_tributo` é o valor devolvido por unidade; em `reducao_temporaria_de_tributo` a tabela não é usada. |
| `Condicao_Aplicacao` | texto, opcional | O que restringe o valor, por exemplo "diesel de uso rodoviário comercializado". Texto, até o contador dizer como o ERP identifica (Q171-C3). |
| `Ato_Divulgacao` | texto | O ato que fixou ou mudou o valor. |
| `Data_Publicacao` | data | A publicação do ato. Se o valor novo começa antes de `Aviso_Previo_Alteracao_Dias` depois dela, o ERP avisa; não bloqueia. |
| `Origem_Valor` | enumeração {medida_provisoria, decreto, portaria, calculo_provisorio} | Quem fixou o valor. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

**Exemplo calculado (valores e datas hipotéticos).** Programa com R$ 1,12 por litro até 30/06 e R$ 2,12 a partir de 01/07. Uma venda de 5.000 l em 30/06 gera 5.000 × 1,12 = 5.600,00 de subvenção; outra de 5.000 l em 01/07 gera 5.000 × 2,12 = 10.600,00. Total do período: 16.200,00. A data da operação escolhe o valor; a data de emissão ou de pagamento não.

**Avisos, nunca bloqueios.** (1) Sem linha de valor vigente na data da operação, o item de combustível que se enquadra no programa fica `pendente_decisao` e o ERP avisa. (2) Valor novo que começa antes de `Aviso_Previo_Alteracao_Dias` contados da publicação: aviso. (3) Linha com vigência que acaba em menos de 15 dias e sem sucessora: aviso de "vence em breve".

## 6. Tributação diferente por período

A pergunta que você fez tem três respostas, uma para cada tributo:

1. **PIS e Cofins (até a extinção em 2027).** O dicionário já tem a tabela por unidade com vigência, e a carga vem da tabela oficial do Guia Prático (documento 43). Um período de alíquota zero é uma linha com vigência e a nota "usar CST 06". **Sem mudança.**
2. **CBS (a partir de 2027).** A `Cad_Aliquota_Combustivel` aceita linha com valor 0 ou reduzido e vigência curta. **Mudança:** dois campos novos, `Carater_Vigencia` (permanente ou temporário) e `ID_Combustivel_Programa_Apoio` (o programa que motivou a linha).
3. **Subvenção.** Não muda tributo algum: é recebida do órgão pagador e acompanha o desconto no preço. Se o contador disser que ela entra na base de algum tributo, a regra é do Motor e a base especial do documento 150 já tem a estrutura (Q171-C2).

**`Cad_Aliquota_Combustivel`**

| Campo | Tipo | Descrição |
|---|---|---|
| `Carater_Vigencia` | enumeração {permanente, temporario} | `temporario` quando a linha vale por um período curto fixado por ato (alíquota zerada ou reduzida por prazo). Serve ao aviso de "vence em N dias" e à leitura do período no relatório; o efeito na conta é só o valor e a vigência da linha. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio), opcional | O programa que motivou a linha temporária (por exemplo, a redução do tipo `reducao_temporaria_de_tributo`). |

**O que o Motor faz com o período.** Para o mesmo combustível, o Motor lê a data da operação e escolhe o cClassTrib: o de alíquota zero dentro do período temporário e o regular fora dele. Nenhuma data fica no Motor: a vigência da regra e a da linha de alíquota decidem. O Motor precisa de um critério novo para o caso em que o tratamento depende de **o emitente ter aderido** ao programa (seção 8).

*Exemplo:* diesel com CBS de R$ 0,3515 por litro vigente a partir de 08/01/2027 e uma linha temporária de valor 0 de 01/03/2027 a 30/04/2027 (hipotética). Venda de 10.000 l em 15/03/2027: CBS = 10.000 × 0 = 0,00 e o item usa o cClassTrib de alíquota zero escolhido pelo Motor. Venda em 02/05/2027: a linha temporária já acabou, e a CBS é 10.000 × 0,3515 = 3.515,00. O ERP avisa em 15/04/2027 (15 dias antes do fim) que a linha temporária vai vencer.

## 7. Lado do beneficiário: adesão, item da nota e requerimento

O produtor ou importador que recebe a subvenção faz três coisas que o ERP precisa registrar: **adere** ao programa (`Cad_Participante_Adesao_Programa`), **dá o desconto** em cada venda (`Mov_Combustivel_Subvencao_Item`) e **requer o pagamento** por período (`Mov_Combustivel_Subvencao_Requerimento`). **Por D-N68, essas três entidades só entram no consolidar quando houver cliente beneficiário** (Q171-3); ficam desenhadas aqui.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante_Adesao_Programa` | identificador | --- |
| `ID_Participante_Adesao_Programa_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Participante_Adesao_Programa_Versao). ID_Participante_Adesao_Programa é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Participante` | referência (Cad_Participante) --- identidade | Quem aderiu. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) --- identidade | O programa. |
| `Data_Adesao` | data | O dia da adesão. A vigência desta linha é a da adesão. |
| `Data_Desistencia` | data, opcional | O dia em que desistiu. |
| `Numero_Termo` | texto, opcional | O número ou a identificação do termo de adesão. |
| `ID_Documento_Termo` | referência (Cad_Documento), opcional | O arquivo do termo. |
| `Situacao` | enumeração {ativa, desistida, encerrada_pelo_ato} | `encerrada_pelo_ato` quando o programa acaba por prazo. |
| `Observacao` | texto, opcional | Por exemplo, o programa anterior de que o participante saiu para aderir (MP 1.363, art. 5º). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Subvencao_Item` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) | O beneficiário, emitente da nota. |
| `ID_Item` | referência (Mov_Nota_Fiscal_Saida_Item) | O item de combustível da nota. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) | O programa. |
| `ID_Combustivel_Programa_Valor` | referência (Cad_Combustivel_Programa_Valor) | O valor vigente na data da operação (a versão fica guardada em `Valor_Por_Unidade_Aplicado`). |
| `Data_Operacao` | data | A data da operação, que escolhe o valor do período. |
| `Quantidade` | número | A quantidade vendida, na unidade do combustível (a 20 °C nos líquidos). |
| `Valor_Por_Unidade_Aplicado` | número | O valor por unidade que valia na data. Guardado porque a tabela pode ser corrigida depois e a conta precisa dar o mesmo resultado. |
| `Valor_Subvencao_Calculado` | número | Quantidade vezes o valor aplicado. |
| `Valor_Desconto_Concedido` | número, opcional | O desconto que o beneficiário deu ao comprador por causa do programa. Informado: o ERP de vendas não o deriva. Se difere de `Valor_Subvencao_Calculado` e o programa exige o desconto exato, o ERP avisa. |
| `Destacado_Na_Nota` | booleano, opcional | Se o desconto saiu destacado na nota (programa com `Exige_Destaque_Na_Nota`). Vazio enquanto a equipe não responder a Q171-E1. |
| `ID_Combustivel_Subvencao_Requerimento` | referência (Mov_Combustivel_Subvencao_Requerimento), opcional | O requerimento em que o item foi cobrado. |
| `Status` | enumeração {calculada, pendente_decisao, confirmada} | Padrão do `Mov_Apuracao_Tef`: `pendente_decisao` quando falta a adesão, o valor do período ou o destaque, com a pendência escrita por extenso. |
| `Pendencia` | texto, opcional | A pendência, por extenso. |

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Subvencao_Requerimento` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) | O beneficiário. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) | O programa. |
| `Competencia_Inicio` | data | O primeiro dia do período cobrado. |
| `Competencia_Fim` | data | O último dia do período cobrado. |
| `Valor_Requerido` | número | O valor do requerimento (soma dos itens incluídos; informado, porque o beneficiário pode cobrar só parte). |
| `Numero_Protocolo` | texto, opcional | O protocolo no órgão pagador. |
| `Data_Protocolo` | data, opcional | O dia do protocolo. Com `Prazo_Pagamento_Dias` do programa, o ERP calcula a data prevista e avisa o atraso. |
| `Data_Pagamento` | data, opcional | O dia em que o órgão pagou. |
| `Valor_Pago` | número, opcional | O valor recebido. |
| `ID_Titulo` | referência (Mov_Titulo), opcional | O título a receber da subvenção, quando o contas a receber o registra (Q171-E4). |
| `Situacao` | enumeração {em_preparo, protocolado, pago, pago_parcialmente, glosado} | --- |
| `Motivo_Divergencia` | texto, opcional | Por que o valor pago difere do requerido. |

**Exemplo calculado.** Um produtor vende 10.000 l de diesel com valor vigente de R$ 2,12: `Valor_Subvencao_Calculado` = 21.200,00. Se concedeu desconto de 20.000,00, o ERP avisa a diferença de 1.200,00 (o programa exige o desconto exato) e o item continua `calculada`. Se não há adesão ativa do emitente na data, o item fica `pendente_decisao` ("falta adesão ao programa na data da operação") e o requerimento não o inclui. Requerimento protocolado em 05/08/2026, com 30 dias de prazo, tem pagamento previsto até 04/09/2026; passado o dia, o ERP avisa o atraso. Se o órgão pagou menos que o requerido, a situação passa a `pago_parcialmente` e `Motivo_Divergencia` explica.

**O que o ERP não faz.** Não calcula quem tem direito (a ANP e a Receita decidem), não protocola o requerimento e não concilia o pagamento com o extrato: registra, avisa e deixa o título a receber ao contas a receber.

## 8. Motor de Regras

Um critério novo em `campo_criterio_regra`: **`adesao_programa_do_emitente`**, que lê se o emitente tem adesão ativa (`Cad_Participante_Adesao_Programa`) a um programa na data da operação. Serve à regra que escolhe o cClassTrib quando o tratamento do item depende da adesão. O combustível do item já é lido por `combustivel_do_item` (documento 170, seção 10). Nenhum código de classificação tributária é criado.

## 9. O que entra no próximo "consolidar"

**5 entidades novas (75 campos).**

| Entidade | Tipo | Campos | Vigência | Módulo | Capítulo |
|---|---|---|---|---|---|
| `Cad_Combustivel_Programa_Apoio` | parâmetro (carga vazia) | 19 | sim | Motores Transversais | 5 |
| `Cad_Combustivel_Programa_Valor` | parâmetro por período (carga vazia) | 16 | sim | Motores Transversais | 5 |
| `Cad_Participante_Adesao_Programa` | cadastro do beneficiário (carga vazia) | 13 | sim | Contabilidade & Fiscal | 7 |
| `Mov_Combustivel_Subvencao_Item` | apuração por item de nota | 14 | não | Contabilidade & Fiscal | 7 |
| `Mov_Combustivel_Subvencao_Requerimento` | requerimento e pagamento | 13 | não | Contabilidade & Fiscal | 7 |

**1 entidade alterada** (2 campos novos).

| Entidade | O que muda |
|---|---|
| `Cad_Aliquota_Combustivel` (documento 170) | `Carater_Vigencia` e `ID_Combustivel_Programa_Apoio` |

**Valor novo em domínio.** `campo_criterio_regra`: `adesao_programa_do_emitente`.

**Cargas provisórias.** **Nenhuma.** As tabelas de programa e de valor ficam vazias até você mandar os textos (Q171-6); o Anexo A lista só o que li.

**Se a Q171-3 disser "sem cliente beneficiário"**, entram só `Cad_Combustivel_Programa_Apoio`, `Cad_Combustivel_Programa_Valor` e a alteração da `Cad_Aliquota_Combustivel` (2 entidades e 2 campos novos).


## 10. Perguntas

### 10.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q171-1** | `Cad_Combustivel_Programa_Apoio` e `Cad_Combustivel_Programa_Valor`: o programa de apoio (subvenção por unidade, devolução de tributo ou redução temporária) e o valor por combustível, tipo de agente e origem, **por período**, com vigência? | Sim |
| **Q171-2** | `Cad_Aliquota_Combustivel` ganha `Carater_Vigencia` e `ID_Combustivel_Programa_Apoio`, e o período de tributação diferente (alíquota zerada ou reduzida por prazo) é uma linha normal de alíquota com vigência curta, sem tabela nova? | Sim |
| **Q171-3** | O lado do beneficiário (`Cad_Participante_Adesao_Programa`, `Mov_Combustivel_Subvencao_Item` e `Mov_Combustivel_Subvencao_Requerimento`) só entra no "consolidar" **quando houver cliente produtor, refinaria, importador ou distribuidor que receba a subvenção** (D-N68)? Existe esse cliente hoje? | Sim, só quando houver cliente |
| **Q171-4** | Motor: o critério novo `adesao_programa_do_emitente` e nenhum código de classificação tributária criado neste documento? | Sim |
| **Q171-5** | **Nenhuma carga** de valor de subvenção até você mandar os textos; o Anexo A é só referência para conferência? | Sim |
| **Q171-6** | Você me envia os textos das MPs 1.340, 1.349, 1.358, 1.363 e 1.391, das Portarias MF 2.813 e 2.946 e dos Decretos 12.878, 12.930 e 12.995, e, quando sair, o ato do QAV e o que valer para 2027? | Sim |
| **Q171-7** | Leitura minha: no regime por unidade (CBS, PIS/Cofins e ICMS ad rem) o desconto da subvenção não muda a base, e o contador confirma antes de qualquer regra (Q171-C2)? | Sim |
| **Q171-8** | Aplico tudo no próximo "consolidar", junto com os documentos 157, 150 e 170? | Sim |

### 10.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q171-C1** | Subvenção recebida pelo produtor ou importador (custeio, por litro vendido): é receita? Entra na base de PIS/Cofins, IRPJ e CSLL? Qual a conta e o tratamento na ECF? Cabe em `Cad_Subvencao_Investimento` ou precisa de tratamento próprio? | Só registro; sem lançamento e sem tributo |
| **Q171-C2** | O desconto dado ao comprador por causa da subvenção entra na base de algum tributo (ICMS ad rem, PIS/Cofins por unidade, CBS por quantidade, IRPJ do comprador)? É desconto incondicional (`Valor_Desconto_Item`)? | Não altera a base; campo próprio, fora do desconto incondicional |
| **Q171-C3** | "Diesel de uso rodoviário comercializado" (MP 1.363): como o ERP identifica o produto na nota (código ANP, CFOP, destinação do comprador)? | `Condicao_Aplicacao` em texto; item pendente até a regra |
| **Q171-C4** | Quem sai de um programa para aderir a outro (MP 1.363, art. 5º): o que acontece com as vendas do período anterior (quem cobra qual valor)? | Adesão nova encerra a anterior no dia; os itens seguem o programa vigente na data |
| **Q171-C5** | 2027: a subvenção continua e se soma à CBS por unidade? A regra da Portaria conjunta 14 (referência de fevereiro de 2026 nos meses de redução) muda a carga da `Cad_Aliquota_Combustivel`? | Não afeta; a carga vem da Portaria MF 3.074 |
| **Q171-C6** | Devolução de tributo ("cashback", MP 1.358 e o R$ 0,35 do diesel A): é crédito, recebimento ou redução do tributo a pagar? Como se registra? | `Tipo_Apoio = devolucao_de_tributo`, mesmo requerimento; sem lançamento |
| **Q171-C7** | GLP importado: o ato fixa por tonelada (R$ 850) e o catálogo usa o quilograma: o valor é convertido (R$ 0,85 por quilograma) e a unidade original fica no ato? | Conversão no cadastro, com o ato citado |
| **Q171-C8** | Valor alterado com menos de 15 dias de aviso (MP 1.363): vale mesmo assim ou só depois do aviso? | Vale na data do ato; o ERP só avisa |
| **Q171-C9** | Subvenção a receber: reconhece-se na venda, no protocolo ou no pagamento? | Título só no protocolo |

### 10.3 Para a equipe

| Nº | Pergunta |
|---|---|
| **Q171-E1** | Qual campo da NF-e leva o destaque do desconto exigido pela MP 1.363 (`vDesc` do item, informação adicional ou grupo próprio)? Preciso do leiaute ou da nota técnica. |
| **Q171-E2** | Algum cliente ou fornecedor da Mlegate é produtor, refinaria, importador ou distribuidor de diesel ou GLP que adere ao programa? Isso responde à Q171-3. |
| **Q171-E3** | A MP 1.363 autoriza o compartilhamento de dados entre a RFB e a ANP. O ERP precisa exportar algo das notas para o requerimento, ou o órgão lê direto da NF-e? |
| **Q171-E4** | O contas a receber tem tipo de título para a subvenção, com o órgão pagador como participante? Confirmar antes de ligar `ID_Titulo` do requerimento. |
| **Q171-E5** | O PDV de posto mostra o desconto da subvenção no cupom ou na bomba (NFC-e)? Ele já vem do preço, ou o ERP precisa lançá-lo? |
| **Q171-E6** | O ERP já emitiu notas de diesel ou GLP em 2026 com desconto de subvenção? Precisamos do histórico do período? |

## 11. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **Não li nenhum texto de lei, MP, portaria ou decreto do programa.** As fontes são notícias, o resumo do Senado sobre a MP 1.363 e o comunicado do Ministério da Fazenda; as datas e os valores não batem entre si em alguns pontos.
3. **Nenhum valor de subvenção entra na carga.** As tabelas de programa e de valor ficam vazias.
4. **Não trato do tratamento contábil nem tributário da subvenção** (Q171-C1 e Q171-C2). O ERP só registra.
5. **Não achei continuidade da subvenção em 2027.** O desenho funciona com ou sem programa.
6. **As leituras minhas** (o desconto não muda a base por unidade; o título nasce no protocolo; a adesão nova encerra a anterior) estão marcadas e vão ao contador; nenhuma vira regra no código.

## Anexo A. O que li sobre os valores de 2026 (referência para conferência, **sem carga**)

| Programa e ato | Combustível | Valor lido | Período lido | Fonte |
|---|---|---|---|---|
| MP 1.340 (12/03/2026) | Diesel | R$ 0,32 por litro | até 31/05/2026 | Notícias |
| MP 1.349 (07/04/2026) | Diesel nacional | R$ 0,80 por litro | dois meses, até 31/05/2026 | Notícia de 06/04/2026 |
| MP 1.349 (07/04/2026) | Diesel importado | R$ 1,20 por litro | dois meses, até 31/05/2026 | Notícia de 06/04/2026 |
| MP 1.349 (07/04/2026) | GLP importado | R$ 850 por tonelada (R$ 0,85 por quilograma) | dois meses, prorrogados até o fim de julho | Notícias |
| MP 1.363 (30/05/2026) | Diesel de uso rodoviário | R$ 1,12 por litro | 01/06/2026 a 31/12/2026 | Resumo do Senado |
| Portaria MF 2.813/2026 | Diesel | mais R$ 1,00 por litro | data não lida | Comunicado do Ministério da Fazenda |
| Portaria MF 2.946/2026 (25/09/2026) | Diesel | R$ 2,12 por litro no total | a partir de 27/09/2026 (MP 1.391); fim não lido | Comunicado do Ministério da Fazenda |
| Desconto no diesel A | Diesel A | R$ 0,35 por litro (devolução de tributo) | a partir de 01/06/2026 | Notícias |

**Para carregar quando os textos chegarem:** uma linha em `Cad_Combustivel_Programa_Apoio` por ato e uma linha em `Cad_Combustivel_Programa_Valor` por valor e período, com `Origem_Valor` e `Situacao_Dado = provisorio` até o contador validar.

## Anexo B. Cobertura: o que cada fonte pede e onde está

| O que a fonte pede | Onde está |
|---|---|
| Valor por litro ou quilograma, por combustível | `Cad_Combustivel_Programa_Valor.Valor_Por_Unidade` |
| Valor muda por período e por ato | `Vigencia_Inicio` e `Vigencia_Fim`; `Ato_Divulgacao`; `Data_Publicacao` |
| Valores diferentes para nacional e importado | `Origem_Produto` |
| Produtor e importador autorizados pela ANP como beneficiários | `ID_Tipo_Agente` (documento 170, `agente_cadeia_combustiveis`) e `Cad_Participante_Autorizacao_Anp` |
| Adesão por termo, desistência voluntária | `Cad_Participante_Adesao_Programa` |
| Sair do programa anterior para aderir | `Veda_Cumulacao_Com_Outros_Programas` e `Observacao` da adesão |
| Desconto exato no preço de venda | `Mov_Combustivel_Subvencao_Item.Valor_Desconto_Concedido` e o aviso de diferença |
| Destaque do desconto na NF-e | `Destacado_Na_Nota` (campo do leiaute: Q171-E1) |
| Pagamento pela ANP em até 30 dias | `Prazo_Pagamento_Dias`; `Mov_Combustivel_Subvencao_Requerimento` |
| Alteração do valor com 15 dias de aviso | `Aviso_Previo_Alteracao_Dias` e o aviso |
| Zerar ou reduzir tributo por período | `Cad_Aliquota_Combustivel` (linha temporária) e a tabela de PIS/Cofins por unidade, que já existe |
| Devolução de tributo ("cashback") | `Tipo_Apoio = devolucao_de_tributo` |
| Tratamento tributário e contábil da subvenção | **Fora** deste desenho (Q171-C1 e Q171-C2) |
| Continuidade em 2027 | Não achei; o desenho funciona sem programa vigente |

# Origem: documento 173

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Revisão dos programas de apoio aos combustíveis com os textos oficiais: valores, períodos, repasse do distribuidor, MP 1.358, etanol e imposto de exportação — Documento 173

*Revisa o documento 171 a partir dos textos que você mandou (MPs 1.340, 1.349, 1.358, 1.363 e 1.391; Decretos 12.878, 12.930 e 12.995; Portaria MF 2.946) e das suas respostas de 04/11/2026: "Q171-1 a Q171-8 - Todas sim" e as quatro respostas do Q173 (Q173-1: uma linha por programa aplicado; Q173-2: só o que vem de texto oficial, provisório; Q173-3: entidade nova de período; Q173-4: escopo com repasse do distribuidor, MP 1.358 como tipo próprio, etanol e imposto de exportação). **Este documento 173 substitui as listas de campos do 171**; o 171 continua valendo no que não é alterado aqui. **Nada entra no dicionário agora.***

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

Li os textos que você enviou e eles mudam o desenho do 171 em pontos que importam. O 171 nasceu de notícias; agora cada valor, prazo e período tem artigo. O resultado é um desenho menor em conceitos e maior em campos: **5 entidades novas (59 campos)**, **5 entidades do 171 alteradas (de 75 para 95 campos)**, 2 valores novos no domínio de agentes, 2 linhas novas em `Cad_Imposto` e **cargas provisórias que saem só de texto oficial** (seção 12).

**Oito achados que você precisa ler.**

1. **A MP 1.358 não é "cashback".** Ela autoriza uma subvenção **equivalente aos valores de PIS/Pasep, Cofins e Cide-Combustíveis** deduzidos do preço da gasolina e do PIS/Pasep e Cofins deduzidos do preço do diesel de uso rodoviário, com valor e período fixados por ato do Ministro (que não recebi). O 171 errou ao chamá-la de devolução de tributo e a tirei do domínio. Ela vira tipo próprio (`subvencao_equivalente_a_tributo`), como você pediu.
2. **Há três mecânicas de apuração, não uma.** (a) **Valor fixo por litro** sobre a quantidade vendida: MP 1.363, MP 1.391 e o etanol. (b) **Preço de referência (PR) e preço de comercialização (PC) com conta gráfica por base regional**: MP 1.340, MP 1.349 e o GLP; aqui o valor por unidade é um **teto diário de crédito** (R$ 0,32; R$ 1,20), e quem calcula a subvenção é a ANP, não uma multiplicação no item. (c) **Equivalência a tributos**: MP 1.358. O 171 só conhecia a primeira.
3. **O R$ 0,80 não é "diesel nacional".** É um **acréscimo para os produtores**, de 07/04 a 31/05/2026 (MP 1.340, art. 1º-A, e Decreto 12.930, art. 15). O R$ 1,20 é do **importador**, para diesel destinado a estados que aderiram (R$ 0,60 da União e R$ 0,60 do estado), e é pago **em acréscimo** aos R$ 0,32 (MP 1.349, art. 16, parágrafo único). A distinção é por **quem recebe**, não pela origem do produto; por isso troquei `Origem_Produto` por `Papel_Beneficiario`.
4. **O R$ 2,12 não é "1,12 mais 1,00" no texto.** A Portaria MF 2.946 diz que o valor unitário é **R$ 2,12 por litro de diesel A** na MP 1.391, por 30 dias a partir de 27/09/2026 (até 26/10/2026), prorrogável por igual período. A prorrogação de 26/10 que as notícias citam não está em texto que recebi, e a **Portaria MF 2.813** (que a 2.946 altera) também não.
5. **Os prazos não são todos os mesmos.** Aviso prévio para mudar o valor: 15 dias (MP 1.363), 10 dias (MP 1.391; sem aviso no primeiro período, § 7º) e 5 dias com carência de 15 (etanol). Pagamento: 30 dias do requerimento (MP 1.358, 1.363 e etanol) ou **último dia útil do mês seguinte ao período** (MP 1.340 e 1.349, pelo Decreto 12.930). Adesão com efeito desde o primeiro dia do período se entregue até o 5º dia útil (MP 1.340 e 1.363) ou o 10º (MP 1.391).
6. **O destaque na NF-e já tem texto para o diesel da MP 1.363.** O Decreto 12.995, art. 5º, II, exige no campo **Informações complementares** a frase "Essa operação teve um desconto correspondente ao valor da subvenção de R$ [0,00]/litro de óleo diesel de uso rodoviário, nos termos do disposto na Medida Provisória nº 1.363, de 30 de maio de 2026, e no Decreto nº 12.995, de 8 de junho de 2026". Isso responde a Q171-E1 só para esse programa; nos outros o texto manda "indicar o valor do desconto" sem dizer o campo.
7. **O distribuidor tem obrigação própria** (Decreto 12.930, art. 11, redação do Decreto 12.974): receber o desconto destacado na NF-e do produtor ou importador, **consolidar o desconto médio por litro** e repassá-lo ao próximo elo na NF-e até acabar o volume subvencionado, com declaração e termo de acesso à ANP. Desenhei duas entidades para isso (seção 8).
8. **Há imposto de exportação novo:** 12% sobre óleos brutos de petróleo (NCM 2709) e 50% sobre o diesel de uso rodoviário (NCM 2710.19.21) enquanto durar a subvenção da MP 1.340 (art. 10 e art. 12). O dicionário não tinha tabela para isso (seção 11).

## 2. Regras que segui

Valem as dos documentos 156, 157, 150, 170 e 171 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória; "O ERP só registra"; avisa e nunca bloqueia; D-N68: entidade de quem recebe a subvenção só quando há cliente). Mais estas:

1. **Só entra na carga o que está em texto oficial que li.** Onde a fonte é notícia, a linha não entra. Onde o texto remete a um ato que não recebi, o campo fica vazio e a pendência é escrita.
2. **O valor fica na unidade do ato.** O GLP é R$ 850,00 **por tonelada** no texto; guardo 850,0000 com a unidade `tonelada`, e a conversão para o quilograma do catálogo é conta no momento do item (valor derivado não se guarda). Isso responde à Q171-C7.
3. **O período do ato é cadastro.** O Decreto 12.878 define 20 períodos e o 12.995, 14; nenhuma data vai no código.
4. **Uma leitura minha é sempre dita como minha** (marcada "leitura minha") e vai ao contador ou à equipe.
5. **Li os decretos pelos textos consolidados do Planalto**, que trazem as redações dadas pelos Decretos 12.883, 12.942, 12.974 e 12.992; esses quatro não vieram em arquivo próprio.

## 3. O que li (e o que continua faltando)

| Ato | O que o texto diz | Para o dicionário |
|---|---|---|
| MP 1.340 (12/03/2026) e Decreto 12.878 (13/03/2026) | Subvenção de R$ 0,32/l ao diesel de uso rodoviário de 12/03 a 31/12/2026, para produtores, importadores e distribuidores que importam; limite total de R$ 10 bilhões (art. 2º); apuração por **PR e PC** regionais com **conta gráfica**; crédito diário limitado a R$ 0,32/l; períodos de apuração (art. 2º do Decreto); PIS/Cofins sobre a receita da subvenção compensados pela conta gráfica (art. 3º, § 3º, II, e art. 8º); declaração até 5 dias úteis depois do período; pagamento até o último dia útil do mês seguinte (redação do Decreto 12.930). Acréscimo de R$ 0,80/l **só para produtores**, 07/04 a 31/05/2026 (art. 1º-A). Imposto de exportação: 12% (NCM 2709) e 50% (NCM 2710.19.21) | Programa, valor, período, imposto de exportação |
| MP 1.349 (07/04/2026) e Decreto 12.930 (15/04/2026) | Regime Emergencial de Abastecimento Interno. Subvenção de R$ 1,20/l ao **importador** de diesel destinado a estados que aderiram (R$ 0,60 União, R$ 0,60 estado, retido do FPE), de 07/04 a 31/05/2026, prorrogável por dois meses; limite de R$ 4 bilhões (R$ 2 bilhões dos estados); paga em acréscimo aos R$ 0,32; **PC = PR − R$ 1,20 − R$ 0,32**; dupla habilitação permitida. **GLP importado: até R$ 850,00 por tonelada**, entregas de 01/04 a 31/07/2026 (redações dos Decretos 12.942 e 12.992), limite de R$ 660 milhões, sete períodos | Programas, valor, período |
| MP 1.358 (13/05/2026) | Subvenção equivalente a PIS/Pasep, Cofins e Cide-Combustíveis da gasolina e a PIS/Pasep e Cofins do diesel de uso rodoviário; valor fixado por ato do Ministro; vigência de dois meses do ato, prorrogável; pagamento não pode superar o ônus dos tributos; ANP paga em até 30 dias; o Planalto marca "Vigência encerrada" | Tipo próprio e entidade de equivalência |
| MP 1.363 (30/05/2026) e Decreto 12.995 (08/06/2026) | R$ 1,12/l de diesel de uso rodoviário, de 01/06 a 31/12/2026; 14 períodos quinzenais; adesão por termo (Anexo I), com efeito desde o 1º dia do período se entregue até o 5º dia útil; Ministro muda o valor ou interrompe ao fim de cada período de dois meses, **com 15 dias de aviso**; desconto exato no preço e frase na NF-e; ANP paga em 30 dias do requerimento, com Selic sobre o atraso; quem estava nas MPs 1.340 ou 1.349 precisa pedir interrupção (Anexo III); certidão de regularidade enquanto não houver ato conjunto RFB–ANP | Programa, valor, período, destaque |
| MP 1.391 (11/09/2026) e Portaria MF 2.946 (25/09/2026) | Subvenção a produtores e importadores de diesel e correntes para uso rodoviário; vigência de até 30 dias do ato do Ministro, prorrogável por igual período; períodos mensais; aviso de 10 dias (dispensado no primeiro período); adesão com efeito desde o 1º dia se entregue até o 10º dia útil. **Valor: R$ 2,12 por litro de diesel A**, 30 dias a partir de 27/09/2026 | Programa, valor |
| Decreto 13.119 (16/09/2026), etanol | Subvenção de **R$ 0,2519/l de etanol hidratado** a produtores e cooperativas de produtores de biocombustíveis para consumo final, por 30 dias da publicação; Ministro pode mudar o valor depois de 15 dias da publicação, com 5 dias de aviso; adesão, períodos e apuração por ato da ANP (não recebido); ANP paga em até 30 dias; base na LC 235/2026 (art. 2º, §§ 5º e 6º) e no Decreto 13.116 (não recebido). **Li o texto pela página do Senado**, que avisa não substituir o DOU | Programa, valor |

**O que continua faltando:** Portaria MF 2.813 e a de prorrogação de 26/10; o ato do Ministro da MP 1.358; os atos da ANP (adesão, períodos e planilha do etanol e da MP 1.391); a LC 235 e o Decreto 13.116; os Decretos 12.883, 12.942, 12.974 e 12.992 em arquivo próprio; o QAV; e o que valer para 2027. **O Planalto marca "Vigência encerrada" nas MPs 1.340, 1.349, 1.358 e 1.363**; não sei se por conversão em lei, rejeição ou perda de eficácia, e isso vai ao contador (Q173-C5). **Nenhum valor das notícias entra na carga** (R$ 0,35 do diesel A e o resto da lista do 171).

## 4. O que muda em relação ao documento 171

| Ponto do 171 | O que o texto diz | Mudança |
|---|---|---|
| `Tipo_Apoio` = {subvencao_por_unidade, devolucao_de_tributo, reducao_temporaria_de_tributo} | MP 1.358 é equivalência a tributos; a mecânica PR/PC é distinta do valor fixo | Domínio novo: {subvencao_valor_fixo_por_unidade, subvencao_por_preco_de_referencia, subvencao_equivalente_a_tributo, reducao_temporaria_de_tributo}; `devolucao_de_tributo` sai |
| `Origem_Produto` {nacional, importado, qualquer} | O valor depende de **quem** recebe (produtor, importador) | Sai; entra `Papel_Beneficiario` |
| `Valor_Por_Unidade` sempre por litro ou quilograma | GLP é por tonelada; nos programas de PR/PC o valor é teto diário de crédito | `Unidade_Do_Valor` e `Valor_E_Maximo` |
| Aviso prévio 15 dias e pagamento 30 dias para todos | 15 / 10 / 5 dias; 30 dias corridos ou último dia útil do mês seguinte | Campos de prazo por programa |
| `Competencia_Inicio` e `Competencia_Fim` no requerimento | Cada declaração é de um período de apuração definido em decreto | Liga ao período |
| Sem teto do programa | R$ 10 bi (MP 1.340), R$ 4 bi (MP 1.349), R$ 660 mi (GLP) | `Limite_Total_Valor` |
| Q171-E1 (campo da NF-e) | Informações complementares, com frase, na MP 1.363 | Campo e texto no programa |
| Q171-C7 (GLP em tonelada ou quilograma) | R$ 850,00 por tonelada, "até" | Guardo a unidade do ato |
| Sem repasse do distribuidor | Decreto 12.930, art. 11 | Duas entidades novas (seção 8) |
| Sem Cide e sem imposto de exportação | MP 1.358 e MP 1.340 | Linhas em `Cad_Imposto` e entidade de exportação |

## 5. O programa e o valor por período: o que muda

Os dois cadastros do 171 continuam: `Cad_Combustivel_Programa_Apoio` é o cabeçalho e `Cad_Combustivel_Programa_Valor` guarda um valor por combustível e por beneficiário, **por período de vigência**. Os 19 e os 16 campos do 171 ficam, com as exceções abaixo.

### 5.1 `Cad_Combustivel_Programa_Apoio`: 19 campos viram 29

**Campo alterado.** `Tipo_Apoio`: enumeração {`subvencao_valor_fixo_por_unidade`, `subvencao_por_preco_de_referencia`, `subvencao_equivalente_a_tributo`, `reducao_temporaria_de_tributo`}. O primeiro é a multiplicação simples (MP 1.363, MP 1.391, etanol): o ERP calcula quantidade vezes valor. O segundo é a mecânica de PR, PC e conta gráfica (MP 1.340, MP 1.349 e GLP): **o ERP não calcula a subvenção do item**; registra o que a ANP apura (seção 7). O terceiro é a MP 1.358 (seção 9). O quarto não gera pagamento e continua vivendo em `Cad_Aliquota_Combustivel` (documento 171, seção 6).

**Descrições alteradas.** `Aviso_Previo_Alteracao_Dias` passa a valer 15 (MP 1.363), 10 (MP 1.391) ou 5 (etanol, comunicação aos habilitados) e fica vazio nos programas cujo texto não fixa aviso. `Prazo_Pagamento_Dias` só vale em dias corridos ou úteis (30 dias corridos nas MPs 1.358 e 1.363 e no etanol); o campo novo `Unidade_Prazo_Pagamento` diz como ler.

**10 campos novos.**

| Campo | Tipo | Descrição |
|---|---|---|
| `Limite_Total_Valor` | número, opcional | O teto de pagamentos acumulados do programa: R$ 10.000.000.000,00 na MP 1.340 (art. 2º), R$ 4.000.000.000,00 na MP 1.349 (art. 5º) e R$ 660.000.000,00 no GLP (Decreto 12.930, art. 19, § 1º, III, redação do 12.992). Atingido o teto, o programa acaba (MP 1.340, art. 2º, § 1º). O ERP só registra: não conhece o acumulado da União, que a ANP divulga. Mudar o teto é versão nova (o GLP foi de 330 para 660 milhões). |
| `Prazo_Declaracao_Dias_Uteis` | número, opcional | Dias úteis depois do fim do período em que o beneficiário entrega a declaração com preços e volumes das NF-e: 5 (Decreto 12.878, art. 9º, e Decreto 12.995, art. 7º). O ERP calcula a data com `Cad_Feriado` e avisa o vencimento; não guarda a data. |
| `Unidade_Prazo_Pagamento` | enumeração {dias_corridos, dias_uteis, ultimo_dia_util_do_mes_seguinte}, opcional | Como ler `Prazo_Pagamento_Dias`. `ultimo_dia_util_do_mes_seguinte` é o pagamento da MP 1.340 e da MP 1.349 (Decreto 12.878, art. 9º, § 2º, redação do 12.930): a ANP paga até o último dia útil do mês seguinte ao do período, desde que a declaração tenha vindo no prazo; nele `Prazo_Pagamento_Dias` fica vazio. |
| `Atualiza_Atraso_Pela_Selic` | booleano, opcional | Verdadeiro quando o atraso do pagamento é atualizado pela Selic (Decreto 12.995, art. 7º, § 5º; a restituição de valor pago a maior também, art. 9º, parágrafo único). Vazio onde o texto lido não diz. |
| `Dia_Util_Limite_Efeito_Desde_Inicio` | número, opcional | O dia útil do período até o qual a adesão entregue vale desde o primeiro dia dele: 5 (MP 1.340, art. 5º, § 3º; MP 1.363, art. 3º, § 3º) e 10 (MP 1.391, art. 3º, § 3º). Passado esse dia, vale a partir do dia seguinte ao da entrega. O efeito é calculado, não guardado. |
| `Campo_Nota_Destaque` | enumeração {informacoes_complementares, nao_definido_no_ato}, opcional | Onde a NF-e leva o destaque do desconto. `informacoes_complementares` na MP 1.363 (Decreto 12.995, art. 5º, II); `nao_definido_no_ato` onde o texto manda identificar ou indicar o valor sem dizer o campo (MP 1.340, 1.349, 1.358, 1.391 e etanol). Responde à Q171-E1 só para a MP 1.363. |
| `Texto_Modelo_Destaque` | texto, opcional | A frase exigida na nota, com o espaço do valor. Na MP 1.363: "Essa operação teve um desconto correspondente ao valor da subvenção de R$ [0,00]/litro de óleo diesel de uso rodoviário, nos termos do disposto na Medida Provisória nº 1.363, de 30 de maio de 2026, e no Decreto nº 12.995, de 8 de junho de 2026". O ERP compara o texto da nota com o modelo e avisa; não escreve a nota. |
| `Regra_Alteracao_Valor` | texto, opcional | Quando e como o Ministro muda o valor ou interrompe: "ao fim de cada período de dois meses, contado de 01/06/2026" (MP 1.363, art. 3º, § 4º); "ao fim de cada período de vigência" e "sem aviso no primeiro período" (MP 1.391, art. 2º, § 1º, II, e § 7º); "depois de 15 dias da publicação" (etanol, art. 2º, § 3º). Texto, porque a regra é prosa; o aviso em dias fica em `Aviso_Previo_Alteracao_Dias`. |
| `Dias_Carencia_Alteracao` | número, opcional | Dias depois da publicação antes dos quais o Ministro não pode mudar o valor: 15 no etanol (art. 2º, § 3º). Vazio nos demais. |
| `Exige_Repasse_Distribuidor` | booleano | Verdadeiro quando o texto exige que o produtor ou importador comprove à ANP o repasse do desconto ao distribuidor e que o distribuidor o repasse adiante (Decreto 12.930, art. 11, redação do 12.974; MP 1.349, art. 10, § 3º). É o que liga o programa às entidades da seção 8. |

### 5.2 `Cad_Combustivel_Programa_Valor`: 16 campos viram 18

**Campo que sai.** `Origem_Produto`. O valor depende de quem recebe, não de onde o produto vem.

**3 campos novos.**

| Campo | Tipo | Descrição |
|---|---|---|
| `Papel_Beneficiario` | enumeração {produtor, importador, qualquer} --- identidade | Quem recebe este valor. `produtor` no acréscimo de R$ 0,80 (MP 1.340, art. 1º-A, parágrafo único); `importador` nos R$ 1,20 (MP 1.349, art. 4º); `qualquer` nos demais. Um mesmo agente pode ter dois papéis (dupla habilitação, Decreto 12.930, art. 5º, § 6º). O refinamento por tipo de agente continua em `ID_Tipo_Agente`. |
| `Unidade_Do_Valor` | enumeração {litro, quilograma, tonelada, metro_cubico} | A unidade em que o ato fixa o valor. O GLP é "por tonelada" (MP 1.349, art. 19, § 1º). A conversão para a unidade do catálogo (quilograma no GLP) é feita na conta do item. |
| `Valor_E_Maximo` | booleano, opcional | Verdadeiro quando o valor é um limite: o GLP é "de até" R$ 850,00 por tonelada; o crédito diário da conta gráfica é limitado a R$ 0,32/l (Decreto 12.878, art. 8º, § 6º) e a R$ 1,20/l (Decreto 12.930, art. 8º, parágrafo único). Vazio onde o texto lido não diz (o acréscimo de R$ 0,80). |

**Descrição alterada de `Valor_Por_Unidade`.** Em programa `subvencao_valor_fixo_por_unidade` é o valor que multiplica a quantidade. Em `subvencao_por_preco_de_referencia` é o **limite diário de crédito por unidade** e **não** o valor pago: o valor pago é o saldo da conta gráfica que a ANP apura. Em `subvencao_equivalente_a_tributo` o ato do Ministro fixa o valor, que não recebi; a tabela fica sem linha para a MP 1.358.

**Mudança no `Condicao_Aplicacao`.** Continua texto. Exemplos que agora vêm do ato: "diesel destinado a estado que aderiu à cooperação (MP 1.349, art. 4º)" e "diesel A de uso rodoviário" (Portaria MF 2.946). Quem decide se o produto da nota se enquadra continua sendo a Q171-C3.

## 6. Período de apuração: `Cad_Combustivel_Programa_Periodo` (entidade nova)

O Decreto 12.878 (com o 12.930) define 20 períodos de apuração do diesel; o 12.930 define sete para o GLP; o 12.995 define 14 para a MP 1.363. A declaração, o requerimento e o pagamento são **por período**. O 171 resolvia isso com datas soltas no requerimento. Você escolheu entidade própria (Q173-3).

A vigência desta tabela é a da **definição** (quando o decreto passou a valer), não a do período. Por exemplo, o Decreto 12.930 redefiniu os períodos II a XI do 12.878; a linha vigente é a do texto consolidado, e as linhas antigas **não entram na carga** (seção 14, limite 5).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Programa_Periodo` | identificador | --- |
| `ID_Combustivel_Programa_Periodo_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Combustivel_Programa_Periodo_Versao). ID_Combustivel_Programa_Periodo é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) --- identidade | O programa a que o período se aplica. |
| `Numero_Periodo` | número --- identidade | O número do inciso no decreto (I a XX no 12.878; I a XIV no 12.995). |
| `Data_Inicio_Periodo` | data | Primeiro dia do período de apuração. |
| `Data_Fim_Periodo` | data | Último dia do período de apuração (inclusive). |
| `Ato_Definicao` | texto | O decreto e o inciso que definem o período, por exemplo "Decreto 12.878, art. 2º, II, redação do Decreto 12.930". |
| `Fundamento_Legal` | texto | O artigo da MP que autoriza dividir em períodos (MP 1.340, art. 3º; MP 1.349, art. 6º). |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada, por exemplo "redefinido pelo Decreto 12.930". |

**13 campos.** A data-limite da declaração (5 dias úteis depois do fim) e a data-limite de pagamento **não são guardadas**: saem de `Data_Fim_Periodo`, de `Prazo_Declaracao_Dias_Uteis` e de `Cad_Feriado`. A MP 1.391 e o etanol **não têm períodos na carga**: o texto remete a ato da ANP que não recebi.

*Exemplo calculado.* Período VI do Decreto 12.995 (MP 1.363), de 16/08 a 31/08/2026: a declaração vence 5 dias úteis depois de 31/08, ou seja, **08/09/2026** (contam os dias 01, 02, 03 e 04 e, como 07/09 é feriado nacional, o quinto é o dia 08). Entregue nesse dia, com pagamento em 30 dias corridos da declaração, a data prevista é **08/10/2026**; passado esse dia, o ERP avisa o atraso e, no programa que atualiza pela Selic, mostra o campo `Valor_Atualizacao_Selic` para preenchimento.

## 7. Lado do beneficiário: o que muda na adesão, no item e no requerimento

**Por D-N68 e pela sua resposta à Q171-3, as entidades desta seção só entram no consolidar quando houver cliente produtor, refinaria, importador ou distribuidor que receba a subvenção.** Ficam desenhadas e com as mudanças abaixo.

### 7.1 `Cad_Participante_Adesao_Programa`: 13 campos viram 17

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Papel_No_Programa` | enumeração {produtor, importador, distribuidor_repassador} --- identidade | O papel em que a empresa aderiu. A **dupla habilitação** (produtor e importador no mesmo período) é permitida (Decreto 12.930, art. 5º, § 6º), por isso o papel entra na identidade. `distribuidor_repassador` é quem assina o termo de acesso e a declaração de repasse (seção 8). |
| `ID_Documento_Termo_Acesso` | referência (Cad_Documento), opcional | O termo de acesso do Anexo II (autorização para a ANP consultar as NF-e na Receita). |
| `ID_Documento_Declaracao_Repasse` | referência (Cad_Documento), opcional | A declaração do distribuidor de que repassa a integralidade do desconto aos revendedores (Decreto 12.930, art. 11, § 1º, II). |
| `ID_Combustivel_Programa_Apoio_Interrompido` | referência (Cad_Combustivel_Programa_Apoio), opcional | O programa de que o participante pediu interrupção para aderir a este (MP 1.363, art. 5º; Anexo III). Substitui o uso de `Observacao` para isso. |

**Efeito da adesão e da interrupção são derivados, não guardados.** `Data_Adesao` é o dia da entrega do termo; o primeiro dia de efeito sai dela, do `Dia_Util_Limite_Efeito_Desde_Inicio` do programa e do período (primeiro dia do período se entregue até o 5º ou o 10º dia útil; senão, o dia seguinte). A interrupção produz efeito no período seguinte (MP 1.363, art. 3º, § 7º; Decreto 12.930, art. 6º, § 1º).

### 7.2 `Mov_Combustivel_Subvencao_Item`: 14 campos viram 16

A entidade é, desde o 171, uma linha por **item de nota e programa**; pela sua resposta à Q173-1 isso passa a ser regra: **uma linha por programa aplicado ao item**, com identidade (`ID_Item`, `ID_Combustivel_Programa_Apoio`). Um item de diesel vendido por importador, com destino a estado que aderiu, pode ter duas linhas: a da MP 1.340 (R$ 0,32) e a da MP 1.349 (R$ 1,20), porque a segunda é paga em acréscimo (MP 1.349, art. 16, parágrafo único).

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Origem_Calculo` | enumeração {calculado_por_unidade, informado_da_apuracao_da_anp} | `calculado_por_unidade` nos programas de valor fixo. `informado_da_apuracao_da_anp` nos programas de PR e PC, onde o valor por item não existe: o item só registra o desconto e o destaque; o valor vem da declaração do período (7.3). |
| `Codigo_Base_Regionalizada` | texto, opcional | A base regional do PR e do PC em que o item foi vendido, como a ANP definir (Decreto 12.878, art. 9º). Texto, até receber o ato da ANP. |

**Campo alterado.** `Valor_Subvencao_Calculado` passa a **opcional**: vazio quando `Origem_Calculo = informado_da_apuracao_da_anp`. `Valor_Por_Unidade_Aplicado` fica na **unidade do item** já convertida (no GLP, 850,00 por tonelada vira 0,85 por quilograma) e é guardado porque a tabela pode ser corrigida.

### 7.3 `Mov_Combustivel_Subvencao_Requerimento`: 13 campos viram 15

A declaração e o requerimento de cada período de apuração são a mesma linha. O requerimento passa a apontar o **período**, e não duas datas.

| Mudança | Descrição |
|---|---|
| Saem `Competencia_Inicio` e `Competencia_Fim` | O período vem de `Cad_Combustivel_Programa_Periodo`. |
| Entra `ID_Combustivel_Programa_Periodo` | Referência (Cad_Combustivel_Programa_Periodo). O período da declaração. |
| Entra `Data_Reapresentacao`, data opcional | O dia em que o beneficiário reapresentou a declaração depois de a ANP requisitar esclarecimento (Decreto 12.995, art. 7º, § 2º; Decreto 12.878, art. 9º, § 3º). O pagamento passa a ser devido até o último dia útil do mês seguinte à reapresentação. |
| Entra `Valor_Atualizacao_Selic`, número opcional | A atualização que a ANP pagou por atraso (Decreto 12.995, art. 7º, § 5º). Informado: o ERP não calcula a Selic. |
| Entra `ID_Documento_Certidao_Regularidade`, referência (Cad_Documento) opcional | A certidão de regularidade de tributos federais, dívida ativa e FGTS que condiciona o pagamento enquanto não houver ato conjunto da Receita e da ANP (Decreto 12.995, art. 12, parágrafo único). |
| `Situacao` ganha `em_exigencia` | O domínio fica {em_preparo, protocolado, em_exigencia, pago, pago_parcialmente, glosado}. `em_exigencia`: a ANP requisitou esclarecimento. |

**Nos programas de PR e PC o `Valor_Requerido` é o valor da declaração do período**, a "demonstração do valor da subvenção a receber por dia" (Decreto 12.878, art. 4º, II): informado, porque a conta gráfica é da ANP.

**Saldo devedor com a União.** Se a conta gráfica fecha em crédito para a União, o beneficiário recolhe a diferença em até 15 dias úteis do fim da concessão (Decreto 12.878, arts. 8º, § 2º, e 13). Não criei entidade nem campo para isso: um `Valor_Pago` negativo esconderia a natureza do valor, e a obrigação é a pagar, não a receber. **Quem diz o registro é o contador (Q173-C6)**; até lá o ERP só registra o fato na `Motivo_Divergencia` do requerimento.

## 8. Repasse do distribuidor: duas entidades novas

Nos programas de PR e PC (MP 1.340 e MP 1.349) o texto não para no produtor ou importador. O **distribuidor** que compra produto subvencionado precisa (Decreto 12.930, art. 11, redação do Decreto 12.974): assinar o termo de acesso (Anexo II) e a declaração de que repassa o desconto; receber o desconto **destacado na NF-e** do produtor ou importador; **consolidar os descontos recebidos para chegar ao desconto médio por litro**; e repassar esse valor médio ao próximo elo, também na NF-e, **até o consumo integral do volume subvencionado**. A fiscalização da ANP considera custos, encargos e tributos, e as obrigações acabam com a interrupção da habilitação, o fim do último período ou o teto (art. 11, §§ 4º a 6º). O descumprimento leva às sanções da Lei 9.847/1999, depois de notificação preliminar.

O dicionário já tem as notas de entrada e de saída; falta guardar **quanto do que entrou era subvencionado, com que desconto, e quanto já foi repassado**. São duas entidades, uma de cada lado, ambas só quando houver cliente distribuidor (Q173-8). A adesão do distribuidor vive em `Cad_Participante_Adesao_Programa` com `Papel_No_Programa = distribuidor_repassador` (seção 7.1).

**`Mov_Combustivel_Subvencao_Entrada_Item`** (9 campos): o item da NF-e de entrada com produto subvencionado e o desconto que veio destacado.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Subvencao_Entrada` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) | O distribuidor, destinatário da nota. |
| `ID_Item` | referência (Mov_Nota_Fiscal_Entrada_Item) | O item de entrada. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) | O programa cujo desconto o fornecedor destacou. Um item pode ter duas linhas (MP 1.340 e MP 1.349). |
| `Quantidade_Subvencionada` | número | A parte do item que é produto subvencionado, na unidade do item (a 20 °C nos líquidos). Pode ser menor que a quantidade da nota. |
| `Desconto_Por_Unidade_Recebido` | número | O desconto por unidade que o fornecedor destacou na nota. Informado: sai do texto da nota do fornecedor. |
| `Origem_Informacao` | enumeração {texto_da_nota, informado} | `texto_da_nota` quando o ERP leu o destaque da NF-e; `informado` quando alguém digitou. |
| `Status` | enumeração {calculada, pendente_decisao, confirmada} | Padrão do `Mov_Apuracao_Tef`. `pendente_decisao` quando falta o programa, o desconto ou a adesão do distribuidor. |
| `Pendencia` | texto, opcional | A pendência, por extenso. |

**`Mov_Combustivel_Subvencao_Repasse_Item`** (9 campos): o item da NF-e de saída que leva o desconto médio ao próximo elo.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Subvencao_Repasse` | identificador | --- |
| `ID_Empresa` | referência (Cad_Empresa) | O distribuidor, emitente da nota. |
| `ID_Item` | referência (Mov_Nota_Fiscal_Saida_Item) | O item de saída. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) | O programa de que o desconto vem. |
| `Quantidade_Repassada` | número | A parte do item que é produto subvencionado repassado. |
| `Desconto_Medio_Por_Unidade_Repassado` | número | O desconto médio por unidade que a nota leva. **Guardado**, porque é o valor da nota emitida e depende do saldo e dos lotes daquele momento. |
| `Destacado_Na_Nota` | booleano, opcional | Se o desconto saiu destacado na nota. Vazio até a equipe responder a Q173-E1. |
| `Status` | enumeração {calculada, pendente_decisao, confirmada} | Padrão do `Mov_Apuracao_Tef`. |
| `Pendencia` | texto, opcional | A pendência, por extenso. |

**O que não é guardado.** O **saldo de volume subvencionado** (soma das quantidades de entrada menos a soma das repassadas, por empresa e programa) e o **desconto médio de referência** (soma de quantidade vezes desconto, dividida pela soma das quantidades) saem das duas tabelas na consulta. **O método de ponderação do texto ("valor médio") não diz** se a média é do lote, do mês ou do saldo corrente; a conta acima é a mais simples e é leitura minha (Q173-E4).

**Avisos, nunca bloqueios.** (1) Repasse que passa do saldo subvencionado: "repasse acima do volume subvencionado recebido". (2) `Desconto_Medio_Por_Unidade_Repassado` diferente da média de referência: aviso com as duas contas. (3) Programa com `Exige_Repasse_Distribuidor` e distribuidor sem adesão ativa no papel `distribuidor_repassador`: aviso. (4) Depois da interrupção da habilitação, do fim do último período ou do teto, os avisos de repasse param (art. 11, § 6º).

*Exemplo calculado (valores e datas hipotéticos).* O distribuidor recebe 100.000 l com desconto de R$ 0,60/l e 50.000 l com desconto de R$ 0,30/l. Desconto médio de referência: (100.000 × 0,60 + 50.000 × 0,30) ÷ 150.000 = 75.000 ÷ 150.000 = **R$ 0,50/l**. Vende 40.000 l subvencionados e a nota leva R$ 0,50/l (`Desconto_Medio_Por_Unidade_Repassado`); o saldo passa a 110.000 l. Se a nota levar R$ 0,40/l, o ERP avisa a diferença de R$ 0,10/l (4.000,00 no item) e o item segue `calculada`.

**Relatório, não campo.** O distribuidor também envia à ANP, a cada 14 dias, volumes adquiridos e vendidos e os valores médios de aquisição e de venda por metro cúbico (diesel) ou por tonelada (GLP), com a diferença (Decreto 12.930, art. 20, redação do 12.974). Tudo isso sai das notas; não criei campo. A Q173-E5 pergunta se o ERP precisa gerar o relatório.

## 9. MP 1.358: tipo próprio e equivalência a tributos

A MP 1.358 autoriza subvenção **equivalente às parcelas deduzidas do preço**: PIS/Pasep, Cofins e Cide-Combustíveis na gasolina e suas correntes; PIS/Pasep e Cofins no diesel de uso rodoviário (art. 1º, § 1º). O valor e o período saem de ato do Ministro, que **não recebi**; o pagamento **não pode superar o ônus** dos tributos aplicáveis (§ 3º); a vigência é de dois meses do ato, prorrogável (§ 4º); a ANP paga em até 30 dias do requerimento (art. 2º, § 2º). O Planalto marca a MP com "Vigência encerrada".

**Tipo próprio.** `Tipo_Apoio = subvencao_equivalente_a_tributo`. O valor por unidade não vem do texto; **a tabela de valor fica sem linha** até o ato chegar. O que o texto dá é **de quais tributos e de quais combustíveis** a subvenção é a equivalência, e isso é o que a nova entidade guarda.

**`Cad_Combustivel_Programa_Tributo_Equivalente`** (13 campos)

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Combustivel_Programa_Tributo_Equivalente` | identificador | --- |
| `ID_Combustivel_Programa_Tributo_Equivalente_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Combustivel_Programa_Tributo_Equivalente_Versao). ID_Combustivel_Programa_Tributo_Equivalente é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio) --- identidade | O programa. |
| `ID_Combustivel_Regime` | referência (Cad_Combustivel_Regime) --- identidade | O combustível (gasolina ou diesel). |
| `ID_Imposto` | referência (Cad_Imposto) --- identidade | O tributo cuja parcela deduzida a subvenção equivale: PIS, Cofins ou Cide-Combustíveis. |
| `Limita_Pagamento_Ao_Onus` | booleano | Verdadeiro quando o pagamento não pode superar o ônus deste tributo no combustível (MP 1.358, art. 1º, § 3º). O ERP não conhece o ônus de quem recebe; só registra e avisa quando o requerimento pede mais do que o tributo declarado. |
| `Fundamento_Legal` | texto | O artigo do ato. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |
| `Observacao` | texto, opcional | Por exemplo, "gasolina e suas correntes". |

**Cide-Combustíveis entra como imposto.** O dicionário não tinha a Cide (`Cad_Imposto` traz ICMS, IPI, PIS, Cofins, ISS, CBS, IBS e Imposto Seletivo). Entra **uma linha nova em `Cad_Imposto`**: `CIDE-COMBUSTIVEIS`, "Contribuição de Intervenção no Domínio Econômico incidente sobre combustíveis", esfera `federal`, natureza `outro`. **Não desenho alíquota da Cide**: não li texto dela, e o ERP só precisa nomeá-la para a equivalência.

**Carga:** 5 linhas, todas provisórias: gasolina com PIS, Cofins e Cide; diesel com PIS e Cofins.

## 10. Etanol hidratado: Decreto 13.119

O Decreto 13.119 (16/09/2026, regulamenta o art. 2º, §§ 5º e 6º, da LC 235/2026) é um programa de valor fixo e **cabe sem entidade nova**:

1. **Programa.** `Tipo_Apoio = subvencao_valor_fixo_por_unidade`, órgão pagador ANP, adesão exigida, desconto no preço, destaque na NF-e sem campo definido, pagamento em 30 dias corridos, aviso de 5 dias e `Dias_Carencia_Alteracao = 15`.
2. **Valor.** R$ 0,2519 por litro de `EHC`, para todos os beneficiários, de 16/09 a 15/10/2026. O fim é **leitura minha**: o texto diz "trinta dias contados da data de publicação" e a publicação é de 16/09/2026 (edição extra); contando o dia da publicação, o 30º dia é 15/10/2026. A prorrogação não consta do texto.
3. **Beneficiários.** "Produtores e cooperativas de produtores de biocombustíveis destinados ao consumo final autorizados pela ANP". O domínio `agente_cadeia_combustiveis` tem `produtor_biocombustiveis`, mas **não tem a cooperativa**: entra o valor novo `cooperativa_produtores_biocombustiveis` (seção 12).
4. **Sem período na carga.** A adesão, os períodos e a apuração vêm de ato da ANP que não recebi; o programa fica com a tabela de períodos vazia até lá.
5. **Só o etanol hidratado.** O texto não alcança o anidro nem o biodiesel.

O Decreto 13.119 cita o **Decreto 13.116 (09/09/2026)** como base de uma redução de tributação que motiva a subvenção. **Não li o 13.116**; se ele mudar a alíquota do etanol, a mudança entra por `Cad_Aliquota_Combustivel` e pelo PIS/Cofins por unidade, que já existem, e não por este desenho.

## 11. Imposto de exportação: `Cad_Imposto_Exportacao_Aliquota` (entidade nova)

A MP 1.340 criou dois impostos de exportação: **12%** sobre óleos brutos de petróleo ou de minerais betuminosos, NCM 2709, sobre o valor total das exportações, que o Comitê-Executivo de Gestão da Câmara de Comércio Exterior pode reduzir (arts. 10 e 11); e **50%** sobre o óleo diesel de uso rodoviário, NCM 2710.19.21, **enquanto perdurar a subvenção do art. 1º** (art. 12, redação da MP 1.349). O dicionário tinha só `Cad_NCM_Imposto_Seletivo`, que é de outro tributo.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Imposto_Exportacao_Aliquota` | identificador | --- |
| `ID_Imposto_Exportacao_Aliquota_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Imposto_Exportacao_Aliquota_Versao). ID_Imposto_Exportacao_Aliquota é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Classificacao_Mercadoria` | referência (Cad_Classificacao_Mercadoria) --- identidade | A NCM, de qualquer nível (vale para os descendentes): 2709 e 2710.19.21. |
| `Descricao_Produto` | texto | O produto como o ato descreve. |
| `Aliquota_Percentual` | número | A alíquota sobre o valor da exportação (12 e 50). |
| `ID_Combustivel_Programa_Apoio` | referência (Cad_Combustivel_Programa_Apoio), opcional | O programa cuja duração limita a alíquota (a subvenção da MP 1.340 no diesel). |
| `Condicao_Vigencia` | texto, opcional | A condição escrita no ato, por exemplo "enquanto perdurar a subvenção econômica de que trata o art. 1º". |
| `Pode_Ser_Reduzida_Por_Ato` | booleano | Verdadeiro quando o ato permite que um órgão reduza a alíquota (12%: sim; 50%: o texto lido não prevê). |
| `Orgao_Que_Reduz` | texto, opcional | O órgão, quando há: "Comitê-Executivo de Gestão da Câmara de Comércio Exterior" (art. 11). |
| `Fundamento_Legal` | texto | O artigo do ato. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

**15 campos.** Uma linha nova em `Cad_Imposto` (`IE`, "Imposto sobre a Exportação", esfera `federal`, natureza `outro`) nomeia o tributo para quem o referencia depois. **O ERP só registra a alíquota.** Onde incide, quem recolhe e como entra no item de exportação (`Mov_Nota_Fiscal_Saida_Item_Exportacao`) é pergunta ao contador (Q173-C4); não criei campo no item.

**Carga:** 2 linhas provisórias. A de 12% vale de 12/03/2026 e **não tem fim no texto** (31/12/9999). A de 50% vale de 12/03/2026 e termina em 31/12/2026: **leitura minha**, porque o fim da subvenção da MP 1.340 é "limitado a 31 de dezembro de 2026" (art. 1º) e pode vir antes se o teto acabar (art. 2º, § 1º).

## 12. O que entra no próximo "consolidar"

Pela sua resposta à Q171-3, o que é **parâmetro** entra agora; o que é **de quem recebe a subvenção** entra quando houver cliente (D-N68). O 173 **substitui as listas de campos do 171**: as cinco entidades do 171 entram com os campos abaixo, não com os do 171.

**10 entidades: 5 de parâmetro (88 campos) e 5 de quem recebe (66 campos).**

| Entidade | Tipo | Campos | Mudança sobre o 171 | Vigência | Módulo | Capítulo |
|---|---|---|---|---|---|---|
| `Cad_Combustivel_Programa_Apoio` | parâmetro | 29 | de 19 (+10) | sim | Motores Transversais | 5 |
| `Cad_Combustivel_Programa_Valor` | parâmetro por período | 18 | de 16 (+2 líquidos) | sim | Motores Transversais | 5 |
| `Cad_Combustivel_Programa_Periodo` | parâmetro | 13 | **nova** | sim | Motores Transversais | 5 |
| `Cad_Combustivel_Programa_Tributo_Equivalente` | parâmetro | 13 | **nova** | sim | Motores Transversais | 5 |
| `Cad_Imposto_Exportacao_Aliquota` | parâmetro | 15 | **nova** | sim | Motores Transversais | 5 |
| `Cad_Participante_Adesao_Programa` | cadastro do beneficiário | 17 | de 13 (+4) | sim | Contabilidade & Fiscal | 7 |
| `Mov_Combustivel_Subvencao_Item` | apuração por item de nota | 16 | de 14 (+2) | não | Contabilidade & Fiscal | 7 |
| `Mov_Combustivel_Subvencao_Requerimento` | requerimento e pagamento | 15 | de 13 (+2 líquidos) | não | Contabilidade & Fiscal | 7 |
| `Mov_Combustivel_Subvencao_Entrada_Item` | entrada do distribuidor | 9 | **nova** | não | Contabilidade & Fiscal | 7 |
| `Mov_Combustivel_Subvencao_Repasse_Item` | repasse do distribuidor | 9 | **nova** | não | Contabilidade & Fiscal | 7 |

Contas: parâmetros 29 + 18 + 13 + 13 + 15 = **88**; de quem recebe 17 + 16 + 15 + 9 + 9 = **66**; total **154**, contra 75 do 171. Entidades novas: 13 + 13 + 15 + 9 + 9 = **59**.

**Mantido do 171.** A alteração de `Cad_Aliquota_Combustivel` (`Carater_Vigencia` e `ID_Combustivel_Programa_Apoio`, 2 campos) e o critério novo do Motor, `adesao_programa_do_emitente`, em `campo_criterio_regra`. **Nenhum código de classificação tributária é criado.**

**Valores novos em domínio e linhas novas em tabela de apoio.**

| Onde | O que entra |
|---|---|
| `Cad_Classe_Sistema`, domínio `agente_cadeia_combustiveis` | `agente_comercio_exterior` (Agente de comércio exterior autorizado pela ANP; MP 1.340, art. 1º, § 2º, I) e `cooperativa_produtores_biocombustiveis` (Cooperativa de produtores de biocombustíveis; Decreto 13.119, art. 1º). O domínio passa de 11 para 13 valores. O produtor de derivados de petróleo é a `refinaria`; o distribuidor que importa é o `distribuidor` |
| `Cad_Imposto` | `CIDE-COMBUSTIVEIS` (seção 9) e `IE` (seção 11) |

**Cargas provisórias** (todas com `Situacao_Dado = provisorio`; só o que sai de texto oficial; detalhe no Anexo A):

| Tabela | Linhas |
|---|---|
| `Cad_Combustivel_Programa_Apoio` | 7 programas |
| `Cad_Combustivel_Programa_Valor` | 7 valores |
| `Cad_Combustivel_Programa_Periodo` | 45 períodos (20 da MP 1.340, 4 da MP 1.349 no diesel, 7 do GLP, 14 da MP 1.363) |
| `Cad_Combustivel_Programa_Tributo_Equivalente` | 5 linhas (MP 1.358) |
| `Cad_Imposto_Exportacao_Aliquota` | 2 linhas |
| `Cad_Imposto` | 2 linhas |
| `Cad_Classe_Sistema` | 2 valores |
| **Total** | **70 linhas** |

**Não carrego:** nenhum valor das notícias (inclusive o R$ 0,35 do diesel A); valor da MP 1.358 (ato do Ministro não recebido); prorrogação de 26/10; períodos da MP 1.391 e do etanol (atos da ANP não recebidos); períodos antigos do Decreto 12.878 que o 12.930 redefiniu. As tabelas de quem recebe saem **vazias**.

**Se a Q173-8 disser "sem cliente".** Entram as cinco entidades de parâmetro, a alteração de `Cad_Aliquota_Combustivel`, os domínios, as duas linhas de `Cad_Imposto` e as 70 linhas de carga. As cinco entidades de quem recebe (66 campos) ficam desenhadas.

## 13. Perguntas

### 13.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q173-5** | `Cad_Combustivel_Programa_Apoio` com `Tipo_Apoio` de quatro valores e 10 campos novos (29 no total); `Cad_Combustivel_Programa_Valor` sem `Origem_Produto` e com `Papel_Beneficiario`, `Unidade_Do_Valor` e `Valor_E_Maximo` (18 no total); o domínio de agentes com `agente_comercio_exterior` e `cooperativa_produtores_biocombustiveis`? | Sim |
| **Q173-6** | `Cad_Combustivel_Programa_Periodo` (13 campos), o requerimento apontando o período, e a carga dos 45 períodos do texto vigente (sem os períodos antigos do Decreto 12.878)? | Sim |
| **Q173-7** | Carga provisória de 70 linhas, só de texto oficial, com as quatro leituras minhas marcadas: fim do etanol em 15/10/2026, programas da MP 1.391 e do etanol sem fim no cabeçalho (o fim está no valor), programa da MP 1.358 sem fim e imposto de 50% até 31/12/2026? | Sim |
| **Q173-8** | O lado de quem recebe (adesão com 17 campos, item com 16, requerimento com 15) e o repasse do distribuidor (`Mov_Combustivel_Subvencao_Entrada_Item` e `Mov_Combustivel_Subvencao_Repasse_Item`, 9 campos cada) só entram no consolidar **quando houver cliente** (D-N68)? | Sim, só quando houver cliente |
| **Q173-9** | MP 1.358 como `subvencao_equivalente_a_tributo`, com `Cad_Combustivel_Programa_Tributo_Equivalente` (13 campos, 5 linhas na carga) e a Cide-Combustíveis como linha nova de `Cad_Imposto`, sem alíquota? | Sim |
| **Q173-10** | `Cad_Imposto_Exportacao_Aliquota` (15 campos, 2 linhas) e a linha `IE` em `Cad_Imposto`, sem campo novo no item de exportação até o contador responder a Q173-C4? | Sim |
| **Q173-11** | Aplico tudo no próximo "consolidar", junto com os documentos já aprovados (157, 150, 156, 164, 168 e 170), **substituindo o 171 por este 173**? | Sim |

### 13.2 Para o contador

| Nº | Pergunta | Provisório |
|---|---|---|
| **Q173-C1** | Subvenção recebida pelo produtor ou importador (custeio, por litro vendido): é receita? Entra na base de PIS/Cofins, IRPJ e CSLL? O Decreto 12.878 trata o PIS/Cofins sobre a receita da subvenção e o compensa pela conta gráfica (art. 3º, § 3º, II, e art. 8º, § 1º): isso confirma que há incidência? Qual a conta e o tratamento na ECF? Cabe em `Cad_Subvencao_Investimento`? (repete a Q171-C1, agora com o artigo) | Só registro; sem lançamento e sem tributo |
| **Q173-C2** | O desconto dado ao comprador por causa da subvenção (Decreto 12.995, art. 5º, I: preço deduzido do valor da subvenção) entra na base de algum tributo (ICMS ad rem, PIS/Cofins por unidade, CBS por quantidade, IRPJ do comprador)? É desconto incondicional? (repete a Q171-C2) | Não altera a base; campo próprio, fora do desconto incondicional |
| **Q173-C3** | Como o ERP identifica "diesel de uso rodoviário" (MPs 1.340, 1.349 e 1.363) e "diesel A de uso rodoviário" (Portaria MF 2.946) na nota: código ANP, NCM 2710.19.21, CFOP ou destinação do comprador? (repete a Q171-C3) | `Condicao_Aplicacao` em texto; item pendente até a regra |
| **Q173-C4** | Imposto de exportação (12% e 50%): fato gerador, base, quem recolhe e onde se registra no item de exportação? O fim do 50% acompanha o fim da subvenção da MP 1.340 ou o fim do teto? | Só a alíquota na tabela; sem campo no item |
| **Q173-C5** | O Planalto marca "Vigência encerrada" nas MPs 1.340, 1.349, 1.358 e 1.363. Isso é conversão em lei, rejeição ou perda de eficácia? O que muda nos valores a pagar e nos decretos (12.878, 12.930, 12.995)? E na MP 1.358, a subvenção equivalente a tributo é receita ou redução de custo? | A carga segue o texto de cada ato; sem tratamento |
| **Q173-C6** | Saldo devedor com a União quando a conta gráfica fecha em crédito para ela (Decreto 12.878, arts. 8º, § 2º, e 13), e a Selic paga ou devida: como se registram? | Só registro na `Motivo_Divergencia` do requerimento |
| **Q173-C7** | Subvenção a receber: reconhece-se na venda, no protocolo ou no pagamento? (repete a Q171-C9) | Título só no protocolo |
| **Q173-C8** | A partir de 27/09/2026 convivem a MP 1.363 (R$ 1,12) e a MP 1.391 (R$ 2,12)? Quem aderiu a uma pode estar na outra? E sair de um programa para entrar em outro: o que acontece com as vendas do período anterior? (junta a Q171-C4) | O item segue o programa com adesão ativa na data; havendo dois, duas linhas |

A Q171-C5 (2027) **continua em aberto**. As Q171-C6 (devolução de tributo), C7 (GLP em tonelada) e C8 (aviso de 15 dias) **ficam respondidas pelo texto**: C6 deixa de existir (a MP 1.358 não é devolução), C7 resolve-se guardando a unidade do ato, e C8 tem regra por programa (15, 10 e 5 dias; sem aviso no primeiro período da MP 1.391).

### 13.3 Para a equipe

| Nº | Pergunta |
|---|---|
| **Q173-E1** | O destaque do desconto na NF-e fora da MP 1.363: qual campo e qual frase na MP 1.391, no etanol e nos programas anteriores? Só **Informações complementares** com texto livre, ou há campo estruturado em nota técnica? Preciso do leiaute ou da NT. |
| **Q173-E2** | Algum cliente ou fornecedor da Mlegate é produtor, refinaria, importador, **distribuidor** de diesel, GLP ou etanol que adere aos programas? Isso responde à Q173-8 (e à Q171-E2). |
| **Q173-E3** | Mandar os textos que faltam: Portaria MF 2.813 e a prorrogação de 26/10; o ato do Ministro da MP 1.358; os atos da ANP (adesão, períodos e planilha da MP 1.391 e do etanol); a LC 235; o Decreto 13.116; os Decretos 12.883, 12.942, 12.974 e 12.992 em arquivo próprio; e, quando saírem, o QAV e o que valer para 2027. |
| **Q173-E4** | Método do desconto médio do distribuidor (Decreto 12.930, art. 11, § 1º, IV, redação do 12.974): média do lote, do mês ou do saldo corrente? A ANP tem modelo de planilha (Decreto 12.995, art. 6º)? |
| **Q173-E5** | O distribuidor envia à ANP, a cada 14 dias, volumes e valores médios de compra e de venda (Decreto 12.930, art. 20). O ERP precisa gerar esse relatório? |
| **Q173-E6** | O contas a receber tem tipo de título para a subvenção, com a ANP como órgão pagador? O ERP emitiu notas de diesel, GLP ou etanol em 2026 com desconto de subvenção, e precisamos do histórico? (juntam Q171-E4 e Q171-E6) |

## 14. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **O que li e como.** Li MPs, decretos e portaria nos textos do Planalto e do DOU. O **etanol (Decreto 13.119) li pela página do Senado**, que avisa não substituir o DOU. Os Decretos 12.883, 12.942, 12.974 e 12.992 só pelas redações que o texto consolidado dos outros decretos traz. **Não li:** Portaria MF 2.813, prorrogação de 26/10, ato do Ministro da MP 1.358, atos da ANP, LC 235, Decreto 13.116.
3. **O ERP não calcula a subvenção por PR e PC.** Nesses programas a ANP apura por base regional e por dia, com conta gráfica; o ERP registra a declaração e o pagamento.
4. **Não trato do tratamento contábil nem tributário** da subvenção, do imposto de exportação e da Cide (Q173-C1 a C6). O ERP só registra.
5. **Períodos antigos não entram.** O Decreto 12.930 redefiniu os períodos II a XI do 12.878 e criou os XII a XX; carrego só a redação vigente. Se o contador precisar da redação original para operações de 01/04 a 15/04/2026, a linha antiga entra como versão (a tabela é versionada).
6. **As leituras minhas** estão marcadas e vão ao contador: fim do etanol em 15/10/2026; programas da MP 1.391 e do etanol com fim em aberto no cabeçalho; programa da MP 1.358 com fim em aberto; imposto de exportação de 50% até 31/12/2026; média simples do desconto do distribuidor; `Valor_E_Maximo` vazio no R$ 0,80.
7. **O Planalto marca "Vigência encerrada" em quatro MPs** (1.340, 1.349, 1.358 e 1.363). A carga registra a vigência que o texto de cada ato fixa; o que o encerramento significa é a Q173-C5.
8. **Não achei continuidade em 2027.** O desenho funciona com ou sem programa vigente: sem linha de valor, o ERP avisa "sem valor vigente" e não calcula subvenção.

## Anexo A. Carga provisória (todas com `Situacao_Dado = provisorio`)

Só o que sai de texto oficial que li. Vigência final em 31/12/9999 quando o fim é indefinido (convenção da Fase 0). **Leitura minha** vem marcada.

### A.1 `Cad_Combustivel_Programa_Apoio`: 7 linhas

| `Codigo` | `Tipo_Apoio` | `Ato_Instituidor` | Vigência do cabeçalho | `Limite_Total_Valor` (R$) | Observação |
|---|---|---|---|---|---|
| `SUBVENCAO-DIESEL-MP-1340` | `subvencao_por_preco_de_referencia` | MP 1.340, de 12/03/2026; Decreto 12.878, de 13/03/2026 | 12/03/2026 a 31/12/2026 | 10.000.000.000,00 | Art. 1º e art. 2º da MP |
| `SUBVENCAO-DIESEL-IMPORTADOR-MP-1349` | `subvencao_por_preco_de_referencia` | MP 1.349, art. 4º, de 07/04/2026; Decreto 12.930, de 15/04/2026 | 07/04/2026 a 31/05/2026 | 4.000.000.000,00 | Prorrogável por dois meses por ato (art. 4º, § 5º), que não consta |
| `SUBVENCAO-GLP-IMPORTACAO-MP-1349` | `subvencao_por_preco_de_referencia` | MP 1.349, art. 19; Decreto 12.930, art. 19 (redações dos Decretos 12.942 e 12.992) | 01/04/2026 a 31/07/2026 | 660.000.000,00 | Entregas de 01/04 a 31/07/2026 |
| `SUBVENCAO-TRIBUTOS-MP-1358` | `subvencao_equivalente_a_tributo` | MP 1.358, de 13/05/2026 (retificada em 28/05/2026) | 13/05/2026 a 31/12/9999 (**leitura minha**: o ato do Ministro não veio) | vazio | Valor e período por ato do Ministro (art. 1º, §§ 2º e 4º) |
| `SUBVENCAO-DIESEL-MP-1363` | `subvencao_valor_fixo_por_unidade` | MP 1.363, de 30/05/2026; Decreto 12.995, de 08/06/2026 | 01/06/2026 a 31/12/2026 | vazio | Art. 1º, § 2º |
| `SUBVENCAO-DIESEL-MP-1391` | `subvencao_valor_fixo_por_unidade` | MP 1.391, de 11/09/2026; Portaria MF 2.946, de 25/09/2026 | 11/09/2026 a 31/12/9999 (**leitura minha**: o fim está no valor) | vazio | A vigência é de até 30 dias por ato |
| `SUBVENCAO-ETANOL-HIDRATADO-DEC-13119` | `subvencao_valor_fixo_por_unidade` | Decreto 13.119, de 16/09/2026 (LC 235/2026, art. 2º, §§ 5º e 6º) | 16/09/2026 a 31/12/9999 (**leitura minha**: o fim está no valor) | vazio | Só etanol hidratado |

Demais campos do cabeçalho, por programa (V = vazio):

| `Codigo` | `Orgao_Pagador` | Adesão | Desconto no preço | Destaque na nota | `Campo_Nota_Destaque` | `Veda_Cumulacao` | `Prazo_Pagamento_Dias` e unidade | `Prazo_Declaracao_Dias_Uteis` | `Aviso_Previo_Alteracao_Dias` | `Dias_Carencia_Alteracao` | `Dia_Util_Limite_Efeito_Desde_Inicio` | `Atualiza_Atraso_Pela_Selic` | `Exige_Repasse_Distribuidor` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `SUBVENCAO-DIESEL-MP-1340` | ANP | sim | sim | sim | `nao_definido_no_ato` | não | V e `ultimo_dia_util_do_mes_seguinte` | 5 | V | V | 5 | V | sim |
| `SUBVENCAO-DIESEL-IMPORTADOR-MP-1349` | ANP | sim | sim | sim | `nao_definido_no_ato` | não | V e `ultimo_dia_util_do_mes_seguinte` | 5 | V | V | V | V | sim |
| `SUBVENCAO-GLP-IMPORTACAO-MP-1349` | ANP | sim | sim | V (**não li**) | V | não | V | V | V | V | V | V | não |
| `SUBVENCAO-TRIBUTOS-MP-1358` | ANP | sim | sim | sim | `nao_definido_no_ato` | não | 30 e `dias_corridos` | V | V | V | V | V | não |
| `SUBVENCAO-DIESEL-MP-1363` | ANP | sim | sim | sim | `informacoes_complementares` | sim | 30 e `dias_corridos` | 5 | 15 | V | 5 | sim | não |
| `SUBVENCAO-DIESEL-MP-1391` | ANP | sim | sim | sim | `nao_definido_no_ato` | não | V | V | 10 | V | 10 | V | não |
| `SUBVENCAO-ETANOL-HIDRATADO-DEC-13119` | ANP | sim | sim | sim | `nao_definido_no_ato` | não | 30 e `dias_corridos` | V | 5 | 15 | V | V | não |

`Texto_Modelo_Destaque` só na MP 1.363 (frase do Decreto 12.995, art. 5º, II). `Regra_Alteracao_Valor` na MP 1.363, MP 1.391 e etanol (seção 5.1). Nos campos "não" de `Veda_Cumulacao` o texto lido não veda; não é afirmação de que é permitido.

### A.2 `Cad_Combustivel_Programa_Valor`: 7 linhas

| Programa | Combustível | `Papel_Beneficiario` | `Valor_Por_Unidade` | `Unidade_Do_Valor` | `Valor_E_Maximo` | Vigência | `Origem_Valor` | `Data_Publicacao` | Artigo |
|---|---|---|---|---|---|---|---|---|---|
| `SUBVENCAO-DIESEL-MP-1340` | `OLEO_DIESEL` | `qualquer` | 0,3200 | litro | sim | 12/03/2026 a 31/12/2026 | `medida_provisoria` | 12/03/2026 | MP 1.340, art. 1º; Decreto 12.878, art. 8º, § 6º |
| `SUBVENCAO-DIESEL-MP-1340` | `OLEO_DIESEL` | `produtor` | 0,8000 | litro | vazio | 07/04/2026 a 31/05/2026 | `medida_provisoria` | 07/04/2026 | MP 1.340, art. 1º-A (MP 1.349, art. 15); Decreto 12.930, art. 15 |
| `SUBVENCAO-DIESEL-IMPORTADOR-MP-1349` | `OLEO_DIESEL` | `importador` | 1,2000 | litro | sim | 07/04/2026 a 31/05/2026 | `medida_provisoria` | 07/04/2026 | MP 1.349, art. 4º; Decreto 12.930, art. 8º, parágrafo único |
| `SUBVENCAO-GLP-IMPORTACAO-MP-1349` | `GLP` | `qualquer` | 850,0000 | tonelada | sim | 01/04/2026 a 31/07/2026 | `medida_provisoria` | 07/04/2026 | MP 1.349, art. 19, § 1º; Decreto 12.930, art. 19, § 1º |
| `SUBVENCAO-DIESEL-MP-1363` | `OLEO_DIESEL` | `qualquer` | 1,1200 | litro | vazio | 01/06/2026 a 31/12/2026 | `medida_provisoria` | 30/05/2026 | MP 1.363, art. 1º |
| `SUBVENCAO-DIESEL-MP-1391` | `OLEO_DIESEL` | `qualquer` | 2,1200 | litro | vazio | 27/09/2026 a 26/10/2026 | `portaria` | 25/09/2026 | Portaria MF 2.946, arts. 1º, 2º e 4º |
| `SUBVENCAO-ETANOL-HIDRATADO-DEC-13119` | `EHC` | `qualquer` | 0,2519 | litro | vazio | 16/09/2026 a 15/10/2026 (**leitura minha**) | `decreto` | 16/09/2026 | Decreto 13.119, art. 2º |

`Condicao_Aplicacao`: "diesel de uso rodoviário" nas linhas da MP 1.340 e da MP 1.363; "diesel de uso rodoviário destinado a estado ou ao Distrito Federal que aderiu (R$ 0,60 da União e R$ 0,60 do ente)" na MP 1.349; "diesel A de uso rodoviário; prorrogável por igual período" na MP 1.391; "importação de GLP" no GLP; "etanol hidratado combustível" no etanol. `ID_Tipo_Agente` vazio em todas. **Como os valores somam.** O R$ 0,80 é acréscimo ao R$ 0,32 (soma R$ 1,12 ao produtor de 07/04 a 31/05/2026) e o R$ 1,20 é pago em acréscimo ao R$ 0,32 (MP 1.349, art. 16, parágrafo único). A soma é feita pelas linhas de item (seção 7.2: uma linha por programa aplicado), não por campo.

### A.3 `Cad_Combustivel_Programa_Periodo`: 45 linhas

`Situacao_Dado = provisorio`; `Vigencia_Fim` = 31/12/9999. `Vigencia_Inicio` é a data do decreto que deu a redação vigente da linha: 13/03/2026 (período I do Decreto 12.878); 15/04/2026 (períodos II a XX do 12.878 na redação do 12.930, e os quatro da MP 1.349); 30/05/2026 (GLP, redação do Decreto 12.992); 09/06/2026 (MP 1.363; DOU de 09/06/2026). Para os decretos, a data é a do decreto: **a data de publicação no DOU só conferi no Decreto 12.995**.

**A.3.1 MP 1.340, diesel: 20 períodos (Decreto 12.878, art. 2º, redação do Decreto 12.930)**

| Nº | Início | Fim | Ato de definição |
|---|---|---|---|
| I | 12/03/2026 | 31/03/2026 | Decreto 12.878, art. 2º, I (original) |
| II | 01/04/2026 | 06/04/2026 | Decreto 12.878, art. 2º, II, redação do Decreto 12.930 |
| III | 07/04/2026 | 19/04/2026 | Decreto 12.878, art. 2º, III, redação do Decreto 12.930 |
| IV | 20/04/2026 | 30/04/2026 | Decreto 12.878, art. 2º, IV, redação do Decreto 12.930 |
| V | 01/05/2026 | 15/05/2026 | Decreto 12.878, art. 2º, V, redação do Decreto 12.930 |
| VI | 16/05/2026 | 31/05/2026 | Decreto 12.878, art. 2º, VI, redação do Decreto 12.930 |
| VII | 01/06/2026 | 15/06/2026 | Decreto 12.878, art. 2º, VII, redação do Decreto 12.930 |
| VIII | 16/06/2026 | 30/06/2026 | Decreto 12.878, art. 2º, VIII, redação do Decreto 12.930 |
| IX | 01/07/2026 | 15/07/2026 | Decreto 12.878, art. 2º, IX, redação do Decreto 12.930 |
| X | 16/07/2026 | 31/07/2026 | Decreto 12.878, art. 2º, X, redação do Decreto 12.930 |
| XI | 01/08/2026 | 15/08/2026 | Decreto 12.878, art. 2º, XI, redação do Decreto 12.930 |
| XII | 16/08/2026 | 31/08/2026 | Decreto 12.878, art. 2º, XII, redação do Decreto 12.930 |
| XIII | 01/09/2026 | 15/09/2026 | Decreto 12.878, art. 2º, XIII, redação do Decreto 12.930 |
| XIV | 16/09/2026 | 30/09/2026 | Decreto 12.878, art. 2º, XIV, redação do Decreto 12.930 |
| XV | 01/10/2026 | 15/10/2026 | Decreto 12.878, art. 2º, XV, redação do Decreto 12.930 |
| XVI | 16/10/2026 | 31/10/2026 | Decreto 12.878, art. 2º, XVI, redação do Decreto 12.930 |
| XVII | 01/11/2026 | 15/11/2026 | Decreto 12.878, art. 2º, XVII, redação do Decreto 12.930 |
| XVIII | 16/11/2026 | 30/11/2026 | Decreto 12.878, art. 2º, XVIII, redação do Decreto 12.930 |
| XIX | 01/12/2026 | 15/12/2026 | Decreto 12.878, art. 2º, XIX, redação do Decreto 12.930 |
| XX | 16/12/2026 | 31/12/2026 | Decreto 12.878, art. 2º, XX, redação do Decreto 12.930 |

**A.3.2 MP 1.349, diesel do importador: 4 períodos** (os da MP 1.340 que cabem em 07/04 a 31/05/2026, pelo Decreto 12.930, art. 2º)

| Nº | Início | Fim | Ato de definição |
|---|---|---|---|
| III | 07/04/2026 | 19/04/2026 | Decreto 12.930, art. 2º, que remete ao Decreto 12.878, art. 2º, III |
| IV | 20/04/2026 | 30/04/2026 | Decreto 12.930, art. 2º, que remete ao Decreto 12.878, art. 2º, IV |
| V | 01/05/2026 | 15/05/2026 | Decreto 12.930, art. 2º, que remete ao Decreto 12.878, art. 2º, V |
| VI | 16/05/2026 | 31/05/2026 | Decreto 12.930, art. 2º, que remete ao Decreto 12.878, art. 2º, VI |

**A.3.3 MP 1.349, GLP: 7 períodos** (Decreto 12.930, art. 19, § 3º, redações dos Decretos 12.942 e 12.992)

| Nº | Início | Fim | Ato de definição |
|---|---|---|---|
| I | 01/04/2026 | 30/04/2026 | Decreto 12.930, art. 19, § 3º, I |
| II | 01/05/2026 | 15/05/2026 | Decreto 12.930, art. 19, § 3º, II |
| III | 16/05/2026 | 31/05/2026 | Decreto 12.930, art. 19, § 3º, III |
| IV | 01/06/2026 | 15/06/2026 | Decreto 12.930, art. 19, § 3º, IV |
| V | 16/06/2026 | 30/06/2026 | Decreto 12.930, art. 19, § 3º, V |
| VI | 01/07/2026 | 15/07/2026 | Decreto 12.930, art. 19, § 3º, VI |
| VII | 16/07/2026 | 31/07/2026 | Decreto 12.930, art. 19, § 3º, VII |

**A.3.4 MP 1.363, diesel: 14 períodos** (Decreto 12.995, art. 2º)

| Nº | Início | Fim | Ato de definição |
|---|---|---|---|
| I | 01/06/2026 | 15/06/2026 | Decreto 12.995, art. 2º, I |
| II | 16/06/2026 | 30/06/2026 | Decreto 12.995, art. 2º, II |
| III | 01/07/2026 | 15/07/2026 | Decreto 12.995, art. 2º, III |
| IV | 16/07/2026 | 31/07/2026 | Decreto 12.995, art. 2º, IV |
| V | 01/08/2026 | 15/08/2026 | Decreto 12.995, art. 2º, V |
| VI | 16/08/2026 | 31/08/2026 | Decreto 12.995, art. 2º, VI |
| VII | 01/09/2026 | 15/09/2026 | Decreto 12.995, art. 2º, VII |
| VIII | 16/09/2026 | 30/09/2026 | Decreto 12.995, art. 2º, VIII |
| IX | 01/10/2026 | 15/10/2026 | Decreto 12.995, art. 2º, IX |
| X | 16/10/2026 | 31/10/2026 | Decreto 12.995, art. 2º, X |
| XI | 01/11/2026 | 15/11/2026 | Decreto 12.995, art. 2º, XI |
| XII | 16/11/2026 | 30/11/2026 | Decreto 12.995, art. 2º, XII |
| XIII | 01/12/2026 | 15/12/2026 | Decreto 12.995, art. 2º, XIII |
| XIV | 16/12/2026 | 31/12/2026 | Decreto 12.995, art. 2º, XIV |

### A.4 `Cad_Combustivel_Programa_Tributo_Equivalente`: 5 linhas

Programa `SUBVENCAO-TRIBUTOS-MP-1358`; `Limita_Pagamento_Ao_Onus` = verdadeiro; `Fundamento_Legal` "MP 1.358, art. 1º, § 1º e § 3º"; vigência de 13/05/2026 a 31/12/9999.

| Combustível | Tributo (`Cad_Imposto`) | `Observacao` |
|---|---|---|
| `GASOLINA` | PIS | Gasolinas e suas correntes (art. 1º, § 1º, I) |
| `GASOLINA` | COFINS | Gasolinas e suas correntes (art. 1º, § 1º, I) |
| `GASOLINA` | `CIDE-COMBUSTIVEIS` | Gasolinas e suas correntes (art. 1º, § 1º, I) |
| `OLEO_DIESEL` | PIS | Óleo diesel de uso rodoviário (art. 1º, § 1º, II) |
| `OLEO_DIESEL` | COFINS | Óleo diesel de uso rodoviário (art. 1º, § 1º, II) |

### A.5 `Cad_Imposto_Exportacao_Aliquota`: 2 linhas

| NCM | `Descricao_Produto` | `Aliquota_Percentual` | Programa | `Pode_Ser_Reduzida_Por_Ato` | `Orgao_Que_Reduz` | Vigência | Artigo |
|---|---|---|---|---|---|---|---|
| 2709 | Óleos brutos de petróleo ou de minerais betuminosos | 12 | vazio | sim | Comitê-Executivo de Gestão da Câmara de Comércio Exterior | 12/03/2026 a 31/12/9999 | MP 1.340, arts. 10 e 11 |
| 2710.19.21 | Óleo diesel de uso rodoviário (redação da MP 1.349, de 07/04/2026) | 50 | `SUBVENCAO-DIESEL-MP-1340` | não | vazio | 12/03/2026 a 31/12/2026 (**leitura minha**) | MP 1.340, art. 12, redação da MP 1.349, art. 15 |

`Condicao_Vigencia` da segunda linha: "enquanto perdurar a subvenção econômica de que trata o art. 1º". Entre 12/03 e 06/04/2026 o art. 12 dizia só "óleo diesel", sem "de uso rodoviário"; a linha registra a redação vigente e o `Motivo_Vigencia` cita a mudança.

### A.6 `Cad_Imposto`: 2 linhas novas

| `Sigla` | `Nome` | `Esfera` | `Natureza` |
|---|---|---|---|
| `CIDE-COMBUSTIVEIS` | Contribuição de Intervenção no Domínio Econômico incidente sobre combustíveis | `federal` | `outro` |
| `IE` | Imposto sobre a Exportação | `federal` | `outro` |

### A.7 `Cad_Classe_Sistema`: 2 valores novos em `agente_cadeia_combustiveis`

`agente_comercio_exterior` (Agente de comércio exterior autorizado pela ANP) e `cooperativa_produtores_biocombustiveis` (Cooperativa de produtores de biocombustíveis).

## Anexo B. Cobertura: o que cada ato pede e onde está

| Ato e artigo | O que pede | Onde está |
|---|---|---|
| MP 1.340, art. 1º; Decreto 12.878, art. 1º | R$ 0,32/l, de 12/03 a 31/12/2026, para produtores, importadores e distribuidores que importam | `Cad_Combustivel_Programa_Valor`; `Cad_Participante_Autorizacao_Anp` (tipos `refinaria`, `importador`, `distribuidor`, `agente_comercio_exterior`) |
| MP 1.340, art. 1º-A; Decreto 12.930, art. 15 | R$ 0,80/l a mais, só produtores, 07/04 a 31/05 | `Papel_Beneficiario = produtor` |
| MP 1.340, art. 2º; MP 1.349, art. 5º; Decreto 12.930, art. 19 | Tetos de R$ 10 bi, R$ 4 bi e R$ 660 mi | `Limite_Total_Valor` |
| MP 1.340, art. 3º; MP 1.349, art. 6º; Decretos 12.878 e 12.930 (arts. 2º); Decreto 12.995, art. 2º | Períodos de apuração | `Cad_Combustivel_Programa_Periodo` |
| MP 1.340, art. 5º; MP 1.363, art. 3º; MP 1.391, art. 3º | Adesão por termo; efeito desde o 1º dia se entregue até o 5º ou o 10º dia útil; interrupção no período seguinte | `Cad_Participante_Adesao_Programa`; `Dia_Util_Limite_Efeito_Desde_Inicio` (efeito derivado) |
| MP 1.340, art. 6º e art. 7º; Decreto 12.878, arts. 3º, 7º e 8º | PR, PC e conta gráfica por base regional | `Tipo_Apoio = subvencao_por_preco_de_referencia`; `Codigo_Base_Regionalizada`; **o ERP não calcula** |
| Decreto 12.878, art. 9º; Decreto 12.995, art. 7º | Declaração em 5 dias úteis; pagamento; reapresentação | `Prazo_Declaracao_Dias_Uteis`; `Unidade_Prazo_Pagamento`; `Data_Reapresentacao`; requerimento por período |
| Decreto 12.995, art. 7º, § 5º, e art. 9º | Selic sobre o atraso e sobre a restituição | `Atualiza_Atraso_Pela_Selic`; `Valor_Atualizacao_Selic` |
| Decreto 12.995, art. 12 | Certidão de regularidade | `ID_Documento_Certidao_Regularidade` |
| Decreto 12.878, arts. 8º, § 2º, e 13 | Saldo devedor com a União | Q173-C6; sem campo |
| MP 1.340, art. 10; MP 1.349, art. 4º, § 1º | Importador de diesel para estado que aderiu, R$ 0,60 da União e R$ 0,60 do ente | `Condicao_Aplicacao`; valor de R$ 1,20 |
| MP 1.349, art. 16, parágrafo único | R$ 1,20 em acréscimo ao R$ 0,32 | Uma linha de item por programa (Q173-1) |
| MP 1.349, art. 10, § 3º; Decreto 12.930, art. 11 | Repasse do desconto pelo distribuidor, com média por litro na NF-e | `Exige_Repasse_Distribuidor`; entidades da seção 8 |
| Decreto 12.930, art. 20 | Informações do distribuidor à ANP a cada 14 dias | Relatório, sem campo (Q173-E5) |
| MP 1.349, art. 19; Decreto 12.930, art. 19 | GLP até R$ 850/t, entregas de 01/04 a 31/07 | `Unidade_Do_Valor = tonelada`; `Valor_E_Maximo` |
| MP 1.358, art. 1º | Subvenção equivalente a PIS, Cofins e Cide; pagamento limitado ao ônus | `subvencao_equivalente_a_tributo`; `Cad_Combustivel_Programa_Tributo_Equivalente`; `CIDE-COMBUSTIVEIS` |
| MP 1.363, arts. 1º a 5º; Decreto 12.995 | R$ 1,12/l, 14 períodos, adesão, aviso de 15 dias, desconto exato, frase na NF-e, 30 dias, Selic, interrupção das MPs anteriores | Programa, valor, período, `Texto_Modelo_Destaque`, `ID_Combustivel_Programa_Apoio_Interrompido` |
| MP 1.391, arts. 1º a 3º; Portaria MF 2.946 | Valor por ato, 30 dias prorrogáveis, aviso de 10 dias, R$ 2,12 por litro de diesel A | `Regra_Alteracao_Valor`; valor de 27/09 a 26/10/2026 |
| Decreto 13.119, arts. 1º a 5º | R$ 0,2519/l de etanol hidratado, 30 dias, aviso de 5 dias, carência de 15 | Programa e valor; `Dias_Carencia_Alteracao`; `cooperativa_produtores_biocombustiveis` |
| MP 1.340, arts. 10 a 12 | Imposto de exportação de 12% e de 50% | `Cad_Imposto_Exportacao_Aliquota`; `IE` em `Cad_Imposto` |
| MP 1.340, art. 6º, § 3º; MP 1.363, art. 2º | Desconto exato no preço de venda | `Exige_Desconto_No_Preco`; `Valor_Desconto_Concedido` e o aviso de diferença |
| Tratamento tributário e contábil da subvenção | Base de tributos, receita, ECF | **Fora** deste desenho (Q173-C1, C2, C5 e C6) |
| Continuidade em 2027 | Não achei | O desenho funciona sem programa vigente |

# Origem: documento 194

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Portaria MF 3.074/2026 e Portaria Conjunta MF/CGIBS 14/2026: Conferência da Carga dos Combustíveis — Documento 194

*Você enviou, sem mensagem, 16 PDFs. Li todos. Só dois mudam alguma coisa para o dicionário: a **Portaria MF nº 3.074, de 09/10/2026** (alíquotas da CBS dos combustíveis) e a **Portaria Conjunta MF/CGIBS nº 14, de 02/10/2026** (metodologia de cálculo da carga), que eu tinha pedido na Q170-9. Os outros 14 arquivos são cópias da conjunta e atos internos do Comitê Gestor. Este documento confere a carga do documento 170 contra o texto oficial, responde parte das perguntas ao contador do 170 e traz um achado sobre a faixa de 40% a 90% dos biocombustíveis. É **proposta**: **nada foi aplicado ao dicionário** (revisão 34: 1.135 entidades e 12.739 campos; com os documentos 189 a 192 aprovados, 1.137 e 12.759).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **Os oito valores da carga do documento 170 estão certos.** A Portaria MF 3.074 traz os mesmos oito números, com as mesmas unidades e as mesmas ressalvas. Nenhum valor muda. A carga continua `provisorio` até o contador validar, mas deixa de ser "fonte secundária": passa a ser **texto oficial lido**.
- **A Portaria Conjunta 14 não exige entidade nem campo novo.** Ela só define como a RFB (CBS) e o CGIBS (IBS) calculam e reajustam as alíquotas a cada ano. O dicionário já guarda a alíquota por versão, com ato, data e vigência.
- **Achado:** na Portaria 3.074, o EAC e o EHC têm alíquota de R$ 0,1922 e a gasolina, R$ 0,7925. A razão é **24,25%**, **abaixo do piso de 40%** que a LC 214 (art. 175, § 1º) e o Decreto (art. 476, na redação do Decreto 13.133) põem para os biocombustíveis. O B100 (R$ 0,1480 contra R$ 0,3515 do diesel) fica em 42,11%, dentro da faixa. O ERP **não confere** a faixa nas alíquotas oficiais; proponho levar a dúvida à Receita (**pergunta 29**).
- **A janela de 01/01 a 07/01/2027 continua.** A portaria "produz efeitos a partir do nonagésimo primeiro dia contado da data de sua publicação". Mantenho 08/01/2027; se a contagem incluir o dia da publicação, seria 07/01/2027. Vai ao contador (C161).
- **A Q170-C8 está respondida pelo texto:** o IBS dos combustíveis só entra em 2029 (conjunta, art. 1º, § 1º). Nenhuma linha de IBS em 2027 e 2028.
- **Pergunta nova ao contador (C225):** o art. 13 da conjunta fixa o IBS do EAC e do B100 **destinados à mistura obrigatória** em 90% da alíquota do fóssil. Falta saber o que vale fora da mistura.
- **Contagem inalterada:** 1.137 entidades e 12.759 campos (documentos 189 a 192).

## 2. O que chegou

| Arquivos | O que são | O que fiz |
|---|---|---|
| 1 | **Portaria MF nº 3.074/2026**, visão multivigente da Receita (3 páginas) | Li e conferi a carga (seção 3) |
| 3 | **Portaria Conjunta MF/CGIBS nº 14/2026**: a versão do DOU de 05/10/2026 (edição 188, seção 1, p. 50) e duas cópias idênticas do SEI/MGI, enviadas com nomes diferentes | Comparei: **o texto é o mesmo**; mudam só o cabeçalho e a assinatura. Li a do DOU (seção 4) |
| 12 | **Portarias CGIBS nº 1 a 12/2026**: eleição e posse da Presidência, do Diretor-Executivo, dos diretores e da Segunda Vice-Presidente; designação de contador, da equipe do orçamento de 2027 e da equipe de tesouraria; rol das Comissões de Trabalho; rol de servidores cedidos (nº 7, 10 e 11) | **Nada a aplicar** (seção 7) |

Somam os 16 arquivos: 1 + 3 + 12.

## 3. Portaria MF 3.074 contra a carga do documento 170

A portaria é de 09/10/2026 (DOU, seção 1-B, p. 2), assinada pelo Ministro com base no Decreto 13.133, da mesma data. O art. 1º divulga as alíquotas "incidentes sobre operações, ainda que iniciadas no exterior" com os combustíveis do art. 259, incisos I a VIII, do Decreto 12.955.

| Combustível (inciso do art. 259) | Unidade | Valor na portaria (R$) | Valor na carga (R$) | Ressalva na portaria | Resultado |
|---|---|---|---|---|---|
| I, gasolina e suas correntes | litro | 0,7925 | 0,7925 | nenhuma | **Confere** |
| II, EAC | litro | 0,1922 | 0,1922 | nenhuma | **Confere** |
| III, óleo diesel e suas correntes | litro | 0,3515 | 0,3515 | nenhuma | **Confere** |
| IV, B100 | litro | 0,1480 | 0,1480 | exceto o produzido com matéria-prima da agricultura familiar | **Confere** |
| V, GLP, inclusive o GLGN | quilograma | 0,1677 | 0,1677 | exceto o de uso doméstico envasado em recipientes de até 13 kg | **Confere** |
| VI, EHC | litro | 0,1922 | 0,1922 | nenhuma | **Confere** |
| VII, QAV | litro | 0,0712 | 0,0712 | nenhuma | **Confere** |
| VIII, óleo combustível | quilograma | 0,3403 | 0,3403 | nenhuma | **Confere** |

Outros pontos do texto:

- **Art. 1º, parágrafo único:** os combustíveis líquidos vendidos por volume têm como base de cálculo o volume **convertido a 20 °C**. É a regra que a Q170-E1 já supunha (o item guarda a quantidade ambiente e a tributada). Agora está em dois atos (esta portaria e o art. 1º, § 2º, da conjunta).
- **Art. 2º:** a Secretaria de Política Econômica deve monitorar os preços até o fim de 2026 e propor subvenções e ajustes na metodologia. Não muda o ERP; se sair subvenção, ela cai nos programas do documento 173.
- **Art. 3º:** "entra em vigor na data de sua publicação e produz efeitos a partir do nonagésimo primeiro dia contado da data de sua publicação". O documento 170 usou **08/01/2027** (publicação mais 91 dias, sem contar o dia da publicação). Contando o dia da publicação como o primeiro, o 91º dia seria **07/01/2027**. O texto não diz qual. Fica no C161.
- **Anexo:** os valores têm quatro casas, a mesma precisão de `Valor_Aliquota_Por_Unidade`.
- **Não traz** alíquota para o gás natural processado, o biometano e o GNV (só entram em 2033), nem para o IBS.

## 4. Portaria Conjunta MF/CGIBS 14: o que muda no desenho

A conjunta (arts. 1º a 18) trata só da **metodologia** de fixação da carga de referência. Nenhum artigo cria dado que o ERP precise guardar além do valor publicado.

| Artigos | O que diz | Efeito no dicionário |
|---|---|---|
| 1º, § 1º | CBS para vigência a partir de 2027; **IBS a partir de 2029**; alíquotas uniformes, específicas por unidade e diferenciadas por produto | Responde a Q170-C8: nenhuma linha de IBS em 2027 e 2028 |
| 1º, § 2º | A carga é expressa nas unidades do art. 260, §§ 3º e 4º, do Regulamento; líquidos por volume a 20 °C | Já coberto (`ID_Unidade_Medida`; item com quantidade tributada) |
| 3º a 6º | CBS de 2027 = carga direta (média de jul/2025 a jun/2026, em preços de jul/2026, mais a meta de inflação de 3% para 2027) + carga indireta (2025, IPCA de jan a jul/2026); de 2028 em diante, reajuste pela variação do PMPF | Nenhum. O ERP lê o valor publicado, não recalcula |
| 7º a 10 | IBS: teto de 10% (2029), 20% (2030), 30% (2031), 40% (2032) e 100% (2033 em diante) da carga de referência | Nenhum. É teto para quem fixa; o ERP só lê o valor |
| 11 | A alíquota do IBS se divide entre estadual e municipal na proporção das alíquotas de referência | Já coberto: `Ente_Competente` no IBS (documento 170) |
| 12 a 14 | Biocombustíveis: 40% a 90% da alíquota do fóssil; **EAC e B100 de mistura obrigatória têm IBS de 90%** do fóssil (gasolina A e diesel A); diferencial mínimo do EHC com dados de jul/2023 a jun/2024 | Nenhum campo (seções 5 e 6) |
| 15 e 16 | A RFB calcula a CBS e o CGIBS, o IBS; conferência técnica conjunta 30 dias antes da divulgação, a partir de 2027 | `Origem_Valor` já tem `ato_ministro` e `ato_cgibs` |
| 17 | Alíquotas fixadas e reajustadas no ano anterior e divulgadas, de preferência, até 30/09; majoração só com a anterioridade | Já coberto: `Data_Publicacao`, vigência por versão e o aviso de majoração antes do 91º dia |

## 5. Achado: a faixa de 40% a 90% e a Portaria 3.074

A LC 214 (art. 175, § 1º), que li nos arquivos do projeto, diz em resumo que as alíquotas do IBS e da CBS dos biocombustíveis não podem ficar abaixo de 40% nem acima de 90% das alíquotas dos fósseis comparados. O Decreto 12.955 repete a regra para a CBS no art. 476, na redação do Decreto 13.133, e acrescenta "observado o disposto no art. 472, parágrafo único, inciso II" (preços de mercado, considerando as equivalências energéticas). A conta com os números da portaria:

| Par comparado (Decreto, art. 472) | Biocombustível (R$/litro) | Fóssil (R$/litro) | Razão bruta |
|---|---|---|---|
| EAC com a gasolina A | 0,1922 | 0,7925 | **24,25%** |
| EHC com a gasolina C | 0,1922 | 0,7925 | **24,25%** |
| B100 com o diesel A | 0,1480 | 0,3515 | **42,11%** |

Duas leituras possíveis: (a) a faixa vale sobre a alíquota **bruta**, e a portaria deixa o EAC e o EHC abaixo do piso; (b) a faixa vale depois de ajustar pela equivalência energética e pelos preços, e a conta bruta não serve. O texto não diz qual é. O fator de equivalência **não está** em nenhum dos 16 arquivos.

**O que o ERP faz:** nada. A alíquota que vale é a que o Ministro divulgou; o ERP não confere a faixa em linha `ato_ministro`. Os campos `Percentual_Minimo_Sobre_Fossil`, `Percentual_Maximo_Sobre_Fossil` e `Fator_Equivalencia_Energetica` ficam como estão (informativos; o fator segue vazio). **Leitura minha:** o aviso de faixa só existiria para linha `calculo_provisorio` digitada pelo usuário, e hoje o fator vazio já impede a conferência (Q170-C6).

**Proposta (Q194-2):** levar a dúvida à Receita como **pergunta 29** do conjunto do documento 179, no mesmo formato das anteriores. O texto pronto está no `.zip`.

## 6. As perguntas ao contador do documento 170, à luz do texto

| Item (documento 188) | O que o texto novo traz | Situação |
|---|---|---|
| **C161** (Q170-C1, janela de 01/01 a 07/01/2027) | A portaria entra em vigor na publicação e produz efeitos no "91º dia contado da publicação"; a conjunta não trata da transição | **Segue aberta**; o texto confirma o prazo, não o que vale nos dias antes. Soma-se a dúvida da contagem (07 ou 08/01/2027) |
| **C165** (Q170-C5, ressalvas) | O anexo traz as duas ressalvas (B100 da agricultura familiar; GLP de uso doméstico até 13 kg). A LC 214 (art. 175, § 6º) permite ao Poder Executivo reduzir a alíquota do B100 da agricultura familiar. **Nenhum ato lido traz a alíquota dos casos excluídos** | Segue aberta |
| **C166** (Q170-C6, faixa) | A conjunta (art. 12) repete a faixa e manda considerar a equivalência energética; **não publica o fator**. Os números da portaria põem o EAC e o EHC em 24,25% (seção 5) | Segue aberta, com o achado |
| **C168** (Q170-C8, IBS em 2027 e 2028) | A conjunta (art. 1º, § 1º) fixa o IBS dos combustíveis a partir de 2029 | **Respondida pelo texto**; o contador confirma |
| **C225** (nova) | O art. 13 da conjunta põe o IBS do EAC e do B100 **destinados à mistura obrigatória** em 90% da alíquota da gasolina A e do diesel A e dispensa carga própria | Pergunta nova: o que vale para o EAC e o B100 fora da mistura, e como a nota identifica o destino |

Os itens vão para o documento 188 (Parte 4 e Parte 6), que passa a ter **225 perguntas**. O que o ERP faz enquanto isso está escrito em cada item.

## 7. As Portarias CGIBS nº 1 a 12

São atos de organização do Comitê Gestor: eleição e posse da Presidência (nº 1), designação de contador para 2026 (nº 2), rol das Comissões de Trabalho (nº 3, revogada pela nº 4), posse do Diretor-Executivo (nº 5), equipe do orçamento de 2027 (nº 6), servidores cedidos (nº 7, 10 e 11), posse dos diretores e da Segunda Vice-Presidente (nº 8 e 9) e equipe de tesouraria (nº 12). **Nenhuma cria obrigação para o contribuinte nem dado para o ERP.** Os nomes de pessoas das listas **não entram** no dicionário nem na memória do projeto. Dispensadas, a menos que você diga o contrário.

## 8. O que muda no dicionário e na carga (se aprovado)

| Item | Mudança | Efeito |
|---|---|---|
| `Cad_Aliquota_Combustivel`, 8 linhas de CBS | **Só o texto** de `Observacao` da carga: de "fonte secundária (texto não lido)" para "Portaria MF 3.074/2026, texto oficial lido em 09/11/2026 (visão multivigente da RFB); nenhuma linha de IBS". `Situacao_Dado` segue `provisorio` | Nenhum campo novo |
| `Cad_Aliquota_Combustivel.Fundamento_Legal` (texto) | Acrescentar "Portaria Conjunta MF/CGIBS nº 14/2026" ao fundamento das linhas | Nenhum campo novo |
| Documento 170, seção 1, achado 1 e `Q170-9` | O texto da portaria foi lido; a Q170-9 está atendida | Só texto |
| Aviso do Motor (majoração antes do 91º dia) | Sem mudança; a linha já carrega 08/01/2027 | Nenhum |

**Contagem: nenhuma entidade nem campo novo.** Aprovados os documentos 189 a 192: **1.137 entidades e 12.759 campos**.

## 9. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q194-1** | Trocar, na carga das 8 linhas de CBS, a observação "fonte secundária" por "texto oficial lido" (valores iguais, ainda provisórios até o contador validar) e acrescentar a conjunta 14 ao fundamento? | **Sim** |
| **Q194-2** | Levar à Receita a dúvida da faixa de 40% a 90% (EAC e EHC a 24,25%) como **pergunta 29** do conjunto do documento 179 (que passa a 29)? | **Sim** |
| **Q194-3** | Manter **08/01/2027** como início de efeito da carga, até o contador responder a contagem (C161)? | **Sim** |
| **Q194-4** | Não criar campo para a regra de 90% do IBS do art. 13 da conjunta: o ERP guarda só o valor que o CGIBS publicar a partir de 2029? | **Sim** |

## 10. Para o contador

C161, C165, C166 e C168 do documento 188 passam a trazer o que o texto diz; a **C225** é nova. O documento 188 tem **225 perguntas**.

## 11. Limites do que eu li

- Li a Portaria MF 3.074 pela **visão multivigente da Receita** ("este texto não substitui o publicado oficialmente") e a conjunta pelo DOU de 05/10/2026 ("não substitui a versão certificada"). Não vi a edição certificada da 3.074.
- As razões de 24,25% e 42,11% são **contas minhas** com os números do anexo; não são dado da portaria.
- **Não sei** o fator de equivalência energética, nem se há ato que o publique, nem se a faixa é sobre a alíquota bruta ou a ajustada.
- **Não sei** qual alíquota vale para o B100 da agricultura familiar e para o GLP doméstico de até 13 kg: a portaria só os exclui.
- A contagem do 91º dia (07 ou 08/01/2027) é leitura minha.
- Não conferi o Decreto 13.133 em arquivo próprio; usei as redações dele que aparecem no Decreto 12.955 consolidado.
- Os 12 atos do CGIBS foram lidos só para ver se criam dado para o ERP; as listas de nomes, só por amostra.
- Nenhuma recomendação foi confirmada pelo contador.

# Origem: documento 218

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho do Bloco 1 de combustíveis e usina: livro de movimentação, bombas, bicos, leituras e produção da usina (registros 1300 a 1391 e C171) — Documento 218

*Responde à Q167-6 ("Fica para depois, em bloco próprio", 05/11/2026) e à D-N482, que reservou para este documento o C171 (`Mov_Nota_Fiscal_Entrada_Item_Tanque`). Você escolheu desenhar o Bloco 1 em 12/11/2026 ("próximo passo"). Parte do texto completo dos registros 1300 a 1391 e do C171 no Guia Prático EFD-ICMS/IPI 3.2.4 (atualização de 30/07/2026), que li inteiro, e de pesquisa sobre o Ajuste SINIEF 14/2025. **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar". **Versão 2 (12/11/2026)**: acrescenta a seção 14 (cadeia usina, distribuidor, posto e grande consumidor; venda por nota ou por cupom) e incorpora a Cartilha do Posto Revendedor da ANP (7ª edição, maio de 2026) que você enviou. **Versão 2.1 (12/11/2026)**: incorpora o texto da Resolução ANP 884/2022 com o Anexo, que você pediu para eu ler (seções 14.5 a 14.7). **Versão 2.2 (12/11/2026)**: você enviou a Resolução 884 como saiu no Diário Oficial e a página do DOU com a Solução de Consulta Cosit nº 223/2023; o texto oficial **confere com as cópias que eu tinha lido** (14.5 e 14.7) e a solução de consulta entra na seção 14.8. Nenhum campo muda e nenhum aviso entra; só o texto do A22 ganharia uma citação, se você aprovar a Q218-18.*

> **Situação em 16/11/2026:** aprovado nas Q218-1 a Q218-17 (D-N581) e **consolidado na revisão 44** do dicionário (documento 219, D-N585). Ficam abertas a Q218-18, a Q218-8 (só o Ajuste SINIEF 14/2025 e o 01/92) e as perguntas à equipe (Q218-E1 a E9).

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O Bloco 1 de combustíveis é o **Livro de Movimentação de Combustíveis (LMC) dentro da EFD-ICMS/IPI**: o posto informa, dia a dia e produto a produto, quanto tinha, quanto recebeu, quanto vendeu pelos contadores das bombas e quanto mediu no tanque no fim do dia. A diferença entre o que deveria haver (estoque escritural) e o que se mediu é a perda ou o ganho do dia. A usina de açúcar e álcool tem um registro parecido, mais simples: a produção e o estoque do dia por produto (1390 e 1391).

Antes de desenhar, conferi o que o dicionário já tem. **Tem pouco, mas o essencial para ligar tudo**: a nota de saída já leva o bico, a bomba, o tanque e o encerrante inicial e final de cada abastecimento (campos `Combustivel_*` do item); o catálogo de códigos estaduais já tem a tabela 5.8 da usina (`cod_prod_usinas`, 39 linhas); `Cad_Local_Estoque` guarda o estoque por local; o produto já liga ao código da ANP; e o desenho do C171 está pronto desde o documento 175 (4 campos), mas **nunca entrou** por causa da referência ao tanque. Falta tudo o que é do posto por natureza: o cadastro do tanque, da bomba, do lacre e do bico, a medição diária por tanque, a leitura diária por bico (com intervenção do técnico) e a produção diária da usina.

O desenho acrescenta **9 entidades novas (107 campos)**, **2 valores novos** em `modulo_fiscal_opcional` (a habilitação por empresa, nenhum ligado) e nenhuma alteração em entidade existente. O 1300, o 1390 e todos os totais **não viram entidade**: saem somados dos registros de baixo.

| Peça | O que o Guia pede | O que o dicionário já tinha | O que este documento acrescenta |
|---|---|---|---|
| **Tanque** (1310, 1370, C171) | Número, capacidade, estoque do dia, medição física | Só o código do tanque na nota de saída | `Cad_Lmc_Tanque` e `Mov_Lmc_Tanque_Dia` |
| **Bomba, lacre e bico** (1350, 1360, 1370) | Série, fabricante, modelo, tipo de medição; lacres; bico ligado a tanque e produto | Só o código do bico e da bomba na nota de saída | `Cad_Lmc_Bomba`, `Cad_Lmc_Bomba_Lacre` e `Cad_Lmc_Bico` |
| **Venda por bico** (1320) | Leitura inicial e final do contador, aferição, intervenção do técnico | O encerrante de cada item da nota de saída | `Mov_Lmc_Bico_Leitura` e `Mov_Lmc_Bomba_Intervencao` |
| **Entrada por tanque** (C171) | Em que tanque entrou cada item da nota de entrada e quantos litros | Nada (o desenho do documento 175 não entrou) | `Mov_Nota_Fiscal_Entrada_Item_Tanque`, já com referência ao tanque |
| **Usina** (1390, 1391) | Produção, estoque, perdas, mel residual e resíduos por produto e por dia | A tabela 5.8 em `Cad_Efd_Codigo_Estadual` | `Mov_Usina_Producao_Dia` |
| **Habilitação** (0000.IND_COMB e IND_USINA) | Só quem tem posto ou usina informa | `modulo_fiscal_opcional` (valores `efd_*`, `ecd_*` e `ipi_*`; o `efd_combustivel_c165` cobre só o C165) | `efd_combustivel_lmc_1300` e `efd_usina_1390` |

**Nove achados que você precisa ler.**

1. **Há uma norma nova que pode ter tornado o bloco obrigatório.** O **Ajuste SINIEF 14/2025** (04/07/2025, publicado em 08/07/2025) acrescentaria o item VIII, "livro de movimentação de combustíveis", ao § 3º da cláusula primeira do Ajuste SINIEF 2/2009, com efeitos a partir de **01/09/2025**. **Li o texto só em site não oficial** (normasbrasil) e em notas de secretarias estaduais; não li o ato no CONFAZ nem no Diário Oficial. Pelas notas do RS e do ES, a EFD passa a substituir o LMC para fins estaduais, **mas a obrigação junto à ANP continua**. Pergunto ao contador (C335) quais UF exigem e desde quando.
2. **A norma do LMC da ANP mudou: é a Resolução ANP nº 884/2022, lida no Diário Oficial.** O Guia cita a Portaria DNC nº 26/1992, que a 884 revogou (art. 7º). Li o **texto completo, com o Anexo**, primeiro em duas cópias de sites não oficiais (LegisWeb e Brasil Postos) e depois no texto do **Diário Oficial da União** (edição 171, seção 1, página 62, de 08/09/2022) que você enviou, impresso do site da Imprensa Nacional (a página ressalva que "não substitui o publicado na versão certificada"); o texto oficial **confere com as cópias**. A cartilha da ANP (maio de 2026), o relatório da Consulta Pública 04/2022 e a Agenda Regulatória 4.22 que você enviou confirmam o número. O LMC é do **revendedor varejista**, diário, por produto; o limite de **0,6%** é sobre o **estoque físico** e se mede pelo **campo 8 do Anexo (perdas e ganhos, um saldo líquido do produto)**; as justificativas vão em Observações. **Nada foi preenchido de memória.** O desenho traz o limite como **campo que o posto preenche** (`Limite_Variacao_Percentual`) e o aviso A22, sem valor escondido; o que o texto não diz (o estoque de abertura ou o de fechamento) vai ao contador (C336, C349).
3. **O dia é a unidade, e o tanque é a menor peça.** O 1300 (por produto e por dia) é a **soma** dos 1310 (por tanque), e o Guia exige que a soma do estoque físico dos tanques seja igual ao do 1300. Por isso **só o tanque é gravado por dia**; o produto é somado na geração. Isso evita que os dois números divirjam.
4. **O volume de vendas do livro vem do contador da bomba, não da nota.** O 1320 usa a leitura do encerrante no começo e no fim do dia, menos a aferição. A nota de saída leva o encerrante de cada abastecimento, então o ERP **sugere** a leitura a partir das notas (primeiro encerrante inicial e último final do dia), mas quem vale é a leitura informada. A diferença entre a venda por nota e a venda por contador fica como aviso.
5. **A intervenção do técnico quebra o dia em trechos.** Para cada intervenção na bomba, o 1320 abre um registro novo, com os dados da intervenção, até a próxima intervenção ou o fim do dia. O contador que passa do valor máximo também gera **dois** registros. Guardei **uma linha por trecho** (`Sequencia_Dia`), e a divisão pelo valor máximo é feita na geração.
6. **Tanques interligados viram um só.** Quando não dá para saber qual tanque alimentou um bico, o Guia manda somar os tanques e informar um único 1310 com o número de um deles, o mesmo que o 1370 cita. O cadastro do tanque ganha o campo do **tanque representante**.
7. **O Guia tem três pontos que se contradizem ou ficam sem fórmula.** (a) O campo `MOT_INTERV` do 1320 é descrito como "nome da empresa responsável pela intervenção", que parece cópia do campo seguinte; (b) o 1391 aparece como ocorrência 1:1 numa tabela e 1:N em outra; (c) o Guia não dá a fórmula da perda e do ganho, nem diz como se calcula o estoque do início do dia. Escrevi a leitura mais natural, **marcada como minha**, e levei ao contador (C337, C338, C342, C348).
8. **O cupom fiscal já é documento de saída no dicionário, e o distribuidor já tem papel; faltavam os cruzamentos.** O cupom (SAT, CF-e-ECF e ECF) fica em `Mov_Nota_Fiscal_Saida` com itens, como a NF-e e a NFC-e; por isso a comparação entre o contador da bomba e as vendas (A11) e a leitura sugerida passam a valer para qualquer canal. O distribuidor (compra da usina, revende ao posto ou ao grande consumidor) se declara pela autorização ANP que o dicionário já tem; a seção 14 acrescenta **seis avisos** e **nenhuma entidade nova** para ele (A22 a A27).
9. **O Anexo da 884 pede três coisas que a primeira versão não tinha** (seção 14.7): a **transferência de produto entre tanques** (sem ela o escritural por tanque fica errado), na **troca de encerrante** o volume do substituído, o do novo e o número do relatório de manutenção, e o **valor das vendas em reais** (campo 10), que o EFD não tem. Proponho **5 campos novos** (Q218-15 e Q218-16) e a folha do LMC como **relatório**, sem entidade (Q218-17).

## 2. Regras que segui

Valem as dos documentos 156, 157, 150 e 175 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória com `Situacao_Dado = provisorio` até o contador validar; o ERP avisa e nunca bloqueia, D-N284; habilitação por empresa sem nenhum módulo ligado por padrão; "O ERP só registra"; nomes em português com sublinhado). Mais estas:

1. **Só se grava o que a pessoa ou a bomba informa.** O que é soma ou diferença (1300, volume disponível, volume de vendas por trecho) sai na geração. A exceção são os números do **fechamento do dia por tanque**, que se gravam no momento em que o dia é fechado, porque o livro fechado não pode mudar sozinho se uma nota de entrada for corrigida depois (D-N284: o ERP avisa).
2. **Uma linha por trecho, não por registro.** O 1320 pode sair em dois registros (contador que zera); no dicionário há uma linha só, e a geração divide.
3. **O tanque tem identidade própria e vigência.** O número do tanque (até 3 posições) é o que a nota de saída, o 1310, o 1370 e o C171 citam. O cadastro é versionado: o tanque pode mudar de produto sem perder o histórico.
4. **O que a nota já leva não vira campo novo.** Bico, bomba, tanque e encerrante do item da nota de saída ficam como estão; o ERP só confere com o cadastro.
5. **Produto da usina pela tabela 5.8 que já existe.** O 1390 não tem entidade: é a lista dos produtos que têm 1391 no período.
6. **Uma leitura minha é sempre dita como minha** e vai ao contador.
7. **Só desenho o que o cliente usa** (D-N68). Não sei se a Mlegate ou algum cliente tem posto ou usina; você pediu o desenho, então ele sai, **toda a habilitação desligada** e a pergunta ao seu time na Q218-E1.

## 3. O que os textos pedem

**Quem informa.** O 1300 é para o **comércio varejista de combustíveis** (posto revendedor), com `0000.IND_COMB = S` (movimentação e/ou estoque no período). O 1390 e o 1391 são das **usinas de açúcar e álcool** (`0000.IND_USINA = S`) e só valem para períodos de apuração **posteriores a julho de 2012**. O 1350, o 1360 e o 1370 são obrigatórios se existir 1300. O GNV não tem previsão no livro.

**1300, movimentação diária de combustíveis.** Um registro por produto (`COD_ITEM`, do 0200) e por data de fechamento, "independentemente de ocorrerem intervenções"; não pode haver dois com o mesmo produto e a mesma data. Campos: estoque no início do dia (`ESTQ_ABERT`, informado "mesmo que tenha ocorrido intervenção posterior"), volume recebido (`VOL_ENTR`, dos C171), volume disponível (04 + 05), volume total das saídas (soma dos 1320), estoque escritural (06 − 07), perda, ganho e estoque de fechamento (`FECH_FISICO`). Tudo em litros, três decimais.

**1310, por tanque.** Mesmos campos do 1300, mais o número do tanque (`NUM_TANQUE`, 3 posições) e a capacidade (`CAP_TANQUE`, até 6 dígitos, sem decimais). Não pode haver dois com o mesmo número de tanque. O volume recebido deve ser o dos C171 do dia, por tanque, e **a soma do estoque físico dos 1310 tem de ser igual ao estoque físico do 1300**. Tanques **interligados** ou que passam por um filtro único somam-se como se fossem um, e `NUM_TANQUE` leva o número de um deles, o mesmo que o 1370 referencia.

**1320, volume de vendas.** Um registro por bico; sem intervenção, os campos de intervenção (`NR_INTERV`, `MOT_INTERV`, `NOM_INTERV`, `CNPJ_INTERV`, `CPF_INTERV`) ficam vazios. A cada intervenção na bomba abre-se um novo registro "com os valores totalizados desde a intervenção até uma próxima intervenção ou o fim do dia". O contador que atinge o valor máximo gera dois registros: o primeiro vai da leitura inicial ao máximo; o segundo começa em **zero** e vai à leitura final. A leitura final menos (leitura inicial mais aferição) dá o volume de vendas do bico (`VOL_VENDAS`).

**1350, 1360 e 1370.** O 1350 lista as bombas "pertencentes ao varejista": série, fabricante (até 60), modelo e tipo de medição (0 analógico, 1 digital). O 1360 traz um registro para cada lacre existente na bomba (número até 20 e data de aplicação). O 1370 traz os bicos da bomba: número (3 posições), produto e tanque. O tanque que **não está ligado a bico** (só reservatório) entra com número de bico **990 em diante**.

**1390 e 1391, usina.** O 1390 dá o produto (`COD_PROD`) pela tabela 5.8 da UF do declarante, ou pela genérica se a UF não tiver. O 1391, filho do 1390, detalha o dia: data, insumo esmagado (toneladas), estoque inicial, quantidade produzida, entrada por transformação (anidro de hidratado ou o contrário), outras entradas, perda (evaporação em litros, quebra de peso em kg), consumo, saída para transformação, saídas, estoque final, mel residual (estoque inicial, produção, utilização, e o álcool ou açúcar produzido do mel), observação, insumo (`COD_ITEM`), tipo de resíduo (01 bagaço, 02 DDG, 03 WDG, 04 DDG + WDG) e as quantidades de resíduo. Não pode haver dois 1391 com o mesmo insumo na mesma data. Álcool em litros, açúcar em quilogramas.

**C171, armazenamento de combustíveis.** Só na **entrada** (códigos 01 e 55), para as empresas do varejo de combustíveis: o tanque e a quantidade armazenada (maior que zero), por item, conforme o LMC (Ajuste SINIEF 01/92). Um item pode ir a mais de um tanque, mas **não pode repetir o mesmo tanque no mesmo documento**.

**O que a norma de fora diz.** Fonte secundária, não lida no original: o Ajuste SINIEF 14/2025 incluiria o LMC entre as obrigações da EFD a partir de 01/09/2025. O LMC foi instituído pela **Resolução ANP nº 884/2022**, lida no texto do **Diário Oficial da União** (edição 171, seção 1, página 62, de 08/09/2022) que você enviou, impresso do site da Imprensa Nacional (a página ressalva que "não substitui o publicado na versão certificada"), depois de lida em duas cópias não oficiais; o texto confere com a cartilha da ANP (maio de 2026). O que a 884 pede está na seção 14.5 e o Anexo, campo a campo, na 14.7; a Solução de Consulta Cosit nº 223/2023 sobre as perdas de até 0,6%, na 14.8.

## 4. O que o dicionário já tem e o que falta

| Peça | O que faz | O que falta |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item.Combustivel_Numero_Bico`, `_Numero_Bomba`, `_Numero_Tanque`, `_Encerrante_Inicial` e `_Encerrante_Final` | O encerrante de cada abastecimento, como a NF-e exige | Ligar o número ao cadastro do tanque, da bomba e do bico; nada muda no item |
| `Cad_Local_Estoque` e `Mov_Estoque_Movimento_Item` | Estoque por local, com origem e destino | Ligar o tanque a um local (opcional), para comparar o escritural do livro com o saldo do estoque |
| `Mov_Inventario` | Inventário do período | Nada: o primeiro dia do livro pode partir dele, informado à mão |
| `Cad_Produto_Anp` e `Cad_Produto_Servico_Dados_Produto.ID_Produto_Anp` | O produto aponta para o código da ANP | Nada: é daqui que o ERP descobre se o produto é combustível |
| `Cad_Efd_Codigo_Estadual` (tabela `cod_prod_usinas`, 39 linhas) | O `COD_PROD` do 1390 por UF e a genérica | Nada: o 1391 aponta para esta tabela |
| `Mov_Nota_Fiscal_Entrada` e `Mov_Nota_Fiscal_Entrada_Item` | A nota de entrada, com `Data_Entrada` e a quantidade do item | O tanque de cada item (C171) |
| `Cad_Empresa_Modulo_Opcional` (domínio `modulo_fiscal_opcional`) | Habilita por empresa e por filial cada bloco opcional | Dois valores novos (seção 9) |
| `Cad_Equipamento_Fiscal` | ECF, SAT, MFE e terminal de NFC-e | Nada: não serve à bomba (exige modelo de documento fiscal) |
| `Mov_Ordem_Producao` e filhos | Produção com fases, itens e apontamentos | Nada para a usina: não tem esmagamento, mel residual, anidro e hidratado nem resíduos (Q218-E4) |

## 5. Cadastros do posto

Os quatro cadastros descrevem a **ilha de abastecimento**: o tanque guarda o combustível, a bomba tem bicos, cada bico puxa de um tanque e a bomba leva lacres. Ficam na Contabilidade & Fiscal, ao lado de `Cad_Equipamento_Fiscal`. O número do tanque e o do bico são os que a nota de saída, o 1310, o 1320 e o 1370 citam.

### 5.1 `Cad_Lmc_Tanque`

*Tipo: cadastro do usuário (sem carga). Mestre: não. Vigência: sim. Campos: 14.*

O tanque tem número (até 3 posições), capacidade e o combustível que guarda. O produto está no tanque, e **não no bico**: o produto do bico é o do tanque a que ele está ligado, e o 1370 repete esse valor na geração. Quando o posto troca o produto de um tanque, nasce uma versão nova; as leituras antigas continuam apontando para o mesmo tanque.

**Tanques interligados** (1310, observação do Guia): o campo `ID_Lmc_Tanque_Representante` aponta o tanque que representa o grupo. Vazio, o tanque vale por si. Na geração, os tanques do grupo se somam em um único 1310 com o número do representante, e o 1370 cita esse número.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Tanque` | identificador | --- |
| `ID_Lmc_Tanque_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Lmc_Tanque_Versao). ID_Lmc_Tanque é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Filial` | referência (Cad_Filial) --- identidade | O posto (estabelecimento) a que o tanque pertence. |
| `Numero_Tanque` | código (até 3) --- identidade | NUM_TANQUE. O número que a nota de saída (`Combustivel_Numero_Tanque`), o 1310, o 1370 e o C171 usam. Único por filial. |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico) | O combustível que o tanque guarda (vira o COD_ITEM do 1300 e do 1370). O produto tem de ter `ID_Produto_Anp`; senão o ERP avisa. |
| `ID_Local_Estoque` | referência (Cad_Local_Estoque), opcional | O local de estoque que representa o tanque. Preenchido, o ERP compara o estoque escritural do livro com o saldo do local no fim do dia e só avisa. |
| `Capacidade_Litros` | número | CAP_TANQUE: capacidade de armazenagem em litros (até 6 dígitos, sem decimais). No grupo de tanques interligados, a capacidade do 1310 é a soma dos tanques do grupo (leitura minha, C340). |
| `ID_Lmc_Tanque_Representante` | referência (Cad_Lmc_Tanque), opcional | Só nos tanques interligados: o tanque cujo número representa o grupo no 1310 e no 1370. Vazio quando o tanque vale por si. |
| `Data_Inicio_Uso` | data | Quando o tanque entrou em operação no posto. |
| `Data_Cessacao` | data, opcional | Quando saiu de uso. Depois dela, o ERP não espera medição diária. |
| `Limite_Variacao_Percentual` | número, opcional | O limite de variação do estoque físico, em percentual, acima do qual o ERP avisa (A22). **O ERP não preenche valor**: a Resolução 884 (art. 5º) fala em 0,6% do **estoque físico** e mede a variação pelo campo 8, **por produto**; o ERP compara o saldo líquido do produto com esse percentual do estoque físico de fechamento, **leitura minha** (C349). O limite fica no tanque porque o cadastro é do tanque; o do produto é o menor valor preenchido. Vazio: sem aviso. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada (por exemplo, troca do produto do tanque). |

### 5.2 `Cad_Lmc_Bomba`

*Tipo: cadastro do usuário (sem carga). Mestre: não. Vigência: sim. Campos: 13.*

A bomba medidora do posto, como o 1350 pede. Não uso `Cad_Equipamento_Fiscal` porque ele exige modelo de documento fiscal (ECF, SAT, MFE, NFC-e), que a bomba não tem.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Bomba` | identificador | --- |
| `ID_Lmc_Bomba_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Lmc_Bomba_Versao). ID_Lmc_Bomba é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Filial` | referência (Cad_Filial) --- identidade | O posto a que a bomba pertence. |
| `Numero_Serie` | texto --- identidade | SERIE: número de série da bomba. O Guia não fixa o tamanho. |
| `Numero_Bomba` | código (até 3), opcional | O número da bomba no posto, o que a nota de saída leva em `Combustivel_Numero_Bomba` (nBomba). Serve para o ERP conferir a nota com o cadastro; o 1350 não o usa. A relação entre este número e a série vai ao contador (C341). |
| `Fabricante` | texto (até 60) | FABRICANTE. |
| `Modelo` | texto | MODELO. O Guia não fixa o tamanho. |
| `Tipo_Medicao` | enumeração {analogica, digital} | TIPO_MEDICAO: 0 analógico, 1 digital. |
| `Data_Inicio_Uso` | data | Quando a bomba entrou em operação. |
| `Data_Retirada` | data, opcional | Quando saiu do posto. Depois dela, a bomba deixa de sair no 1350. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 5.3 `Cad_Lmc_Bomba_Lacre`

*Tipo: fato com datas (sem vigência). Mestre: não. Vigência: não. Campos: 5.*

O 1360 pede "um registro para cada lacre existente na bomba": número e data de aplicação. A data de remoção é necessária para saber quais lacres existiam em cada período.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Bomba_Lacre` | identificador | --- |
| `ID_Lmc_Bomba` | referência (Cad_Lmc_Bomba) --- identidade | A bomba lacrada. |
| `Numero_Lacre` | código (até 20) --- identidade | NUM_LACRE. |
| `Data_Aplicacao` | data | DT_APLICACAO: quando o lacre foi aplicado. |
| `Data_Remocao` | data, opcional | Quando o lacre foi retirado. Vazia enquanto o lacre existe. O Guia não trata a remoção; leitura minha: o 1360 sai para o lacre que existiu em algum dia do período (C345). |

### 5.4 `Cad_Lmc_Bico`

*Tipo: cadastro do usuário (sem carga). Mestre: não. Vigência: sim. Campos: 9.*

O bico liga uma bomba a um tanque (1370). O número do bico (até 3 posições) é o que o 1320 e a nota de saída citam. O `Valor_Maximo_Contador` é o valor em que o contador do bico volta a zero; sem ele o ERP não sabe dividir o 1320 quando o contador passa do máximo.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Bico` | identificador | --- |
| `ID_Lmc_Bico_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Lmc_Bico_Versao). ID_Lmc_Bico é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| `ID_Lmc_Bomba` | referência (Cad_Lmc_Bomba) --- identidade | A bomba a que o bico está ligado (pai do 1370). |
| `Numero_Bico` | número --- identidade | NUM_BICO (3 posições). O ERP o trata como único por filial, porque o 1320 só cita o número do bico (leitura minha, C341). Os números de 990 em diante são reservados ao tanque sem bico (seção 7). |
| `ID_Lmc_Tanque` | referência (Cad_Lmc_Tanque) | O tanque que abastece o bico. O produto do bico é o do tanque. |
| `Valor_Maximo_Contador` | número, opcional | A maior leitura que o contador do bico mostra antes de voltar a zero. Vazio: o ERP não divide o 1320 e avisa quando a leitura final é menor que a inicial. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (convenção da Fase 0, seção 2). |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada (por exemplo, bico ligado a outro tanque). |

## 6. Movimento diário do posto

### 6.1 `Mov_Lmc_Tanque_Dia`

*Tipo: fato diário. Mestre: não. Vigência: não. Campos: 17.*

Uma linha por tanque e por dia. É a **única** peça do livro que se grava por dia. O que a pessoa (ou a automação da pista) informa é o **estoque físico de fechamento** medido no tanque (e o de abertura, só no primeiro dia). O resto, no dia aberto, o ERP calcula na tela e na geração; **no fechamento do dia, grava-se o resultado**, para o livro fechado não mudar sozinho.

*Leitura minha, que o contador confirma (C337, C338):* o estoque do início do dia é o físico do fechamento do dia anterior; a perda é o escritural menos o físico quando o físico é menor, e o ganho é o físico menos o escritural quando o físico é maior. O Guia não dá essas duas fórmulas.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Tanque_Dia` | identificador | --- |
| `ID_Lmc_Tanque` | referência (Cad_Lmc_Tanque) --- identidade | O tanque. |
| `Data_Fechamento` | data --- identidade | DT_FECH: a data do fechamento da movimentação. Tem de estar entre `DT_INI` e `DT_FIN` do 0000 do período em que sai. |
| `Volume_Estoque_Abertura` | número | ESTQ_ABERT: estoque no início do dia, em litros (3 decimais), "mesmo que tenha ocorrido intervenção posterior". Herdado do físico do dia anterior; digitado no primeiro dia (pode partir do inventário) ou numa correção. |
| `Volume_Fechamento_Fisico` | número | FECH_FISICO: o volume medido no tanque no fim do dia, em litros. Informado. |
| `Origem_Dado` | enumeração {digitacao, automacao_pista, importacao} | De onde veio a medição. |
| `Volume_Entrada` | número, opcional | VOL_ENTR. Calculado: soma dos C171 do tanque cuja nota de entrada tem `Data_Entrada` neste dia. Gravado só no fechamento do dia. |
| `Volume_Saidas` | número, opcional | VOL_SAIDAS. Calculado: soma dos volumes de venda dos bicos do tanque no dia (1320). Gravado só no fechamento do dia. |
| `Volume_Transferencia_Recebida` | número, opcional | Litros que o tanque recebeu de **outro tanque do mesmo posto** no dia, sem passar pela bomba. É o item que o Anexo da 884 manda anotar em Observações. Informado; **não é entrada nem venda** (seção 14.7, Q218-15). |
| `Volume_Transferencia_Enviada` | número, opcional | Litros que o tanque mandou a outro tanque do posto no dia. Informado (Q218-15). |
| `Volume_Estoque_Escritural` | número, opcional | ESTQ_ESCR. Calculado: abertura mais entrada mais transferência recebida menos transferência enviada menos saídas (leitura minha; o Anexo da 884 define o escritural como o volume disponível menos as vendas e não trata a transferência). Gravado só no fechamento do dia. |
| `Volume_Perda` | número, opcional | VAL_AJ_PERDA. Calculado (leitura minha): escritural menos físico, quando o físico é menor; senão zero. Gravado só no fechamento do dia. |
| `Volume_Ganho` | número, opcional | VAL_AJ_GANHO. Calculado (leitura minha): físico menos escritural, quando o físico é maior; senão zero. Gravado só no fechamento do dia. |
| `Situacao` | enumeração {em_elaboracao, fechado} | `fechado` grava os cinco valores calculados. Mudança posterior de nota de entrada ou de leitura de bico num dia fechado: o ERP avisa e não recalcula sozinho. |
| `ID_Usuario_Fechamento` | referência (Cad_Usuario), opcional | Quem fechou o dia. |
| `Data_Hora_Fechamento` | data/hora, opcional | Quando fechou. |
| `Observacao` | texto, opcional | Texto livre do operador. É o campo "13) Observações" do LMC da ANP: a variação acima do limite do tanque (A22) deve vir justificada aqui. |

O volume disponível (abertura mais entrada) **não se grava**: é soma. O estoque do dia 1300 (por produto) também não: é a soma das linhas dos tanques do produto naquele dia.

### 6.2 `Mov_Lmc_Bomba_Intervencao`

*Tipo: fato. Mestre: não. Vigência: não. Campos: 12.*

A intervenção do técnico credenciado numa bomba (manutenção, troca de peça, lacre rompido). Ela vale para **todos os bicos da bomba**, por isso fica na bomba e as leituras dos bicos apontam para ela. O Guia pede o número da intervenção (do órgão competente ou, na falta, sequencial do declarante), o motivo, o nome do técnico, o CNPJ da empresa de manutenção e o CPF do técnico, estes dois quando houver.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Bomba_Intervencao` | identificador | --- |
| `ID_Lmc_Bomba` | referência (Cad_Lmc_Bomba) --- identidade | A bomba em que houve a intervenção. |
| `Data_Hora_Intervencao` | data/hora --- identidade | Quando a intervenção começou: separa o trecho antes do trecho depois no dia. |
| `Numero_Intervencao` | número | NR_INTERV: número dado pelo órgão competente ou, na falta, um sequencial do posto (leitura minha, C342). |
| `Motivo_Intervencao` | texto (até 50) | MOT_INTERV. O Guia descreve este campo como "nome da empresa responsável", o que parece cópia do campo seguinte (C342). |
| `Nome_Interventor` | texto (até 30) | NOM_INTERV: nome do técnico autorizado pelo INMETRO (pelas unidades estaduais) para manter bombas medidoras. |
| `Cnpj_Empresa_Interventora` | código (14), opcional | CNPJ_INTERV: a empresa do contrato de manutenção, quando houver. |
| `Cpf_Tecnico` | código (11), opcional | CPF_INTERV: o CPF do técnico, ligado ao nome acima. |
| `Volume_Encerrante_Substituido` | número, opcional | O volume marcado no encerrante que saiu, na **troca ou modificação do encerrante** (item 13.3 do Anexo da 884). O 1320 do Guia não pede (Q218-16). |
| `Volume_Encerrante_Novo` | número, opcional | O volume marcado no encerrante novo. A leitura do bico no trecho seguinte parte dele. |
| `Numero_Relatorio_Manutencao` | texto (até 30), opcional | O número do relatório de manutenção da empresa credenciada pelo Inmetro (item 13.3 do Anexo da 884). |
| `Observacao` | texto, opcional | Texto livre. |

### 6.3 `Mov_Lmc_Bico_Leitura`

*Tipo: fato diário (por trecho). Mestre: não. Vigência: não. Campos: 10.*

Uma linha por **trecho** de um bico num dia. Sem intervenção, é uma linha por bico e por dia (`Sequencia_Dia = 1`). A cada intervenção na bomba, os bicos dela ganham um trecho novo, que aponta para a intervenção. A leitura é o que o contador (encerrante) mostra, em litros com 3 decimais. O volume de vendas do trecho **não se grava**: é a leitura final menos (a leitura inicial mais a aferição).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Lmc_Bico_Leitura` | identificador | --- |
| `ID_Lmc_Bico` | referência (Cad_Lmc_Bico) --- identidade | O bico lido. |
| `Data_Leitura` | data --- identidade | O dia a que o trecho pertence. |
| `Sequencia_Dia` | número --- identidade | 1 é o trecho que abre o dia; cada intervenção na bomba abre o seguinte. |
| `ID_Lmc_Bomba_Intervencao` | referência (Mov_Lmc_Bomba_Intervencao), opcional | A intervenção que abriu este trecho. Vazia no trecho 1. Os campos NR_INTERV, MOT_INTERV, NOM_INTERV, CNPJ_INTERV e CPF_INTERV do 1320 saem daqui. |
| `Leitura_Abertura` | número | VAL_ABERT: leitura do contador na abertura do trecho. |
| `Leitura_Fechamento` | número | VAL_FECHA: leitura do contador no fechamento do trecho. Se for menor que a de abertura e o bico tiver `Valor_Maximo_Contador`, o contador voltou a zero e o 1320 sai em dois registros (seção 7). |
| `Volume_Afericao` | número, opcional | VOL_AFERI: volume aferido na bomba, em litros. |
| `Origem_Dado` | enumeração {digitacao, automacao_pista, sugerida_dos_documentos} | De onde veio a leitura. `sugerida_dos_documentos` é a que o ERP propõe a partir dos encerrantes dos documentos de venda (NF-e, NFC-e e o cupom cujo item traga o bico); vale a que a pessoa confirmar. |
| `Observacao` | texto, opcional | Texto livre. |

### 6.4 `Mov_Nota_Fiscal_Entrada_Item_Tanque` (C171)

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 4.*

Substitui o desenho da seção 5.6 do documento 175, que nunca entrou: **a diferença é que o tanque agora é referência**, e não código (Q175-E4 previa isso). O item de combustível recebido pode ir a vários tanques; cada linha é um tanque e a quantidade armazenada nele. Só a nota de **entrada** tem C171.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Entrada_Item_Tanque` | identificador | --- |
| `ID_Item_Entrada` | referência (Mov_Nota_Fiscal_Entrada_Item) --- identidade | O item de combustível recebido. |
| `ID_Lmc_Tanque` | referência (Cad_Lmc_Tanque) --- identidade | NUM_TANQUE: o tanque onde o combustível foi armazenado. O Guia não admite o mesmo tanque duas vezes no mesmo documento. |
| `Quantidade_Armazenada` | número | QTDE: quantidade ou volume armazenado, em litros (3 decimais), maior que zero. |

Dois pontos que o Guia deixa em aberto e que vão ao contador: a **data** do volume recebido no livro (o ERP usa a `Data_Entrada` da nota; C339) e o que fazer quando a soma das quantidades do item difere da quantidade da nota (só aviso).

## 7. Como o ERP gera os registros do posto

O ERP só gera estes registros para a filial com `efd_combustivel_lmc_1300` ligado (seção 9). A ordem do arquivo segue o Guia: 1300 (nível 2), 1310 (nível 3), 1320 (nível 4); 1350 (nível 2), 1360 e 1370 (nível 3); C171 no filho do item da nota de entrada.

| Registro | Uma linha por | Como o ERP monta |
|---|---|---|
| **0000.IND_COMB** | Período | `S` quando a filial está habilitada e há `Mov_Lmc_Tanque_Dia` no período (movimentação e/ou estoque); senão `N` (leitura minha, C344). |
| **1300** | Produto e data | Soma dos 1310 do produto no dia: abertura, entrada, saídas, perda, ganho e físico. O volume disponível (abertura mais entrada) e o escritural (disponível menos saídas) saem das somas. `COD_ITEM` é o produto dos tanques; `DT_FECH`, a data do fechamento. |
| **1310** | Tanque (ou grupo de tanques) e data | Uma linha de `Mov_Lmc_Tanque_Dia` por tanque. Nos tanques interligados, as linhas do grupo se somam (inclusive a capacidade) sob o número do tanque representante. `CAP_TANQUE` vem de `Cad_Lmc_Tanque.Capacidade_Litros`. |
| **1320** | Trecho de bico, no 1310 do tanque do bico | Uma linha de `Mov_Lmc_Bico_Leitura`. O volume de vendas é a leitura final menos (a leitura inicial mais a aferição). Os campos de intervenção saem da intervenção ligada ao trecho; no trecho 1 ficam vazios. |
| **1350** | Bomba | As bombas com `Data_Inicio_Uso` até o fim do período e sem `Data_Retirada` antes do início. |
| **1360** | Lacre | Os lacres da bomba que existiram em algum dia do período (leitura minha, C345). |
| **1370** | Bico, na bomba | Os bicos vigentes no período: número, produto (o do tanque) e número do tanque (o do representante, nos interligados). |
| **C171** | Item da nota de entrada e tanque | Uma linha de `Mov_Nota_Fiscal_Entrada_Item_Tanque`; só nas notas de entrada (códigos 01 e 55). |

**Tanque sem bico.** O tanque que só serve de reservatório não aparece em nenhum bico. O Guia manda informá-lo no 1370 com número de bico de **990 em diante**, mas o 1370 é filho de uma bomba. O ERP numera esses tanques 990, 991… e os coloca sob a **primeira bomba** do posto (menor série), **com aviso**. A escolha é minha e vai ao contador (C340).

**Exemplo com números inventados.** Tanque 001 de gasolina comum, 15/11/2026. Abertura 10.000,000 l; entrada de 5.000,000 l (um C171 de uma nota com `Data_Entrada` de 15/11). Bico 001: leitura de 120.000,000 a 123.500,000, aferição de 20,000 l; bico 002: de 80.000,000 a 81.200,000.

| Conta | Valor (litros) |
|---|---|
| Vendas do bico 001: 123.500,000 − (120.000,000 + 20,000) | 3.480,000 |
| Vendas do bico 002: 81.200,000 − (80.000,000 + 0) | 1.200,000 |
| Saídas do tanque (soma dos 1320) | 4.680,000 |
| Disponível: 10.000,000 + 5.000,000 | 15.000,000 |
| Escritural: 15.000,000 − 4.680,000 | 10.320,000 |
| Estoque físico medido no fim do dia | 10.300,000 |
| Perda (escritural − físico, leitura minha) | 20,000 |
| Ganho | 0,000 |

Como há um tanque só de gasolina comum, o 1300 sai com os mesmos números do 1310, e a soma dos físicos dos 1310 (10.300,000) é igual ao físico do 1300, como o Guia exige.

**Contador que volta a zero.** Bico 003 com `Valor_Maximo_Contador` de 999.999,999: leitura inicial 999.500,000 e final 300,000. O ERP gera dois 1320: o primeiro de 999.500,000 a 999.999,999 (vendas 499,999 l) e o segundo de 0,000 a 300,000 (vendas 300,000 l), como o Guia descreve. A aferição, se houver, vai no primeiro (leitura minha, C343).

## 8. Usina de açúcar e álcool

### 8.1 `Mov_Usina_Producao_Dia`

*Tipo: fato diário. Mestre: não. Vigência: não. Campos: 23.*

O 1391 detalha, por produto da usina, por insumo e por dia, o balanço de produção e estoque. Uma linha por dia, produto e insumo. Álcool se mede em **litros** e açúcar em **quilogramas**; o esmagamento e os resíduos, em **toneladas**. O `COD_PROD` vem da tabela 5.8 que já está em `Cad_Efd_Codigo_Estadual` (tabela oficial `cod_prod_usinas`): a da UF da filial, ou a genérica quando a UF não tem a sua.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Usina_Producao_Dia` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) --- identidade | A usina (estabelecimento). |
| `ID_Efd_Codigo_Estadual` | referência (Cad_Efd_Codigo_Estadual) --- identidade | COD_PROD do 1390: a linha da tabela 5.8 (`cod_prod_usinas`), da UF da filial ou a genérica. |
| `Data_Producao` | data --- identidade | DT_REGISTRO. Não pode passar de `DT_FIN` do 0000, e o Guia só aceita o 1390 em períodos posteriores a julho de 2012. |
| `ID_Produto_Servico_Insumo` | referência (Cad_Produto_Servico) --- identidade | COD_ITEM do 1391: o insumo usado, do 0200. Não pode haver dois 1391 com o mesmo insumo na mesma data (leitura do Guia, C346). |
| `Quantidade_Insumo_Esmagado` | número, opcional | QTD_MOID: insumo esmagado, em toneladas. |
| `Estoque_Inicial` | número | ESTQ_INI: estoque do início do dia (litros no álcool, kg no açúcar). Em princípio é o final do dia anterior (aviso). |
| `Quantidade_Produzida` | número, opcional | QTD_PRODUZ. |
| `Entrada_Transformacao` | número, opcional | ENT_ANID_HID: anidro vindo da transformação do hidratado, ou hidratado vindo do anidro, em litros. Só no álcool. |
| `Outras_Entradas` | número, opcional | OUTR_ENTR: recebido de terceiros, devoluções e outras entradas. |
| `Perda` | número, opcional | PERDA: evaporação (litros) no álcool ou quebra de peso (kg) no açúcar. |
| `Consumo` | número, opcional | CONS: consumo próprio (litros ou kg). |
| `Saida_Transformacao` | número, opcional | SAI_ANI_HID: álcool usado para virar o outro tipo, em litros. Só no álcool. |
| `Saidas` | número, opcional | SAIDAS: total das saídas (litros ou kg). |
| `Estoque_Final` | número | ESTQ_FIN: estoque do fim do dia. |
| `Estoque_Inicial_Mel` | número, opcional | ESTQ_INI_MEL: mel residual no início do dia, em kg. Só no açúcar. |
| `Producao_Mel` | número, opcional | PROD_DIA_MEL: todas as entradas de mel residual (produção e demais), em kg. Só no açúcar. |
| `Utilizacao_Mel` | número, opcional | UTIL_MEL: mel residual usado na produção e demais saídas, em kg. Só no açúcar. |
| `Producao_Do_Mel` | número, opcional | PROD_ALC_MEL: álcool (litros) ou açúcar (kg) produzido a partir do mel residual. |
| `Observacao` | texto, opcional | OBS. |
| `Quantidade_Residuo_Ddg` | número, opcional | QTD_RESIDUO_DDG: resíduo seco de destilaria, em toneladas. |
| `Quantidade_Residuo_Wdg` | número, opcional | QTD_RESIDUO_WDG: resíduo úmido de destilaria, em toneladas. |
| `Quantidade_Residuo_Bagaco` | número, opcional | QTD_RESIDUO_CANA: bagaço de cana, em toneladas. |

**Não há entidade para o 1390.** O registro lista os produtos da usina; o ERP o gera a partir dos `COD_PROD` distintos que têm 1391 no período, sem repetir o produto (o Guia proíbe dois 1390 com o mesmo código). Se a usina só tiver estoque num produto sem produção, a pessoa registra a linha do dia com os valores informados (C346).

### 8.2 O que o ERP deriva na geração

O Guia traz o **tipo de resíduo** (`TP_RESIDUO`: 01 bagaço, 02 DDG, 03 WDG, 04 DDG mais WDG) e a **quantidade de resíduo** (`QTD_RESIDUO`) além das três quantidades separadas. As três separadas são o dado; os dois campos saem delas (leitura minha, C348):

| Quantidades informadas | `TP_RESIDUO` | `QTD_RESIDUO` |
|---|---|---|
| Só bagaço | 01 | Bagaço |
| Só DDG | 02 | DDG |
| Só WDG | 03 | WDG |
| DDG e WDG, sem bagaço | 04 | DDG mais WDG |
| Bagaço com DDG ou WDG | **Ambíguo**: o ERP avisa e deixa em branco | --- |

O **balanço** que o ERP confere, só como aviso, é: estoque final = estoque inicial + produzida + entrada por transformação + outras entradas − perda − consumo − saída por transformação − saídas (leitura minha, C347). O Guia não dá a equação.

## 9. Habilitação e domínios

Dois valores novos de `Cad_Empresa_Modulo_Opcional` (domínio `modulo_fiscal_opcional`, aberto), no mesmo molde dos do documento 175. **Nenhum vem habilitado.** A habilitação é por filial (o posto e a usina são estabelecimentos), com vigência.

| Valor | Registros que a habilitação libera | Liga no 0000 |
|---|---|---|
| `efd_combustivel_lmc_1300` | 1300, 1310, 1320, 1350, 1360, 1370 e o C171 (posto revendedor) | `IND_COMB` |
| `efd_usina_1390` | 1390 e 1391 (usina de açúcar e álcool) | `IND_USINA` |

O `efd_combustivel_c165` do documento 175 **continua só no C165** (distribuidora, refinaria e revendedora que emite nota; D-N482). O posto é outro caso. O ERP não liga nenhum valor sozinho nem por padrão: quem tem posto liga o primeiro; quem tem usina liga o segundo.

Nenhum domínio novo em `Cad_Classe_Sistema` além desses dois valores. As enumerações pequenas (`Tipo_Medicao`, `Origem_Dado`, `Situacao`) ficam nos campos.

## 10. Avisos do ERP

O ERP **avisa e nunca bloqueia** (D-N284). Estes são os avisos novos deste desenho.

| Nº | O que o ERP avisa | Quando |
|---|---|---|
| **A1** | Item de combustível sem tanque (C171) | Nota de entrada de filial habilitada, com item cujo produto tem código da ANP e que não tem linha em `Mov_Nota_Fiscal_Entrada_Item_Tanque`. |
| **A2** | Quantidade armazenada diferente da quantidade do item | A soma dos C171 do item difere da quantidade da nota. |
| **A3** | Dia sem medição | Tanque em uso, sem `Mov_Lmc_Tanque_Dia` em dia do período; o 1300 e o 1310 daquele dia ficam de fora. |
| **A4** | Tanque sem combustível | O produto do tanque não tem `ID_Produto_Anp`, ou o tanque não tem produto vigente na data. |
| **A5** | Bico sem tanque, ou tanque diferente | O bico não tem tanque vigente; ou o tanque do bico difere do `Combustivel_Numero_Tanque` da nota de saída. |
| **A6** | Quebra de contador | A leitura de abertura do dia difere da de fechamento do dia anterior no mesmo bico, e não houve intervenção. |
| **A7** | Contador voltou sem máximo | Leitura final menor que a inicial e o bico sem `Valor_Maximo_Contador`. |
| **A8** | Volume de vendas negativo | A aferição é maior que a diferença entre as leituras. |
| **A9** | Estoque de abertura diferente | O de abertura do dia difere do físico do fechamento do dia anterior. |
| **A10** | Escritural diferente do estoque | Com `ID_Local_Estoque` informado, o escritural do livro difere do saldo do local no fim do dia. |
| **A11** | Venda do contador diferente da venda dos documentos | **Por bico e por dia** quando todos os itens do produto no dia trazem o bico; **por produto e por dia** nos demais casos. Soma dos volumes do livro contra a soma das quantidades dos itens de saída de qualquer modelo (NF-e, NFC-e, cupom); com cupom de ECF só pela Redução Z, vale a quantidade dela, **nunca as duas para o mesmo equipamento e dia** (seção 14.3). Só informa a diferença; não há tolerância (C344). |
| **A12** | Dia fechado alterado | Nota de entrada, C171 ou leitura de bico muda depois de `Situacao = fechado`. O ERP não recalcula sozinho. |
| **A13** | Número que a nota cita não existe | Número de tanque, bico ou bomba da nota de saída fora do cadastro. |
| **A14** | Tanque representante inválido | O representante não existe, não está vigente ou aponta para outro grupo. |
| **A15** | 1350 ou 1370 ausente | Há 1300 no período, mas a filial não tem bomba ou bico vigente (o Guia os exige se existir 1300). |
| **A16** | Balanço da usina não fecha | Estoque final diferente da equação da seção 8.2. |
| **A17** | Estoque inicial da usina diferente | O estoque inicial do dia difere do final do dia anterior. |
| **A18** | Campo obrigatório do 1391 sem informação, ou resíduo ambíguo | O ERP **não preenche zero sozinho** (sem valor padrão escondido). |
| **A19** | Campo fora do produto | Mel residual em produto que não é açúcar; entrada ou saída por transformação em produto que não é álcool. |
| **A20** | `COD_PROD` fora da tabela 5.8 | A linha de `Cad_Efd_Codigo_Estadual` não é da UF da filial nem da genérica. |
| **A21** | Dado do Bloco 1 em filial sem habilitação | Existe cadastro, leitura ou C171, mas a filial não tem o módulo ligado; nada sai no arquivo. |
| **A22** | Variação do estoque acima do limite | **Por produto e por dia fechado**, com `Limite_Variacao_Percentual` preenchido: o saldo líquido (estoque físico de fechamento menos escritural, somados os tanques do produto, o campo 8 do Anexo da 884) passa do percentual do estoque físico de fechamento, ou passa sem texto em `Observacao` de algum tanque do produto no dia (seção 14.5). Com a Q218-18 aprovada, o texto do aviso cita a Solução de Consulta Cosit 223/2023 (seção 14.8). |
| **A23** | Habilitação sem a autorização ANP correspondente | `efd_combustivel_lmc_1300` ligado em filial sem autorização vigente de `posto_revendedor`; `efd_combustivel_c165` ligado em filial com autorização de posto ou sem autorização de distribuidor, refinaria ou revendedora; `efd_combustivel_lmc_1300` ligado em filial só com autorização de distribuidor (seção 14.4). |
| **A24** | Posto vende combustível a outro revendedor | Item de saída com código da ANP, emitido por filial com autorização de `posto_revendedor`, para participante com autorização vigente de `posto_revendedor`. A cartilha da ANP veda, "ainda que o outro estabelecimento pertença à mesma pessoa jurídica" (C354). |
| **A25** | Entrada de combustível de emitente sem autorização de fornecedor | Nota de entrada de combustível em filial de posto, cujo emitente não tem autorização vigente de `distribuidor`, `comercializador_etanol`, `produtor_biocombustiveis` ou `transportador_revendedor_retalhista`. A lista é **leitura minha** (C350). |
| **A26** | Venda de combustível sem bico | Item de saída com código da ANP, de filial habilitada ao 1300, sem `Combustivel_Numero_Bico`, em qualquer modelo (NFC-e, cupom ou NF-e). Sem bico, o item não entra na leitura sugerida. |
| **A27** | Tanque de combustível sem bico ligado | Tanque em uso, com produto de código da ANP e sem `Cad_Lmc_Bico` vigente. A cartilha da ANP proíbe tanque não interligado a bomba, salvo óleo usado, desativação protocolada e cisterna de água de chuva; o Guia manda informá-lo com número de bico a partir de 990 (seção 7). |

## 11. O que entra no próximo "consolidar"

**9 entidades novas (107 campos), todas na Contabilidade & Fiscal.**

| Entidade | Tipo | Campos | Vigência | Seção |
|---|---|---|---|---|
| `Cad_Lmc_Tanque` | cadastro do usuário (sem carga) | 14 | sim | 5.1 |
| `Cad_Lmc_Bomba` | cadastro do usuário (sem carga) | 13 | sim | 5.2 |
| `Cad_Lmc_Bomba_Lacre` | fato com datas | 5 | não | 5.3 |
| `Cad_Lmc_Bico` | cadastro do usuário (sem carga) | 9 | sim | 5.4 |
| `Mov_Lmc_Tanque_Dia` | fato diário | 17 | não | 6.1 |
| `Mov_Lmc_Bomba_Intervencao` | fato | 12 | não | 6.2 |
| `Mov_Lmc_Bico_Leitura` | fato diário (por trecho) | 10 | não | 6.3 |
| `Mov_Nota_Fiscal_Entrada_Item_Tanque` | fato (C171) | 4 | não | 6.4 |
| `Mov_Usina_Producao_Dia` | fato diário | 23 | não | 8.1 |

Com isso o dicionário iria de 1.220 para **1.229 entidades** e de 14.154 para **14.261 campos** (soma deste ensaio, sem os outros documentos que ainda esperam o "consolidar").

**Nenhuma entidade existente muda.** Valores novos de domínio:

| Onde | O que entra |
|---|---|
| `modulo_fiscal_opcional` (`Cad_Classe_Sistema`) | 2 valores: `efd_combustivel_lmc_1300` e `efd_usina_1390` (provisórios, nenhum ligado) |

**Cargas:** nenhuma entidade tem carga (são cadastros e movimentos do cliente); só as 2 linhas do domínio.

**Textos que a consolidação corrige.** (1) O documento 175, seção 5.6, descrevia `Mov_Nota_Fiscal_Entrada_Item_Tanque` com o tanque por código; a entidade nasce aqui, com referência ao tanque (Q175-E4 e D-N482). (2) O Anexo F do documento 167 e a cobertura do 175 passam a apontar para o documento 218 nos registros 1300 a 1391 e C171. (3) O documento 38, seção 1.13, perde a linha da Q167-6. **Nada deste documento mexe** nos registros do C165, do Bloco K, nem no Motor de Regras: o Bloco 1 não decide cClassTrib nem cria código de classificação tributária.

## 12. Perguntas

### 12.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q218-1** | Cadastros `Cad_Lmc_Tanque`, `Cad_Lmc_Bomba`, `Cad_Lmc_Bomba_Lacre` e `Cad_Lmc_Bico` como na seção 5 (produto no tanque e não no bico; tanque representante nos interligados; valor máximo do contador no bico)? | Sim |
| **Q218-2** | `Mov_Lmc_Tanque_Dia` como única peça gravada por dia (físico informado; os cinco valores calculados gravados no fechamento do dia; 1300 e volume disponível somados na geração)? | Sim |
| **Q218-3** | `Mov_Lmc_Bico_Leitura` por trecho e `Mov_Lmc_Bomba_Intervencao` na bomba, com a divisão do 1320 pelo contador feita na geração e a leitura sugerida a partir dos encerrantes dos documentos de venda (nota ou cupom)? | Sim |
| **Q218-4** | O C171 como `Mov_Nota_Fiscal_Entrada_Item_Tanque` com referência ao tanque, no lugar do desenho do documento 175, seção 5.6? | Sim |
| **Q218-5** | Usina: `Mov_Usina_Producao_Dia`, o 1390 derivado dos produtos com 1391 e o `COD_PROD` pela tabela 5.8 que já existe em `Cad_Efd_Codigo_Estadual`? | Sim |
| **Q218-6** | Dois valores novos de habilitação (`efd_combustivel_lmc_1300` e `efd_usina_1390`), nenhum ligado por padrão, com `IND_COMB` e `IND_USINA` derivados? | Sim |
| **Q218-7** | Os 27 avisos da seção 10 (21 do desenho original e 6 da seção 14), com o **limite de variação só quando o posto o preencher** (o ERP não traz 0,6% pronto) e sem tolerância na comparação com as vendas, até o contador dizer qual vale? | Sim |
| **Q218-8** | Você me envia o Ajuste SINIEF 14/2025 e o Ajuste SINIEF 01/92 (CONFAZ ou Diário Oficial), para eu conferir o que li de fonte secundária? (A Resolução ANP 884/2022 chegou em 12/11/2026, no Diário Oficial.) | Sim, sem pressa |
| **Q218-9** | Aplico tudo, inclusive Q218-10 a Q218-17, no próximo "consolidar"? | Sim |
| **Q218-10** | A cadeia da seção 14: o papel (usina, distribuidor, posto, grande consumidor) **derivado da autorização ANP**, o canal de venda **derivado do modelo do documento**, **sem entidade nova** para o distribuidor, e a habilitação do C165 como está no documento 175? | Sim |
| **Q218-11** | O campo `Limite_Variacao_Percentual` no tanque e o aviso A22, sem valor preenchido pelo ERP (a Resolução 884 cita 0,6%), com a comparação **por produto e por dia**, como o campo 8 do Anexo? | Sim |
| **Q218-12** | Os Termos de Abertura e de Fechamento do LMC (a cartilha os manda elaborar "conforme tabela do Anexo"; o Anexo da 884 no Diário Oficial não os traz) entram no ERP? | Não, até o contador dizer o modelo (C356) |
| **Q218-13** | O aviso A11 por bico quando todos os itens trazem o bico e por produto nos demais casos, com o cupom contado pelos documentos ou pela Redução Z, **nunca pelos dois**? | Sim |
| **Q218-14** | O vínculo posto-distribuidor (bandeira e origem do combustível na bomba) como cadastro? | Não agora (D-N68); a origem na bomba sai do fornecedor da última entrada |
| **Q218-15** | Dois campos opcionais de **transferência entre tanques** em `Mov_Lmc_Tanque_Dia`, com o escritural do tanque somando a recebida e subtraindo a enviada (item 13 do Anexo da 884)? | Sim |
| **Q218-16** | Três campos opcionais na intervenção da bomba: volume do encerrante substituído, volume do novo e número do relatório de manutenção (item 13.3 do Anexo)? | Sim |
| **Q218-17** | A folha do LMC da ANP (campos 1 a 13 do Anexo) como **relatório** dos mesmos dados, sem entidade nova, com o campo 10 (valor das vendas) somado dos itens vendidos? | Sim |
| **Q218-18** | A perda de até 0,6% da gasolina que a Solução de Consulta Cosit 223/2023 admite como custo (lucro real): o ERP mostra, no relatório do LMC, a perda **dentro e fora do limite** por produto e por dia, **sem campo novo** e **sem adição automática** ao e-Lalur, e o aviso A22 cita a solução de consulta (seção 14.8)? | Sim |

### 12.2 Para o contador

Estas perguntas estão no documento 188, Parte 22 (C335 a C357). Aqui só a lista e o tratamento provisório.

| Nº | Pergunta | Provisório |
|---|---|---|
| **C335** | O Ajuste SINIEF 14/2025 (item VIII do § 3º da cláusula primeira do Ajuste SINIEF 2/2009, efeitos desde 01/09/2025) obriga o posto a informar o 1300 a 1370? Quais UF exigem e desde quando? A obrigação com a ANP continua? | O ERP gera para a filial habilitada, qualquer UF |
| **C336** | Qual norma da ANP vale hoje para o LMC? A Resolução ANP 884/2022, lida no Diário Oficial de 08/09/2022 (edição 171, p. 62; ementa de 05/09/2022; o Anexo cita "8 de setembro"): LMC do revendedor varejista, diário, por produto, com limite de 0,6% do estoque físico e justificativa em "13) Observações". Há alteração posterior? O que o posto faz além de justificar? | Limite só se o posto o preencher; aviso A22 |
| **C337** | Fórmula da perda e do ganho no 1300 e no 1310: escritural menos físico (perda) e físico menos escritural (ganho)? Há outro componente (evaporação, aferição)? O campo 8 do Anexo da 884 é **um saldo líquido por produto** (fechamento menos escritural), e o 1300 tem perda e ganho em dois campos: somar sem compensar entre tanques bate com o campo 8? | Leitura minha, na seção 6.1; o A22 usa o saldo líquido do produto |
| **C338** | O estoque do início do dia é o físico do fechamento do dia anterior? No primeiro dia, parte do inventário ou de outra fonte? | Físico do dia anterior; primeiro dia digitado |
| **C339** | O volume recebido do dia (C171) vale pela `Data_Entrada` da nota ou pela data da descarga? E quando a soma dos C171 do item difere da quantidade da nota? | `Data_Entrada`; só aviso |
| **C340** | Tanques interligados: o 1310 soma abertura, entrada, saídas e físico, e a capacidade (`CAP_TANQUE`) é a soma? O tanque sem bico (990 em diante) fica sob qual bomba? | Soma; sob a primeira bomba, com aviso |
| **C341** | O número do bico é único por estabelecimento ou por bomba (o 1320 só cita o número)? O número da bomba da nota (até 3 posições) tem relação com a série do 1350? | Único por filial; sem relação automática |
| **C342** | Intervenção: o campo `MOT_INTERV` é o motivo (o Guia o descreve como nome da empresa)? Como numerar `NR_INTERV` sem o órgão? O CNPJ e o CPF saem sempre os dois? | Motivo; sequencial do posto; ambos opcionais |
| **C343** | Contador no valor máximo: o primeiro 1320 vai até o valor máximo e o segundo parte de zero; em qual deles vai a aferição? | No primeiro |
| **C344** | Quais produtos entram no 1300 (gasolinas, diesel, etanol, mistura com biodiesel, querosene)? GNV fica de fora? `IND_COMB` sai `S` com movimentação ou estoque? A comparação entre venda do contador e das notas tem tolerância? | Produto com código da ANP; GNV fora; sem tolerância |
| **C345** | 1350 e 1360: bombas e lacres que existiram em algum dia do período, ou os que existem no último dia? Bomba cedida em comodato é "pertencente ao varejista"? | Os que existiram no período |
| **C346** | Usina: o 1390 sai por produto com 1391; o insumo (`COD_ITEM`) é a cana ou o milho? O que sai quando há estoque mas não há produção no produto? Qual `COD_PROD` vale para quem tem tabela 5.8 própria da UF? | Produtos com 1391; insumo é o item usado; UF e depois genérica |
| **C347** | Usina: o balanço de estoque (seção 8.2) está certo? Como lançar a transformação de anidro em hidratado e o mel residual do açúcar? | Equação da seção 8.2, só aviso |
| **C348** | Usina: como derivar `TP_RESIDUO` e `QTD_RESIDUO` das três quantidades (bagaço, DDG e WDG)? O 1391 é 1:1 ou 1:N com o 1390 (o Guia diz as duas coisas)? Campos "O" sem valor saem vazios ou com zero? | Tabela da seção 8.2; vazios com aviso |
| **C349** | O limite de 0,6% do art. 5º da Resolução 884 é sobre o estoque físico de **abertura** ou de **fechamento**? A variação é por produto (como o campo 8 do Anexo) ou por tanque, por dia ou **acumulada** (a minuta falava em "avaliações acumuladas", sem período)? Vale também para o ganho? | Saldo líquido do produto, por dia, sobre o estoque físico de fechamento; perda e ganho; só aviso |
| **C350** | Quem pode fornecer combustível ao posto: a cartilha cita o distribuidor autorizado (item 3) e, na amostra-testemunha, o fornecedor de etanol e o TRR. A usina vende etanol direto ao posto (a Lei 14.292/2022 só li em cartilha estadual)? Há regra por produto (gasolina, diesel, etanol)? | Distribuidor, comercializador de etanol, produtor de biocombustíveis e TRR; só aviso A25 |
| **C351** | Distribuidor: quais obrigações fiscais e da ANP valem, por UF e por produto (EFD C165 e 0206, relatório COTEPE do Convênio ICMS 199/2022 para diesel, biodiesel e GLP, SIMP)? O distribuidor envia dados à ANP por outra norma (a Resolução ANP 729/2018 foi citada pelo IBP na consulta; não li)? | Só C165 e 0206, por habilitação; nenhum registro novo |
| **C352** | Grande consumidor (consumidor final que compra a granel do distribuidor): tem autorização ou registro na ANP, e de que tipo? Com tanque próprio, informa o 1300? | Sem autorização de combustível; fora do 1300 |
| **C353** | Cupom fiscal de combustível (SAT, CF-e-ECF, ECF): quais UF ainda o admitem para combustível, e o leiaute do cupom admite bico e encerrante? A comparação por produto (A11) basta? | A11 por produto, sem tolerância |
| **C354** | A vedação de o posto vender combustível a outro revendedor (cartilha da ANP) tem exceções (venda a distribuidor, devolução, transferência entre filiais)? Quais CFOP ficam fora do aviso A24? | Aviso para qualquer CFOP, só quando o comprador tem autorização vigente de posto |
| **C355** | Transferência de produto entre tanques do posto (item "e.", entre 13.4 e 13.5 do Anexo da 884 no Diário Oficial): entra no 1310 como entrada e saída do tanque, como ajuste, ou fica fora do EFD? O escritural do tanque deve somá-la e subtraí-la? | Dois campos de transferência no tanque; só no escritural por tanque; no produto o efeito é zero |
| **C356** | Termos de Abertura e de Fechamento do LMC: a cartilha da ANP manda elaborar "conforme tabela constante do Anexo" da 884, mas o Anexo do Diário Oficial não os traz. Qual é o modelo, quem assina, e entra no EFD? | Não desenhado |
| **C357** | Solução de Consulta Cosit 223/2023 (perda de até 0,6% da gasolina como custo no lucro real): (a) vale para outros combustíveis (etanol, diesel)? (b) sobre qual base e período se mede o 0,6% (a 884 diz estoque físico e campo 8)? (c) a parte acima do limite é indedutível, ou depende de prova e justificativa, e entra como adição na Parte A do e-Lalur? (d) a solução vale para quem não a consultou? (e) a SC Cosit 76/2021, a que ela é "parcialmente vinculada", muda algo? | Nada automático; relatório com perda dentro e fora do limite (Q218-18) |

### 12.3 Para a equipe

| Nº | Pergunta |
|---|---|
| **Q218-E1** | Há cliente (ou projeto) com posto revendedor de combustíveis ou com usina de açúcar e álcool? Sem cliente, o desenho fica pronto e **desligado**, como manda a D-N68. |
| **Q218-E2** | Como chegam as leituras dos contadores e a medição dos tanques: automação de pista, planilha ou digitação? `Origem_Dado` aceita as três; confirmar. |
| **Q218-E3** | O posto mede os tanques todos os dias (régua ou sonda) e quem fecha o dia? O fechamento grava os valores calculados; confirmar se o posto fecha por dia ou por mês. |
| **Q218-E4** | A produção da usina vem das ordens de produção (`Mov_Ordem_Producao`) ou é digitada num lançamento próprio? A ordem de produção não tem esmagamento, mel residual, anidro e hidratado nem resíduos. |
| **Q218-E5** | O estoque de combustível do posto é controlado pelo módulo de Estoque (um local por tanque) ou só pelo livro? Isso decide se o `ID_Local_Estoque` do tanque é usado. |
| **Q218-E6** | A nota de saída do posto (NFC-e) já leva bico, bomba, tanque e encerrante em todos os itens de combustível? Sem isso a leitura sugerida a partir das notas não funciona. |
| **Q218-E7** | Os combustíveis do posto têm código da ANP no cadastro do produto (`ID_Produto_Anp`)? Sem ele o ERP não sabe que o item é combustível. |
| **Q218-E8** | Quais modelos de documento os postos clientes usam para vender (NFC-e, SAT ou MFE, CF-e-ECF, ECF)? O PDV grava bico e encerrante no item do cupom? Sem bico no cupom, o ERP só compara por produto (A11). |
| **Q218-E9** | Há cliente que seja **distribuidor** de combustíveis (compra da usina e revende ao posto ou a grande consumidor), ou cliente **grande consumidor** com tanque próprio? O que ele precisa além do C165 e do 0206: bases e tanques, relatório COTEPE, SIMP? Sem cliente, nada se desenha (D-N68). |

## 13. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **O Ajuste SINIEF 14/2025 foi lido só em fonte não oficial** (site de legislação e notas de secretarias estaduais). Não li o ato no CONFAZ nem no Diário Oficial; o que digo sobre efeitos, data e alcance é por essa fonte e vai ao contador (C335).
3. **A Resolução ANP nº 884/2022 foi lida no Diário Oficial, na impressão do site da Imprensa Nacional** (edição 171, seção 1, página 62, de 08/09/2022), que a própria página diz **não substituir a versão certificada**; antes, em duas cópias não oficiais (LegisWeb e Brasil Postos), com o mesmo texto. Conferi com a **Cartilha do Posto Revendedor da ANP** (maio de 2026, oficial, que não substitui a norma) e com a **minuta** do relatório da Consulta Pública 04/2022 e da Agenda Regulatória 4.22 (li as páginas 1 a 16 do relatório, não a carta da AbriLivre, em imagem). O FAQ do LMC no site da ANP, que você indicou, chegou à minha leitura **só em resumo** de ferramenta (data de 04/07/2024, não verificada) e **não o uso como fonte literal**. A Portaria DNC 26/1992 deixa de ser fundamento. O limite é campo do posto (C336, C349).
4. **Não verifiquei, UF por UF, quem exige o 1300 a 1370 nem desde quando.** Pode haver exigência estadual diferente da do Guia.
5. **O Guia não dá as fórmulas** da perda, do ganho, do estoque de abertura e do balanço da usina. As que escrevi são **leitura minha**, só como cálculo e aviso (C337, C338, C347).
6. **O Guia tem pontos que se contradizem** (descrição de `MOT_INTERV`; ocorrência do 1391 como 1:1 e 1:N) e campos "O" cujo vazio o desenho não resolve sozinho (C342, C348). O ERP avisa e não preenche zero.
7. **Não desenhei** o envio do LMC eletrônico à ANP, a guarda do livro físico, nem a ligação do LMC com o estoque além do aviso A10: dependem da norma da ANP; a 884 diz só que os dados vão à ANP "quando notificado" (art. 3º) e que o LMC dos seis últimos meses fica no posto (art. 4º).
8. **Não desenhei** o IBS e a CBS dos combustíveis neste bloco: ficam nos documentos 170 e 173. O Bloco 1 não decide cClassTrib.
9. **Os PDFs do Paraná que você enviou durante o desenho** (Resolução SEFA 20/2017, a seção do RICMS-PR sobre energia elétrica e a do SISCRED) **não tratam do Bloco 1**; estão registrados na D-N577 e afetam só a Q215-5.
10. **As leituras minhas** (fórmulas, data da entrada, tanque sem bico, lacres do período, derivação do resíduo) estão marcadas e vão ao contador; nenhuma vira regra no código.
11. **A 884 não diz qual estoque físico** (abertura ou fechamento) é a base dos 0,6%, nem o período; a minuta falava em "avaliações acumuladas". A base de fechamento, por produto e por dia, é leitura minha (C349).
12. **Não sei se o PDV grava bico e encerrante no cupom**, nem se o leiaute do cupom os admite, nem quais UF ainda aceitam cupom para combustível. O desenho funciona sem bico no cupom (A11 por produto) e pergunta (Q218-E8, C353).
13. **Distribuidor: não desenhei** o relatório do Convênio ICMS 199/2022 (lido só em site não oficial; alcança diesel, biodiesel e GLP/GLGN), a indicação do ICMS monofásico anterior no documento, as bases e tanques do distribuidor nem o envio à ANP pelo SIMP. Dependem de norma que não li e de haver cliente (C351, Q218-E9). O envio de dados dos demais elos da cadeia (Resolução ANP 729/2018, citada numa contribuição do IBP) também não foi lido. A lista de fornecedores aceitos pelo A25 e a venda direta da usina ao posto são leitura minha (C350).
14. **Não desenhei** o controle do tanque de grande consumidor, nem o vínculo posto-distribuidor (bandeira, origem na bomba), nem os termos de abertura e fechamento, nem o boletim de conformidade e a análise de qualidade do recebimento (Q218-12, Q218-14).
15. **O Anexo tem pontos que o texto não resolve:** os termos de abertura e de fechamento, que a cartilha cita e o Anexo do Diário Oficial não traz; o item rotulado "e." entre 13.4 e 13.5 (**está assim também no Diário Oficial**, então não é erro das cópias); a data (a ementa e a assinatura são de 05/09/2022, a publicação é de 08/09/2022 e o cabeçalho do Anexo diz "8 de setembro", o que parece erro do próprio texto). Como o EFD separa perda e ganho e o campo 8 é um saldo só, a conciliação vai ao contador (C337, C356).
16. **A Solução de Consulta Cosit nº 223/2023 foi lida só na página do Diário Oficial de 29/09/2023** que você enviou, e só a parte que cita a 884 (as demais soluções da página estão na seção 14.8, sem desenho). Não li a SC Cosit nº 76/2021, a que ela é parcialmente vinculada. O alcance para outros combustíveis, base e período e o tratamento do que passa de 0,6% são perguntas ao contador (C357); o que escrevi do e-Lalur é leitura minha.

## 14. Versão 2: cadeia de comercialização, canais de venda e o distribuidor

*Pedido seu de 12/11/2026, depois da entrega da primeira versão: "a venda pode ser feita através de nota fiscal ou cupom fiscal" e "tem a figura do distribuidor, que não é nem o posto, nem a usina: compra da usina e revende para o posto, ou para o consumidor final, no caso de grandes consumidores". Esta seção responde aos dois pontos e incorpora a **Cartilha do Posto Revendedor de Combustíveis** da ANP (7ª edição, revisão de maio de 2026), que você enviou e que **li inteira (23 páginas)**, e dois documentos oficiais da ANP que você enviou em seguida: o **Relatório da Consulta e Audiência Públicas nº 04/2022** (22 páginas; li o texto das páginas 1 a 16; as páginas 17 a 22 são a carta da AbriLivre, em imagem, e **não as li**) e o **2º Relatório da Agenda Regulatória 2022-2023** (165 páginas; li só o índice e o item 4.22, que trata do LMC). **Versão 2.2 (12/11/2026):** você enviou a Resolução 884 como saiu no Diário Oficial e a página do DOU com a SC Cosit 223/2023 (14.8). **Versão 2.1 (12/11/2026):** você pediu para ler o Anexo da Resolução ANP 884/2022, e li o **texto completo da norma, com o Anexo**, primeiro em **duas cópias de sites não oficiais** (LegisWeb e Brasil Postos), que na versão 2.2 conferi no Diário Oficial. Nada aqui entra no dicionário agora.*

### 14.1 O que mudou em relação à primeira versão

1. **O cupom fiscal já existe no dicionário como documento de saída.** O cupom do ECF (C460 e C470), o CF-e-ECF (C465) e o CF-e-SAT (C800 e C860) são gravados em `Mov_Nota_Fiscal_Saida` e `Mov_Nota_Fiscal_Saida_Item`, com `ID_Equipamento_Fiscal` e o modelo em `ID_Modelo_Documento`. A Redução Z (C405, C420 e C425) fica em `Mov_Ecf_Reducao_Z*`, com a **quantidade por produto** em `Mov_Ecf_Reducao_Z_Totalizador_Item`. Não é preciso nenhuma entidade nova. O que muda é a **comparação** entre o contador da bomba e as vendas (aviso A11) e a **leitura sugerida**, que passam a valer para qualquer canal (14.3).
2. **O distribuidor não precisa de entidade nova.** O papel dele já se declara em `Cad_Participante_Autorizacao_Anp` (tipo `distribuidor`), o estabelecimento já é participante (`Cad_Filial.ID_Participante`) e a habilitação do C165 já existe (`efd_combustivel_c165`, documento 175). O que faltava eram **avisos que cruzam o papel com a habilitação e com o documento de venda** (14.4).
3. **A norma do LMC deixou de ser só fonte secundária.** A cartilha da ANP diz que o LMC foi instituído pela **Resolução ANP nº 884, de 05/09/2022** e cita o limite de **0,6%** de variação do estoque físico. A Agenda Regulatória (ação 4.22, "Concluída") e o relatório da Consulta Pública 04/2022 dizem que a 884 **revisou a Portaria DNC 26/1992 para a revenda varejista de combustíveis automotivos, sem alterar o mérito**. Logo, **o LMC é do posto**; o distribuidor não tem LMC por essa norma. A Resolução 884 foi lida na versão 2.1 em duas cópias não oficiais e na 2.2 no **Diário Oficial**, com o mesmo texto; o relatório da consulta mostra a **minuta**, e o que vale é o texto final (14.5 e 14.7).
4. **Versão 2.1: o Anexo da 884 acrescenta três pontos ao desenho** (14.7): a transferência entre tanques (`Volume_Transferencia_Recebida` e `_Enviada`), a troca de encerrante (três campos na intervenção da bomba) e a folha do LMC como relatório. Corrige também o aviso A22, que passa a ser **por produto e por dia**, sobre o saldo líquido do campo 8.
5. **Versão 2.2: o Diário Oficial confirma o texto da 884 e a SC Cosit 223/2023 liga a perda de até 0,6% da gasolina ao custo no lucro real** (14.8). Nenhum campo e nenhum aviso novo (o texto do A22 só ganha uma citação, se você aprovar a Q218-18); uma pergunta a você (Q218-18) e uma ao contador (C357).

### 14.2 Quem é quem na cadeia

O desenho trata de cinco papéis. O papel **não é cadastro novo**: sai de `Cad_Participante_Autorizacao_Anp` (autorização vigente na data da operação), e quem não tem autorização de combustível é, para o ERP, consumidor.

| Papel | Compra de | Vende a | Documento de venda | Tipo em `agente_cadeia_combustiveis` | O que a EFD-ICMS/IPI pede |
|---|---|---|---|---|---|
| **Usina ou produtor de etanol** | Cana, milho (insumo) | Distribuidor; **posto diretamente**, no caso do etanol (leitura minha, C350) | NF-e | `produtor_biocombustiveis`, `comercializador_etanol` | 1390 e 1391 (seção 8) |
| **Distribuidor** | Usina, refinaria, importador | Posto revendedor; **grande consumidor** final | NF-e | `distribuidor` | C165 e 0206 (documento 175); **não** informa o 1300, porque o LMC da ANP é da revenda varejista |
| **Posto revendedor** | Distribuidor (e, pela cartilha, fornecedor de etanol e TRR) | Consumidor final | NFC-e, cupom (SAT, CF-e-ECF, ECF) ou NF-e | `posto_revendedor` | 1300 a 1370 e C171 (seções 5 a 7); **não** informa o C165 |
| **Grande consumidor** | Distribuidor | Ninguém (consome) | Recebe NF-e | Sem autorização de combustível | Nada de combustível; **fica fora** do 1300 (leitura minha, C352) |
| **TRR** | Distribuidor | Consumidor final | NF-e | `transportador_revendedor_retalhista` | Só existe no domínio; **não desenhado** neste documento |

Três observações. **Primeira**: o **distribuidor não é a usina nem o posto**; ele compra a granel e revende a granel, **não tem bico** e por isso não tem 1300. O estoque dele fica em `Cad_Local_Estoque`, como o de qualquer produto (Q218-E9 pergunta se isso basta). **Segunda**: o posto **não é obrigado** a ter distribuidor no caminho, porque a cartilha da ANP nomeia o "fornecedor de etanol" ao lado do distribuidor e do TRR. **Terceira**: o grande consumidor que tem tanque próprio não faz LMC de posto; se algum cliente quiser controlar o tanque de consumo, é desenho à parte, que **não fiz** (limite 14 da seção 13).

### 14.3 Canais de venda do posto

O 1320 (volume vendido) sai do **contador da bomba** e **não depende do documento de venda**. O documento só entra em dois lugares: na **leitura sugerida** (`Origem_Dado = sugerida_dos_documentos`) e no **aviso A11**. Por isso o desenho não cria campo de "canal de venda": o canal é **derivado do modelo do documento** (`Cad_Modelo_Documento_Fiscal.ID_Tipo_Modelo`).

| Canal | Onde está no dicionário | Leva bico e encerrante? | Efeito no livro |
|---|---|---|---|
| **NF-e** (55) | `Mov_Nota_Fiscal_Saida` e `_Item` | Sim, nos campos `Combustivel_*` do item | Leitura sugerida por bico; A11 por bico |
| **NFC-e** (65) | `Mov_Nota_Fiscal_Saida` e `_Item` | Sim, nos mesmos campos | Idem |
| **CF-e-SAT** (59), **CF-e-ECF** (60) e **cupom de ECF** (02 e 2D) | `Mov_Nota_Fiscal_Saida` e `_Item`, com `ID_Equipamento_Fiscal` | **Os campos existem no item, mas não conferi se o leiaute do cupom os admite nem se o PDV os grava** (Q218-E8) | Se o item trouxer o bico: igual à NF-e. Se não: **só A11 por produto** |
| **Redução Z do ECF** (C405, C420, C425) | `Mov_Ecf_Reducao_Z*` | Não: só produto e quantidade do dia | **A11 por produto**, e só quando os cupons do equipamento naquele dia **não** estão gravados como documentos |

**Como o aviso A11 passa a funcionar** (substitui a redação da primeira versão):

1. **Por bico e por dia**, quando **todos** os itens de combustível vendidos naquele produto e naquele dia (de qualquer modelo) trazem `Combustivel_Numero_Bico`: soma dos volumes do bico no livro contra a soma das quantidades dos itens com o mesmo bico.
2. **Por produto e por dia**, nos demais casos: soma dos volumes de todos os bicos do produto contra a soma das quantidades dos itens de saída do produto (código da ANP), de **qualquer modelo**.
3. **Sem contar duas vezes**: se o equipamento tem os cupons do dia gravados como documentos, vale a soma dos itens; se só tem a Redução Z, vale a quantidade de `Mov_Ecf_Reducao_Z_Totalizador_Item`. **Nunca os dois** para o mesmo equipamento e o mesmo dia.
4. O aviso só informa a diferença, **sem tolerância** (C344). Venda por NF-e a pessoa jurídica (posto que vende diesel a granel, por exemplo) entra na soma como qualquer outra.

A **leitura sugerida** (seção 6.3) continua usando só itens que **trazem** bico e encerrantes. Item de cupom sem bico **não gera sugestão**; o ERP avisa (A26) e a leitura vem da automação de pista ou da digitação.

### 14.4 O distribuidor e os avisos que cruzam o papel com o documento

O dicionário **já sabe** quem é o distribuidor (autorização ANP do tipo `distribuidor`), sabe vender para ele e dele comprar (NF-e), e sabe gerar o C165 e o 0206 quando a filial está habilitada (documento 175). Este documento **não cria entidade para o distribuidor**. Acrescenta seis avisos (A22 a A27, seção 10), todos derivados, nenhum grava dado novo:

| Aviso | O que cruza | Fonte da regra |
|---|---|---|
| **A23** | Habilitação contra autorização ANP | Guia: o 1300 é do varejo e o C165 é de distribuidora, refinaria e revendedora, e o posto não o apresenta; cartilha: a revenda exige autorização |
| **A24** | Posto vende combustível a participante com autorização de `posto_revendedor` | Cartilha, vedações, 1º item: o posto não pode vender combustível a outro revendedor, "ainda que o outro estabelecimento pertença à mesma pessoa jurídica" |
| **A25** | Entrada de combustível de emitente sem autorização de fornecedor | Cartilha, item 3 (distribuidor autorizado) e seção da amostra-testemunha (distribuidor, fornecedor de etanol e TRR); a lista de tipos aceitos é **leitura minha** (C350) |
| **A26** | Venda de combustível de posto sem bico no item | Vale para NFC-e, cupom e NF-e (14.3) |

Os outros dois avisos novos (A22 e A27) vêm só da cartilha e estão em 14.5.

**O que não desenhei do distribuidor, e por quê.** (a) O **relatório de movimentação do Convênio ICMS 199/2022** (programa COTEPE, Anexo I-A, mensal), que li **só em site não oficial**, que alcança óleo diesel, biodiesel e GLP/GLGN, e que **não cita** EFD, cupom, etanol nem gasolina. (b) A **indicação do ICMS monofásico anterior** no documento (cláusula 14 do mesmo convênio): o item de saída já tem campos de combustível, mas não conferi se cobrem esse dado, e o assunto é dos documentos 170 e 173. (c) **Bases e tanques do distribuidor** e o seu controle de estoque (`Cad_Lmc_Tanque` é do posto e aponta para a filial do posto). (d) O envio de dados à ANP pelos demais elos da cadeia: uma contribuição do IBP à consulta pública cita a **Resolução ANP nº 729/2018** como o procedimento dos outros elos; **não a li**. Tudo isso depende de norma que não li e de haver cliente distribuidor (D-N68): vai ao contador (C351) e à equipe (Q218-E9).

**Tributação.** A revenda do distribuidor segue o que o documento 170 já desenhou (CBS sem crédito na revenda; o distribuidor só é contribuinte quando importa). Nada muda aqui.

### 14.5 O que a cartilha e a Resolução 884 dizem

A cartilha da ANP **não substitui as leis e os regulamentos**, como ela mesma diz. O texto da **Resolução ANP nº 884/2022** foi lido no texto do **Diário Oficial da União** (edição 171, seção 1, página 62, de 08/09/2022) que você enviou, impresso do site da Imprensa Nacional (a página ressalva que "não substitui o publicado na versão certificada"), e confere, artigo por artigo e campo por campo do Anexo, com as duas cópias não oficiais que eu tinha lido antes, com a cartilha e com o relatório da consulta. **Datas:** a ementa e a assinatura são de 05/09/2022; a publicação é de 08/09/2022; o cabeçalho do Anexo diz "8 de setembro", o que parece erro do próprio texto; a vigência é 03/10/2022 (art. 8º). A alteração posterior, se houver, vai ao contador (C336).

| O que o texto diz | Onde | O que faço |
|---|---|---|
| **Escopo:** o LMC é "documento comprobatório de estocagem e comercialização de combustíveis automotivos pelo **revendedor varejista**"; o registro é **diário**, mesmo sem movimentação | Art. 1º e parágrafo único | Confirma que o LMC é do posto e que o distribuidor não o tem. O dia é a unidade (seção 6) |
| **Conteúdo mínimo:** compras com documento fiscal; vendas com volume **por bico**; estoque; outras entradas e saídas; **preços** de compra e venda. Numeração própria e sequencial de **bombas, tanques e filtros**. Escrituração **eletrônica ou manuscrita** em livro impresso | Art. 2º | Bate com o desenho (bico, tanque, bomba). Os **filtros** não têm cadastro: o Guia só trata de tanques que passam por um filtro único (tanque representante). Os **preços** não são do EFD; ver 14.7 |
| Os dados vão à ANP, digitais ou impressos, **quando notificado** | Art. 3º | **Não desenho** o envio (limite 7) |
| O LMC dos **seis últimos meses** fica no posto, **com a documentação fiscal**, em meio digital ou físico | Art. 4º | **Não desenho** a guarda |
| **Variação do estoque físico acima de 0,6%**, sem comprovação de movimentação, obriga o revendedor a apurar as causas; a variação se mede **pelo campo 8** (perdas e ganhos); as justificativas vão em **Observações** (campo 13.5); sem causa achada, valem as normas técnicas e ambientais; **vazamento ou infiltração**: o tanque é esvaziado e retirado de operação até um profissional ou empresa especializada comprovar que pode voltar | Art. 5º e §§ 1º a 4º | **Aviso A22** e `Limite_Variacao_Percentual` (5.1), **por produto e por dia**, como o campo 8. O texto diz "0,6% do estoque físico" e **não diz qual** (abertura ou fechamento); uso o de fechamento, **leitura minha** (C349). O ERP **não preenche o 0,6% sozinho**. O tanque retirado de operação por vazamento usa `Data_Cessacao` |
| Manter arquivado o LMC da Portaria DNC 26/1992, de modo que, com o LMC novo, **os cinco anos anteriores** estejam cobertos | Art. 6º | **Não desenho** a guarda. **Corrijo a leitura da minuta:** os cinco anos são **do LMC**, não da documentação fiscal |
| Revoga a Portaria DNC 26/1992 e a Resolução ANP 23/2004 | Art. 7º | A Portaria deixa de ser fundamento |
| A cartilha manda elaborar **Termos de Abertura e de Fechamento**, "conforme tabela constante do Anexo"; o FAQ da ANP diz que o representante legal os assina | Cartilha, item 9; FAQ | **O Anexo da 884 no Diário Oficial não traz os termos** (nem as duas cópias que li antes). Não desenho (Q218-12, C356) |
| O posto só fornece combustível por **bomba medidora** aferida pelo Inmetro e mede estoque por **régua** ou equivalente | Cartilha, itens 6 e 7 | Nada novo: é o que o livro pressupõe |
| O posto **não pode ter tanque não interligado a bomba medidora**, salvo óleo usado, desativação protocolada e cisterna de água de chuva | Cartilha, vedações | **Aviso A27**. O Guia manda informar o tanque sem bico com número de bico a partir de 990; o aviso convive com isso |
| O posto **identifica em cada bomba** o nome fantasia, a razão social e o CNPJ do fornecedor; opta por exibir ou não a **marca do distribuidor** (bandeirado ou bandeira branca) | Cartilha, itens 2 e 4 | **Não desenho** o vínculo posto-distribuidor (Q218-14). A origem na bomba é o fornecedor da última entrada, **derivada** da nota |
| Compra de combustível **a granel só de distribuidor autorizado**; recebimento com **Boletim de Conformidade** e análise de qualidade, com recusa do produto fora de especificação | Cartilha, itens 3, 5 e 6 | Aviso A25. O boletim e a análise são controle de qualidade, **fora do escopo** |

**Aviso A22** (variação acima do limite): por **produto e por dia fechado**, o saldo líquido do campo 8 (estoque físico de fechamento menos escritural, somados os tanques do produto) passa do percentual do estoque físico de fechamento, ou passa sem texto em `Observacao` de algum tanque do produto no dia. O limite é o menor valor preenchido entre os tanques do produto, e o ERP avisa quando eles diferem. Só avisa; só roda com o limite preenchido.

### 14.6 O que muda nas outras seções

1. **5.1 `Cad_Lmc_Tanque`**: ganha `Limite_Variacao_Percentual` (14 campos).
2. **6.1 `Mov_Lmc_Tanque_Dia`**: `Observacao` é o campo "13) Observações" do LMC; ganha `Volume_Transferencia_Recebida` e `Volume_Transferencia_Enviada` (17 campos; 14.7, Q218-15).
3. **6.2 `Mov_Lmc_Bomba_Intervencao`**: ganha `Volume_Encerrante_Substituido`, `Volume_Encerrante_Novo` e `Numero_Relatorio_Manutencao` (12 campos; 14.7, Q218-16).
4. **6.3 `Mov_Lmc_Bico_Leitura`**: o valor `sugerida_das_notas` de `Origem_Dado` passa a `sugerida_dos_documentos`.
5. **10 Avisos**: A11 reescrito (14.3); entram **A22 a A27**; o total vai de 21 para **27**.
6. **11, 12 e 13**: contagem (9 entidades, **107 campos**; 1.229 entidades e **14.261 campos**), perguntas Q218-10 a Q218-18, C349 a C357, Q218-E8 e Q218-E9, e limites 11 a 16.

### 14.7 O que o Anexo da Resolução 884 pede e como o desenho responde

O Anexo é o **modelo da folha do LMC por produto**. O documento 218 desenha os dados do **EFD** (registros 1300 a 1391); a folha da ANP usa quase os mesmos dados. Campo a campo:

| Campo do Anexo | O que pede | De onde vem no desenho |
|---|---|---|
| 1 e 2 | Produto da folha e data | `Cad_Lmc_Tanque.ID_Produto_Servico` e `Data_Fechamento` |
| 3 e 3.1 | Estoque de abertura, medido **por um único método**; numeração dos tanques feita pela revenda; 3.1 soma dos tanques do produto | `Volume_Estoque_Abertura` e `Numero_Tanque`. O **método** não tem campo: a **mudança de método** vai em `Observacao` (13.4) |
| 4, 4.1 a 4.4 | Volume recebido, com **número e data do documento fiscal**, tanque da descarga, volume do documento, total e volume disponível (3.1 + 4.3) | C171 (`Mov_Nota_Fiscal_Entrada_Item_Tanque`) e a nota de entrada; o disponível é soma |
| 5, 5.1 a 5.7 | Vendas: tanque, **bico ou bomba**, encerrante de fechamento e de abertura (**sem decimais**), aferições, vendas do bico (5.3 − 5.4 − 5.5), soma do dia | `Mov_Lmc_Bico_Leitura` (`Leitura_Fechamento`, `Leitura_Abertura`, `Volume_Afericao`); calculado. O 1320 do Guia admite decimais; o ERP guarda o que a bomba informa |
| 6 | Estoque escritural (4.4 − 5.7) | `Volume_Estoque_Escritural` |
| 7, 8, 9, 9.1 | Estoque de fechamento (= 9.1); **perdas e ganhos = 7 − 6**, e "se negativo, investigar vazamento"; fechamento físico por tanque | `Volume_Fechamento_Fisico`; **ver o ponto (a) abaixo** |
| 10, 10.1, 10.2 | **Valor das vendas (R$)** = vendas do dia × preço na bomba; acumulado no mês | **Não está no EFD.** Ver o ponto (d) |
| 11 e 12 | Uso do revendedor; uso da fiscalização | Nada |
| 13.1 | Número de tanques, com **capacidades nominais**, e de bicos, na primeira e na última folha de cada combustível | `Cad_Lmc_Tanque.Capacidade_Litros` e `Cad_Lmc_Bico`; relatório |
| 13.2 | Instalação ou retirada de tanques e bicos | `Data_Inicio_Uso` e `Data_Cessacao` do tanque; vigência do bico |
| 13.3 | **Troca ou modificação de encerrante**, com o volume no encerrante substituído e no novo, o CNPJ e o **número do relatório de manutenção** da empresa credenciada pelo Inmetro | `Cnpj_Empresa_Interventora` já existe; **faltam os dois volumes e o número do relatório**: ponto (c) |
| 13.4 | Modificação do método de medição dos tanques | `Observacao` |
| (rotulada "e.") | **Transferência de produto entre tanques** do mesmo revendedor, sem passar pela bomba | Ponto (b) |
| 13.5 | Variações acima de 0,6% do estoque físico, com justificativa | A22 e `Observacao` |
| 13.6 | Outras informações relevantes | `Observacao` |

**Quatro pontos que o Anexo abre.**

**(a) Perdas e ganhos: saldo líquido na ANP, dois campos no Guia.** O campo 8 do Anexo é **um número só**, fechamento menos escritural, **do produto**. O 1300 do Guia tem **dois** campos (`VAL_AJ_PERDA` e `VAL_AJ_GANHO`). A leitura da primeira versão, que soma perdas e ganhos dos tanques **sem compensar**, dá para o 1300 números diferentes do campo 8 quando um tanque perde e outro ganha. **Não mudo** a fórmula do EFD, que é a única que o Guia permite ler; **o A22 usa o saldo líquido do produto**, como o Anexo. A diferença vai ao contador (C337, C349).

**(b) Transferência entre tanques.** O Anexo manda registrar em Observações a transferência de produto de um tanque a outro sem passar pela bomba. No livro, ela **não é entrada nem venda**; no produto o efeito é zero, mas **por tanque** o escritural (abertura + entrada − saídas) fica errado e gera perda num tanque e ganho no outro. **Proposta (Q218-15):** dois campos opcionais em `Mov_Lmc_Tanque_Dia`, `Volume_Transferencia_Recebida` e `Volume_Transferencia_Enviada`; o escritural do tanque vira abertura + entrada + transferência recebida − transferência enviada − saídas (**leitura minha**). O Guia **não diz** como o 1310 trata a transferência (C355).

**(c) Troca de encerrante.** O 1320 do Guia só tem número, motivo, nome, CNPJ e CPF da intervenção. O Anexo exige, na troca ou modificação do encerrante, o volume do encerrante substituído, o do novo e o número do relatório de manutenção. **Proposta (Q218-16):** três campos opcionais em `Mov_Lmc_Bomba_Intervencao` (`Volume_Encerrante_Substituido`, `Volume_Encerrante_Novo`, `Numero_Relatorio_Manutencao`); a leitura do bico no trecho seguinte parte do encerrante novo.

**(d) A folha da ANP como relatório.** Tudo o que o Anexo pede, menos o campo 10, sai dos dados acima. O **campo 10** (vendas × preço na bomba, e o acumulado do mês) e o inciso V do art. 2º (**preços** de compra e venda) pedem o **preço na bomba por produto e por dia**, que o dicionário não tem. **Proposta (Q218-17):** o ERP produz a folha do LMC da ANP como **relatório dos mesmos dados**, sem entidade nova, e o campo 10 sai da **soma dos valores dos itens vendidos** do produto no dia (**leitura minha**: pode diferir de vendas × preço na bomba por desconto ou arredondamento).

**O que continua sem leitura.** Os termos de abertura e de encerramento (a cartilha os cita no Anexo, o Anexo do Diário Oficial não os traz); o campo 4.3, que o Anexo lista sem nota explicativa (a nota 4.2 trata do volume e a 4.4 do disponível). **O item "e." entre 13.4 e 13.5 está assim no Diário Oficial**, e não é erro das cópias. A impressão do site da Imprensa Nacional não substitui a versão certificada (a própria página diz); o PDF certificado não foi lido.

### 14.8 O que a Solução de Consulta Cosit nº 223/2023 acrescenta

A página do Diário Oficial de 29/09/2023 (edição 187, seção 1, página 122) que você enviou reúne seis soluções de consulta da Cosit. **Só a nº 223, de 22/09/2023, cita a Resolução 884**; as outras cinco estão no fim desta seção.

| O que a solução diz | Onde | O que faço |
|---|---|---|
| As perdas **iguais ou inferiores a 0,6%**, relativas à **evaporação de gasolina**, "nos termos da Resolução ANP nº 884", podem **integrar o custo das mercadorias**, no **lucro real**, para o **IRPJ** e para a **CSLL** (art. 46, V, da Lei 4.506/1964), **sem outro meio de comprovação** | Ementa, nas duas partes (CSLL e IRPJ) | Nenhum campo novo. O ERP já guarda a perda por tanque e por dia (`Volume_Perda`) e compara o saldo do produto com o limite (A22) |
| A Resolução serve de **elemento probatório idôneo** de que a perda decorre da movimentação do combustível e é razoável pela natureza da mercadoria | Ementa | A justificativa em `Observacao` (art. 5º, § 2º) passa a ter também efeito fiscal; **se a Q218-18 for aprovada**, o texto do aviso A22 cita a solução de consulta |
| A solução é "**parcialmente vinculada**" à SC Cosit nº 76/2021 | Ementa | **Não li a 76/2021** (C357) |

**O que a solução não diz.** Não fala do **que passa de 0,6%**, de **outros combustíveis**, do **período** da medição nem de qual estoque é a base. A Resolução 884 diz "estoque físico" e mede pelo campo 8 (saldo do produto no dia); como essa leitura serve ao imposto, **não sei**. Também não li a dedutibilidade no **lucro presumido**, que não depende de custo.

**Leitura minha (Q218-18, C357).** O relatório do LMC mostra, por produto e por dia, a **perda dentro e fora do limite**, para o contador decidir. **Nenhum lançamento automático** e **nenhuma adição automática** ao e-Lalur: o contador diz se a parte acima do limite é indedutível, qual a conta e o código de ajuste (C357). O custo da perda dentro do limite segue o custo da mercadoria que o dicionário já tem (módulo de Estoque e Custo); este documento não o altera.

**As outras cinco soluções da página, que li e não desenhei.** (1) **SC 199/2023** (IPI): a água mineral natural dos Ex 01 e Ex 02 do código 2201.10.00 da Tipi, mesmo com gás carbônico, é **não tributada (NT)**, e o IPI não incide. (2) **SC 208/2023** (PIS e Cofins-Importação): na importação para revenda, o crédito só se ressarce ou compensa se vier da **diferença** entre a alíquota da importação e a da revenda e for apurado **a partir de 01/01/2023** (art. 15, § 2º-A, da Lei 10.865); os créditos anteriores só podem ser aproveitados nos meses seguintes. (3) **SC 218/2023** (obrigações acessórias): a pessoa jurídica que mantém plataforma de transações *peer to peer* de *utility tokens* é *exchange* e informa à Receita as transações próprias e as dos usuários (IN RFB 1.888/2019, arts. 5º e 6º), e quem emite *utility tokens* também informa. (4) **SC 219/2023** (PIS e Cofins): a carta de crédito contemplada de consórcio é documento financeiro e **não gera crédito**, na aquisição e na venda desses títulos. (5) **SC 222/2023** (IRPJ): a baixa contábil de terrenos feita só como ajuste prévio à desestatização de empresa pública federal é **indedutível** e não é perda de capital. **Nenhuma delas toca o desenho deste documento.** Não conferi se o dicionário já cobre cada uma (IN RFB 1.888, o crédito da importação para revenda, a carta de consórcio); se você quiser, verifico e trago como pergunta.

## Anexo A. Cobertura campo a campo

Todos os campos dos registros 1300 a 1391 e do C171 do Guia 3.2.4 têm origem. `REG` é texto fixo e não aparece.

### A.1 Registros 1300 e 1310

| Registro.Campo | De onde sai |
|---|---|
| 1300.COD_ITEM | `Cad_Lmc_Tanque.ID_Produto_Servico` (o código do produto no 0200) |
| 1300.DT_FECH | `Mov_Lmc_Tanque_Dia.Data_Fechamento` |
| 1300.ESTQ_ABERT | Soma de `Volume_Estoque_Abertura` dos tanques do produto |
| 1300.VOL_ENTR | Soma de `Volume_Entrada` (C171 do dia) |
| 1300.VOL_DISP | Abertura mais entrada (calculado na geração) |
| 1300.VOL_SAIDAS | Soma de `Volume_Saidas` (1320 do dia) |
| 1300.ESTQ_ESCR | Disponível menos saídas (calculado na geração) |
| 1300.VAL_AJ_PERDA | Soma de `Volume_Perda` |
| 1300.VAL_AJ_GANHO | Soma de `Volume_Ganho` |
| 1300.FECH_FISICO | Soma de `Volume_Fechamento_Fisico` |
| 1310.NUM_TANQUE | `Cad_Lmc_Tanque.Numero_Tanque` (do representante, nos interligados) |
| 1310.ESTQ_ABERT a FECH_FISICO | `Mov_Lmc_Tanque_Dia` (somados no grupo de interligados); disponível e escritural calculados |
| 1310.CAP_TANQUE | `Cad_Lmc_Tanque.Capacidade_Litros` (somada no grupo) |

### A.2 Registros 1320, 1350, 1360 e 1370

| Registro.Campo | De onde sai |
|---|---|
| 1320.NUM_BICO | `Cad_Lmc_Bico.Numero_Bico` |
| 1320.NR_INTERV | `Mov_Lmc_Bomba_Intervencao.Numero_Intervencao` |
| 1320.MOT_INTERV | `Mov_Lmc_Bomba_Intervencao.Motivo_Intervencao` |
| 1320.NOM_INTERV | `Mov_Lmc_Bomba_Intervencao.Nome_Interventor` |
| 1320.CNPJ_INTERV | `Mov_Lmc_Bomba_Intervencao.Cnpj_Empresa_Interventora` |
| 1320.CPF_INTERV | `Mov_Lmc_Bomba_Intervencao.Cpf_Tecnico` |
| 1320.VAL_FECHA | `Mov_Lmc_Bico_Leitura.Leitura_Fechamento` (ou o valor máximo, no primeiro registro da divisão) |
| 1320.VAL_ABERT | `Mov_Lmc_Bico_Leitura.Leitura_Abertura` (ou zero, no segundo registro da divisão) |
| 1320.VOL_AFERI | `Mov_Lmc_Bico_Leitura.Volume_Afericao` |
| 1320.VOL_VENDAS | Calculado: fechamento menos (abertura mais aferição) |
| 1350.SERIE | `Cad_Lmc_Bomba.Numero_Serie` |
| 1350.FABRICANTE | `Cad_Lmc_Bomba.Fabricante` |
| 1350.MODELO | `Cad_Lmc_Bomba.Modelo` |
| 1350.TIPO_MEDICAO | `Cad_Lmc_Bomba.Tipo_Medicao` (0 analógica, 1 digital) |
| 1360.NUM_LACRE | `Cad_Lmc_Bomba_Lacre.Numero_Lacre` |
| 1360.DT_APLICACAO | `Cad_Lmc_Bomba_Lacre.Data_Aplicacao` |
| 1370.NUM_BICO | `Cad_Lmc_Bico.Numero_Bico` (990 em diante no tanque sem bico) |
| 1370.COD_ITEM | O produto do tanque do bico |
| 1370.NUM_TANQUE | O número do tanque do bico (o do representante, nos interligados) |

### A.3 Registros 1390, 1391 e C171

| Registro.Campo | De onde sai |
|---|---|
| 1390.COD_PROD | `Mov_Usina_Producao_Dia.ID_Efd_Codigo_Estadual` (tabela 5.8) |
| 1391.DT_REGISTRO | `Data_Producao` |
| 1391.QTD_MOID | `Quantidade_Insumo_Esmagado` |
| 1391.ESTQ_INI | `Estoque_Inicial` |
| 1391.QTD_PRODUZ | `Quantidade_Produzida` |
| 1391.ENT_ANID_HID | `Entrada_Transformacao` |
| 1391.OUTR_ENTR | `Outras_Entradas` |
| 1391.PERDA | `Perda` |
| 1391.CONS | `Consumo` |
| 1391.SAI_ANI_HID | `Saida_Transformacao` |
| 1391.SAIDAS | `Saidas` |
| 1391.ESTQ_FIN | `Estoque_Final` |
| 1391.ESTQ_INI_MEL | `Estoque_Inicial_Mel` |
| 1391.PROD_DIA_MEL | `Producao_Mel` |
| 1391.UTIL_MEL | `Utilizacao_Mel` |
| 1391.PROD_ALC_MEL | `Producao_Do_Mel` |
| 1391.OBS | `Observacao` |
| 1391.COD_ITEM | `ID_Produto_Servico_Insumo` |
| 1391.TP_RESIDUO | Derivado das três quantidades (seção 8.2) |
| 1391.QTD_RESIDUO | Derivado das três quantidades (seção 8.2) |
| 1391.QTD_RESIDUO_DDG | `Quantidade_Residuo_Ddg` |
| 1391.QTD_RESIDUO_WDG | `Quantidade_Residuo_Wdg` |
| 1391.QTD_RESIDUO_CANA | `Quantidade_Residuo_Bagaco` |
| C171.NUM_TANQUE | `Mov_Nota_Fiscal_Entrada_Item_Tanque.ID_Lmc_Tanque` (o número do tanque) |
| C171.QTDE | `Mov_Nota_Fiscal_Entrada_Item_Tanque.Quantidade_Armazenada` |

