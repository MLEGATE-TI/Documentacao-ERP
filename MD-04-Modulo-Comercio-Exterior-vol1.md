# MD-04 Módulo Comércio Exterior (importação pela Duimp no leiaute da Nota 77, PCCE e ICMS da importação, leitura pela API do Portal Único, Catálogo de Produtos, despesas da nota e aluguel pago; resoluções Gecex de 18/11/2026): destino MD-04

*Mlegate · ERP · 07/12/2026 · versão 2*

*Versão 2 (07/12/2026): **corrigi um achado meu** (seção 4 e linha «Perguntas para o contador»): a versão 1 dizia que as recomendações «confirmar com o contador» das Q142-6, Q142-7 e Q143-5 estavam **sem item no documento 188** e recomendava registrá-las; **você já tinha respondido as três**, então **não há o que levar ao 188**. **O resto do volume e o volume 2 não mudaram.***

*Versão 1 (07/12/2026): você escreveu **«proximo passo»** e, depois do MD-01, do MD-02, do MD-03, do MD-05, do MD-06, do MD-07 e do MD-08, entreguei o **MD-04**. Ele reúne os **cinco documentos** do plano para este assunto, **inteiros e sem alteração**: **141** (a leitura da Duimp, do PCCE e dos manuais de importação, com o escopo proposto), **142** (o desenho dos campos espelhando o leiaute, e o PCCE), **143** (as respostas da Q142, a API do Portal Único e o Catálogo de Produtos), **144** (as respostas da Q143: leitura pela API, despesas da nota, locação por pessoa física e aluguel pago) e **236** (as resoluções Gecex de 18/11/2026). **Os quatro primeiros só existiam em Word** (os documentos dizem que ficaram fora do Projeto por falta de espaço): **peguei os .docx nas suas pastas** (`ERP-Revisao25`) **e converti para texto**, como fiz com o documento 129 no MO-16; **o que muda na conversão está dito no começo de cada documento abaixo**; o 236 já estava no Projeto. **As decisões dos cinco já estão no dicionário** (revisões 26, 28 e 51; seção 3.2); **não há pergunta de desenho aberta com você** nos cinco documentos (seção 4). **Nada foi aplicado ao dicionário agora** (revisão 74) e os documentos de origem **não mudaram**.*

*Este destino tem **2 volumes**: o **volume 1** traz os documentos 141 e 142 (a leitura e o desenho da Duimp, cerca de 241 KB de origem; o total dos cinco é de cerca de 396 KB) e o **volume 2** traz os documentos 143, 144 e 236 (as respostas, a API, o Catálogo, as despesas, o aluguel e as resoluções Gecex, cerca de 155 KB de origem).*

# 1. Resumo

É o **módulo de comércio exterior (importação)**: o **B1** da D-N267. **(1) A Duimp** (141 e 142): o ERP **espelha por inteiro o leiaute da Nota 77, Anexo I** (374 caminhos; 260 viram campo e 2 links técnicos ficam de fora), com versões (0000 elaboração, 0001 registro, 0002 em diante retificação), itens, tributos de 12 tipos (entre eles CBS e IBS), memória de cálculo, cClassTrib e CST, local de consumo por item, situação com histórico e valores **com 7 casas, sem arredondar** (o arredondamento, aritmético, só quando o valor sai para título ou lançamento). **(2) O PCCE** (142 e 143): o pagamento centralizado, com as contas autorizadas do débito automático, o **pedido de ICMS à Sefaz com todo o diálogo**, a **guia do ICMS** e o repasse do despachante. **(3) A entrada de dados** (143 e 144): o ERP **importa o arquivo JSON** (tela ou lote, com avisos que não bloqueiam e correção na tela), resolve o **conflito de reimportação campo a campo** e **lê direto a API do Portal Único** (Duimp, Catálogo e PCCE). **(4) O Catálogo de Produtos** (143) e **as despesas da nota** (143 e 144: frete, seguro, outras despesas e desconto distribuídos **por item, na proporção do valor**, na Duimp e em toda nota de entrada). **(5) O aluguel pago** (144): a empresa como locatária e o `Mov_Locacao_Pagamento`, mais a regra da locação por pessoa física (guardada e calculada). **(6) As resoluções Gecex de 18/11/2026** (236): a lista de autopeças depois da 545, da 974 e da 982 e a lista «sem similar nacional» da 553; **sem entidade nova** (um valor de domínio).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Módulo** nº 30 (comércio exterior; documento 246: **Parcial**, 75%). O inventário diz «`Mov_Duimp_*` (cerca de 20 entidades)» e «Duimp, importação e exportação»; **o dicionário tem hoje 34 entidades `Mov_Duimp_*` e 53 no módulo, e os cinco documentos cobrem só a importação** (achado meu, **não corrigi o inventário**; a `Cad_Imposto_Exportacao_Aliquota` não vem destes documentos). Os percentuais **não foram recalculados** por esta reunião |
| **Origens** | **5 documentos inteiros**: 141, 142, 143, 144 e 236 (cerca de 396 KB), **os quatro primeiros convertidos do Word** |
| **No dicionário** | **Aplicado**: o B1 na **revisão 26** (documento 145; D-N415), a permissão «Decidir conflito de reimportação» na **revisão 28** (D-N439) e o que é do 236 na **revisão 51** (documento 237; D-N614). A seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao módulo** | **53**, com **550 campos** e **101 chaves estrangeiras** (medido na revisão 73; seção 3.1), em oito grupos |
| **Perguntas em aberto para você** | **Nenhuma de desenho nos cinco documentos**: foram respondidas a Q141-1 a Q141-8 (D-N411), a Q142-1 a Q142-13 (D-N413), a Q143-1 a Q143-11 (D-N414), a Q144-1 a Q144-12 («seguir com as recomendações», D-N432) e a Q236-1, Q236-3 e Q236-4 (D-N611; a Q236-2 era o pedido de envio, atendido). **Ficam coisas para você enviar ou informar** (seção 4) |
| **Perguntas para o contador** | No documento 188: a **C100 a C103** (Q144-8, Q144-10, Q144-11 e Q144-12: locação por pessoa física, retenções, crédito e comprovante), a **C286** (regime das autopeças) e a **C364** (origem 6 e 7 do importado sem similar nacional). **Não há item no 188 para as Q142-6, Q142-7 e Q143-5, e não precisa**: você as respondeu («possibilitar todos», «as 7 casas e o arredondamento aritmético padrão» e «por total»; a recomendação «confirmar com o contador» do 142 ficou superada) |
| **Decisões** | Documento 14: **D-N410** e **D-N411** (141 e 142), **D-N413** (143), **D-N414** (144), **D-N415** (a consolidação da revisão 26), **D-N432** (as Q144), **D-N609**, **D-N610** e **D-N611** (236) e **D-N614** (a consolidação da revisão 51) |
| **O que não está pronto** | **A leitura da API não foi testada** (não há credencial; as especificações foram lidas, nenhum JSON real); **as tabelas do Portal que só saem autenticadas** (métodos de valoração, regimes, fundamentos, recintos), **a carga dos domínios**, **o ato que regula o diferimento do OEA** (LC 225, art. 38), **o detalhe por item do pedido de ICMS do PCCE**, **a exportação** e **a lista consolidada da Res. 553** (seção 3.3) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início, das tabelas-resumo, das perguntas, dos limites e das decisões dos cinco documentos. **Não conferi linha a linha** as tabelas de campos das 53 entidades, as regras (R1 a R21), o mapa do leiaute (Anexo A do 142), os domínios (Anexo A do 143) nem as seções 2 a 6 do 236 (as listas de Ex, os anexos e as leituras das resoluções). **O 144 corrige o 143** (suas seções 3.2 e 3.3 tratam da seção 8 e da seção 6 do 143): **onde divergirem, vale o 144**, e **não li o conteúdo dessas correções**. **Vale o texto das origens** e, onde houve resposta sua depois, o documento 14.*

## 2.1 A Duimp espelhada (documentos 141 e 142)

O 141 mediu o que o dicionário tinha: só a nota de importação no formato da DI, sem carga, câmbio, LPCO, situação, catálogo nem ICMS. O 142 desenhou o B1 depois das suas respostas: **39 entidades em cinco grupos** (cabeçalho, itens, cadastros e parâmetros, importação do JSON e PCCE) e **369 campos**, dos quais 213 vêm do leiaute, 39 são chaves e **117 são proposta minha** fora do leiaute (ligação com o ERP, controle da importação, PCCE, vigência). **Nenhum valor do leiaute ficou sem destino.** A Duimp **não traz ICMS nem diferimento do OEA** (zero ocorrências no leiaute): o ICMS vive no PCCE. A página da Receita sobre a **Reforma Tributária do Consumo na Duimp** trouxe, fora dos 374 caminhos, os **acréscimos da base da CBS e do IBS** (TSA, TFVS, TFFA e outros, com a memória de cálculo no dossiê): `Mov_Duimp_Item_Acrescimo_Base_Cbs_Ibs`. O importador não preenche mais o cClassTrib: o sistema o define pelo **fundamento legal**; `Cad_Duimp_Fundamento_Cclasstrib` (26 pares, carga provisória) só **confere**. **A Duimp entra só por importação de arquivo e leitura da API; não há tela de digitação** (Q141-2).

## 2.2 O PCCE e o ICMS da importação (documentos 141, 142 e 143)

Três assuntos nos manuais (2018 a 2020, **os mais recentes**, Q141-8): as **contas autorizadas** do débito automático dos tributos federais; o **ICMS na importação**, com o pedido de pagamento ou exoneração à Sefaz da UF favorecida (cinco tipos de pedido); e a **entrega da carga** pelo recinto só com o ICMS declarado ou deferido. No ERP: `Mov_Pcce_Icms_Solicitacao` (o pedido), `Mov_Pcce_Icms_Historico` (todo o diálogo, Q141-3), `Mov_Pcce_Icms_Documento` (o dossiê) e, pelo 143, `Mov_Pcce_Icms_Guia` (a guia do Estado ou da GNRE). **O débito automático é baixa de título de tributo** (Q141-4), com dois avisos que não bloqueiam (sem conta autorizada vigente; Duimp sem declaração de ICMS). **Pelo 143, todos os tipos de tributo podem gerar título**, com um parâmetro por empresa que liga e desliga o débito automático; desligado, o despachante paga e repassa ou sai por guia; a guia do ICMS e o repasse geram título (`duimp_icms`). **O detalhe por item** da exoneração e do pagamento parcial **não está mapeado** (o 142 o declara).

## 2.3 A entrada dos dados e a leitura pela API (documentos 142, 143 e 144)

**Importação do arquivo** (Q142-1 e Q142-2): qualquer dos cinco blocos do leiaute, em qualquer ordem, com o original no GED; o ERP **analisa e mostra os avisos na tela**, o usuário corrige na hora ou depois, e **em lote os avisos esperam por quem entrar** (uma pendência em `Mov_Processo_Inconsistencia`, o detalhe por campo em `Mov_Duimp_Importacao_Ocorrencia`). **Reimportação** (Q143-2): se o usuário corrigiu um campo e chega a mesma versão com valor diferente, o ERP mostra o que mudou e **pergunta campo a campo** se substitui ou mantém (`Mov_Duimp_Reimportacao_Conflito`; permissão «Decidir conflito de reimportação»). **Leitura pela API** (Q143-3): `Cad_Portal_Sincronizacao`, `Mov_Portal_Sincronizacao` e `Mov_Portal_Chamada`, com credencial no cofre, execução periódica, registro das chamadas e respeito ao limite do Portal; pelas recomendações adotadas (D-N432), **chave de acesso por empresa importadora, a cada 6 horas com janela de 30 dias, só Duimp registrada** e os três assuntos (Duimp, Catálogo e PCCE). **A integração só consulta; não registra nem retifica nada no Portal.**

## 2.4 O Catálogo de Produtos, as despesas da nota e o aluguel pago (documentos 143 e 144)

**O Catálogo** (143): quatro entidades (`Cad_Produto_Catalogo` e seus atributos, códigos internos e fabricantes), a exportação em JSON como mais um tipo de arquivo, e o vínculo **opcional** com `Cad_Produto`. **As despesas** (Q143-8, 144): **todas as despesas que vêm na nota** (frete, seguro, outras) e o **desconto** são distribuídos pelos itens **na proporção do valor** (a recomendação adotada diz: o valor do item na nota, e a regra vale para **toda** nota de entrada, não só a de importação); `Mov_Duimp_Despesa_Rateio` e `Mov_Duimp_Despesa_Rateio_Item`. **O aluguel** (144): «o ERP tem que permitir receber e emitir notas de aluguel»; a empresa como **locatária** (`locataria` em `Papel_Empresa`), `Mov_Locacao_Pagamento` e o título `locacao_pagamento`; a regra da **locação por pessoa física** (receita e imóveis por locador e por ano, limite atualizado pelo IPCA, 120% de antecipação) é **guardada e calculada**, com as regras que dependem de leitura **em parâmetro de vigência** até o contador responder (C100 a C103).

## 2.5 As resoluções Gecex (documento 236)

O 236 leu 12 resoluções do Diário Oficial de 18/11/2026 e, depois, a 284, a 285 e o Decreto 12.515/2025. **A 545/2023 revoga a 285/2021 desde 01/01/2024** (hoje, uma lista só: a da 284); **a 982/2026** (vigor 23/11/2026) prorroga 878 Ex e inclui 739; a **553/2024** é a lista de bens sem similar nacional (Resolução do Senado 13/2012). **Aprovado** (D-N611): o início da vigência do Ex é a **entrada em vigor** da resolução quando o texto a fixa (Q236-1); **os 7.128 NCM vigentes da 553 entram como lista** `sem_similar_nacional_senado13`, e o Motor só **sugere** a origem 6 ou 7 (Q236-3; a decisão é do contador, C364); **o ACE 14 fica sem desenho por enquanto** (Q236-4). O 236 **corrige** o que escrevi no 235 (a 545 foi lida; «seis sem fim» eram dois; o Anexo II é de BK e BIT, como a descrição original). **A carga da 553 é a lista original de 2024, provisória**; o Anexo Único atual veio depois (Res. 822/2025, documento 239, no MD-02).

## 2.6 Regras que valem para o módulo inteiro

- **Espelho completo:** todo valor do leiaute tem campo próprio; o que não vem do leiaute está marcado como proposta minha.
- **Domínio aberto, valor do Portal:** nenhum valor de domínio é inventado; os campos de código guardam o texto do Portal e são conferidos contra `Cad_Comex_Codigo` (carga provisória).
- **Aviso, não bloqueio:** a importação, a conferência do cClassTrib e os dois avisos do PCCE não bloqueiam.
- **Parâmetro com vigência:** o débito automático, a forma de recolhimento sem débito, o limite da locação e o início da obrigação.
- **Fora do módulo:** a nota fiscal (MO-05), o título e a baixa (MO-16), o regime do IBS e da CBS (MO-08) e a lista de autopeças e o Anexo Único da 553 (MD-02).

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao módulo (medido na revisão 73)

O critério é meu: contei **as entidades que os documentos criam** (as 39 do 142, as 9 do 143 e as 5 do 144) **e que não foram contadas em outro destino**; o 236 não cria entidade. **Os documentos somam 508 campos** (369 + 83 + 56); **o dicionário tem mais** (550) porque as seções 6 do 143 e do 144 e as leituras do documento 145 acrescentaram campos às mesmas entidades (por exemplo, o pedido de ICMS foi de 14 para 26); **não conferi campo a campo** a diferença. **Fora da contagem:** **as entidades que os documentos citam, alteram ou usam e que estão contadas em outro destino**: no **MO-05**, `Cad_Autoridade_Fiscal`, `Cad_Autoridade_Fiscal_Credencial` (que ganha `Tipo_Autenticacao`, `Perfil_Portal`, `ID_Certificado`, `Data_Expiracao_Chave` e o valor `treinamento`), `Mov_Apuracao_Tributo_Item`, `Mov_Nota_Fiscal_Entrada` e `Mov_Nota_Fiscal_Entrada_Item` (que recebe o valor rateado das despesas); no **MO-06 e no MO-07**, `Cad_Servico_Tributacao_Nacional`; no **MO-07**, `Cad_Classe_Sistema` (os domínios abertos novos), `Cad_Estado` e `Cad_Municipio`; no **MO-07 e no MO-16**, `Cad_Pais`; no **MO-16**, `Cad_Conta_Bancaria`, `Cad_Moeda`, `Cad_Serie_Cotacao` e `Mov_Titulo` (os valores `duimp_tributo`, `duimp_icms` e `locacao_pagamento`); no **MO-08**, `Cad_Imovel`, `Cad_Locacao_Obrigacao_Emissao`, `Mov_Locacao_Faturamento` e `Mov_Locacao_Limite_Pf` (que ganham campos da locação por pessoa física); no **MO-12**, `Cad_Gestao_Contrato_Imovel` (que ganha o valor `locataria`), `Cad_Imovel_Proprietario` e `Mov_Locacao_Repasse`; no **MO-08 e no MO-10**, `Cad_Lista_Legal_Item` (o 236). **De uso comum ou sem destino próprio no meu levantamento:** `Cad_Certificado_Digital`, `Cad_Certificado_Digital_Uso`, `Cad_Documento`, `Cad_Empresa`, `Cad_Participante`, `Cad_Participante_Estrangeiro`, `Cad_Permissao`, `Cad_Usuario`, `Cad_Gestao_Contrato`, `Mov_Processo_Inconsistencia` e `Mov_Nota_Fiscal_Saida_Item_Importacao` (que ganha `ID_Duimp_Item`). **Não contei** as linhas de carga (a Carga28, a Carga51 e as cargas provisórias do Incoterm, dos códigos de tributo e dos 26 pares fundamento e cClassTrib) **nem** as regras do Motor. Os campos que os documentos acrescentam às entidades de outros destinos **não estão** no total. 

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Duimp: cabeçalho, situação, cargas, documentos e tributos do total (documento 142) | 15 | 127 | 26 |
| B. Duimp: itens, valores, tributos, memória de cálculo e acréscimos da base de CBS e IBS (documento 142) | 14 | 159 | 25 |
| C. Cadastros e parâmetros: operador estrangeiro, códigos do Portal, fundamento e cClassTrib, parâmetro do tributo (documentos 142 e 143) | 5 | 54 | 4 |
| D. Importação do JSON, ocorrências, conflito de reimportação e leitura pela API do Portal (documentos 142, 143 e 144) | 6 | 67 | 14 |
| E. PCCE: contas autorizadas, débito automático, pedido de ICMS, diálogo, dossiê e guia (documentos 142 e 143) | 6 | 81 | 13 |
| F. Catálogo de Produtos (documento 143) | 4 | 30 | 7 |
| G. Despesas da nota distribuídas por item (documentos 143 e 144) | 2 | 17 | 6 |
| H. Aluguel pago pela empresa como locatária (documento 144) | 1 | 15 | 6 |
| **Total** | **53** | **550** | **101** |

**Entidades por grupo.** **A.** `Mov_Duimp`, `Mov_Duimp_Versao`, `Mov_Duimp_Situacao`, `Mov_Duimp_Conferencia`, `Mov_Duimp_Equipe_Trabalho`, `Mov_Duimp_Resultado_Analise_Risco`, `Mov_Duimp_Tratamento_Administrativo_Item`, `Mov_Duimp_Carga_Referenciada`, `Mov_Duimp_Documento_Instrucao`, `Mov_Duimp_Documento_Palavra_Chave`, `Mov_Duimp_Processo`, `Mov_Duimp_Declaracao_Exportacao_Estrangeira`, `Mov_Duimp_Dossie`, `Mov_Duimp_Tributo_Total`, `Mov_Duimp_Processo_Tributo`. **B.** `Mov_Duimp_Item`, `Mov_Duimp_Item_Valor`, `Mov_Duimp_Item_Acrescimo_Deducao`, `Mov_Duimp_Item_Lpco`, `Mov_Duimp_Item_Certificado_Mercosul`, `Mov_Duimp_Item_Declaracao_Vinculada`, `Mov_Duimp_Item_Cambio`, `Mov_Duimp_Item_Atributo`, `Mov_Duimp_Item_Tributo`, `Mov_Duimp_Item_Tributo_Memoria`, `Mov_Duimp_Item_Tributo_Fundamento`, `Mov_Duimp_Item_Utilizacao_Processo`, `Mov_Duimp_Item_Utilizacao_Tributo`, `Mov_Duimp_Item_Acrescimo_Base_Cbs_Ibs`. **C.** `Cad_Operador_Estrangeiro`, `Cad_Operador_Estrangeiro_Identificacao_Adicional`, `Cad_Comex_Codigo`, `Cad_Duimp_Fundamento_Cclasstrib`, `Cad_Duimp_Tributo_Parametro`. **D.** `Mov_Duimp_Importacao`, `Mov_Duimp_Importacao_Ocorrencia`, `Mov_Duimp_Reimportacao_Conflito`, `Cad_Portal_Sincronizacao`, `Mov_Portal_Sincronizacao`, `Mov_Portal_Chamada`. **E.** `Cad_Pcce_Conta_Autorizada`, `Mov_Pcce_Debito`, `Mov_Pcce_Icms_Solicitacao`, `Mov_Pcce_Icms_Historico`, `Mov_Pcce_Icms_Documento`, `Mov_Pcce_Icms_Guia`. **F.** `Cad_Produto_Catalogo`, `Cad_Produto_Catalogo_Atributo`, `Cad_Produto_Catalogo_Codigo_Interno`, `Cad_Produto_Catalogo_Fabricante`. **G.** `Mov_Duimp_Despesa_Rateio`, `Mov_Duimp_Despesa_Rateio_Item`. **H.** `Mov_Locacao_Pagamento`.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| **O B1: 53 entidades (a Duimp, a importação e a reimportação, a leitura pela API, o PCCE e o ICMS, o Catálogo, as despesas e o aluguel pago), 14 campos novos em 5 entidades existentes, os valores `duimp_tributo`, `duimp_icms` e `locacao_pagamento` em `Mov_Titulo.Origem_Tipo`, `treinamento` em `Ambiente`, `locataria` em `Papel_Empresa` e 15 domínios abertos** (141 a 144) | **26** (documento 145; **986 entidades e 10.714 campos** naquela revisão) | D-N410, D-N411, D-N413, D-N414 e D-N415 |
| **A permissão «Decidir conflito de reimportação»** (carga) e a adoção das recomendações da Q144 | **28** (documento 154) | D-N432 e D-N439 |
| **O valor `sem_similar_nacional_senado13` (e `autopecas_nao_produzidas`) no domínio `tipo_lista_legal`, a vigência pela entrada em vigor e a carga dos 7.128 NCM da 553** (236) | **51** (documento 237; a carga é a lista original de 2024, provisória) | D-N609, D-N610, D-N611 e D-N614 |

*Leitura minha:* a coluna das revisões e das decisões vem do registro das consolidações no documento 14. **Conferi no dicionário** que as 53 entidades da seção 3.1 existem por nome. **Não conferi** campo a campo, **nem** que a Carga28 inclua a permissão (o documento 14 diz que sim).

## 3.3 O que não está no dicionário

- **O diferimento do OEA** (LC 225, art. 38): **sem campo na Duimp** e fora do desenho; o ato da RFB que regula Confia, Sintonia e OEA não chegou.
- **A leitura direta de rascunho** (valores calculados): **fora**; só Duimp registrada (Q144-3, recomendação adotada).
- **O detalhe por item do pedido de ICMS do PCCE** e o **meio de pagamento** além da guia: não mapeados.
- **Os valores dos domínios** (métodos de valoração, regimes, fundamentos, recintos, órgãos): **sem carga** até a API (Q144-7) ou as planilhas do Portal; a consulta pública do TTCE pediu CAPTCHA e **não foi contornada**.
- **A exportação:** os cinco documentos não a desenham (`Cad_Imposto_Exportacao_Aliquota` existe, sem relação com eles).
- **O ACE 14** (Res. 311/2022, 546 e as regras de origem do Decreto 12.515): **não por enquanto** (Q236-4).
- **A lista consolidada do art. 2º da Res. 553** (os Ex do inciso I): **não carregada**; depende do arquivo «Lista Vigente» (seção 4).
- **O código e a tela:** o módulo tem **desenho e dicionário**, sem protótipo.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você, de desenho:** **nenhuma nos cinco documentos.** **Para você enviar ou informar (leitura minha do documento 38):**

1. **A credencial do Portal.** O documento 14 diz que adotei a recomendação da Q144-1 (chave de acesso, no cofre, por empresa importadora); **não vi registro de quem na Mlegate é o responsável nem de quais CNPJ raiz**. **Recomendação:** informar antes de ligar a leitura da API; sem credencial o ERP segue só com a importação do arquivo.
2. **O arquivo «Lista Vigente» (xlsx)** do MDIC (a lista consolidada do art. 2º da 553), que **minhas ferramentas não leem**. **Recomendação:** enviar; até lá fica a carga provisória.
3. **As tabelas do Portal** que só saem autenticadas. **Recomendação:** esperar a credencial (carga pela API) ou enviar as planilhas do Sistema de Tabelas Aduaneiras.
4. **Os Anexos VI v1.03.00 e VII v1.01.00 da NT 007 da NFS-e** (o VII traz a tabela `cIndOp`, hoje com 27 códigos) e o **PDF de Perguntas e Respostas da NFS-e v1.00**, só com os títulos lidos (documentos 142 e 144). **Recomendação:** enviar quando houver.

**Do contador (só no 188; sem bloqueio):** a **C100** (locação por pessoa física: início da antecipação, partes relacionadas, IPCA), a **C101** (retenções no aluguel pago), a **C102** (crédito de IBS e CBS no aluguel recebido), a **C103** (comprovante do aluguel sem nota), a **C286** (o regime e o instrumento das autopeças) e a **C364** (a origem 6 e 7 e a alíquota interestadual do importado sem similar nacional). **Correção (versão 2):** o 142 recomendava **confirmar com o contador** quais tributos geram título (Q142-6) e a regra de arredondamento (Q142-7), e o 143 repetiu o arredondamento (Q143-5); **você respondeu as três** (volume 2, respostas de 29/10/2026), então **não há item a levar ao 188**. A versão 1 dizia que faltava o item e recomendava «registrar»: **estava errada**. **Enquanto isso, o ERP usa o padrão visível**: os tributos geram título com o parâmetro de débito, o arredondamento é aritmético por tributo do total da Duimp e as regras da locação ficam em parâmetro de vigência.

# 5. Fontes e limites

**Fontes:** os cinco documentos, que se apoiam no **Anexo I da Nota Copad/Coana/Suana/RFB nº 77 (04/08/2026)**, nos **três manuais do PCCE (2018, 2019 e 2020)**, nas **páginas da Receita sobre a Duimp** (elaboração, Reforma Tributária do Consumo e P&R), nas **especificações públicas da API do Portal Único** (Importador v75.2.0, Pagamento Centralizado, Catálogo de Produtos e Tabelas Comex), na **NT 007 SE/CGNFS-e**, nos **textos do Diário Oficial das resoluções Gecex** (284, 285, 545, 553, 974, 982 e outras) e no **Decreto 12.515/2025**, e nas **suas respostas** de 28 e 29/10/2026 e de 18/11/2026. **Limites que os próprios documentos declaram:** o leiaute é o da Nota 77, **não o esquema da API**; **nenhum JSON real** da Duimp, do Catálogo ou do PCCE foi lido; o PDF do Catálogo chegou como **resumo do leitor de páginas**; as páginas do CCT e do Siscomex Importação só deram o **índice**; as demais APIs (Anuentes, Receita, Secex, Sefaz, Depositários) **não foram lidas**; as retenções, o crédito e o comprovante do aluguel são **leitura minha até o contador responder**; **nada foi enviado à Receita, à Sefaz ou a ninguém**. **Limites desta reunião:** li o início, as tabelas-resumo, as perguntas, os limites e as decisões dos cinco documentos, **mas não conferi linha a linha** as tabelas de campos, as regras, os anexos nem as listas de Ex; **a contagem do módulo** (seção 3.1) é do dicionário, **por nome de entidade**, e o critério é meu; os percentuais do inventário **não foram recalculados**; **as revisões e as decisões** da seção 3.2 vêm do documento 14. **Os documentos de origem não mudaram** (só a conversão do Word para texto nos quatro primeiros); o texto inteiro deles segue abaixo.

*Cinco origens inteiras (141, 142, 143, 144 e 236), as quatro primeiras convertidas do Word, sem pergunta de desenho aberta com você; as decisões estão no 14 e entraram nas revisões 26, 28 e 51; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 141

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Conversão do Word (o documento só existia em Word; o «# Sumário» vazio do início foi retirado; 1 parágrafo longo que o Word marcou como título (itens numerados) virou item numerado; as tabelas ficam com o espaçamento do conversor). Data da origem (linha de autoria): Outubro de 2026.*

## Duimp (Nota 77), PCCE e manuais de importação: leitura para o B1 — Documento 141

> **Lê o que você enviou sobre comércio exterior**: o Anexo I da Nota Copad/Coana/Suana/RFB nº 77 (layout da Duimp), os três manuais do **PCCE** (pagamento centralizado do comércio exterior) e as páginas do Manual de Importação da Receita. **Compara com o dicionário** (revisão 25) e **propõe o escopo do B1** (o módulo de Comércio Exterior da D-N267). **Nada foi aplicado ao dicionário.** Este documento **não propõe campos**: a seção 7 só diz **que entidades** o B1 teria e faz as perguntas; a lista de campos vai em outro documento, depois das suas respostas.

*Fontes: PDF* `anexo-nota-copad-coana-77.pdf` *(Anexo I da Nota nº 77, de 04/08/2026); os PDFs* `20200116-manual-pcce-visao-sefaz-v2`*,* `manual-pcce-visao-recinto-alfandegado_v4` *e* `20180905-manual-de-preenchimento-do-pagamento-centralizado-do-comercio-exterior-v3`*; as páginas do gov.br “CCT Importação - Modal Aéreo”, “CCT Importação - Modal Rodoviário” e “Siscomex Importação”; o dicionário (revisão 25) e os documentos 14, 38, 70, 94, 115 e 140.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **A Duimp tem 374 campos em 5 blocos, 144 obrigatórios.** O leiaute é JSON. Os dados que mais importam ao ERP estão por **item**: o **local de consumo** (UF e município, obrigatórios), os tributos calculados (**12 tipos, entre eles CBS, IBS estadual e IBS municipal**) e a **memória de cálculo**, com o `cClassTrib` e o CST aplicados.
- **O dicionário cobre pouco.** Só os dados que a nota fiscal de importação leva (`Mov_Nota_Fiscal_Saida_Item_Importacao` e a `_Adicao`, que seguem o formato da **DI**, com adições) e o número da Duimp nos serviços. Não há nada de **carga (CE, RUC)**, **câmbio (cobertura, ROF)**, **LPCO**, **tratamento administrativo**, **situação e canal**, **catálogo de produtos** nem **ICMS na importação**.
- **O PCCE é uma frente à parte e o dicionário não tem nada dela.** Três assuntos: (1) **contas bancárias autorizadas** para o **débito automático** dos tributos federais da Duimp (obrigatório ter uma antes do registro); (2) **ICMS na importação**: o importador pede **pagamento ou exoneração** à Sefaz da **UF favorecida**, com **cinco tipos** de pedido; (3) a **entrega da carga** pelo recinto alfandegado só sai se o ICMS estiver declarado ou deferido.
- **A Duimp não traz ICMS nem diferimento do OEA.** Procurei “ICMS”, “diferid” e “OEA” no leiaute: **zero ocorrências**. O ICMS vive no PCCE; o diferimento do OEA (LC 225, art. 38) **não tem campo no layout que li**.
- **As páginas da Receita só entregaram o índice.** CCT aéreo, CCT rodoviário e Siscomex Importação não trouxeram texto das seções. As quatro páginas da Duimp que você mandou antes (elaboração, perguntas e respostas, RTC e a API do Portal Único) **continuam não lidas** (seção 2).
- **Proposta (seção 7):** B1 em **duas camadas**: guardar o **arquivo JSON da Duimp no GED** como prova e extrair só o necessário para nota, custo, crédito de CBS e IBS e ICMS. **Oito perguntas** na seção 8.

## 2. O que li e o que não li

| Fonte                                                                           | Como foi lida                                                                                                                                    | O que **não** vi                                                                                                                 |
|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Anexo I da Nota 77                                                              | Todas as páginas (texto). Extraí 374 caminhos do leiaute, com tipo, obrigatoriedade e descrição                                                  | Se há anexos além do I; as regras de preenchimento que a nota possa trazer fora do Anexo                                         |
| Manual de preenchimento do PCCE (26 páginas)                                    | Texto completo                                                                                                                                   | As **imagens** das telas (só o texto de apoio); a versão vigente em 2026: o arquivo tem “v3” no nome e fala de “versões futuras” |
| Manual do PCCE, visão Sefaz (10 páginas)                                        | Texto completo                                                                                                                                   | As telas; a versão vigente                                                                                                       |
| Manual do PCCE, visão recinto alfandegado (17 páginas, v4)                      | Texto completo                                                                                                                                   | As telas; a versão vigente                                                                                                       |
| CCT Importação, modal aéreo                                                     | **Só o índice** de 11 seções (publicada em 28/08/2026)                                                                                           | O texto das seções (Cargo-XML, intervenientes, fluxos da carga, casos especiais)                                                 |
| CCT Importação, modal rodoviário                                                | **Só o índice** de 9 seções (publicada em 28/08/2026)                                                                                            | O texto (CRT, MIC/DTA, despacho em zona primária e secundária)                                                                   |
| Siscomex Importação                                                             | **Só o índice** de 7 seções (atualizada em 09/08/2024)                                                                                           | O texto de LI, DI, DSI e despacho                                                                                                |
| Páginas da Duimp (elaboração, perguntas e respostas, RTC) e API do Portal Único | **Não lidas**: a ferramenta de leitura devolveu só o menu do site, o PDF de perguntas e respostas não é extraível, e a API depende de JavaScript | Tudo. Para ler preciso (a) abrir o navegador do aplicativo e pedir acesso ao site e (b) da sua autorização para baixar o PDF     |

**Datas e vigência.** Os manuais do PCCE são de **2018 a 2020**, antes da reforma do consumo. Não verifiquei o que mudou para o ICMS na importação em 2026 nem se o PCCE já recebe o IBS: o leiaute da Duimp de 2026 já prevê IBS, mas **os manuais não**.

## 3. O leiaute da Duimp (Nota 77, Anexo I)

| Bloco                       | Campos  | Obrigatórios | O que é                                                                                                                                                                                                                                                                          |
|-----------------------------|---------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dados gerais                | 42      | 23           | Identificação, importador, **carga** (CE ou RUC, unidade da RFB, frete, seguro, múltiplos conhecimentos), **documentos** de instrução, processos, declarações de exportação estrangeira                                                                                          |
| Dados dos itens             | 135     | 80           | Produto, caracterização da importação, fabricante, exportador, mercadoria, **condição de venda** (Incoterm), LPCO, certificado Mercosul, declarações vinculadas, **dados cambiais**, atributos, **tributos** (regime e fundamento), utilização de processo, **local de consumo** |
| Valores calculados          | 22      | 21           | Valores da Duimp: identificação, carga, adições, **tributos calculados** (resposta)                                                                                                                                                                                              |
| Valores calculados do item  | 56      | 4            | Condição de venda, frete, seguro, acréscimos e deduções, mercadoria e **tributos calculados com memória de cálculo**                                                                                                                                                             |
| Consulta Duimp (importador) | 119     | 16           | **Situação** (Duimp, retificação, licenciamento, controle de carga, conferência aduaneira e de anuentes), **canal** da análise de risco, equipes de trabalho, **tratamento administrativo**, carga e documentos                                                                  |
| **Total**                   | **374** | **144**      | Os blocos 1 e 2 são de **envio**; os 3 a 5 são de **resposta** (leitura minha pelo conteúdo)                                                                                                                                                                                     |

**Pontos que valem para o ERP:**

- **Número da Duimp:** 15 posições, formato `AABRSSSSSSSSSSD`, mais a **versão**, de 0 a 9999. Uma Duimp tem **várias versões** (retificações). O dicionário guarda `Numero_Declaracao` com até 15 posições e **não guarda a versão**.
- **Itens, não adições.** A DI agrupa mercadorias em adições; a Duimp tem **itens** numerados (até 5 dígitos). O dicionário segue o desenho da DI (`_Adicao` com `Numero_Adicao`).
- **Tributos calculados por item, em R\$:** os **12 tipos** são II, salvaguarda, IPI, PIS, Cofins, Cide, antidumping, medidas compensatórias, **CBS, IBS estadual, IBS municipal** e taxa de utilização. Cada tipo traz calculado, a reduzir, devido, suspenso, a recolher, recolhido, complementar e juros.
- **Memória de cálculo** (por tributo): base, base específica, base reduzida, percentual de redução, tipo e valor da alíquota (ad valorem ou específica), indicador de tributação, **valor e alíquota da tributação monofásica**, **percentual de biocombustíveis** e a lista de **fundamentos aplicados**, cada um com `cclassTrib`, **CST**, regime, fundamento e **tipo de uso** (N normal, O opcional, T teto).
- **Local de consumo** (UF e município do IBGE) é **obrigatório em todo item**: é o dado que o IBS usa para o destino.
- **Câmbio:** cobertura cambial, ROF do Banco Central (obrigatório se a cobertura passa de 360 dias, segundo a descrição), instituição financiadora e motivo da ausência de cobertura.
- **Canal da análise de risco:** verde, amarelo, vermelho ou cinza; e **tratamento administrativo** com LPCO, órgão anuente e tipo (impede registro, requer LPCO ou alerta).

## 4. Cobertura atual do dicionário (revisão 25)

| Grupo do leiaute                                                          | Onde o dicionário trata                                                                                                                                   | Cobertura                                                                    |
|---------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| Importador (CNPJ ou CPF)                                                  | `Cad_Empresa` e `Cad_Participante`                                                                                                                        | **Coberta**                                                                  |
| Número da Duimp, data do registro                                         | `Numero_Declaracao`, `Data_Declaracao` e `Tipo_Declaracao` {di, duimp, dsi} em `Mov_Nota_Fiscal_Saida_Item_Importacao`; `Numero_Duimp` nos serviços (DPS) | **Parcial:** sem versão, sem situação                                        |
| Caracterização (por conta e ordem, por encomenda)                         | `Forma_Importacao`, `ID_Participante_Adquirente`, `ID_Estado_Terceiro`                                                                                    | **Coberta**                                                                  |
| Fabricante e exportador                                                   | `Codigo_Fabricante` (na adição) e `Codigo_Exportador`                                                                                                     | **Parcial:** são códigos soltos; não há cadastro de exportador estrangeiro   |
| Carga (CE, RUC, unidade da RFB, múltiplos conhecimentos, frete, seguro)   | `Via_Transporte` e `Valor_Afrmm`                                                                                                                          | **Parcial:** sem CE ou RUC, sem unidade da RFB, sem frete e seguro por Duimp |
| Documentos de instrução, processos, declarações de exportação estrangeira | —                                                                                                                                                         | **Sem desenho**                                                              |
| Produto (catálogo de produtos do Portal Único)                            | —                                                                                                                                                         | **Sem desenho** (não achei “catálogo” no dicionário)                         |
| Condição de venda (Incoterm)                                              | Só na decisão do documento 14 sobre trechos de transporte                                                                                                 | **Sem campo**                                                                |
| LPCO, certificado Mercosul, declarações vinculadas                        | —                                                                                                                                                         | **Sem desenho**                                                              |
| Dados cambiais (cobertura, ROF, instituição financiadora)                 | Os documentos 100 a 124 tratam título em moeda estrangeira, câmbio e remessa; **nada do ROF nem da cobertura da Duimp**                                   | **Sem desenho**; fronteira com o Contas a Pagar (documento 101)              |
| Tributos (regime e fundamento do Tratamento Tributário)                   | —                                                                                                                                                         | **Sem desenho**                                                              |
| **Local de consumo (UF, município)**                                      | —                                                                                                                                                         | **Sem campo**                                                                |
| Tributos calculados (12 tipos), memória de cálculo                        | `Mov_Apuracao_Tributo_Item` guarda o cálculo da operação (forma, base, alíquota, crédito); a nota de importação leva os valores na NF-e                   | **Parcial:** não há a Duimp como origem nem a memória por tributo            |
| Situação, canal, tratamento administrativo, equipes                       | —                                                                                                                                                         | **Sem desenho**                                                              |
| Acréscimos e deduções                                                     | `Valor_Desconto` na adição                                                                                                                                | **Parcial**                                                                  |
| Drawback                                                                  | `Numero_Drawback` na adição                                                                                                                               | **Parcial**                                                                  |

**Leitura:** o dicionário nasceu para a **nota fiscal** de importação (o que o leiaute da NF-e pede). A Duimp serve a mais coisas: **custo de importação**, **crédito de CBS e IBS** na entrada, **conferência com a Receita** e **câmbio**. Se o B1 for só nota fiscal, falta pouco; se for módulo completo (D-N267), falta quase tudo da tabela acima.

## 5. O PCCE (três manuais)

### 5.1. Contas bancárias autorizadas e débito automático

- O pagamento dos **tributos federais da Duimp** sai por **débito automático** em conta **autorizada antes na rede bancária** e cadastrada no Portal Único (menu Pagamento Centralizado, Contas Bancárias Autorizadas). O cadastro é por **CNPJ ou CPF do importador** e do **representante**.
- **Não há registro da Duimp sem pelo menos uma conta autorizada** (alerta do manual).
- As contas têm **ordem de prioridade**; se o banco recusar (sem saldo, sem autorização do titular, CPF do declarante não autorizado), o sistema tenta a **próxima conta**.
- O **histórico de movimentações** mostra débitos, **estornos** e **erros**, com o campo “Protocolo/Referência do débito” (que, no método novo, traz o número da Duimp) e os **dados adicionais**, com o **número do DARF** pago.
- Está previsto, para versões futuras, pagar também o **ICMS** e **encargos privados** pelo PCCE (o manual diz “nas próximas versões”).

### 5.2. ICMS na importação

- **Cinco tipos** de pedido, definidos por Estado: **exoneração integral**, **pagamento integral**, **exoneração/pagamento** (parte dos itens exonerada, parte paga), **pagamento parcial** (houve redução, como na base de cálculo ou diferimento, sem guia de exoneração) e **ação judicial**.
- O importador escolhe a **UF favorecida**, entre até **três opções** tiradas da declaração: UF de despacho, UF do importador, UF do adquirente. Informa se a importação é **própria**, **por conta e ordem** ou **por encomenda**. O manual avisa que a escolha é **responsabilidade do importador** e que todos os Estados veem as operações encerradas: a UF preterida pode abrir procedimento fiscal.
- O pedido leva **documentos digitais** (a GLME, guia de liberação de mercadoria estrangeira, e comprovantes) em um **dossiê**, com o importador definindo quais a Sefaz vê.
- **Situações do pedido** (nome literal do manual): aguardando envio de documentação, **A Distribuir Sefaz**, **Distribuída, Em Análise Sefaz** (o fiscal se **auto atribui**), **Aguardando Cumprimento de Exigência**, deferida, indeferida, cancelada (só pelo importador, antes do deferimento) e **Carga Entregue**. Todo o diálogo fica no **histórico das situações**.
- O **deferimento não homologa**: o importador continua sujeito a imposto, penalidade e acréscimos. **Erro depois do deferimento** exige **DI retificadora**; a retificadora cancela o pedido aberto.
- **Para a Duimp** há **dois tratamentos:** (1) **declaratório**: o representante declara o tipo e os valores, e o **comprovante** é apresentado ao recinto na retirada; (2) **pedido de pagamento ou exoneração** analisado pela Sefaz. A **declaração do ICMS da Duimp no PCCE é obrigatória**. Campos: UF favorecida, tipo, **valor declarado**, **valor das demais despesas aduaneiras** e a descrição (ou “não há demais despesas”), e **informação complementar de até 400 caracteres**.
- **Base legal citada:** IN RFB 680/2006, arts. 53 e 54, com a redação da **IN RFB 1.813/2018**.

### 5.3. Entrega da carga no recinto alfandegado

| Situação                                                           | Efeito na entrega                                                                              |
|--------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| Pedido do PCCE **deferido** (ou declaração de ICMS da Duimp feita) | **Entrega autorizada**, sem comprovante de ICMS                                                |
| ICMS declarado **fora** do PCCE                                    | Entrega **condicionada a comprovante** de exoneração, de arrecadação ou a **mandado judicial** |
| Pedido do PCCE **não concluído**                                   | Entrega **não autorizada**                                                                     |
| **ICMS não declarado** nem solicitado                              | Entrega **não permitida**                                                                      |

Sistemas citados: **MANTRA** (aéreo) e **Siscomex Carga** (marítimo e rodoviário). Nos modais marítimo e rodoviário o AFRMM e a TUM precisam estar regularizados no Mercante. O recinto consulta a “situação da entrega da carga” na DI pelo perfil IMP-DEP (Portaria Coana nº 14/2019).

## 6. O que isso muda no que já está desenhado

| Ponto                                    | Efeito                                                                                                                                                                                                                                                                           |
|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **D-N388** (o ERP só registra a Duimp)   | Continua valendo. Falta decidir **como a Duimp entra** (Q141-2)                                                                                                                                                                                                                  |
| **LC 225, art. 38** (diferimento do OEA) | O leiaute da Duimp **não tem** campo de diferimento. O ERP teria de guardar o regime do OEA por conta própria (documento 140, seção 6)                                                                                                                                           |
| **CBS e IBS na entrada**                 | O crédito de CBS e IBS da importação nasce do **tributo calculado da Duimp** (tipos CBS, IBS estadual e IBS municipal) e do **local de consumo**. Hoje a entrada não tem essa origem                                                                                             |
| **Título de tributo e Tesouraria**       | O **débito automático** liquida II, IPI, PIS, Cofins e outros federais **no registro da Duimp**: o ERP tem de baixar o título com a referência e o DARF. O desenho do documento 101 (título em moeda estrangeira) cobre o **fornecedor**; o tributo da importação é outro título |
| **Imposto de importação em R\$**         | A Duimp calcula em reais com até **7 casas** nos valores; o dicionário usa 2 em dinheiro. Ver Q141-7                                                                                                                                                                             |

## 7. Proposta de escopo do B1 (**proposta minha, sem campos**)

**Duas camadas (recomendação):**

1. **Original:** o arquivo **JSON** da Duimp (e as versões) fica no **GED** (`Cad_Documento`), ligado ao registro. É a prova e permite reler campos que o ERP não extraiu. 2. **Extraído:** só o que serve a nota, custo, crédito de CBS e IBS, ICMS e contabilidade.

**Entidades candidatas do B1 (importação), por ordem de necessidade:**

| \#  | Entidade (nome provisório)          | Para quê                                                              | Origem          |
|-----|-------------------------------------|-----------------------------------------------------------------------|-----------------|
| 1   | Duimp (cabeçalho)                   | Número, versão, importador, situação, canal, datas, unidade da RFB    | Blocos 1, 3 e 5 |
| 2   | Item da Duimp                       | Produto, valores, exportador, condição de venda, **local de consumo** | Blocos 2 e 4    |
| 3   | Tributo calculado do item           | Os 12 tipos com valores e **memória de cálculo**, `cClassTrib` e CST  | Blocos 3 e 4    |
| 4   | Carga da Duimp                      | CE ou RUC, múltiplos conhecimentos, frete e seguro                    | Bloco 1         |
| 5   | Câmbio da Duimp                     | Cobertura, ROF, instituição financiadora                              | Bloco 2         |
| 6   | Tratamento administrativo e LPCO    | Impedimentos e licenças                                               | Blocos 2 e 5    |
| 7   | ICMS na importação (PCCE)           | UF favorecida, tipo, valores, situação                                | PCCE            |
| 8   | Conta autorizada do PCCE e débito   | Ordem das contas, débito, estorno, DARF                               | PCCE            |
| 9   | Exportador e fabricante estrangeiro | Cadastro que hoje é código solto                                      | Bloco 2         |

**Fora do B1 por enquanto:** exportação (DU-E), drawback e suspensão, que a D-N267 também prevê e que não vieram nas fontes.

## 8. Perguntas (Q141)

| \#         | Pergunta                                                                                                                                                                                                                                                              | Recomendação                                                                  |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| **Q141-1** | O B1 guarda a Duimp em **duas camadas** (JSON no GED e extração do necessário) ou **espelha os 374 campos**?                                                                                                                                                          | Duas camadas, com as entidades 1, 2, 3, 7 e 8 primeiro                        |
| **Q141-2** | **Como a Duimp entra no ERP** (D-N388: só registra)? **Importando o arquivo JSON** que o despachante ou o Portal Único devolve, ou **digitação** dos dados?                                                                                                           | Importar o JSON, com digitação como alternativa                               |
| **Q141-3** | No **ICMS da importação (PCCE)**, o ERP guarda só o **resultado** (tipo, UF favorecida, valor e situação atual) ou todo o **diálogo** com a Sefaz (exigências, documentos)?                                                                                           | Só o resultado e a situação atual, digitados; os documentos ficam no GED      |
| **Q141-4** | O **débito automático** dos tributos federais entra como **baixa do título de tributo** na Tesouraria (conta, referência, DARF, estorno), sem entidade nova?                                                                                                          | Sim, na baixa existente; entidade nova só se faltar campo                     |
| **Q141-5** | O ERP deve **avisar** quando a empresa tem Duimp sem conta autorizada no PCCE ou sem declaração de ICMS (a entrega não sai)?                                                                                                                                          | Aviso simples, sem bloqueio                                                   |
| **Q141-6** | Você autoriza que eu **leia as páginas da Duimp, a API do Portal Único e as seções do CCT e do Siscomex pelo navegador do aplicativo** (peço acesso a cada site) e que eu **baixe o PDF de perguntas e respostas** da Duimp (preciso da sua autorização para baixar)? | Sim, para fechar o B1 com a fonte oficial                                     |
| **Q141-7** | Valores em R\$ da Duimp com **7 casas** (calculado e memória, formato 16,7): o ERP guarda **com as casas da Duimp** e arredonda só na nota, ou guarda em 2 casas?                                                                                                     | Guardar as casas da Duimp, como já se faz na cotação (8 casas, documento 119) |
| **Q141-8** | Os manuais do PCCE são de 2018 a 2020. Você tem **versão mais nova** ou o manual do ICMS **depois da reforma**?                                                                                                                                                       | Enviar, se houver; senão sigo estes e marco como “versão 2020”                |

## 9. Limites desta leitura

- **Só texto.** Das imagens e das telas dos manuais do PCCE não li nada; as frases entre aspas e os nomes de situação saem do texto de apoio.
- **Manuais de 2018 a 2020.** Não sei se o ICMS na importação, os tipos de pedido e as situações continuam iguais em 2026.
- **Páginas só com índice.** CCT aéreo, CCT rodoviário e Siscomex Importação: não li o conteúdo das seções; **não afirmo** o que o CCT exige do importador.
- **Páginas e API da Duimp não lidas.** Os dados da seção 3 vêm só do Anexo I.
- **Obrigatoriedade:** a contagem de 144 obrigatórios é a coluna “obrigatório” do Anexo; condições como “obrigatório se” estão nas descrições e **não** apliquei.
- **A leitura “bloco de envio e bloco de resposta”** é minha, pelo conteúdo.
- Nada foi enviado à Receita, à Sefaz nem a ninguém.

# Origem: documento 142

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Conversão do Word (o documento só existia em Word; o «# Sumário» vazio do início foi retirado; 2 parágrafos longos que o Word marcou como título (itens numerados) viraram itens numerados; as tabelas ficam com o espaçamento do conversor). A origem não traz linha de autoria com data.*

## 142. B1 (importação pela Duimp): desenho dos campos espelhando o leiaute, e o PCCE

*Documento 142, versão 1, de 28/10/2026. Continuação do documento 141, depois das suas respostas Q141-1 a Q141-8. **Nada foi aplicado ao dicionário** (continua na revisão 25: 932 entidades e 10.130 campos). Todos os nomes de entidade e de campo são **proposta minha** para você aprovar; o que veio do leiaute da Duimp aparece com o caminho de origem.*

## 1. Resumo

Você respondeu que o B1 deve **espelhar** o leiaute da Duimp. Fiz isso por completo: o leiaute da Nota 77 (Anexo I) tem **374 caminhos**; **112** são só estrutura (objetos e listas, que não viram campo) e **262** são valores. **260 viram campo** (alguns campos recebem dado de mais de um bloco, por isso os 260 valores alimentam menos campos) e **2 ficam de fora** de propósito (`itens[].indice` e `itens[].link`, que são o endereço técnico de cada item no Portal e não carregam dado). Nenhum valor do leiaute ficou sem destino.

O desenho tem **39 entidades e 369 campos**, em cinco grupos (seção 4). Dos 369 campos, **213 vêm do leiaute** (os 260 valores, sem repetir o que aparece em dois blocos), **39 são chaves internas** e **117 são propostas minhas fora do leiaute** (ligações com o resto do ERP, controle da importação, PCCE e a vigência dos cadastros); todos os que não vêm do leiaute estão marcados como tais.

As cinco decisões que o desenho carrega, na leitura que adotei das suas respostas:

1. **Espelho completo, com importação do JSON** (Q141-1 e Q141-2): o ERP guarda cada valor do leiaute em campo próprio, e a Duimp entra **só pela importação do JSON**. Não desenhei tela de digitação da Duimp. O arquivo original também vai para o GED como prova (leitura minha; Q142-1 confirma). 2. **Valores em reais com 7 casas, sem arredondar** (Q141-7): onde o leiaute diz 16,7, o campo é decimal (16,7) e o ERP não arredonda na importação. O arredondamento só acontece quando o valor sai do módulo para título, lançamento ou DARF, e a regra de como arredondar é a Q142-7. 3. **Diálogo completo com a Sefaz no ICMS** (Q141-3): `Mov_Pcce_Icms_Solicitacao` guarda o pedido e `Mov_Pcce_Icms_Historico` guarda cada evento (envio, atribuição ao fiscal, exigência, cumprimento, decisão), com quem agiu e o comentário; os documentos do dossiê ficam em `Mov_Pcce_Icms_Documento`. 4. **Débito automático é baixa de título de tributo** (Q141-4): a Duimp registrada gera um título por tributo (parâmetro por tipo, com vigência) e o débito do PCCE baixa esse título, com protocolo e DARF. Não criei entidade de pagamento à parte: `Mov_Pcce_Debito` só guarda o movimento do banco e aponta para a baixa. 5. **Avisos, sem bloqueio** (Q141-5): o ERP avisa quando a importadora não tem conta autorizada vigente no PCCE e quando a Duimp não tem declaração de ICMS no PCCE. São avisos calculados na hora, não gravados.

Leitura da Q141-8: os três manuais do PCCE que você enviou (2018 a 2020) **são os mais recentes**; não existe versão nova a procurar. Fecho a pendência de busca de manual mais novo.

O que **não** consegui: ler a fundo a documentação da API do Portal Único (o menu do site não respondeu aos cliques; li só o índice) e abrir o PDF de perguntas e respostas do Catálogo de Produtos, que você não autorizou baixar e para o qual peço licença na Q142-12. Os valores dos **domínios** (os “Domínio:” do leiaute) **não vieram** no PDF da Nota 77, então não inventei nenhum: os campos de código guardam o texto que o Portal envia e são conferidos contra uma tabela de códigos carregada do próprio Portal (`Cad_Comex_Codigo`, seção 8).

**Sobre a NT 007 (locação), que você enviou agora:** a NT 007 SE/CGNFS-e já estava lida (documento 34, seção 5.1). Confirma o que o dicionário já tem: a nota do aluguel é a **NFS-e Nacional**, emitida só pela Sefin Nacional, e os códigos de serviço novos (99.03.01 a 99.03.05, 99.04.01 e 99.02.01) já são carga do `Cad_Servico_Tributacao_Nacional`. Nada muda no desenho. O leiaute específico da locação segue sendo o da NT 009 (documento 41); os Anexos VI v1.03.00 e VII v1.01.00 que a NT 007 cita **continuam sem chegar** (o VII traz a tabela `cIndOp`, hoje com 27 códigos no dicionário).

## 2. Suas respostas da Q141 e a leitura adotada

| \#     | Sua resposta            | Leitura que adotei                                                                                                                                                                                                 | Onde                  |
|--------|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| Q141-1 | Espelhar                | Todo valor do leiaute da Duimp tem campo próprio (260 de 262; os 2 restantes são links técnicos). Não há “extração só do necessário”. O JSON também fica no GED como prova (isso é minha leitura, não palavra sua) | Seções 5, 6 e 7       |
| Q141-2 | Importar o JSON         | A Duimp entra por importação de arquivo; sem tela de digitação. Qual dos cinco JSON do Portal chega, e se há correção manual, está na Q142-1 e na Q142-2                                                           | Seção 5, regra R2     |
| Q141-3 | Diálogo completo        | O ERP guarda o pedido de ICMS, cada evento do diálogo com a Sefaz (inclusive exigência e resposta), o ator, o comentário e os documentos do dossiê, com a visibilidade para a Sefaz                                | `Mov_Pcce_Icms_*`     |
| Q141-4 | Sim                     | Débito automático = baixa de título de tributo. Sem entidade de pagamento nova                                                                                                                                     | R4, `Mov_Pcce_Debito` |
| Q141-5 | Sim                     | Dois avisos, não bloqueiam: sem conta autorizada vigente; Duimp sem declaração de ICMS no PCCE                                                                                                                     | R5                    |
| Q141-6 | Sim                     | Li a página da Reforma Tributária do Consumo na Duimp, o índice da API e as outras páginas da Duimp; a API em profundidade e o PDF do Catálogo de Produtos ficaram de fora (seção 3)                               | Seção 3               |
| Q141-7 | 7 casas, sem arredondar | Campos monetários em reais da Duimp com decimal (16,7), sem arredondar na importação                                                                                                                               | R1                    |
| Q141-8 | “Estes são os últimos”  | Os manuais do PCCE de 2018 a 2020 são os mais recentes; fecha a busca de versão nova                                                                                                                               | Seção 11              |

## 3. O que li a mais (Q141-6) e o que mudou no desenho

**Página “Reforma Tributária do Consumo” da Duimp** (Receita Federal, publicada em 19/08/2026 e atualizada em 06/10/2026; as mudanças entram em produção em 27/09/2026). Efeitos no desenho:

| Ponto da página                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Efeito                                                                                                                                                                                                                                                 |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| UF e município do **local da operação de consumo**, por item (aba Item \> Mercadoria)                                                                                                                                                                                                                                                                                                                                                                                              | Já é campo obrigatório do leiaute (`localConsumo`): `Mov_Duimp_Item.ID_Estado_Consumo` e `ID_Municipio_Consumo`                                                                                                                                        |
| Em Item \> Tributos, o botão “Preencher Tributação” pede o **valor total dos impostos, taxas, contribuições e direitos** que compõem a base da CBS e do IBS e que o Portal não obtém sozinho: TSA (Suframa), TFVS (vigilância sanitária), TFFA (fiscalização agropecuária) e outros. A página cita o art. 80 do Decreto 12.955 e o art. 80 da Resolução CGIBS nº 6/2026. Se houver valor diferente de zero, a **memória de cálculo** vai ao dossiê como documento do tipo MEMOCALC | **Fora dos 374 caminhos.** Proposta minha: `Mov_Duimp_Item_Acrescimo_Base_Cbs_Ibs` (quatro tipos, valor e o documento MEMOCALC). A página diz que o valor se replica em três campos, que não identifica; só a primeira JSON real mostra onde ele chega |
| O importador **não preenche mais o cClassTrib**: o sistema o define a partir do **fundamento legal**. Tabela de 26 pares fundamento → cClassTrib, versão de 19/08/2026                                                                                                                                                                                                                                                                                                             | `Cad_Duimp_Fundamento_Cclasstrib` (seção 8), usada só para **conferir** o que a JSON traz em `fundamentosAplicados[].cclassTrib`; o ERP não calcula o cClassTrib                                                                                       |
| “No ano de 2026 não deverão ser recolhidos esses valores” (CBS, IBS estadual e IBS municipal, que aparecem no resumo com o valor a recolher)                                                                                                                                                                                                                                                                                                                                       | `Cad_Duimp_Tributo_Parametro`: `Gera_Titulo = não` para esses três tipos em 2026, com vigência, a confirmar para 2027                                                                                                                                  |

**API do Portal Único.** Li a página inicial: o índice mostra seções de Declaração Única de Importação (Importador, Depositários, Receita Federal, Anuentes, Secex, Sefaz), Pagamento Centralizado e a Release Paraná - RTC. **Não li as páginas dessas seções**: o menu lateral do site não respondeu aos cliques no navegador do aplicativo. É uma lacuna real: o leiaute que espelhei é o da **Nota 77** (Anexo I), não o esquema da API.

**Catálogo de Produtos.** O item da Duimp aponta para um produto do catálogo (`produto.codigo`, `versao` e `niResponsavel`). O PDF “P&R - Catálogo de Produtos” que encontrei **não foi baixado**; a Q142-12 pede a sua licença. Até lá o ERP guarda só os três campos de referência e a ligação opcional com `Cad_Produto`.

## 4. Visão geral: 39 entidades em cinco grupos

| Grupo                            | Entidade                                      | Para que serve                                                                                                                                                                                                                                                 | Campos |
|----------------------------------|-----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| A. Cabeçalho                     | `Mov_Duimp`                                   | Uma linha por número de Duimp. É a identidade: o que não muda entre as versões.                                                                                                                                                                                | 6      |
| A. Cabeçalho                     | `Mov_Duimp_Versao`                            | Uma linha por versão da Duimp (0000 elaboração, 0001 registro, 0002 em diante retificações). Guarda o conteúdo declarado e a carga.                                                                                                                            | 31     |
| A. Cabeçalho                     | `Mov_Duimp_Situacao`                          | Retrato da situação da Duimp em cada consulta ao Portal: situação, controle de carga, canal, tratamento administrativo. Acumula histórico; o vigente é o último (derivado).                                                                                    | 10     |
| A. Cabeçalho                     | `Mov_Duimp_Conferencia`                       | Conferência por órgão (Receita e anuentes) dentro de um retrato de situação.                                                                                                                                                                                   | 9      |
| A. Cabeçalho                     | `Mov_Duimp_Equipe_Trabalho`                   | Equipes de trabalho dos órgãos na Duimp, num retrato de situação.                                                                                                                                                                                              | 5      |
| A. Cabeçalho                     | `Mov_Duimp_Resultado_Analise_Risco`           | Resultado da análise de risco por órgão (Receita e anuentes), num retrato de situação.                                                                                                                                                                         | 5      |
| A. Cabeçalho                     | `Mov_Duimp_Tratamento_Administrativo_Item`    | Itens da Duimp que têm tratamento administrativo (impedimento, exigência de LPCO ou alerta), num retrato de situação.                                                                                                                                          | 8      |
| A. Cabeçalho                     | `Mov_Duimp_Carga_Referenciada`                | Cargas (conhecimentos) referenciadas quando a Duimp usa múltiplos conhecimentos, com o frete e o AFRMM de cada uma.                                                                                                                                            | 10     |
| A. Cabeçalho                     | `Mov_Duimp_Documento_Instrucao`               | Documentos de instrução do despacho (fatura, conhecimento, lista de embalagem e outros), como o Portal os classifica no sistema de Anexação.                                                                                                                   | 4      |
| A. Cabeçalho                     | `Mov_Duimp_Documento_Palavra_Chave`           | Palavras-chave informadas para cada documento de instrução (número da fatura, data e outras).                                                                                                                                                                  | 4      |
| A. Cabeçalho                     | `Mov_Duimp_Processo`                          | Processos administrativos ou judiciais vinculados à Duimp.                                                                                                                                                                                                     | 4      |
| A. Cabeçalho                     | `Mov_Duimp_Declaracao_Exportacao_Estrangeira` | Declarações de exportação estrangeiras (Mercosul) e a faixa de itens que cobrem.                                                                                                                                                                               | 5      |
| A. Cabeçalho                     | `Mov_Duimp_Dossie`                            | Dossiês de anexação vinculados à Duimp (o ERP guarda o número; os arquivos ficam no Portal).                                                                                                                                                                   | 3      |
| A. Cabeçalho                     | `Mov_Duimp_Tributo_Total`                     | Valores dos tributos da Duimp inteira, por tipo (12 tipos). É daqui que nasce o título de tributo.                                                                                                                                                             | 12     |
| A. Cabeçalho                     | `Mov_Duimp_Processo_Tributo`                  | Valores por tributo decorrentes do uso de processo na Duimp inteira (consulta).                                                                                                                                                                                | 10     |
| B. Itens                         | `Mov_Duimp_Item`                              | Um item da Duimp (sem adições): produto, partes, mercadoria, condição de venda e local de consumo.                                                                                                                                                             | 30     |
| B. Itens                         | `Mov_Duimp_Item_Valor`                        | Valores calculados do item, em reais (1 linha por item).                                                                                                                                                                                                       | 10     |
| B. Itens                         | `Mov_Duimp_Item_Acrescimo_Deducao`            | Acréscimos e deduções do valor aduaneiro do item, na moeda negociada e em reais.                                                                                                                                                                               | 7      |
| B. Itens                         | `Mov_Duimp_Item_Lpco`                         | LPCO (licenças, permissões, certificados) usados no item.                                                                                                                                                                                                      | 4      |
| B. Itens                         | `Mov_Duimp_Item_Certificado_Mercosul`         | Certificados de origem Mercosul do item.                                                                                                                                                                                                                       | 5      |
| B. Itens                         | `Mov_Duimp_Item_Declaracao_Vinculada`         | Declarações vinculadas ao item (DI ou outra Duimp) e, para DI, os atributos específicos que o leiaute pede.                                                                                                                                                    | 17     |
| B. Itens                         | `Mov_Duimp_Item_Cambio`                       | Dados cambiais do item (cobertura, ROF, financiamento). Fronteira com o Contas a Pagar: o título do fornecedor segue o documento 101; aqui fica só o que a Duimp declara.                                                                                      | 7      |
| B. Itens                         | `Mov_Duimp_Item_Atributo`                     | Atributos que o importador preenche (do item, do fundamento legal e do tributo), no cadastro de atributos do Portal.                                                                                                                                           | 6      |
| B. Itens                         | `Mov_Duimp_Item_Tributo`                      | Tributo do item, por tipo: regime e fundamento escolhidos e valores calculados em reais.                                                                                                                                                                       | 12     |
| B. Itens                         | `Mov_Duimp_Item_Tributo_Memoria`              | Memória de cálculo do tributo do item (1 linha por tributo do item): base, alíquotas, reduções, monofásico e biocombustíveis.                                                                                                                                  | 20     |
| B. Itens                         | `Mov_Duimp_Item_Tributo_Fundamento`           | Fundamentos legais aplicados no cálculo do tributo do item, com a classificação tributária (cClassTrib) e o CST.                                                                                                                                               | 7      |
| B. Itens                         | `Mov_Duimp_Item_Utilizacao_Processo`          | Uso de processo no item: LPCO, drawback e valores (1 linha por item).                                                                                                                                                                                          | 9      |
| B. Itens                         | `Mov_Duimp_Item_Utilizacao_Tributo`           | Valores informados por tributo no uso de processo do item.                                                                                                                                                                                                     | 19     |
| B. Itens                         | `Mov_Duimp_Item_Acrescimo_Base_Cbs_Ibs`       | Impostos, taxas e direitos que compõem a base da CBS e do IBS e que o Portal não obtém sozinho (TSA, TFVS, TFFA e outros), preenchidos pelo importador em “Preencher Tributação”. Fora do leiaute de 374 caminhos: veio da página da Receita (proposta minha). | 5      |
| C. Cadastros e parâmetros        | `Cad_Operador_Estrangeiro`                    | Exportador ou fabricante no exterior, como o Portal os cadastra (código, versão e identificação). Não confundir com `Cad_Participante_Estrangeiro` (trabalhador estrangeiro, Folha).                                                                           | 8      |
| C. Cadastros e parâmetros        | `Cad_Comex_Codigo`                            | Uma só tabela, com vigência, para todos os códigos que o Portal Único publica (Tabelas Comex e Tratamento Tributário). Evita inventar domínios: os valores vêm do Portal.                                                                                      | 8      |
| C. Cadastros e parâmetros        | `Cad_Duimp_Fundamento_Cclasstrib`             | Relação entre o fundamento legal do item da Duimp e o cClassTrib que o sistema usa (tabela da Receita Federal de 19/08/2026, 26 pares). Carga provisória.                                                                                                      | 7      |
| C. Cadastros e parâmetros        | `Cad_Duimp_Tributo_Parametro`                 | Parâmetro, com vigência, de cada um dos 12 tipos de tributo da Duimp: gera título ou não, e por qual forma é recolhido.                                                                                                                                        | 8      |
| D. Importação do JSON            | `Mov_Duimp_Importacao`                        | Cada importação de arquivo JSON da Duimp: quem importou, quando, o arquivo, o resultado.                                                                                                                                                                       | 8      |
| E. PCCE (Pagamento Centralizado) | `Cad_Pcce_Conta_Autorizada`                   | Contas bancárias autorizadas para o débito automático dos tributos federais da Duimp, com a ordem de prioridade.                                                                                                                                               | 7      |
| E. PCCE (Pagamento Centralizado) | `Mov_Pcce_Debito`                             | Histórico de movimentações do débito automático: débito, estorno e erro.                                                                                                                                                                                       | 10     |
| E. PCCE (Pagamento Centralizado) | `Mov_Pcce_Icms_Solicitacao`                   | Pedido de pagamento ou exoneração de ICMS na importação, com a situação atual. Todo o diálogo fica em `Mov_Pcce_Icms_Historico` (Q141-3).                                                                                                                      | 14     |
| E. PCCE (Pagamento Centralizado) | `Mov_Pcce_Icms_Historico`                     | Todo o diálogo com a Sefaz: envio, atribuição ao fiscal, exigências, cumprimento, deferimento, indeferimento, cancelamento.                                                                                                                                    | 8      |
| E. PCCE (Pagamento Centralizado) | `Mov_Pcce_Icms_Documento`                     | Documentos do dossiê do pedido (GLME, comprovantes) e quais a Sefaz pode ver.                                                                                                                                                                                  | 7      |

**Como as entidades se ligam.** `Mov_Duimp` (um número de Duimp) tem várias `Mov_Duimp_Versao` (0000 elaboração, 0001 registro, 0002 em diante retificações). A versão tem a carga, os documentos, os tributos totais e os itens. O item tem valores, acréscimos e deduções, LPCO, certificado Mercosul, declarações vinculadas, câmbio, atributos, tributos (com memória de cálculo e fundamentos) e uso de processo. A situação (situação, canal, conferências, equipes, risco, tratamento administrativo) fica em **retratos** (`Mov_Duimp_Situacao`), um por consulta que mudou algo, porque muda sem que a versão mude.

## 5. Regras do desenho

**R1. Sete casas, sem arredondar (Q141-7).** Todo valor em reais do leiaute com tamanho 16,7 é decimal (16,7), e os de 13,7 (valor unitário) são decimal (13,7). Os que o leiaute traz com 2 casas (frete e seguro na moeda negociada, taxa de utilização, AFRMM e TUM rateados) ficam com 2, como o Portal envia. O ERP **não arredonda na importação** e as somas feitas dentro do módulo usam o valor cheio. Isso cria um tipo lógico novo no dicionário, “valor monetário da Duimp” (decimal 16,7), na mesma linha do que o documento 119 fez para a taxa de câmbio (8 casas). O arredondamento a centavos acontece só quando o valor sai para o título, o lançamento contábil ou o DARF; como arredondar é a Q142-7. Li “Tamanho: 16,7” como 16 dígitos no total e 7 casas (como na NF-e); se o Portal contar 16 antes da vírgula, os campos precisam de folga, e a primeira JSON real confirma.

**R2. Importação do JSON (Q141-2).** O usuário carrega o arquivo; o ERP grava uma linha em `Mov_Duimp_Importacao` (hash SHA-256, usuário, hora, o arquivo no GED) e então (a) valida os campos obrigatórios do leiaute (144 dos 374 caminhos são obrigatórios), (b) confere cada código contra `Cad_Comex_Codigo` **com aviso, não bloqueio** (se divergir, vale o Portal), (c) confere totais (quantidade de itens informada contra os itens, frete consolidado contra a soma das cargas referenciadas, tributos totais contra a soma dos itens), (d) cria ou atualiza `Mov_Duimp` pelo número, (e) cria a `Mov_Duimp_Versao` pelo número da versão e (f) grava os filhos. O mesmo arquivo (mesmo hash) não duplica. Uma retificação chega como versão nova e a anterior fica. **O ERP não envia nada ao Portal** (D-N388).

**R3. Versões.** A versão 0000 é elaboração, não registrada; a 0001 é o registro; as seguintes são retificações (só o importador retifica; só a fiscalização cancela). O ERP guarda todas as versões que importar, mas **só a versão registrada de maior número alimenta nota, custo e crédito**. Cada versão guarda os itens por inteiro, porque o JSON de cada versão é completo. Proposta minha.

**R4. Tributos, título e débito automático (Q141-4).** Quando a Duimp é registrada, para cada linha de `Mov_Duimp_Tributo_Total` com valor a recolher maior que zero e `Cad_Duimp_Tributo_Parametro.Gera_Titulo = sim`, o ERP cria um **título a pagar** (`Mov_Titulo`, com o novo valor de `Origem_Tipo` = duimp_tributo) e guarda a ligação em `ID_Titulo`. O débito automático do PCCE (`Mov_Pcce_Debito`, tipo débito) **baixa** o título com o protocolo e o DARF; o estorno reabre o título pelo mecanismo de estorno de baixa que já existe; o erro (banco recusou) não baixa nada, e o ERP tenta a conta seguinte conforme a ordem de prioridade. O desenho do título em moeda estrangeira (documentos 101 a 124) cobre o fornecedor; o tributo da importação é título em reais, outro.

**R5. Avisos (Q141-5).** Aviso 1: na Duimp, a importadora não tem conta vigente em `Cad_Pcce_Conta_Autorizada` (o manual diz que não há registro da Duimp sem pelo menos uma conta autorizada). Aviso 2: a Duimp não tem `Mov_Pcce_Icms_Solicitacao` (a declaração do ICMS da Duimp no PCCE é obrigatória pelo manual). Os dois são calculados na hora e **não bloqueiam**.

**R6. Local de consumo e CBS/IBS.** Cada item tem UF e município de consumo (obrigatórios no leiaute). Os tributos CBS, IBS estadual e IBS municipal vêm como três linhas de `Mov_Duimp_Item_Tributo`, cada uma com memória de cálculo e fundamentos. O crédito de CBS e IBS na entrada nasce dessas linhas, mas **a ligação com o crédito** (por exemplo com `Mov_Apuracao_Tributo_Item`) **não está desenhada aqui** e fica para a etapa de entrada da importação. Em 2026 os valores aparecem e não são recolhidos (seção 3).

**R7. Códigos e domínios.** Os campos de código do leiaute guardam o texto exato que o Portal envia. Como a Nota 77 não traz os valores dos domínios, a conferência usa `Cad_Comex_Codigo`, carregada de tabelas do Portal (Q142-3). Nenhuma lista de valores foi inventada: onde a coluna “Tipo” diz “domínio do Portal”, o valor é livre até a carga chegar.

**R8. LC 225, art. 38 (OEA, pagamento diferido).** O leiaute da Duimp não tem campo de diferimento nem de OEA. O regime do OEA seria guardado pelo ERP por conta própria (documento 140, seção 6). **Não desenhei isso aqui.**

## 6. Entidades e campos

A coluna “Origem” mostra o bloco do leiaute (1 Dados gerais, 2 Itens, 3 Valores calculados, 4 Valores do item, 5 Consulta) e o caminho. Quando um mesmo campo é alimentado por mais de um bloco, os blocos aparecem juntos (por exemplo “1+5”). “—” é campo que **não** vem do leiaute (chave interna ou proposta minha).

### Grupo A. Cabeçalho

#### 6.1. `Mov_Duimp`

Uma linha por número de Duimp. É a identidade: o que não muda entre as versões.

*Chave única: Numero_Duimp.*

| Campo                          | Tipo                                      | Descrição                                                                                                | Origem                                         |
|--------------------------------|-------------------------------------------|----------------------------------------------------------------------------------------------------------|------------------------------------------------|
| **ID_Duimp**                   | *chave*                                   | Identificador interno.                                                                                   | —                                              |
| **ID_Empresa**                 | *referência (Cad_Empresa, opcional)*      | A empresa do ERP que é a importadora. Vazio quando o importador é pessoa física sem cadastro de empresa. | —                                              |
| **ID_Participante_Importador** | *referência (Cad_Participante, opcional)* | Importador pessoa física ou terceiro. Exatamente um entre ID_Empresa e este campo.                       | —                                              |
| **Tipo_Importador**            | *enumeração {cnpj, cpf}*                  | Se o importador é CPF ou CNPJ.                                                                           | 1+5: `identificacao.importador.tipoImportador` |
| **Ni_Importador**              | *texto (14)*                              | CNPJ (14, alfanumérico) ou CPF (11) do importador.                                                       | 1+5: `identificacao.importador.ni`             |
| **Numero_Duimp**               | *texto (15)*                              | Formato AABRSSSSSSSSSSD (ano, BR, 10 dígitos sequenciais, dígito verificador). Único.                    | 3+4+5: `identificacao.numero`                  |

#### 6.2. `Mov_Duimp_Versao`

Uma linha por versão da Duimp (0000 elaboração, 0001 registro, 0002 em diante retificações). Guarda o conteúdo declarado e a carga.

*Chave única: ID_Duimp + Numero_Versao. Itens e filhos apontam para a versão. A versão vigente é a de maior número registrada (não guardar: derivar).*

| Campo                                     | Tipo                                          | Descrição                                                                                                  | Origem                                                                                          |
|-------------------------------------------|-----------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| **ID_Duimp_Versao**                       | *chave*                                       | Identificador interno.                                                                                     | —                                                                                               |
| **ID_Duimp**                              | *referência (Mov_Duimp)*                      | A Duimp.                                                                                                   | —                                                                                               |
| **Numero_Versao**                         | *inteiro (0 a 9999)*                          | Versão da Duimp. O Portal mostra com 4 dígitos; o ERP guarda o número inteiro.                             | 3+4+5: `identificacao.versao`                                                                   |
| **Data_Hora_Registro**                    | *data e hora*                                 | Quando a versão foi registrada. Vazio na versão 0000 (elaboração).                                         | 5: `identificacao.dataRegistro`                                                                 |
| **Cpf_Responsavel_Registro**              | *texto (11)*                                  | CPF do responsável pela versão. Dado pessoal (LGPD): só para auditoria.                                    | 5: `identificacao.responsavelRegistroNumero`                                                    |
| **Informacao_Complementar**               | *texto (7800)*                                | Descrição complementar da Duimp.                                                                           | 1+5: `identificacao.informacaoComplementar`                                                     |
| **Tipo_Identificacao_Carga**              | *enumeração {ce, ruc}*                        | Se a carga é identificada por Conhecimento Eletrônico (CE) ou por RUC.                                     | 1+5: `carga.tipoIdentificacaoCarga`                                                             |
| **Identificacao_Carga**                   | *texto (32)*                                  | CE (15 dígitos) ou RUC (1 a 32 caracteres). Nulo na Duimp de situação especial de despacho.                | 1+5: `carga.identificacao`                                                                      |
| **Codigo_Unidade_Rfb_Declarada**          | *código (7)*                                  | Unidade da RFB em que as mercadorias serão conferidas.                                                     | 1+5: `carga.unidadeDeclarada.codigo`                                                            |
| **Codigo_Motivo_Situacao_Especial**       | *código (5)*                                  | Motivo da situação especial de despacho, quando houver.                                                    | 1: `carga.motivoSituacaoEspecial`; 5: `carga.motivoSituacaoEspecial.codigo`                     |
| **ID_Moeda_Seguro**                       | *referência (Cad_Moeda, opcional)*            | Moeda negociada do seguro.                                                                                 | 1+5: `carga.seguro.codigoMoedaNegociada`                                                        |
| **Valor_Seguro_Moeda_Negociada**          | *decimal (13,2)*                              | Seguro na moeda negociada.                                                                                 | 1+5: `carga.seguro.valorMoedaNegociada`                                                         |
| **ID_Moeda_Frete**                        | *referência (Cad_Moeda, opcional)*            | Moeda negociada do frete.                                                                                  | 1+5: `carga.frete.codigoMoedaNegociada`                                                         |
| **Valor_Frete_Moeda_Negociada**           | *decimal (13,2)*                              | Frete na moeda negociada.                                                                                  | 1+5: `carga.frete.valorMoedaNegociada`                                                          |
| **ID_Pais_Procedencia**                   | *referência (Cad_Pais, opcional)*             | País de procedência (ISO 3166-1 alfa-2).                                                                   | 1+5: `carga.paisProcedencia.codigo`                                                             |
| **Indicador_Multiplos_Conhecimentos**     | *código (3)*                                  | Uso de múltiplos conhecimentos de carga: SIM, NAO ou NA.                                                   | 1+5: `carga.multiplosConhecimentosCarga.indicadorUsoMultiplosConhecimentosCarga`                |
| **Indicador_Entrega_Fracionada**          | *código (3)*                                  | Carga fracionada: SIM, NAO ou NA. Sem informação vale NAO.                                                 | 1+5: `carga.indicadores.entregaFracionada`                                                      |
| **Indicador_Descarga_Direta**             | *código (3)*                                  | Descarga direta: SIM, NAO ou NA. Sem informação vale NAO.                                                  | 1+5: `carga.indicadores.descargaDireta`                                                         |
| **Codigo_Recinto_Entrega**                | *código (7)*                                  | Recinto onde será feita a entrega da carga.                                                                | 1: `carga.recintoEntregaMotivo`; 5: `carga.recintoEntrega`                                      |
| **Tipo_Recinto_Entrega**                  | *código (40)*                                 | Origem do recinto: ORIGEM_IN_ENTREGA_FUNDAMENTO ou ORIGEM_IN_ENTREGA_MOTIVO.                               | 5: `carga.tipoRecintoEntrega`                                                                   |
| **Frete_Consolidado_Moeda**               | *referência (Cad_Moeda, opcional)*            | Moeda do frete da carga principal (múltiplos conhecimentos). Recebido do Portal.                           | 5: `carga.consolidada.freteCargaMoeda`                                                          |
| **Valor_Frete_Consolidado**               | *decimal (16,7)*                              | Soma dos fretes na moeda negociada. Recebido do Portal; o ERP confere com a soma das cargas referenciadas. | 5: `carga.consolidada.freteCargaValor`                                                          |
| **Valor_Frete_Consolidado_Reais**         | *decimal (16,7)*                              | Soma dos fretes em reais. Recebido do Portal; conferir com a soma.                                         | 5: `carga.consolidada.freteCargaValorReal`                                                      |
| **Valor_Frete_Total_Reais**               | *decimal (16,7)*                              | Frete total em reais da Duimp.                                                                             | 3: `carga.frete.valorTotalBRL`                                                                  |
| **Valor_Seguro_Total_Reais**              | *decimal (16,7)*                              | Seguro total em reais da Duimp.                                                                            | 3: `carga.seguro.valorTotalBRL`                                                                 |
| **Valor_Mercadoria_Local_Embarque_Reais** | *decimal (16,7)*                              | Valor total da mercadoria no local de embarque, em reais.                                                  | 3: `mercadoriaLocalEmbarque.valorTotalBRL`; 5: `tributos.mercadoria.valorTotalLocalEmbarqueBRL` |
| **Valor_Mercadoria_Local_Embarque_Dolar** | *decimal (16,7)*                              | Valor total da mercadoria no local de embarque, em dólares.                                                | 5: `tributos.mercadoria.valorTotalLocalEmbarqueUSD`                                             |
| **Quantidade_Itens_Informada**            | *inteiro*                                     | Quantidade de itens que o Portal informa. O ERP confere com os itens importados.                           | 5: `quantidadeItens`                                                                            |
| **Indicador_Uso_Processo**                | *código (3)*                                  | Uso de processo na Duimp: SIM, NAO ou NA.                                                                  | 5: `utilizacaoProcesso.indicadorUsoProcesso`                                                    |
| **ID_Documento_Json**                     | *referência (Cad_Documento, opcional)*        | O arquivo JSON de origem, guardado no GED como prova (proposta minha, fora do leiaute).                    | —                                                                                               |
| **ID_Duimp_Importacao**                   | *referência (Mov_Duimp_Importacao, opcional)* | A importação que criou esta versão (proposta minha, fora do leiaute).                                      | —                                                                                               |

#### 6.3. `Mov_Duimp_Situacao`

Retrato da situação da Duimp em cada consulta ao Portal: situação, controle de carga, canal, tratamento administrativo. Acumula histórico; o vigente é o último (derivado).

*Cada importação do JSON de consulta gera um retrato novo, e só se algum campo mudou (evita linha repetida).*

| Campo                                   | Tipo                            | Descrição                                                                                                           | Origem                                                                        |
|-----------------------------------------|---------------------------------|---------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| **ID_Duimp_Situacao**                   | *chave*                         | Identificador interno.                                                                                              | —                                                                             |
| **ID_Duimp_Versao**                     | *referência (Mov_Duimp_Versao)* | A versão consultada.                                                                                                | —                                                                             |
| **Data_Hora_Consulta**                  | *data e hora*                   | Quando o ERP recebeu este retrato (proposta minha, fora do leiaute).                                                | —                                                                             |
| **Situacao_Duimp**                      | *código (40)*                   | Situação da versão vigente (por exemplo REGISTRADA_AGUARDANDO_CANAL, DESEMBARACADA_CARGA_ENTREGUE). Domínio aberto. | 5: `situacao.situacaoDuimp`                                                   |
| **Situacao_Analise_Retificacao**        | *código (40)*                   | Situação da análise da retificação (PENDENTE_AGUARDANDO_ANALISE, DEFERIDA e outras).                                | 5: `situacao.situacaoAnaliseRetificacao`                                      |
| **Situacao_Licenciamento**              | *código (20)*                   | DISPENSADO, DEFERIDO, PENDENTE ou IMPEDIDO.                                                                         | 5: `situacao.situacaoLicenciamento`                                           |
| **Controle_Carga**                      | *código (40)*                   | Situação do controle de carga (DESVINCULADA, ENTREGUE, ATRACADA, VINCULADA e outras).                               | 5: `situacao.controleCarga`                                                   |
| **Canal_Consolidado**                   | *código (10)*                   | Canal da análise de risco: VERDE, AMARELO, VERMELHO ou CINZA.                                                       | 5: `resultadoAnaliseRisco.canalConsolidado`                                   |
| **Resultado_Tratamento_Administrativo** | *código (20)*                   | Resultado consolidado do tratamento administrativo: DISPENSADO, DEFERIDO, ALERTA, PENDENTE ou IMPEDIDO.             | 5: `tratamentoAdministrativo.resultadoProcessamentoTA.resultadoConsolidadoTA` |
| **Data_Hora_Processamento_Ta**          | *data e hora*                   | Data do diagnóstico do tratamento administrativo.                                                                   | 5: `tratamentoAdministrativo.resultadoProcessamentoTA.dataProcessamento`      |

#### 6.4. `Mov_Duimp_Conferencia`

Conferência por órgão (Receita e anuentes) dentro de um retrato de situação.

| Campo                                      | Tipo                              | Descrição                                                            | Origem                                                                                                         |
|--------------------------------------------|-----------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| **ID_Duimp_Conferencia**                   | *chave*                           | Identificador interno.                                               | —                                                                                                              |
| **ID_Duimp_Situacao**                      | *referência (Mov_Duimp_Situacao)* | O retrato.                                                           | —                                                                                                              |
| **Tipo_Conferencia**                       | *enumeração {aduaneira, anuente}* | Se a linha veio da lista de conferência aduaneira ou da de anuentes. | —                                                                                                              |
| **Sigla_Orgao**                            | *código (20)*                     | Órgão da administração pública (RECEITA, ANVISA e outros).           | 5: `situacao.situacaoConferenciaAduaneira[].siglaOrgao`; 5: `situacao.situacaoConferenciaAnuente[].siglaOrgao` |
| **Situacao_Conferencia**                   | *código (40)*                     | Situação da conferência.                                             | 5: `situacao.situacaoConferenciaAduaneira[].situacao`; 5: `situacao.situacaoConferenciaAnuente[].situacao`     |
| **Indicador_Autorizacao_Entrega**          | *código (3)*                      | Só na conferência aduaneira: autorização de entrega (SIM, NAO, NA).  | 5: `situacao.situacaoConferenciaAduaneira[].indicadorAutorizacaoEntrega`                                       |
| **Indicador_Desembaraco_Decisao_Judicial** | *código (3)*                      | Só na conferência aduaneira: desembaraço por decisão judicial.       | 5: `situacao.situacaoConferenciaAduaneira[].indicadorDesembaracoDecisaoJudicial`                               |
| **Indicador_Autorizacao_Prosseguimento**   | *código (3)*                      | Só no anuente: autorização do prosseguimento da conferência.         | 5: `situacao.situacaoConferenciaAnuente[].indicadorAutorizacaoProsseguimentoConferenciaAnuente`                |
| **Indicador_Conclusao_Decisao_Judicial**   | *código (3)*                      | Só no anuente: conclusão por decisão judicial.                       | 5: `situacao.situacaoConferenciaAnuente[].indicadorConclusaoDecisaoJudicial`                                   |

#### 6.5. `Mov_Duimp_Equipe_Trabalho`

Equipes de trabalho dos órgãos na Duimp, num retrato de situação.

| Campo                        | Tipo                              | Descrição                              | Origem                            |
|------------------------------|-----------------------------------|----------------------------------------|-----------------------------------|
| **ID_Duimp_Equipe_Trabalho** | *chave*                           | Identificador interno.                 | —                                 |
| **ID_Duimp_Situacao**        | *referência (Mov_Duimp_Situacao)* | O retrato.                             | —                                 |
| **Sigla_Orgao**              | *código (20)*                     | Órgão da equipe.                       | 5: `equipesTrabalho[].siglaOrgao` |
| **Codigo_Equipe**            | *código (10)*                     | Código da equipe de trabalho no órgão. | 5: `equipesTrabalho[].codigo`     |
| **Descricao_Equipe**         | *texto (60)*                      | Descrição da equipe.                   | 5: `equipesTrabalho[].descricao`  |

#### 6.6. `Mov_Duimp_Resultado_Analise_Risco`

Resultado da análise de risco por órgão (Receita e anuentes), num retrato de situação.

| Campo                        | Tipo                              | Descrição                                     | Origem                                                                                                       |
|------------------------------|-----------------------------------|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **ID_Duimp_Resultado_Risco** | *chave*                           | Identificador interno.                        | —                                                                                                            |
| **ID_Duimp_Situacao**        | *referência (Mov_Duimp_Situacao)* | O retrato.                                    | —                                                                                                            |
| **Tipo_Resultado**           | *enumeração {receita, anuente}*   | Lista de origem.                              | —                                                                                                            |
| **Sigla_Orgao**              | *código (20)*                     | Órgão (RECEITA, MAPA e outros).               | 5: `resultadoAnaliseRisco.resultadoRFB[].orgao`; 5: `resultadoAnaliseRisco.resultadoAnuente[].orgao`         |
| **Resultado**                | *código (40)*                     | Resultado da análise de risco da conferência. | 5: `resultadoAnaliseRisco.resultadoRFB[].resultado`; 5: `resultadoAnaliseRisco.resultadoAnuente[].resultado` |

#### 6.7. `Mov_Duimp_Tratamento_Administrativo_Item`

Itens da Duimp que têm tratamento administrativo (impedimento, exigência de LPCO ou alerta), num retrato de situação.

| Campo                 | Tipo                              | Descrição                                                      | Origem                                                                        |
|-----------------------|-----------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------|
| **ID_Duimp_Ta_Item**  | *chave*                           | Identificador interno.                                         | —                                                                             |
| **ID_Duimp_Situacao** | *referência (Mov_Duimp_Situacao)* | O retrato.                                                     | —                                                                             |
| **Numero_Item_Duimp** | *inteiro (5)*                     | Número do item da Duimp que tem tratamento administrativo.     | 5: `tratamentoAdministrativo.itensTratamentoAdministrativo[].numeroItemDuimp` |
| **Tipo_Tratamento**   | *código (20)*                     | IMPEDE_REGISTRO, REQUER_LPCO ou ALERTA.                        | 5: `tratamentoAdministrativo.itensTratamentoAdministrativo[].tipoTratamento`  |
| **Descricao**         | *texto (4000)*                    | Descrição do código de retorno do item.                        | 5: `tratamentoAdministrativo.itensTratamentoAdministrativo[].descricao`       |
| **Sigla_Orgao**       | *código (20)*                     | Órgão anuente do tratamento (DECEX e outros).                  | 5: `tratamentoAdministrativo.itensTratamentoAdministrativo[].orgao`           |
| **Numero_Lpco**       | *texto (11)*                      | LPCO associado ao tratamento.                                  | 5: `tratamentoAdministrativo.itensTratamentoAdministrativo[].lpco`            |
| **Observacoes**       | *texto (4000)*                    | Observação cadastrada no sistema de tratamento administrativo. | 5: `tratamentoAdministrativo.itensTratamentoAdministrativo[].observacoes`     |

#### 6.8. `Mov_Duimp_Carga_Referenciada`

Cargas (conhecimentos) referenciadas quando a Duimp usa múltiplos conhecimentos, com o frete e o AFRMM de cada uma.

| Campo                           | Tipo                               | Descrição                                                        | Origem                                                                                 |
|---------------------------------|------------------------------------|------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **ID_Duimp_Carga_Referenciada** | *chave*                            | Identificador interno.                                           | —                                                                                      |
| **ID_Duimp_Versao**             | *referência (Mov_Duimp_Versao)*    | A versão.                                                        | —                                                                                      |
| **Tipo_Identificacao_Carga**    | *enumeração {ce, ruc}*             | CE ou RUC da carga referenciada.                                 | 1+5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].tipoIdentificacaoCarga`  |
| **Identificacao_Carga**         | *texto (32)*                       | Número de identificação da carga referenciada.                   | 1+5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].identificacaoCarga`      |
| **ID_Moeda_Frete**              | *referência (Cad_Moeda, opcional)* | Moeda do frete da carga referenciada.                            | 5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].freteTotalMoeda`           |
| **Valor_Frete_Total_Moeda**     | *decimal (16,7)*                   | Frete total na moeda da carga referenciada.                      | 5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].freteTotalValor`           |
| **Valor_Frete_Reais**           | *decimal (16,7)*                   | Frete total em reais.                                            | 5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].freteValorReal`            |
| **Valor_Afrmm_Devido**          | *decimal (16,7)*                   | AFRMM ou TUM devido.                                             | 5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].dadosAfrmmTum.valorDevido` |
| **Valor_Afrmm_Pago**            | *decimal (16,7)*                   | AFRMM pago.                                                      | 5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].dadosAfrmmTum.valorPago`   |
| **Indicador_Afrmm_Quitado**     | *código (10)*                      | Se os dados do AFRMM foram quitados (valor como o Portal envia). | 5: `carga.multiplosConhecimentosCarga.cargasReferenciadas[].dadosAfrmmTum.quitado`     |

#### 6.9. `Mov_Duimp_Documento_Instrucao`

Documentos de instrução do despacho (fatura, conhecimento, lista de embalagem e outros), como o Portal os classifica no sistema de Anexação.

| Campo                              | Tipo                                   | Descrição                                                                         | Origem                                              |
|------------------------------------|----------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------|
| **ID_Duimp_Documento_Instrucao**   | *chave*                                | Identificador interno.                                                            | —                                                   |
| **ID_Duimp_Versao**                | *referência (Mov_Duimp_Versao)*        | A versão.                                                                         | —                                                   |
| **Codigo_Tipo_Documento_Anexacao** | *código (3)*                           | Tipo do documento no sistema Anexação (1 a 999). Validar contra Cad_Comex_Codigo. | 1+5: `documentos.documentosInstrucao[].tipo.codigo` |
| **ID_Documento**                   | *referência (Cad_Documento, opcional)* | O arquivo no GED, quando o ERP tiver a cópia (proposta minha, fora do leiaute).   | —                                                   |

#### 6.10. `Mov_Duimp_Documento_Palavra_Chave`

Palavras-chave informadas para cada documento de instrução (número da fatura, data e outras).

| Campo                                | Tipo                                         | Descrição                                              | Origem                                                         |
|--------------------------------------|----------------------------------------------|--------------------------------------------------------|----------------------------------------------------------------|
| **ID_Duimp_Documento_Palavra_Chave** | *chave*                                      | Identificador interno.                                 | —                                                              |
| **ID_Duimp_Documento_Instrucao**     | *referência (Mov_Duimp_Documento_Instrucao)* | O documento.                                           | —                                                              |
| **Codigo_Palavra_Chave**             | *inteiro (3)*                                | Código da palavra-chave no sistema Anexação (1 a 999). | 1+5: `documentos.documentosInstrucao[].palavrasChave[].codigo` |
| **Valor_Palavra_Chave**              | *texto (200)*                                | Valor informado pelo importador.                       | 1+5: `documentos.documentosInstrucao[].palavrasChave[].valor`  |

#### 6.11. `Mov_Duimp_Processo`

Processos administrativos ou judiciais vinculados à Duimp.

| Campo                      | Tipo                                    | Descrição              | Origem                                      |
|----------------------------|-----------------------------------------|------------------------|---------------------------------------------|
| **ID_Duimp_Processo**      | *chave*                                 | Identificador interno. | —                                           |
| **ID_Duimp_Versao**        | *referência (Mov_Duimp_Versao)*         | A versão.              | —                                           |
| **Identificacao_Processo** | *texto (40)*                            | Número do processo.    | 1+5: `documentos.processos[].identificacao` |
| **Tipo_Processo**          | *enumeração {administrativo, judicial}* | Tipo do processo.      | 1+5: `documentos.processos[].tipo`          |

#### 6.12. `Mov_Duimp_Declaracao_Exportacao_Estrangeira`

Declarações de exportação estrangeiras (Mercosul) e a faixa de itens que cobrem.

| Campo                              | Tipo                            | Descrição                         | Origem                                                           |
|------------------------------------|---------------------------------|-----------------------------------|------------------------------------------------------------------|
| **ID_Duimp_Declaracao_Exportacao** | *chave*                         | Identificador interno.            | —                                                                |
| **ID_Duimp_Versao**                | *referência (Mov_Duimp_Versao)* | A versão.                         | —                                                                |
| **Numero_Declaracao**              | *texto (70)*                    | Número da declaração estrangeira. | 1+5: `documentos.declaracoesExportacaoEstrangeira[].numero`      |
| **Faixa_Item_Inicio**              | *texto (7)*                     | Item inicial da faixa.            | 1+5: `documentos.declaracoesExportacaoEstrangeira[].faixaInicio` |
| **Faixa_Item_Fim**                 | *texto (7)*                     | Item final da faixa.              | 1+5: `documentos.declaracoesExportacaoEstrangeira[].faixaFim`    |

#### 6.13. `Mov_Duimp_Dossie`

Dossiês de anexação vinculados à Duimp (o ERP guarda o número; os arquivos ficam no Portal).

| Campo               | Tipo                            | Descrição                   | Origem                           |
|---------------------|---------------------------------|-----------------------------|----------------------------------|
| **ID_Duimp_Dossie** | *chave*                         | Identificador interno.      | —                                |
| **ID_Duimp_Versao** | *referência (Mov_Duimp_Versao)* | A versão.                   | —                                |
| **Numero_Dossie**   | *texto (20)*                    | Número do dossiê vinculado. | 5: `documentos.dossies[].numero` |

#### 6.14. `Mov_Duimp_Tributo_Total`

Valores dos tributos da Duimp inteira, por tipo (12 tipos). É daqui que nasce o título de tributo.

*Chave única: ID_Duimp_Versao + Tipo_Tributo.*

| Campo                      | Tipo                                | Descrição                                                                                                                        | Origem                                          |
|----------------------------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| **ID_Duimp_Tributo_Total** | *chave*                             | Identificador interno.                                                                                                           | —                                               |
| **ID_Duimp_Versao**        | *referência (Mov_Duimp_Versao)*     | A versão.                                                                                                                        | —                                               |
| **Tipo_Tributo**           | *enumeração (12 valores)*           | II, SALVAGUARDA, IPI, PIS, COFINS, CIDE, ANTIDUMPING, MEDIDAS_COMPENSATORIAS, CBS, IBS_ESTADUAL, IBS_MUNICIPAL, TAXA_UTILIZACAO. | 3: `tributosCalculados.tipo`                    |
| **Valor_Calculado**        | *decimal (16,7)*                    | Valor do tributo calculado, em reais.                                                                                            | 3: `tributosCalculados.valoresBRL.calculado`    |
| **Valor_A_Reduzir**        | *decimal (16,7)*                    | Valor a reduzir.                                                                                                                 | 3: `tributosCalculados.valoresBRL.aReduzir`     |
| **Valor_Devido**           | *decimal (16,7)*                    | Valor devido.                                                                                                                    | 3: `tributosCalculados.valoresBRL.devido`       |
| **Valor_Suspenso**         | *decimal (16,7)*                    | Valor suspenso.                                                                                                                  | 3: `tributosCalculados.valoresBRL.suspenso`     |
| **Valor_A_Recolher**       | *decimal (16,7)*                    | Valor a recolher.                                                                                                                | 3: `tributosCalculados.valoresBRL.aRecolher`    |
| **Valor_Recolhido**        | *decimal (16,7)*                    | Valor já recolhido (pago).                                                                                                       | 3: `tributosCalculados.valoresBRL.recolhido`    |
| **Valor_Complementar**     | *decimal (16,7)*                    | Valor complementar para pagamento.                                                                                               | 3: `tributosCalculados.valoresBRL.complementar` |
| **Valor_Juros**            | *decimal (16,7)*                    | Valor de juros.                                                                                                                  | 3: `tributosCalculados.valoresBRL.juros`        |
| **ID_Titulo**              | *referência (Mov_Titulo, opcional)* | O título de tributo gerado, quando o parâmetro mandar gerar (proposta minha, fora do leiaute).                                   | —                                               |

#### 6.15. `Mov_Duimp_Processo_Tributo`

Valores por tributo decorrentes do uso de processo na Duimp inteira (consulta).

| Campo                           | Tipo                            | Descrição                       | Origem                                                               |
|---------------------------------|---------------------------------|---------------------------------|----------------------------------------------------------------------|
| **ID_Duimp_Processo_Tributo**   | *chave*                         | Identificador interno.          | —                                                                    |
| **ID_Duimp_Versao**             | *referência (Mov_Duimp_Versao)* | A versão.                       | —                                                                    |
| **Tipo_Tributo**                | *enumeração (12 valores)*       | Tipo do tributo.                | 5: `utilizacaoProcesso.valores.tributosProcesso[].tributo`           |
| **Valor_Calculado_Processo**    | *decimal (16,7)*                | Calculado devido a processo.    | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorCalculado`    |
| **Valor_A_Reduzir_Processo**    | *decimal (16,7)*                | A reduzir devido a processo.    | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorReduzir`      |
| **Valor_Devido_Processo**       | *decimal (16,7)*                | Devido devido a processo.       | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorDevido`       |
| **Valor_Suspenso_Processo**     | *decimal (16,7)*                | Suspenso devido a processo.     | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorSuspenso`     |
| **Valor_A_Recolher_Processo**   | *decimal (16,7)*                | A recolher devido a processo.   | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorRecolher`     |
| **Valor_Recolhido_Processo**    | *decimal (16,7)*                | Recolhido devido a processo.    | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorRecolhido`    |
| **Valor_Complementar_Processo** | *decimal (16,7)*                | Complementar devido a processo. | 5: `utilizacaoProcesso.valores.tributosProcesso[].valorComplementar` |

### Grupo B. Itens

#### 6.16. `Mov_Duimp_Item`

Um item da Duimp (sem adições): produto, partes, mercadoria, condição de venda e local de consumo.

*Chave única: ID_Duimp_Versao + Numero_Item. Cada versão guarda os itens por inteiro (a retificação não grava só a diferença).*

| Campo                                    | Tipo                                              | Descrição                                                                                             | Origem                                      |
|------------------------------------------|---------------------------------------------------|-------------------------------------------------------------------------------------------------------|---------------------------------------------|
| **ID_Duimp_Item**                        | *chave*                                           | Identificador interno.                                                                                | —                                           |
| **ID_Duimp_Versao**                      | *referência (Mov_Duimp_Versao)*                   | A versão.                                                                                             | —                                           |
| **Numero_Item**                          | *inteiro (5)*                                     | Número do item na Duimp.                                                                              | 2+4: `identificacao.numeroItem`             |
| **Codigo_Produto_Catalogo**              | *inteiro (10)*                                    | Código do produto no Catálogo de Produtos do Portal Único.                                            | 2: `produto.codigo`                         |
| **Versao_Produto_Catalogo**              | *texto (7)*                                       | Versão do produto no catálogo.                                                                        | 2: `produto.versao`                         |
| **Ni_Responsavel_Produto**               | *texto (11)*                                      | Raiz do CNPJ (8) ou CPF (11) do responsável pelo produto no catálogo.                                 | 2: `produto.niResponsavel`                  |
| **ID_Produto**                           | *referência (Cad_Produto, opcional)*              | O produto do ERP, quando o ERP já o conhece (proposta minha, fora do leiaute).                        | —                                           |
| **Indicador_Importacao_Terceiros**       | *código (20)*                                     | Indicador de importação por terceiros (própria, por conta e ordem, por encomenda). Domínio do Portal. | 2: `caracterizacaoImportacao.indicador`     |
| **Ni_Adquirente_Encomendante**           | *texto (14)*                                      | CNPJ do adquirente ou encomendante.                                                                   | 2: `caracterizacaoImportacao.ni`            |
| **ID_Participante_Adquirente**           | *referência (Cad_Participante, opcional)*         | O adquirente ou encomendante no cadastro do ERP (proposta minha).                                     | —                                           |
| **Codigo_Relacao_Exportador_Fabricante** | *código (10)*                                     | Relação exportador x fabricante. Domínio do Portal.                                                   | 2: `indicadorExportadorFabricante.codigo`   |
| **ID_Operador_Fabricante**               | *referência (Cad_Operador_Estrangeiro, opcional)* | O fabricante.                                                                                         | —                                           |
| **ID_Operador_Exportador**               | *referência (Cad_Operador_Estrangeiro)*           | O exportador estrangeiro.                                                                             | —                                           |
| **Codigo_Vinculacao_Comprador_Vendedor** | *código (10)*                                     | Tipo de vinculação comprador (ou encomendante) x vendedor. Domínio do Portal.                         | 2: `indicadorCompradorVendedor.codigo`      |
| **Codigo_Tipo_Aplicacao**                | *código (10)*                                     | Destinação da mercadoria. Domínio do Portal.                                                          | 2: `mercadoria.tipoAplicacao.codigo`        |
| **Condicao_Mercadoria**                  | *código (10)*                                     | Nova ou usada. Domínio do Portal.                                                                     | 2: `mercadoria.condicao`                    |
| **Unidade_Comercial**                    | *texto*                                           | Unidade de medida da comercialização, como o Portal envia.                                            | 2: `mercadoria.unidadeComercial`            |
| **Quantidade_Comercial**                 | *decimal (9,5)*                                   | Quantidade na unidade comercial.                                                                      | 2: `mercadoria.quantidadeComercial`         |
| **Quantidade_Medida_Estatistica**        | *decimal (9,5)*                                   | Quantidade na unidade estatística da NCM.                                                             | 2: `mercadoria.quantidadeMedidaEstatistica` |
| **Peso_Liquido_Kg**                      | *decimal (9,5)*                                   | Peso líquido total do item, em quilogramas.                                                           | 2: `mercadoria.pesoLiquido`                 |
| **ID_Moeda_Negociada**                   | *referência (Cad_Moeda, opcional)*                | Moeda da negociação da mercadoria.                                                                    | 2: `mercadoria.moedaNegociada.codigo`       |
| **Valor_Unitario_Moeda_Negociada**       | *decimal (13,7)*                                  | Valor unitário na condição de venda, na moeda negociada.                                              | 2: `mercadoria.valorUnitarioMoedaNegociada` |
| **Descricao_Complementar**               | *texto (4000)*                                    | Descrição complementar da mercadoria.                                                                 | 2: `mercadoria.descricao`                   |
| **Codigo_Metodo_Valoracao**              | *inteiro*                                         | Método de valoração aduaneira (tabela do Siscomex).                                                   | 2: `condicaoVenda.metodoValoracao.codigo`   |
| **Codigo_Incoterm**                      | *código (3)*                                      | Condição de venda: EXW, FAS, FCA, FOB, CFR, CIF e demais do domínio.                                  | 2: `condicaoVenda.incoterm.codigo`          |
| **Complemento_Incoterm**                 | *texto (250)*                                     | Descrição complementar da condição de venda.                                                          | 2: `condicaoVenda.incoterm.complemento`     |
| **Valor_Frete_Situacao_Especial_Reais**  | *decimal (17,2)*                                  | Frete em reais do item, só na Duimp de situação especial de despacho.                                 | 2: `condicaoVenda.frete.valor`              |
| **Valor_Seguro_Situacao_Especial_Reais** | *decimal (17,2)*                                  | Seguro em reais do item, só na Duimp de situação especial de despacho.                                | 2: `condicaoVenda.seguro.valor`             |
| **ID_Estado_Consumo**                    | *referência (Cad_Estado)*                         | UF do local de consumo, para a tributação de CBS e IBS.                                               | 2: `localConsumo.uf`                        |
| **ID_Municipio_Consumo**                 | *referência (Cad_Municipio)*                      | Município (IBGE) do local de consumo.                                                                 | 2: `localConsumo.municipio`                 |

#### 6.17. `Mov_Duimp_Item_Valor`

Valores calculados do item, em reais (1 linha por item).

| Campo                             | Tipo                          | Descrição                                                                                               | Origem                                |
|-----------------------------------|-------------------------------|---------------------------------------------------------------------------------------------------------|---------------------------------------|
| **ID_Duimp_Item_Valor**           | *chave*                       | Identificador interno.                                                                                  | —                                     |
| **ID_Duimp_Item**                 | *referência (Mov_Duimp_Item)* | O item.                                                                                                 | —                                     |
| **Valor_Condicao_Venda_Reais**    | *decimal (16,7)*              | Valor da mercadoria na condição de venda, em reais.                                                     | 4: `condicaoVenda.valorBRL`           |
| **Valor_Frete_Reais**             | *decimal (16,7)*              | Frete do item, em reais.                                                                                | 4: `frete.valorBRL`                   |
| **Valor_Seguro_Reais**            | *decimal (16,7)*              | Seguro do item, em reais.                                                                               | 4: `seguro.valorBRL`                  |
| **Valor_Local_Embarque_Reais**    | *decimal (16,7)*              | Valor da mercadoria no local de embarque. O Portal devolve nulo quando há cobrança de tributo suspenso. | 4: `mercadoria.valorLocalEmbarqueBRL` |
| **Valor_Aduaneiro_Reais**         | *decimal (16,7)*              | Valor aduaneiro do item, em reais.                                                                      | 4: `mercadoria.valorAduaneiroBRL`     |
| **Valor_Taxa_Utilizacao_Rateada** | *decimal (13,2)*              | Taxa de utilização (Siscomex) rateada ao item.                                                          | 4: `mercadoria.taxaUtilizacao`        |
| **Valor_Afrmm_Rateado**           | *decimal (13,2)*              | AFRMM rateado ao item.                                                                                  | 4: `mercadoria.afrmm`                 |
| **Valor_Tum_Rateado**             | *decimal (13,2)*              | TUM rateada ao item.                                                                                    | 4: `mercadoria.tum`                   |

#### 6.18. `Mov_Duimp_Item_Acrescimo_Deducao`

Acréscimos e deduções do valor aduaneiro do item, na moeda negociada e em reais.

| Campo                               | Tipo                               | Descrição                                                            | Origem                                                                                                   |
|-------------------------------------|------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| **ID_Duimp_Item_Acrescimo_Deducao** | *chave*                            | Identificador interno.                                               | —                                                                                                        |
| **ID_Duimp_Item**                   | *referência (Mov_Duimp_Item)*      | O item.                                                              | —                                                                                                        |
| **Tipo_Operacao**                   | *enumeração {acrescimo, deducao}*  | Acréscimo ou dedução.                                                | 2: `condicaoVenda.acrescimosDeducoes[].tipo`; 4: `acrescimosDeducoes[].tipo`                             |
| **Codigo_Denominacao**              | *inteiro (2)*                      | Denominação do acréscimo ou da dedução (tabela do Siscomex, 1 a 99). | 2: `condicaoVenda.acrescimosDeducoes[].denominacao.codigo`; 4: `acrescimosDeducoes[].denominacao.codigo` |
| **ID_Moeda**                        | *referência (Cad_Moeda, opcional)* | Moeda negociada do acréscimo ou dedução.                             | 2: `condicaoVenda.acrescimosDeducoes[].moeda.codigo`                                                     |
| **Valor_Moeda_Negociada**           | *decimal (13,2)*                   | Valor na moeda negociada.                                            | 2: `condicaoVenda.acrescimosDeducoes[].moeda.valor`                                                      |
| **Valor_Reais**                     | *decimal (16,7)*                   | Valor em reais.                                                      | 4: `acrescimosDeducoes[].valorBRL`                                                                       |

#### 6.19. `Mov_Duimp_Item_Lpco`

LPCO (licenças, permissões, certificados) usados no item.

| Campo                                   | Tipo                          | Descrição                                 | Origem                                        |
|-----------------------------------------|-------------------------------|-------------------------------------------|-----------------------------------------------|
| **ID_Duimp_Item_Lpco**                  | *chave*                       | Identificador interno.                    | —                                             |
| **ID_Duimp_Item**                       | *referência (Mov_Duimp_Item)* | O item.                                   | —                                             |
| **Numero_Lpco**                         | *texto (11)*                  | Número do LPCO no formato OAANNNNNNNN.    | 2: `lpcos[].numero`                           |
| **Justificativa_Uso_Processo_Judicial** | *texto (4000)*                | Justificativa de uso de processo no LPCO. | 2: `lpcos[].justificativaUsoProcessoJudicial` |

#### 6.20. `Mov_Duimp_Item_Certificado_Mercosul`

Certificados de origem Mercosul do item.

| Campo                         | Tipo                          | Descrição                                        | Origem                                |
|-------------------------------|-------------------------------|--------------------------------------------------|---------------------------------------|
| **ID_Duimp_Item_Certificado** | *chave*                       | Identificador interno.                           | —                                     |
| **ID_Duimp_Item**             | *referência (Mov_Duimp_Item)* | O item.                                          | —                                     |
| **Tipo_Certificado**          | *código (10)*                 | Tipo do certificado Mercosul. Domínio do Portal. | 2: `certificadoMercosul[].tipo`       |
| **Numero_Certificado**        | *texto (20)*                  | Número do certificado.                           | 2: `certificadoMercosul[].numero`     |
| **Quantidade_Estatistica**    | *decimal (11,5)*              | Quantidade da mercadoria na unidade estatística. | 2: `certificadoMercosul[].quantidade` |

#### 6.21. `Mov_Duimp_Item_Declaracao_Vinculada`

Declarações vinculadas ao item (DI ou outra Duimp) e, para DI, os atributos específicos que o leiaute pede.

| Campo                               | Tipo                          | Descrição                                                      | Origem                                                                      |
|-------------------------------------|-------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------------------|
| **ID_Duimp_Item_Declaracao**        | *chave*                       | Identificador interno.                                         | —                                                                           |
| **ID_Duimp_Item**                   | *referência (Mov_Duimp_Item)* | O item.                                                        | —                                                                           |
| **Tipo_Declaracao**                 | *código (10)*                 | Tipo da declaração vinculada. Domínio do Portal.               | 2: `declaracoesVinculadas[].tipo`                                           |
| **Numero_Declaracao**               | *texto (15)*                  | Número da declaração.                                          | 2: `declaracoesVinculadas[].numero`                                         |
| **Numero_Item_Declaracao**          | *inteiro*                     | Item ou adição da declaração vinculada.                        | 2: `declaracoesVinculadas[].numeroItem`                                     |
| **Chave_Acesso_Duimp_Vinculada**    | *texto*                       | Chave de acesso da Duimp vinculada (campo de saída do Portal). | 2: `declaracoesVinculadas[].chaveAcesso`                                    |
| **Item_Produto_Di**                 | *inteiro*                     | Item ou produto da adição da DI.                               | 2: `declaracoesVinculadas[].atributosEspecificosDI.itemProdutoDI`           |
| **Valor_Frete_Internacional_Di**    | *decimal (16,7)*              | Frete internacional da DI, em reais.                           | 2: `declaracoesVinculadas[].atributosEspecificosDI.freteInternacional`      |
| **Valor_Seguro_Internacional_Di**   | *decimal (16,7)*              | Seguro internacional da DI, em reais.                          | 2: `declaracoesVinculadas[].atributosEspecificosDI.seguroInternacional`     |
| **Codigo_Fundamento_Legal_Di**      | *inteiro*                     | Fundamento legal do regime tributário usado na DI.             | 2: `declaracoesVinculadas[].atributosEspecificosDI.fundamentoLegal`         |
| **Tipo_Cobertura_Cambial_Di**       | *código (10)*                 | Cobertura cambial da DI.                                       | 2: `declaracoesVinculadas[].atributosEspecificosDI.tipoCoberturaCambial`    |
| **Codigo_Recinto_Armazenamento_Di** | *código (7)*                  | Recinto de armazenamento da DI.                                | 2: `declaracoesVinculadas[].atributosEspecificosDI.recintoArmazenamento`    |
| **Ni_Importador_Di**                | *texto (14)*                  | Importador da DI.                                              | 2: `declaracoesVinculadas[].atributosEspecificosDI.identificacaoImportador` |
| **Ncm_Associada_Di**                | *código (8)*                  | NCM do item da DI.                                             | 2: `declaracoesVinculadas[].atributosEspecificosDI.itemNcmAssociada`        |
| **Quantidade_Ume_Di**               | *decimal (16,5)*              | Quantidade na unidade estatística da DI.                       | 2: `declaracoesVinculadas[].atributosEspecificosDI.quantidadeUME`           |
| **Valor_Afrmm_Rateado_Di**          | *decimal (16,2)*              | AFRMM rateado proporcional à UME do item.                      | 2: `declaracoesVinculadas[].atributosEspecificosDI.valorAfrmm`              |
| **Valor_Tum_Rateado_Di**            | *decimal (16,2)*              | TUM rateada proporcional à UME do item.                        | 2: `declaracoesVinculadas[].atributosEspecificosDI.valorTum`                |

#### 6.22. `Mov_Duimp_Item_Cambio`

Dados cambiais do item (cobertura, ROF, financiamento). Fronteira com o Contas a Pagar: o título do fornecedor segue o documento 101; aqui fica só o que a Duimp declara.

| Campo                               | Tipo                          | Descrição                                                                                       | Origem                                            |
|-------------------------------------|-------------------------------|-------------------------------------------------------------------------------------------------|---------------------------------------------------|
| **ID_Duimp_Item_Cambio**            | *chave*                       | Identificador interno.                                                                          | —                                                 |
| **ID_Duimp_Item**                   | *referência (Mov_Duimp_Item)* | O item (1 linha por item).                                                                      | —                                                 |
| **Codigo_Cobertura_Cambial**        | *código (10)*                 | Cobertura cambial. Domínio do Portal.                                                           | 2: `dadosCambiais.coberturaCambial.codigo`        |
| **Numero_Rof**                      | *texto*                       | Número do ROF no Banco Central, exigido quando a cobertura é de prazo acima do limite do Bacen. | 2: `dadosCambiais.numeroROF`                      |
| **Codigo_Instituicao_Financiadora** | *inteiro*                     | Instituição financiadora (Tabelas Aduaneiras).                                                  | 2: `dadosCambiais.instituicaoFinanciadora.codigo` |
| **Valor_Cobertura_Cambial**         | *decimal (13,2)*              | Valor da cobertura cambial.                                                                     | 2: `dadosCambiais.valorCoberturaCambial`          |
| **Codigo_Motivo_Sem_Cobertura**     | *inteiro*                     | Motivo da ausência de cobertura cambial.                                                        | 2: `dadosCambiais.motivoSemCobertura.codigo`      |

#### 6.23. `Mov_Duimp_Item_Atributo`

Atributos que o importador preenche (do item, do fundamento legal e do tributo), no cadastro de atributos do Portal.

| Campo                      | Tipo                                            | Descrição                                    | Origem                                                                                                        |
|----------------------------|-------------------------------------------------|----------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **ID_Duimp_Item_Atributo** | *chave*                                         | Identificador interno.                       | —                                                                                                             |
| **ID_Duimp_Item**          | *referência (Mov_Duimp_Item)*                   | O item.                                      | —                                                                                                             |
| **Origem_Atributo**        | *enumeração {item, fundamento_legal, tributo}*  | De qual lista o atributo veio.               | —                                                                                                             |
| **ID_Duimp_Item_Tributo**  | *referência (Mov_Duimp_Item_Tributo, opcional)* | O tributo, quando Origem_Atributo = tributo. | —                                                                                                             |
| **Codigo_Atributo**        | *texto (14)*                                    | Código do atributo no cadastro de atributos. | 2: `atributosDuimp[].codigo`; 2: `atributosFundamentoLegalDuimp[].codigo`; 2: `tributos[].atributos[].codigo` |
| **Valor_Atributo**         | *texto*                                         | Valor atribuído pelo importador.             | 2: `atributosDuimp[].valor`; 2: `atributosFundamentoLegalDuimp[].valor`; 2: `tributos[].atributos[].valor`    |

#### 6.24. `Mov_Duimp_Item_Tributo`

Tributo do item, por tipo: regime e fundamento escolhidos e valores calculados em reais.

*Chave única: ID_Duimp_Item + Tipo_Tributo.*

| Campo                                      | Tipo                          | Descrição                                                                 | Origem                                                         |
|--------------------------------------------|-------------------------------|---------------------------------------------------------------------------|----------------------------------------------------------------|
| **ID_Duimp_Item_Tributo**                  | *chave*                       | Identificador interno.                                                    | —                                                              |
| **ID_Duimp_Item**                          | *referência (Mov_Duimp_Item)* | O item.                                                                   | —                                                              |
| **Tipo_Tributo**                           | *enumeração (12 valores)*     | Tipo do tributo.                                                          | 2: `tributos[].tributo.codigo`; 4: `tributosCalculados[].tipo` |
| **Codigo_Regime_Tributario**               | *inteiro*                     | Regime tributário (sistema Tratamento Tributário).                        | 2: `tributos[].regime.codigo`                                  |
| **Codigo_Fundamento_Informado**            | *inteiro*                     | Fundamento legal do regime, informado na declaração.                      | 2: `tributos[].fundamento.codigo`                              |
| **Valor_Calculado**                        | *decimal (16,7)*              | Valor calculado, em reais.                                                | 4: `tributosCalculados[].valoresBRL.calculado`                 |
| **Valor_A_Reduzir**                        | *decimal (16,7)*              | Valor a reduzir.                                                          | 4: `tributosCalculados[].valoresBRL.aReduzir`                  |
| **Valor_Devido**                           | *decimal (16,7)*              | Valor devido.                                                             | 4: `tributosCalculados[].valoresBRL.devido`                    |
| **Valor_Suspenso**                         | *decimal (16,7)*              | Valor suspenso.                                                           | 4: `tributosCalculados[].valoresBRL.suspenso`                  |
| **Valor_A_Recolher**                       | *decimal (16,7)*              | Valor a recolher.                                                         | 4: `tributosCalculados[].valoresBRL.aRecolher`                 |
| **Valor_Original_Devido**                  | *decimal (16,7)*              | Valor originalmente devido (Duimp com cobrança de tributo suspenso).      | 4: `tributosCalculados[].valoresBRL.originalDevido`            |
| **Valor_Calculado_Pagamento_Proporcional** | *decimal (16,7)*              | Valor calculado do pagamento proporcional (cobrança de tributo suspenso). | 4: `tributosCalculados[].valoresBRL.calculadoPagProporcional`  |

#### 6.25. `Mov_Duimp_Item_Tributo_Memoria`

Memória de cálculo do tributo do item (1 linha por tributo do item): base, alíquotas, reduções, monofásico e biocombustíveis.

| Campo                                    | Tipo                                  | Descrição                                                                         | Origem                                                                     |
|------------------------------------------|---------------------------------------|-----------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| **ID_Duimp_Item_Tributo_Memoria**        | *chave*                               | Identificador interno.                                                            | —                                                                          |
| **ID_Duimp_Item_Tributo**                | *referência (Mov_Duimp_Item_Tributo)* | O tributo do item.                                                                | —                                                                          |
| **Codigo_Fundamento_Normal**             | *inteiro*                             | Fundamento legal do regime normal usado no cálculo.                               | 4: `tributosCalculados[].memoriaCalculo.codigoFundamentoLegalNormal`       |
| **Base_Calculo_Reais**                   | *decimal (16,7)*                      | Base de cálculo.                                                                  | 4: `tributosCalculados[].memoriaCalculo.baseCalculoBRL`                    |
| **Base_Calculo_Especifica_Reais**        | *decimal (16,7)*                      | Base de cálculo específica.                                                       | 4: `tributosCalculados[].memoriaCalculo.baseCalculoEspecificaBRL`          |
| **Base_Calculo_Reduzida_Reais**          | *decimal (16,7)*                      | Base de cálculo reduzida.                                                         | 4: `tributosCalculados[].memoriaCalculo.baseCalculoReduzidaBRL`            |
| **Percentual_Reducao_Base_Calculo**      | *decimal (16,5)*                      | Percentual de redução da base de cálculo.                                         | 4: `tributosCalculados[].memoriaCalculo.percentualReducaoBaseCalculo`      |
| **Tipo_Aliquota**                        | *código (20)*                         | Tipo de alíquota (por exemplo AD_VALOREM).                                        | 4: `tributosCalculados[].memoriaCalculo.tipoAliquota`                      |
| **Percentual_Reducao_Aliquota_Reduzida** | *decimal (16,5)*                      | Percentual de redução da alíquota reduzida.                                       | 4: `tributosCalculados[].memoriaCalculo.percentualReducaoAliquotaReduzida` |
| **Valor_Aliquota**                       | *decimal (16,7)*                      | Alíquota (%).                                                                     | 4: `tributosCalculados[].memoriaCalculo.valorAliquota`                     |
| **Valor_Aliquota_Especifica**            | *decimal (16,7)*                      | Alíquota específica.                                                              | 4: `tributosCalculados[].memoriaCalculo.valorAliquotaEspecifica`           |
| **Valor_Aliquota_Reduzida**              | *decimal (16,7)*                      | Alíquota reduzida.                                                                | 4: `tributosCalculados[].memoriaCalculo.valorAliquotaReduzida`             |
| **Valor_Normal_Reais**                   | *decimal (16,7)*                      | Valor normal, em reais.                                                           | 4: `tributosCalculados[].memoriaCalculo.normal`                            |
| **Indicador_Tributado**                  | *booleano*                            | Se há tributação.                                                                 | 4: `tributosCalculados[].memoriaCalculo.tributado`                         |
| **Percentual_Pagamento**                 | *decimal (16,7)*                      | Percentual de pagamento da admissão temporária com pagamento proporcional (ATUE). | 4: `tributosCalculados[].memoriaCalculo.percentualPagamento`               |
| **Valor_Monofasico_Padrao**              | *decimal (16,7)*                      | Valor padrão da tributação monofásica.                                            | 4: `tributosCalculados[].memoriaCalculo.valorMonofasicoPadrao`             |
| **Quantidade_Retencao**                  | *decimal (16,5)*                      | Quantidade da tributação monofásica.                                              | 4: `tributosCalculados[].memoriaCalculo.quantidadeRetencao`                |
| **Aliquota_Retencao**                    | *decimal (16,7)*                      | Alíquota da tributação monofásica (%).                                            | 4: `tributosCalculados[].memoriaCalculo.aliquotaRetencao`                  |
| **Valor_Retencao_Reais**                 | *decimal (16,7)*                      | Valor da tributação monofásica, em reais.                                         | 4: `tributosCalculados[].memoriaCalculo.valorRetencao`                     |
| **Percentual_Biocombustiveis**           | *decimal (16,2)*                      | Percentual de biocombustíveis (%).                                                | 4: `tributosCalculados[].memoriaCalculo.percentualBiocombustiveis`         |

#### 6.26. `Mov_Duimp_Item_Tributo_Fundamento`

Fundamentos legais aplicados no cálculo do tributo do item, com a classificação tributária (cClassTrib) e o CST.

| Campo                                | Tipo                                  | Descrição                                                                                                         | Origem                                                                     |
|--------------------------------------|---------------------------------------|-------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| **ID_Duimp_Item_Tributo_Fundamento** | *chave*                               | Identificador interno.                                                                                            | —                                                                          |
| **ID_Duimp_Item_Tributo**            | *referência (Mov_Duimp_Item_Tributo)* | O tributo do item.                                                                                                | —                                                                          |
| **Codigo_Cclasstrib**                | *texto (6)*                           | Código da classificação tributária. Desde a versão de 27/09/2026 o sistema o define a partir do fundamento legal. | 4: `tributosCalculados[].memoriaCalculo.fundamentosAplicados[].cclassTrib` |
| **Codigo_Regime**                    | *inteiro*                             | Regime tributário.                                                                                                | 4: `tributosCalculados[].memoriaCalculo.fundamentosAplicados[].regime`     |
| **Codigo_Fundamento**                | *inteiro*                             | Fundamento legal do regime de importação.                                                                         | 4: `tributosCalculados[].memoriaCalculo.fundamentosAplicados[].fundamento` |
| **Tipo_Uso**                         | *enumeração {normal, opcional, teto}* | N normal, O opcional, T teto.                                                                                     | 4: `tributosCalculados[].memoriaCalculo.fundamentosAplicados[].tipoUso`    |
| **Codigo_Cst**                       | *inteiro (3)*                         | Código de situação tributária.                                                                                    | 4: `tributosCalculados[].memoriaCalculo.fundamentosAplicados[].cst`        |

#### 6.27. `Mov_Duimp_Item_Utilizacao_Processo`

Uso de processo no item: LPCO, drawback e valores (1 linha por item).

| Campo                                   | Tipo                          | Descrição                                                             | Origem                                                    |
|-----------------------------------------|-------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------|
| **ID_Duimp_Item_Utilizacao_Processo**   | *chave*                       | Identificador interno.                                                | —                                                         |
| **ID_Duimp_Item**                       | *referência (Mov_Duimp_Item)* | O item.                                                               | —                                                         |
| **Indicador_Uso_Processo_Lpco**         | *código (3)*                  | Uso de processo em LPCO.                                              | 2: `utilizacaoProcesso.lpco.indicadorUsoProcesso`         |
| **Indicador_Dispensa_Lpco**             | *código (3)*                  | LPCO dispensável.                                                     | 2: `utilizacaoProcesso.lpco.indicadorDispensaLPCO`        |
| **Indicador_Uso_Processo_Drawback**     | *código (3)*                  | Uso de processo em drawback.                                          | 2: `utilizacaoProcesso.drawback.indicadorUsoProcesso`     |
| **Justificativa_Uso_Processo_Drawback** | *texto (4000)*                | Justificativa do uso de processo de drawback.                         | 2: `utilizacaoProcesso.drawback.justificativaUsoProcesso` |
| **Indicador_Uso_Processo_Valores**      | *código (3)*                  | Uso de processo nos valores.                                          | 2: `utilizacaoProcesso.valores.indicadorUsoProcesso`      |
| **Justificativa_Uso_Processo_Valores**  | *texto (4000)*                | Justificativa do uso de processo nos valores. Só com uso de processo. | 2: `utilizacaoProcesso.valores.justificativaUsoProcesso`  |
| **Valor_Aduaneiro_Informado**           | *decimal (16,7)*              | Valor aduaneiro informado do item, só com uso de processo.            | 2: `utilizacaoProcesso.valores.valorAduaneiroInformado`   |

#### 6.28. `Mov_Duimp_Item_Utilizacao_Tributo`

Valores informados por tributo no uso de processo do item.

| Campo                                    | Tipo                          | Descrição                                       | Origem                                                                                     |
|------------------------------------------|-------------------------------|-------------------------------------------------|--------------------------------------------------------------------------------------------|
| **ID_Duimp_Item_Utilizacao_Tributo**     | *chave*                       | Identificador interno.                          | —                                                                                          |
| **ID_Duimp_Item**                        | *referência (Mov_Duimp_Item)* | O item.                                         | —                                                                                          |
| **Indicador_Tributavel**                 | *código (10)*                 | Se é tributável.                                | 2: `utilizacaoProcesso.valores.tributosInformados[].indicadorTributavel`                   |
| **Codigo_Regime_Tributario**             | *inteiro*                     | Regime tributário.                              | 2: `utilizacaoProcesso.valores.tributosInformados[].regimeTributario`                      |
| **Base_Calculo_Reais**                   | *decimal (16,7)*              | Base de cálculo.                                | 2: `utilizacaoProcesso.valores.tributosInformados[].baseCalculo`                           |
| **Base_Calculo_Especifica**              | *decimal (16,7)*              | Base de cálculo específica.                     | 2: `utilizacaoProcesso.valores.tributosInformados[].baseCalculoEspecifica`                 |
| **Base_Calculo_Reduzida_Reais**          | *decimal (16,7)*              | Base de cálculo reduzida.                       | 2: `utilizacaoProcesso.valores.tributosInformados[].baseCalculoReduzida`                   |
| **Percentual_Reducao_Base_Calculo**      | *decimal (16,5)*              | Percentual de redução da base.                  | 2: `utilizacaoProcesso.valores.tributosInformados[].percentualReducaoBaseCalculo`          |
| **Tipo_Aliquota**                        | *código (20)*                 | Tipo de alíquota.                               | 2: `utilizacaoProcesso.valores.tributosInformados[].tipoAliquota`                          |
| **Aliquota_Ad_Valorem**                  | *decimal (16,7)*              | Alíquota normal (ad valorem).                   | 2: `utilizacaoProcesso.valores.tributosInformados[].aliquotaAdValorem`                     |
| **Aliquota_Especifica**                  | *decimal (16,7)*              | Alíquota específica.                            | 2: `utilizacaoProcesso.valores.tributosInformados[].aliquotaEspecifica`                    |
| **Aliquota_Reduzida**                    | *decimal (16,7)*              | Alíquota reduzida.                              | 2: `utilizacaoProcesso.valores.tributosInformados[].aliquotaReduzida`                      |
| **Percentual_Reducao_Aliquota_Reduzida** | *decimal (16,5)*              | Percentual de redução da alíquota reduzida.     | 2: `utilizacaoProcesso.valores.tributosInformados[].percentualReducaoAliquotaReduzida`     |
| **Valor_Calculado**                      | *decimal (16,7)*              | Valor calculado, em reais.                      | 2: `utilizacaoProcesso.valores.tributosInformados[].valorCalculado`                        |
| **Valor_A_Reduzir**                      | *decimal (16,7)*              | Valor a reduzir.                                | 2: `utilizacaoProcesso.valores.tributosInformados[].valorReduzir`                          |
| **Valor_Devido**                         | *decimal (16,7)*              | Valor devido.                                   | 2: `utilizacaoProcesso.valores.tributosInformados[].valorDevido`                           |
| **Valor_Suspenso**                       | *decimal (16,7)*              | Valor suspenso.                                 | 2: `utilizacaoProcesso.valores.tributosInformados[].valorSuspenso`                         |
| **Valor_A_Recolher**                     | *decimal (16,7)*              | Valor a recolher.                               | 2: `utilizacaoProcesso.valores.tributosInformados[].valorRecolher`                         |
| **Percentual_Proporcionalidade_Atue**    | *decimal (16,5)*              | Percentual de proporcionalidade no regime ATUE. | 2: `utilizacaoProcesso.valores.tributosInformados[].percentualProporcionalidadeRegimeATUE` |

#### 6.29. `Mov_Duimp_Item_Acrescimo_Base_Cbs_Ibs`

Impostos, taxas e direitos que compõem a base da CBS e do IBS e que o Portal não obtém sozinho (TSA, TFVS, TFFA e outros), preenchidos pelo importador em “Preencher Tributação”. Fora do leiaute de 374 caminhos: veio da página da Receita (proposta minha).

*Fundamento: art. 80 do Decreto 12.955/2026 e art. 80 da Resolução CGIBS nº 6/2026 (incisos IX, X, XII e XIII, como a página cita).*

| Campo                            | Tipo                                   | Descrição                                                                                                                                         | Origem |
|----------------------------------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| **ID_Duimp_Item_Acrescimo_Base** | *chave*                                | Identificador interno.                                                                                                                            | —      |
| **ID_Duimp_Item**                | *referência (Mov_Duimp_Item)*          | O item.                                                                                                                                           | —      |
| **Tipo_Acrescimo**               | *enumeração {tsa, tfvs, tffa, outros}* | TSA (Suframa), TFVS (vigilância sanitária), TFFA (fiscalização agropecuária) ou outros impostos, taxas, contribuições e direitos até a liberação. | —      |
| **Valor_Reais**                  | *decimal (16,7)*                       | Valor do item (rateado por peso líquido ou valor aduaneiro quando não há como individualizar).                                                    | —      |
| **ID_Documento_Memoria_Calculo** | *referência (Cad_Documento, opcional)* | O documento do tipo Memória de Cálculo (MEMOCALC), obrigatório quando houver valor diferente de zero.                                             | —      |

### Grupo C. Cadastros e parâmetros

#### 6.30. `Cad_Operador_Estrangeiro`

Exportador ou fabricante no exterior, como o Portal os cadastra (código, versão e identificação). Não confundir com `Cad_Participante_Estrangeiro` (trabalhador estrangeiro, Folha).

*Chave única: Codigo_Operador + Versao_Operador. Item de importação aponta para a versão usada.*

| Campo                       | Tipo                                      | Descrição                                                                             | Origem                                                   |
|-----------------------------|-------------------------------------------|---------------------------------------------------------------------------------------|----------------------------------------------------------|
| **ID_Operador_Estrangeiro** | *chave*                                   | Identificador interno.                                                                | —                                                        |
| **Codigo_Operador**         | *texto (35)*                              | Código do operador no Portal.                                                         | 2: `fabricante.codigo`; 2: `exportador.codigo`           |
| **Versao_Operador**         | *texto (6)*                               | Versão do cadastro do operador no Portal.                                             | 2: `fabricante.versao`; 2: `exportador.versao`           |
| **Ni_Operador**             | *texto (11)*                              | Número de identificação (raiz de CNPJ com 8, ou CPF com 11).                          | 2: `fabricante.niOperador`; 2: `exportador.niOperador`   |
| **ID_Pais**                 | *referência (Cad_Pais)*                   | País de origem do operador (ISO 3166-1 alfa-2).                                       | 2: `fabricante.pais.codigo`; 2: `exportador.pais.codigo` |
| **ID_Participante**         | *referência (Cad_Participante, opcional)* | O mesmo operador como fornecedor no cadastro do ERP, quando existir (proposta minha). | —                                                        |
| **Vigencia_Inicio**         | *data*                                    | Início da vigência da versão.                                                         | —                                                        |
| **Vigencia_Fim**            | *data, opcional*                          | Fim da vigência.                                                                      | —                                                        |

#### 6.31. `Cad_Comex_Codigo`

Uma só tabela, com vigência, para todos os códigos que o Portal Único publica (Tabelas Comex e Tratamento Tributário). Evita inventar domínios: os valores vêm do Portal.

*Chave única: Tabela + Codigo + Vigencia_Inicio. Os campos de código dos itens guardam o texto que o Portal enviou e são validados contra esta tabela com aviso, não bloqueio: se divergir, vale o Portal.*

| Campo               | Tipo                                | Descrição                                                                                                                                                                                                                                                                                                                                                              | Origem |
|---------------------|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| **ID_Comex_Codigo** | *chave*                             | Identificador interno.                                                                                                                                                                                                                                                                                                                                                 | —      |
| **Tabela**          | *código (40)*                       | Qual tabela do Portal: metodo_valoracao, incoterm, acrescimo_deducao, motivo_sem_cobertura, instituicao_financiadora, regime_tributario, fundamento_legal, recinto, unidade_rfb, tipo_documento_anexacao, palavra_chave_anexacao, atributo, orgao, motivo_situacao_especial, cobertura_cambial, tipo_aplicacao, indicador_importacao_terceiros e outras. Lista aberta. | —      |
| **Codigo**          | *texto (20)*                        | O código, como o Portal o envia.                                                                                                                                                                                                                                                                                                                                       | —      |
| **Descricao**       | *texto (500)*                       | Descrição do código.                                                                                                                                                                                                                                                                                                                                                   | —      |
| **Vigencia_Inicio** | *data*                              | Início da vigência.                                                                                                                                                                                                                                                                                                                                                    | —      |
| **Vigencia_Fim**    | *data, opcional*                    | Fim da vigência.                                                                                                                                                                                                                                                                                                                                                       | —      |
| **Situacao_Dado**   | *enumeração {provisorio, validado}* | Provisório até Alberto aprovar a carga (padrão do dicionário).                                                                                                                                                                                                                                                                                                         | —      |
| **Fonte**           | *texto (200)*                       | De onde veio a carga (API Tabelas Comex, planilha, página).                                                                                                                                                                                                                                                                                                            | —      |

#### 6.32. `Cad_Duimp_Fundamento_Cclasstrib`

Relação entre o fundamento legal do item da Duimp e o cClassTrib que o sistema usa (tabela da Receita Federal de 19/08/2026, 26 pares). Carga provisória.

*Um fundamento pode ter mais de um cClassTrib (o 2556 aparece três vezes na tabela). Chave única: fundamento + cClassTrib + vigência.*

| Campo                              | Tipo                                | Descrição                                                          | Origem |
|------------------------------------|-------------------------------------|--------------------------------------------------------------------|--------|
| **ID_Duimp_Fundamento_Cclasstrib** | *chave*                             | Identificador interno.                                             | —      |
| **Codigo_Fundamento_Legal**        | *texto (4)*                         | Código do fundamento legal (por exemplo 2001).                     | —      |
| **Codigo_Cclasstrib**              | *texto (6)*                         | Código da classificação tributária (por exemplo 000001).           | —      |
| **Vigencia_Inicio**                | *data*                              | Início da vigência (a tabela diz só a data da versão, 19/08/2026). | —      |
| **Vigencia_Fim**                   | *data, opcional*                    | Fim da vigência.                                                   | —      |
| **Situacao_Dado**                  | *enumeração {provisorio, validado}* | Provisório até a conferência.                                      | —      |
| **Fonte**                          | *texto (200)*                       | Página da Receita Federal que traz a tabela.                       | —      |

#### 6.33. `Cad_Duimp_Tributo_Parametro`

Parâmetro, com vigência, de cada um dos 12 tipos de tributo da Duimp: gera título ou não, e por qual forma é recolhido.

*Carga proposta: CBS, IBS estadual e IBS municipal com Gera_Titulo = não em 2026 (a página da Receita diz que em 2026 esses valores não devem ser recolhidos), a confirmar em 2027.*

| Campo                          | Tipo                                         | Descrição                                                       | Origem |
|--------------------------------|----------------------------------------------|-----------------------------------------------------------------|--------|
| **ID_Duimp_Tributo_Parametro** | *chave*                                      | Identificador interno.                                          | —      |
| **Tipo_Tributo**               | *enumeração (12 valores)*                    | O tipo.                                                         | —      |
| **Gera_Titulo**                | *booleano*                                   | Se a Duimp registrada gera título de tributo no Contas a Pagar. | —      |
| **Forma_Recolhimento**         | *enumeração {debito_automatico_pcce, outra}* | Como o tributo é recolhido.                                     | —      |
| **Vigencia_Inicio**            | *data*                                       | Início da vigência.                                             | —      |
| **Vigencia_Fim**               | *data, opcional*                             | Fim da vigência.                                                | —      |
| **Situacao_Dado**              | *enumeração {provisorio, validado}*          | Provisório até a confirmação do contador.                       | —      |
| **Fonte**                      | *texto (200)*                                | Base da regra (página, norma).                                  | —      |

### Grupo D. Importação do JSON

#### 6.34. `Mov_Duimp_Importacao`

Cada importação de arquivo JSON da Duimp: quem importou, quando, o arquivo, o resultado.

*Importar é idempotente: o mesmo arquivo (mesmo hash) não duplica; versão nova de Duimp cria Mov_Duimp_Versao nova.*

| Campo                    | Tipo                                                                                          | Descrição                                                                                                | Origem |
|--------------------------|-----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|--------|
| **ID_Duimp_Importacao**  | *chave*                                                                                       | Identificador interno.                                                                                   | —      |
| **Data_Hora_Importacao** | *data e hora*                                                                                 | Quando.                                                                                                  | —      |
| **ID_Usuario**           | *referência (Cad_Usuario)*                                                                    | Quem importou.                                                                                           | —      |
| **Tipo_Json**            | *enumeração {consulta_duimp, item, valores_calculados_duimp, valores_calculados_item, outro}* | Qual dos JSON do Portal o arquivo é.                                                                     | —      |
| **Hash_Arquivo**         | *texto (64)*                                                                                  | SHA-256 do arquivo; evita importar duas vezes o mesmo.                                                   | —      |
| **ID_Documento_Json**    | *referência (Cad_Documento)*                                                                  | O arquivo no GED.                                                                                        | —      |
| **Situacao**             | *enumeração {importado, importado_com_divergencia, rejeitado}*                                | Resultado.                                                                                               | —      |
| **Mensagem**             | *texto (4000)*                                                                                | Erros e divergências (campo obrigatório ausente, código fora de Cad_Comex_Codigo, soma que não confere). | —      |

### Grupo E. PCCE (Pagamento Centralizado)

#### 6.35. `Cad_Pcce_Conta_Autorizada`

Contas bancárias autorizadas para o débito automático dos tributos federais da Duimp, com a ordem de prioridade.

*Sem pelo menos uma conta vigente, o ERP mostra aviso na Duimp (Q141-5). Não bloqueia.*

| Campo                        | Tipo                                 | Descrição                                                           | Origem |
|------------------------------|--------------------------------------|---------------------------------------------------------------------|--------|
| **ID_Pcce_Conta_Autorizada** | *chave*                              | Identificador interno.                                              | —      |
| **ID_Empresa**               | *referência (Cad_Empresa, opcional)* | A importadora.                                                      | —      |
| **ID_Conta_Bancaria**        | *referência (Cad_Conta_Bancaria)*    | A conta no cadastro de tesouraria.                                  | —      |
| **Ni_Representante**         | *texto (14)*                         | CNPJ ou CPF do representante que também usa a conta, quando houver. | —      |
| **Ordem_Prioridade**         | *inteiro*                            | Ordem de tentativa; se o banco recusar, o sistema tenta a próxima.  | —      |
| **Vigencia_Inicio**          | *data*                               | Início da vigência da autorização no Portal.                        | —      |
| **Vigencia_Fim**             | *data, opcional*                     | Fim da vigência.                                                    | —      |

#### 6.36. `Mov_Pcce_Debito`

Histórico de movimentações do débito automático: débito, estorno e erro.

*O débito liquida o título de tributo: no registro da Duimp, o ERP baixa o título com a referência e o DARF.*

| Campo                        | Tipo                                               | Descrição                                                                     | Origem |
|------------------------------|----------------------------------------------------|-------------------------------------------------------------------------------|--------|
| **ID_Pcce_Debito**           | *chave*                                            | Identificador interno.                                                        | —      |
| **ID_Duimp**                 | *referência (Mov_Duimp)*                           | A Duimp.                                                                      | —      |
| **ID_Pcce_Conta_Autorizada** | *referência (Cad_Pcce_Conta_Autorizada, opcional)* | A conta debitada ou tentada.                                                  | —      |
| **Tipo_Movimento**           | *enumeração {debito, estorno, erro}*               | O que aconteceu.                                                              | —      |
| **Data_Hora**                | *data e hora*                                      | Quando.                                                                       | —      |
| **Protocolo_Referencia**     | *texto (40)*                                       | Protocolo ou referência do débito (no método novo traz o número da Duimp).    | —      |
| **Valor**                    | *decimal (16,2)*                                   | Valor debitado ou estornado.                                                  | —      |
| **Numero_Darf**              | *texto (20)*                                       | Número do DARF pago, dos dados adicionais.                                    | —      |
| **Mensagem_Erro**            | *texto (500)*                                      | Motivo da recusa (sem saldo, sem autorização do titular, CPF não autorizado). | —      |
| **ID_Titulo_Baixa**          | *referência (Mov_Titulo_Baixa_Titulo, opcional)*   | A baixa do título de tributo feita por este débito (Q141-4).                  | —      |

#### 6.37. `Mov_Pcce_Icms_Solicitacao`

Pedido de pagamento ou exoneração de ICMS na importação, com a situação atual. Todo o diálogo fica em `Mov_Pcce_Icms_Historico` (Q141-3).

*O deferimento não homologa o lançamento. Erro depois do deferimento exige DI retificadora; a retificadora cancela o pedido aberto.*

| Campo                                | Tipo                                                                                                           | Descrição                                                                                                                                                                                                           | Origem |
|--------------------------------------|----------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| **ID_Pcce_Icms_Solicitacao**         | *chave*                                                                                                        | Identificador interno.                                                                                                                                                                                              | —      |
| **ID_Duimp**                         | *referência (Mov_Duimp)*                                                                                       | A Duimp.                                                                                                                                                                                                            | —      |
| **ID_Estado_Favorecido**             | *referência (Cad_Estado)*                                                                                      | UF favorecida (até três opções: UF de despacho, do importador ou do adquirente).                                                                                                                                    | —      |
| **Origem_Uf_Favorecida**             | *enumeração {uf_despacho, uf_importador, uf_adquirente}*                                                       | De onde veio a UF escolhida.                                                                                                                                                                                        | —      |
| **Tipo_Solicitacao**                 | *enumeração {exoneracao_integral, pagamento_integral, exoneracao_pagamento, pagamento_parcial, acao_judicial}* | Os cinco tipos do manual.                                                                                                                                                                                           | —      |
| **Forma_Importacao**                 | *enumeração {propria, conta_e_ordem, encomenda}*                                                               | Como a importação é feita.                                                                                                                                                                                          | —      |
| **Tratamento_Duimp**                 | *enumeração {declaratorio, solicitacao}*                                                                       | Declaratório (comprovante ao recinto) ou pedido analisado pela Sefaz.                                                                                                                                               | —      |
| **Valor_Icms_Declarado**             | *decimal (16,2)*                                                                                               | Valor declarado.                                                                                                                                                                                                    | —      |
| **Valor_Demais_Despesas_Aduaneiras** | *decimal (16,2)*                                                                                               | Demais despesas aduaneiras.                                                                                                                                                                                         | —      |
| **Descricao_Demais_Despesas**        | *texto (200)*                                                                                                  | Descrição das demais despesas, ou “não há demais despesas”.                                                                                                                                                         | —      |
| **Informacao_Complementar**          | *texto (400)*                                                                                                  | Informação complementar.                                                                                                                                                                                            | —      |
| **Situacao**                         | *código (40)*                                                                                                  | Aguardando envio de documentação, A Distribuir Sefaz, Distribuída (Em Análise Sefaz), Aguardando Cumprimento de Exigência, deferida, indeferida, cancelada, Carga Entregue. Domínio aberto em `Cad_Classe_Sistema`. | —      |
| **Data_Hora_Criacao**                | *data e hora*                                                                                                  | Criação do pedido.                                                                                                                                                                                                  | —      |
| **Data_Hora_Encerramento**           | *data e hora, opcional*                                                                                        | Deferimento, indeferimento ou cancelamento.                                                                                                                                                                         | —      |

#### 6.38. `Mov_Pcce_Icms_Historico`

Todo o diálogo com a Sefaz: envio, atribuição ao fiscal, exigências, cumprimento, deferimento, indeferimento, cancelamento.

| Campo                        | Tipo                                     | Descrição                                                                                                                                          | Origem |
|------------------------------|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| **ID_Pcce_Icms_Historico**   | *chave*                                  | Identificador interno.                                                                                                                             | —      |
| **ID_Pcce_Icms_Solicitacao** | *referência (Mov_Pcce_Icms_Solicitacao)* | O pedido.                                                                                                                                          | —      |
| **Data_Hora**                | *data e hora*                            | Quando.                                                                                                                                            | —      |
| **Tipo_Evento**              | *código (40)*                            | envio_documentacao, atribuicao_fiscal, exigencia, cumprimento_exigencia, deferimento, indeferimento, cancelamento, carga_entregue. Domínio aberto. | —      |
| **Situacao_Resultante**      | *código (40)*                            | A situação do pedido depois do evento.                                                                                                             | —      |
| **Ator**                     | *enumeração {importador, sefaz}*         | Quem agiu.                                                                                                                                         | —      |
| **Nome_Ator**                | *texto (120)*                            | Nome do fiscal da Sefaz que se auto atribuiu (dado pessoal; só para auditoria).                                                                    | —      |
| **Comentario**               | *texto (4000)*                           | Justificativa, exigência feita ou resposta do importador.                                                                                          | —      |

#### 6.39. `Mov_Pcce_Icms_Documento`

Documentos do dossiê do pedido (GLME, comprovantes) e quais a Sefaz pode ver.

| Campo                        | Tipo                                     | Descrição                                                                                         | Origem |
|------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------|--------|
| **ID_Pcce_Icms_Documento**   | *chave*                                  | Identificador interno.                                                                            | —      |
| **ID_Pcce_Icms_Solicitacao** | *referência (Mov_Pcce_Icms_Solicitacao)* | O pedido.                                                                                         | —      |
| **ID_Documento**             | *referência (Cad_Documento)*             | O arquivo no GED.                                                                                 | —      |
| **Numero_Dossie**            | *texto (20)*                             | Dossiê no Portal.                                                                                 | —      |
| **Tipo_Documento**           | *texto (60)*                             | GLME, comprovante de pagamento, decisão judicial e outros.                                        | —      |
| **Visivel_Sefaz**            | *booleano*                               | Se o importador liberou o documento para a Sefaz (o manual mostra a contagem “Qtd. Docs. Sefaz”). | —      |
| **Data_Hora_Anexacao**       | *data e hora*                            | Quando foi anexado.                                                                               | —      |

## 7. Cobertura do leiaute: nenhum valor sem destino

| Bloco                  | Caminhos | Estruturas (sem campo) | Valores | Guardados | Não guardados |
|------------------------|----------|------------------------|---------|-----------|---------------|
| 1 (Dados gerais)       | 42       | 16                     | 26      | 26        | 0             |
| 2 (Itens)              | 135      | 41                     | 94      | 94        | 0             |
| 3 (Valores calculados) | 22       | 8                      | 14      | 14        | 0             |
| 4 (Valores do item)    | 56       | 11                     | 45      | 45        | 0             |
| 5 (Consulta)           | 119      | 36                     | 83      | 81        | 2             |
| **Total**              | **374**  | **112**                | **262** | **260**   | **2**         |

**Os dois não guardados** são `itens[].indice` e `itens[].link` (bloco 5): o Portal devolve, para cada item, um número de ordem e o endereço relativo da consulta daquele item. Os dados do item já vêm dos outros blocos; o endereço não tem valor para o ERP. Se você preferir guardá-los, é só dizer.

**Campos alimentados por mais de um bloco** (o mesmo dado aparece em blocos diferentes e vira um campo só): número e versão da Duimp (blocos 3, 4 e 5), número do item (2 e 4), importador, carga, frete, seguro, documentos (1 e 5), tipo e denominação do acréscimo ou dedução (2 e 4), tipo do tributo (2 e 4). A lista completa está no Anexo A.

**Campos que o leiaute chama de texto e que o ERP guarda como número**: versão da Duimp (texto de 0 a 9999) e os valores decimais que o bloco 2 manda como texto (`tributosInformados[]`, `valorCoberturaCambial`, `certificadoMercosul[].quantidade`). Na importação o ERP converte; se a conversão falhar, a linha vai para `Mov_Duimp_Importacao.Mensagem`.

**Campos do leiaute sem tamanho declarado:** `Percentual_Pagamento` (ATUE) e `Valor_Aliquota_*` aparecem com 16,7 por analogia com os vizinhos, e a Duimp usa 7 casas em todos os valores de alíquota; confirmo na primeira JSON real.

## 8. Cadastros de apoio e cargas provisórias

`Cad_Comex_Codigo`**.** Uma tabela só, com vigência, para todos os domínios do Portal. Em vez de 20 cadastros pequenos, uma coluna `Tabela` diz de qual domínio é o código. Padrão “tabela de janela de vigência” do dicionário.

`Cad_Duimp_Fundamento_Cclasstrib` **(26 pares, versão de 19/08/2026, provisória).** O fundamento 2556 aparece três vezes (550017, 550024 e 550025); a página não diz qual vale em cada caso, e o Portal é quem escolhe. O ERP só confere se o par recebido existe nesta lista.

| Fundamento | cClassTrib | Fundamento | cClassTrib | Fundamento | cClassTrib |
|------------|------------|------------|------------|------------|------------|
| 2001       | 000001     | 1071       | 410037     | 1101       | 410037     |
| 1077       | 410037     | 1001       | 410008     | 1002       | 410008     |
| 2410       | 410001     | 2411       | 410003     | 2430       | 410009     |
| 2412       | 410999     | 2550       | 550020     | 2551       | 550018     |
| 0908       | 550009     | 2552       | 550019     | 1069       | 550008     |
| 2554       | 550022     | 2555       | 550016     | 2556       | 550017     |
| 2556       | 550024     | 2556       | 550025     | 1051       | 550004     |
| 1057       | 550004     | 1031       | 550006     | 1066       | 550006     |
| 1067       | 550013     | 1070       | 550010     |            |            |

`Cad_Duimp_Tributo_Parametro` **(carga proposta, provisória).**

| Tipo de tributo        | Gera título        | Forma de recolhimento    | Observação                                                                  |
|------------------------|--------------------|--------------------------|-----------------------------------------------------------------------------|
| II                     | sim                | débito automático (PCCE) | A confirmar com o contador (Q142-6)                                         |
| IPI                    | sim                | débito automático (PCCE) | idem                                                                        |
| PIS                    | sim                | débito automático (PCCE) | idem                                                                        |
| COFINS                 | sim                | débito automático (PCCE) | idem                                                                        |
| CIDE                   | sim                | débito automático (PCCE) | idem                                                                        |
| ANTIDUMPING            | sim                | débito automático (PCCE) | idem; só quando houver valor a recolher                                     |
| MEDIDAS_COMPENSATORIAS | sim                | débito automático (PCCE) | idem                                                                        |
| SALVAGUARDA            | sim                | débito automático (PCCE) | idem                                                                        |
| TAXA_UTILIZACAO        | sim                | débito automático (PCCE) | idem                                                                        |
| CBS                    | não até 31/12/2026 | —                        | A página da Receita diz que em 2026 não deve ser recolhida; rever para 2027 |
| IBS_ESTADUAL           | não até 31/12/2026 | —                        | idem                                                                        |
| IBS_MUNICIPAL          | não até 31/12/2026 | —                        | idem                                                                        |

Li o que o manual do PCCE e o documento 141 dizem: o débito automático liquida os **tributos federais** da Duimp no registro. Qual dos nove tipos acima é de fato recolhido por esse débito e qual por outra via não está claro nos manuais; por isso a coluna é proposta e a confirmação é a Q142-6.

## 9. Alterações em entidades que já existem

| Entidade                                | Mudança                                                                                                      | Motivo                                                                                                                                   |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| `Mov_Nota_Fiscal_Saida_Item_Importacao` | Campo novo `ID_Duimp_Item` (referência a `Mov_Duimp_Item`, opcional), usado quando `Tipo_Declaracao` = duimp | Hoje a nota guarda só número e data da declaração (sem versão, sem item de origem). A referência dá a origem exata do valor e do tributo |
| `Mov_Titulo`                            | Novo valor de `Origem_Tipo`: `duimp_tributo`                                                                 | Título de tributo da importação (R4)                                                                                                     |
| `Cad_Classe_Sistema`                    | Três domínios abertos: `situacao_duimp`, `situacao_pcce_icms` e `tipo_evento_pcce_icms`                      | Valores que o Portal pode ampliar                                                                                                        |
| Tipos lógicos                           | Novo tipo “valor monetário da Duimp” (decimal 16,7)                                                          | R1                                                                                                                                       |

O que **não** muda: `Cad_Empresa`, `Cad_Participante`, `Cad_Produto`, `Cad_Pais`, `Cad_Moeda`, `Cad_Estado`, `Cad_Municipio` e `Cad_Conta_Bancaria` são só referenciados. Conferi que nenhum nome novo colide com os 1.223 nomes de entidade do dicionário; `Cad_Operador_Estrangeiro` fica distinto de `Cad_Participante_Estrangeiro`, que é do trabalhador estrangeiro na Folha.

## 10. Perguntas (Q142)

| \#          | Pergunta                                                                                                                                                                                                                                         | Recomendação                                                                                                                                                                                                           |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Q142-1**  | Quais JSON chegam? O leiaute da Nota 77 tem cinco blocos (dados gerais, itens, valores calculados, valores calculados do item e consulta). O ERP aceita qualquer um dos cinco, em qualquer ordem, e guarda o arquivo original no GED como prova? | **Sim aos dois.** Mesmo número de Duimp junta os arquivos; cada um só preenche o que traz                                                                                                                              |
| **Q142-2**  | Se a JSON vier com erro ou faltar campo, o usuário corrige à mão no ERP ou reimporta a JSON corrigida?                                                                                                                                           | **Reimporta.** Só os campos que não vêm do leiaute (ligação com produto e adquirente do ERP, os acréscimos da CBS e do IBS) são digitados                                                                              |
| **Q142-3**  | De onde vêm os valores dos domínios (métodos de valoração, Incoterm, denominações de acréscimo e dedução, regimes, fundamentos, recintos, órgãos)? Você me manda as tabelas do Portal ou eu leio a API de Tabelas Comex quando você liberar?     | **Você manda as tabelas** (ou libera a leitura da API). Não invento valores; os campos ficam livres até a carga                                                                                                        |
| **Q142-4**  | Exportador e fabricante estrangeiros num cadastro próprio (`Cad_Operador_Estrangeiro`, com código e versão do Portal) e ligação opcional com `Cad_Participante`?                                                                                 | **Sim.** O Portal os identifica por código e versão, não por CNPJ                                                                                                                                                      |
| **Q142-5**  | A situação da Duimp (situação, canal, conferências, risco, tratamento administrativo) fica com histórico de retratos (`Mov_Duimp_Situacao`) ou só a última?                                                                                      | **Histórico**, gravando só quando algo mudou. Permite ver quando o canal ficou vermelho ou quando a exigência saiu                                                                                                     |
| **Q142-6**  | Quais tipos de tributo geram título e saem pelo débito automático? Proposta: os nove tributos federais e as taxas sim; CBS e IBS não em 2026                                                                                                     | **Confirmar com o contador** a lista, e rever CBS e IBS em 2027                                                                                                                                                        |
| **Q142-7**  | Como arredondar para centavos o valor que sai da Duimp (7 casas) para título, lançamento e DARF: por tributo do total da Duimp ou por item? Arredondamento comum, bancário ou truncado? Não achei a regra no leiaute                             | **Por tributo do total da Duimp**, e o método que o DARF usa, a confirmar com o contador. A NT 007 da NFS-e usa arredondamento bancário com tolerância de R\$ 0,01, mas é outro documento e não prova a regra da Duimp |
| **Q142-8**  | O pedido de ICMS do PCCE vale só para Duimp, ou o ERP precisa guardar pedidos de DI antigas?                                                                                                                                                     | **Só Duimp.** A nota de importação mantém o formato de DI só para o que já existe                                                                                                                                      |
| **Q142-9**  | Como o ICMS da importação é pago quando o pedido é de pagamento (guia, GNRE ou débito) e isso gera título a pagar à UF? Os manuais que li descrevem o pedido e o diálogo, não o meio de pagamento                                                | **Deixar fora até você confirmar**; o desenho cobre o pedido e o diálogo                                                                                                                                               |
| **Q142-10** | Os quatro acréscimos da base de CBS e IBS (TSA, TFVS, TFFA, outros) ficam por item, digitados no ERP, com o documento MEMOCALC? A JSON pode trazê-los em campo que não está nos 374 caminhos                                                     | **Sim, por item**, e conferir na primeira JSON real                                                                                                                                                                    |
| **Q142-11** | Carregar os 26 pares fundamento → cClassTrib como provisórios, só para conferir (aviso, não bloqueio)?                                                                                                                                           | **Sim.** O Portal calcula; o ERP confere                                                                                                                                                                               |
| **Q142-12** | Posso baixar o PDF “P&R - Catálogo de Produtos” (arquivo 2024-10-04_p-r-catalogo-de-produtos.pdf, indicado nas páginas da Duimp que li; não conferi o tamanho) para desenhar a ligação do item com o catálogo?                                   | **Sim**, é a única fonte que descreve o catálogo                                                                                                                                                                       |
| **Q142-13** | A versão 0000 (elaboração) é importada e guardada, mas não alimenta nota, custo e crédito (só a versão registrada de maior número)?                                                                                                              | **Sim**                                                                                                                                                                                                                |

## 11. Limites

1. **O leiaute é o da Nota 77, Anexo I**, não o esquema da API; as páginas da API (Importador, Pagamento Centralizado, Release Paraná - RTC) não foram lidas. 2. **Os valores dos domínios não vieram** no PDF; nenhum foi inventado. 3. **PCCE:** desenhei do que li nos três manuais (2018 a 2020, os mais recentes). O detalhe **por item** da exoneração e do pagamento parcial não está mapeado: li o tipo do pedido e os valores totais, não a lista de itens. Os nomes e a lista de eventos são proposta minha. 4. **As entidades fora do leiaute** (importação, parâmetros, PCCE, acréscimos da base de CBS e IBS) são minhas, com os campos marcados com “—” na origem. 5. **Tamanhos:** li “n,m” como n dígitos no total e m casas, como na NF-e. 6. **Nada foi aplicado** ao dicionário (revisão 25) e nada foi enviado a órgão algum. Os documentos 134 a 141 também continuam sem aplicação.

*Fontes: Nota 77 Anexo I (leiaute da Duimp), três manuais do PCCE (2018, 2019, 2020), páginas da Receita Federal da Duimp (elaboração, RTC), P&R da Duimp (PDF), índice da API do Portal Único, NT 007 SE/CGNFS-e v1.0, documentos 100 a 141 do Project.*

## Anexo A. Mapa completo: caminho do leiaute → campo do dicionário

Os 262 valores do leiaute, na ordem de cada bloco. “Estrutura” é objeto ou lista sem campo próprio (as 112 estruturas não são listadas).

### Bloco 1 (Dados gerais)

| Caminho                                                                          | Obrigatório | Entidade.Campo                                                  |
|----------------------------------------------------------------------------------|-------------|-----------------------------------------------------------------|
| `identificacao.importador.tipoImportador`                                        | Sim         | `Mov_Duimp.Tipo_Importador`                                     |
| `identificacao.importador.ni`                                                    | Sim         | `Mov_Duimp.Ni_Importador`                                       |
| `identificacao.informacaoComplementar`                                           | Não         | `Mov_Duimp_Versao.Informacao_Complementar`                      |
| `carga.tipoIdentificacaoCarga`                                                   | Não         | `Mov_Duimp_Versao.Tipo_Identificacao_Carga`                     |
| `carga.identificacao`                                                            | Não         | `Mov_Duimp_Versao.Identificacao_Carga`                          |
| `carga.unidadeDeclarada.codigo`                                                  | Sim         | `Mov_Duimp_Versao.Codigo_Unidade_Rfb_Declarada`                 |
| `carga.motivoSituacaoEspecial`                                                   | Não         | `Mov_Duimp_Versao.Codigo_Motivo_Situacao_Especial`              |
| `carga.seguro.codigoMoedaNegociada`                                              | Sim         | `Mov_Duimp_Versao.ID_Moeda_Seguro`                              |
| `carga.seguro.valorMoedaNegociada`                                               | Sim         | `Mov_Duimp_Versao.Valor_Seguro_Moeda_Negociada`                 |
| `carga.frete.codigoMoedaNegociada`                                               | Sim         | `Mov_Duimp_Versao.ID_Moeda_Frete`                               |
| `carga.frete.valorMoedaNegociada`                                                | Sim         | `Mov_Duimp_Versao.Valor_Frete_Moeda_Negociada`                  |
| `carga.paisProcedencia.codigo`                                                   | Não         | `Mov_Duimp_Versao.ID_Pais_Procedencia`                          |
| `carga.multiplosConhecimentosCarga.indicadorUsoMultiplosConhecimentosCarga`      | Não         | `Mov_Duimp_Versao.Indicador_Multiplos_Conhecimentos`            |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[].tipoIdentificacaoCarga` | Não         | `Mov_Duimp_Carga_Referenciada.Tipo_Identificacao_Carga`         |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[].identificacaoCarga`     | Não         | `Mov_Duimp_Carga_Referenciada.Identificacao_Carga`              |
| `carga.indicadores.entregaFracionada`                                            | Não         | `Mov_Duimp_Versao.Indicador_Entrega_Fracionada`                 |
| `carga.indicadores.descargaDireta`                                               | Não         | `Mov_Duimp_Versao.Indicador_Descarga_Direta`                    |
| `carga.recintoEntregaMotivo`                                                     | Não         | `Mov_Duimp_Versao.Codigo_Recinto_Entrega`                       |
| `documentos.documentosInstrucao[].tipo.codigo`                                   | Sim         | `Mov_Duimp_Documento_Instrucao.Codigo_Tipo_Documento_Anexacao`  |
| `documentos.documentosInstrucao[].palavrasChave[].codigo`                        | Sim         | `Mov_Duimp_Documento_Palavra_Chave.Codigo_Palavra_Chave`        |
| `documentos.documentosInstrucao[].palavrasChave[].valor`                         | Sim         | `Mov_Duimp_Documento_Palavra_Chave.Valor_Palavra_Chave`         |
| `documentos.processos[].identificacao`                                           | Sim         | `Mov_Duimp_Processo.Identificacao_Processo`                     |
| `documentos.processos[].tipo`                                                    | Sim         | `Mov_Duimp_Processo.Tipo_Processo`                              |
| `documentos.declaracoesExportacaoEstrangeira[].numero`                           | Sim         | `Mov_Duimp_Declaracao_Exportacao_Estrangeira.Numero_Declaracao` |
| `documentos.declaracoesExportacaoEstrangeira[].faixaInicio`                      | Sim         | `Mov_Duimp_Declaracao_Exportacao_Estrangeira.Faixa_Item_Inicio` |
| `documentos.declaracoesExportacaoEstrangeira[].faixaFim`                         | Sim         | `Mov_Duimp_Declaracao_Exportacao_Estrangeira.Faixa_Item_Fim`    |

### Bloco 2 (Itens)

| Caminho                                                                                 | Obrigatório | Entidade.Campo                                                           |
|-----------------------------------------------------------------------------------------|-------------|--------------------------------------------------------------------------|
| `identificacao.numeroItem`                                                              | Sim         | `Mov_Duimp_Item.Numero_Item`                                             |
| `produto.codigo`                                                                        | Sim         | `Mov_Duimp_Item.Codigo_Produto_Catalogo`                                 |
| `produto.versao`                                                                        | Sim         | `Mov_Duimp_Item.Versao_Produto_Catalogo`                                 |
| `produto.niResponsavel`                                                                 | Sim         | `Mov_Duimp_Item.Ni_Responsavel_Produto`                                  |
| `caracterizacaoImportacao.indicador`                                                    | Sim         | `Mov_Duimp_Item.Indicador_Importacao_Terceiros`                          |
| `caracterizacaoImportacao.ni`                                                           | Não         | `Mov_Duimp_Item.Ni_Adquirente_Encomendante`                              |
| `indicadorExportadorFabricante.codigo`                                                  | Sim         | `Mov_Duimp_Item.Codigo_Relacao_Exportador_Fabricante`                    |
| `fabricante.codigo`                                                                     | Não         | `Cad_Operador_Estrangeiro.Codigo_Operador`                               |
| `fabricante.versao`                                                                     | Não         | `Cad_Operador_Estrangeiro.Versao_Operador`                               |
| `fabricante.niOperador`                                                                 | Não         | `Cad_Operador_Estrangeiro.Ni_Operador`                                   |
| `fabricante.pais.codigo`                                                                | Sim         | `Cad_Operador_Estrangeiro.ID_Pais`                                       |
| `exportador.codigo`                                                                     | Sim         | `Cad_Operador_Estrangeiro.Codigo_Operador`                               |
| `exportador.versao`                                                                     | Sim         | `Cad_Operador_Estrangeiro.Versao_Operador`                               |
| `exportador.niOperador`                                                                 | Sim         | `Cad_Operador_Estrangeiro.Ni_Operador`                                   |
| `exportador.pais.codigo`                                                                | Sim         | `Cad_Operador_Estrangeiro.ID_Pais`                                       |
| `indicadorCompradorVendedor.codigo`                                                     | Sim         | `Mov_Duimp_Item.Codigo_Vinculacao_Comprador_Vendedor`                    |
| `mercadoria.tipoAplicacao.codigo`                                                       | Sim         | `Mov_Duimp_Item.Codigo_Tipo_Aplicacao`                                   |
| `mercadoria.condicao`                                                                   | Sim         | `Mov_Duimp_Item.Condicao_Mercadoria`                                     |
| `mercadoria.unidadeComercial`                                                           | Sim         | `Mov_Duimp_Item.Unidade_Comercial`                                       |
| `mercadoria.quantidadeComercial`                                                        | Sim         | `Mov_Duimp_Item.Quantidade_Comercial`                                    |
| `mercadoria.quantidadeMedidaEstatistica`                                                | Sim         | `Mov_Duimp_Item.Quantidade_Medida_Estatistica`                           |
| `mercadoria.pesoLiquido`                                                                | Sim         | `Mov_Duimp_Item.Peso_Liquido_Kg`                                         |
| `mercadoria.moedaNegociada.codigo`                                                      | Sim         | `Mov_Duimp_Item.ID_Moeda_Negociada`                                      |
| `mercadoria.valorUnitarioMoedaNegociada`                                                | Sim         | `Mov_Duimp_Item.Valor_Unitario_Moeda_Negociada`                          |
| `mercadoria.descricao`                                                                  | Não         | `Mov_Duimp_Item.Descricao_Complementar`                                  |
| `condicaoVenda.metodoValoracao.codigo`                                                  | Sim         | `Mov_Duimp_Item.Codigo_Metodo_Valoracao`                                 |
| `condicaoVenda.incoterm.codigo`                                                         | Sim         | `Mov_Duimp_Item.Codigo_Incoterm`                                         |
| `condicaoVenda.incoterm.complemento`                                                    | Não         | `Mov_Duimp_Item.Complemento_Incoterm`                                    |
| `condicaoVenda.frete.valor`                                                             | Sim         | `Mov_Duimp_Item.Valor_Frete_Situacao_Especial_Reais`                     |
| `condicaoVenda.seguro.valor`                                                            | Sim         | `Mov_Duimp_Item.Valor_Seguro_Situacao_Especial_Reais`                    |
| `condicaoVenda.acrescimosDeducoes[].tipo`                                               | Sim         | `Mov_Duimp_Item_Acrescimo_Deducao.Tipo_Operacao`                         |
| `condicaoVenda.acrescimosDeducoes[].moeda.codigo`                                       | Sim         | `Mov_Duimp_Item_Acrescimo_Deducao.ID_Moeda`                              |
| `condicaoVenda.acrescimosDeducoes[].moeda.valor`                                        | Sim         | `Mov_Duimp_Item_Acrescimo_Deducao.Valor_Moeda_Negociada`                 |
| `condicaoVenda.acrescimosDeducoes[].denominacao.codigo`                                 | Sim         | `Mov_Duimp_Item_Acrescimo_Deducao.Codigo_Denominacao`                    |
| `lpcos[].numero`                                                                        | Sim         | `Mov_Duimp_Item_Lpco.Numero_Lpco`                                        |
| `lpcos[].justificativaUsoProcessoJudicial`                                              | Não         | `Mov_Duimp_Item_Lpco.Justificativa_Uso_Processo_Judicial`                |
| `certificadoMercosul[].tipo`                                                            | Sim         | `Mov_Duimp_Item_Certificado_Mercosul.Tipo_Certificado`                   |
| `certificadoMercosul[].numero`                                                          | Sim         | `Mov_Duimp_Item_Certificado_Mercosul.Numero_Certificado`                 |
| `certificadoMercosul[].quantidade`                                                      | Sim         | `Mov_Duimp_Item_Certificado_Mercosul.Quantidade_Estatistica`             |
| `declaracoesVinculadas[].tipo`                                                          | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Tipo_Declaracao`                    |
| `declaracoesVinculadas[].numero`                                                        | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Numero_Declaracao`                  |
| `declaracoesVinculadas[].numeroItem`                                                    | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Numero_Item_Declaracao`             |
| `declaracoesVinculadas[].chaveAcesso`                                                   | Não         | `Mov_Duimp_Item_Declaracao_Vinculada.Chave_Acesso_Duimp_Vinculada`       |
| `declaracoesVinculadas[].atributosEspecificosDI.itemProdutoDI`                          | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Item_Produto_Di`                    |
| `declaracoesVinculadas[].atributosEspecificosDI.freteInternacional`                     | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Valor_Frete_Internacional_Di`       |
| `declaracoesVinculadas[].atributosEspecificosDI.seguroInternacional`                    | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Valor_Seguro_Internacional_Di`      |
| `declaracoesVinculadas[].atributosEspecificosDI.fundamentoLegal`                        | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Codigo_Fundamento_Legal_Di`         |
| `declaracoesVinculadas[].atributosEspecificosDI.tipoCoberturaCambial`                   | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Tipo_Cobertura_Cambial_Di`          |
| `declaracoesVinculadas[].atributosEspecificosDI.recintoArmazenamento`                   | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Codigo_Recinto_Armazenamento_Di`    |
| `declaracoesVinculadas[].atributosEspecificosDI.identificacaoImportador`                | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Ni_Importador_Di`                   |
| `declaracoesVinculadas[].atributosEspecificosDI.itemNcmAssociada`                       | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Ncm_Associada_Di`                   |
| `declaracoesVinculadas[].atributosEspecificosDI.quantidadeUME`                          | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Quantidade_Ume_Di`                  |
| `declaracoesVinculadas[].atributosEspecificosDI.valorAfrmm`                             | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Valor_Afrmm_Rateado_Di`             |
| `declaracoesVinculadas[].atributosEspecificosDI.valorTum`                               | Sim         | `Mov_Duimp_Item_Declaracao_Vinculada.Valor_Tum_Rateado_Di`               |
| `dadosCambiais.coberturaCambial.codigo`                                                 | Sim         | `Mov_Duimp_Item_Cambio.Codigo_Cobertura_Cambial`                         |
| `dadosCambiais.numeroROF`                                                               | Não         | `Mov_Duimp_Item_Cambio.Numero_Rof`                                       |
| `dadosCambiais.instituicaoFinanciadora.codigo`                                          | Sim         | `Mov_Duimp_Item_Cambio.Codigo_Instituicao_Financiadora`                  |
| `dadosCambiais.valorCoberturaCambial`                                                   | Não         | `Mov_Duimp_Item_Cambio.Valor_Cobertura_Cambial`                          |
| `dadosCambiais.motivoSemCobertura.codigo`                                               | Sim         | `Mov_Duimp_Item_Cambio.Codigo_Motivo_Sem_Cobertura`                      |
| `atributosDuimp[].codigo`                                                               | Sim         | `Mov_Duimp_Item_Atributo.Codigo_Atributo`                                |
| `atributosDuimp[].valor`                                                                | Não         | `Mov_Duimp_Item_Atributo.Valor_Atributo`                                 |
| `atributosFundamentoLegalDuimp[].codigo`                                                | Sim         | `Mov_Duimp_Item_Atributo.Codigo_Atributo`                                |
| `atributosFundamentoLegalDuimp[].valor`                                                 | Não         | `Mov_Duimp_Item_Atributo.Valor_Atributo`                                 |
| `tributos[].tributo.codigo`                                                             | Sim         | `Mov_Duimp_Item_Tributo.Tipo_Tributo`                                    |
| `tributos[].regime.codigo`                                                              | Sim         | `Mov_Duimp_Item_Tributo.Codigo_Regime_Tributario`                        |
| `tributos[].fundamento.codigo`                                                          | Sim         | `Mov_Duimp_Item_Tributo.Codigo_Fundamento_Informado`                     |
| `tributos[].atributos[].codigo`                                                         | Sim         | `Mov_Duimp_Item_Atributo.Codigo_Atributo`                                |
| `tributos[].atributos[].valor`                                                          | Não         | `Mov_Duimp_Item_Atributo.Valor_Atributo`                                 |
| `utilizacaoProcesso.lpco.indicadorUsoProcesso`                                          | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Indicador_Uso_Processo_Lpco`         |
| `utilizacaoProcesso.lpco.indicadorDispensaLPCO`                                         | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Indicador_Dispensa_Lpco`             |
| `utilizacaoProcesso.drawback.indicadorUsoProcesso`                                      | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Indicador_Uso_Processo_Drawback`     |
| `utilizacaoProcesso.drawback.justificativaUsoProcesso`                                  | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Justificativa_Uso_Processo_Drawback` |
| `utilizacaoProcesso.valores.indicadorUsoProcesso`                                       | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Indicador_Uso_Processo_Valores`      |
| `utilizacaoProcesso.valores.justificativaUsoProcesso`                                   | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Justificativa_Uso_Processo_Valores`  |
| `utilizacaoProcesso.valores.valorAduaneiroInformado`                                    | Não         | `Mov_Duimp_Item_Utilizacao_Processo.Valor_Aduaneiro_Informado`           |
| `utilizacaoProcesso.valores.tributosInformados[].indicadorTributavel`                   | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Indicador_Tributavel`                 |
| `utilizacaoProcesso.valores.tributosInformados[].regimeTributario`                      | Sim         | `Mov_Duimp_Item_Utilizacao_Tributo.Codigo_Regime_Tributario`             |
| `utilizacaoProcesso.valores.tributosInformados[].baseCalculo`                           | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Base_Calculo_Reais`                   |
| `utilizacaoProcesso.valores.tributosInformados[].baseCalculoEspecifica`                 | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Base_Calculo_Especifica`              |
| `utilizacaoProcesso.valores.tributosInformados[].baseCalculoReduzida`                   | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Base_Calculo_Reduzida_Reais`          |
| `utilizacaoProcesso.valores.tributosInformados[].percentualReducaoBaseCalculo`          | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Percentual_Reducao_Base_Calculo`      |
| `utilizacaoProcesso.valores.tributosInformados[].tipoAliquota`                          | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Tipo_Aliquota`                        |
| `utilizacaoProcesso.valores.tributosInformados[].aliquotaAdValorem`                     | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Aliquota_Ad_Valorem`                  |
| `utilizacaoProcesso.valores.tributosInformados[].aliquotaEspecifica`                    | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Aliquota_Especifica`                  |
| `utilizacaoProcesso.valores.tributosInformados[].aliquotaReduzida`                      | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Aliquota_Reduzida`                    |
| `utilizacaoProcesso.valores.tributosInformados[].percentualReducaoAliquotaReduzida`     | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Percentual_Reducao_Aliquota_Reduzida` |
| `utilizacaoProcesso.valores.tributosInformados[].valorCalculado`                        | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Valor_Calculado`                      |
| `utilizacaoProcesso.valores.tributosInformados[].valorReduzir`                          | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Valor_A_Reduzir`                      |
| `utilizacaoProcesso.valores.tributosInformados[].valorDevido`                           | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Valor_Devido`                         |
| `utilizacaoProcesso.valores.tributosInformados[].valorSuspenso`                         | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Valor_Suspenso`                       |
| `utilizacaoProcesso.valores.tributosInformados[].valorRecolher`                         | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Valor_A_Recolher`                     |
| `utilizacaoProcesso.valores.tributosInformados[].percentualProporcionalidadeRegimeATUE` | Não         | `Mov_Duimp_Item_Utilizacao_Tributo.Percentual_Proporcionalidade_Atue`    |
| `localConsumo.uf`                                                                       | Sim         | `Mov_Duimp_Item.ID_Estado_Consumo`                                       |
| `localConsumo.municipio`                                                                | Sim         | `Mov_Duimp_Item.ID_Municipio_Consumo`                                    |

### Bloco 3 (Valores calculados)

| Caminho                                      | Obrigatório | Entidade.Campo                                           |
|----------------------------------------------|-------------|----------------------------------------------------------|
| `identificacao.numero`                       | Sim         | `Mov_Duimp.Numero_Duimp`                                 |
| `identificacao.versao`                       | Sim         | `Mov_Duimp_Versao.Numero_Versao`                         |
| `carga.frete.valorTotalBRL`                  | Sim         | `Mov_Duimp_Versao.Valor_Frete_Total_Reais`               |
| `carga.seguro.valorTotalBRL`                 | Sim         | `Mov_Duimp_Versao.Valor_Seguro_Total_Reais`              |
| `mercadoriaLocalEmbarque.valorTotalBRL`      | Sim         | `Mov_Duimp_Versao.Valor_Mercadoria_Local_Embarque_Reais` |
| `tributosCalculados.tipo`                    | Sim         | `Mov_Duimp_Tributo_Total.Tipo_Tributo`                   |
| `tributosCalculados.valoresBRL.calculado`    | Sim         | `Mov_Duimp_Tributo_Total.Valor_Calculado`                |
| `tributosCalculados.valoresBRL.aReduzir`     | Sim         | `Mov_Duimp_Tributo_Total.Valor_A_Reduzir`                |
| `tributosCalculados.valoresBRL.devido`       | Sim         | `Mov_Duimp_Tributo_Total.Valor_Devido`                   |
| `tributosCalculados.valoresBRL.suspenso`     | Sim         | `Mov_Duimp_Tributo_Total.Valor_Suspenso`                 |
| `tributosCalculados.valoresBRL.aRecolher`    | Sim         | `Mov_Duimp_Tributo_Total.Valor_A_Recolher`               |
| `tributosCalculados.valoresBRL.recolhido`    | Sim         | `Mov_Duimp_Tributo_Total.Valor_Recolhido`                |
| `tributosCalculados.valoresBRL.complementar` | Sim         | `Mov_Duimp_Tributo_Total.Valor_Complementar`             |
| `tributosCalculados.valoresBRL.juros`        | Sim         | `Mov_Duimp_Tributo_Total.Valor_Juros`                    |

### Bloco 4 (Valores do item)

| Caminho                                                                   | Obrigatório | Entidade.Campo                                                        |
|---------------------------------------------------------------------------|-------------|-----------------------------------------------------------------------|
| `identificacao.numero`                                                    | Não         | `Mov_Duimp.Numero_Duimp`                                              |
| `identificacao.versao`                                                    | Não         | `Mov_Duimp_Versao.Numero_Versao`                                      |
| `identificacao.numeroItem`                                                | Não         | `Mov_Duimp_Item.Numero_Item`                                          |
| `condicaoVenda.valorBRL`                                                  | Não         | `Mov_Duimp_Item_Valor.Valor_Condicao_Venda_Reais`                     |
| `frete.valorBRL`                                                          | Não         | `Mov_Duimp_Item_Valor.Valor_Frete_Reais`                              |
| `seguro.valorBRL`                                                         | Não         | `Mov_Duimp_Item_Valor.Valor_Seguro_Reais`                             |
| `acrescimosDeducoes[*].tipo`                                              | Sim         | `Mov_Duimp_Item_Acrescimo_Deducao.Tipo_Operacao`                      |
| `acrescimosDeducoes[*].denominacao.codigo`                                | Sim         | `Mov_Duimp_Item_Acrescimo_Deducao.Codigo_Denominacao`                 |
| `acrescimosDeducoes[*].valorBRL`                                          | Não         | `Mov_Duimp_Item_Acrescimo_Deducao.Valor_Reais`                        |
| `mercadoria.valorLocalEmbarqueBRL`                                        | Não         | `Mov_Duimp_Item_Valor.Valor_Local_Embarque_Reais`                     |
| `mercadoria.valorAduaneiroBRL`                                            | Não         | `Mov_Duimp_Item_Valor.Valor_Aduaneiro_Reais`                          |
| `mercadoria.taxaUtilizacao`                                               | Não         | `Mov_Duimp_Item_Valor.Valor_Taxa_Utilizacao_Rateada`                  |
| `mercadoria.afrmm`                                                        | Não         | `Mov_Duimp_Item_Valor.Valor_Afrmm_Rateado`                            |
| `mercadoria.tum`                                                          | Não         | `Mov_Duimp_Item_Valor.Valor_Tum_Rateado`                              |
| `tributosCalculados[*].tipo`                                              | Não         | `Mov_Duimp_Item_Tributo.Tipo_Tributo`                                 |
| `tributosCalculados[*].valoresBRL.calculado`                              | Não         | `Mov_Duimp_Item_Tributo.Valor_Calculado`                              |
| `tributosCalculados[*].valoresBRL.aReduzir`                               | Não         | `Mov_Duimp_Item_Tributo.Valor_A_Reduzir`                              |
| `tributosCalculados[*].valoresBRL.devido`                                 | Não         | `Mov_Duimp_Item_Tributo.Valor_Devido`                                 |
| `tributosCalculados[*].valoresBRL.suspenso`                               | Não         | `Mov_Duimp_Item_Tributo.Valor_Suspenso`                               |
| `tributosCalculados[*].valoresBRL.aRecolher`                              | Não         | `Mov_Duimp_Item_Tributo.Valor_A_Recolher`                             |
| `tributosCalculados[*].valoresBRL.originalDevido`                         | Não         | `Mov_Duimp_Item_Tributo.Valor_Original_Devido`                        |
| `tributosCalculados[*].valoresBRL.calculadoPagProporcional`               | Não         | `Mov_Duimp_Item_Tributo.Valor_Calculado_Pagamento_Proporcional`       |
| `tributosCalculados[*].memoriaCalculo.codigoFundamentoLegalNormal`        | Não         | `Mov_Duimp_Item_Tributo_Memoria.Codigo_Fundamento_Normal`             |
| `tributosCalculados[*].memoriaCalculo.baseCalculoBRL`                     | Não         | `Mov_Duimp_Item_Tributo_Memoria.Base_Calculo_Reais`                   |
| `tributosCalculados[*].memoriaCalculo.baseCalculoEspecificaBRL`           | Não         | `Mov_Duimp_Item_Tributo_Memoria.Base_Calculo_Especifica_Reais`        |
| `tributosCalculados[*].memoriaCalculo.baseCalculoReduzidaBRL`             | Não         | `Mov_Duimp_Item_Tributo_Memoria.Base_Calculo_Reduzida_Reais`          |
| `tributosCalculados[*].memoriaCalculo.percentualReducaoBaseCalculo`       | Não         | `Mov_Duimp_Item_Tributo_Memoria.Percentual_Reducao_Base_Calculo`      |
| `tributosCalculados[*].memoriaCalculo.tipoAliquota`                       | Não         | `Mov_Duimp_Item_Tributo_Memoria.Tipo_Aliquota`                        |
| `tributosCalculados[*].memoriaCalculo.percentualReducaoAliquotaReduzida`  | Não         | `Mov_Duimp_Item_Tributo_Memoria.Percentual_Reducao_Aliquota_Reduzida` |
| `tributosCalculados[*].memoriaCalculo.valorAliquota`                      | Não         | `Mov_Duimp_Item_Tributo_Memoria.Valor_Aliquota`                       |
| `tributosCalculados[*].memoriaCalculo.valorAliquotaEspecifica`            | Não         | `Mov_Duimp_Item_Tributo_Memoria.Valor_Aliquota_Especifica`            |
| `tributosCalculados[*].memoriaCalculo.valorAliquotaReduzida`              | Não         | `Mov_Duimp_Item_Tributo_Memoria.Valor_Aliquota_Reduzida`              |
| `tributosCalculados[*].memoriaCalculo.normal`                             | Não         | `Mov_Duimp_Item_Tributo_Memoria.Valor_Normal_Reais`                   |
| `tributosCalculados[*].memoriaCalculo.tributado`                          | Não         | `Mov_Duimp_Item_Tributo_Memoria.Indicador_Tributado`                  |
| `tributosCalculados[*].memoriaCalculo.percentualPagamento`                | Não         | `Mov_Duimp_Item_Tributo_Memoria.Percentual_Pagamento`                 |
| `tributosCalculados[*].memoriaCalculo.valorMonofasicoPadrao`              | Não         | `Mov_Duimp_Item_Tributo_Memoria.Valor_Monofasico_Padrao`              |
| `tributosCalculados[*].memoriaCalculo.quantidadeRetencao`                 | Não         | `Mov_Duimp_Item_Tributo_Memoria.Quantidade_Retencao`                  |
| `tributosCalculados[*].memoriaCalculo.aliquotaRetencao`                   | Não         | `Mov_Duimp_Item_Tributo_Memoria.Aliquota_Retencao`                    |
| `tributosCalculados[*].memoriaCalculo.valorRetencao`                      | Não         | `Mov_Duimp_Item_Tributo_Memoria.Valor_Retencao_Reais`                 |
| `tributosCalculados[*].memoriaCalculo.percentualBiocombustiveis`          | Não         | `Mov_Duimp_Item_Tributo_Memoria.Percentual_Biocombustiveis`           |
| `tributosCalculados[*].memoriaCalculo.fundamentosAplicados[*].cclassTrib` | Não         | `Mov_Duimp_Item_Tributo_Fundamento.Codigo_Cclasstrib`                 |
| `tributosCalculados[*].memoriaCalculo.fundamentosAplicados[*].regime`     | Não         | `Mov_Duimp_Item_Tributo_Fundamento.Codigo_Regime`                     |
| `tributosCalculados[*].memoriaCalculo.fundamentosAplicados[*].fundamento` | Sim         | `Mov_Duimp_Item_Tributo_Fundamento.Codigo_Fundamento`                 |
| `tributosCalculados[*].memoriaCalculo.fundamentosAplicados[*].tipoUso`    | Não         | `Mov_Duimp_Item_Tributo_Fundamento.Tipo_Uso`                          |
| `tributosCalculados[*].memoriaCalculo.fundamentosAplicados[*].cst`        | Não         | `Mov_Duimp_Item_Tributo_Fundamento.Codigo_Cst`                        |

### Bloco 5 (Consulta)

| Caminho                                                                                       | Obrigatório | Entidade.Campo                                                  |
|-----------------------------------------------------------------------------------------------|-------------|-----------------------------------------------------------------|
| `utilizacaoProcesso.valores.tributosProcesso[*].tributo`                                      | Sim         | `Mov_Duimp_Processo_Tributo.Tipo_Tributo`                       |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorCalculado`                               | Não         | `Mov_Duimp_Processo_Tributo.Valor_Calculado_Processo`           |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorReduzir`                                 | Não         | `Mov_Duimp_Processo_Tributo.Valor_A_Reduzir_Processo`           |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorDevido`                                  | Não         | `Mov_Duimp_Processo_Tributo.Valor_Devido_Processo`              |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorSuspenso`                                | Não         | `Mov_Duimp_Processo_Tributo.Valor_Suspenso_Processo`            |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorRecolher`                                | Não         | `Mov_Duimp_Processo_Tributo.Valor_A_Recolher_Processo`          |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorRecolhido`                               | Não         | `Mov_Duimp_Processo_Tributo.Valor_Recolhido_Processo`           |
| `utilizacaoProcesso.valores.tributosProcesso[*].valorComplementar`                            | Não         | `Mov_Duimp_Processo_Tributo.Valor_Complementar_Processo`        |
| `utilizacaoProcesso.indicadorUsoProcesso`                                                     | Não         | `Mov_Duimp_Versao.Indicador_Uso_Processo`                       |
| `identificacao.numero`                                                                        | Não         | `Mov_Duimp.Numero_Duimp`                                        |
| `identificacao.versao`                                                                        | Não         | `Mov_Duimp_Versao.Numero_Versao`                                |
| `identificacao.importador.tipoImportador`                                                     | Sim         | `Mov_Duimp.Tipo_Importador`                                     |
| `identificacao.importador.ni`                                                                 | Sim         | `Mov_Duimp.Ni_Importador`                                       |
| `identificacao.dataRegistro`                                                                  | Não         | `Mov_Duimp_Versao.Data_Hora_Registro`                           |
| `identificacao.responsavelRegistroNumero`                                                     | Não         | `Mov_Duimp_Versao.Cpf_Responsavel_Registro`                     |
| `identificacao.informacaoComplementar`                                                        | Não         | `Mov_Duimp_Versao.Informacao_Complementar`                      |
| `situacao.situacaoDuimp`                                                                      | Não         | `Mov_Duimp_Situacao.Situacao_Duimp`                             |
| `situacao.situacaoAnaliseRetificacao`                                                         | Não         | `Mov_Duimp_Situacao.Situacao_Analise_Retificacao`               |
| `situacao.situacaoLicenciamento`                                                              | Não         | `Mov_Duimp_Situacao.Situacao_Licenciamento`                     |
| `situacao.controleCarga`                                                                      | Não         | `Mov_Duimp_Situacao.Controle_Carga`                             |
| `situacao.situacaoConferenciaAduaneira[*].siglaOrgao`                                         | Não         | `Mov_Duimp_Conferencia.Sigla_Orgao`                             |
| `situacao.situacaoConferenciaAduaneira[*].situacao`                                           | Não         | `Mov_Duimp_Conferencia.Situacao_Conferencia`                    |
| `situacao.situacaoConferenciaAduaneira[*].indicadorAutorizacaoEntrega`                        | Não         | `Mov_Duimp_Conferencia.Indicador_Autorizacao_Entrega`           |
| `situacao.situacaoConferenciaAduaneira[*].indicadorDesembaracoDecisaoJudicial`                | Não         | `Mov_Duimp_Conferencia.Indicador_Desembaraco_Decisao_Judicial`  |
| `situacao.situacaoConferenciaAnuente[*].siglaOrgao`                                           | Não         | `Mov_Duimp_Conferencia.Sigla_Orgao`                             |
| `situacao.situacaoConferenciaAnuente[*].situacao`                                             | Não         | `Mov_Duimp_Conferencia.Situacao_Conferencia`                    |
| `situacao.situacaoConferenciaAnuente[*].indicadorAutorizacaoProsseguimentoConferenciaAnuente` | Não         | `Mov_Duimp_Conferencia.Indicador_Autorizacao_Prosseguimento`    |
| `situacao.situacaoConferenciaAnuente[*].indicadorConclusaoDecisaoJudicial`                    | Não         | `Mov_Duimp_Conferencia.Indicador_Conclusao_Decisao_Judicial`    |
| `equipesTrabalho[*].siglaOrgao`                                                               | Não         | `Mov_Duimp_Equipe_Trabalho.Sigla_Orgao`                         |
| `equipesTrabalho[*].codigo`                                                                   | Não         | `Mov_Duimp_Equipe_Trabalho.Codigo_Equipe`                       |
| `equipesTrabalho[*].descricao`                                                                | Não         | `Mov_Duimp_Equipe_Trabalho.Descricao_Equipe`                    |
| `resultadoAnaliseRisco.canalConsolidado`                                                      | Não         | `Mov_Duimp_Situacao.Canal_Consolidado`                          |
| `resultadoAnaliseRisco.resultadoRFB[*].orgao`                                                 | Não         | `Mov_Duimp_Resultado_Analise_Risco.Sigla_Orgao`                 |
| `resultadoAnaliseRisco.resultadoRFB[*].resultado`                                             | Não         | `Mov_Duimp_Resultado_Analise_Risco.Resultado`                   |
| `resultadoAnaliseRisco.resultadoAnuente[*].orgao`                                             | Não         | `Mov_Duimp_Resultado_Analise_Risco.Sigla_Orgao`                 |
| `resultadoAnaliseRisco.resultadoAnuente[*].resultado`                                         | Não         | `Mov_Duimp_Resultado_Analise_Risco.Resultado`                   |
| `carga.unidadeDeclarada.codigo`                                                               | Sim         | `Mov_Duimp_Versao.Codigo_Unidade_Rfb_Declarada`                 |
| `carga.tipoIdentificacaoCarga`                                                                | Não         | `Mov_Duimp_Versao.Tipo_Identificacao_Carga`                     |
| `carga.identificacao`                                                                         | Não         | `Mov_Duimp_Versao.Identificacao_Carga`                          |
| `carga.seguro.codigoMoedaNegociada`                                                           | Não         | `Mov_Duimp_Versao.ID_Moeda_Seguro`                              |
| `carga.seguro.valorMoedaNegociada`                                                            | Não         | `Mov_Duimp_Versao.Valor_Seguro_Moeda_Negociada`                 |
| `carga.frete.codigoMoedaNegociada`                                                            | Não         | `Mov_Duimp_Versao.ID_Moeda_Frete`                               |
| `carga.frete.valorMoedaNegociada`                                                             | Não         | `Mov_Duimp_Versao.Valor_Frete_Moeda_Negociada`                  |
| `carga.paisProcedencia.codigo`                                                                | Sim         | `Mov_Duimp_Versao.ID_Pais_Procedencia`                          |
| `carga.motivoSituacaoEspecial.codigo`                                                         | Não         | `Mov_Duimp_Versao.Codigo_Motivo_Situacao_Especial`              |
| `carga.multiplosConhecimentosCarga.indicadorUsoMultiplosConhecimentosCarga`                   | Não         | `Mov_Duimp_Versao.Indicador_Multiplos_Conhecimentos`            |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].tipoIdentificacaoCarga`             | Não         | `Mov_Duimp_Carga_Referenciada.Tipo_Identificacao_Carga`         |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].identificacaoCarga`                 | Não         | `Mov_Duimp_Carga_Referenciada.Identificacao_Carga`              |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].freteTotalMoeda`                    | Não         | `Mov_Duimp_Carga_Referenciada.ID_Moeda_Frete`                   |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].freteTotalValor`                    | Não         | `Mov_Duimp_Carga_Referenciada.Valor_Frete_Total_Moeda`          |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].freteValorReal`                     | Não         | `Mov_Duimp_Carga_Referenciada.Valor_Frete_Reais`                |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].dadosAfrmmTum.valorDevido`          | Não         | `Mov_Duimp_Carga_Referenciada.Valor_Afrmm_Devido`               |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].dadosAfrmmTum.valorPago`            | Não         | `Mov_Duimp_Carga_Referenciada.Valor_Afrmm_Pago`                 |
| `carga.multiplosConhecimentosCarga.cargasReferenciadas[*].dadosAfrmmTum.quitado`              | Não         | `Mov_Duimp_Carga_Referenciada.Indicador_Afrmm_Quitado`          |
| `carga.consolidada.freteCargaMoeda`                                                           | Não         | `Mov_Duimp_Versao.Frete_Consolidado_Moeda`                      |
| `carga.consolidada.freteCargaValor`                                                           | Não         | `Mov_Duimp_Versao.Valor_Frete_Consolidado`                      |
| `carga.consolidada.freteCargaValorReal`                                                       | Não         | `Mov_Duimp_Versao.Valor_Frete_Consolidado_Reais`                |
| `carga.indicadores.entregaFracionada`                                                         | Não         | `Mov_Duimp_Versao.Indicador_Entrega_Fracionada`                 |
| `carga.indicadores.descargaDireta`                                                            | Não         | `Mov_Duimp_Versao.Indicador_Descarga_Direta`                    |
| `carga.recintoEntrega`                                                                        | Não         | `Mov_Duimp_Versao.Codigo_Recinto_Entrega`                       |
| `carga.tipoRecintoEntrega`                                                                    | Não         | `Mov_Duimp_Versao.Tipo_Recinto_Entrega`                         |
| `documentos.documentosInstrucao[*].tipo.codigo`                                               | Sim         | `Mov_Duimp_Documento_Instrucao.Codigo_Tipo_Documento_Anexacao`  |
| `documentos.documentosInstrucao[*].palavrasChave[*].codigo`                                   | Sim         | `Mov_Duimp_Documento_Palavra_Chave.Codigo_Palavra_Chave`        |
| `documentos.documentosInstrucao[*].palavrasChave[*].valor`                                    | Sim         | `Mov_Duimp_Documento_Palavra_Chave.Valor_Palavra_Chave`         |
| `documentos.processos[*].identificacao`                                                       | Sim         | `Mov_Duimp_Processo.Identificacao_Processo`                     |
| `documentos.processos[*].tipo`                                                                | Sim         | `Mov_Duimp_Processo.Tipo_Processo`                              |
| `documentos.declaracoesExportacaoEstrangeira[*].numero`                                       | Sim         | `Mov_Duimp_Declaracao_Exportacao_Estrangeira.Numero_Declaracao` |
| `documentos.declaracoesExportacaoEstrangeira[*].faixaInicio`                                  | Sim         | `Mov_Duimp_Declaracao_Exportacao_Estrangeira.Faixa_Item_Inicio` |
| `documentos.declaracoesExportacaoEstrangeira[*].faixaFim`                                     | Sim         | `Mov_Duimp_Declaracao_Exportacao_Estrangeira.Faixa_Item_Fim`    |
| `documentos.dossies[*].numero`                                                                | Não         | `Mov_Duimp_Dossie.Numero_Dossie`                                |
| `tributos.mercadoria.valorTotalLocalEmbarqueBRL`                                              | Não         | `Mov_Duimp_Versao.Valor_Mercadoria_Local_Embarque_Reais`        |
| `tributos.mercadoria.valorTotalLocalEmbarqueUSD`                                              | Não         | `Mov_Duimp_Versao.Valor_Mercadoria_Local_Embarque_Dolar`        |
| `tratamentoAdministrativo.resultadoProcessamentoTA.dataProcessamento`                         | Não         | `Mov_Duimp_Situacao.Data_Hora_Processamento_Ta`                 |
| `tratamentoAdministrativo.resultadoProcessamentoTA.resultadoConsolidadoTA`                    | Não         | `Mov_Duimp_Situacao.Resultado_Tratamento_Administrativo`        |
| `tratamentoAdministrativo.itensTratamentoAdministrativo[*].numeroItemDuimp`                   | Não         | `Mov_Duimp_Tratamento_Administrativo_Item.Numero_Item_Duimp`    |
| `tratamentoAdministrativo.itensTratamentoAdministrativo[*].tipoTratamento`                    | Não         | `Mov_Duimp_Tratamento_Administrativo_Item.Tipo_Tratamento`      |
| `tratamentoAdministrativo.itensTratamentoAdministrativo[*].descricao`                         | Não         | `Mov_Duimp_Tratamento_Administrativo_Item.Descricao`            |
| `tratamentoAdministrativo.itensTratamentoAdministrativo[*].orgao`                             | Não         | `Mov_Duimp_Tratamento_Administrativo_Item.Sigla_Orgao`          |
| `tratamentoAdministrativo.itensTratamentoAdministrativo[*].lpco`                              | Não         | `Mov_Duimp_Tratamento_Administrativo_Item.Numero_Lpco`          |
| `tratamentoAdministrativo.itensTratamentoAdministrativo[*].observacoes`                       | Não         | `Mov_Duimp_Tratamento_Administrativo_Item.Observacoes`          |
| `quantidadeItens`                                                                             | Não         | `Mov_Duimp_Versao.Quantidade_Itens_Informada`                   |
| `itens[*].indice`                                                                             | Não         | **não guardado** (link técnico)                                 |
| `itens[*].link`                                                                               | Não         | **não guardado** (link técnico)                                 |

