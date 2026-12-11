# MO-07 Motor de Cadastros e Tabelas Oficiais (carga e atualização das tabelas oficiais, CNPJ alfanumérico, Integra Contador, NCM, NBS e tabelas do Portal da NF-e): destino MO-07

*Mlegate · ERP · 07/12/2026 · versão 9*

*Versão 9 (07/12/2026): você escreveu **«proximo»** (D-N816). **Só corrigi** duas frases da seção 4: a **Q-N7-1** e a **Q-N7-2** **já estão no documento 38** (seção 1.65). **Nada mais mudou** neste destino e nada foi aplicado ao dicionário (revisão 74).*

*Versão 8 (07/12/2026): você escreveu **«proximos motores»** e, ao medir o **MO-12** e o **MO-13**, achei um erro de atribuição **no texto da seção 3.1 deste destino**: ele dizia que as entidades do Simples, do MEI, da DCTFWeb e do MIT eram «do MO-08 e do MO-10»; **são do MO-12 e do MO-13** (e a de apuração por item, do MO-05). **Corrigi só o texto; a contagem do MO-07 não muda** (essas entidades já estavam fora dela).*

*Versão 7 (07/12/2026): você escreveu «consolidar» e a **linha do modelo DIR entrou na carga (revisão 74, só carga; documento 293, D-N805)**: a `Descricao` passou a «Declaração de Importação de Remessa (DIR)» e a descrição **deixa de ser provisória**, com a Q221-5, o ato nº 12/2026 e a Nota nº 78 citados no motivo. **O tipo do modelo e a marca de motor de emissão seguem leitura minha.** Pasta **`Carga74`** (um arquivo, que substitui o de mesmo nome da Carga45). **Nenhuma entidade nem campo mudou** (1.326, 15.692 e 3.983); **o desenho do motor não mudou.** Com você no MO-07 seguem a Q-N7-1 e a Q-N7-2.*

*Versão 6 (07/12/2026): você colou um texto sobre o **«código do atributo» na DIR** (D-N800), com ligações a um blog (smartcomex.io), a um artigo do LinkedIn, à página do Siscomex sobre atributos no Novo Processo de Importação (NPI) e à API do CADA. **O que o texto diz:** são **dois campos da mercadoria**: o **cClassTrib** (6 dígitos, enquadramento para IBS e CBS) e o **código do atributo do produto**, no padrão `ATT_` mais números (exemplo `ATT_1234`), exigido quando a NCM tem características pedidas por órgãos anuentes (Anvisa, Mapa); para achar o código, consultar a **tabela oficial de cClassTrib** e, nos atributos, o **Cadastro de Atributos** do Portal Único ou o `Atributos DIR.zip` «na área logada do Siscomex Remessa», pela NCM do item. **O que consegui conferir:** o **cClassTrib** é obrigatório por mercadoria no esquema do Anexo I e vale o que o IT 2025.002 define (seção 2.7). **O que não confere ou não consegui conferir:** **(1)** o esquema do Anexo I **não tem campo chamado «atributo» nem padrão `ATT_`**; tem **`codElementoNcm`** (opcional) e **`tratamentoAdm`** (opcional), e **não sei se um deles é o atributo**; **(2)** a página do Siscomex sobre atributos no NPI que abri (gov.br) **só mostra um índice de seções recolhidas, sem o padrão `ATT_` nem a DIR**; **(3)** a CADA que li **não cita `ATT_`**; **(4)** não abri o blog nem o LinkedIn (o navegador pede autorização para o site e são fontes de terceiros). **Tratamento:** fica como **informação não confirmada**; **a fonte é o `Atributos DIR.zip` e o `TiposSimples.xsd`**, que ainda não vieram. **Sem pergunta nova**; dicionário **inalterado**.*

*Versão 5 (07/12/2026): você mandou o link da API **Cadastro de Atributos (CADA)** do Portal Único (`docs.portalunico.siscomex.gov.br/api/cada/`; lida só a **introdução, a lista de serviços e os nomes dos modelos**) (D-N799). **O que é:** o CADA define a estrutura dos **atributos que os órgãos anuentes configuram** para as declarações de comércio exterior, ligados a **código NCM** (objetivos «Produto», «Tratamento Administrativo» e «DUIMP»), a **Fundamento Legal** («Fundamento Legal da DUIMP») ou a **modelo de LPCO** (esses vínculos vêm da API de Tratamento Administrativo e LPCO). **Download** da relação completa, **por NCM** e **por Fundamento Legal**, em **XML ou JSON compactado em ZIP**, **atualizada todos os dias à meia-noite**, para qualquer data de referência, com **versão** no arquivo e **histórico de versões em HTML**; **consultas** em JSON (até 100 atributos por chamada). Ambientes: validação `val.portalunico.siscomex.gov.br/cadatributos/api` e produção `portalunico.siscomex.gov.br/cadatributos/api`. **Não é o «Atributos DIR»** do Anexo I da Nota nº 78 (aquele é o layout da DIR, seção 2.7); **não confirmo** que haja ligação entre os dois. **Leitura minha:** é **tabela oficial com versão diária**, do tipo que `Cad_Tabela_Oficial` e `Mov_Carga_Tabela_Oficial` já guardam (versão, hash e vigência), e **alimenta o DUIMP** (o dicionário tem `Mov_Duimp_Item_Atributo` e `Cad_Produto_Catalogo_Atributo`, mas **não achei, pelo nome, entidade para a definição do atributo por NCM**). **Não li** os campos dos modelos nem baixei nenhum arquivo. **Sem pergunta nova**; só vira desenho se o ERP for preencher DUIMP (ver o destino que trata a DUIMP). Dicionário **inalterado**.*

*Versão 4 (07/12/2026): você anexou os dois PDFs, e **li a Nota Copad/Coana/Suana/RFB nº 78/2026 (3 páginas) e o Anexo I (13 páginas, a lista de campos e o esquema XML `LoteDeclaracao`)**. **Resultado (seção 2.7):** a **DIR é apresentada pela empresa de courier ou pelos Correios (ECT)**, como **declarante** (o esquema pede o CNPJ dela), **em lote**; ela leva remessa, remetente, destinatário e mercadorias (NCM e **cClassTrib** por item) e os **valores provisionados de II, ICMS, CBS, IBS municipal e IBS estadual**. **Isso corrige a minha dúvida da versão 3** (quem assina): **não é o importador**. O destinatário (CNPJ, CPF ou passaporte) aparece só como dado. **Limite:** o Anexo I cita o arquivo `Atributos DIR.zip` e o `../TiposSimples.xsd`, que **não vieram**; faltam tamanhos, domínios e obrigatoriedades de cada campo. **A pergunta Q-N7-2 fica mais estreita** (seção 4). Dicionário **inalterado** (D-N798).*

*Versão 3 (07/12/2026): você mandou o **Ato Técnico Conjunto Suana/CGIBS nº 12, de 10/11/2026** (DOU de 12/11/2026), que dá o nome por norma, «Declaração de Importação de Remessa – DIR», para a CBS e o IBS, e aprova o layout DIR v1.0, a Nota nº 78 e o Anexo I; depois, a API «Remessas Internacionais – Recepção» do Portal Único (a DIR vai em lote: `registro-lote-dir` e `retificacao-lote-dir`; só li a introdução, os serviços e os nomes dos esquemas) e a página da Receita sobre o Siscomex Remessa (acesso restrito a Receita, órgãos fiscalizadores, Correios e courier; **obrigatoriedade da DIR a partir de outubro de 2026**; manual de integração só com a Receita) (D-N797). **Ponto a conferir:** o dicionário tem `dire` em `Tipo_Declaracao` (D-N599, da NT da NF-e) e **não confirmo que DIRE e DIR sejam a mesma declaração**.*

*Versão 2 (07/12/2026): você respondeu à **Q221-5**: «DIR é Declaração de Importação de Remessa» (D-N796). **Confirma a minha leitura**: a descrição do modelo DIR em `Cad_Modelo_Documento_Fiscal` deixa de ser provisória; **a marca `provisorio` sai da linha na próxima consolidação** (é carga, não estrutura; nada foi aplicado ao dicionário). **Resta uma pergunta com você: a Q-N7-1.** Não verifiquei em norma o nome por extenso (o IT 2025.002 v1.71 só traz a sigla).*

*Este destino tem **1 volume**: as seções 1 a 4 e o texto inteiro dos **5 documentos** (cerca de 169 KB das origens, abaixo do limite de 300 KB por volume, Q289-9).*

# 1. Resumo

É o **motor que traz para dentro do ERP as tabelas que os órgãos oficiais publicam**, com versão, vigência e conferência, e que guarda os cadastros gerais que todos os outros motores consultam. Dos cinco documentos: **(1)** a **leitura das 86 tabelas externas do SPED** (EFD-Contribuições e EFD ICMS/IPI) e o desenho da carga, da vigência e da rotina de atualização (43); **(2)** o **CNPJ alfanumérico** e a regra de matriz (50); **(3)** a **API Integra Contador do Serpro**: catálogo de serviços, autor do pedido e registro das chamadas (57); **(4)** a **carga da NCM e da NBS** e a leitura da IT 2025.002 v1.70 (220); e **(5)** as **tabelas do Portal da NF-e e da Receita**, a NT 2023.01 dos combustíveis e os atos da NBS (221). **Os cinco documentos são de outubro e novembro de 2026 e as decisões deles já estão no dicionário** (seção 3.2); o que ainda está em aberto é pouco e está na seção 4.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 32 (carga e atualização das tabelas oficiais; consulta cadastral externa): **parcial, 70%** (desenho 85, regras 65, código 60), e **parte do nº 1** (cadastro único), segundo o documento 246. A pendência que o 246 traz para o nº 32 é a **P-18 (Integra Contador)** e **«68 entidades ainda sem a carga inicial completa»**. Os percentuais **não foram recalculados** por esta reunião |
| **Origens** | **5 documentos inteiros**: 43, 50, 57, 220 e 221 (cerca de 170 KB). O 43 e o 57 têm **mais de uma revisão no mesmo texto**; o 220 e o 221 trazem no topo o aviso «Situação em 16/11/2026: aprovado e consolidado na revisão 45». **O documento 44** (EFD-Contribuições, Guia Prático) **não é daqui**: fica no MO-11 |
| **No dicionário** | **Aplicado.** O documento 43 entrou na **revisão 3**, o 50 e o 57 na **revisão 5** e o 220 e o 221 na **revisão 45** (seção 3.2); a seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao motor** | **58**, com **693 campos** e **116 chaves estrangeiras** (medido na revisão 73; seção 3.1). Mais **o que fica de fora** da contagem, de outros destinos (3.1) |
| **Perguntas em aberto para você** | A **Q-N7-1** (levar ao documento 188 as dúvidas do documento 43 que não estão lá) e a **Q-N7-2** (a DIR: algum cliente é courier, Correios ou ECE?; sem bloqueio), seção 4. A **Q221-5** (o que é o modelo DIR) foi **respondida** em 07/12/2026 (D-N796). As decisões dos cinco documentos foram **todas respondidas** (D-N73 a D-N80 e D-N90 pela recomendação, na revisão 3) |
| **Perguntas à equipe** | **P43-04** (as tabelas por UF e as demais tabelas do Guia da EFD ICMS/IPI), **P43-03** (descrição e NCM do CEST), **P43-06** (países: Bacen, ISO e Siscomex) e **P43-07** (município 5101837), **sem bloqueio** |
| **Perguntas para o contador** | Só no documento 188: **C23 a C28** (documento 43: indicadores do Contribuições, prorrogação de 2020, fim da EFD-Contribuições, CSOSN 300, 400 e 500, decadência e feriados) e **C358 e C359** (documento 221: `620003` e o `indComb` da tabela de CFOP) |
| **Decisões** | Documento 14: **D-N73 a D-N80** e **D-N90** (43), **D-N117** (50), **D-N134 a D-N139** (57), **D-N588** e **D-N589** (220 e 221: Q220-1, Q220-5 e Q221-1 a Q221-13) |
| **O que não está pronto** | A **carga inicial** das 86 tabelas e dos catálogos (o dicionário e o desenho estão prontos; os **dados** estão em arquivos de carga e **não foram carregados num banco**); o **Catálogo de Serviços oficial** e o **Swagger** do Integra Contador (hoje **14 serviços provisórios**); os campos `pRedAdRem` e `motRedAdRem`; as **marcas de modelo** do cClassTrib (2.941, esperam os modelos); a **carga** da lista de serviços da LC 116; e as **dúvidas do documento 43 que não foram ao 188** (seção 4) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo, das regras, das decisões e das perguntas (li as seções 1 a 3, 10 a 13 do 43, o 50 inteiro, as seções 1 a 12 do 57 e o 220 e o 221 inteiros, **sem reler as tabelas linha a linha**). **Vale o texto das origens** (volume 1) e, onde houve resposta sua depois, o documento 14.*

## 2.1 O princípio que liga os cinco documentos

**Toda tabela oficial entra pelo mesmo mecanismo**, e **nenhuma tabela ganha estrutura própria só para guardar código e descrição.** Cada tabela é **uma entrada em `Cad_Tabela_Oficial`** e **cada carga é uma linha de `Mov_Carga_Tabela_Oficial`** (versão publicada, hash, codificação, contagens de incluídos, alterados e encerrados). **A lista curta** (código, descrição e vigência) **vira um domínio de `Cad_Classe_Sistema`**, **o catálogo que já existe recebe as linhas**, e **só há entidade nova onde há atributo, relação ou hierarquia**. **A regra legal é parâmetro com vigência**, tirada do início e do fim de cada linha da fonte, **nunca código fixo**, e o que veio de leitura minha entra com `Situacao_Dado = provisorio` até o contador validar. **Nenhuma linha é apagada**: o fim da vigência vira `Vigencia_Fim` e a linha continua valendo para o que já foi emitido e para a retificação.

## 2.2 As 86 tabelas externas do SPED (documento 43)

**O que a leitura achou.** Os 86 arquivos (76 da EFD-Contribuições e 10 da EFD ICMS/IPI) têm **30.469 linhas, 20.207 vigentes em 06/10/2026**. As 86 tabelas se dividem em **6 já cobertas, 20 que carregam em catálogo que já existe, 13 que viram entrada em tabela genérica, 40 que pedem entidade nova e 7 ignoradas** (obsoletas, duplicadas ou vazias). **O caminho híbrido venceu** a entidade genérica (`Cad_Efd_Tabela_Externa`, que repetiria `Cad_Tabela_Oficial` e `Cad_Classe_Sistema`) e as 86 entidades (48 das 86 têm só código, descrição e as duas datas): **14 domínios novos em `Cad_Classe_Sistema`, 11 entidades novas e 13 alterações pequenas** (D-N73, D-N74 e D-N79).

**Os cinco achados que pesaram:** **(1)** CFOP e municípios vêm em **duas versões**, uma em cada SPED, e **a do ICMS/IPI é a mais nova** (CFOP versão 14 contra 9; municípios 20 contra 10): **carrega-se só a do ICMS/IPI** (D-N76). **(2)** A **identidade da natureza da receita não fecha** com o código de 3 dígitos (93 dos 574 códigos repetem e há 307 códigos de 6 dígitos de bebidas frias): **a identidade passa a ser grupo mais código** (D-N75). **(3)** O **CST do ICMS do arquivo tem 3 dígitos (origem mais CST) e colide com o CSOSN** 300, 400 e 500: **separar origem e CST** (D-N78; pergunta C26 ao contador). **(4)** A **data limite de entrega da EFD-Contribuições** tem 150 competências e **a regra dos dez dias úteis acerta 147**; o `DT_FIM` de cada linha é o **horizonte de decadência** (31/12 do quinto ano depois do ano do prazo), **não o fim do prazo** (D-N77). **(5)** **Dois arquivos pareciam atrasados**: sem competência de entrega depois de 06/2026 e o óleo diesel por unidade (código 102) sem linha vigente depois de 31/05/2026.

**A revisão 2 do documento 43 (11/10/2026), com o Guia Prático v1.35 e 36 tabelas do Portal,** **corrigiu o que o documento deduzia do conteúdo** e **vale onde conflita com o corpo** (o aviso do topo lista as seções afetadas): o mapeamento arquivo para tabela do Guia fechou para **75 dos 86**; **P e R** de `OUTROS_ALIQ_DIFER` são a alíquota da **contribuição** e a do **crédito** (`Perfil_Aliquota` passa a `{unico, contribuicao, credito}`); `COD_DETALHAM` é o detalhamento da **CPRB**, não do ajuste de base (domínio `tipo_detalhamento_cprb`); o grupo 700 de receitas é a codificação **antiga** do grupo 100; **três tabelas do Portal estão à frente dos arquivos** (4.3.11 e 4.3.13, de 16/09/2026, e 4.3.16, de 17/09/2026: gasolina, querosene, biodiesel e etanol de 2026, o código 226 e o REDATA 322, **carregados à mão**, D-N90); e as versões de leiaute vêm do Guia (3.1.1), não da coluna VERSÃO do arquivo (101 em todas as linhas). **A fonte das tabelas do ICMS/IPI** é a página de tabelas externas do portal do SPED; **enquanto a busca automática não existir, a carga é por arquivo manual.**

**A rotina de atualização** (D-N80, seção 11.5 do documento) **confere a versão do cabeçalho e o hash antes de aplicar**: versão maior, compara linha a linha e aplica; versão igual e hash diferente, **não aplica** (`com_pendencia`); versão menor ou colunas diferentes, **rejeita**; **linha que sumiu do arquivo não é apagada**, vira pendência; linha **editada à mão pelo usuário não é sobrescrita**. **Nenhuma tabela do Contribuições é desativada por data fixa**: a atualização só para quando a Receita parar de publicar, e as fontes **divergem** sobre o fim da EFD-Contribuições (documento 10: extinção do PIS/Cofins em 2027; documento 32, fonte secundária: fim da apuração em 31/12/2026; o cadastro: por volta de 2033; **P43-11 e C25**: sem ato oficial, **não inventei data**).

## 2.3 O CNPJ alfanumérico (documento 50)

O PDF da Receita (52 perguntas e respostas, 14 páginas) **fecha a pendência das letras**: valem **os números de 0 a 9 e as 26 letras de A a Z** (a lista de letras vedadas que o documento 45 guardava **não tem fonte e saiu**). **O tipo lógico CNPJ da Fase 0 já estava de acordo**: 14 posições, sem máscara, dois dígitos verificadores numéricos por módulo 11, valor do caractere igual ao código ASCII menos 48. **O achado:** o sufixo **0001 só indica a matriz na geração** e **uma filial pode virar a matriz** (pergunta 25), o que contraria a confirmação da revisão 7 sobre `Propagar_Limite_Credito`. **A decisão D-N117** (respondida por você em 12/10/2026, «sim, como recomendado»): **`Indicador_Matriz` em `Cad_Participante`** (só para pessoa jurídica, nasce marcado quando a ordem é 0001 e o usuário ou a consulta cadastral corrige). **As regras de validação** (sem campo novo): maiúsculas, dígitos pelo algoritmo do PDF, **raiz e ordem independentes** (raiz numérica com ordem alfanumérica vale, e o contrário também), **não inferir UF, natureza nem matriz** das letras, máscara só de tela, e **o Simulador Nacional de CNPJ** como teste antes de ligar a emissão. **Início: julho de 2026, só para novas inscrições**, e os dois formatos convivem. **O exemplo 1 da pergunta 23 do PDF não fecha** (o algoritmo dá DV 86, o PDF mostra 29): provável erro do PDF.

## 2.4 A API Integra Contador do Serpro (documento 57)

A página inicial da API traz **a URL base, os cinco caminhos** (`/Apoiar`, `/Consultar`, `/Declarar`, `/Emitir` e `/Monitorar`) **e o corpo da requisição** (`contratante`, `autorPedidoDados`, `contribuinte` e `pedidoDados` com `idSistema`, `idServico`, `versaoSistema` e `dados`, uma **string JSON escapada**). O dicionário já tinha o canal (D-N3 e D-N103); o cruzamento achou **duas lacunas**, e **as decisões foram todas respondidas por você em 13/10/2026 pela recomendação**:

- **D-N134:** **catálogo de serviços com vigência** (`Cad_Integra_Contador_Servico`: sistema, serviço, versão e tipo de operação). **D-N135:** o **papel do autor do pedido** na configuração (`Cad_Integra_Contador_Configuracao.Papel_Autor_Pedido`: contratante, procurador ou contribuinte).
- **Revisão 2 do documento (cenários do MIT, da DCTFWeb e do PGMEI, de 10/04/2026):** **14 serviços com código real** (carga **provisória**, D-N136), **um sexto caminho** (`/Transmitir`, a confirmar) que a página inicial não lista, o **tipo de operação como domínio extensível** (D-N137), **`Mov_Integra_Contador_Chamada`** como registro genérico das chamadas (D-N138) e os **campos do MIT e da DCTFWeb** (D-N139: `Mov_Mit_Aviso`, `Id_Apuracao_Receita`, `Protocolo_Encerramento`, `Canal_Transmissao`, `Codigo_Externo_Integra_Contador`). **O fluxo da DCTFWeb:** consultar o XML, **assinar com o e-CNPJ** e transmitir.
- **PGMEI: sem desenho agora** (as páginas não mostram o sentido do indicador de benefício nem a resposta da dívida ativa); os quatro serviços entram só no catálogo.
- **Os códigos e caminhos valem para a API de demonstração** (`/integra-contador-trial/`); **os de produção vêm do Swagger**, que não li. **A lista de sistemas do menu tem 25**; só MIT, DCTFWeb e PGMEI foram colados.

## 2.5 A NCM, a NBS e as tabelas do Portal da NF-e (documentos 220 e 221)

**NCM e NBS (220).** O JSON do Portal Único da NCM (Resolução Gecex 926/2026, baixado em 16/11/2026) deu **15.428 linhas** (15.157 do Portal e **271 posições derivadas**, quando a posição de 4 dígitos tem um só filho); só o subitem de 8 dígitos é analítico. **Os 120 códigos NCM citados nas cargas anteriores existem todos**; **25 códigos novos de 2026**. A **NBS 2.0** (PDF do Anexo I, **minuta de dezembro de 2018**) deu **920 códigos de 9 dígitos**, e `Cad_NBS` **não guardava a hierarquia**: **a Q220-1 aprovada estendeu `Cad_NBS` com `Nivel` e `ID_Nbs_Pai`** (revisão 45; carga de 1.282 nós, com as **45 posições derivadas**, Q220-5). **A IT 2025.002 v1.70 só descreve as colunas** das tabelas de cClassTrib, CST e cCredPres (as linhas vêm da planilha, da v1.71).

**As tabelas do Portal da NF-e e da Receita (221)** geraram cargas para: **18 CST de IBS/CBS em 36 linhas** (uma por tributo, Q221-1), **173 cClassTrib** (com `Tipo_Aliquota` e `Numero_Anexo_Lc_214`, Q221-2 e Q221-3), **2.941 marcas de modelo** (173 × 17; **esperam** os modelos), **13 linhas de cCredPres** (percentuais como **texto publicado**), **619 CFOP** (`Indicador_Combustivel` virou **`Tipo_Combustivel`** com 0, 1 e 2, Q221-6), **5.571 municípios**, **261 países da NF-e**, **68 unidades** (**as duas tabelas sem fundir**, com `Origem_Tabela`, Q221-9), **1.031 códigos ANP**, a **unidade estatística de 10.516 NCM** (Q221-8) e os domínios de **meios de pagamento** (23 valores) e **bandeiras** (28). **Os 17 indicadores de modelo do IT viram 17 linhas de `Cad_Modelo_Documento_Fiscal`** (Q221-4), e **`Indicador_Duimp` sai de `Cad_Cclasstrib`** (Q221-5), porque a v1.71 só o traz como marca de modelo.

**Entidades novas da revisão 45** (D-N589): **`Cad_Icms_Monofasico_Aliquota`** (R$ 1,17 por litro de diesel, R$ 1,57 de gasolina e etanol anidro, R$ 1,47 por quilo de GLP; **151 linhas**, não 191), **`Cad_Combustivel_Mistura_Obrigatoria`** (a gasolina C com **32% de anidro desde 01/08/2026**), **`Cad_Fcp_Aliquota_Uf`**, **`Cad_Gtin_Prefixo_Gs1`**, **`Cad_Veiculo_Tipo_Especie`**, **`Cad_Regime_Especial_Padrao_Numero_Processo`** (só o Paraná) e as duas tabelas filhas **`origComb`** do item da nota (entrada e saída; **repetível até somar 100%**, e no GLP e no GLGN o 100% vale em separado para o nacional e o importado). **Os atos da NBS** (seção 6 do 221): a **NBS 2.0 segue vigente em 16/11/2026** (Portaria Conjunta RFB/SCS nº 1.429/2018, efeitos desde 01/01/2019; Portaria nº 2.000/2018; a Portaria Interministerial nº 163/2026 criou o **Comitê Gestor da NBS**, que só altera a nomenclatura por ato conjunto e **ainda não alterou código**); **a identidade do PDF** com o Anexo I da 2.000/2018 foi aceita por você em «prosseguir com as recomendações» (**leitura minha**, D-N588 e D-N589).

## 2.6 Regras que valem para o motor inteiro

1. **Tabela oficial = `Cad_Tabela_Oficial` + `Mov_Carga_Tabela_Oficial`** (2.1). **A versão do cabeçalho do arquivo não vale para `.doc` e `.xls` do Portal**: a carga deles é manual e a conferência é pela data e pela versão do título (`Origem_Material`, D-N80 revisto).
2. **Duas listas da mesma coisa não se fundem**: CFOP e município vêm da EFD ICMS/IPI (a mais nova) e as unidades da NF-e carregam as duas tabelas com a origem marcada.
3. **Identidade por grupo mais código** onde o código repete (natureza da receita) e **origem separada do CST** no ICMS.
4. **CNPJ é código de 14 caracteres, nunca número**; a matriz vem do **indicador**, não do sufixo 0001 (D-N117).
5. **O catálogo de serviços do Integra Contador tem vigência e é provisório** até o Catálogo oficial e o Swagger; o autor do pedido é **papel da configuração**.
6. **Dado de leitura minha entra `provisorio`** e a instância de aprovação (`ID_Instancia_Aprovacao`) o promove.

## 2.7 A DIR, Declaração de Importação de Remessas (Nota nº 78/2026 e Anexo I)

*Leitura minha das 3 páginas da Nota e das 13 do Anexo I (que traz a lista de campos e o esquema XML). **Vale o texto dos PDFs.***

A **Nota Copad/Coana/Suana/RFB nº 78, de 04/08/2026** (e-processo 10265.305183/2026-47) declara o layout da DIR, **documento fiscal para a confissão de CBS e IBS** na importação por **remessa postal ou expressa** (art. 112 do Decreto nº 12.955/2026 e art. 112 da Resolução CGIBS nº 6/2026), **obrigatório a partir de outubro de 2026**. O **Anexo I** lista as informações e traz o esquema `LoteDeclaracao` (namespace `http://www.siscomex.gov.br/remessa/v1`, versão 1.0).

**Estrutura (em ordem):** **lote** (tipo do XML, sequência, número, **modalidade** expressa ou postal, data e hora do envio) → **declarante** (o **CNPJ da empresa de courier ou da ECT**) → **manifestos** (unidade de despacho, país de origem, número do manifesto, presença de carga automática) → **remessas** (número da remessa ou rastreio, número do **master** ou da mala postal, descrição, peso bruto, frete e moeda, **destinação comercial**, modo de pagamento do frete **prepaid ou collect**, volumes, informações complementares e de fiscalização) → **remessa conforme** (código e nome da **empresa de comércio eletrônico (ECE)** e do **operador não designado (OND)** dos Correios, **valores provisionados de II, ICMS, CBS, IBS municipal e IBS estadual**, data da compra) → **remetente** e **destinatário** (conta no courier, documento: **CNPJ, CPF, passaporte ou TIN**, nome e endereço com município, CEP, estado e país) → **mercadorias** (sequência, **regime de tributação**, valor e moeda, unidade e quantidade estatística, descrição, tratamento administrativo, peso líquido com 2 casas, **NCM** e **cClassTrib**).

**O que isto significa para o ERP:** **o declarante é o courier ou a ECT**, não o importador; o ERP só precisa de entidades de DIR se um **cliente da Mlegate for courier, Correios ou ECE** (ou se quiser **receber** os valores provisionados de CBS e IBS do destinatário). **Ligações com o que já existe:** o **cClassTrib** e a **NCM** são os catálogos deste motor (`Cad_Cclasstrib`, `Cad_Classificacao_Mercadoria`); o modelo **DIR** de `Cad_Modelo_Documento_Fiscal` é o que o IT 2025.002 usa para permitir cada cClassTrib; país, município, unidade e moeda saem das tabelas oficiais. **Fica de fora:** tamanhos, domínios e obrigatoriedade de cada campo (estão no `TiposSimples.xsd` e no `Atributos DIR.zip`, que o Anexo I cita e **não vieram**); **o «código do atributo» do produto** (um texto que você colou fala em `ATT_` mais números; **o esquema que li não tem esse campo**, só `codElementoNcm` e `tratamentoAdm`, opcionais; **não confirmado**, versão 6); a regra de cálculo dos valores provisionados e o **tratamento do retorno** (a API tem consulta, solicitação de DARF e devolução).

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades **que os cinco documentos criam, alteram ou carregam**, **inclusive seis que a revisão 45 criou a partir das propostas do documento 221** e que o documento cita por **outro nome** (`Cad_Fcp_Aliquota_Uf`, `Cad_Gtin_Prefixo_Gs1`, `Cad_Veiculo_Tipo_Especie`, `Cad_Regime_Especial_Padrao_Numero_Processo` e as duas tabelas filhas de `origComb`); cada uma está marcada «não citada pelo nome» abaixo. **Fora da contagem:** as entidades que os documentos citam **e que são de outro destino**: `Mov_Simples_Transmissao`, `Mov_Dctfweb_Declaracao`, `Mov_Mit_Apuracao`, `Mov_Mei_Das`, `Mov_Mei_Declaracao_Anual`, `Cad_Mei_Parametro` e `Mov_Apuracao_Tributo_Item` (`Mov_Simples_Transmissao`, `Mov_Mei_Das`, `Mov_Mei_Declaracao_Anual` e `Cad_Mei_Parametro` são do **MO-12**; `Mov_Dctfweb_Declaracao` e `Mov_Mit_Apuracao`, do **MO-13**; `Mov_Apuracao_Tributo_Item`, do **MO-05**), `Cad_Aliquota`, `Cad_Aliquota_Combustivel` e `Cad_Lista_Legal_Item` (alíquotas e listas legais, MO-08), e as de uso comum `Cad_Participante` (aqui só o campo `Indicador_Matriz`, do cadastro único), `Cad_Empresa`, `Cad_Filial`, `Cad_Usuario`, `Cad_Documento` e `Mov_Nota_Fiscal_Saida_Pagamento`. Os campos que os documentos acrescentam a elas não estão no total.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Carga, vigência, prazos e domínios | 10 | 130 | 20 |
| B. Mercadoria, serviço, unidade e produto | 10 | 114 | 19 |
| C. Geografia, CFOP, modelo, CST e classificação do IBS e da CBS | 13 | 177 | 15 |
| D. PIS/Cofins, ICMS e códigos de receita | 15 | 162 | 33 |
| E. Combustíveis, FCP e regime especial na nota | 6 | 57 | 13 |
| F. Integra Contador (Serpro) | 4 | 53 | 16 |
| **Total** | **58** | **693** | **116** |

**Entidades por grupo.** **A.** `Cad_Tabela_Oficial`, `Mov_Carga_Tabela_Oficial`, `Cad_Classe_Sistema`, `Mov_Aprovacao_Instancia`, `Cad_Obrigacao_Acessoria`, `Cad_Regra_Vencimento`, `Cad_Obrigacao_Prazo_Entrega`, `Cad_Obrigacao_Decadencia`, `Cad_Obrigacao_Leiaute_Versao`, `Cad_Feriado`. **B.** `Cad_Classificacao_Mercadoria`, `Cad_NCM_Ex_Tipi`, `Cad_NBS`, `Cad_Servico_Tributacao_Nacional`, `Cad_Unidade_Medida`, `Cad_Cest`, `Cad_Produto_Anp`, `Cad_Produto_Servico_Dados_Produto`, `Cad_Gtin_Prefixo_Gs1` (não citada pelo nome), `Cad_Veiculo_Tipo_Especie` (não citada pelo nome). **C.** `Cad_Estado`, `Cad_Municipio`, `Cad_Pais`, `Cad_CFOP`, `Cad_CFOP_Sucessao`, `Cad_CFOP_Uso_Efd_Contribuicoes`, `Cad_Modelo_Documento_Fiscal`, `Cad_Imposto`, `Cad_Cst`, `Cad_Cst_Sucessao`, `Cad_Cclasstrib`, `Cad_Cclasstrib_Modelo`, `Cad_Credito_Presumido_Ibs_Cbs`. **D.** `Cad_Natureza_Receita_Pis_Cofins`, `Cad_Natureza_Receita_Pis_Cofins_Aliquota`, `Cad_Natureza_Receita_Pis_Cofins_Classificacao`, `Cad_Natureza_Receita_Pis_Cofins_Cst`, `Cad_Ajuste_Base_Pis_Cofins`, `Cad_Receita_Deducao_Pis_Cofins`, `Cad_Receita_Deducao_Pis_Cofins_Atividade`, `Cad_Beneficio_Fiscal_Pis_Cofins`, `Cad_Beneficio_Fiscal_Icms`, `Cad_Cprb_Atividade`, `Cad_Faixa_Consumo_Sped`, `Cad_Codigo_Receita`, `Cad_Codigo_Receita_Raiz`, `Cad_Icms_Codigo_Ajuste`, `Cad_Icms_Obrigacao_Recolher`. **E.** `Cad_Icms_Monofasico_Aliquota`, `Cad_Combustivel_Mistura_Obrigatoria`, `Cad_Fcp_Aliquota_Uf` (não citada pelo nome), `Cad_Regime_Especial_Padrao_Numero_Processo` (não citada pelo nome), `Mov_Nota_Fiscal_Saida_Item_Origem_Combustivel` (não citada pelo nome), `Mov_Nota_Fiscal_Entrada_Item_Origem_Combustivel` (não citada pelo nome). **F.** `Cad_Integra_Contador_Configuracao`, `Cad_Integra_Contador_Servico`, `Mov_Integra_Contador_Chamada`, `Mov_Mit_Aviso`.

**Entidades compartilhadas, contadas por inteiro:** `Cad_Classe_Sistema` (os domínios novos dos cinco documentos), `Cad_CFOP`, `Cad_Cst`, `Cad_Cclasstrib` e `Cad_Cclasstrib_Modelo`, `Cad_Credito_Presumido_Ibs_Cbs`, `Cad_Servico_Tributacao_Nacional`, `Cad_Classificacao_Mercadoria`, `Cad_Municipio`, `Cad_Pais`, `Cad_Estado`, `Cad_Modelo_Documento_Fiscal`, `Cad_Codigo_Receita` e `Cad_Codigo_Receita_Raiz`, `Cad_Feriado`, `Cad_Regra_Vencimento`, `Cad_Obrigacao_Acessoria` e `Mov_Aprovacao_Instancia`: **o motor responde pelos campos de carga, de vigência e de origem da tabela**; o resto é do destino que usa a entidade (MO-05, MO-08, MO-10 e MO-11).

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| As 86 tabelas do SPED: `Cad_Tabela_Oficial` e `Mov_Carga_Tabela_Oficial` ampliadas, **14 domínios novos**, **11 entidades novas** (alíquota de natureza, uso de CFOP, faixa de consumo, ajuste de base, receita e dedução com sua atividade, produto ANP, benefício de PIS/Cofins, prazo de entrega, versão de leiaute e decadência), as correções da revisão 2 do documento 43 (43) | **3** (12/10/2026; documentos 33 a 46 de uma vez; **543 para 829 entidades**) | D-N73 a D-N80 e D-N90 (as sem resposta seguiram a recomendação, por escolha sua) |
| `Cad_Participante.Indicador_Matriz` (50) | **5** (13/10/2026; **837 para 846 entidades** e **9.018 campos**) | D-N117 |
| Integra Contador: catálogo de serviços (14 linhas provisórias), `Papel_Autor_Pedido`, `Mov_Integra_Contador_Chamada`, `Mov_Mit_Aviso`, campos do MIT e da DCTFWeb e `Codigo_Externo_Integra_Contador` (57) | **5** | D-N134 a D-N139 |
| `Cad_NBS` com hierarquia; `Tipo_Aliquota` e `Numero_Anexo_Lc_214` e a saída de `Indicador_Duimp`; `Tipo_Combustivel`; `Origem_Tabela`; **10 entidades novas (103 campos)**; 17 modelos de documento; domínio `bandeira_cartao_dfe` (220 e 221) | **45** (16/11/2026; documentos 222 e 223) | D-N588 e D-N589 |
| `Cad_Integra_Contador_Configuracao.ID_Segredo_Credenciais` (as credenciais cifradas no cofre, no lugar do texto `Referencia_Cofre_Credenciais`) | **71** | D-N773 |

*Leitura minha:* a coluna das revisões vem do registro das consolidações no documento 14 e dos avisos no topo de cada documento; **conferi no dicionário** que os campos das decisões existem hoje (por exemplo `Indicador_Matriz`, `Papel_Autor_Pedido`, `Tipo_Aliquota`, `Origem_Tabela`, `Origem_Material`, `Ato_Instituidor` e `Codigo_Externo_Integra_Contador`) **e que `Indicador_Duimp` saiu**, mas **não conferi entidade por entidade** contra os relatórios de cada revisão. **O campo `Codigo_Atual`** que a revisão 2 do documento 43 propunha em `Cad_Receita_Deducao_Pis_Cofins` **existe com outro nome**: `ID_Receita_Deducao_Atual`.

## 3.3 O que não está no dicionário

- **A DIR: tamanhos, domínios e a relação com a DIRE.** O **nome** está resolvido (Q221-5, D-N796 e o ato nº 12/2026, D-N797) e **os campos da DIR foram lidos** (Anexo I, seção 2.7); a **marca `provisorio` da descrição da linha do DIR saiu na revisão 74** (documento 293), e resta **ler o `Atributos DIR.zip` e o `TiposSimples.xsd`** (tamanhos e domínios) e ver se a **DIRE** (`Tipo_Declaracao`, D-N599) **é a mesma declaração** (a nota diz que a DIR cobre remessa **postal e expressa**; a NT da NF-e fala em DIRE). **O dicionário não tem entidade de DIR nem de lote.**
- **`pRedAdRem` e `motRedAdRem`** (redução da alíquota ad rem por benefício fiscal): **esperam** o tratamento dos benefícios, que a própria NT 2023.01 diz que «será disponibilizado» (Q221-12).
- **A carga da lista de serviços da LC 116** (`cListServ`, 200 subitens de 40 itens): `Cad_Servico_Tributacao_Nacional` **ainda não tem carga**, e ela espera a NFS-e Nacional (o desdobro de 6 dígitos).
- **As 2.941 marcas de modelo do cClassTrib:** **esperam** o cadastro de modelos com dados; o arquivo está marcado `AGUARDA_MODELOS`.
- **Os dados em si:** as cargas dos documentos 220 e 221 e a das 86 tabelas **são arquivos** (pastas `CargaNCM-NBS-20261116`, `CargaPortalNFe-20261116` e `Carga45-20261116`); **o dicionário tem a estrutura e a carga não foi executada num banco** (o próprio 220 diz «não executei as cargas contra um banco»). **O 246 diz «68 entidades ainda sem a carga inicial completa».**
- **PGMEI:** sem campo de benefício e sem entidade de dívida ativa; **esperam o manual do PGMEI e o Swagger**.
- **O Catálogo de Serviços oficial do Integra Contador** (25 sistemas na página; **14 serviços** de três deles na carga), a **autenticação** (`jwt_token` e `autenticar_procurador_token`, páginas «Como contratar» e «Como autenticar») e o **formato real das respostas**: **não lidos**.
- **O CEST por NCM** e **a descrição de cada CEST** (P43-03), **as tabelas 5.1.1 por UF e as demais do Guia da EFD ICMS/IPI** (5.2, 5.3, 4.5.4, 5.6, 5.7, 5.8 e 5.9.1; P43-04) e **a ligação dos códigos de país do Bacen, ISO e Siscomex** (P43-06).
- **O catálogo de atributos do Portal Único (CADA)** por NCM, por fundamento legal e por modelo de LPCO (arquivo diário em XML ou JSON, com versão): **sem entidade própria achada pelo nome** e **sem carga**; entra pelo mesmo mecanismo de `Cad_Tabela_Oficial` se o ERP for preencher DUIMP.
- **A rotina de busca automática** das tabelas do portal do SPED: **não existe**; a carga é por arquivo manual (documento 43, 11.5).

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você:**

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q221-5** (respondida) | O modelo DIR: «Declaração de Importação de Remessa» (07/12/2026, D-N796) | **Aplicada na revisão 74** (pasta `Carga74`; documento 293): a descrição do modelo deixa de ser provisória |
| **Q-N7-1** (nova; registrada no 38, seção 1.65, em 07/12/2026) | **Levar ao documento 188 as dúvidas do documento 43 que não estão lá?** As C23 a C28 cobrem seis (P43-02, 09, 11, 12, 13 e 15), mas a **revisão 2 do documento 43 trouxe 16 «dúvidas novas»** (por exemplo: **a alíquota do óleo diesel (código 102) desde 01/06/2026**, se as **janelas de 2026** de gasolina, etanol, querosene e biodiesel são finais, qual dos dois está certo no código 004 e nos 150 a 152 da 4.3.10, se o **código 25 da 4.3.8** segue vigente, o `COD_DETALHAM` «outros critérios» 00000999 ou 00000005, e quais das vigências de 7.1.1 e 7.1.2 valem). **Procurei** `4.3.10`, `4.3.11`, `OUTROS_ALIQ_DIFER`, `PROD_MONO`, `REDATA` e `Perse` no documento 188 e **só achei a C23**; no documento 38 só acho o P43-08 (revista) | **Sim**, pela sua regra de 09/11/2026 (pergunta do contador só no 188, detalhada). **Não conferi o 188 linha a linha**; se a pergunta estiver lá com outro nome, **eu corrijo** |

**Da carga e dos materiais (sem bloqueio):**

| Nº | Pergunta ou material | Recomendação |
|---|---|---|
| **Q220-3 e Q221-13 (leitura minha)** | A NBS 2.0 vigente e o PDF ser o Anexo I da Portaria 2.000/2018: **aceitei «prosseguir com as recomendações» como confirmação** (D-N588) | Se não era a sua intenção, diga; a carga da NBS voltaria a `com_pendencia` |
| **Material para o Integra Contador** (documento 57, seções 7 e 12) | O Catálogo de Serviços, o Swagger de cada sistema, as páginas «Como contratar», «Como autenticar» e «Modelos de autenticação» e as páginas dos outros 22 sistemas | Enviar o texto ou o link; **sem isso o catálogo fica com 14 linhas provisórias** |
| **Material para a carga** (documento 43, P43-08) | Os **arquivos mais novos** das tabelas 4.3.11, 4.3.13 e 4.3.16 e do prazo de entrega (as três já estão à frente em 16 e 17/09/2026) | Enviar quando baixar de novo; **a carga manual cobre o intervalo** (D-N90) |
| **Descrição dos 120 códigos ANP** sem descrição (221) | A fonte seria a tabela da ANP (SIMP) | Enviar a tabela quando tiver |

**Da DIR (nova, sem bloqueio): Q-N7-2.** Algum **cliente da Mlegate é empresa de courier, Correios (ECT) ou empresa de comércio eletrônico** que precise **apresentar a DIR** (a DIR é do **courier**, não do importador, seção 2.7), ou você quer que o ERP **receba** os valores provisionados de CBS e IBS do destinatário de uma remessa? **Recomendação:** não desenhar nada agora (a DIR não é do importador); se a resposta for sim, eu leio o `Atributos DIR.zip` e o `TiposSimples.xsd` e proponho as entidades (lote, manifesto, remessa, mercadoria e os cinco valores provisionados). **Registrada no documento 38, seção 1.65 (07/12/2026).**

**À equipe, sem bloqueio:** **P43-03** (descrição e NCM de cada CEST: Convênio ICMS 142/18), **P43-04** (as tabelas por UF e as demais do Guia da EFD ICMS/IPI no portal do SPED), **P43-06** (ligar países Bacen, ISO e Siscomex: tabela do Bacen e tabela 6 do eSocial), **P43-07** (município 5101837, Boa Esperança do Norte: IBGE) e **P43-05** (onde se aplicam tb1316, tb14 e tb13957: Guia da EFD ICMS/IPI).

**Do contador, no documento 188:** **C23** (`OBRIGA_DET` e as letras P/R, P/N e S/N), **C24** (prorrogação de 2020), **C25** (fim da EFD-Contribuições), **C26** (CSOSN 300, 400 e 500 e o CST do ICMS com origem), **C27** (decadência de 5 anos), **C28** (feriados no prazo; **respondida em parte em 16/11/2026**: só feriado nacional muda a data; **resta** se Carnaval e Corpus Christi contam), **C358** (`620003` sem marca de grupo monofásico) e **C359** (valores 1 e 2 do `indComb`).

**Respondidas e aplicadas** (não estão abertas, embora o corpo dos documentos as mostre assim): **D-N73 a D-N80 e D-N90** (revisão 3), **D-N117** (revisão 5), **D-N134 a D-N139** (revisão 5), **Q220-1 e Q220-5** e **Q221-1 a Q221-13** (D-N588, revisão 45), e **a Q220-2, a Q220-3, a Q220-4 e a Q218-18**, que o 221 retirou da lista.

*Uma pergunta aberta (Q-N7-1) e a leitura da Q220-3 e Q221-13; a Q221-5 foi respondida e **aplicada na revisão 74 (só carga, Carga74; documento 293); o dicionário segue com 1.326 entidades, 15.692 campos e 3.983 chaves estrangeiras.***

**Limites que valem para tudo acima:**

1. **As leituras de norma e de fonte oficial são minhas e não foram conferidas** com a Receita, o Serpro ou o contador, salvo onde o documento de origem diz o contrário. **Não abri o Portal do SPED, o Portal Único, a loja de APIs do Serpro nem o DOU.**
2. **Este resumo vem do início de cada documento, das tabelas-resumo, das decisões e das perguntas.** Do documento 43 li as seções 1 a 4.3, 10 a 13 e a revisão 2 (cerca de 40% do texto); **não reli** as seções 4.4 a 9 (as entidades campo a campo e as tabelas por tratamento), nem as seções 6 a 9 e 12 do 57 além do que está acima. **Vale sempre o texto das origens.**
3. **Os cinco documentos são de outubro e novembro de 2026**, de quando o dicionário tinha de **543 a 1.229 entidades**; as contagens deles valem para essa data e as de hoje estão na seção 3.1. **Vários trazem no corpo o que ainda era proposta**; o aviso no topo diz o que entrou e **vale sobre o corpo**.
4. **A lista de entidades da seção 3.1 é medida por citação** nos cinco documentos, **completada por mim** com seis entidades que a revisão 45 criou a partir do documento 221 e que ele cita por outro nome. **Mudar o critério muda o total.** Fica de fora o que é de outro destino ou de uso comum.
5. **O percentual do documento 246 (70%) não foi recalculado.** A linha do 246 diz que a pendência é a **P-18** e a carga inicial; **nesta reunião a P-18 (Integra Contador) deixa de ser desenho** e passa a ser **material** (Catálogo e Swagger); peço para atualizar a linha do 246.
6. **A pergunta Q-N7-1** depende de eu **não ter achado** as dúvidas no 188 por pesquisa de palavras; **não li o 188 inteiro**.
7. **Nada foi validado pelo contador nem testado com dados.** As cargas dos documentos 220 e 221 foram conferidas por script pelo próprio autor, não por mim.

**Fontes (sem link: lidas nos documentos de origem):** **43**, seções 11 a 13 e a revisão 2; **50**, seção 8; **57**, seções 7 e 12; **220**, seção 6; **221**, seção 8; e o **documento 188** (C23 a C28, C358 e C359).

# Origem: documento 43

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Tabelas externas do SPED: EFD-Contribuições e EFD ICMS/IPI — Documento 43

*Leitura das 86 tabelas externas oficiais que Alberto enviou (76 da EFD-Contribuições e 10 da EFD ICMS/IPI) contra o dicionário e os documentos 10, 14, 32, 33, 34, 36, 37 e 38. Propostas de carga e de ajuste; nada foi alterado no dicionário. Revisão 2 em 11/10/2026, com o Guia Prático v1.35 e as tabelas do Portal.*

Mlegate · Alberto Beyeler · Outubro de 2026

## Revisão 2 — Guia Prático v1.35 e tabelas do Portal (11/10/2026)

Chegaram o **Guia Prático da EFD-Contribuições (versão 1.35, 18/06/2021)**, o roteiro do lucro presumido (PVA 2.04, 2013) e **36 tabelas do Portal do SPED** (19 .doc e 17 .xls: 4.3.3 a 4.3.18, 5.1.1, 7.1.1 a 7.1.4, CFOP × operações geradoras de créditos e a correlação DACON × EFD-Contribuições). Esta revisão corrige o que o documento deduzia pelo conteúdo e fecha parte das pendências. O desenho completo da EFD-Contribuições a partir do Guia está no **documento 44**. Esta revisão não altera o dicionário e substitui, onde houver conflito, o texto das seções 1 (item 5, "dois arquivos parecem atrasados"), 2, 4, 5, 6, 7, 8, 11, 12 e 13 a seguir.

### O que fica fechado

O mapeamento arquivo para tabela do Guia (**P43-01**) está fechado para 75 dos 86 arquivos; restam sem número ANP, BENEFICIOS_FISCAIS, CFOP_DEVOLUCAO, CFOP_DEVOLUCAO_VENDA, CFOP_RECEITA, CONSUMO_TELECOM, DATA_LIMITE_ENTREGA, IND_DED_DIV, MENSAGENS_USUARIO, PRAZO_DECADENCIA e TIPO_CT. **P43-02** reduz-se a `OBRIGA_DET` (sem definição), à expansão literal das letras P/R, P/N e S/N (só por inferência) e à confirmação do contador. **P43-05** (tb1316, tb14, tb13957) e **P43-14** (indicadores de CFOP) não mudam: o material novo não os trata. **P43-08** muda: a tabela 4.3.11 de 16/09/2026 também termina o óleo diesel (código 102) em 31/05/2026, então a lacuna está na fonte oficial, não no arquivo.

### As 21 tabelas do Portal contra os arquivos

| Tabela | Arquivo | Material do Portal | Situação | Resumo |
|---|---|---|---|---|
| 4.3.3 | CST_PIS | Tabela II CST-PIS (sem data) | igual | Mesmos 33 códigos. |
| 4.3.4 | CST_COFINS | Tabela III CST-Cofins (sem data) | igual | Mesmos 33 códigos. |
| 4.3.5 | CS_APUR | 4.3.5 (sem data) | igual | Mesmos 14 códigos; o 70 (RET) existe nos dois e não no Guia v1.35. |
| 4.3.6 | TIPO_CRED | 4.3.6 atualizada em 15/12/2022 | equivalente com diferenças | Tabela nova não lista 199/299/399 (no arquivo terminam em 31/03/2023); textos diferentes em 106/206/306 e 107/207/307; o arquivo guarda 106/206/306 em três versões (a do meio dura um dia, 11/03/2022). |
| 4.3.7 | BC_CRED | 4.3.7 v1.0.2, 02/03/2023 | equivalente com diferenças | Textos novos nos códigos 11 (amortização e depreciação de edificações) e 13 (inclusive créditos presumidos sobre receitas); código 14 renomeado para transporte de cargas com prestador PF/PJ optante pelo Simples (o arquivo tem as duas versões, divisão em 22/12/2022). |
| 4.3.8 | AJ_CONTRIB_CRED | 4.3.8 v1.0.3, 01/04/2026 | equivalente | Códigos 10, 11 e 12 (redução linear de incentivos, LCP 224/2025, IN RFB 2.305/2025, desde 01/04/2026) já estão no arquivo. Códigos 07 a 09: texto "Ajuste da CPRB: ..." na tabela e início 01/12/2011 (arquivo 01/01/2011). Código 25 (ICMS destacado em documento fiscal complementar): na tabela inicia em 01/12/2011 e não tem fim; no arquivo inicia em 01/01/2002 e termina em 31/12/2018. |
| 4.3.9 | ALIQ_AGRO_FRIGO | 4.3.9 atualizada em 17/01/2023 | igual | Códigos, vigências e alíquotas idênticos (conferido por linha do tempo). Diferem só os textos de NCM (a tabela traz as exceções por extenso). |
| 4.3.10 | PROD_MONO_ALIQ_DIFER | 4.3.10 sem data e sem versão no título | igual, com 4 divergências | Linha do tempo igual em 189 de 193 códigos. Ver diferenças. |
| 4.3.11 | PROD_MONO_ALIQ_UNID | 4.3.11 v1.34, 16/09/2026 | tabela mais nova | Linhas de 2026 que o arquivo não tem: gasolina, querosene, biodiesel e etanol. Ver diferenças. |
| 4.3.12 | PROD_ST | 4.3.12 atualizada em 17/11/2014 | equivalente | Na tabela os códigos 401 a 409 só remetem a 4.3.10/4.3.11; o arquivo traz alíquotas em 401 e 402. |
| 4.3.13 | PROD_ALIQ_ZERO | 4.3.13 v1.36, 16/09/2026 | tabela mais nova | Código novo 226 (etanol combustível, 10/09 a 09/10/2026) e prorrogação do biodiesel 220/229 até 31/07/2026. |
| 4.3.14 | OPER_COM_ISENCAO | 4.3.14 atualizada em 28/04/2026 | equivalente | Tabela traz 401, 402 e 403 (eventos Fifa, desde 01/2011) que o arquivo não tem; o 904 (23/04/2026) está nos dois. |
| 4.3.15 | OPER_SEM_INCIDENCIA | 4.3.15 v1.02 | igual | Mesmos 10 códigos; só o 902 (carbono) começa em 01/12/2024 na tabela e 11/12/2024 no arquivo. |
| 4.3.16 | OPER_COM_SUSPENSAO | 4.3.16 v1.19, 17/09/2026 (REDATA) | tabela mais nova | Código novo 322 (REDATA, desde 15/09/2026, Art. 11-C da Lei 11.196/2005 pela Lei 15.504/2026). |
| 4.3.17 | OUTROS_ALIQ_DIFER | 4.3.17 atualizada em 18/06/2024 (REIQ) | equivalente | Mesmos códigos e alíquotas nas linhas comuns; o arquivo tem a mais os créditos 401 a 419. |
| 4.3.18 | COD_AJUS_BASE_CALCULO_CONTRIB | 4.3.18 v1.02 | equivalente | Mesmos 7 códigos; a tabela não tem a coluna OBRIGA_DET. |
| 5.1.1 | COD_ATIVIDADE | 5.1.1 para períodos a partir de 01/09/2018 (planilha 511-CD_1) | subconjunto mais antigo | A planilha tem 275 códigos, todos no arquivo, com as mesmas alíquotas vigentes. O arquivo é superior: guarda o histórico desde 2011 e os códigos de NCM de 8 dígitos. |
| 7.1.1 | RECEITAS | CPIADE_1 (sem data) | equivalente com diferenças | Mesmos 89 códigos de 5 caracteres; datas de início e fim diferem em 67 (ver diferenças). |
| 7.1.2 | DEDUÇÕES | TABELA_1_5 (sem data) | equivalente com diferenças | Mesmos 75 códigos de 5 caracteres; datas diferem em 70. |
| 7.1.3 | RECEITAS_GRUPO100 a 600 | TABELA_1 (28/08/2017); TABELA_1_1 a _4 (10/02/2014); CPIADE_1_1 (25/07/2023) | equivalente com diferenças | Grupos 100 e 600 iguais; grupos 200, 300, 400 e 500 trazem códigos de 2013 a mais. O grupo 700 de receitas não tem planilha. |
| 7.1.4 | DEDUCOES_GRUPO000 a 800 | TABELA_1_6 a _13 e CPIADE_1_2 (grupo 100 atualizada em 22/05/2014) | equivalente com diferenças | Mesmos códigos de 2014 em diante; planilhas trazem 2 códigos a mais no grupo 200 e 9 no grupo 700 (até 31/12/2013). |

Três tabelas do Portal estão **à frente dos arquivos** (4.3.11 v1.34 e 4.3.13 v1.36, de 16/09/2026, e 4.3.16 v1.19, de 17/09/2026): gasolina, querosene, biodiesel e etanol de 2026, o código 226 da 4.3.13 (etanol combustível, de 10/09 a 09/10/2026) e o código 322 da 4.3.16 (REDATA, desde 15/09/2026). Hoje (11/10/2026) as janelas de gasolina e etanol já terminaram e as alíquotas normais voltaram em 10/10/2026. A diferença linha a linha está na aba "Diferenças das tabelas" do anexo do documento 44.

### Correções a este documento

| Item | Linhas do doc 43 | Correção | Prioridade |
|---|---|---|---|
| Fonte das tabelas e limite da leitura (P43-01) | 56, 374, 595, 605, 629 (V5) | Reescrever: o Guia Prático v1.35 (18/06/2021) e as tabelas do Portal do SPED chegaram; o mapeamento arquivo para tabela está fechado em mapa_arquivos. Fechar P43-01 (restam sem número: ANP, BENEFICIOS_FISCAIS, CFOP_DEVOLUCAO, CFOP_DEVOLUCAO_VENDA, CFOP_RECEITA, CONSUMO_TELECOM, DATA_LIMITE_ENTREGA, IND_DED_DIV, MENSAGENS_USUARIO, PRAZO_DECADENCIA, TIPO_CT). Colocar a lista oito mais um de 374 como: 4.3.10 PROD_MONO_ALIQ_DIFER, 4.3.11 PROD_MONO_ALIQ_UNID, 4.3.12 PROD_ST, 4.3.13 PROD_ALIQ_ZERO, 4.3.14 OPER_COM_ISENCAO, 4.3.15 OPER_SEM_INCIDENCIA, 4.3.16 OPER_COM_SUSPENSAO, 4.3.17 OUTROS_ALIQ_DIFER e, em OPER_CREDITO, 4.3.9 ALIQ_AGRO_FRIGO. | alta |
| COD_DETALHAM vira detalhamento da CPRB, não do ajuste de base | 103, 206, 436 | COD_DETALHAM é a Tabela 5.1.2 do Guia (Código de Detalhamento da CPRB), usada no registro filho P110 para detalhar valores agregados do P100. Renomear o domínio para tipo_detalhamento_cprb (5 linhas: documento fiscal, item/produto/serviço, NCM, cliente, outros critérios) e tirar a referência dele de Cad_Ajuste_Base_Pis_Cofins. O detalhamento do ajuste de base (M215/M615) é livre: NUM_DOC e DESCR_AJ_BC. | alta |
| Alíquotas P e R de OUTROS_ALIQ_DIFER (P43-02) | 133, 140, 606 | Hipótese refutada. P = alíquota da contribuição devida na venda (colunas Contribuição PIS e Cofins da 4.3.17); R = alíquota do crédito (colunas Crédito PIS e Cofins). Prova: código 901 só tem crédito (1,2375 e 5,7), como o Guia descreve a subcontratação de transporte; 913 só tem contribuição. Trocar Perfil_Aliquota {unico, p, r} por {unico, contribuicao, credito}. | alta |
| IND_ATIV (P43-02) | 111, 420 | Descrição: 01 instituições financeiras e assemelhadas; 02 seguradoras; 03 previdência complementar; 04 capitalização; 05 planos de assistência a saúde; 06 mais de uma das anteriores. O domínio indicador_atividade_receita_deducao deve guardar as seis descrições. Cada receita ou dedução só vale se o IND_ATIV do I010 está na lista da linha. | alta |
| IND_AJUSTE, TIPO_DEDUC, IND_OUTROS (P43-02) | 225, 420 | TIPO_DEDUC: G = dedução geral (I100 campo 04) e E = específica (campo 05), sem exceção nos 80 códigos. IND_AJUSTE: P e N lidos como ajuste positivo e negativo (as 37 linhas N são as classes xx98 Ajustes Negativos); inferência, não está escrito. IND_OUTROS: S marca as linhas "Outros/Outras"; inferência. | alta |
| OBRIGA_DET (P43-02) | 206, 606 | Continua sem definição. Só o código 21 passa de N para S (01/04/2019). Leitura provável: obriga a informar o detalhamento (NUM_DOC e DESCR_AJ_BC) no M215/M615. Manter como pendência, e o campo sem o texto sobre tipo de detalhamento. | alta |
| Grupos 100 e 700 de GRUPOS_RECEITAS com a mesma descrição (defeito de arquivo) | 420, 632 (V8) | Não é defeito: o Guia diz que o IND_ATIV 01 validava o grupo 700 de receitas até 31/12/2013 (opcional) e que, a partir de 01/01/2014, as receitas do sistema financeiro passam para o grupo 100 (7.1.1 e 7.1.2). O 700 é a codificação antiga do 100. | alta |
| Grupo 800 de deduções fora de GRUPOS_DEDUCOES | 411, 632 (V8) | Defeito do arquivo, confirmado: a planilha 7.1.4 (CPIADE_1_2) traz o grupo 800 (securitização de créditos), que o Guia v1.35 também não lista; D0804 vale desde 04/08/2022. A numeração dos grupos é diferente entre receitas e deduções (receitas 600 = securitização; deduções 600 = planos de saúde, 700 = cooperativas de crédito, 800 = securitização). | alta |
| Vigências das tabelas 7.1.x | 418 | As planilhas dizem 31/12/2013 (início 01/08/2013, transmissão opcional); o arquivo diz 31/01/2014 em 24 receitas e 8 deduções, com início em 01/01/2013 ou 01/01/2014. Guardar a vigência do arquivo e registrar a divergência. Os códigos de detalhe de 08/2013 a 12/2013 que só existem nas planilhas (10 de receita e 11 de dedução) não entram na carga, pois o arquivo não os traz. | média |
| Bebidas frias em 4.3.10 ou 4.3.11 (V7) | 374, 398, 631 | Os dois estão certos, por período: até 30/04/2015 a pauta por unidade de medida (grupos 800 e 900, código de 6 dígitos = código de 3 dígitos + grupo de 3) está na 4.3.11; desde 01/05/2015 a tributação é em percentual sobre a receita (arts. 24 a 28 da Lei 13.097/2015) na 4.3.10, e a 4.3.11 só guarda a pauta mínima 611 a 681. O Guia M410 fala em NAT_REC de tamanho 003; o arquivo traz 6 dígitos. | média |
| Códigos 401 a 409 de PROD_ST (4.3.12) | 133, 374 | Na tabela 4.3.12 os códigos 401 a 409 são remissão para a 4.3.10 (404, 405, 406, 409) ou a 4.3.11 (401, 402, 403, 407, 408). As alíquotas de 401 e 402 do arquivo repetem as de 112 e 113 da 4.3.11. Não carregar alíquota própria para 401 a 409: guardar só a remissão. | média |
| Óleo diesel sem linha vigente (P43-08) | 399, 612 | Parte errada: a tabela 4.3.11 v1.34 de 16/09/2026 também acaba o óleo diesel 102 em 31/05/2026. A lacuna é da fonte oficial, não do arquivo. Rebaixar a ação: perguntar a Receita ou ao contador qual alíquota vale desde 01/06/2026. Para DATA_LIMITE_ENTREGA a pendência segue igual. | alta |
| Tabelas mais novas que os arquivos | 399, 612, D-N80 | Três tabelas do Portal (4.3.11 v1.34 de 16/09/2026, 4.3.13 v1.36 de 16/09/2026, 4.3.16 v1.19 de 17/09/2026) estão a frente dos arquivos: gasolina, querosene, biodiesel e etanol de 2026, etanol 226 e REDATA 322. Na rotina D-N80, comparar também a versão da tabela (1.36 no caso da 4.3.13; o Guia recebido é o 1.35) e não só a versão do cabeçalho do arquivo (versão=50); os números não coincidem. | alta |
| CFOP_CREDITO e Cad_CFOP_Uso_Efd_Contribuicoes (D-N76, P43-14) | 78, 426, 618, 647 | A planilha Tabela I confirma CFOP_CREDITO (89 CFOP, mesma base). CFOP_DEVOLUCAO_VENDA (16) = 14 CFOP do grupo 12 mais 1553 e 2553; CFOP_DEVOLUCAO (43) não cruza com a planilha. O efeito da devolução de venda depende do regime: no não cumulativo gera crédito (NAT_BC_CRE 12), no cumulativo reduz a base (M215/M615 com os códigos 01 e 02 da 4.3.18 quando de período anterior; CST 99 no documento). Ajustar a descrição do uso devolucao_venda (hoje "reduz receita"). P43-14 não muda: a planilha não tem indicadores. | alta |
| Faixas de consumo (Cad_Faixa_Consumo_Sped) | 171 a 194 | Números do Guia: energia 4.4.5, água 4.4.2 e gás 4.4.3 (campo COD_CONS do C600); CONSUMO_TELECOM não tem número no texto (4.4.4 só por exclusão). CLASSIFICACAO_ITEM é a 4.4.1 (Ato COTEPE 09/2008, D601/D605). | média |
| Pendência P43-02 sobre P e R, IND_ATIV e TIPO_DEDUC | 606 | Reduzir a pendência a: OBRIGA_DET (sem definição), expansão literal das letras P/R, P/N e S/N (só por inferência) e a confirmação do contador. | média |
| P43-05 (tb1316, tb14, tb13957) | 609 | Sem mudança: o material novo só trata EFD-Contribuições. | baixa |
| Versões de leiaute (VERSOES_LEIAUTE) e Numero_Leiaute | 481 a 491 (seção 7.3), 301 a 317 | A coluna VERSÃO do arquivo (101 em todas as linhas) não é a versão do leiaute. O Guia 3.1.1 traz: 001 = 1.00 (ADE Cofis 31/2010); 002 = 1.01 e depois 2.00; 003 = 2.01A; 004 = 3.0.0; 005 = 3.1.0; 006 = 3.2.0. Carregar Numero_Leiaute do Guia e tratar o 101 como dado do arquivo sem significado conferido. O arquivo começa em 002 (falta o 001) e o 002 começa em 01/01/2011, enquanto o Guia diz 01/04/2011. | média |
| Domínios de natureza de ação judicial, processo administrativo e dispensa de entrega | 102 a 110 (seção 4.3) | Fonte: registros 1010 (campo 05), 1020 (campo 05) e 0120 (campo 03). O Guia v1.35 lista 1010: 01 a 09 e 99 (os códigos 12 a 17 e 19 entram com o leiaute 006, de 01/2020, segundo o item 3.1.1, mas o arquivo os começa em 01/01/2017); 1020: 01 a 06 e 99; 0120: 01 a 07 e 99. O arquivo tem 101, 102 e 103 (Perse, desde 01/05/2024) em MOTIVO_DISPENSA_ENTREGA, que são posteriores ao Guia. | média |
| CS_APUR (código 70) | 122 | A tabela 4.3.5 nova e o arquivo trazem o código 70 (RET), que o Guia v1.35 não lista. Carregar como está nos dois e anotar que é posterior ao Guia. | baixa |

### Entidades propostas que mudam

| Entidade | Ação | O que muda | Decisões afetadas |
|---|---|---|---|
| Cad_Natureza_Receita_Pis_Cofins_Aliquota | alterar | Perfil_Aliquota: enumeração {unico, contribuicao, credito} no lugar de {unico, p, r}. contribuição = colunas P (alíquota devida) e crédito = colunas R (alíquota do crédito) de OUTROS_ALIQ_DIFER. Campo novo Tabela_Guia (texto): 4.3.9 a 4.3.17, para saber de que tabela a linha veio. Campo novo Nota_Aplicacao (texto, opcional): nota de rodapé da tabela, por exemplo "no período de alíquota zero usar CST 06 e o código 226 da 4.3.13". Regra de carga: PROD_ST 401 a 409 são remissão a 4.3.10 e 4.3.11; não carregar alíquota própria (as de 401 e 402 repetem 112 e 113 da 4.3.11). | D-N75 |
| Cad_Natureza_Receita_Pis_Cofins | alterar | Código (até 6): para bebidas frias da 4.3.11, o código é o de 3 dígitos (800 e 900) mais o grupo de 3 dígitos da linha (930 e 001 = 930001). Campo novo opcional Grupo_Pauta (3): guarda o grupo quando o código tem 6 dígitos. | D-N75 |
| Cad_CFOP_Uso_Efd_Contribuicoes | alterar | Uso devolucao_venda: o efeito depende do regime (não cumulativo gera crédito, base 12; cumulativo reduz a base). Trocar a descrição "reduz receita". Campo novo Observacao_Uso (texto, opcional): para 1922 e 2922, o crédito só existe se a mercadoria já foi fabricada. Sem campo de indicadores de CFOP: a planilha não os traz (P43-14 segue aberta). | D-N76 |
| Cad_Ajuste_Base_Pis_Cofins | alterar | Exige_Detalhamento: marcar o significado como não confirmado (provável: obriga NUM_DOC e DESCR_AJ_BC no M215/M615) e tirar a referência ao domínio de detalhamento. A carga mantém as duas versões do código 21 (OBRIGA_DET N e depois S, 01/04/2019). | D-N74 |
| Cad_Classe_Sistema (domínios) | alterar | tipo_detalhamento_ajuste_pis_cofins passa a tipo_detalhamento_cprb (P110, Tabela 5.1.2); o código 00000999 do Guia fica diferente do 00000005 do arquivo. indicador_atividade_receita_deducao: as seis linhas ganham a descrição do Guia (01 a 06). Contagem em D-N74 continua 14 domínios novos. | D-N74 |
| Cad_Receita_Deducao_Pis_Cofins | alterar | Indicador_Ajuste vira enumeração {positivo, negativo}, com Situacao_Dado provisório (inferência das classes xx98 e xx99). Tipo_Deducao confirmado {geral, especifica} (G e E; I100 campos 04 e 05). Aceita_Descricao_Livre (IND_OUTROS) fica como inferência. Campo novo opcional Codigo_Atual (referência ao próprio cadastro): receitas do grupo 700 (sistema financeiro, até 31/12/2013) apontam o equivalente do grupo 100 (desde 01/01/2014). Nota de carga: os códigos de detalhe de 08/2013 a 12/2013 que só estão nas planilhas não entram. | D-N74, D-N79 |
| Cad_Receita_Deducao_Pis_Cofins_Atividade | sem alteração de campos | Sem mudança de campos. | D-N79 |
| Cad_Tabela_Oficial | alterar | Campo novo Numero_Tabela_Guia (texto): 4.3.13, 7.1.3 (grupo 100), "sem número". Campo novo Versao_Guia (texto, opcional): a versão da tabela, por exemplo "1.36" (não é a versão do Guia, que é a 1.35), e a data de publicação em Data_Publicacao_Guia (data, opcional). Os campos Familia_Fonte, Codigo_Tabela_Fonte e Colunas_Esperadas da proposta do doc 43 ficam. | D-N73, D-N80 |
| Mov_Carga_Tabela_Oficial | alterar | Campo novo Origem_Material (enumeração {arquivo_sped, documento_portal, planilha_portal}). A conferência de versão do cabeçalho não vale para .doc e .xls do Portal; a carga deles é manual e a conferência é pela data e versão do título. | D-N80 |
| Cad_Obrigacao_Leiaute_Versao | alterar | Numero_Leiaute vem do Guia 3.1.1 (1.00, 1.01, 2.00, 2.01A, 3.0.0, 3.1.0, 3.2.0), e não da coluna VERSÃO do arquivo (101 em todas as linhas). A identidade passa a ser Codigo_Versao_Arquivo mais Numero_Leiaute, porque o código 002 tem duas versões (1.01 e 2.00). Campo novo opcional Ato_Instituidor (texto): ADE Cofis 31/2010, 34/2010, 20/2012, 82/2018. | D-N77 |
| Cad_Cprb_Atividade | alterar | ID_Classificacao: 318 códigos de COD_ATIVIDADE (612 linhas) são a posição de 4 dígitos completada com 0000 (02030000 = 02.03); a carga deve ligar esses a classificação de 4 dígitos, e não a um subitem de 8 dígitos. | D-N78 |
| Cad_Faixa_Consumo_Sped | sem alteração de campos | Sem mudança de campos. | D-N79 |

### CFOP e DACON

A planilha "Tabela I" confirma `CFOP_CREDITO` (89 CFOP em 5 grupos, **idêntico** ao arquivo, inclusive a base de cada um); `CFOP_DEVOLUCAO_VENDA` (16) é igual a 14 CFOP do grupo 12 mais 1553 e 2553; `CFOP_DEVOLUCAO` (43) não cruza com a planilha. Regra do Guia (M105 e M505): o PVA só considera CST 50 a 66 e CFOP da tabela, e não consolida transferências entre estabelecimentos; o CFOP 1922 e 2922 só gera crédito se a mercadoria já foi fabricada. Na correlação DACON × EFD, as linhas 01 a 13 dos créditos têm a mesma numeração e os mesmos nomes de `NAT_BC_CRE`; só serve à migração de histórico, e não cria entidade.

### Dúvidas novas

| Dúvida | Por quê | Quem responde |
|---|---|---|
| O que é OBRIGA_DET? | Não está definido no Guia nem na tabela 4.3.18 nova; só o código 21 e S desde 01/04/2019. | Receita Federal ou contador |
| Qual é a expansão literal das letras P e R (OUTROS_ALIQ_DIFER), P e N (IND_AJUSTE) e S e N (IND_OUTROS)? | As leituras contribuição/crédito, positivo/negativo e linha-outros são inferências dos dados; nenhuma fonte escreve a letra. | Receita Federal (PVA) ou contador |
| Qual alíquota do óleo diesel (4.3.11, código 102) vale desde 01/06/2026? | A tabela de 16/09/2026 acaba em 31/05/2026 e as correntes 106 seguem a 62,61 e 288,89. | Contador ou Receita |
| As janelas de 2026 (gasolina e etanol de 10/09 a 09/10/2026, querosene até 31/07/2026, biodiesel até 31/07/2026) são finais? | A tabela as traz como linhas fechadas; hoje (11/10/2026) as de gasolina e etanol já acabaram; o biodiesel 110 tem fim digitado como 31/07/2028. | Contador |
| Qual dos dois está certo na 4.3.10: código 004 (fim 30/04/2015 ou 31/10/2017), 150 a 152 em 2022 (fim 31/03/2022 ou 31/12/2022; o 150 do arquivo termina em 01/03/2022) e o 152 duplicado até 31/12/2027? | Tabela e arquivo divergem; a tabela 4.3.10 não traz data nem versão no título. | Contador |
| Qual é o COD_DETALHAM correto para "outros critérios": 00000999 (Guia) ou 00000005 (arquivo)? | Divergência entre o Guia v1.35 e o arquivo v1. | Receita Federal |
| Qual é o significado da coluna VERSÃO (101) de VERSOES_LEIAUTE? | Todas as linhas trazem 101, o Guia traz 1.00 a 3.2.0. | Receita Federal |
| O que fazer com as linhas de OUTROS_ALIQ_DIFER que a tabela 4.3.17 não traz (créditos 401 a 419, 903 a 909 com P igual a R)? | A tabela nova de 18/06/2024 omite o que o arquivo guarda; o arquivo divide o 901 em 22/12/2022. | Contador |
| O código 25 (ICMS destacado em documento fiscal complementar) segue vigente? | A tabela 4.3.8 nova o traz com início 01/12/2011 e sem fim; o arquivo o encerra em 31/12/2018 e inicia em 01/01/2002; o código 25 também existe na 4.3.18 (COD_AJUS_BASE_CALCULO_CONTRIB). | Receita Federal |
| R0304020 (planilha) e R0306020 (arquivo) e R0403040 e R0403050 são o mesmo código? | Mesmo texto com número diferente nas planilhas 7.1.3 e no arquivo; R0301010 com data em número de série; R0401010, R0402010 e R0404010 com fim 31/12/2103. | Receita Federal |
| Qual vigência vale para 7.1.1 e 7.1.2: 01/08/2013 a 31/12/2013 (planilha) ou 01/01/2013 e 31/01/2014 (arquivo)? | Divergência de 24 receitas e 8 deduções. | Contador |
| Onde o PVA usa CFOP_DEVOLUCAO (43) e CFOP_DEVOLUCAO_VENDA (16)? | Não estão no Guia nem na planilha de CFOP; só CFOP_CREDITO tem fonte. | Receita Federal (PVA) |
| IND_DED_DIV, TIPO_CT e CONSUMO_TELECOM tem número de tabela no Guia? | Não citados no texto do Guia v1.35 pesquisado; 4.4.4 só por exclusão. | Receita Federal |
| Até quando os arquivos do Portal ficam atrás das tabelas em .doc e .xls? | As tabelas 4.3.11, 4.3.13 e 4.3.16 (16 e 17/09/2026) já trazem dados que os arquivos não têm. | Alberto (fonte da carga) |
| A carga deve aceitar o CS_APUR 70 (RET), posterior ao Guia v1.35? | Está na tabela 4.3.5 nova e no arquivo. | Contador |
| O NAT_REC de tamanho 003 no M410 do Guia convive com os códigos de 6 dígitos de bebidas frias? | O Guia v1.35 diz 003; o arquivo traz 6 dígitos para os grupos 800 e 900, encerrados em 30/04/2015. | Receita Federal |
| P43-05: onde se aplicam tb1316, tb14 e tb13957? | O material novo é só da EFD-Contribuições. | Guia da EFD ICMS/IPI |

Decisão no documento 44: **D-N90** (aceitar as correções e carregar manualmente as três tabelas à frente dos arquivos). As D-N73 a D-N80 continuam como estão, com os ajustes acima.

## 1. Resumo

Os 86 arquivos têm 30.469 linhas, das quais 20.207 valem hoje (06/10/2026), 10.261 já terminaram e 1 só começa em 01/01/2027 (leiaute 1.20 da EFD ICMS/IPI). Li todos, juntei os registros partidos em mais de uma linha (descrições de CFOP com quebra interna) e contei cada tabela. Para cada uma, decidi entre cinco destinos.

Das 86 tabelas, **6 já estão cobertas** pelo dicionário, **20 carregam em catálogo que já existe**, **13 viram entrada em tabela genérica** (novos domínios de `Cad_Classe_Sistema`), **40 pedem entidade nova** e **7 são ignoradas** por obsoletas, duplicadas ou vazias. As 40 tabelas de entidade nova alimentam **11 entidades novas** (21 arquivos de receitas e deduções e 5 de NCM com alíquota têm cada grupo a mesma estrutura; a tb1875 vai para a `Cad_Icms_Codigo_Ajuste`, proposta do documento 33; a `Cad_Obrigacao_Decadencia` nasce da regra, não de um arquivo). Há ainda 13 alterações pequenas em entidades que já existem.

O dicionário já tem o mecanismo certo para a carga (`Cad_Tabela_Oficial` e `Mov_Carga_Tabela_Oficial`) e o catálogo certo para as listas pequenas (`Cad_Classe_Sistema`, que já tem vigência e aceita domínio novo sem tabela nova). Por isso a proposta **não cria** a `Cad_Efd_Tabela_Externa` com itens genéricos: ela repetiria os dois.

Cinco achados pesam mais que o resto:

1. **CFOP e municípios vêm em duas versões**, uma em cada SPED, e as do ICMS/IPI são as mais novas (CFOP versão 14 contra 9; municípios 20 contra 10). As listas vigentes de CFOP são iguais (619 códigos) e as de municípios diferem em um código (9999998, só na do ICMS/IPI). Carrega-se só a do ICMS/IPI. Isso resolve o item "tabela de CFOP" da seção 5 do documento 38, no que toca a códigos, textos e vigência.
2. **A identidade da natureza da receita não fecha.** `Cad_Natureza_Receita_Pis_Cofins` usa o código de 3 dígitos como identidade, mas o mesmo código existe em até nove tabelas com sentidos diferentes (93 dos 574 códigos distintos repetem), e há 307 códigos de 6 dígitos de bebidas frias (1.139 linhas). A identidade tem de ser grupo mais código.
3. **O CST do ICMS do arquivo tem 3 dígitos (origem mais CST) e colide com o CSOSN.** Os CSOSN 300, 400 e 500 aparecem encerrados em 31/12/2012, e os mesmos números voltam em 01/01/2013 como origem 3, 4 e 5 com CST 00. O documento 10 os lista como vigentes. É preciso separar origem e CST.
4. **A data limite de entrega da EFD-Contribuições** tem 150 competências (01/2014 a 06/2026), e a regra dos dez dias úteis do segundo mês seguinte, com feriados bancários, acerta 147. As 3 exceções (02, 03 e 04/2020) têm a mesma data e parecem prorrogação. O `DT_FIM` de cada linha é o 31/12 do quinto ano depois do ano do prazo em 150 de 150: é o horizonte de decadência, não o fim da vigência do prazo.
5. **Dois arquivos parecem atrasados.** Não há competência de entrega depois de 06/2026, e o óleo diesel por unidade (código 102) não tem linha vigente depois de 31/05/2026 (situação de 06/10/2026).

Para PIS/Cofins, as fontes divergem sobre o fim da EFD-Contribuições (documento 10: extinção em 2027; documento 32, com fonte secundária: fim da apuração em 31/12/2026; dicionário: fim esperado por volta de 2033, sem confirmação). Não inventei data. A proposta é manter todas as tabelas, com a vigência que o arquivo traz, e parar de atualizar só quando a Receita parar de publicar (seção 10).

Proponho 8 decisões, **D-N73 a D-N80**, na seção 13.

## 2. Fontes lidas

Cada arquivo é um texto com campos separados por `|`, uma linha de cabeçalho com a versão (`versão=N` e as colunas) e datas em `ddmmaaaa`; `DT_FIM` vazio significa sem fim. A tabela agrupa os 86 arquivos pelo grupo do nome. "Vigentes" são as linhas com início até hoje e sem fim ou com fim a partir de hoje.

| Família | Grupo | Arquivos | Linhas | Vigentes | Versões | Menor DT_INI | Maior DT_FIM | O que contém |
|---|---|---|---|---|---|---|---|---|
| EFD ICMS/IPI | TB | 10 | 8.519 | 7.311 | 1 a 21 | 01/01/2009 | 31/12/2026 | CEST, CFOP, município, versões de leiaute, ajustes, receita, obrigação, usina, ECF |
| EFD-Contribuições | RECEITAS_DEDUCOES | 22 | 681 | 628 | 1 a 8 | 01/01/2011 | 01/07/2017 | Receitas, exclusões e deduções por tipo de pessoa jurídica, em quatro níveis |
| EFD-Contribuições | GLOBAL | 23 | 8.496 | 8.315 | 1 a 49 | 01/01/2008 | 31/12/2031 | Tabelas gerais: UF, município, país, CFOP, serviço, modelo, ANP, prazos, leiaute, motivos |
| EFD-Contribuições | OPER_CONTRIB | 11 | 11.949 | 3.238 | 1 a 50 | 01/01/2009 | 31/12/2027 | NCM por tratamento (7 tabelas e "outras"), atividade da CPRB, detalhamento, CFOP de receita |
| EFD-Contribuições | CONSUMO | 5 | 199 | 194 | 1 a 2 | 01/01/2009 | 31/12/2009 | Faixas e classes de consumo de energia, água, gás e comunicação; classificação de item |
| EFD-Contribuições | CST | 4 | 278 | 220 | 1 a 6 | 01/01/2006 | 31/07/2013 | CST de ICMS, IPI, PIS e Cofins |
| EFD-Contribuições | OPER_CREDITO | 4 | 186 | 168 | 2 a 26 | 01/01/2009 | 31/12/2023 | Crédito presumido da agroindústria e CFOP de crédito e devolução |
| EFD-Contribuições | APURACAO | 5 | 87 | 75 | 1 a 7 | 01/01/2002 | 31/03/2023 | Base, tipo e origem de crédito e de ajuste; contribuição apurada |
| EFD-Contribuições | VISAO_DCTF | 2 | 74 | 58 | 4 a 5 | 01/01/2014 | 31/12/2018 | Códigos de receita de PIS/Pasep e Cofins na DCTF |
| Total |  | 86 | 30.469 | 20.207 |  |  |  |  |

A lista completa, com a versão, as colunas, as linhas e as datas de cada uma das 86, está na aba Inventário do anexo.

Outras fontes usadas:

| Fonte | Uso |
|---|---|
| `model.json` (543 entidades) e documento 01 | Conferir o que o dicionário já guarda e os nomes citados |
| Documento 10, seção 18 e `Cad_Cprb_Atividade`, `Cad_Cst`, `Cad_Natureza_Receita_Pis_Cofins` | Natureza da receita, CST, CPRB, vigência de PIS/Cofins |
| Documentos 32, 33, 36 e 38 | Calendário de 2026 e 2027, `Cad_Icms_Codigo_Ajuste` e `Cad_Icms_Obrigacao_Recolher` (propostas), pendências |
| Documento 37 e o resumo da EFD ICMS/IPI | Tabelas externas do Guia da EFD ICMS/IPI (5.1.1, 5.4 e outras) e registros legados C300 a C495 |
| Anexo A da NFS-e nacional (10/12/2025) e lista nacional de serviços (22/01/2026) | Conferir municípios, países e a lista de serviços |

**Limite da leitura.** O documento 37 trata do Guia da EFD ICMS/IPI. Não há manual da EFD-Contribuições entre as fontes, então os números das tabelas do Guia (4.3.x) de cada arquivo são deduzidos pelo conteúdo, e o significado de alguns indicadores (P e R, IND_AJUSTE, IND_ATIV) fica como pendência (P43-01 e P43-02).

**Formato real dos arquivos.** (a) 85 estão em Windows-1252 e só `CFOP_RECEITA` (vazio) em UTF-8; não é ISO-8859-1 estrito, porque aparecem aspas e travessões tipográficos (bytes 0x92, 0x93, 0x94 e 0x96). (b) As descrições do CFOP têm quebra de linha interna: são 637 registros em mais linhas no Contribuições e 648 na tb15236; o leitor junta as linhas contando os separadores. (c) O cabeçalho varia: `versão=N COL1, COL2`, `versão=N cod|desc|dt_ini|dt_fin - Título`, só `versão=N` (tb19, tb131 e tb14) e, em `CONSUMO_TELECOM`, nenhum cabeçalho. (d) Três nomes de arquivo trazem versão diferente da do cabeçalho (energia, enquadramento do IPI, telecom).

**Conferência.** Um script (`valida43.py`) confirmou que todo nome de entidade e de campo existente citado aqui consta do `model.json`; que as entidades dos documentos 33 a 36 que não constam (por exemplo `Cad_Icms_Codigo_Ajuste`) são propostas ainda não consolidadas; que as contagens por decisão do texto são as da planilha; e que o texto não deixa pendência ou decisão sem número.

## 3. O que o dicionário já guarda e o que falta

A tabela diz, por grupo, o que já existe, o que falta e como as tabelas se dividem pelas cinco decisões (J = já coberta, C = carregar em catálogo existente, G = entrada em tabela genérica, E = entidade nova, I = ignorar).

| Grupo | Arquivos | O que já existe no dicionário | O que falta | Decisões |
|---|---|---|---|---|
| Contrib. / APURACAO | 5 | Os domínios `contribuicao_social_pis_cofins` (4.3.5), `tipo_credito_pis_cofins` (4.3.6) e `base_credito_pis_cofins` (4.3.7) em `Cad_Classe_Sistema` | Origem do ajuste (domínio novo) e o ajuste de base com a marca de detalhamento obrigatório | C 3 G 1 E 1 |
| Contrib. / CONSUMO | 5 | Nada | Faixa de consumo com limite, unidade e marca de consolidação; classificação de item | G 1 E 4 |
| Contrib. / CST | 4 | `Cad_Cst` com `ID_Imposto`, `Familia` e `Aplicacao`; domínio `origem_mercadoria` | Separar origem e CST no ICMS; tratar CSOSN 300, 400 e 500 | C 4 |
| Contrib. / GLOBAL | 23 | `Cad_Estado`, `Cad_Municipio`, `Cad_Pais`, `Cad_CFOP`, `Cad_Servico_Tributacao_Nacional`, `Cad_Codigo_Receita` e `_Raiz`, `Cad_Obrigacao_Acessoria`, `Cad_Regra_Vencimento`, domínios `modelo_documento_fiscal` e `enquadramento_ipi` | Produto ANP, benefício de PIS/Cofins, prazo de entrega, versão de leiaute e cinco listas pequenas | J 5 C 4 G 5 E 4 I 5 |
| Contrib. / OPER_CONTRIB | 11 | `Cad_Natureza_Receita_Pis_Cofins` com `_Cst` e `_Classificacao` (NCM de qualquer nível), `Cad_Cprb_Atividade`, `Cad_NCM_Ex_Tipi` | Alíquotas, NCM excluído e Ex da TIPI na natureza; identidade grupo mais código; NCM da CPRB como código | C 5 G 1 E 4 I 1 |
| Contrib. / OPER_CREDITO | 4 | `Cad_CFOP` com `Indicador_Devolucao` e `Indicador_Anulacao` | O uso de cada CFOP no Contribuições e as alíquotas do crédito presumido | E 4 |
| Contrib. / RECEITAS_DEDUCOES | 22 | Nada | Hierarquia de receitas e deduções com atividade, ajuste e tipo | G 1 E 21 |
| Contrib. / VISAO_DCTF | 2 | `Cad_Codigo_Receita` com `Periodicidade` e `Origem_Declaracao` | Só a carga | C 2 |
| ICMS/IPI / TB | 10 | `Cad_CFOP`, `Cad_Cest`, `Cad_Municipio`; `Cad_Icms_Codigo_Ajuste` e `Cad_Icms_Obrigacao_Recolher` como propostas do documento 33 | Versão de leiaute, listas de receita, obrigação, tipo de crédito e usina; ajuste dos códigos do documento 33 | J 1 C 2 G 4 E 2 I 1 |

**Já está resolvido no documento 38.** O item "tabela de CFOP" (seção 5, junto de PL_010g, schema do evento 110300 e IT 2026.001) fica resolvido em códigos, textos e vigência pela tb15236; os indicadores de `Cad_CFOP` continuam pedindo a tabela do Portal da NF-e (P43-14). O item das tabelas externas da EFD ICMS/IPI fica resolvido só em parte: tb1875 traz os códigos genéricos de ajuste (5.1.1) e tb19 a lista de obrigações; faltam os códigos de cada UF e as demais tabelas (P43-04).

## 4. Abordagem proposta

### 4.1 Três caminhos

| Caminho | Como seria | Problema | Veredito |
|---|---|---|---|
| A. Genérica: `Cad_Efd_Tabela_Externa` e `Cad_Efd_Tabela_Externa_Item` | Uma entidade de cabeçalho por tabela e uma de itens com código, descrição, vigência e colunas extras em texto | Repete `Cad_Tabela_Oficial` (cabeçalho e carga) e `Cad_Classe_Sistema` (itens com vigência). As colunas extras em texto perdem tipo e chave estrangeira (NCM, alíquota, CST) | Não |
| B. Uma entidade para cada tabela | 86 entidades | Explode o dicionário: 48 das 86 têm só código, descrição e as duas datas | Não |
| C. Híbrida | Cabeçalho e carga em `Cad_Tabela_Oficial`; lista simples em `Cad_Classe_Sistema`; catálogo que já existe recebe as linhas; entidade específica só onde há atributo, relação ou hierarquia | Exige 14 domínios novos, 11 entidades novas e 13 alterações pequenas | **Sim** |

Das 86 tabelas, 48 têm só quatro colunas (código, descrição e as duas datas); as outras 38 trazem colunas extras (NCM, alíquota, grupo, periodicidade, indicador). As colunas de cada arquivo estão na aba Inventário.

### 4.2 Cabeçalho e carga

Cada uma das 86 tabelas ganha uma entrada em `Cad_Tabela_Oficial` (código estável como `sped_contrib_cfop_credito` ou `sped_icms_tb15236`, órgão Receita Federal, `Forma_Atualizacao` ambas, fonte o portal do SPED). Cada carga é uma linha de `Mov_Carga_Tabela_Oficial`, com as contagens de incluídos, alterados e encerrados que o mecanismo já tem. A versão do cabeçalho, o hash, a codificação e as colunas esperadas são campos novos propostos (seção 4.5).

### 4.3 Domínios de `Cad_Classe_Sistema`

Catorze domínios novos, cada um uma lista de código, descrição e vigência. Os valores entram como linhas do domínio, sem tabela nova, e cada linha guarda `ID_Tabela_Oficial` para a carga reconhecer o que é dela e o que o usuário criou.

| Domínio novo | Origem | Linhas no arquivo | Observação |
|---|---|---|---|
| origem_ajuste_pis_cofins | AJ_CONTRIB_CRED | 13 | Origem do ajuste de contribuição ou de crédito. |
| tipo_detalhamento_ajuste_pis_cofins | COD_DETALHAM | 5 | Por documento, por item, por NCM e outros. |
| motivo_dispensa_entrega_efd | MOTIVO_DISPENSA_ENTREGA | 11 | Motivo de dispensa de entrega da escrituração. |
| natureza_acao_judicial_efd | NATUREZA_ACAO_JUDICIAL | 17 |  |
| natureza_processo_administrativo_efd | NATUREZA_PROCESSO_ADM | 7 |  |
| tipo_conhecimento_embarque | TIPO_CT | 22 | AWB, MAWB e outros. |
| tipo_cte_efd | TIPO_CT_E | 12 | Tipo de CT-e e de BP-e; o mesmo código tem versões. |
| classificacao_item_utilidade | CLASSIFICACAO_ITEM | 87 | Código de 4 dígitos; os 2 primeiros agrupam por serviço. |
| origem_deducao_diversa_efd | IND_DED_DIV | 7 |  |
| indicador_atividade_receita_deducao | coluna IND_ATIV (RECEITAS e DEDUCOES) | 6 | Valores 01 a 06; os valores existem no arquivo, a descrição de cada um não (pendência P43-02). |
| obrigacao_icms_recolher | tb19 | 9 | Lista nacional dos códigos de obrigação. |
| tipo_utilizacao_credito_icms | tb14 | 6 | Guarda o código sem o marcador "UF" (01, 21, 41, 61, 81, 99). |
| codigo_receita_icms | tb1316 | 16 | Código de receita de ICMS de 6 dígitos. |
| produto_usina_sucroalcooleira | tb13957 | 5 | Álcool e açúcar da usina. |

Cinco domínios já existem e só recebem linhas:

| Domínio existente | Origem | Linhas |
|---|---|---|
| base_credito_pis_cofins | BC_CRED | 19 |
| tipo_credito_pis_cofins | TIPO_CRED | 34 |
| contribuicao_social_pis_cofins | CS_APUR | 14 |
| modelo_documento_fiscal | MODELOS | 39 |
| origem_mercadoria | CST_ICMS (1º dígito do código) | 9 |

### 4.4 Entidades novas

São 11 entidades. As propostas seguem a convenção do dicionário: prefixo `Cad_`, `ID_X` e `ID_X_Versao` nas que têm vigência, `Vigencia_Inicio` e `Vigencia_Fim` (31/12/9999 quando aberto) e `Motivo_Vigencia`. A regra legal é parâmetro com vigência, tirada do `DT_INI` e do `DT_FIM` do próprio arquivo, nunca código fixo. Os valores legais entram com `Situacao_Dado = provisorio` até o contador validar.

#### Cad_Natureza_Receita_Pis_Cofins_Aliquota

Alíquota de PIS e de Cofins que acompanha uma natureza da receita: percentual, ou valor em reais por unidade de medida (monofásico por unidade, bebidas frias), ou o par de alíquotas P e R de "outras operações". Vigência: sim. Origem: PROD_MONO_ALIQ_DIFER, PROD_MONO_ALIQ_UNID, PROD_ST, OUTROS_ALIQ_DIFER, ALIQ_AGRO_FRIGO.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Natureza_Aliquota | identificador |  |
| ID_Natureza_Aliquota_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| ID_Natureza_Receita | referência (Cad_Natureza_Receita_Pis_Cofins) --- identidade |  |
| Perfil_Aliquota | enumeração {unico, p, r} --- identidade | unico: uma só alíquota. p e r: as colunas _P e _R de OUTROS_ALIQ_DIFER; o significado delas é a pendência P43-02. |
| Forma_Aliquota | enumeração {percentual, por_unidade} | Em por_unidade, o valor está em reais por unidade de medida. |
| Aliquota_Pis | número, opcional | ALIQ_PIS (ou ALIQ_PIS_P e ALIQ_PIS_R). A vírgula decimal do arquivo vira ponto; 4 casas. |
| Aliquota_Cofins | número, opcional | ALIQ_COFIN (ou ALIQ_COF_P e ALIQ_COF_R). |
| ID_Unidade_Medida | referência (Cad_Unidade_Medida), opcional | Obrigatória em por_unidade. O arquivo traz o nome: Litro, Metro Cúbico, Unidade, Tonelada. |
| Situacao_Dado | enumeração {provisorio, validado} | A carga inicial sai provisória até o contador validar (mecanismo do Bloco 3, área de aprovação validacao_dado_legal). |
| ID_Instancia_Aprovacao | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Entra provisória: são alíquotas legais. A alíquota do ERP continua vindo de Cad_Aliquota e do motor de regras; esta entidade é o dado da tabela oficial que alimenta a conferência.

#### Cad_CFOP_Uso_Efd_Contribuicoes

Para que a EFD-Contribuições usa cada CFOP: gerar crédito (com a base do crédito), devolução de compra (anula crédito), devolução de venda (reduz receita) ou receita. Vigência: sim. Origem: CFOP_CREDITO, CFOP_DEVOLUCAO, CFOP_DEVOLUCAO_VENDA, CFOP_RECEITA (vazia).

| Campo | Tipo | Descrição |
|---|---|---|
| ID_CFOP_Uso | identificador |  |
| ID_CFOP_Uso_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| ID_CFOP | referência (Cad_CFOP) --- identidade |  |
| Uso | enumeração {credito, devolucao_compra, devolucao_venda, receita} --- identidade | Um CFOP pode ter mais de um uso. |
| ID_Base_Credito | referência (Cad_Classe_Sistema, domínio = base_credito_pis_cofins), opcional | Só no uso credito (coluna NAT_BC_CRE). |
| Descricao_Receita | texto, opcional | Coluna desc_receita de CFOP_RECEITA (arquivo vazio hoje). |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Cad_CFOP já tem Indicador_Devolucao e Indicador_Anulacao, que dizem o que o CFOP é. Esta entidade diz o que a EFD-Contribuições faz com ele, e muda por ato próprio, com vigência própria.

#### Cad_Faixa_Consumo_Sped

Faixa ou classe de consumo de energia, água, gás e comunicação que decide se o registro da EFD consolida os documentos da faixa ou sai um por documento. Vigência: sim. Origem: CONSUMO_ENERGIA, CONSUMO_AGUA, CONSUMO_GAS, CONSUMO_TELECOM.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Faixa_Consumo | identificador |  |
| ID_Faixa_Consumo_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| Servico | enumeração {energia_eletrica, agua, gas, comunicacao} --- identidade |  |
| Codigo | código (2) --- identidade | Como no arquivo (00 a 99). |
| Descricao | texto | Exatamente como publicada, sem o sufixo de modelos do arquivo de telecomunicações. |
| Perfil_Consumo | texto, opcional | Residencial, comercial/industrial, poder público, outros, quando a descrição diz. |
| Limite_Inferior | número, opcional | Lido da descrição (por exemplo 50,01). |
| Limite_Superior | número, opcional | Lido da descrição; vazio nas faixas "acima de". |
| Unidade_Faixa | enumeração {kwh, reais} | kWh na energia; reais nas demais. |
| Consolida_Documentos | booleano | Verdadeiro quando a descrição começa com "01 registro consolidando". |
| Modelos_Aplicaveis | texto, opcional | Os modelos de documento que vêm depois do ponto e vírgula em CONSUMO_TELECOM (21, 22). |
| Situacao_Dado | enumeração {provisorio, validado} | A carga inicial sai provisória até o contador validar (mecanismo do Bloco 3, área de aprovação validacao_dado_legal). |
| ID_Instancia_Aprovacao | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Os limites e a marca de consolidação são lidos do texto, por isso a carga sai provisória e o texto original fica guardado.

#### Cad_Ajuste_Base_Pis_Cofins

Código de ajuste da base de cálculo de PIS/Cofins e se ele exige detalhamento. Vigência: sim. Origem: COD_AJUS_BASE_CALCULO_CONTRIB.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Ajuste_Base | identificador |  |
| ID_Ajuste_Base_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| Codigo | código (2) --- identidade | COD_AJUSTE. |
| Descricao | texto |  |
| Exige_Detalhamento | booleano | OBRIGA_DET: S vira verdadeiro. O tipo de detalhamento (por documento, item, NCM) está no domínio tipo_detalhamento_ajuste_pis_cofins. |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

#### Cad_Receita_Deducao_Pis_Cofins

Receitas, exclusões e deduções que a EFD-Contribuições pede para pessoas jurídicas de setores específicos (instituições financeiras, seguradoras, previdência e outros), em quatro níveis: grupo, subgrupo, classe e detalhe. Vigência: sim. Origem: GRUPOS_RECEITAS, GRUPOS_DEDUCOES, SUBGRUPOS_RECEITAS, RECEITAS, DEDUCOES, 7 arquivos RECEITAS_GRUPOxxx e 9 arquivos DEDUCOES_GRUPOxxx.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Receita_Deducao | identificador |  |
| ID_Receita_Deducao_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| Tipo | enumeração {receita, deducao} --- identidade | Códigos de receita começam com R e os de dedução com D; o grupo 200, por exemplo, existe nos dois. |
| Nivel | enumeração {grupo, subgrupo, classe, detalhe} --- identidade | Grupo: 3 dígitos. Subgrupo: 4 caracteres (R020). Classe: 5 (R0201). Detalhe: 8 (R0201010). |
| Codigo | código (até 8) --- identidade |  |
| ID_Pai | referência (Cad_Receita_Deducao_Pis_Cofins), opcional | Detalhe aponta a classe (coluna SUBGRUPO do arquivo); classe aponta o subgrupo de mesmo prefixo de 4 caracteres quando ele existe (37 das 64 classes de receita), senão o grupo (coluna GRUPO). |
| Descricao | texto |  |
| Tipo_Deducao | enumeração {geral, especifica}, opcional | TIPO_DEDUC: G ou E. Só em dedução. |
| Indicador_Ajuste | texto (1), opcional | IND_AJUSTE: P ou N; o significado é a pendência P43-02. |
| Aceita_Descricao_Livre | booleano | IND_OUTROS: S vira verdadeiro (linha "outros", em que o declarante descreve). |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

22 arquivos para uma entidade só. Os níveis se separam pelo tamanho do código e pela tabela de origem.

#### Cad_Receita_Deducao_Pis_Cofins_Atividade

Indicadores de atividade (IND_ATIV) a que cada receita ou dedução se aplica. Vigência: não. Origem: coluna IND_ATIV dos arquivos de receita e de dedução.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Receita_Deducao | referência (Cad_Receita_Deducao_Pis_Cofins) --- chave primária (composta) |  |
| ID_Atividade | referência (Cad_Classe_Sistema, domínio = indicador_atividade_receita_deducao) --- chave primária (composta) | Um registro por valor da lista separada por ponto e vírgula (por exemplo 01;06). |

A vigência é a da linha pai.

#### Cad_Produto_Anp

Produto da ANP (combustíveis, lubrificantes, petróleo), usado no código ANP do produto. Vigência: sim. Origem: ANP.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Produto_Anp | identificador |  |
| ID_Produto_Anp_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| Codigo | código (9) --- identidade | COD_COMB. |
| Descricao | texto | DESC_AJUR (o nome da coluna no arquivo vem de outra tabela). |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Cad_Produto_Servico_Dados_Produto.Codigo_Anp deixa de ser código solto e passa a ser referência a esta entidade (ver alterações).

#### Cad_Beneficio_Fiscal_Pis_Cofins

Benefício fiscal de PIS/Cofins com o CST, a natureza da receita e a informação complementar que ele exige (hoje, o Perse). Vigência: sim. Origem: BENEFICIOS_FISCAIS.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Beneficio_Pis_Cofins | identificador |  |
| ID_Beneficio_Pis_Cofins_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| Codigo | código (3) --- identidade | COD_BEN_FIS. |
| Informacao_Complementar | código (3) --- identidade | INF_COMP (101, 102 e 103 no Perse). |
| Descricao | texto |  |
| ID_Cst_Pis | referência (Cad_Cst) | CST_PIS. |
| ID_Cst_Cofins | referência (Cad_Cst) | CST_COFINS. |
| ID_Natureza_Receita | referência (Cad_Natureza_Receita_Pis_Cofins) | NAT_REC (920). |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Não se mistura com Cad_Beneficio_Fiscal_Icms, que é por UF e de ICMS.

#### Cad_Obrigacao_Prazo_Entrega

Data limite de entrega de uma obrigação acessória por competência, como a Receita publica. Quando existe, vale mais que o cálculo de Cad_Regra_Vencimento. Vigência: sim. Origem: DATA_LIMITE_ENTREGA.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Prazo_Entrega | identificador |  |
| ID_Prazo_Entrega_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| ID_Obrigacao | referência (Cad_Obrigacao_Acessoria) --- identidade |  |
| Competencia | data --- identidade | Primeiro dia do mês da competência (MES_ANO 012014 vira 01/01/2014). |
| Data_Limite | data | DATA_LIMIT. |
| Origem | enumeração {arquivo_oficial, regra_calculada, ato_manual} | arquivo_oficial: veio da tabela. regra_calculada: gerada por Cad_Regra_Vencimento onde a tabela não tem a competência. ato_manual: prorrogação digitada. |
| Fundamento_Legal | texto, opcional | O ato da prorrogação, quando houver. |
| Situacao_Dado | enumeração {provisorio, validado} | A carga inicial sai provisória até o contador validar (mecanismo do Bloco 3, área de aprovação validacao_dado_legal). |
| ID_Instancia_Aprovacao | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| Vigencia_Inicio | data | DT_INI como publicado. |
| Vigencia_Fim | data | DT_FIM como publicado. Nos 150 registros do arquivo é 31/12 do quinto ano depois do ano do prazo, ou seja, o horizonte de decadência; ver seção 7. |
| Motivo_Vigencia | texto, opcional | Por exemplo, "prorrogação" quando uma nova data substitui a anterior da mesma competência. |

A competência de 02, 03 e 04/2020 tem a mesma data (14/07/2020), diferente da que a regra dá; o arquivo não cita o ato.

#### Cad_Obrigacao_Leiaute_Versao

Versões do leiaute de cada escrituração e o código que o arquivo leva no registro 0000, com a vigência de cada uma. Vigência: sim. Origem: VERSOES_LEIAUTE, tb17816.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Leiaute_Versao | identificador |  |
| ID_Leiaute_Versao_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| ID_Obrigacao | referência (Cad_Obrigacao_Acessoria) --- identidade | SPED_FISCAL ou SPED_CONTRIBUICOES. |
| Codigo_Versao_Arquivo | código (3) --- identidade | COD_LEI/COD_VER: 002, 003, ... 021. |
| Numero_Leiaute | texto | VERSAO: 1.13, 1.20 ou 101. Não é único: no Contribuições o 101 aparece nos cinco códigos (002 a 006). |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

A versão 1.20 da EFD ICMS/IPI já está cadastrada no arquivo com início em 01/01/2027, sem fim.

#### Cad_Obrigacao_Decadencia

Parâmetro do prazo de decadência: quantos anos e contados de quando, por obrigação ou por tributo. Vigência: sim. Origem: nenhuma carga: o arquivo PRAZO_DECADENCIA tem uma linha só, e a regra é inferida de DATA_LIMITE_ENTREGA e entra provisória.

| Campo | Tipo | Descrição |
|---|---|---|
| ID_Decadencia | identificador |  |
| ID_Decadencia_Versao | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| ID_Obrigacao | referência (Cad_Obrigacao_Acessoria), opcional |  |
| ID_Imposto | referência (Cad_Imposto), opcional | Vazio quando vale para a obrigação inteira. |
| Anos_Decadencia | número | 5 nos arquivos. |
| Base_Contagem | enumeração {ano_do_prazo_de_entrega, exercicio_seguinte_ao_fato_gerador, data_do_fato_gerador} | A regra observada nos arquivos é ano_do_prazo_de_entrega: 31/12 do quinto ano depois do ano do prazo. |
| Fundamento_Legal | texto, opcional | O contador informa; o arquivo não traz. |
| Situacao_Dado | enumeração {provisorio, validado} | A carga inicial sai provisória até o contador validar (mecanismo do Bloco 3, área de aprovação validacao_dado_legal). |
| ID_Instancia_Aprovacao | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| Vigencia_Inicio | data | Primeiro dia em que esta versão vale (DT_INI da tabela oficial). |
| Vigencia_Fim | data | Último dia em que esta versão vale; 31/12/9999 quando o DT_FIM vem vazio. |
| Motivo_Vigencia | texto, opcional | Por que esta versão foi criada (por exemplo, "correção da fonte, versão 38 para 39"). |

Nasce de D-N77. O documento 10 já fala em 5 anos de decadência para retificar PIS/Cofins depois de 2027.

### 4.5 Alterações em entidades que já existem

São propostas. O `model.json` não foi tocado.

| Entidade | Alteração proposta | Por quê | Tabelas |
|---|---|---|---|
| Cad_Tabela_Oficial | Campos novos: Familia_Fonte (texto: efd_contribuicoes ou efd_icms_ipi), Codigo_Tabela_Fonte (texto: 144, tb15236) e Colunas_Esperadas (texto). | Uma entrada por tabela SPED, com a assinatura de colunas que a carga confere (D-N73). | as 86 |
| Mov_Carga_Tabela_Oficial | Campos novos: Versao_Publicada (texto, do cabeçalho "versão=N"), Hash_Arquivo (texto, SHA-256), Codificacao_Origem (enumeração {utf8, windows_1252}), Linhas_Lidas, Linhas_Vigentes, Linhas_Ausentes (números). | Conferência de versão e de conteúdo; Linhas_Ausentes conta o que sumiu do arquivo novo (D-N80). | as 86 |
| Cad_Classe_Sistema | Dominio ganha 14 valores novos (seção 4.3) e passa a aceitar ID_Tabela_Oficial (referência, opcional) para dizer de qual carga a linha veio. | Listas simples não precisam de entidade própria (D-N74); a origem permite proteger a edição do usuário. | 13 tabelas + IND_ATIV |
| Cad_Natureza_Receita_Pis_Cofins | Codigo passa de código (3) para código (até 6) e a identidade passa a ser ID_Grupo_Natureza mais Codigo. O domínio grupo_natureza_receita ganha 9 valores, um por arquivo de NCM por tratamento. | O código 101 existe em nove tabelas com sentidos diferentes (93 dos 574 códigos repetem) e os produtos de bebidas frias têm 6 dígitos (D-N75). | 9 de OPER_CONTRIB e OPER_CREDITO |
| Cad_Natureza_Receita_Pis_Cofins_Classificacao | Campos novos: Tipo_Vinculo (enumeração {inclui, exclui}) e ID_Ex_Tipi (referência a Cad_NCM_Ex_Tipi, opcional). | NCM_EX lista NCMs excluídos e EX_IPI traz o número do Ex da TIPI (D-N75). | colunas NCM, NCM_EX, EX_IPI |
| Cad_Cprb_Atividade | Campo novo: ID_Classificacao (referência a Cad_Classificacao_Mercadoria, opcional). ID_Nomenclatura fica para a nomenclatura. | Hoje o campo do NCM aponta a nomenclatura (NCM como um todo), não o código; em 10.036 das 10.085 linhas o COD_ATV é o NCM de 8 dígitos. | COD_ATIVIDADE |
| Cad_Regra_Vencimento | Campo novo: ID_Obrigacao (referência a Cad_Obrigacao_Acessoria, opcional). | Hoje a regra só sabe a origem em uma lista fechada (esocial, reinf, mit, das...) e a EFD fica em "outra" (D-N77). | DATA_LIMITE_ENTREGA |
| Cad_Cst | Para o ICMS, Codigo guarda só o CST de 2 dígitos ou o CSOSN de 3, e Familia aceita csosn. A origem (0 a 8) fica no domínio origem_mercadoria, que já existe. | O código de 3 dígitos do arquivo mistura origem e CST e colide com os CSOSN 300, 400 e 500 (D-N78). | CST_ICMS |
| Cad_Municipio | A regra do dígito verificador de Codigo_IBGE passa a avisar, e não a rejeitar, para 9 códigos oficiais que não a cumprem (2201919, 2201988, 2202251, 2611533, 3117836, 3152131, 4305871, 5203939, 5203962). | São municípios reais do IBGE que falham no cálculo (D-N78). | tb16896, MUNICIPIOS |
| Cad_Produto_Servico_Dados_Produto | Codigo_Anp (código de 9) vira ID_Produto_Anp (referência a Cad_Produto_Anp). | Troca o código solto por catálogo conferido, com vigência. | ANP |
| Cad_Cest | Nenhum campo novo. A carga ignora a descrição quando ela é o aviso "Verificar, para o CEST, a descrição vigente...", e a descrição vem do Convênio ICMS 142/18. | 1.038 das 1.038 linhas vigentes têm esse aviso no lugar da descrição. | tb16643 |
| Cad_Icms_Codigo_Ajuste (proposta do documento 33) | ID_Estado passa a opcional (códigos genéricos valem para todas as UFs); Tipo_Apuracao separa difal e fcp (hoje difal_fcp) e Natureza ganha controle_extra_apuracao. | tb1875 traz Difal e FCP em códigos separados desde 01/01/2017 e o código de controle extra-apuração (UF099999). | tb1875 |
| Cad_Icms_Obrigacao_Recolher (proposta do documento 33) | Codigo_Obrigacao vira referência ao domínio obrigacao_icms_recolher; ID_Estado fica só para o Codigo_Receita de cada UF. | tb19 é a lista nacional dos 9 códigos de obrigação; só o código de receita é por UF. | tb19 |

### 4.6 Ligações com o que já existe

| Do arquivo | Para | Como |
|---|---|---|
| CFOP (tb15236) | `Cad_CFOP` | `CFOP` vira `Codigo_CFOP`; `DESC_CFOP` vira `Titulo` (é a denominação curta). A `Descricao` completa e os indicadores não vêm daqui. Os 10 códigos com texto novo desde 01/06/2022 e o 5929 viram versões |
| CFOP de crédito e devolução | `Cad_CFOP_Uso_Efd_Contribuicoes` | Referência a `Cad_CFOP`; `NAT_BC_CRE` aponta o domínio `base_credito_pis_cofins` |
| CST_PIS, CST_COFINS, CST_IPI, CST_ICMS | `Cad_Cst` | Por `ID_Imposto`; a direção (`Aplicacao`) vem da faixa do código, que o arquivo não traz |
| NCM de 2 a 8 dígitos | `Cad_Classificacao_Mercadoria` | O comprimento do código dá o nível (2 capítulo, 4 posição, 5 e 6 subposição, 7 item, 8 subitem) |
| EX_IPI | `Cad_NCM_Ex_Tipi` | `Numero_Ex` com a NCM da linha; combinação que a TIPI não tem vira pendência da carga |
| Naturezas e benefício | `Cad_Natureza_Receita_Pis_Cofins`, `Cad_Beneficio_Fiscal_Pis_Cofins` | O benefício aponta CST e natureza; a natureza 920 (Perse) existe em `PROD_ALIQ_ZERO` com CST 06 no benefício |
| Códigos de receita | `Cad_Codigo_Receita_Raiz` e `Cad_Codigo_Receita` | Raiz de 4 dígitos (F600) e código de 6 (P200, DCTF) |
| Datas limite | `Cad_Obrigacao_Acessoria`, `Cad_Regra_Vencimento`, `Cad_Feriado` | Seção 7 |

## 5. Tabelas de NCM por tratamento

Nove arquivos dizem, por código de natureza da receita, a lista de NCMs a que o tratamento se aplica e, em cinco deles, a alíquota. Oito estão em `OPER_CONTRIB` e correspondem às tabelas 4.3.10 a 4.3.17 que o documento 10 cita (qual arquivo é qual número é a pendência P43-01); o nono, `ALIQ_AGRO_FRIGO`, está em `OPER_CREDITO` e traz alíquotas de crédito presumido.

| Tratamento | Arquivo | Linhas | Códigos | Vigentes | Linhas com NCM | NCMs listados | Linhas com NCM_EX | Linhas com EX_IPI | Alíquota |
|---|---|---|---|---|---|---|---|---|---|
| Monofásico, alíquotas diferenciadas | PROD_MONO_ALIQ_DIFER | 193 | 64 | 60 | 106 | 172 | 1 | 49 | percentual |
| Monofásico, alíquota por unidade | PROD_MONO_ALIQ_UNID | 1.342 | 439 | 43 | 128 | 186 | 0 | 54 | reais por unidade |
| Substituição tributária | PROD_ST | 14 | 14 | 12 | 3 | 3 | 0 | 0 | percentual |
| Alíquota zero | PROD_ALIQ_ZERO | 158 | 118 | 97 | 38 | 85 | 2 | 10 | não |
| Isenção | OPER_COM_ISENCAO | 16 | 16 | 11 | 1 | 27 | 0 | 0 | não |
| Sem incidência | OPER_SEM_INCIDENCIA | 10 | 10 | 10 | 0 | 0 | 0 | 0 | não |
| Suspensão | OPER_COM_SUSPENSAO | 60 | 53 | 43 | 2 | 30 | 1 | 0 | não |
| Outras, alíquotas diferenciadas | OUTROS_ALIQ_DIFER | 66 | 52 | 50 | 0 | 0 | 0 | 0 | percentual (P e R) |
| Crédito presumido agroindústria e frigorífico | ALIQ_AGRO_FRIGO | 38 | 29 | 20 | 18 | 75 | 2 | 0 | percentual |

**Como a tabela é lida.** Cada linha é um código de natureza com sua descrição, a vigência da linha, uma lista de NCMs separados por ponto e vírgula e, às vezes, as alíquotas. A lista aceita códigos de 2 a 8 dígitos, que são capítulo, posição, subposição, item e subitem; o dicionário já guarda NCM em qualquer nível (`Cad_Natureza_Receita_Pis_Cofins_Classificacao`). No conjunto, só 296 das 1.897 linhas trazem NCM; nas demais o tratamento é descrito só por texto e a ligação com o produto fica no cadastro da mercadoria.

**Como alimentam o CST e a alíquota.** O arquivo não traz o CST. O vínculo vem da natureza: `Cad_Natureza_Receita_Pis_Cofins_Cst` liga cada natureza aos CST em que ela é obrigatória (04 a 09, segundo o documento 10). Há uma confirmação no arquivo `BENEFICIOS_FISCAIS`: o Perse tem CST 06 e natureza 920, que está em `PROD_ALIQ_ZERO`. A alíquota entra no ERP em `Cad_Aliquota` e no motor de regras; o valor da tabela oficial serve de conferência e fica em `Cad_Natureza_Receita_Pis_Cofins_Aliquota`, provisório.

**Vigência por NCM e por NCM_EX e EX_IPI.** A vigência é da linha, não de cada NCM: a linha é o conjunto de NCMs que valia naquele período. Para ter vigência por NCM, a carga abre a lista em um registro por NCM, e cada um herda `DT_INI` e `DT_FIM` da linha. Quando a lista muda, a Receita publica uma linha nova com a lista nova, e a carga encerra a antiga. O `NCM_EX` é uma lista de NCMs **excluídos** (só 6 linhas, em `PROD_MONO_ALIQ_DIFER`, `PROD_ALIQ_ZERO`, `OPER_COM_SUSPENSAO` e `ALIQ_AGRO_FRIGO`; em 5 delas são NCMs, como 30039056 excluído do 3003, e a sexta, `PROD_ALIQ_ZERO` 309, traz "01", que parece um Ex na coluna errada) e vira `Tipo_Vinculo = exclui` com a mesma vigência. O `EX_IPI` é o **número do Ex da TIPI** (113 linhas); vira `ID_Ex_Tipi`. Quando a linha tem várias NCMs e um só Ex, o arquivo não diz a qual pertence (17 linhas): a carga o grava em todas e confere contra `Cad_NCM_Ex_Tipi`, e o que a TIPI não tiver vira pendência (P43-10).

**Um exemplo.** O código 112 (álcool) em `PROD_MONO_ALIQ_DIFER` tem, de 01/05/2025 em diante, duas linhas do mesmo período e com as mesmas alíquotas (5,25 e 24,15): uma com as NCMs 2207.10.00 e 2207.20.10 e outras, e outra com a NCM 2208.90.00 e Ex 01. A carga as junta em uma natureza com dois grupos de NCM, um deles com Ex.

**Pontos de atenção.**

- A identidade da natureza é grupo mais código (V1). `PROD_MONO_ALIQ_UNID` mistura 203 linhas de 3 dígitos (132 códigos, naturezas) e 1.139 de 6 dígitos (produtos de bebidas frias por embalagem, como 930001, com alíquota em reais por litro e 1.256 das 1.342 linhas em litro). O documento 10 cita a tabela 4.3.10 para bebidas frias, mas elas estão neste arquivo (V7).
- Há históricos longos: `PROD_MONO_ALIQ_UNID` tem 1.342 linhas e só 43 vigentes, por causa das mudanças de alíquota de combustíveis. O óleo diesel (102) tem a última linha de 12/03/2026 a 31/05/2026, com 0,01 e 0,05 por metro cúbico, e nada depois (P43-08).
- Quatro linhas de `PROD_MONO_ALIQ_DIFER` (códigos 150 a 153, desde 01/03/2026) terminam em 31/12/2026. O Perse (920, em `PROD_ALIQ_ZERO`) termina em 28/02/2027 e o 921 de `OUTROS_ALIQ_DIFER`, em 31/12/2027. São datas do arquivo, guardadas como estão.
- `COD_ATIVIDADE` (CPRB) também é lista de NCM, mas por código: o `COD_ATV` de 8 dígitos é o próprio NCM em 10.036 das 10.085 linhas, e `NCM_ATV` vem vazio em todas. As outras 49 têm código de atividade que começa com zeros (por exemplo 00000100, transporte ferroviário de passageiros). O mesmo código muda de alíquota ao longo do tempo (4.956 códigos em 10.085 linhas; vigentes 2.907), o que `Cad_Cprb_Atividade` já comporta por versão. Falta o campo do NCM como código (V11) e o `Codigo_Receita`, que o arquivo não traz.

## 6. Receitas, deduções, créditos, ajustes e códigos de receita

### 6.1 Receitas e deduções

São 22 arquivos, 21 deles em hierarquia de quatro níveis (o 22º, `IND_DED_DIV`, é lista simples), usada por pessoas jurídicas de setores específicos, segundo `GRUPOS_RECEITAS`: componentes do sistema financeiro (100 e 700), corretoras autônomas de seguros (200), seguradoras, capitalização e previdência privada (300), entidades fechadas de previdência complementar (400), operadoras de plano de saúde (500) e securitização de crédito (600). O dicionário não tem nada equivalente.

| Nível | Arquivos | Código | Linhas |
|---|---|---|---|
| Grupo | GRUPOS_RECEITAS, GRUPOS_DEDUCOES | 3 dígitos (receitas 100 a 700; deduções 000 a 700 na tabela de grupos, e 800 só no arquivo de detalhe) | 15 |
| Subgrupo | SUBGRUPOS_RECEITAS | 4 caracteres (R020) | 15 |
| Classe | RECEITAS, DEDUCOES | 5 caracteres (R0201, D0001) | 184 |
| Detalhe | 7 arquivos RECEITAS_GRUPOxxx e 9 DEDUCOES_GRUPOxxx | 8 caracteres (R0201010) | 460 |

A ligação é pela coluna `SUBGRUPO` dos arquivos de detalhe: ela aponta a classe de 5 caracteres (63 das 64 classes citadas nas receitas existem em `RECEITAS`, e as 65 citadas nas deduções existem em `DEDUCOES`). A classe aponta o subgrupo de mesmo prefixo de 4 caracteres, que existe para 37 das 64 classes de receita, e senão o grupo pela coluna `GRUPO`; em todos os 37 casos o grupo coincide. Os códigos de dedução não têm tabela de subgrupos.

Dos 104 códigos de classe de receita, 65 estão vigentes (grupos 100 a 600) e 39 terminaram em 31/12/2013 ou 31/01/2014 (os 15 do grupo 700 e parte dos grupos 300, 400 e 500), pouco antes de os arquivos de detalhe começarem, em 01/01/2014 em 450 de 460 linhas. A vigência de cada linha é que diz o que vale em cada competência. O grupo 800 de deduções (6 linhas de detalhe) não consta de `GRUPOS_DEDUCOES`: a carga cria o grupo a partir do arquivo de detalhe e registra aviso (V8).

Outras colunas: `IND_ATIV` lista as atividades a que o código se aplica (valores 01 a 06 separados por ponto e vírgula; viram uma linha filha), `IND_AJUSTE` vale P (438 das 460 linhas de detalhe) ou N (22), cujo significado é a pendência P43-02, `IND_OUTROS` marca a linha "outros" (S ou N) e `TIPO_DEDUC` vale G (7 linhas) ou E (73). `IND_DED_DIV` (7 linhas) é lista simples e vira o domínio `origem_deducao_diversa_efd`. Há um defeito de arquivo: os grupos 100 e 700 de `GRUPOS_RECEITAS` têm a mesma descrição (componentes do sistema financeiro).

### 6.2 Natureza do crédito, tipo de crédito e contribuição apurada

Três listas pequenas que o dicionário já tem como domínios: `BC_CRED` (19 linhas, 18 vigentes), `TIPO_CRED` (34 linhas, 25 vigentes) e `CS_APUR` (14 linhas). Entram como linhas dos domínios existentes. O que o arquivo acrescenta é o histórico: os códigos 106, 206 e 306 têm três versões (a do meio dura um dia, 11/03/2022) e os 199, 299 e 399 acabam em 31/03/2023; o código 14 de `BC_CRED` muda de texto em 22/12/2022. Tudo isso é versão, e a carga não pode tratar como duplicata.

Três tabelas de CFOP dizem o que o Contribuições faz com cada código: `CFOP_CREDITO` (89 CFOPs de entrada que geram crédito, cada um com a base `NAT_BC_CRE`), `CFOP_DEVOLUCAO` (43 CFOPs de saída de devolução de compra e anulação de valor) e `CFOP_DEVOLUCAO_VENDA` (16 de devolução de venda). Todos existem na lista de CFOP. Elas viram uma entidade só, `Cad_CFOP_Uso_Efd_Contribuicoes`, e `CFOP_RECEITA` (vazia) cabe nela quando vier com linhas.

### 6.3 Ajustes

Três famílias de ajuste, de naturezas diferentes:

| Tabela | O que é | Destino |
|---|---|---|
| `AJ_CONTRIB_CRED` (13 linhas) | Origem do ajuste de contribuição ou de crédito: ação judicial, processo administrativo, legislação, RTT, estorno; os códigos 10 a 12 (redução linear de incentivos, desde 01/04/2026) são os mais novos | Domínio `origem_ajuste_pis_cofins` |
| `COD_AJUS_BASE_CALCULO_CONTRIB` (7 linhas) | Ajuste da base de cálculo, com `OBRIGA_DET` (exige detalhamento) e vigência desde 2002 | `Cad_Ajuste_Base_Pis_Cofins` |
| `COD_DETALHAM` (5 linhas) | Tipo de detalhamento exigido: documento fiscal, item, NCM, cliente ou outros critérios | Domínio `tipo_detalhamento_ajuste_pis_cofins` |
| tb1875 (31 linhas) | Códigos genéricos de ajuste da apuração do ICMS: `UF` + tipo (0 próprio, 1 ST, 2 Difal, 3 FCP) + natureza (0 outros débitos, 1 estorno de crédito, 2 outros créditos, 3 estorno de débito, 4 dedução, 5 débito especial, 9 controle) + 9999 | `Cad_Icms_Codigo_Ajuste` (documento 33), com os ajustes da seção 4.5 |
| tb14 (6 linhas) | Tipo de utilização de crédito: dedução, compensação, transferência, restituição, estorno, outros | Domínio `tipo_utilizacao_credito_icms` |

A tb1875 mostra que o Difal e o FCP eram um só código em 2016 (os seis `UF20` a `UF25`, de 01/01/2016 a 31/12/2016, encerrados) e passam a ser dois a partir de 01/01/2017 (Difal `UF2x`, FCP `UF3x`); o documento 33 ainda os junta em `difal_fcp` (V4). O código `UF099999` (controle do ICMS extra-apuração) também não está na lista de naturezas do documento 33. A sigla `UF` é marcador: a carga gera o código de cada estado trocando-a pela sigla, ou guarda o genérico sem estado (D-N77 e seção 4.5).

### 6.4 Códigos de receita e DCTF

| Arquivo | Linhas | Código | Destino | Observação |
|---|---|---|---|---|
| COD_REC_F600 | 27 | 4 dígitos (0067, 5952, 6190) | `Cad_Codigo_Receita_Raiz` | Retenção na fonte. Zeros à esquerda preservados, como o dicionário prevê |
| COD_REC_P200 | 8 | 6 dígitos (298501) | `Cad_Codigo_Receita` | CPRB. Periodicidade "Mensal" em 6 e "mensal" em 2 |
| VISAO_DCTF / CONTRIBUICOES_COFINS | 36 | 6 dígitos (585601) | `Cad_Codigo_Receita` | 29 mensais, 5 "Diária" e 2 com "-" |
| VISAO_DCTF / CONTRIBUICOES_PISPASEP | 38 | 6 dígitos (691201) | `Cad_Codigo_Receita` | 33 mensais e 5 "Diária"; o 810908 está sem "SCP" na descrição |
| tb1316 | 16 | 6 dígitos (100013) | Domínio `codigo_receita_icms` | Receita de ICMS; falta confirmar o campo da EFD em que é usada (P43-05) |
| tb19 | 9 | 3 dígitos (000 a 006, 090, 999) | Domínio `obrigacao_icms_recolher` | Lista nacional; o documento 33 passa a apontar para ela |

A carga normaliza a periodicidade para o enum de `Cad_Codigo_Receita` (`mensal`, `diaria`) e deixa vazio quando o arquivo traz "-". `Origem_Declaracao` e `Grupo_Tributo_Mit` não vêm destes arquivos; seguem das outras fontes do documento 10.

## 7. Calendário de entrega, versões de leiaute e decadência

### 7.1 Data limite de entrega

`DATA_LIMITE_ENTREGA` (versão 49) tem uma linha por competência, de 01/2014 a 06/2026: 150 linhas, sem lacuna. Cada linha traz a competência (`MES_ANO`, como 012014), a data limite e um `DT_INI` e `DT_FIM`. O `DT_INI` é sempre 01/01/2019.

**A data é calculável.** A regra é o décimo dia útil do segundo mês seguinte à competência, contando como não úteis os sábados, domingos e os feriados bancários (inclusive Carnaval e Corpus Christi, e o 20 de novembro a partir de 2024). Com ela, 147 das 150 datas batem. Sem contar o Corpus Christi, só 143 batem, o que mostra que ele conta como dia não útil.

| Competência | Data no arquivo | Data pela regra |
|---|---|---|
| 02/2020 | 14/07/2020 | 15/04/2020 |
| 03/2020 | 14/07/2020 | 15/05/2020 |
| 04/2020 | 14/07/2020 | 15/06/2020 |

As três competências têm a mesma data, o que indica prorrogação; o arquivo não cita o ato (P43-09). A regra existe no dicionário: `Cad_Regra_Vencimento` com `Finalidade = entrega_declaracao`, `Referencia_Fim = fim_do_mes`, `Meses_Deslocamento = 2`, `Tipo_Dia = dias_uteis_apos` e `Dias_Uteis_Apos = 10`. Falta ligá-la à obrigação (campo `ID_Obrigacao`).

**Proposta (D-N77).** A data publicada vale mais que o cálculo: `Cad_Obrigacao_Prazo_Entrega` guarda a data de cada competência, com `Origem = arquivo_oficial`; onde não houver linha, o ERP gera a data pela regra e marca `regra_calculada`; uma prorrogação digitada entra como `ato_manual` e vira nova versão da competência. Os dois caminhos entram provisórios até o contador validar.

**O arquivo está atrasado.** Não há competência depois de 06/2026. Em 06/10/2026 já deveriam existir as competências 07, 08 e 09/2026 (P43-08). Até a versão nova chegar, o ERP usa a regra.

### 7.2 Decadência

Em 150 de 150 linhas, o `DT_FIM` é o 31/12 do quinto ano depois do ano da data limite. Para 01/2014, cuja data limite é 18/03/2014, o `DT_FIM` é 31/12/2019. Não é o fim da vigência do prazo (V12): é o horizonte de decadência de cinco anos, que o programa do SPED usa para guardar a linha. Das 150 linhas, 68 ainda estão dentro do horizonte e 82 já terminaram, e 56 vão até 2027 a 2031.

`PRAZO_DECADENCIA` tem uma só linha (competência 01/2012, decadência em 01/01/2018), encerrada por ela mesma (`DT_FIM` = 01/01/2012). Ela é coerente com a regra do `DT_FIM` acima (o prazo de 2012 mais 5 anos vai a 31/12/2017, e a decadência cai no dia seguinte) e não serve como tabela. Por isso a decadência vira parâmetro, `Cad_Obrigacao_Decadencia`: 5 anos, base de contagem `ano_do_prazo_de_entrega`, por obrigação ou tributo, com vigência. O documento 10 já fala em 5 anos de decadência para retificar PIS/Cofins depois de 2027. O fundamento legal e a base de contagem são do contador (P43-13); entra provisório.

### 7.3 Versões de leiaute

| Arquivo | Linhas | Versões | Vigente hoje | Futura |
|---|---|---|---|---|
| `VERSOES_LEIAUTE` (EFD-Contribuições, v6) | 5 | código 002 a 006, versão 101 | código 006, versão 101, desde 01/01/2020, sem fim | — |
| tb17816 (EFD ICMS/IPI, v21) | 20 | código 002 a 021, versões 1.01 a 1.20 | código 020, versão 1.19, de 01/01/2026 a 31/12/2026 | código 021, versão 1.20, a partir de 01/01/2027, sem fim |

No Contribuições o número da versão (101) repete nos cinco códigos de arquivo (002 a 006), por isso `Cad_Obrigacao_Leiaute_Versao` tem `Codigo_Versao_Arquivo` como identidade e `Numero_Leiaute` como texto. A tb17816 já traz a versão 1.20 do SPED Fiscal com início em 01/01/2027: indica, no próprio arquivo, que a EFD ICMS/IPI segue em 2027.

`Cad_Obrigacao_Acessoria` já tem `Vigencia_Inicio` e `Vigencia_Fim` e códigos `SPED_FISCAL` e `SPED_CONTRIBUICOES`. As versões de leiaute, os prazos e a decadência apontam para ela, o que dá o encadeamento obrigação, versão, competência, prazo.

## 8. Itens de consumo e classificação

Os quatro arquivos de consumo decidem como o registro da escrituração é gerado: um registro que consolida os documentos de uma faixa, ou um registro por documento. Têm a mesma forma, código de 2 dígitos e descrição, mas a faixa muda de unidade.

| Arquivo | Linhas | Vigentes | Faixa por | Observações |
|---|---|---|---|---|
| CONSUMO_ENERGIA (v2.0) | 25 | 20 | kWh | Dois espaços de código: 00 a 99 (consumo por faixa; 5 linhas residenciais encerradas em 31/12/2009) e 01 a 08 (classes, desde 01/01/2010); o código 01 existe nos dois |
| CONSUMO_AGUA (v1.0) | 26 | 26 | reais | Residencial e comercial/industrial, de "até R$ 50,00" a "acima de R$ 1.000,01" |
| CONSUMO_GAS (v1.0) | 26 | 26 | reais | Igual à água |
| CONSUMO_TELECOM (sem cabeçalho) | 35 | 35 | reais | A descrição termina em ";21;22" ou ";22": são os modelos a que a linha se aplica, e não fazem parte do texto |

`Cad_Faixa_Consumo_Sped` guarda a descrição como publicada e, ao lado, os valores lidos dela (limites, unidade, marca de consolidação e modelos). Como a leitura é de texto, a carga sai provisória e o contador confere uma amostra. O desenvolvimento de telas e da geração desses registros só começa quando houver cliente que precise (D-N79).

`CLASSIFICACAO_ITEM` (87 linhas, versão 2.0) classifica o item dos documentos de telecomunicação e comunicação (assinatura, habilitação, serviço medido, interconexão e outros; o tipo 06 é energia elétrica) por código de 4 dígitos; os 2 primeiros são o tipo de serviço (01 a 11) e os 2 últimos o item. É lista simples e vira o domínio `classificacao_item_utilidade`.

Duas listas de documentos de transporte seguem o mesmo caminho de domínio: `TIPO_CT` (22 linhas: AWB, MAWB e outros) vira `tipo_conhecimento_embarque`, e `TIPO_CT_E` (12 linhas) vira `tipo_cte_efd`, com o mesmo código em até três versões (0, 3 e 4) e uma versão de um dia (código 4, em 01/10/2024), que a carga não pode tratar como erro. O texto de `TIPO_CT` traz erros de digitação ("NÂO IATA", "MNAO IATA"), que a carga preserva e registra como aviso.

## 9. Tabelas obsoletas ou duplicadas

Sete tabelas não são carregadas. Todas ficam registradas em `Cad_Tabela_Oficial` com a versão lida, para a carga futura reconhecer se mudarem.

| Tabela | Família | Linhas | O que é | Motivo |
|---|---|---|---|---|
| SERVICO | EFD-Contribuições | 193 | Lista de serviços (versão antiga, sem ponto) | Os 193 códigos (101, 102, ...) existem com a mesma descrição em SERVICO_LCP_116, que tem 200 itens e é de 2015. Subconjunto exato; não carregar. |
| CFOP | EFD-Contribuições | 637 | CFOP (versão do SPED Contribuições) | Duplicada pela tb15236 (EFD ICMS/IPI), que é mais nova (versão 14 contra 9) e traz os mesmos 619 códigos vigentes; 12 descrições diferem (11 de conteúdo e 1 só de espaço no fim). Não carregar; ver D-N76. |
| PRAZO_DECADENCIA | EFD-Contribuições | 1 | Prazo de decadência | Uma só linha (competência 01/2012, decadência em 01/01/2018), já encerrada por ela mesma (DT_FIM = 01/01/2012). Serve de exemplo da regra, não de tabela. |
| MUNICIPIOS | EFD-Contribuições | 5.575 | Municípios (versão do SPED Contribuições) | Duplicada pela tb16896 (EFD ICMS/IPI, versão 20 contra 10), que já traz os mesmos 5.572 códigos vigentes e mais o 9999998. Ver D-N76 e o item de municípios. |
| tb131 | EFD ICMS/IPI | 21 | Totalizadores parciais da redução Z (ECF) | 21 linhas, sem fim no arquivo. É a tabela do cupom fiscal emitido por ECF, que o resumo da EFD (documento de apoio ao 37) trata como legado (C300 a C495). Reavaliar se o desenho passar a gerar esses registros. |
| MENSAGENS_USUARIO | EFD-Contribuições | 0 | Mensagens ao usuário do programa validador | Arquivo sem nenhuma linha (só cabeçalho). Não tem função no ERP. |
| CFOP_RECEITA | EFD-Contribuições | 0 | CFOP por tipo de receita | Arquivo vazio: só cabeçalho (e o único em UTF-8). Registrar a versão no controle de cargas e reavaliar quando vier com linhas. |

**Pares e conjuntos que se sobrepõem.** (a) CFOP: as duas listas vigentes são iguais (619 códigos), a do ICMS/IPI é a versão 14 e a do Contribuições a 9; entre as vigentes, 12 descrições diferem (10 pelo texto sobre o MEI desde 01/06/2022, 1 pelo 5929 desde 01/02/2020 e 1 só por espaço no fim, o 2454). (b) Municípios: a tb16896 (v20) traz os 5.570 códigos do anexo A da NFS-e (IBGE), mais o 5101837 (instalado em 2025, segundo o arquivo), o 9999998 (CT-e simplificado) e o 9999999 (Exterior); a do Contribuições (v10) tem o 5101837 e o 9999999. Os códigos 9999998 e 9999999 não são municípios brasileiros e ficam fora de `Cad_Municipio`; o 5101837 não consta do anexo A da NFS-e. As grafias diferem do IBGE em 22 nomes na tb16896 e em 24 na do Contribuições. (c) Serviços: `SERVICO` é subconjunto exato de `SERVICO_LCP_116`, que é a lista de 2015 com 200 subitens (cada um com e sem ponto), todos presentes na lista nacional da NFS-e (201, a mais é 99.01); 19 descrições são abreviadas e a do 15.08 começa com aspas. (d) UF: `UF_CODIGO_SIGLA` e `UF_SIGLA_NOME` se completam (27 linhas cada) e conferem com `Cad_Estado`. (e) Países: 224 dos 250 nomes coincidem com a lista ISO do anexo A da NFS-e, e a conciliação por código precisa de outra fonte (P43-06). (f) Gênero do item (100 linhas) é o capítulo da NCM; `Cad_Classificacao_Mercadoria` já o tem.

**Linhas encerradas.** Das 30.469 linhas, 10.261 já terminaram (DT_FIM anterior a hoje), 20.207 valem e 1 começa em 2027. As tabelas com mais histórico são `COD_ATIVIDADE` (7.178 encerradas, de 10.085), `PROD_MONO_ALIQ_UNID` (1.299, de 1.342) e a tb16643 do CEST (1.147, de 2.185). Esses registros não são lixo: no dicionário viram versões encerradas, e valem para retificar período antigo. A carga não os apaga.

## 10. As tabelas depois da CBS

Três fontes falam do futuro do PIS/Cofins e da EFD-Contribuições, e elas não coincidem: o documento 10 (seção 18) diz que PIS/Cofins se extingue em 2027 e que a natureza da receita continua necessária para retificar períodos dentro dos 5 anos de decadência; o documento 32, com fonte secundária, diz que em 31/12/2026 acaba a EFD-Contribuições como escrituração de apuração e que ela permanece para controle de créditos; e o cadastro de `Cad_Obrigacao_Acessoria` guarda para `SPED_CONTRIBUICOES` um fim esperado por volta de 2033, sem confirmação (P43-11). Não há ato oficial nas fontes, e não inventei data.

Os arquivos dão fatos próprios: o Perse (benefício 060, natureza 920) vale até 28/02/2027; o código 921 de `OUTROS_ALIQ_DIFER` vai até 31/12/2027; 56 competências de `DATA_LIMITE_ENTREGA` têm `DT_FIM` de 2027 a 2031 (que é o horizonte de decadência, V12); a tb17816 traz a versão 1.20 do SPED Fiscal a partir de 01/01/2027.

| Situação | Tabelas | Quais | O que acontece |
|---|---|---|---|
| segue em uso | 13 | ICMS/IPI (menos a tb131), CEST, ANP, CST de ICMS e IPI, tipo de CT-e | Continuam em uso; a EFD ICMS/IPI segue em 2027 (leiaute 1.20) |
| referência geral | 11 | UF, países, municípios, CFOP, serviços, modelos, gênero do item, enquadramento do IPI, tipo de conhecimento | Listas gerais, de uso em várias obrigações; seguem |
| só retificação | 60 | As demais do Contribuições: natureza e NCM, créditos, ajustes, receitas e deduções, códigos de receita e DCTF, consumo, prazos | Continuam necessárias para retificar períodos dentro dos 5 anos (documento 10); a nova escrituração depende de o PIS/Cofins ainda ter apuração |
| legado | 2 | tb131 (ECF) e `MENSAGENS_USUARIO` | Sem uso no desenho |

**Regra proposta (D-N80).** Nenhuma tabela é desativada por data fixa. A vigência de cada linha, publicada no arquivo, decide o que vale em cada competência, e a rotina de atualização de uma tabela do Contribuições só para quando a Receita parar de publicar (a carga detecta isso quando o arquivo deixa de mudar por duas consultas seguidas, e o usuário confirma). As naturezas e as tabelas de NCM continuam consultáveis para retificar.

## 11. Carga inicial e atualização

### 11.1 Formato

- **Delimitador.** `|`, uma linha por registro; cada linha termina com o separador antes de um `DT_FIM` vazio (por exemplo `5300108|Brasília|01012009|`).
- **Cabeçalho.** A primeira linha traz `versão=N` e as colunas. A carga lê quatro formas (colunas com vírgula, colunas com `|` e título, só a versão, nenhuma) e confere as colunas contra `Colunas_Esperadas` de `Cad_Tabela_Oficial`. Coluna a mais ou a menos rejeita a carga.
- **Codificação.** Tentar UTF-8 e, se falhar, Windows-1252 (85 dos 86 são desse tipo). Os arquivos não seguem ISO-8859-1 estrito, como se poderia supor: os bytes 0x92, 0x93, 0x94 e 0x96 são aspas e travessões. A carga grava a codificação detectada.
- **Registros partidos.** Linha cujo número de separadores é menor que o esperado é continuação da anterior (acontece nas descrições do CFOP).
- **Datas.** `ddmmaaaa`; `DT_FIM` vazio vira 31/12/9999. Todas as linhas têm `DT_INI`; as duas tabelas vazias (`CFOP_RECEITA` e `MENSAGENS_USUARIO`) não têm linha nenhuma.
- **Números.** Alíquotas com vírgula decimal ("0,65", "1,0" e "1" para o mesmo valor); a carga converte e guarda o texto original no registro de carga.
- **Normalização.** Periodicidade ("Mensal", "mensal", "Diária", "-"), códigos com e sem ponto (lista de serviços), sufixo de modelos na descrição (telecom) e marcador "UF" (tb1875 e tb14) são tratados na leitura e registrados como aviso.

### 11.2 Ordem

| Passo | O que carrega | Depende de |
|---|---|---|
| 1 | As 86 entradas de `Cad_Tabela_Oficial` | — |
| 2 | `Cad_Obrigacao_Acessoria` (SPED_FISCAL e SPED_CONTRIBUICOES) e `Cad_Feriado` com os feriados bancários | — |
| 3 | UF e países (conferência e carga), municípios (conferência contra o IBGE), CFOP (tb15236), serviços (conferência) | 1 |
| 4 | Domínios de `Cad_Classe_Sistema`: os 5 existentes e os 14 novos | 1 |
| 5 | `Cad_Cst` (PIS, Cofins, IPI e ICMS com a origem separada) | 4 |
| 6 | Naturezas da receita, NCM e alíquotas; `Cad_Cprb_Atividade`; benefício de PIS/Cofins | 3, 4 e 5, e da NCM e do Ex da TIPI já carregados |
| 7 | Códigos de receita (raiz, depois os de 6 dígitos) | 1 |
| 8 | `Cad_Cest` (código, segmento, vigência) | 4 |
| 9 | Versões de leiaute, prazos de entrega e decadência | 2 |
| 10 | Receitas e deduções, faixas de consumo, ajuste de base, produto ANP, uso de CFOP | 3 e 4 |

### 11.3 Versionamento

Cada carga grava em `Mov_Carga_Tabela_Oficial` a `Versao_Publicada` (o N do cabeçalho), o hash, a codificação e as contagens. Cada linha carregada vira uma versão do cadastro de destino, com `Vigencia_Inicio` e `Vigencia_Fim` iguais às do arquivo e `Motivo_Vigencia` dizendo a versão do arquivo ("carga inicial, versão 38"). Os números das versões de hoje estão na aba Inventário.

### 11.4 Quando a vigência de uma linha termina

A linha nunca é apagada. O registro mais antigo vira versão encerrada, com `Vigencia_Fim` igual ao `DT_FIM` do arquivo, e deixa de poder ser usado em documento novo a partir do dia seguinte, mas continua valendo para o que já foi emitido e para a retificação. Quando o fim vem com sucessor (um código novo no lugar do antigo), o vínculo vai para a tabela de sucessão que o cadastro já tem (por exemplo `Cad_CFOP_Sucessao` e `Cad_Cst_Sucessao`). O sistema avisa o usuário dos itens em uso cuja vigência termina dentro de um prazo de antecedência configurável (parâmetro). Os casos reais mais próximos de hoje: o código 102 (óleo diesel) por unidade, encerrado em 31/05/2026; as linhas 150 a 153 de `PROD_MONO_ALIQ_DIFER`, em 31/12/2026; o Perse, em 28/02/2027.

### 11.5 Rotina de atualização com conferência de versão

A rotina é a do mecanismo existente (automática ou por arquivo manual), com estas conferências antes de aplicar:

| Situação encontrada | O que a carga faz | Status |
|---|---|---|
| Versão do cabeçalho maior que a carregada | Compara linha a linha e aplica | processada |
| Versão igual e hash igual | Nada a fazer; registra a consulta | processada |
| Versão igual e hash diferente | Não aplica; o arquivo mudou sem trocar de versão | com_pendencia |
| Versão menor que a carregada | Não aplica | rejeitada |
| Colunas diferentes das esperadas | Não aplica; o leiaute da tabela mudou | rejeitada |
| Linha nova (chave inexistente) | Inclui como versão nova, com a vigência do arquivo | processada |
| Mesma chave e mesmo `DT_INI`, só o texto mudou | Correção: nova versão desde a data da carga, com `Motivo_Vigencia` "correção da fonte" | processada |
| Mesma chave, `DT_FIM` novo | Encerra a versão | processada |
| Linha que existia e sumiu do arquivo | Não apaga; marca para decisão | com_pendencia |
| Linha que o usuário editou à mão | Não sobrescreve; a edição do usuário é a versão mais nova | com_pendencia |
| Início no futuro (por exemplo leiaute 1.20 em 2027) | Grava como versão futura, sem efeito antes da data | processada |

A fonte das tabelas do ICMS/IPI é a página de tabelas externas do portal do SPED (o resumo do Guia cita sped.rfb.gov.br/pagina/show/1578); para o Contribuições a fonte não aparece nos materiais (P43-01). Enquanto a busca automática não existir, a carga é por arquivo manual.

## 12. Pendências e divergências

### 12.1 Pendências

Numeradas P43-n para não colidir com as do documento 38; a numeração definitiva vem na consolidação.

| Nº | Assunto | O que falta | Quem ou onde | Prioridade |
|---|---|---|---|---|
| P43-01 | Guia Prático da EFD-Contribuições | Nenhum manual do Contribuições está entre as fontes: o documento 37 trata da EFD ICMS/IPI. Os arquivos não trazem o número da tabela do Guia (4.3.x) de cada um, e o mapeamento arquivo-tabela feito aqui é pelo conteúdo. | Alberto envia o Guia; confirmo o número de cada tabela e os usos de cada CFOP | Alta |
| P43-02 | Significado dos indicadores do Contribuições | P e R nas alíquotas de OUTROS_ALIQ_DIFER (a hipótese é regime cumulativo e não cumulativo, não confirmada), IND_AJUSTE (P e N), IND_ATIV (01 a 06), TIPO_DEDUC (G e E), IND_OUTROS (S e N) e os valores de OBRIGA_DET. | Guia do Contribuições (P43-01) | Média |
| P43-03 | CEST: descrição e NCM de cada código | tb16643 traz código e vigência, mas as 1.038 descrições vigentes são um aviso, e o arquivo não relaciona CEST a NCM. A carga cobre código, segmento e vigência. | Convênio ICMS 142/18 (anexos por segmento) | Alta |
| P43-04 | Tabelas 5.1.1 por UF e demais tabelas do Guia da EFD ICMS/IPI | tb1875 só tem os códigos genéricos (UF + tipo + natureza + 9999). Faltam os códigos de cada UF e as tabelas 5.2, 5.3, 4.5.4, 5.6, 5.7, 5.8 e 5.9.1 (já pedidas no documento 38). Ajustes de IPI também não constam. | Portal do SPED, tabelas externas da EFD ICMS/IPI | Alta |
| P43-05 | Onde se aplicam tb1316, tb14 e tb13957 | tb1316 é lista de códigos de receita de ICMS (campo de uso não confirmado); tb14 tem o nome "ajustes" mas traz tipos de utilização de crédito; tb13957 lista produtos de usina (provável controle de produção de usina, não confirmado). | Guia da EFD ICMS/IPI | Baixa |
| P43-06 | Países: ligar Bacen, ISO e Siscomex | PAISES (Bacen) tem 250 nomes e só 224 coincidem com a lista ISO do anexo A da NFS-e nacional; os demais diferem na grafia ("ALBANIA, REPUBLICA DA"). Falta fonte que traga os dois códigos na mesma linha. | Tabela de países do Bacen e tabela 6 do eSocial | Média |
| P43-07 | Município 5101837 (Boa Esperança do Norte) | Está nos dois arquivos, com início em 29/01/2025 no Contribuições e em 01/01/2025 no ICMS/IPI, e não está no anexo A de 10/12/2025 da NFS-e nacional. Os 5.570 do anexo estão todos nos arquivos. | IBGE: confirmar a data de instalação | Baixa |
| P43-08 | Arquivos possivelmente atrasados | DATA_LIMITE_ENTREGA não tem competência depois de 06/2026 (hoje é 06/10/2026, faltam 07, 08 e 09/2026) e o óleo diesel (código 102, por unidade) não tem linha vigente depois de 31/05/2026. | Baixar versão mais nova dos dois arquivos | Alta |
| P43-09 | Prorrogação de 2020 | As competências 02, 03 e 04/2020 têm a mesma data limite (14/07/2020); a regra dos dez dias úteis daria 15/04, 15/05 e 15/06. O arquivo não cita o ato. | Contador confirma o ato | Baixa |
| P43-10 | Ex da TIPI sem NCM claro | PROD_ALIQ_ZERO, código 309, traz "01" em NCM_EX (parece um Ex na coluna errada); PROD_MONO_ALIQ_UNID tem 1 linha com EX_IPI e sem NCM; 17 linhas trazem EX_IPI com mais de uma NCM, sem dizer a qual NCM o Ex pertence. | Conferir contra Cad_NCM_Ex_Tipi na carga; levar à Receita se persistir | Média |
| P43-11 | Fim da EFD-Contribuições | O documento 10 cadastra SPED_CONTRIBUICOES com fim esperado por volta de 2033, "sem confirmação"; o documento 32, citando fonte secundária, diz que a escrituração de apuração acaba em 31/12/2026 e fica só o controle de créditos; o documento 10 também diz que PIS/Cofins se extingue em 2027. Nenhuma data é oficial nas fontes. | Ato da Receita; até lá, nenhuma tabela é desativada por data fixa (D-N80) | Média |
| P43-12 | Tratamento dos CSOSN 300, 400 e 500 e do código composto | No arquivo, os três CSOSN terminam em 31/12/2012 e os números passam a significar origem + CST 00; o documento 10 lista os CSOSN como vigentes. Proposta em D-N78. | Contador valida a separação em origem e CST | Alta |
| P43-13 | Regra de decadência | Observada em DATA_LIMITE_ENTREGA (150 de 150): 31/12 do quinto ano depois do ano do prazo. Fundamento legal e base de contagem (D-N77) a validar; entra provisória. | Contador | Média |
| P43-14 | Indicadores do CFOP | Os arquivos trazem código, texto e vigência, mas não os indicadores de Cad_CFOP (NF-e, comunicação, transporte, devolução, retorno, anulação, remessa, combustível, exclusivo IBS/CBS). Eles continuam vindo da tabela de CFOP do Portal da NF-e. | Tabela de CFOP do Portal da NF-e (documento 38, seção 5) | Média |
| P43-15 | Feriados bancários para o cálculo do prazo | A regra dos dez dias úteis só fecha (147 de 150) contando os feriados bancários do Banco Central, inclusive Carnaval e Corpus Christi. Cad_Feriado tem Feriado_Bancario e a carga anual do Bacen; falta confirmar que as datas de 2014 a 2026 estão carregadas. | Conferir a carga de Cad_Feriado | Média |

### 12.2 Divergências achadas nas fontes

| Nº | Assunto | O que divergiu | Fonte | Tratamento |
|---|---|---|---|---|
| V1 | Identidade da natureza da receita | Cad_Natureza_Receita_Pis_Cofins tem Codigo (3) como identidade, mas o mesmo código existe em até nove tabelas (93 dos 574 códigos distintos repetem) e há códigos de 6 dígitos. | Documento 10 e arquivos de NCM por tratamento | Identidade = grupo + código (D-N75) |
| V2 | CST do ICMS com origem embutida | O arquivo CST_ICMS usa 3 dígitos (origem + CST) e reaproveita 300, 400 e 500 do Simples; o documento 10 grava "060" como código do ICMS e lista CSOSN 300, 400 e 500 como vigentes. | Documento 10 e CST_ICMS | Separar origem e CST (D-N78) |
| V3 | Dígito verificador do município | Nove municípios do anexo A do IBGE não cumprem a regra de Cad_Municipio.Codigo_IBGE (2201919, 2201988, 2202251, 2611533, 3117836, 3152131, 4305871, 5203939 e 5203962). | Dicionário e anexo A da NFS-e | Avisar em vez de rejeitar (D-N78) |
| V4 | Códigos de ajuste do ICMS | O documento 33 junta Difal e FCP em Tipo_Apuracao e não prevê o controle extra-apuração (UF099999); tb1875 separa Difal e FCP desde 2017. | Documento 33 e tb1875 | Ajustar a proposta do documento 33 |
| V5 | O que o documento 37 cobre | O documento 37 resume o Guia da EFD ICMS/IPI; não há manual da EFD-Contribuições entre as fontes. | Documento 37 | P43-01 |
| V6 | NCM_EX e EX_IPI | NCM_EX é lista de NCMs excluídos (6 linhas em 4 arquivos) e EX_IPI é o número do Ex da TIPI (113 linhas); em um caso (PROD_ALIQ_ZERO, 309) NCM_EX traz "01", que parece um Ex. | Arquivos de NCM por tratamento | P43-10 |
| V7 | Bebidas frias | O documento 10 cita a tabela 4.3.10 para bebidas frias; no arquivo elas estão em PROD_MONO_ALIQ_UNID, com códigos de 6 dígitos e alíquota em reais por litro. | Documento 10 e PROD_MONO_ALIQ_UNID | D-N75 |
| V8 | Defeitos de arquivo | DCTF PIS 810908 sem "SCP"; GRUPOS_RECEITAS 100 e 700 com a mesma descrição; grupo 800 de deduções fora de GRUPOS_DEDUCOES; COD_REC_P200 com "mensal" e "Mensal"; DCTF com periodicidade "-" e "Diária"; CONSUMO_TELECOM com ";21;22" na descrição e sem cabeçalho; CONSUMO_ENERGIA com dois espaços de código; SERVICO_LCP_116 com cada item duplicado (com e sem ponto) e aspas no 15.08; ANP com coluna DESC_AJUR; CS_APUR com coluna "cod da contribuicao"; nome do arquivo e cabeçalho com versões diferentes em CONSUMO_ENERGIA (4 e 2.0), COD_ENQ (2 e 1.0) e CONSUMO_TELECOM (2 e sem cabeçalho). | Arquivos | Carga normaliza e registra aviso |
| V9 | Duas versões da mesma tabela | CFOP: versão 9 no Contribuições e 14 no ICMS/IPI. Municípios: 10 e 20. Em ambos, a do ICMS/IPI é a mais nova e a do Contribuições não acrescenta nada. | GLOBAL_CFOP x tb15236; GLOBAL_MUNICIPIOS x tb16896 | Carregar só a do ICMS/IPI (D-N76) |
| V10 | Linhas com fim em 2027 ou depois | Perse (PROD_ALIQ_ZERO 920 e BENEFICIOS_FISCAIS 060) até 28/02/2027; OUTROS_ALIQ_DIFER 921 até 31/12/2027; 56 competências de DATA_LIMITE_ENTREGA com DT_FIM em 2027 a 2031. Para PIS/Cofins, o documento 10 diz extinção em 2027. | Arquivos e documento 10 | Guardar a vigência como publicada; P43-11 |
| V11 | ID_Nomenclatura em Cad_Cprb_Atividade | O campo aponta a nomenclatura (NCM como um todo), e COD_ATV é o código NCM de 8 dígitos; NCM_ATV vem vazio nas 10.085 linhas. | Dicionário e COD_ATIVIDADE | Campo ID_Classificacao (D-N78) |
| V12 | DT_FIM de DATA_LIMITE_ENTREGA | Não é o fim da vigência do prazo: é 31/12 do quinto ano depois do ano do prazo em 150 de 150 linhas, ou seja, o horizonte de decadência. | DATA_LIMITE_ENTREGA | D-N77 |

## 13. Decisões para Alberto

A numeração segue a D-N51 e usa D-N73 a D-N80; as D-N52 a D-N72 ficam reservadas a outros documentos.

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N73 | Cabeçalho e carga: reaproveitar `Cad_Tabela_Oficial` e `Mov_Carga_Tabela_Oficial` para as 86 tabelas (uma entrada por tabela, com versão publicada, hash e codificação), em vez de criar `Cad_Efd_Tabela_Externa`? | **Sim.** O mecanismo de carga, a proteção da edição do usuário e o status da carga já existem; criar uma segunda estrutura duplicaria. |
| D-N74 | Listas simples de código e descrição (13 tabelas e a coluna IND_ATIV) entram como 14 novos domínios de `Cad_Classe_Sistema`, sem entidade genérica de itens; as tabelas que já têm domínio (BC_CRED, TIPO_CRED, CS_APUR, MODELOS e o 1º dígito de CST_ICMS) só recebem linhas? | **Sim.** `Cad_Classe_Sistema` já tem vigência, extensão sem nova tabela e o padrão de FK por domínio. Entidade própria só onde há atributo, relação ou hierarquia. |
| D-N75 | NCM por tratamento: a identidade da natureza da receita passa a ser grupo mais código (código até 6), `Cad_Natureza_Receita_Pis_Cofins_Classificacao` ganha `Tipo_Vinculo` e `ID_Ex_Tipi`, e as alíquotas vão para `Cad_Natureza_Receita_Pis_Cofins_Aliquota`, provisórias até o contador validar? | **Sim.** Sem isso, o código 101 (nove tabelas) e os 307 códigos de bebidas frias (1.139 linhas) não cabem, e as alíquotas por unidade ficam sem lugar. |
| D-N76 | CFOP: carregar `Cad_CFOP` só pela tb15236 (EFD ICMS/IPI, versão 14), descartar a do Contribuições e guardar os usos do Contribuições em `Cad_CFOP_Uso_Efd_Contribuicoes`? O mesmo vale para municípios (tb16896) e a lista de serviços (a de 2015)? | **Sim.** As listas vigentes de CFOP são idênticas (619 códigos), as de municípios diferem só no 9999998 e a de serviços de 2015 tem os 200 subitens; a do ICMS/IPI é mais nova. Isto resolve o item "tabela de CFOP" da seção 5 do documento 38, no que toca a códigos, textos e vigência; os indicadores seguem pendentes (P43-14). |
| D-N77 | Prazo de entrega e decadência como parâmetros com vigência: `Cad_Obrigacao_Prazo_Entrega` (data publicada por competência, que vale mais que o cálculo), `Cad_Obrigacao_Decadencia` (5 anos, base de contagem) e `Cad_Obrigacao_Leiaute_Versao`, mais o campo `ID_Obrigacao` em `Cad_Regra_Vencimento`? | **Sim.** A regra dos dez dias úteis acerta 147 de 150 competências; as 3 exceções (2020) são prorrogações e entram como `ato_manual`. Tudo provisório até o contador validar. |
| D-N78 | Correções em entidades existentes: CST do ICMS separado em origem (domínio) e CST/CSOSN (`Cad_Cst`); aviso, e não rejeição, no dígito verificador de 9 municípios; `ID_Classificacao` em `Cad_Cprb_Atividade`; `ID_Produto_Anp` no produto; descrição do CEST vinda do convênio? | **Sim.** São correções de colisão (CSOSN 300/400/500) e de tipo de referência, todas sem perda de dado. |
| D-N79 | Criar as 11 entidades novas (alíquota de natureza, uso de CFOP, faixa de consumo, ajuste de base, receita e dedução com sua atividade, produto ANP, benefício de PIS/Cofins, prazo de entrega, versão de leiaute e decadência) já na carga inicial, mas sem tela nem geração de registro até haver cliente que precise? | **Sim.** A carga é barata, a regra legal é parâmetro com vigência e o ERP não limita o tipo de cliente. O que fica de fora é só o desenvolvimento de telas e de registros (receitas e deduções, faixas de consumo). |
| D-N80 | Rotina de atualização: conferir a versão do cabeçalho e o hash antes de aplicar; nunca apagar linha (fim de vigência vira `Vigencia_Fim`); linha que some do arquivo novo vira pendência; nenhuma tabela do Contribuições é desativada por data fixa, e a atualização dela só para quando a Receita parar de publicar? | **Sim.** Mantém o histórico para retificar períodos dentro dos 5 anos (documento 10), respeita a edição do usuário e não depende de data que as fontes ainda não confirmam (P43-11). |

**Posso consolidar?**

# Origem: documento 50

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## CNPJ Alfanumérico: Perguntas e Respostas da Receita — Documento 50

*Leitura do PDF "CNPJ alfanumérico" da Receita Federal (14 páginas, 52 perguntas e respostas) que Alberto enviou em 12/10/2026, comparado ao tipo lógico CNPJ da Fase 0 (seção 2.5) e aos campos de CNPJ do dicionário (829 entidades). Documento de proposta e controle: nada foi alterado no dicionário. O dicionário só muda depois do seu "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 13/10/2026: as decisões D-N117 (matriz pelo indicador, não pelo sufixo 0001), respondidas por Alberto, foram aplicadas no dicionário na revisão 5 (documento 58; 846 entidades). Os totais e as contagens deste documento valem para a data em que foi escrito; o que continua provisório está na seção 8 do documento 58.*

## 1. Resumo

O PDF **fecha a pendência das letras** que estava na lista de materiais do documento 45. A Receita diz que o CNPJ alfanumérico usa os números de 0 a 9 e **quaisquer das 26 letras de A a Z** (maiúsculas), e que as adaptações dos sistemas devem considerar todas as letras do alfabeto: as combinações proibidas são controladas pela própria Receita na geração. A lista de letras vedadas (I, O, U, Q e F) que o documento 45 guardava como parâmetro **não tem fonte e sai da pendência**.

O tipo lógico CNPJ do dicionário (Fase 0, seção 2.5) já está de acordo: 14 posições, sem máscara, letras de A a Z e números nas 12 primeiras posições, dois dígitos verificadores numéricos e o valor de cada caractere igual ao código ASCII menos 48. A leitura achou **uma decisão nova** (D-N117) e **um conflito com uma confirmação anterior de Alberto**: o sufixo "0001" deixa de ser identificador definitivo de matriz, e o dicionário usa o "0001" para achar a matriz de um participante.

## 2. O que o PDF diz

| Ponto | Regra | Pergunta |
|---|---|---|
| Formato | 14 posições, máscara igual à do CNPJ numérico (AA.AAA.AAA/AAAA-DV); as 12 primeiras posições (raiz e ordem) podem ter letras; o DV é numérico, por módulo 11 | 2 e 21 |
| Caracteres | 0 a 9 e A a Z maiúsculas; os sistemas devem aceitar todas as letras; a Receita controla internamente as combinações proibidas | 1, 38 e 45 |
| Dígito verificador | Módulo 11 com o valor de cada caractere igual ao código ASCII menos 48; pesos 2 a 9 da direita para a esquerda, repetindo; o segundo DV repete o cálculo com o primeiro incluído | 14 |
| Início | A partir de julho de 2026, só em **novas inscrições**, inclusive filiais de empresas que já existem; os CNPJs atuais não mudam e os dois formatos convivem | 4, 5, 6, 15 e 20 |
| Atribuição | Aleatória: uma inscrição nova pode vir só com números mesmo depois de julho de 2026; as letras não carregam UF, natureza jurídica nem outro atributo | 18, 27 e 28 |
| Raiz e filial | A raiz (8 primeiras posições) pode ser alfanumérica e a ordem da filial (9ª a 12ª) numérica, ou o contrário; a raiz é a mesma da matriz e das filiais | 17 e 23 |
| **Sufixo 0001** | Continua indicando a matriz **na geração**, mas deixa de ser definitivo: com o tempo uma filial pode virar a matriz, com ordem diferente de 0001 | 25 |
| MEI | O MEI atual não muda; MEI novo pode ter CNPJ alfanumérico | 30 e 31 |
| PIX e DARF | A chave PIX com CNPJ continua; o DARF não numerado aceita CNPJ alfanumérico | 46 e 52 |
| Teste | **Simulador Nacional de CNPJ**: gera até 1.000 CNPJs fictícios (matriz e filial) por usuário, valida a formação e os dígitos verificadores, e funciona no navegador, mesmo sem internet depois de carregado | 47 a 51 |

## 3. Cruzamento com o dicionário

| Ponto do PDF | No dicionário | Resultado |
|---|---|---|
| Tipo CNPJ de 14 caracteres, letras de A a Z, DV numérico por ASCII menos 48 | Fase 0, seção 2.5: tipo lógico "CNPJ" (revisão 41) | Coberto, com o mesmo texto |
| Todos os campos de CNPJ como código, nunca número | Regra da seção 2.6; campos como `Cad_Participante.Documento_Principal`, `Cnpj_Ente`, `Cnpj_Recebedor`, `Cnpj_Centralizador`, `Sindicato_Cnpj` | Coberto |
| Raiz = 8 primeiros caracteres | `Cad_Participante.CNPJ_Raiz` (calculado) | Coberto |
| Chave de acesso de 44 caracteres | Seção 2.5 | Coberto |
| MEI, filial e PIX com CNPJ alfanumérico | Sem regra específica | Cabe no tipo; nada a mudar |
| **Matriz pelo sufixo 0001** | `Cad_Participante.Propagar_Limite_Credito` ("preenchido só na matriz, o participante cuja `Documento_Principal` é a raiz, '0001'") e o texto do módulo de Contas a Pagar/Receber | **Conflito: D-N117** |
| Matriz de uma empresa do próprio grupo | `Cad_Filial.Indicador_Matriz` | Coberto: já é um indicador, não o sufixo |
| Letras vedadas (I, O, U, Q e F) | Nenhum campo; só a nota do documento 45 | Sai da pendência: valem as 26 letras |

## 4. Decisão proposta

| ID | Proposta | Motivo |
|---|---|---|
| D-N117 | `Indicador_Matriz` (booleano, opcional, só para pessoa jurídica) em `Cad_Participante`: indica o estabelecimento principal da raiz. `Propagar_Limite_Credito` e qualquer regra de "matriz" passam a usar esse indicador, e não o sufixo "0001". No cadastro novo, o campo nasce marcado quando a ordem é 0001, e o usuário (ou a consulta cadastral, quando houver) corrige se a matriz mudou | A Receita diz que o 0001 só indica a matriz na geração e que uma filial pode virar matriz (pergunta 25). Na revisão 7, Alberto confirmou o 0001 como convenção padrão para a propagação do limite de crédito; o PDF muda esse pressuposto |

Se D-N117 for aceita, a descrição de `Propagar_Limite_Credito` muda e o texto do módulo de Contas a Pagar/Receber (seção do limite de crédito) acompanha. Nenhuma outra entidade precisa mudar.

## 5. Regras de validação (sem campo novo)

1. **Aceitar** só 0 a 9 e A a Z maiúsculas nas 12 primeiras posições; letra minúscula digitada é convertida para maiúscula antes de validar. Nenhuma letra é recusada por ser "vedada".
2. **Dígitos verificadores** calculados como no PDF: valor do caractere = código ASCII menos 48, pesos de 2 a 9 da direita para a esquerda, repetindo; resto menor que 2 dá DV zero, e o segundo DV inclui o primeiro. Casos de teste conferidos por mim com o algoritmo: `12ABC34501DE` dá DV 35 (o exemplo do manual); `123456780001` dá 95; `12345678000A` dá 08; `AA345678000A` dá 29. O exemplo 1 da pergunta 23 (`AA3456780003`, mostrado com DV 29) **não fecha**: o algoritmo dá 86. Os outros quatro fecham, então é provável erro de digitação do PDF; vale conferir no Simulador.
3. **Raiz e ordem** são independentes: raiz numérica com ordem alfanumérica é válida, e o contrário também.
4. **Não inferir** UF, natureza jurídica nem matriz a partir das letras ou do sufixo (D-N117).
5. **Convivência**: CNPJ numérico e alfanumérico valem em todos os processos; a máscara é só de tela e a gravação é sem máscara, com 14 caracteres e zeros à esquerda preservados.
6. **Teste de homologação**: usar o Simulador Nacional de CNPJ para gerar e validar casos (matriz e filial) antes de ligar a emissão e as obrigações com CNPJ novo. Os arquivos oficiais (EFD, DIMOB, DeSTDA e outros) já estão nos documentos de desenho com o campo como código.

## 6. O que ainda falta

1. **Confirmar o exemplo 1 da pergunta 23** (`AA345678/0003-29`) no Simulador, ou o rotina oficial de cálculo da Receita "em linguagens mais usuais", que o PDF diz que será disponibilizada.
2. **Calendário** de quais tipos de empresa ou atividade recebem primeiro o CNPJ alfanumérico (pergunta 5: ainda a ser elaborado).

## 7. Perguntas para Alberto

| ID | Pergunta | Se não responder |
|---|---|---|
| D-N117 (respondida em 12/10/2026: **sim, como recomendado**) | Troca do critério "sufixo 0001" pelo indicador de matriz no participante (seção 4) | Respondida: entra na próxima rodada de consolidação |

## 8. Fontes e verificação

**Oficial.** PDF "CNPJ alfanumérico" da Receita Federal, 14 páginas, perguntas 1 a 52, lido inteiro. Não tem data nem versão no texto; ele cita a IN RFB nº 2.119/2022, alterada pela IN RFB nº 2.229/2024, e o início em julho de 2026. A Fase 0 cita também a IN RFB nº 2.333/2026 (início em 31/07/2026), que não consta neste PDF.

**Verificação feita.** Implementei o algoritmo do dígito verificador e conferi os exemplos do PDF (seção 5, regra 2). Conferi cada campo citado contra o dicionário de 829 entidades e contra o texto da Fase 0.

**Não verificado.** A data de 31/07/2026 da IN 2.333/2026 contra o texto da instrução; o exemplo 1 da pergunta 23; o calendário de adoção por tipo de empresa.

# Origem: documento 57

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Integra Contador (Serpro): Estrutura das Chamadas, Catálogo de Serviços e Cenários MIT, DCTFWeb e PGMEI — Documento 57 (revisão 2)

*Materiais que Alberto enviou em 13/10/2026: a página de introdução da API Integra Contador na loja de APIs do Serpro (seções 1 a 7, lida com a ferramenta de leitura de páginas) e, na revisão 2 (seções 8 a 10), os textos colados das páginas de cenários de demonstração do MIT, da DCTFWeb e do PGMEI. As páginas de cenários não puderam ser lidas pela ferramenta (o site bloqueia a leitura automática); Alberto colou o texto. Não altera o dicionário (837 entidades); as decisões D-N134 a D-N139 aguardam o "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026

*Nota de 13/10/2026: as decisões D-N134 a D-N139 (Integra Contador), respondidas por Alberto, foram aplicadas no dicionário na revisão 5 (documento 58; 846 entidades). Os totais e as contagens deste documento valem para a data em que foi escrito; o que continua provisório está na seção 8 do documento 58.*

## 1. Resumo

A página é só a **introdução técnica** da API: a URL base, os cinco caminhos de serviço e o formato do corpo da requisição. Ela **não traz** o Catálogo de Serviços (a lista de sistemas, códigos de serviço e versões), a autenticação, o formato das respostas, os códigos de erro nem os limites de uso. Esses pontos ficam em outras páginas que ainda não li.

O dicionário já tem o canal do Integra Contador (D-N3 e D-N103): `Cad_Integra_Contador_Configuracao`, `Canal_Envio` no Simples e no MIT, `Canal_Retorno` na DCTFWeb e o registro de tentativas em `Mov_Simples_Transmissao`. O cruzamento mostra **duas lacunas**:

1. Toda chamada exige o tipo de operação, o código do sistema, o código do serviço e a versão do sistema. O dicionário guarda só um enum solto de serviço no Simples (`Servico`, 4 valores) e **nada disso** em MIT e DCTFWeb.
2. O autor do pedido pode ser o contratante, um procurador ou o próprio contribuinte. A configuração só prevê a procuração do e-CAC, sem dizer quem assina o pedido.

Alberto respondeu as duas (seção 5): catálogo de serviços com vigência (D-N134) e papel do autor do pedido na configuração (D-N135).

**Revisão 2 (seções 8 a 10).** Os cenários do MIT, da DCTFWeb e do PGMEI trazem 14 serviços com código real, um sexto caminho (`/Transmitir`) que a página inicial não lista, e vários detalhes que contradizem a página inicial ou entre si. Resultado: o catálogo recebe 14 linhas provisórias (D-N136), o tipo de operação vira domínio extensível (D-N137), nasce um registro genérico das chamadas (D-N138) e MIT e DCTFWeb ganham os campos que a API exige (D-N139). PGMEI não ganha campos agora: as páginas não mostram o sentido do indicador de benefício nem a resposta da dívida ativa.

## 2. O que a página diz

| Ponto | Conteúdo da página |
|---|---|
| URL base | `https://gateway.apiserpro.serpro.gov.br/integra-contador/v1/` (a versão `v1` faz parte do caminho) |
| Ambiente de demonstração | Existe uma API "trial", marcada como apenas para demonstração |
| Caminhos | `/Apoiar` (serviços de apoio), `/Consultar`, `/Declarar` (entrega de declarações), `/Emitir` (comprovantes, guias e documentos de arrecadação) e `/Monitorar` (eventos de monitoração). Qual serviço usa qual caminho está no Catálogo de Serviços |
| Padrões | REST/JSON, HTTPS, método POST, camelCase, UTF-8 |
| `contratante` | `numero` (CNPJ com dígito verificador, sem máscara) e `tipo` (somente 2, CNPJ) |
| `autorPedidoDados` | Quem faz o pedido: o contratante, um procurador ou o contribuinte. `numero` aceita CPF (`tipo` 1) ou CNPJ (`tipo` 2) |
| `contribuinte` | CPF (`tipo` 1) ou CNPJ (`tipo` 2) de quem é objeto da operação ou da consulta |
| `pedidoDados` | `idSistema`, `idServico`, `versaoSistema` e `dados`; `dados` é uma **string JSON escapada** com os parâmetros do sistema acionado (exemplo da página: `cnpjBasico`, `pa` e `dataConsolidacao`) |

## 3. Cruzamento com o dicionário

| Elemento da chamada | Onde está hoje | Situação |
|---|---|---|
| Contratante (só CNPJ) | `Cad_Integra_Contador_Configuracao.ID_Participante_Contratante` | Cobre; falta a regra de que o contratante é pessoa jurídica |
| Contribuinte (CPF ou CNPJ) | `ID_Empresa` da configuração (a empresa aceita pessoa física desde a revisão 3) e o participante do registro de origem | Cobre |
| Autor do pedido | Só `ID_Procuracao` (e-CAC) | **Lacuna** (D-N135) |
| Tipo de operação (cinco caminhos) | Não existe | **Lacuna** (D-N134) |
| `idSistema`, `idServico`, `versaoSistema` | Não existem | **Lacuna** (D-N134) |
| `dados` (parâmetros) | `ID_Documento_Envio` no GED (Simples) | Cobre; é a prova do que foi enviado |
| Retorno, protocolo e erro | `Protocolo`, `Codigo_Retorno`, `Mensagem_Retorno`, `ID_Documento_Retorno` (Simples); campos próprios em MIT e DCTFWeb | Cobre; o formato real da resposta não foi lido |
| Ambiente | `Ambiente` {producao, homologacao} | Cobre; o "trial" é só para demonstração e fica coberto por homologação |

## 4. Desenho proposto

### D-N134: catálogo de serviços do Integra Contador

Entidade nova **`Cad_Integra_Contador_Servico`**, com vigência (padrão da Fase 0: identidade mais versão, `Vigencia_Fim` sempre preenchida com 31/12/9999). Ela guarda uma linha por serviço do Catálogo do Serpro. É a aplicação do critério geral de Alberto: regra externa que muda entra como parâmetro com vigência, não como código fixo.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Integra_Contador_Servico** | *identificador* | Identidade do serviço. |
| **ID_Integra_Contador_Servico_Versao** | *identificador da versão* | Chave primária da versão. |
| **ID_Tipo_Operacao** | *referência (Cad_Classe_Sistema, domínio = tipo_operacao_integra_contador)* | Caminho da API em que o serviço é chamado. Alterado na revisão 2 (D-N137): era um enum fechado de 5 valores. |
| **Id_Sistema** | *código (até 30)* | Valor de `idSistema` do pedido. |
| **Id_Servico** | *código (até 60)* | Valor de `idServico` do pedido. |
| **Versao_Sistema** | *código (até 10), opcional* | Valor de `versaoSistema` do pedido. Opcional na revisão 2: dois serviços do MIT não a trazem no exemplo da página. |
| **Modulo_Erp** | *enumeração {simples, mei, mit, dctfweb, outros}* | Módulo do ERP que usa o serviço. |
| **Servico_Interno** | *código (até 60)* | Nome do serviço dentro do ERP (por exemplo, o equivalente a `transmitir_declaracao` ou `gerar_das`), para o motor de envio escolher a linha. |
| **Descricao** | *texto* | Descrição do serviço conforme o catálogo. |
| **Exige_Procuracao** | *sim/não, opcional* | Se o serviço só funciona com procuração do contribuinte no e-CAC. Fica vazio na carga: as páginas não dizem. |
| **Vigencia_Inicio**, **Vigencia_Fim**, **Motivo_Vigencia** | *data, data, texto opcional* | Padrão de vigência. |

**Carga inicial: 14 linhas provisórias** (D-N136, seção 8): os serviços das páginas de cenários do MIT, da DCTFWeb e do PGMEI. O Catálogo de Serviços oficial não foi lido; nenhum código foi inventado, e a carga é conferida com o catálogo e o Swagger quando chegarem.

Alterações em entidades existentes:

| Entidade | Mudança |
|---|---|
| `Mov_Simples_Transmissao` | Novo `ID_Integra_Contador_Servico` (referência, opcional; obrigatório quando `Canal` = integra_contador). O enum `Servico` continua como nome interno. |
| `Mov_Mit_Apuracao` e `Mov_Dctfweb_Declaracao` | **Revisão 2:** a referência ao serviço deixa de ficar nessas duas entidades e passa para `Mov_Integra_Contador_Chamada` (D-N138), que registra cada chamada. |

### D-N135: autor do pedido na configuração

`Cad_Integra_Contador_Configuracao` ganha:

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **Papel_Autor_Pedido** | *enumeração {contratante, procurador, contribuinte}* | Quem assina o pedido (`autorPedidoDados`). Padrão: contratante. |
| **ID_Participante_Autor_Pedido** | *referência (Cad_Participante, opcional)* | Autor do pedido quando não for o contratante. Aceita pessoa física ou jurídica. |

Regras: `ID_Procuracao` passa a ser obrigatória só quando o papel é `procurador`; o contratante (`ID_Participante_Contratante`) deve ser pessoa jurídica (a página inicial diz que a API só aceita tipo 2; **os exemplos da DCTFWeb usam contratante CPF, tipo 1, então na revisão 2 a regra fica só como aviso, não como bloqueio, até o Swagger confirmar**); o autor com papel `contribuinte` tem de ser o próprio contribuinte da empresa da configuração. A auditoria do ERP não valida se a procuração cobre o serviço (isso é do e-CAC); só avisa quando `Exige_Procuracao` = sim e não há procuração vigente.

## 5. Perguntas e respostas de Alberto (13/10/2026)

| Decisão | Opções apresentadas | Resposta |
|---|---|---|
| D-N134 (serviços) | Catálogo com vigência; catálogo mais registro único de chamadas; só campos soltos; esperar o Catálogo | **Catálogo com vigência** (recomendado) |
| D-N135 (autor do pedido) | Papel na configuração; papel por chamada; não guardar | **Papel na configuração** (recomendado) |

## 6. Impacto na revisão 5 (conta da primeira versão; a revisão 2 atualiza na seção 10)

| Parte da revisão 5 | Entidades novas | Entidades alteradas |
|---|---|---|
| Contagem anterior (documentos 53 a 56) | 6 (837 para 843) | no mínimo 20 |
| Documento 57 (D-N134 e D-N135) | 1 (`Cad_Integra_Contador_Servico`) | 4 (`Cad_Integra_Contador_Configuracao`, `Mov_Simples_Transmissao`, `Mov_Mit_Apuracao`, `Mov_Dctfweb_Declaracao`) |
| **Total** | **7 (837 para 844)** | **no mínimo 24**, a recontar na consolidação (`Mov_Simples_Transmissao` pode coincidir com a alteração da DeSTDA das D-N106 a D-N117) |

Nada foi consolidado. O dicionário continua com 837 entidades.

## 7. Fontes e verificação

**Lido:** a página inicial da documentação da API Integra Contador (URL base, caminhos, corpo da requisição). A leitura devolveu um resumo da página; os campos e valores da seção 2 vêm dele.

**Não lido (pendente):** (ver também a seção 9) o Catálogo de Serviços (sistemas, códigos de serviço, versões e qual caminho cada um usa); a página de autenticação e contratação (como o Serpro entrega o token e se há procuração por serviço); o formato das respostas e os códigos de erro; os limites de uso; o Swagger de demonstração. Peço a Alberto os links dessas páginas.

**Não conferido:** se o corpo da requisição mudou desde que a página foi publicada (a página não traz data).

## 8. Cenários de demonstração: MIT, DCTFWeb e PGMEI (revisão 2)

Alberto colou o texto das páginas de cenários (versão de 10/04/2026) do MIT, da DCTFWeb e do PGMEI. Todas as chamadas usam a API de demonstração (`/integra-contador-trial/v1/`) e dizem que os cabeçalhos `jwt_token` e `autenticar_procurador_token` só são obrigatórios em produção. A lista de sistemas do menu da página tem 25 sistemas: AUTENTICAPROCURADOR, CAIXAPOSTAL, CCMEI, DCTFWEB, DEFIS, DTE, E-PROCESSO, EVENTOSATUALIZACAO, MIT, PAGTOWEB, PARCMEI-ESP, PARCMEI, PARCSN-ESP, PARCSN, PERTMEI, PERTSN, PGDASD, PGMEI, PNRCONTADOR, PROCURACOES, REGIMEAPURACAO, RELPMEI, RELPSN, SICALC e SITFIS. Só MIT, DCTFWeb e PGMEI foram colados.

### 8.1 Os 14 serviços

| Sistema | `idServico` | Caminho no exemplo | Versão no exemplo | Campos de `dados` no exemplo | Serviço interno proposto |
|---|---|---|---|---|---|
| MIT | ENCAPURACAO314 | /Declarar | 1.0 | PeriodoApuracao (MesApuracao, AnoApuracao), DadosIniciais (SemMovimento, QualificacaoPj, TributacaoLucro, VariacoesMonetarias, RegimePisCofins, ResponsavelApuracao.CpfResponsavel), Debitos por tributo (Irpj, Csll, PisPasep, Cofins, com IdDebito, CodigoDebito, CnpjScp, ValorDebito) | encerrar_apuracao_mit |
| MIT | SITUACAOENC315 | /Apoiar | 1.0 | protocoloEncerramento | consultar_situacao_encerramento_mit |
| MIT | CONSAPURACAO316 | /Consultar | não informada | IdApuracao | consultar_apuracao_mit |
| MIT | LISTAAPURACOES317 | /Consultar | não informada | mesApuracao, anoApuracao, situacaoApuracao (o exemplo usa 3, sob o título "situação encerrada") | listar_apuracoes_mit |
| DCTFWEB | GERARGUIA31 | /Emitir | 1.0 | categoria, anoPA, mesPA, numeroReciboEntrega | gerar_guia_dctfweb |
| DCTFWEB | GERARGUIAANDAMENTO313 | /Emitir | 1.0 | categoria, anoPA, mesPA | gerar_guia_andamento_dctfweb |
| DCTFWEB | CONSRECIBO32 | /Consultar | 1.0 | categoria (aqui numérica, 40), anoPA, mesPA, numeroReciboEntrega | consultar_recibo_dctfweb |
| DCTFWEB | CONSDECCOMPLETA33 | /Consultar | 1.0 | categoria, anoPA, mesPA, numeroReciboEntrega | consultar_relatorio_declaracao_completa_dctfweb |
| DCTFWEB | CONSXMLDECLARACAO38 | /Consultar | 1.0 | categoria, anoPA, mesPA | consultar_xml_declaracao_dctfweb |
| DCTFWEB | TRANSDECLARACAO310 | **/Transmitir** | 1.0 | categoria, anoPA, mesPA, `xmlAssinadoBase64` (o XML da declaração, assinado, em base64) | transmitir_declaracao_dctfweb |
| PGMEI | GERARDASPDF21 | /Emitir | 1.0 | periodoApuracao (AAAAMM, exemplo "201901") | gerar_das_mei_pdf |
| PGMEI | GERARDASCODBARRA22 | /Emitir | 1.0 | periodoApuracao | gerar_das_mei_codigo_barras |
| PGMEI | ATUBENEFICIO23 | /Emitir | 1.0 | anoCalendario, infoBeneficio (lista de periodoApuracao e indicadorBeneficio verdadeiro ou falso) | atualizar_beneficio_mei |
| PGMEI | DIVIDAATIVA24 | /Consultar | 1.0 | anoCalendario | consultar_divida_ativa_mei |

Nenhum exemplo traz a resposta, então formato de retorno, códigos de erro e conteúdo dos "avisos DCTFWeb" (dois cenários do MIT se chamam "resposta sem avisos" e "resposta com avisos") continuam desconhecidos.

### 8.2 Divergências nas próprias páginas

| Ponto | O que as páginas mostram | Tratamento |
|---|---|---|
| Sexto caminho | A transmissão da DCTFWeb chama `/Transmitir`; a página inicial só lista cinco caminhos | Domínio extensível com `transmitir` marcado a confirmar (D-N137) |
| Contratante pessoa física | Os exemplos DCTFWeb de consulta de XML e de transmissão usam contratante, autor e contribuinte com `tipo` 1 (CPF); a página inicial diz que o contratante é só `tipo` 2 | A regra do D-N135 vira aviso, não bloqueio |
| Autor do pedido | Nos dois serviços de consulta do MIT, `autorPedidoDados` vem com `cpfCnpj` em vez de `numero` | Provável erro da página; o conector segue a página inicial até o Swagger |
| `versaoSistema` | Ausente nos dois serviços de consulta do MIT; no PGMEI aparece antes de `idServico` | Campo opcional no catálogo |
| Categoria da DCTFWeb | Texto (`GERAL_MENSAL`, `PF_MENSAL`) na maioria dos serviços e número (40) em `CONSRECIBO32` | O domínio `categoria_dctfweb` ganha o nome usado pela API (D-N139) |
| JSON de exemplo | Vários campos `dados` e blocos do corpo têm vírgulas, chaves e aspas faltando (por exemplo `ENCAPURACAO314`, `ATUBENEFICIO23`) | Os exemplos não servem de leiaute; os campos de `dados` vêm do Swagger |
| Datas dos exemplos | A DCTFWeb usa competência 11/2027 e o PGMEI 01/2019 | Valores de teste; sem efeito no desenho |

### 8.3 O XML de exemplo da transmissão

O `xmlAssinadoBase64` do serviço de transmissão é um XML de verdade. Decodifiquei o começo (até a categoria) para comparar com `Mov_Dctfweb_Declaracao`: raiz `ProcDctf` (namespace `http://www.serpro.gov.br/dctf/v1`), `ConteudoDeclaracao`, `DctfXml` de tipo `DctfXml_v3`, versão `3.0`, e o bloco `A000-DadosIdentificadoresContribuinte` com `nomeContribuinte`, `tipoInscContrib` (2), `inscContrib`, `perApuracao` (`062022`), `clasTrib` (21), `indRetificacao` (2), `numRecibo`, `indOrgEstrang` (0), `indConteudo` (1), `indZerada` (1) e `categoriaDCTF` (50). Depois vêm os blocos A005 (cadastro), A008 (contato), A030 (deduções da Lei 9.711), A050 (créditos tributários apurados) e a assinatura XML (SHA-256, certificado X.509). O que isso confirma e o que levanta:

| Ponto | Conferência |
|---|---|
| `perApuracao` | No exemplo tem 6 posições, MMAAAA (`062022`). O dicionário dizia que o formato exato dependia do primeiro XML real; esta amostra indica MMAAAA. Continua a confirmar com um XML real, porque os dados de teste são fictícios |
| `indRetificacao`, `numRecibo`, `indZerada`, `categoriaDCTF` | Mapeiam para `Indicador_Retificacao`, `Numero_Recibo_Anterior` (na retificadora), `Sem_Movimento` e `ID_Categoria` |
| `categoriaDCTF` 50 com `categoria` `PF_MENSAL` | Indício de que 50 é a categoria Geral PF; e `CONSRECIBO32` com 40 no mesmo recibo e competência de `GERAL_MENSAL` indica 40 = Geral. O manual não dizia qual código é qual; os dois indícios vêm de dados de teste, então **não carrego o nome da API até um XML real confirmar** |
| `clasTrib`, `indOrgEstrang`, `indConteudo` | Não têm coluna em `Mov_Dctfweb_Declaracao`; ficam no `Xml_Retorno` importado. Conferir com o esquema de saída (documento 43) quando o primeiro XML real chegar. Sem decisão nova |
| Assinatura | O fluxo é: consultar o XML (`CONSXMLDECLARACAO38`), assinar com o e-CNPJ e transmitir (`TRANSDECLARACAO310`). `ID_Certificado` (que assinou a transmissão) já existe |

## 9. Decisões da revisão 2

Alberto respondeu as quatro perguntas como recomendado (13/10/2026).

### D-N136: carga provisória de 14 serviços em `Cad_Integra_Contador_Servico`

As 14 linhas da seção 8.1, com `Modulo_Erp` = mit, dctfweb ou mei (PGMEI é o DAS-MEI), tipo de operação conforme o caminho do exemplo, `Versao_Sistema` = 1.0 (vazia nos dois serviços do MIT que não a trazem), `Exige_Procuracao` vazio e fonte "páginas de cenários trial, 10/04/2026". Provisória, passa pela validação de dados legais provisórios e é conferida com o Catálogo de Serviços e o Swagger.

### D-N137: tipo de operação como domínio extensível

Novo domínio `tipo_operacao_integra_contador` em `Cad_Classe_Sistema`, com 6 valores: apoiar, consultar, declarar, emitir, monitorar e transmitir (este a confirmar). `Cad_Integra_Contador_Servico.ID_Tipo_Operacao` aponta para ele no lugar do enum fechado do D-N134.

### D-N138: registro genérico das chamadas

Nova entidade **`Mov_Integra_Contador_Chamada`**, no padrão de `Mov_Simples_Transmissao` (que continua como está), usada por MIT, DCTFWeb, PGMEI e pelos serviços que vierem.

| Campo | Tipo lógico | Descrição / regra |
|---|---|---|
| **ID_Integra_Contador_Chamada** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | Empresa do contribuinte. |
| **ID_Integra_Contador_Configuracao** | *referência (Cad_Integra_Contador_Configuracao)* | Configuração do canal usada. |
| **ID_Integra_Contador_Servico** | *referência (Cad_Integra_Contador_Servico)* | Serviço chamado (sistema, serviço, versão e caminho). |
| **Origem_Tipo** | *enumeração {apuracao_mit, declaracao_dctfweb, das_mei, declaracao_anual_mei, outro}* | Tipo do registro de origem da chamada. |
| **ID_Origem** | *identificador do registro de origem, opcional* | Registro de origem conforme `Origem_Tipo`; vazio quando é uma consulta sem origem. |
| **Papel_Autor_Pedido** | *enumeração {contratante, procurador, contribuinte}* | Cópia do papel usado na chamada (D-N135). |
| **Canal** | *enumeração {integra_contador, portal_manual}* | Via usada (D-N3 e D-N103). |
| **Motivo_Canal_Manual** | *enumeração {sem_contrato, fora_do_ar, servico_indisponivel_para_a_empresa}, opcional* | Por que a chamada foi pelo canal manual. |
| **Situacao** | *enumeração {enviada, processada, rejeitada, erro_comunicacao, registrada_manual, aguardando_manual}* | Mesma regra de `Mov_Simples_Transmissao`: `aguardando_manual` quando o limite de tentativas com erro de comunicação é atingido. |
| **Tentativa** | *número* | Número da tentativa para a mesma origem e serviço. |
| **Protocolo** | *código (até 60), opcional* | Protocolo devolvido pelo serviço (por exemplo o protocolo de encerramento do MIT). |
| **Codigo_Retorno** | *código (até 20), opcional* | Código de retorno. |
| **Mensagem_Retorno** | *texto, opcional* | Mensagem de retorno. |
| **Data_Hora_Envio** | *data/hora* | Quando a chamada foi feita ou, no canal manual, registrada. |
| **ID_Documento_Envio** | *referência (Cad_Documento, opcional)* | O pedido enviado (incluindo o XML assinado), guardado no GED. |
| **ID_Documento_Retorno** | *referência (Cad_Documento, opcional)* | O retorno ou o recibo (PDF, XML), guardado no GED. |
| **ID_Usuario_Registro** | *referência (Cad_Usuario, opcional)* | Quem registrou à mão a chamada feita no portal. |

### D-N139: campos do MIT, da DCTFWeb e de `Cad_Classe_Sistema` (provisórios)

| Entidade | Mudança |
|---|---|
| `Mov_Mit_Apuracao` | Novos: `Id_Apuracao_Receita` (número, opcional; o `IdApuracao` que a Receita devolve e que a consulta usa); `Protocolo_Encerramento` (código até 60, opcional); `ID_Situacao_Apuracao_Receita` (referência a `Cad_Classe_Sistema`, domínio novo `situacao_apuracao_mit`, opcional; carga: 3 = encerrada, o único valor que as páginas indicam). `Status` ganha `encerramento_enviado` (entre `arquivo_gerado` e `encerrada_no_ecac`). `Referencia_Canal` fica para o canal manual. |
| **`Mov_Mit_Aviso`** (entidade nova, mínima) | `ID_Aviso_Mit`, `ID_Apuracao_Mit`, `ID_Integra_Contador_Chamada` (opcional), `Codigo_Aviso` (código até 20, opcional), `Mensagem_Aviso` (texto) e `Data_Hora_Consulta`. Guarda os avisos da DCTFWeb que a consulta da situação do encerramento devolve; revista quando o formato da resposta chegar. |
| `Mov_Dctfweb_Declaracao` | Novos: `Canal_Transmissao` (enumeração {manual, api_integra_contador}, opcional) e `ID_Documento_Xml_Assinado` (referência a `Cad_Documento`, opcional). `Status` ganha `transmitida_pelo_erp`. `Motivo_Canal_Manual` passa a valer também para a transmissão. |
| `Cad_Classe_Sistema` | Novo campo opcional `Codigo_Externo_Integra_Contador` (código até 40): o valor que a API usa para aquele valor do domínio (por exemplo o nome da categoria da DCTFWeb). **Carga vazia** em `categoria_dctfweb` até um XML real confirmar a correspondência (seção 8.3). |

Dois domínios novos em `Cad_Classe_Sistema`: `tipo_operacao_integra_contador` e `situacao_apuracao_mit`.

### PGMEI: sem desenho agora

As páginas do PGMEI mostram só quatro serviços e seus parâmetros. **Atualizar Benefício** manda um indicador verdadeiro ou falso por período de apuração, mas a página não diz qual benefício é nem o que o indicador muda; **Consultar Dívida Ativa** consulta por ano-calendário, sem mostrar o que volta. O dicionário do MEI (`Cad_Mei_Parametro`, `Mov_Mei_Das`, `Mov_Mei_Declaracao_Anual`) não tem campo de benefício nem entidade de dívida ativa. Os quatro serviços entram só no catálogo; os campos esperam o manual do PGMEI e o Swagger. A chamada do DAS-MEI e da consulta já fica registrada em `Mov_Integra_Contador_Chamada` com `Origem_Tipo` = das_mei.

## 10. Impacto na revisão 5 (contagem final do documento 57)

| Parte da revisão 5 | Entidades novas | Entidades alteradas |
|---|---|---|
| Documentos 53 a 56 | 6 (837 para 843) | no mínimo 20 |
| Documento 57, seção 4 (D-N134 e D-N135) | 1 (`Cad_Integra_Contador_Servico`) | `Cad_Integra_Contador_Configuracao`, `Mov_Simples_Transmissao`, `Mov_Mit_Apuracao`, `Mov_Dctfweb_Declaracao` (4) |
| Documento 57, seção 9 (D-N136 a D-N139) | 2 (`Mov_Integra_Contador_Chamada` e `Mov_Mit_Aviso`) | 0 novas (`Mov_Mit_Apuracao`, `Mov_Dctfweb_Declaracao` e `Cad_Classe_Sistema` já contadas) |
| **Total** | **9 (837 para 846)** | **no mínimo 24**, a recontar na consolidação |

Domínios: dois novos em `Cad_Classe_Sistema` (`tipo_operacao_integra_contador` e `situacao_apuracao_mit`), além dos que as outras decisões da revisão 5 criarem. Nada foi consolidado; o dicionário continua com 837 entidades.

## 11. Perguntas e respostas de Alberto (revisão 2, 13/10/2026)

| Decisão | Opções apresentadas | Resposta |
|---|---|---|
| D-N137 (tipo de operação) | Domínio extensível; enum fechado com 6 valores; esperar o Swagger | **Domínio extensível** (recomendado) |
| D-N136 (carga de 14 serviços) | Carga provisória; deixar vazia | **Carga provisória** (recomendado) |
| D-N138 (registro das chamadas) | Entidade genérica; uma por módulo; esperar as respostas | **Entidade genérica** (recomendado) |
| D-N139 (campos do MIT e da DCTFWeb) | Incluir provisório; só o MIT; esperar | **Incluir, provisório** (recomendado) |

## 12. Fontes e verificação da revisão 2

**Lido:** o texto colado por Alberto das páginas "Cenários MIT", "Cenários DCTFWEB" e "Cenários PGMEI" (versão de 10/04/2026) e o começo do XML do serviço de transmissão (decodificado de base64 para a comparação da seção 8.3). As páginas de cenários não puderam ser abertas pela ferramenta de leitura (o site bloqueia a leitura automática) e não tentei outro caminho.

**Não lido (pendente):** o Catálogo de Serviços oficial; o Swagger de cada sistema (campos de `dados`, respostas, códigos de erro e se `/Transmitir` existe); as páginas "Como contratar", "Como autenticar na API" e "Modelos de autenticação" (token, `jwt_token`, `autenticar_procurador_token` e o serviço AUTENTICAPROCURADOR); as páginas dos outros 22 sistemas da lista (entre eles PGDASD, DEFIS, SICALC, PAGTOWEB, PROCURACOES, REGIMEAPURACAO, CAIXAPOSTAL, SITFIS, DTE e os parcelamentos, que o dicionário já cobre em parte).

**Não conferido:** os códigos e os caminhos acima valem para a API de demonstração; os de produção vêm do Swagger.

# Origem: documento 220

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Carga da NCM e da NBS e leitura da IT 2025.002 v1.70 — Documento 220

*Você enviou o link do JSON da NCM (o Portal Único não abriu pelo meu ambiente; você anexou o arquivo), o PDF do Anexo I da NBS 2.0 e o PDF do IT 2025.002 v1.70. Gerei as cargas completas da NCM e da NBS, conferi contra as cargas anteriores e li o IT. **Nada foi aplicado ao dicionário**: as cargas são arquivos, e o que muda na estrutura (hierarquia da NBS) depende da sua resposta na Q220-1.*

> **Situação em 16/11/2026:** as propostas deste documento foram **aprovadas** (D-N588; Q220-1, Q220-5 e Q221-1 a Q221-13) e **consolidadas na revisão 45** (documentos 222 e 223, D-N589). As cargas foram refeitas na pasta `Carga45-20261116`, que substitui os arquivos de NBS, cClassTrib, CFOP e unidades das cargas citadas aqui. O texto abaixo fica como histórico.

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| | NCM | NBS |
|---|---|---|
| Fonte | JSON do Portal Único (CLASSIF), Resolução Gecex 926/2026, baixado em 16/11/2026 | PDF do Anexo I da NBS 2.0, **minuta de dezembro de 2018** com alterações de 6.12.18 |
| Linhas do arquivo | 15.157 | 1.211 nós (920 códigos de 9 dígitos, mais a hierarquia) |
| Linhas na carga | **15.428** (15.157 do Portal e 271 posições derivadas) | **920** códigos de 9 dígitos |
| Vigência | início de cada linha como no Portal (de 01/04/2022 a 01/10/2026); fim 31/12/9999 | início **01/01/2019 (leitura minha)**; fim 31/12/9999 |
| Situação do registro | `processada` | `com_pendencia` |
| Hash SHA-256 | 3fb7b068c529… | 68a5103b459d… |

A carga está na pasta `CargaNCM-NBS-20261116` (zip do mesmo nome), com o LEIA-ME e a ordem: nomenclatura, classificação da NCM, NBS, registro das cargas. A NCM tem que entrar **antes** das cargas que citam códigos NCM (Carga40, Carga42 e Carga43). Duas colunas são só de conferência e o carregador as descarta: `Origem_Linha` (NCM) e `Codigo_NBS_Formatado` (NBS).

## 2. NCM

**Níveis carregados (15.428 linhas):** 96 capítulos, 1.228 posições, 1.024 subposições de 5 dígitos, 1.661 de 6, 903 itens de 7 e 10.516 subitens de 8 dígitos. Só o subitem de 8 dígitos é analítico.

**O que o arquivo do Portal faz e eu tive de tratar:**

(1) **271 posições não têm linha própria.** Quando a posição de 4 dígitos tem uma única subposição (por exemplo 0205, que só tem 0205.00.00), o Portal publica só o filho. Sem a posição, o pai do filho viraria o capítulo e a árvore perderia um nível. Criei as 271 posições (`Origem_Linha` = `derivada`), com a descrição do filho único; cada uma foi conferida (tem um e só um filho direto). A lista está em `NCM_posicoes_derivadas_271.csv`. Duas delas, 2203 e 2206, são citadas pela Carga43 do Imposto Seletivo.
(2) **Tags nas descrições** (`<sup>`, `<sub>`, `<i>`) foram convertidas para texto simples.
(3) **Alíquota de IPI e unidade estatística** ficam vazias: o JSON do Portal não traz. Entram pela Carga42 (TIPI) e por outra fonte.
(4) **Sem histórico e sem sucessões**: o arquivo é só a tabela vigente. O IT 2024.001 v2.40 (Q162-E1) tem as sucessões "1 para vários" da v2.30; isso não se deriva deste JSON.

**Conferências:**

- Árvore: códigos únicos, pai é prefixo existente, só a folha de 8 dígitos é analítica (verificado por regra, linha a linha).
- Os **120 códigos NCM citados nas cargas anteriores** (Carga40, Carga42, Carga43 e outras) existem todos; nenhum falta.
- **25 códigos novos em 2026:** os da Resolução Gecex 812/2025 (a partir de 01/02/2026) e da 926/2026 (a partir de 01/10/2026), em `NCM_novos_em_2026.csv`. O **85181020** (outros microfones, sem suporte) começa em 01/10/2026, o que **confirma a metade da Q162-E1** sobre a data; as sucessões continuam sem fonte.

## 3. NBS

**O que o PDF dá:** 5 seções, 26 capítulos (o 16 é "Reservado para possível uso futuro", sem códigos), 101 posições com linha própria, 130 subposições de 6 dígitos, 50 de 7, 10 itens de 8 dígitos e **920 códigos de 9 dígitos**. 45 posições de 4 dígitos não têm linha própria (um só código de 9 dígitos); criei-as só na conferência, como na NCM.

**Três achados:**

(1) **`Cad_NBS` não guarda a hierarquia.** Ela tem só o código de 9 dígitos, a descrição e a vigência. `Cad_Lista_Legal_Item` liga a NBS por `ID_NBS`, enquanto a NCM da mesma lista aceita qualquer nível. Se um anexo citar a NBS por posição ou subposição (não conferi isso nos anexos que li), não há onde ligar; e o motor também não tem como subir de um código de 9 dígitos à sua posição ou ao seu capítulo. A NCM resolve isso com nível, pai e analítico em `Cad_Classificacao_Mercadoria`. **Proposta na Q220-1.** Enquanto isso, a hierarquia (1.287 linhas, com as seções) está em `NBS_hierarquia_referencia_nao_carregada.csv` e não entra na carga.
(2) **O PDF é uma minuta de dezembro de 2018**, sem número de portaria e sem data de início. Não sei se a NBS vigente em 2026 é ela, ou se teve revisões (o IBS e a CBS usam a NBS). Por isso a carga está `com_pendencia` e a vigência de 01/01/2019 é provisória. **Q220-3.**
(3) **Qualidade da leitura:** a primeira leitura perdia 10 itens de 8 dígitos (por exemplo 1.0401.11.1 e 1.0901.51.1); corrigi e conferi que todo código de 9 dígitos tem pai existente e que o total (920) não mudou. Amostras e as descrições mais longas foram conferidas à mão; as descrições quebradas em duas linhas e as quebras de página foram tratadas.

## 4. IT 2025.002 v1.70 (tabelas cClassTrib, CST e cCredPres)

O PDF tem 13 páginas, de setembro de 2026: **descreve as colunas das três tabelas e lista o que mudou de versão em versão** (1.10 a 1.70). **Não traz as linhas das tabelas**: elas ficam na planilha e nos serviços do Portal (SVRS e consumo.tributos.gov.br). A v1.70 também **não é a vigente**: o Ato Técnico Conjunto 10/2026 (documento 161) trouxe a v1.71.

**O que o dicionário já cobre** (conferi campo a campo): os indicadores de `cClassTrib` e de CST (`Cad_Cclasstrib`, `Cad_Cst`), as marcas por modelo (`Cad_Cclasstrib_Modelo`), o anexo técnico ZXXXY (`Codigo_Anexo_Tecnico`), `ind_gpBioDiferenca`, `tpRBSN`, `tpDoacao`, `ind_RedutorBC` e as colunas novas de `cCredPres` (`indDecPag`, `indNFe`, `indNFCe`, `indCTe`, `indNFSe`, `pRedTransicaoIBS`) em `Cad_Credito_Presumido_Ibs_Cbs`. As alíquotas padrão da seção 05 (2026: IBS estadual 0,1, municipal 0, CBS 0,9; 2027 e 2028: 0,05 e 0,05, CBS a aguardar) batem com `Cad_Aliquota`.

**O que não está no dicionário:**

(1) **`ind_DIR`** (criado na v1.60; na v1.70 liga e desliga o 410037 e o 200012 e o 200033). O IT o lista entre os indicadores de modelo, ao lado de DeRE e DUIMP, mas **não define a sigla**; leio como a declaração de importação de remessa (combina com os novos 400004, remessas internacionais, e 410037, importação sem incidência). É uma marca por modelo, no padrão da `Cad_Cclasstrib_Modelo`, que **só ganha linha quando o modelo entrar em `Cad_Modelo_Documento_Fiscal`** (hoje o cadastro não tem DIR). O mesmo vale para `ind_DUIMP`, listado como indicador de modelo; o dicionário tem `Indicador_Duimp` em `Cad_Cclasstrib` com outro sentido ("exige o número da DUIMP"). **Q220-2.**
(2) **Os dados.** Nenhuma carga anterior tem as linhas de cClassTrib, CST ou cCredPres (não achei nenhum dos 16 códigos novos das v1.50 a v1.70, como 000005, 000006, 200054 a 200056, 400003, 400004 e 550024 a 550029, em carga alguma). Para carregar preciso da **planilha da v1.71**. **Q220-4.**

## 5. O que continua aberto

| Id | Assunto | Com quem |
|---|---|---|
| Q220-1 | Estender `Cad_NBS` com nível e pai (hierarquia) | Você |
| Q220-2 | `ind_DIR` e `ind_DUIMP` como marcas de modelo | Você |
| Q220-3 | Versão vigente da NBS e data de início | Você |
| Q220-4 | Planilha da tabela cClassTrib v1.71 | Você |
| Q220-5 | Aceitar as posições derivadas (271 da NCM, 45 da NBS) | Você |

## 6. Limites

- Não tive o Portal Único por conexão direta (o proxy recusou e não contornei); trabalhei só com o arquivo que você anexou.
- Não validei a NBS contra uma versão oficial vigente; a carga é de partida.
- Não executei as cargas contra um banco: conferi a estrutura e as regras por script (árvore, unicidade, referências cruzadas com as cargas anteriores).
- Nada foi aplicado ao dicionário (revisão 44, 1.229 entidades e 14.261 campos, sem mudança).

# Origem: documento 221

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Tabelas do Portal da NF-e e da Receita, NT 2023.01 e atos da NBS — Documento 221

*Você respondeu "Q218-18 - Sim" e enviou 22 arquivos (a NT 2023.01 em perguntas e respostas e 21 tabelas do Portal da NF-e e da Receita) e, depois, 12 PDFs sobre a NBS. Li tudo, conferi contra o dicionário (revisão 44) e as cargas anteriores e gerei as cargas que o dicionário comporta; o que não tem entidade virou **proposta** com pergunta. **Nada foi aplicado ao dicionário.** O aviso A22 já entrou no desenho do documento 218; a resposta "Sim" da Q218-18 só o confirma.*

> **Situação em 16/11/2026:** as propostas deste documento foram **aprovadas** (D-N588; Q220-1, Q220-5 e Q221-1 a Q221-13) e **consolidadas na revisão 45** (documentos 222 e 223, D-N589). As cargas foram refeitas na pasta `Carga45-20261116`, que substitui os arquivos de NBS, cClassTrib, CFOP e unidades das cargas citadas aqui. O texto abaixo fica como histórico.

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

| Arquivo recebido | Destino | Resultado |
|---|---|---|
| IT 2025.002 v1.71, cClassTrib e CST | `Cad_Cst`, `Cad_Cclasstrib`, `Cad_Cclasstrib_Modelo` | **18 CST** (36 linhas, uma por tributo), **173 cClassTrib**, **2.941 marcas** de modelo (173 × 17); responde a Q220-4 |
| IT 2025.002 v1.70, cCredPres | `Cad_Credito_Presumido_Ibs_Cbs` | **13 linhas** |
| IT 2023.002 v2.00 e v2.10, CFOP | `Cad_CFOP` | **619 CFOP**; as duas versões têm as mesmas marcas; a v2.10 acrescenta Título e Descrição |
| Municípios (arquivo 250210) | `Cad_Municipio` | **5.571** em 27 UFs |
| Países da NF-e (NT 2018.003 v1.01) | `Cad_Pais` | **261 códigos** (aba `cPais_2`) |
| Unidades comerciais (2016) e uTrib (IT 2024.001 v2.40) | `Cad_Unidade_Medida` | **68 unidades** |
| Códigos de produto ANP (18/11/2024) | `Cad_Produto_Anp` | **1.031 códigos**, 120 sem descrição |
| NCM x uTrib de 01/02/2026 e de 01/10/2026 | `Cad_Classificacao_Mercadoria.Unidade_Estatistica` | **10.516 NCM** (confere 100% com os itens do Portal) |
| Meios de pagamento (04/03/2026) e bandeiras | `Cad_Classe_Sistema` | domínio `forma_pagamento_dfe` com **23 valores**; `meio_pagamento_vinculo_dfe` confirmado; bandeiras (28) em proposta |
| Combustíveis monofásicos, pBio obrigatório, FCP por UF, prefixo GS1, tipo e espécie de veículo, regime especial (PR), CNPJ alfa, lista de serviços (LC 116), alíquota da CBS | sem entidade | **propostas** (seção 4) |
| NT 2023.01, perguntas e respostas (22/05/2023) | documentos 170 e 218 | seção 5: **três lacunas** no dicionário |
| 12 PDFs de atos da NBS | Q220-3 | seção 6: a **NBS 2.0 continua vigente**; resta confirmar qual é o PDF |

A carga está na pasta `CargaPortalNFe-20261116` (zip do mesmo nome), com LEIA-ME, ordem de carga, registro das cargas e o hash dos 22 arquivos. A carga da NCM e da NBS (documento 220) foi **reemitida** só para trocar o texto da vigência da NBS (seção 6); os dados não mudaram.

## 2. As cargas

| Arquivo | Linhas | O que tem de importante |
|---|---|---|
| `Cad_Cst_IBS_CBS_18_codigos_x_2_tributos` | 36 | os 18 CST, uma linha para a CBS e outra para o IBS (Q221-1); `Familia` vazia (a IT não define família) |
| `Cad_Cclasstrib_173` | 173 | aponta o CST pela linha da CBS; segue a regra da Q161 (`Indicador_Mono_Dif` vazio; `Indicador_Grupo_Biocombustivel_Diferenca` e `Codigo_Anexo_Tecnico` preenchidos) |
| `Cad_Cclasstrib_Modelo_173x17_AGUARDA_MODELOS` | 2.941 | **não carregar ainda**: `Cad_Modelo_Documento_Fiscal` não tem dados; a coluna `Indicador_Modelo_IT` troca por `ID_Modelo_Documento` pelo mapa proposto |
| `Cad_Credito_Presumido_Ibs_Cbs_13` | 13 | percentuais e reduções de transição vão **como texto publicado** (colunas `_TEXTO`), porque a planilha mistura número, fórmula e texto de lei |
| `Cad_CFOP_619` | 619 | `Indicador_Combustivel` = sim para `indComb` 1 ou 2 (63 CFOP); valor bruto na última coluna (Q221-6) |
| `Cad_Municipio_5571`, `Cad_Pais_NFe_261`, `Cad_Unidade_Medida_68` | 5.571, 261, 68 | ver seção 3, itens 11 a 13 |
| `Cad_Produto_Anp_1031` | 1.031 | códigos do Portal; descrição e datas da tabela SPED GLOBALANP v16 (908 códigos) |
| `Cad_Classificacao_Mercadoria_NCM_Unidade_Estatistica_10516` | 10.516 | atualiza a NCM da carga do documento 220 (Q221-8) |
| `Cad_Classe_Sistema_forma_pagamento_dfe_23_valores` | 23 | `tPag`, com vigência de cada código |
| `Cad_Classe_Sistema_meio_pagamento_vinculo_dfe_atualiza_6_valores` | 6 | tira o "provisório até a tabela nacional" dos códigos 15, 17, 18, 20, 23 e 24 |

## 3. O que a conferência achou

**CST e cClassTrib**

(1) **O CST de IBS/CBS tem 18 códigos, não 19.** A seção de `Mov_Apuracao_Tributo_Item.ID_Cst` do documento 10 fala em "um CST próprio de 19 códigos". A tabela da v1.71 tem 18 (000, 010, 011, 200, 220, 221, 222, 400, 410, 510, 515, 550, 620, 800, 810, 811, 820, 830). Corrijo o texto na consolidação (Q221-1 inclui o aceite).

(2) **Os códigos novos das v1.50 a v1.70 estão todos na tabela:** conferi 000005, 000006, 200054 a 200056, 400003, 400004 e 550024 a 550029, que o documento 220 dizia não existirem em carga nenhuma. A tabela tem 173 classificações, todas com início em 01/01/2026; os cClassTrib `220001`, `220002` e `220003` têm **fim em 01/01/2026**, o mesmo dia do início (vigência de um dia, "inclusão de fim de vigência" da v1.71). Distribuição por CST: 200 (56), 410 (38), 550 (29), 820 (9), 620 (7), 000 (6), 011 (5), 221 (4), 400 (4), 811 (3), 220 (3), 010 (2), 800 (2) e um cada em 222, 510, 515, 810 e 830.

(3) **O `620003` (monofásica com responsabilidade de retenção de tributos por terceiros) vem sem nenhuma marca de grupo monofásico** (`ind_gMonoPadrao`, `ind_gMonoReten` e `ind_gMonoRet` zerados), embora o CST 620 exija o grupo monofásico. Pode ser erro da tabela; pergunto à Receita (C358). O `620007` (perecimento no regime monofásico) também não tem marca, o que é coerente com o evento.

(4) **Duas colunas da tabela não têm campo.** O **Tipo de Alíquota** tem cinco valores (sem alíquota 89, padrão 64, uniforme setorial 8, fixa 7, uniforme nacional de referência 5) e **não existe** em `Cad_Cclasstrib` (Q221-2). A coluna **ANEXO** vem em dois formatos: 33 classificações com o anexo técnico de 5 posições (ZXXXY) e **19 só com o número do anexo da LC 214 (1 a 15)**, que não cabe em `Codigo_Anexo_Tecnico` (código de 5); essas ficam vazias e o número vai ao arquivo de conferência (Q221-3).

(5) **Redução diferente entre IBS e CBS:** só o `200025` (serviços de educação do ProUni): IBS 60%, CBS 100%. As outras 172 têm o mesmo percentual nos dois tributos (112 sem redução, 26 com 100%, 23 com 60%, 5 com 40%, 3 com 30% e as demais com 70% ou 80%).

(6) **Marcas de modelo** (quantas classificações cada indicador permite): NF-e 104, NFS-e 73, DUIMP 62, NFC-e 40, NFeABI 19, NFCom 16, NF3e 15, DeRE 13, CT-e 12, CT-e OS 12, NFAg 11, DIR 11, NFGas 10, BP-e 9, BP-e TA 8, BP-e TM 3 e NFS-e Via 1. **Três classificações não permitem nenhum modelo:** `410011` (ouro como ativo financeiro), `410028` (bens imóveis de pessoa física não contribuinte) e `410034` (fundos de investimento). Faz sentido para as duas primeiras, que a NFeABI ou outro documento tratam fora da tabela, e a v1.71 desativou o `410028` para a NFeABI e o `410034` para a DeRE; deixo como veio.

(7) **`ind_DUIMP` é marca de modelo** (a v1.71 o lista ao lado de DeRE e DIR, "criação do indicador ind_DUIMP"), **não** "exige o número da DUIMP". O `Indicador_Duimp` de `Cad_Cclasstrib` tem outro sentido e a tabela não traz coluna para ele: ficou vazio (Q221-5). **DIR continua sem definição no IT** (só ABI e DeRE são definidos): 11 classificações a permitem.

**cCredPres**

(8) Os 13 códigos têm início de CBS em 01/01/2027 (códigos 1 a 7, 10 e 13) e de IBS em 01/01/2027 ou 01/01/2029 (3, 8, 9 e 12). `ind_gIBSCredPres` e `ind_gCBSCredPres` são sim/não no IT ("indica se deve ser preenchido o grupo"); no dicionário o campo tem três valores (`nao_permite`, `permite`, `exige`). Mapeei 1 para `exige` e 0 ou vazio para `nao_permite`; **`permite` não aparece na planilha** (Q221-7). Os cClassTrib da nota referenciada (410014 a 410017, nos códigos 1 a 4) existem todos na tabela; nos códigos 5 a 13 a planilha traz condição em texto, que foi para `Condicao_Nota_Referenciada`.

**CFOP**

(9) Os 619 CFOP têm código único, início de vigência quase sempre em 01/01/2006 (560) e **nenhum com fim**. Os indicadores da v2.00 e da v2.10 são idênticos. **72 CFOP** têm `indExcIBSCBS`. O IT define `indComb` como sim/não ("permitido em operação com combustível ou lubrificante"), mas a tabela usa **0 (556), 1 (16) e 2 (47)**: o 1 reúne armazenagem, retorno e venda a consumidor final (1663, 1664, 5663 a 5667, 6663 a 6665) e compras do exterior (3651 a 3653); o 2 reúne compra, transferência e venda dentro do país (1651 a 1659 e semelhantes). O significado exato não está no IT: C359 e Q221-6.

**NCM x uTrib**

(10) A tabela de **01/10/2026** tem 10.516 NCM, **igual ao conjunto dos 10.516 itens analíticos do Portal**, sem diferença de código, de vigência ou de unidade. A de 01/02/2026 tem 10.520: cinco NCM que **acabaram em 01/10/2026** (59039000, 65061000, 73063000, 74061000 e 84129020) e não tem o 85181020 (novo em 01/10/2026, como já vimos na Q162-E1). A unidade de todos os códigos em comum é a mesma nas duas. Distribuição: KG 7.601, UN 2.461, M2 141, M3 135, PARES 58, TON 43, LT 34, METRO 15, DUZIA 10, QUILAT 9, G 4, 1000UN 4 e MWHORA 1. **A sigla do litro é `LT`** (o exemplo do dicionário diz "L").

**Geografia, unidades e produtos**

(11) **Municípios:** 5.571 em 27 UFs, código de 7 dígitos com o prefixo da UF conferido, sem repetição; o arquivo é de 10/02/2025 e não tem código Siafi. **Países:** a aba `cPais_2` é a completa (264 linhas, 261 códigos); tem **MACEDONIA DO NORTE** e **ESSUATINI**, que a aba `cPais` não tem. Três códigos aparecem com dois nomes (1988 COVEITE e KUWAIT, 4499 MACEDONIA e MACEDONIA DO NORTE, 7544 SUAZILANDIA e ESSUATINI), todos "apenas alteração de nome" sem a data da troca: guardei o nome novo e o antigo no motivo. Doze códigos acabaram em 31/05/2018. **Quinze países de 2017 não têm ligação com o código Siscomex** na Carga32 (lista no arquivo de conferência); a tabela não traz ISO.

(12) **Unidades:** a tabela comercial tem 61 siglas e a uTrib tem 13. **Seis siglas coincidem** (DUZIA, KG, M2, M3, PARES, TON) e **seis pares são a mesma coisa com sigla diferente** (UN e UNID, LT e LITRO, METRO e M, G e GRAMAS, QUILAT e K, MWHORA e MWH). A carga traz as 13 da uTrib mais as 55 comerciais que não repetem a sigla, **sem fundir** (Q221-9).

(13) **ANP:** 1.031 códigos de 9 dígitos, sem repetição. **908 têm descrição na tabela SPED GLOBALANP v16** (e as datas dela), 3 têm só a descrição da tabela monofásica e **120 não têm descrição em fonte nenhuma**; a tabela SPED tem **22 códigos que não estão na lista do Portal**. Os 40 produtos da tabela monofásica estão todos na lista. Sete códigos têm data de fim na SPED.

**Pagamentos**

(14) `tPag` tem **23 códigos** (a planilha lista de 01 a 24 com lacunas, mais 90, 91 e 99); os códigos **23 (PIX automático) e 24 (TEF, book transfer) valem desde 04/05/2026** e o **91 (pagamento posterior) desde 03/11/2025**; os cinco novos de 01/07/2024 são 05, 17, 20, 21 e 22. Os seis códigos do vínculo de pagamento da IT 2026.001 (15, 17, 18, 20, 23 e 24) **estão todos na tabela**, o que confirma o domínio `meio_pagamento_vinculo_dfe` da Q162-1. `Mov_Nota_Fiscal_Saida_Pagamento.Bandeira` guarda só o código de 2 posições: a tabela de **28 bandeiras** (01 Visa a 27 Ticket, mais 99) fica como domínio proposto, para validar o campo.

## 4. As tabelas sem entidade no dicionário

Cada uma está em `07-propostas`, com a pergunta correspondente na seção 7.

(15) **ICMS monofásico por produto ANP** (`Cad_Icms_Monofasico_Ad_Rem_por_Produto_Anp_PROPOSTA`): 40 produtos na tabela atual, **vigente desde 01/01/2026**, em três valores: **R$ 1,17 por litro** (21 produtos: diesel B, B100 e diesel para geração de energia), **R$ 1,57 por litro** (15: gasolina A e C, etanol anidro) e **R$ 1,47 por quilograma** (4: GLP, butano e propano); mais **151 linhas de histórico** com as janelas de vigência (sem buraco nem sobreposição por produto; as janelas começam em 01/05/2023, 01/06/2023, 01/02/2024, 08/05/2024, 03/12/2024, 01/02/2025 e 01/11/2025). A tabela traz também `pBio` (28 produtos) e `origComb`. `Cad_Aliquota_Combustivel` é só de CBS e IBS (documento 170), e o item da nota guarda a alíquota ad rem no complemento; **não há onde guardar a tabela de alíquotas do ICMS**, que o ERP precisa para validar a nota (Q221-10).

(16) **Mistura obrigatória (`pBio`)** (`Cad_Combustivel_Mistura_Obrigatoria_pBio_PROPOSTA`, 23 linhas): hoje a gasolina C comum e aditivada tem **32% de anidro desde 01/08/2026** (30% de 01/08/2025 a 31/07/2026; 27% de 16/03/2015 a 31/07/2025) e a premium, **25%**. O campo `Combustivel_Percentual_Biodiesel` do item existe, mas o percentual obrigatório por produto e data não: sem a tabela o ERP não confere a nota (Q221-10).

(17) **Fundo de Combate à Pobreza por UF** (`Cad_Fcp_Aliquota_por_Uf_PROPOSTA`, 30 alíquotas em 27 UFs): 4 UFs sem FCP (AC, AP, PA e SC), 20 com alíquota fixa de 2% (algumas com mais de uma alíquota possível: AL 1% e 2%, AM 2% e 1,2%, SE 2% e 1%), RJ com máximo de 4% e GO, MT e RR com "máxima 2%, padrão". O dicionário só tem os valores do FCP nos movimentos (DIFAL e ST); falta a tabela de referência (Q221-11).

(18) **Prefixo GS1** (127 faixas, sem sobreposição; Brasil 789 a 790) para validar o GTIN; **tipo e espécie de veículo** (39 pares, desde 12/03/2020), para o `veicProd`; **padrão do número do processo de regime especial** (só o Paraná, `NNNNN/AAAA`, com a expressão regular); **CNPJ alfanumérico de teste** (35 CNPJ em 9 UFs, todos com os dois dígitos verificadores corretos conforme o cálculo do módulo 11 do alfanumérico; o `PC3D315K000193` aparece no RS e no ES). Os CNPJ de teste não devem entrar como dado de produção: servem de massa de teste (Q221-11).

(19) **Lista de serviços da LC 116** (`cListServ`, 200 subitens de 40 itens): é o que a NF-e traz no grupo de ISS; no dicionário corresponde aos níveis item e subitem de `Cad_Servico_Tributacao_Nacional`, que **ainda não tem nenhuma carga** (a NFS-e Nacional traz o desdobro de 6 dígitos). Ficou como proposta porque `Analitico` depende de qual documento (Q221-11).

(20) **Alíquota da CBS de 2026: 0,9%** (IT 2026.002 v1.00); **2027: "aguarda legislação"**. Confere com `Cad_Aliquota` de 2026 e não gera carga.

## 5. NT 2023.01, perguntas e respostas (versão de 22/05/2023)

São 25 perguntas sobre o ICMS monofásico dos combustíveis (Convênios ICMS 199/22, 15/23 e 19/23) na NF-e e na NFC-e. O que muda para o dicionário:

(21) **Três lacunas.** (a) **`origComb` é repetível:** as perguntas 6 e 16 mandam incluir "tantos registros quantos necessários até totalizar 100%", e no GLP/GLGN o 100% vale em separado para o nacional e para o importado (o exemplo tem três registros nacionais e dois importados); o item da nota tem **um único conjunto** (`Combustivel_Indicador_Importado`, `ID_Estado_Origem_Combustivel` e `Combustivel_Percentual_Origem`), que não comporta o exemplo (Q221-12). (b) **`pRedAdRem` e `motRedAdRem`** (pergunta 11, redução da alíquota ad rem por benefício fiscal): **não existem** no dicionário; a própria NT diz que o tratamento dos benefícios "será disponibilizado", então fica como pergunta sem urgência (Q221-12). (c) A **tabela de alíquota ad rem e de mistura obrigatória** (seção 4) não tem entidade.

(22) **O que o dicionário já cobre.** O complemento do item guarda `qBCMonoRet`, `qBCMonoReten` e `qBCMonoDif` (quantidade), `pDif` (percentual), `vICMSMonoOp` (valor da operação) e a alíquota ad rem diferida; o item guarda `pGLP`, `pGNn`, `pGNi` e `pBio`; `Mov_Apuracao_Tributo_Item.Forma_Tributacao` cobre a alíquota específica por unidade. As regras de preenchimento por CST (02, 15, 53 e 61), os exemplos numéricos (12% de B100 e 27% de EAC, alíquotas R$ 0,9456 e R$ 1,22 de 2023) e o arredondamento da pergunta 20 (**ABNT NBR 5891**, quatro casas: 0,63043152 vira 0,6304 e 0,31516848 vira 0,3152) são regra de cálculo do motor e entram no desenho do documento 218; **confira que os valores do exemplo são de 2023** e que a tabela atual (R$ 1,17, 1,57 e 1,47) já os substituiu.

(23) **Datas e validações da NT:** obrigatória desde **01/05/2023** (diesel, biodiesel e GLP/GLGN) e **01/06/2023** (gasolina e etanol anidro); os campos novos **não foram validados** até 31/08/2023 (pergunta 3); estoques, notas em trânsito, devoluções e retornos de armazenagem passam à sistemática monofásica por similaridade (perguntas 22 a 24). **Esta é a versão de 22/05/2023:** o layout posterior da NF-e pode ter mudado (a própria NT avisa que a gasolina e o etanol anidro entrariam "numa próxima atualização"); não conferi a versão atual.

## 6. Atos da NBS (Q220-3)

(24) **A NBS 2.0 continua vigente em 16/11/2026, pelo que você enviou.** A **Portaria Conjunta RFB/SCS nº 1.429, de 12/09/2018** aprovou a NBS 2.0 e as NEBS 2.0 e **produz efeitos desde 01/01/2019** (art. 3º); a **nº 2.000, de 18/12/2018** substituiu os Anexos I e II; a **Portaria ME nº 413, de 19/08/2019**, art. 10, manda aplicar a versão 2.0 **da nº 2.000/2018** até novo ato conjunto e revogou a Portaria Interministerial 385/2012 e a nº 1.429/2018; a **Portaria Interministerial MDIC/MF nº 163, de 22/01/2026**, revogou a 413/2019 e criou o **Comitê Gestor da NBS e das NEBS** (CGNBS), que decide por consenso, reúne-se ao menos uma vez por semestre e só altera a nomenclatura por **ato conjunto do Secretário da Receita Federal e do Secretário de Desenvolvimento Industrial, sem delegação** (art. 7º). As resoluções do CGNBS de 22/09/2026, publicadas em 29/10/2026 e **retificadas em 03/11/2026 para nº 1, nº 2 e nº 3** (regimento interno, formulário e o serviço "Propor Alteração na NBS/NEBS" no Gov.br), tratam só de procedimento; **nenhuma altera código**. A Portaria 413 previa revisão anual até 31/10 com efeito em 01/01; a 163/2026 não fixa calendário. Entre os PDFs, **não há ato posterior que mude a NBS**, mas não consultei o DOU de 2019 a 2026 para afirmar que não existe.

(25) **O PDF que você enviou continua sem prova de ser o Anexo I da Portaria 2.000/2018.** Os atos só trazem o Anexo como arquivo anexado ("Anexo I.pdf"), que não veio. O PDF diz "com alterações de 6.12.18", compatível com a data da 2.000/2018 (18/12/2018), mas **não** prova a identidade (Q221-13). A vigência de 01/01/2019 deixa de ser "leitura minha" (tem base normativa), e a carga segue `com_pendencia` só por isso. Os três atos mais antigos (Decreto 7.708/2012, Portaria Conjunta 1.820/2013 e Portaria Interministerial 385/2012) e a Lei 12.546/2011 (arts. 24 a 27) são a origem e a base legal; o Decreto 7.708 (art. 2º) manda adotar a NBS como **nomenclatura única** para serviços, intangíveis e operações que produzam variações no patrimônio.

## 7. Perguntas

Uma resposta por linha; recomendação minha na terceira coluna. As do contador estão no documento 188 (C358 e C359).

| Id | Pergunta | Recomendação |
|---|---|---|
| Q221-1 | O CST de IBS/CBS entra em `Cad_Cst` com **duas linhas por código** (CBS e IBS, como o desenho de `Cad_Cst` exige) e `Cad_Cclasstrib.ID_Cst` aponta a linha da **CBS**, com o Motor achando a do IBS pelo mesmo código? E o texto "19 códigos" do documento 10 passa a "18"? | Sim |
| Q221-2 | `Cad_Cclasstrib` ganha `Tipo_Aliquota` (enumeração: sem alíquota, padrão, uniforme setorial, fixa, uniforme nacional de referência), carregada da coluna "Tipo de Alíquota" (89, 64, 8, 7 e 5 classificações)? | Sim |
| Q221-3 | `Cad_Cclasstrib` ganha `Numero_Anexo_Lc_214` (código até 2, 1 a 15) para as 19 classificações que só trazem o número do anexo da LC 214, sem mexer no `Codigo_Anexo_Tecnico`? | Sim |
| Q221-4 | Os 17 indicadores de modelo do IT (NFeABI, NF-e, NFC-e, CT-e, CT-e OS, BP-e, BP-e TA, BP-e TM, NF3e, NFS-e, NFS-e Via, NFCom, NFAg, NFGas, DeRE, DIR e DUIMP) viram **17 linhas de `Cad_Modelo_Documento_Fiscal`**, com `Codigo_Interno` próprio onde não há número oficial (DeRE, DIR, DUIMP, NFS-e, NFS-e Via, NFeABI, NFAg), seguindo o mapa de `07-propostas`; as 2.941 marcas entram depois? Resolve a Q220-2 | Sim |
| Q221-5 | `Indicador_Duimp` de `Cad_Cclasstrib` (hoje "exige o número da DUIMP") **sai**, porque a v1.71 só traz `indDUIMP` como marca de modelo (62 classificações), que fica em `Cad_Cclasstrib_Modelo`? Diga o que é DIR (11 classificações) | Sim; diga o que é DIR |
| Q221-6 | `Cad_CFOP.Indicador_Combustivel` (booleano) passa a **`Tipo_Combustivel`** com os valores 0, 1 e 2 da tabela, até a Receita explicar a diferença (C359)? Hoje a carga marca "sim" para 1 e 2 e guarda o bruto | Sim |
| Q221-7 | `Indicador_Credito_Ibs` e `Indicador_Credito_Cbs` de `Cad_Credito_Presumido_Ibs_Cbs` ficam com **dois valores** (`exige` e `nao_permite`), tirando o `permite`, que a planilha não usa? | Sim |
| Q221-8 | A uTrib da NCM (tabela de 01/10/2026) entra em `Unidade_Estatistica` (10.516 NCM), como unidade provisória, e as 5 NCM extintas em 01/10/2026 ficam só no arquivo de conferência? A tabela diz "uTrib para uso em operações de comércio exterior", que na prática é a unidade estatística | Sim |
| Q221-9 | `Cad_Unidade_Medida` carrega as duas tabelas **sem fundir** (as 13 da uTrib mais as 55 comerciais) e ganha um campo `Origem_Tabela` (comercial ou uTrib de comércio exterior), para o ERP converter `UNID` e `UN`, `LITRO` e `LT` pelo cadastro de conversão? | Sim |
| Q221-10 | Entram duas entidades novas, versionadas: **`Cad_Icms_Monofasico_Aliquota`** (produto ANP, valor ad rem em reais por unidade, unidade, vigência, ato) com as 40 linhas atuais e as 151 do histórico, e **`Cad_Combustivel_Mistura_Obrigatoria`** (produto ANP, percentual de biodiesel ou anidro, vigência), com as 23 linhas? | Sim |
| Q221-11 | Entram como cadastros de referência: **FCP por UF** (30 linhas), **prefixo GS1** (127), **tipo e espécie de veículo** (39), **padrão do processo de regime especial** (PR) e **bandeiras** (28, domínio `bandeira_cartao_dfe`)? O CNPJ alfa vira **massa de teste**, e o `cListServ` espera a carga da NFS-e Nacional | Sim |
| Q221-12 | O item da nota ganha uma tabela filha **`origComb`** (indicador de importação, UF de origem e percentual, em quantas linhas for preciso), em lugar do conjunto único de três campos, e os dois campos `pRedAdRem` e `motRedAdRem` esperam o tratamento dos benefícios (a NT diz que será divulgado)? Vale para entrada e para saída | Sim para a tabela filha; os dois campos esperam |
| Q221-13 | Confirme que o PDF "Anexo I da NBS 2.0 com alterações de 6.12.18" é o **Anexo I da Portaria Conjunta RFB/SCS nº 2.000/2018** (ou envie o anexo publicado), e que a NBS 2.0 segue vigente em 2026. Fecha a Q220-3 | Confirmar |

**Sai da lista:** a Q218-18 (respondida "Sim"), a Q220-3 (o essencial está na seção 6; resta a Q221-13), a Q220-4 (a planilha v1.71 chegou) e a Q220-2 (virou as Q221-4 e Q221-5). Seguem a Q220-1 e a Q220-5.

## 8. O que não fiz

(a) **Não consultei o DOU de 2019 a 2026** para provar que não houve alteração da NBS. (b) **Não validei os dados com o contador:** tudo sai `provisorio`. (c) **Não carreguei as marcas de modelo**, porque o cadastro de modelos está vazio. (d) **Não confirmei a descrição dos 120 códigos ANP sem descrição**: a fonte seria a tabela da ANP (SIMP). (e) **Não conferi se a versão atual da NF-e mudou as regras da NT 2023.01.** (f) **Os dados de municípios são de fev/2025**: vale checar se algum município foi criado ou renomeado depois.

