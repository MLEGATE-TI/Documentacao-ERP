# MO-08 Motor de Apuração de CBS, IBS e Imposto Seletivo: destino MO-08

*Mlegate · ERP · 07/12/2026 · versão 3*

*Este destino tem **4 volumes**. O **volume 1** (este) traz as seções 1 a 5 e o texto inteiro dos documentos 36, 86, 96, 115, 116, 137, 138, 140. O **volume 2** traz os documentos 150, 153, 156, 196; o **volume 3**, os documentos 157, 158, 159, 212; o **volume 4**, os documentos 198, 200, 216. Os volumes foram divididos por tamanho (cada um com cerca de 300 KB ou menos), e não por assunto.*

*Versão 3 (07/12/2026): você escreveu **«proximo»** (D-N816). **Só corrigi** três pontos da seção 4: a **Q159-E1** e as **Q-N8-1 a Q-N8-8** **já estão no documento 38** (seção 1.65), e a **Q-N8-8** está **feita**. **Os documentos de origem e o resto deste volume não mudaram**; nada foi aplicado ao dicionário (revisão 74).*

*Versão 2 (07/12/2026): você mandou o **pacote oficial da DeRE v1.4.0** (manual do usuário, leiautes dos eventos, tabelas, regras de validação, esquemas XSD, manual do desenvolvedor, Receita Integra e a Nota Orientativa 2026.001) e a **Resolução CGIBS nº 6/2026** (Regulamento do IBS). Li esses arquivos e registrei na **nova seção 2.15** o que mudou, o que o dicionário (revisão 73) tem e **não tem** de cada evento, as perguntas novas (seção 4) e os limites (seção 5, limites 9 a 14). **Isso responde em parte a Q198-12** (o manual oficial **chegou**; o **ato conjunto** do fator de redução da importação e o **ato do valor de referência do IS** **não**). **Nada foi aplicado ao dicionário.** **Os dezenove documentos continuam inteiros e sem alteração.***

*Os **dezenove documentos** deste destino são os que o plano (documento 289, versão 7) deu ao MO-08: **36, 86, 96, 115, 116, 137, 138, 140, 150, 153, 156, 157, 158, 159, 196, 198, 200, 212 e 216**. Entram **inteiros e sem alteração** (os títulos descem um nível; a linha de autoria com a data de cada um vem antes do texto). Três observações sobre a origem. **(1)** O **137** só existia em Word (pasta da revisão 25); entra **convertido para texto**, com o sumário que o Word gerou retirado. **(2)** Os **138, 140 e 153** começam com um título «Sumário» **vazio**, que é resto da conversão do Word; **retirei só essa linha** e mais nada. **(3)** O **36** é a cópia da pasta `Documentacao-ERP\documentos` (a única que achei, com data de novembro de 2026); o **86** e o **96** vieram de pastas de revisões antigas; o 96 e o 86 **chegaram do MO-09**, onde eu os tinha posto só pelo título (a Q289-9 permite reclassificar: abri os dois e são da CBS).*

# 1. O que o motor faz

É o **motor que calcula a CBS e o IBS** (a reforma do consumo: LC 214/2025, com as alterações da LC 227/2026, e o Decreto 12.955/2026) **e o Imposto Seletivo**, e que **guarda o que a lei manda guardar em torno desse cálculo**: a **qualificação do participante** perante a CBS; o **fato gerador**, o ajuste, a devolução, os acréscimos do art. 27 e a **transição de 2026**; o **adiantamento de clientes**; os **regimes setoriais** (bares e restaurantes, cooperativa, locação por temporada, agência de turismo); as **compras governamentais** e a **Zona Franca de Manaus e as áreas de livre comércio**; os **regimes específicos** de serviços financeiros, seguro e plano de saúde (a **DeRE**), com o **crédito de quem compra** esses serviços; as **plataformas digitais**; a **defesa do contribuinte** (LC 225/2026) e as **multas**; e o **Imposto Seletivo**. O motor **só registra** o que depende de ato do fisco (D-N284): a multa do auto de infração, a contumácia e o split payment **não são calculados** pelo ERP.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 22, **parcial, 70%** (desenho 80, regras 65, código 50), segundo o documento 246. Os percentuais **não foram recalculados** por esta reunião |
| **No dicionário** | **Aplicado**: todos os 19 documentos entraram (seção 3.2). O que cada um ainda chama de «proposta» **já entrou**, salvo o que a seção 3.3 lista |
| **Entidades ligadas ao motor** | **116**, com **1.779 campos** e **429 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Perguntas em aberto para você** | **Duas avulsas** no documento 38, seção 1: **Q-E** (quais clientes são cooperativas e quantos associados cada uma tem) e **G-10** (escrituração periódica do IBS e da CBS: aguardar o leiaute oficial). Nenhuma das perguntas dos 19 documentos está aberta com você (seção 4) |
| **Materiais que ainda não chegaram** | O **ato do Poder Executivo** sobre a metodologia do valor de referência do Imposto Seletivo (art. 414, § 2º; Q196-10); o **ato conjunto** do fator de redução da importação (art. 328, § 5º; Q198-12). **O manual oficial da DeRE chegou na versão 2 (pacote v1.4.0, seção 2.15)** |
| **Perguntas para o contador** | Só no documento 188: Parte 4 (C100 a C211, IBS e CBS), Parte 7 (C226 a C232, documentos 159 e 196), Parte 8 (C233 a C238, documento 198), Parte 9 (C239 a C245, documento 200), Parte 17 (C287 a C295, documento 212) e Parte 21 (C324 a C334, documento 216) |
| **Decisões** | Documento 14: D-N35 a D-N41; D-N267 a D-N290 (conferência do decreto, D-N282 o split adiado); D-N366 (DeRE mensal); D-N404 e D-N415 (lista legal e qualificação); D-N439, D-N458, D-N467, D-N477, D-N499, D-N527, D-N532, D-N538, D-N554 e D-N576 (seção 3.2) |
| **O que não está pronto** | A **carga da lista legal é provisória** (708 linhas); as **alíquotas do Imposto Seletivo** são provisórias (MP 1.399/2026); o **split payment e o prestador de pagamento** ficam para janeiro de 2028 (D-N282 e D-N391); o **leiaute oficial da escrituração periódica** do IBS e da CBS não saiu (G-10); **nada foi gerado nem validado** contra o ambiente da Plataforma da CBS |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo e das respostas registradas. **Vale o texto das origens** (volumes 1 a 4) e, onde houve resposta sua depois, o documento 14.*

## 2.1 Onde o motor se apoia

O dicionário já tinha, antes da CBS, o **regime híbrido do Simples** (`Cad_Participante_Regime_Ibs_Cbs`), o **regime específico** do participante (`Cad_Participante_Regime_Especifico`), o **crédito escriturável** (`Mov_Credito_Fiscal`), as **compensações** (`Mov_Perdcomp`), o **certificado digital** e o **Motor de Regras**, que escolhe o código de classificação tributária (`Cad_Cclasstrib`) e onde mora o percentual de redução. A **apuração por item** (`Mov_Apuracao_Tributo_Item`) e o **espelho** da apuração da CBS também já existiam. Os documentos desta reunião **acrescentam o que faltava em cima dessa base**; nenhum troca a base.

## 2.2 A Plataforma da CBS, o regime regular no Simples e as cooperativas (documento 36)

O documento lê os 12 materiais oficiais que você mandou em 05/10/2026 e propõe pouco: **4 entidades novas** (mais 2 opcionais, se houver cliente cooperativa), campos em 4 entidades existentes e as decisões D-N35 a D-N41. Três pontos pesam. **(a)** A **Resolução CGSN nº 189 foi revogada pela nº 191** (nota de 12/10/2026, documento 48): a obrigatoriedade do **Emissor Nacional** para ME e EPP e as regras do art. 59 da nº 140 valem **a partir de 01/11/2026**. **(b)** Dois **prazos** corriam na data do documento: a opção das **cooperativas** pelo regime específico (até 31/10/2026) e o **cancelamento** do regime regular de IBS e CBS no Simples (de 02/11 a 30/11/2026, irretratável). **Os dois já passaram em 07/12/2026**; não conferi nas fontes oficiais se foram prorrogados. **(c)** A **Plataforma da CBS** (Apuração Assistida, API de débitos, Calculadora, formas de extinção do débito) é **simulada em 2026**, sem pagamento real. A seção 12 do documento revisa as **APIs de apuração para a versão 2**.

## 2.3 A conferência do decreto, a ordem de desenho e os blocos (documentos 86 e 115)

O **86** responde às **treze perguntas** (Q70-1 a Q70-13) da conferência do Decreto 12.955/2026: perfis de cliente, **módulo completo de Comércio Exterior** (Q70-2, opção B), **qualificação guardada** (Q70-3), listas legais por NCM e NBS, redutor da DeRE, suspensão sem habilitação, nota de aquisição com crédito presumido, **split payment** (adiado), agência de turismo, auto de infração e brindes e doações. Três achados mudaram a leitura: a **fórmula «por dentro» da base é só de 2026** (art. 584), o que a torna **parâmetro com vigência de um ano**; há clientes de perfil específico (exterior, locadores, equiparados a instituição financeira); e o **split payment é obrigação do prestador de pagamento** (art. 28), cabendo ao ERP **mandar os dados** e deixar o vínculo no documento fiscal.

O **115** detalha a **ordem dos blocos** (Q94-1): corrige uma contagem do documento 94, **parte o B0 em B0a e B0b** (Q115-3) e fixa a ordem **B2 sozinho, depois B0a** (Q115-1 = B). Os **acréscimos do art. 27** (multa de 0,33% ao dia, teto de 20%, juros pela Selic mais 1%) saem do B1 e vão para o B0a (Q115-2), como **parâmetros com vigência**. A **Duimp só é registrada**, nunca gerada nem transmitida (Q94-2). **Atenção:** o documento pede que você confirme que a sua resposta «Q94-2 - Entra no cadastro» era da **Q94-4** (o campo `Tipo_Servico_Agencia` entra no cadastro da agência, não no repasse); a D-N389 adotou essa leitura e **não achei, no 14 nem no 38, confirmação sua**.

## 2.4 A qualificação do participante, a lista legal e a LC 227 (documentos 116, 137 e 138)

O **116** desenha o **B2**: **uma entidade com vigência** (`Cad_Participante_Qualificacao_Cbs`, 20 campos), em que o **tipo é valor de um domínio aberto** (`qualificacao_cbs`, **30 tipos** iniciais; tipo novo é carga, não campo). Só o usuário com **permissão específica** cria ou altera a qualificação, e a mudança **fecha a janela anterior sem apagá-la** (Q116-7). Qualificação sem comprovante ou vencida: o Motor **sugere** e o usuário **confirma** na linha; não aplica sozinho nem bloqueia (Q116-8). O valor `cnpj_pessoa_fisica` entra em `Tipo_Inscricao` (Q116-5).

O **137** traz os **Anexos I a XV da LC 214** na redação da LC 227: **476 linhas de 14 anexos** (o **XIV, medicamentos, foi revogado**; o art. 146 passou a depender de **ato conjunto a cada 120 dias**) para a carga provisória da `Cad_Lista_Legal_Item`. Confirma o **CNPJ da pessoa física em 01/01/2027** e estende a mesma data à **obrigação de emitir documento fiscal** (Decreto 13.075/2026, art. 115, § 3º). O **138** é a **conferência da LC 227** contra o dicionário (131 artigos; **11 de impacto alto**, 30 médio), registra as suas respostas (D-N404) e propõe o desenho dos **medicamentos do art. 146**.

## 2.5 Fato gerador, ajuste, transição e as bases de cálculo (documentos 156 e 157)

O **156** é o desenho único dos **arts. 5º, 57 e 12 da LC 214**: **13 entidades novas** e 9 alteradas. Cobre a **operação equiparada** («valor inferior ao de mercado», exceção do uso preponderante), o **uso ou consumo pessoal** (catálogo de hipóteses, registro por item da aquisição, estorno e exclusão da base na alienação) e a **base de cálculo** (valor de mercado em três entidades, conversão cambial, base especial de derivativo, dação e transporte internacional, e a **liquidação da CCEE** do art. 12, § 9º). O **157** é o **B0a**: **13 entidades novas** e 24 alteradas, com o **catálogo do fato gerador** (`Cad_Regra_Fato_Gerador`, 12 linhas), o **ajuste da operação** (`Mov_Cbs_Ajuste_Operacao`, o efeito por lado e a matriz de 21 linhas), a **transição de 2026**, os **acréscimos do art. 27**, a **locação**, a entrega do arquivo ao adquirente e o cadastro da filial. Os dois seguem o padrão de **mostrar o que o dicionário já tinha antes de propor**.

## 2.6 O adiantamento de clientes (documento 153)

Está na **versão 7**. O **imposto do recebimento antecipado** entra na apuração por item; o **abatimento** vale **na competência do débito da nota de fornecimento** (Q153-15: data prevista de entrega, depois data de saída, depois data de emissão), em texto de regra. A **devolução** tem dois casos que você separou: título baixado contra o adiantamento (o cancelamento devolve o saldo, sem contas a pagar) e título recebido em banco ou caixa (o cancelamento gera contas a pagar). O adiantamento sem uso que o cliente quer de volta gera **contas a pagar e um documento de ajuste** (`Mov_Credito_Ajuste_Documento`); a **nota de débito** do recebimento entra com o rascunho automático **dependendo do contador** (Q153-C6). A **base** do IBS e da CBS no recebimento é **parâmetro provisório**.

## 2.7 Os regimes setoriais (documento 150)

O **B5** desenha **só o que faltava**: **5 entidades novas (71 campos)** e 11 existentes alteradas (17 campos novos). **Bares e restaurantes** (redução de 40%; gorjeta e valor de plataforma saem da base se segregados e **até 15%**): limite da exclusão, **conferência do repasse da gorjeta** e fornecimento sob contrato. **Cooperativa:** **transferência de crédito** do associado até o menor de dois limites, com nota de débito específica (`Mov_Cooperativa_Transferencia_Credito`). **Locação por temporada** e **agência de turismo** (o modelo de relação com agência e plataforma, Q148-15, e o tipo de serviço da agência, Q94-4).

## 2.8 Compras governamentais, ZFM e áreas de livre comércio (documento 158)

O **B3**: **10 entidades novas (155 campos)**, 5 alteradas (9 campos novos) e **20 valores de domínio**. **Compras governamentais:** o produto da CBS e do IBS vai ao ente contratante (as alíquotas dos outros entes vão a zero e a do comprador sobe à soma), com janelas de transição de 2026 a 2033; `Cad_Regra_Compra_Governamental` traz **42 linhas** (6 tipos de ente em 7 janelas). **ZFM e ALC:** a **habilitação** (inscrição na Suframa ou projeto aprovado), as **7 áreas** e os municípios, o **internamento**, a **importação com suspensão** e as ocorrências da Suframa, mais o crédito presumido. Os **códigos dos eventos fiscais** de internamento e desembaraço vêm de nota técnica que não está nos documentos (Q158-E1).

## 2.9 Artigos da LC 227 sem desenho, multas e consulta (documentos 159 e 196)

O **159** **reextrai nove artigos** que o 138 não leu (cinco não foram alterados pela LC 227), **refaz a lista dos artigos «sem desenho»** (93 restantes, dos quais 21 vão para desenho) e propõe **5 entidades novas (62 campos)**: ordem de aplicação dos institutos (art. 7º-A), consulta e contencioso (arts. 323-A a 323-M), multas (arts. 341 a 341-H) e **PNCT** (arts. 471-A a 471-C). Corrige o 138 (a linha «art. 95 (plataformas)» é do **art. 22, §§ 13 a 15**).

O **196** detalha três perguntas. **Multas (Q159-4):** vale a **opção A+**, em que o ERP **só registra** a penalidade do auto (D-N284) e dá **nove avisos** no momento em que o usuário cria o risco de multa; calcular a multa custaria **3 entidades e 51 campos** e depende de leitura do contador (C230). **Documento fiscal consolidado (Q159-10):** a lei só diz que o ato **deve permitir** (art. 60, § 7º); **não há leiaute, nota técnica nem prazo**, então o esboço (1 entidade, 12 campos) **não é recomendado antes do leiaute**. **Imposto Seletivo (Q159-11):** cinco lacunas, entre elas **dois caminhos para a alíquota** (`Cad_NCM_Imposto_Seletivo` e a lista legal); `Cad_Is_Hipotese_Base` entra com 15 campos. Traz a **MP 1.399/2026** como fato novo, lida só por fontes secundárias na data do documento.

## 2.10 A DeRE e os regimes específicos (documentos 96, 198 e 200)

O **96** aprovou o que o **usuário informa** por conta na DeRE: **uma linha mensal por conta e tipo de informação** (`Mov_Dere_Linha_Mes`, 15 campos; D-N366). O **198** (**B4**) acrescenta o que a lei manda **calcular**: a **aferição mensal da base** (art. 274), a **base negativa** abatida em até **cinco anos** (art. 278), as **deduções por seção**, a **alíquota fixada em lei** e a **individualização** por segurado, participante, titular e dependente, para instituição financeira, seguradora, previdência, capitalização, consórcio, arranjo de pagamento, plano de saúde e planos funerário e de animais: **11 entidades novas e 2 campos novos**, com um **catálogo provisório de 92 componentes** e dois domínios (`base_regime_especifico`, 23 bases; `tipo_relacao_dere`, 11 papéis). O **200** (**B0b-2**) faz o **lado de quem compra**: o crédito de IBS e CBS do tomador de empréstimo, arrendamento, antecipação de recebíveis, desconto de duplicatas e plano de saúde dos empregados, em **três mecânicas** (cálculo próprio do tomador, valor pago pelo fornecedor e arrendamento pela parcela paga): **8 entidades novas** e **28 regras** de crédito no catálogo `Cad_Regra_Credito_Tomador`.

## 2.11 As plataformas digitais (documento 212)

O **B7** desenha **3 entidades novas**, 6 campos em uma existente, 2 valores de enumeração e 2 linhas de parâmetro, **deixando o prestador de pagamento de fora** (janeiro de 2028). A plataforma digital responde pelo tributo em **quatro situações do caput do art. 22** (fornecedor no exterior; falta de informação; fornecedor sem documento; operação sem documento) e por **duas opções** com anuência do fornecedor (emitir e pagar em nome dele, § 12; ser substituta tributária, § 13). **A responsabilidade é da operação, não do cadastro** (`Mov_Plataforma_Operacao`): a enumeração tem **oito valores**, e não os três do documento 70. `Cad_Participante_Plataforma_Fornecedor` serve aos dois lados (plataforma e fornecedor) pelo campo `Papel_Empresa`.

## 2.12 O Imposto Seletivo (documento 216)

Aprovado **inteiro** («Seguir com as recomendações», D-N575): **7 entidades**, 7 campos novos, 5 domínios abertos, a **carga provisória do Anexo B** (alíquotas da MP 1.399/2026), **17 regras** e **18 avisos**. O IS é **monofásico e sem crédito** (art. 410), tem **sete grupos** (art. 409, § 1º) e **o desenho não trava o IS em grupos**: quem manda é a linha de `Cad_NCM_Imposto_Seletivo`, porque «qualquer NCM no futuro pode ter IS». Os **veículos, aeronaves e embarcações** estão no documento 204, que vai para o **MD-02**, e **não** neste destino. A lei ordinária das alíquotas de 2028 em diante ainda não existe (art. 15: projeto até 31/05/2027).

## 2.13 A defesa do contribuinte e o B0b-1 (documento 140)

A **LC 225/2026** cria **três programas** (Confia, Sintonia e OEA, art. 18), **três selos** (art. 40) e define o **devedor contumaz** (arts. 11 a 17). O ERP **só registra**: quem foi admitido em qual programa e a condição de contumácia (`Cad_Empresa_Programa_Conformidade`, `Mov_Condicao_Devedor_Contumaz`). O **selo, o parâmetro e o bônus de adimplência da CSLL** ficam no **MO-09**. O documento também lê o **Decreto 13.133/2026** (alíquotas de CBS dos combustíveis).

## 2.14 Regras que valem para o motor inteiro

1. **O ERP só registra o que depende de ato do fisco** (D-N284): multa, contumácia e split payment **não são calculados**.
2. **O split payment e o prestador de pagamento ficam para janeiro de 2028** (D-N282 e D-N391).
3. **Tudo que tem validade é parâmetro com vigência** (D-N752): alíquotas, percentuais, prazos, multas e o redutor da base.
4. **Tipo novo é carga de domínio, não campo novo** (`Cad_Classe_Sistema`).
5. **A carga dos catálogos é provisória** até o contador validar (lista legal, componentes da DeRE, matriz de efeitos do ajuste, alíquotas do IS).
6. **O motor lê as regras do Motor de Regras**: o código de classificação e o percentual de redução vivem em `Cad_Cclasstrib`.

## 2.15 Atualização de 07/12/2026: o pacote oficial da DeRE v1.4.0 e a Resolução CGIBS nº 6/2026 (leitura minha dos arquivos novos)

*Fonte: os arquivos que você mandou em dezembro de 2026, **lidos em texto** (extraí o texto dos PDFs e li os nomes e as versões dos pacotes de esquemas). Tudo abaixo é **leitura minha** e vale menos que o texto oficial e que os dezenove documentos. **Não li o pacote inteiro**: li o manual do usuário e os leiautes nos trechos que decidem o desenho, as Tabelas 11, 12 e 33 por inventário e o histórico de versões, e **só o sumário e a contagem** da Resolução.*

**Os arquivos:**

| Arquivo | Versão e data |
|---|---|
| **01** Manual de Orientação do Usuário da DeRE (MOD) | **v1.4.0**, 259 páginas |
| **02** Leiautes da DeRE, **Eventos** | v1.4.0 |
| **03** Leiautes da DeRE, **Anexo I (Tabelas)** | v1.4.0, **02/12/2026**, 176 páginas |
| **04** Leiautes da DeRE, **Anexo II (Regras de validação)** | v1.4.0 |
| **06** **Arquivos XSD** v1.4.0, mais os pacotes de **produção (04/12/2026)** e de **produção restrita para empresas piloto (30/11/2026)** e a página de **versões dos esquemas** (04/12/2026) | v1.4.0 |
| **07** Manual do Desenvolvedor | **v1.0.2** |
| **08** Manual de Integração Técnica do **Receita Integra** (Serpro) | **v1.4**, 17/07/2026 |
| **Nota Orientativa 2026.001** (D-1011, D-1106, D-9101, D-9106 e a Tabela 24, plano referencial da PREVIC) | 18/08/2026, produção restrita, v1.1.0 |
| **Resolução CGIBS nº 6, de 30 de abril de 2026** (regulamenta o IBS) | **617 artigos** |

**1. O leiaute oficial: 31 eventos.** O manual define **31 eventos** em quatro famílias: **2 de tabela** (D-1001, informações do contribuinte, e D-1011, plano geral de contas comentado), **8 periódicos mensais** (D-1101 balancete, D-1106 aplicações financeiras, D-1121 relação de deduções, D-1122 ajuste de crédito, D-1198 reabertura, D-1199 fechamento, D-2101 débito em operações com títulos de dívida de oferta pública e D-2102 cotistas), **11 transacionais** (D-2201 serviços remunerados por preço, D-2202 tarifas, D-2211 operações financeiras, D-2221 antecipação de recebíveis, D-2231 arrendamento mercantil, D-2241 e D-2242 arranjos de pagamento, D-2251 seguros, previdência e capitalização, D-2252 seguro de elementos sem cobertura, D-3201 plano de assistência à saúde e D-4201 concursos de prognósticos) e **10 de retorno** (D-9001, 9101, 9106, 9109, 9112, 9113, 9121, 9198, 9199 e 9209). Os esquemas somam **33** (os 31 eventos, o lote e o retorno do lote); em **04/12/2026**, **15** estavam na **produção (beta)** e **26** na **produção restrita**; o **D-1121** (v0.0.3) e o **D-1122** (v0.0.1) **só existem na documentação**, ainda sem esquema nos ambientes.

**2. O que muda no desenho (leitura minha).**

- **Quem calcula.** Os documentos 96 e 198 desenharam o ERP **calculando** a base e a aferição mensal. O leiaute oficial faz o contrário: o declarante **envia** o balancete (D-1101), as **operações** (eventos transacionais, com o código da base `codBC`, as partes e os valores) e as **deduções** (D-1121); o **Ambiente Nacional devolve** o **totalizador mensal D-9199** com as bases, as alíquotas e os tributos (`vBCIBS`, `vBCNIBS`, `vDedBCN`, `vBCApurIBS`, `pIBSMun`, `vIBSMun`, `pIBSUF`, `vIBSUF`, `vIBSTot`, e os grupos da CBS e do IS), o **saldo da base negativa** (`vSaldoAnt`, `vUtilPer`, `vSaldoFinal`), os **coeficientes** (`pRateioDespCapt`, `pRevDedAtoCoop`, `pExport…`) e uma **memória de cálculo**. **O cálculo do 198 passa a ser pré-cálculo de conferência**, e **o valor oficial é o do retorno** (a conferir com você, Q-N8-3).
- **Sem redutor e sem estimativa.** O manual **não tem** o percentual redutor da base que a D-N273 manteve (`Cad_Redutor_Base_Dere`) **nem** o papel de estimativa (`Papel_Estimativa`): isso **confirma o lado do decreto** na Q198-3 (fórmula «por dentro», sem redutor). **Leitura minha:** essas duas peças ficam como **controle interno**, sem campo no evento.
- **Gross-down e duas regras.** A Tabela 12 (**52 blocos de código de base `codBC`**) diz, por código, se há **ISS na base** e se há **gross-down** (extração dos tributos embutidos), e compõe a base por **regra geral** e por **regra de transição do PIS e da Cofins** (`vBCBrutaGeral` e `vBCBrutaTransiPISCofins`). Os códigos de tributação trazem o **art. 408, § 1º e § 3º** da LC 214 para os valores ainda tributados por PIS e Cofins. **Não comparei a fórmula do 198 com a Tabela 12 linha a linha** (limite 11).
- **A Tabela 11 (`codTrib`) muda em quase toda versão.** A v1.0.1 já diz que **a carga deve ser substituída integralmente**. Na **v1.4.0** a tabela ganhou **coluna de vigência**, **144 números incluídos e 74 retirados** (entre grupos e códigos), e, nos códigos de 9 dígitos que a empresa informa no plano de contas (D-1011): **41 com conteúdo novo**, **75 da v1.3.0 renumerados, transferidos, desmembrados ou retirados** (**15 números reaproveitados para outro conteúdo**) e **12 mantidos com mudança de sentido**. O apêndice traz **quatro tabelas de correspondência** entre a v1.3.0 e a v1.4.0. **Para o ERP:** `Cad_Cod_Trib_Dere` (já com `Vigencia_Inicio` e `Vigencia_Fim`) recebe a carga **com vigência**, e o **mapeamento de cada conta** (`Cad_Conta_Contabil_Cod_Trib_Dere`) **precisa de revisão a cada versão**; um **número reaproveitado** só se distingue pela vigência. A minha contagem aproximada é de **cerca de 800 códigos de 9 dígitos** (parse do texto; não é número oficial).
- **Outras tabelas novas ou revistas:** a **Tabela 17** (documentos fiscais aceitos nos eventos D-1121 e D-1122, com tamanho da chave de acesso, posição do período na chave e o adquirente considerado), a **Tabela 15** (países), os planos referenciais (**24** PREVIC e **25** COFI, mais SPED, COSIF, SUSEP e ANS) e a **Tabela 33** (coeficiente de rateio do prêmio não individualizado), que **bate com os coeficientes do dicionário** (conferência minha, sem recontar linha a linha).

**3. Prazos e fechamento.** O **fechamento mensal (D-1199)** é o **último** evento e vai **até o dia 15 do mês seguinte**, **sem prorrogação** quando cai em dia não útil. Antes dele, os componentes **exigíveis do declarante** (D-1101, D-1106, D-1121, D-2101 e D-2102, conforme `EVENTOS_OBRIGATORIOS_PERIODO`) precisam estar **processados com sucesso**. O processamento do D-1199 **bloqueia o período** na DeRE, **dispara as regras de validação e a totalização** e **remete os saldos à Apuração Assistida** do IBS, da CBS e do IS. Os **eventos transacionais** vão em **janelas** (**P5D+5D**, **P7D+7D** e **PMES+6D**), em **dias corridos**, também sem prorrogação; **só confirmei** o **P7D+7D** para o D-2201 e o D-2202. **Para o ERP:** os prazos vão para `Cad_Obrigacao_Prazo_Entrega` como **parâmetro com vigência** (D-N752), e a **trava de fechamento** do ERP segue a do Fisco.

**4. Como o ERP fala com a DeRE (Receita Integra).** A recepção é **por API**, em **lotes** (endereço de produção restrita `…/prr-dere/v1/recepcao/lotes`), com autenticação **OAuth 2.0 «Client Credentials»** pelo **Receita Integra**: a empresa gera um **`client_id` e um `client_secret`** no portal (conta gov.br, e-CNPJ ou procuração), o **token dura 1 hora** e há **limite de 2 tokens por hora** (o manual manda **guardar o token em cache**). **Cada evento é um XML assinado com certificado ICP-Brasil** (e-CNPJ). **Para o ERP (leitura minha):** `Cad_Autoridade_Fiscal_Credencial` **já tem** `Client_Id`, `ID_Segredo_Client` e `Tipo_Autenticacao`, então **não precisa de entidade nova** para a credencial; falta o **cache do token** (parâmetro de execução, não de dados). **A assinatura em lote com certificado A3** é o mesmo ponto das ofertas da Lacuna e do Serpro no **MO-01** (ainda sem decisão).

**5. O que o dicionário tem de cada evento (revisão 73, por nome; «a conferir» = achei algo parecido, não comparei campo a campo).**

| Evento | Entidade mais próxima no dicionário | O que não achei |
|---|---|---|
| D-1001 contribuinte | `Cad_Participante_Regime_Especifico` (a conferir) | regime principal e secundário, natureza, UFs credenciadas |
| D-1011 plano de contas comentado | `Cad_Conta_Contabil_Cod_Trib_Dere` (conta e `codTrib`, com vigência) | `cCtaRef`, `indTribISS`, `cDbrMista`, frequência de encerramento |
| D-1101 balancete | `Mov_Dere_Linha_Mes` (valor por conta e tipo de informação) | saldo inicial, débitos e créditos do mês e seus ajustes **por conta** |
| D-1106 aplicações financeiras | `Mov_Dere_Ativo_Garantidor_Mes` | (a conferir com o esquema 1.0.1) |
| D-1121 deduções | `Mov_Dere_Deducao_Documento` | tipo do documento (Tabela 17) e valor total do documento |
| D-1122 ajuste de crédito | **nenhuma** | tipo e motivo do ajuste, fundo, período de apuração revisado, valores de IBS e CBS |
| D-1198 e D-1199 | `Mov_Regime_Especifico_Saldo_Dedutivel` e `_Utilizacao` (a conferir) | parâmetros de fechamento e o método de aproveitamento da base negativa |
| D-2101 e D-2102 | **nenhuma** | títulos de dívida de oferta pública; classes e cotistas |
| D-2201 a D-4201 | `Mov_Dere_Individualizacao` (partes, valor, dedução, CBS e IBS equivalentes) | chave de agrupamento, `codBC`, sub-período, operação por data e hora |
| D-9xxx (retornos) | `Mov_Dfe_Transmissao` (recibo, situação e retorno **gerais**) | o **totalizador D-9199** (base, alíquotas, tributos, saldo da base negativa, memória de cálculo) |

**6. Outras ligações (leituras minhas).**

1. **Q158-E1 (eventos da ZFM):** a **NT 2026.011** da NF-e (seção 2.9 do **MO-05**) traz os eventos **112124** (tributo de bem não internalizado em área incentivada), **211170** (IBS na entrada de bem em área incentivada), **412150** e **412154** (apresentação e conclusão do desembaraço) e o **112120** (importação em ALC ou ZFM não convertida em isenção). **Parece responder a pergunta**; **não li o texto de cada evento**.
2. **Q157-E2 (pagamento antecipado nos leiautes):** a **NT 2025.002 v1.60** cria o grupo **`gPagAntecipado` (VD01)** no item e a **NT 2026.011** cria o evento **112160**. **Ligação a conferir.**
3. **Q156-E1 (desconto condicional):** a **NT 2026.008** (valor líquido do produto) **pode ser a resposta**; **não li o texto com essa pergunta em mente**.
4. **Split payment:** a **NT 2026.006** diz que a implantação «está prevista **a partir de 2027**» e que os campos de 2026 são preparatórios; **o dicionário e o documento 14 dizem janeiro de 2028** (D-N282 e D-N391). **Pode ser só a diferença entre o leiaute e a obrigatoriedade; deixo como ponto a conferir** (Q-N8-6).
5. **Resolução CGIBS nº 6/2026:** é o **Regulamento do IBS**, **617 artigos**, em livros e títulos (o Livro I trata das normas comuns ao IBS e à CBS e tem seções sobre hipóteses de incidência, local da operação, base de cálculo, sujeição passiva, extinção dos débitos, **split payment** e **regimes de apuração**). **Os dezenove documentos se apoiam na LC 214, na LC 227 e no Decreto 12.955**; **só o 36 e o 86 citam a Resolução** (busca por texto): o 36 a dá como fundamento do regime específico da cooperativa, junto com os arts. 271 e 272 da LC 214 e 391 a 395 do decreto, e o 86 a **nomeia** sem conferir. **O texto dela não tinha chegado antes.** **Não conferi artigo por artigo.**

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades que **os 19 documentos citam por nome e que só existem para este motor**, mais duas que o plano atribui ao motor sem que o texto as cite (`Mov_Cbs_Solicitacao` e `Mov_Estoque_Abertura_Cbs`). **Fora da contagem**, por serem de **outros destinos** ou **compartilhadas**: `Mov_Credito_Fiscal`, `Mov_Apuracao_Tributo_Item` e o seu complemento, `Mov_Credito_Fiscal_Aplicacao` e `Mov_Parcelamento_Tributario` (compartilhadas por todos os tributos); `Mov_Duimp_*` (importação); `Mov_Nfse_*`; `Mov_Simples_Das` (MO-12); `Mov_Perdcomp`; `Mov_Reinf_Rendimento_Plano_Saude*` (MO-13); `Cad_Is_Veiculo_Ajuste` e `Mov_Is_Veiculo_Apuracao` (MD-02, veículos); `Cad_Regime_Tef_Parametro` e `Mov_Apuracao_Tef` (MD-08, TEF); `Mov_Selo_Conformidade`, `Cad_Parametro_Bonus_Adimplencia` e `Mov_Bonus_Adimplencia_Csll` (MO-09). **Limite:** a contagem parte dos **nomes citados nos documentos**; uma entidade do motor que nenhum dos 19 cite **não está aqui**.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Regras e parâmetros do motor (qualificação do contribuinte, base, fato gerador, classificação tributária, parâmetros legais) | 16 | 261 | 38 |
| B. Qualificação do participante e regimes (cooperativa, vinculação, porte, regime específico) | 10 | 120 | 29 |
| C. Espelho da apuração, ajustes, transição, estoque de abertura e ressarcimento | 20 | 313 | 98 |
| D. Adiantamento e aplicação de crédito | 4 | 51 | 17 |
| E. Regimes específicos (DeRE, financeiro, seguro, saúde, crédito do tomador, antecipação, arrendamento) | 20 | 302 | 72 |
| F. Regimes setoriais (imóveis, locação, temporada, agência de turismo, gorjeta, produtor rural, cooperativa) | 16 | 228 | 59 |
| G. Compras governamentais, Zona Franca de Manaus e Áreas de Livre Comércio, crédito presumido | 14 | 217 | 47 |
| H. Plataformas e marketplace | 2 | 40 | 10 |
| I. Imposto Seletivo | 9 | 162 | 39 |
| J. Defesa do contribuinte, multas e conformidade (LC 225) | 5 | 85 | 20 |
| **Total** | **116** | **1.779** | **429** |

**Entidades por grupo.** **A.** `Cad_Parametro_Legal_Ibs_Cbs`, `Cad_Cclasstrib`, `Cad_Indicador_Operacao`, `Cad_Regra_Fato_Gerador`, `Cad_Regra_Base_Calculo_Cbs`, `Cad_Regra_Valor_Mercado`, `Cad_Valor_Mercado_Locacao_Parametro`, `Cad_Regra_Conversao_Cambial_Base`, `Cad_Regra_Operacao_Equiparada_Cbs`, `Cad_Regra_Uso_Consumo_Pessoal`, `Cad_Regra_Uso_Consumo_Pessoal_Codigo`, `Cad_Criterio_Uso_Preponderante`, `Cad_Taxa_Depreciacao_Cbs`, `Cad_Acrescimo_Legal_Cbs`, `Cad_Acrescimo_Legal_Hipotese`, `Cad_Lista_Legal_Item`. **B.** `Cad_Participante_Qualificacao_Cbs`, `Cad_Qualificacao_Cbs_Inicio_Obrigacao`, `Cad_Participante_Regime_Ibs_Cbs`, `Cad_Participante_Regime_Especifico`, `Cad_Participante_Regime_Base`, `Cad_Participante_Vinculacao`, `Cad_Participante_Porte`, `Cad_Cooperativa_Associado`, `Cad_Participante_Modelo_Intermediacao`, `Cad_Participante_Plataforma_Fornecedor`. **C.** `Mov_Cbs_Apuracao_Espelho`, `Mov_Cbs_Apuracao_Espelho_Conta`, `Mov_Cbs_Ajuste_Operacao`, `Mov_Cbs_Ajuste_Operacao_Efeito`, `Cad_Cbs_Ajuste_Efeito_Regra`, `Mov_Cbs_Transicao_2026_Periodo`, `Cad_Calendario_Transicao`, `Mov_Estoque_Abertura_Cbs`, `Mov_Estoque_Abertura_Cbs_Item`, `Mov_Estoque_Abertura_Cbs_Estorno`, `Cad_Regra_Ressarcimento_Cbs`, `Mov_Cbs_Pedido_Ressarcimento`, `Mov_Cbs_Solicitacao`, `Mov_Apuracao_Tributo_Item_Base_Especial`, `Mov_Valor_Mercado_Apuracao`, `Mov_Valor_Mercado_Comparavel`, `Mov_Nota_Fiscal_Saida_Item_Equiparada`, `Mov_Uso_Consumo_Pessoal_Item`, `Mov_Uso_Consumo_Pessoal_Alienacao`, `Mov_Energia_Ccee_Liquidacao`. **D.** `Cad_Adiantamento_Regra_Tributacao`, `Mov_Credito_Ajuste_Documento`, `Mov_Credito_Aplicacao_Tributo`, `Mov_Credito_Destino_Item`. **E.** `Cad_Cod_Trib_Dere`, `Cad_Conta_Contabil_Cod_Trib_Dere`, `Cad_Redutor_Base_Dere`, `Cad_Componente_Base_Regime`, `Cad_Regime_Aliquota_Soma`, `Cad_Coeficiente_Rateio_Plano_Saude`, `Mov_Dere_Linha_Mes`, `Mov_Dere_Individualizacao`, `Mov_Dere_Individualizacao_Dependente`, `Mov_Dere_Deducao_Documento`, `Mov_Dere_Ativo_Garantidor_Mes`, `Mov_Regime_Especifico_Afericao`, `Mov_Regime_Especifico_Saldo_Dedutivel`, `Mov_Regime_Especifico_Saldo_Utilizacao`, `Cad_Regra_Credito_Tomador`, `Mov_Credito_Servico_Regime_Especifico`, `Mov_Antecipacao_Recebivel`, `Mov_Antecipacao_Recebivel_Item`, `Cad_Arrendamento_Mercantil`, `Mov_Arrendamento_Parcela`. **F.** `Cad_Imovel`, `Cad_Imovel_Redutor_Ajuste`, `Mov_Imovel_Valor_Referencia`, `Mov_Permuta_Imovel`, `Mov_Empreendimento_Deducao`, `Cad_Regime_Geral_Imobiliario`, `Cad_Locacao_Obrigacao_Emissao`, `Cad_Locacao_Temporada_Regra`, `Mov_Locacao_Temporada`, `Mov_Locacao_Faturamento`, `Mov_Locacao_Limite_Pf`, `Mov_Agencia_Turismo_Repasse`, `Mov_Gorjeta_Repasse_Periodo`, `Cad_Produtor_Rural_Parametro_Cbs`, `Mov_Cooperativa_Listagem_Envio`, `Mov_Cooperativa_Transferencia_Credito`. **G.** `Cad_Regra_Compra_Governamental`, `Mov_Nota_Fiscal_Saida_Compra_Governamental`, `Cad_Zfm_Alc_Regra`, `Mov_Zfm_Alc_Importacao_Suspensao`, `Mov_Zfm_Alc_Internamento`, `Mov_Zfm_Credito_Ibs_Periodo`, `Mov_Credito_Presumido_Zfm`, `Cad_Habilitacao_Suframa`, `Cad_Habilitacao_Suframa_Produto`, `Mov_Habilitacao_Suframa_Ocorrencia`, `Cad_Area_Incentivada`, `Cad_Area_Incentivada_Municipio`, `Cad_Credito_Presumido_Ibs_Cbs`, `Cad_Credito_Presumido_Categoria`. **H.** `Mov_Plataforma_Operacao`, `Mov_Plataforma_Operacao_Tributo`. **I.** `Cad_NCM_Imposto_Seletivo`, `Cad_Is_Hipotese_Base`, `Cad_Is_Produto_Ficha`, `Cad_Is_Valor_Referencia_Regra`, `Cad_Is_Pequeno_Produtor_Faixa`, `Mov_Is_Produto_Apuracao`, `Mov_Is_Pequeno_Produtor_Volume`, `Mov_Is_Gas_Natural_Declaracao`, `Mov_Prognostico_Receita_Periodo`. **J.** `Mov_Auto_Infracao`, `Mov_Condicao_Devedor_Contumaz`, `Cad_Empresa_Programa_Conformidade`, `Cad_Programa_Conformidade_Beneficio`, `Cad_Instituto_Beneficio_Ordem`.

**Entidades compartilhadas que entraram na contagem e que outros destinos também usam:** `Cad_Lista_Legal_Item` (a lista legal serve a vários motores), `Mov_Auto_Infracao` (o auto de infração é de todos os tributos), as quatro entidades da LC 225 (grupo J) e `Mov_Cbs_Solicitacao` (vem do documento 55, que o plano deu ao **MO-06**). **Campos que este motor acrescenta a entidades de outros módulos** não estão contados: os campos do fato gerador nos itens das notas (`Data_Fato_Gerador`, `Criterio_Data_Fato_Gerador`, `ID_Regra_Fato_Gerador`), `Competencia_Debito`, `Reducao_Transicao_Pontos` e `ID_Calendario_Reducao` em `Mov_Apuracao_Tributo_Item` e os demais campos novos em entidades existentes que os documentos 150 a 158 listam nas suas seções de alterações.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| Plataforma da CBS, regime regular do Simples, cooperativas (36) | 3 (as cooperativas, D-N39) | D-N35 a D-N41 |
| Conferência do decreto: qualificação, listas legais, redutor da DeRE, agência, auto de infração, brindes (86) | 17 (relatório 89); o restante em revisões posteriores | D-N272 a D-N277 e D-N279; D-N269, D-N278, D-N280, D-N281 e D-N283 a D-N290 esperaram o documento 90 |
| DeRE mensal por conta (96) | 24 (relatório 122) | D-N366 |
| Ordem de desenho dos blocos (115) | nenhuma entidade (0) | Q94-1 respondida |
| B2: qualificação do participante (116), Anexos I a XV e conferência da LC 227 (137 e 138) | 26 (relatório 145) | D-N415 |
| LC 225 e B0b-1 (140) | 29 | D-N458 |
| Adiantamento de clientes (153) | 28 e 29 | D-N439 |
| B0a e a base de cálculo (156) | 30 | D-N467 |
| B5 regimes setoriais (150) e B0a (157) | 31 | D-N477 |
| B3: compras governamentais, ZFM e ALC (158) | 34 | D-N499 |
| Artigos da LC 227, multas e IS (159 e 196) | 36 | D-N527 |
| B4: regimes específicos e DeRE completa (198) | 37 | D-N532 |
| B0b-2: crédito do tomador (200) | 38 | D-N538 |
| B7: plataformas (212) | 41 | D-N554 |
| Imposto Seletivo (216) | 43 | D-N576 |

## 3.3 O que não está no dicionário

- Os **ajustes do art. 26** no B2 (Q138-5) e o **Anexo XVI** da LC 214: ficaram de fora da revisão 26.
- O **documento fiscal consolidado** (art. 60, § 7º): sem leiaute; o esboço do documento 196 **não foi aplicado**.
- O **cálculo da multa** (opção B do documento 196, 3 entidades e 51 campos): não aplicado, por decisão (opção A+).
- O **split payment e o prestador de pagamento**: adiados para janeiro de 2028.
- A **escrituração periódica do IBS e da CBS** (G-10): aguarda o leiaute oficial.
- Os **eventos fiscais** de internamento, desembaraço e não internamento da ZFM (Q158-E1): **a NT 2026.011 da NF-e agora existe** (seção 2.15, item 6); os códigos **112124, 211170, 412150 e 412154** **não estão no catálogo** do dicionário (seção 2.9 do MO-05).
- O **fator de redução da importação** (art. 328, § 5º): **falta o ato conjunto** (Q198-12). **O manual oficial da DeRE chegou** (v1.4.0): **o dicionário não tem** o D-1122, o D-2101, o D-2102, o totalizador D-9199 e o balancete por conta (seção 2.15, item 5); **são lacunas por nome**, medidas **sem comparar campo a campo**.
- A **metodologia do valor de referência** do IS (Q196-10) e as **alíquotas do IS de 2028 em diante**.
- **Nenhuma entidade do motor foi gerada contra o ambiente da Plataforma da CBS** nem validada por teste de ponta a ponta.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Nenhuma pergunta dos 19 documentos está aberta com você.** As respostas estão registradas no documento 14 (as seções 3.2 e 2.3 apontam as decisões). Ficam estes itens:

| Nº | Pergunta ou pendência | Recomendação |
|---|---|---|
| **Q-E** (documento 38, seção 1.7) | Quais clientes são cooperativas e quantos associados cada uma tem? Já optaram pelo regime específico (o prazo de 31/10/2026 passou)? A listagem de associados sai do ERP? A D-N39 já está respondida: **há cliente cooperativa**; faltam quais e quantos | Responder com a lista; sem ela as entidades da cooperativa ficam sem carga e sem apoio à listagem de 2026 |
| **G-10** (documento 38, seção 1) | Escrituração periódica do IBS e da CBS: aguardar o leiaute oficial? | Aguardar, e reservar `Cad_Obrigacao_Acessoria` |
| **Q94-4 / D-N389** | O seu «Q94-2 - Entra no cadastro» era a resposta da **Q94-4** (`Tipo_Servico_Agencia` no cadastro da agência)? | Confirmar; se era outra coisa, o campo vai para o repasse e a D-N389 muda |
| **Q196-10** (38, seção 3.2) | Enviar o **ato do Poder Executivo** sobre a metodologia do valor de referência do IS (art. 414, § 2º) | Enviar quando sair; até lá o valor de referência é **informado** |
| **Q198-12** (38, seção 3.2) | **O manual oficial da DeRE chegou** (v1.4.0, seção 2.15). **Falta enviar o ato conjunto** do fator de redução da importação | Enviar o ato quando sair; o fator fica **informado** até lá. **Posso atualizar a linha no 38 quando você disser** |
| **Q156-E1** (38, seção 3.6) | A NF-e (NT 2025.002 e as seguintes) separa o desconto condicional do incondicional no item? | Provisório: se não separar, `Valor_Desconto_Condicional_Item` é controle do ERP e não vai no XML |
| **Q157-E1 a E4** (38, seção 3.7) | Competência da DPS como data do fato gerador na NFS-e nacional; grupo do pagamento antecipado nos leiautes; ligação entre `Mov_Credito` e `Mov_Credito_Fiscal` na extinção da antecipação; fonte da série da Selic | Sem campo novo até a conferência dos leiautes; a série da Selic fica vazia até haver fonte |
| **Q150-E1 a E6** (38, seção 3.8) | Rubrica de gorjeta na Folha; PDV que lance gorjeta e valor de plataforma como itens; sistema de reservas para a temporada; cClassTrib nas notas à cooperativa; saldo credor do espelho; crédito da agência de turismo | Perguntas à equipe de cada módulo; **não bloqueiam** o desenho |
| **Q158-E1 a E4** (38, seção 3.12) | Nota técnica dos eventos da ZFM; `Eh_Parcial` para Manaus, Rio Preto da Eva e Itacoatiara; inscrição Suframa no cadastro; **há cliente na ZFM ou nas ALC?** | A resposta à última define a **prioridade** do internamento e da importação com suspensão na implantação |
| **Q159-E1** (documento 159, seção 6; o 196 a mantém aberta; **registrada no 38, seção 1.65, em 07/12/2026**) | O `Mov_Processo_Suspensao` usa o indicativo de suspensão do eSocial (`codigo_suspensao_esocial`) e por isso não serve ao IBS e à CBS: ampliar essa entidade com um segundo indicativo ou manter a suspensão dentro das duas entidades novas? | Manter nas duas entidades novas, como o 159 propõe; **sugiro registrar a pergunta no 38**, que hoje não a lista |

**Novas da versão 2 (leitura de dezembro de 2026; nenhuma bloqueia o que já entrou):**

| Nº | Pergunta | Recomendação (o que o ERP faz enquanto isso) |
|---|---|---|
| **Q-N8-1** | **A Mlegate ou algum cliente é declarante da DeRE** (instituição financeira, seguradora, previdência, capitalização, consórcio, arranjo de pagamento, plano de saúde, concursos de prognósticos)? | Se **ninguém**, a parte da DeRE fica como **especificação** (sem prioridade de código). Se **alguém**, a ordem é D-1001, D-1011, D-1101 e D-1199 (fechamento), depois as operações |
| **Q-N8-2** | **Mandar o ato conjunto** do fator de redução da importação e o **ato do valor de referência do IS** (Q196-10) | Enviar quando sair; o **fator** e o **valor de referência** ficam **informados** |
| **Q-N8-3** | **Quem manda: o cálculo do ERP (documento 198) ou o totalizador D-9199?** O manual oficial **devolve** a base e os tributos e **não tem** redutor nem estimativa | **O D-9199 vale como oficial**; o cálculo do 198 vira **pré-cálculo de conferência** (diferença gera aviso, `Valor_Diferenca_Conferencia`); `Cad_Redutor_Base_Dere` e `Papel_Estimativa` ficam como **controle interno**. **Muda a leitura da D-N273**: peça a sua confirmação |
| **Q-N8-4** | **Tabela 11 (`codTrib`) como parâmetro com vigência e revisão do mapeamento de contas a cada versão** (a v1.4.0 renumerou 75 códigos e reaproveitou 15 números) | **Sim**: carga com vigência; as quatro tabelas de correspondência da v1.3.0 para a v1.4.0 servem de **sugestão de remapeamento**, sempre **aprovada pelo contador** (documento 188), nunca automática |
| **Q-N8-5** | **Credencial do Receita Integra** (`client_id` e `client_secret`) **em `Cad_Autoridade_Fiscal_Credencial`**, com o segredo no cofre e **cache do token por 1 hora** (limite de 2 tokens por hora) | **Sim**; sem entidade nova. **Assinatura dos eventos com e-CNPJ A1 ou A3**: segue a pergunta do **MO-01** (Lacuna e Serpro) |
| **Q-N8-6** | **Split payment: «a partir de 2027» (NT 2026.006) ou janeiro de 2028 (D-N282 e D-N391)?** | Manter a **D-N282** (leiaute preparatório, obrigatoriedade em 2028) **até** a Resolução CGIBS nº 6 e o contador dizerem outra data; **parâmetro com vigência** |
| **Q-N8-7** | **Conferir a Resolução CGIBS nº 6/2026 contra os documentos** (começando pelo 36 e pelo 86, que a citam, e depois 116, 137, 138, 153 e 156 a 158): artigo por artigo | **Sim, numa rodada separada**; a Resolução só **soma** ao decreto e à LC 214 e **não** muda o desenho sem a conferência |
| **Q-N8-8** | **Registrar no 38 a Q159-E1** (que o 196 mantém aberta e o 38 não lista) e **atualizar a linha da Q198-12** | **Feito em 07/12/2026** (38, seção 1.65; a linha da Q198-12 já estava atualizada) |

**Do contador, no documento 188:** Parte 4 (C100 a C211), Parte 7 (C226 a C232), Parte 8 (C233 a C238), Parte 9 (C239 a C245), Parte 17 (C287 a C295) e Parte 21 (C324 a C334).

*Nenhuma pergunta nova nasceu da reunião que originou a versão 1. **A versão 2 acrescentou as oito perguntas Q-N8-1 a Q-N8-8**, a partir dos arquivos de dezembro de 2026, **registradas no documento 38, seção 1.65, em 07/12/2026**. O **split payment e o prestador de pagamento** estão adiados para janeiro de 2028 (D-N282 e D-N391) e não são pergunta.*

# 5. Fontes oficiais lidas e limites

**Lidas nos documentos de origem** (por quem os escreveu): LC 214/2025 e LC 227/2026 (texto consolidado do Planalto, impresso em 10/11/2026), Decreto 12.955/2026 com as alterações dos Decretos 13.075/2026 e 13.133/2026, LC 225/2026, Medida Provisória 1.399/2026 (arts. 1º a 19 e Anexos I a VI), Resoluções CGSN nº 189 a 192, os 12 materiais da Plataforma da CBS (inclusive o Manual da Plataforma de maio de 2026), a Cartilha do IBS (CG-IBS), o Ato Técnico Conjunto RFB/CGIBS nº 8/2026, o MCASP (11ª edição) e a Tipi.

**Lidas só por mim na versão 2 (dezembro de 2026):** o **manual do usuário da DeRE v1.4.0**, os **leiautes** (eventos, tabelas e regras), o **manual do desenvolvedor v1.0.2**, o **manual do Receita Integra v1.4**, a **Nota Orientativa 2026.001**, a página de **versões dos esquemas** e o **sumário** da **Resolução CGIBS nº 6/2026**.

**Limites que valem para tudo acima:**

1. **As leituras de norma são minhas e não foram conferidas** com o contador nem no Diário Oficial, salvo onde o documento de origem diz o contrário.
2. **Este resumo vem do início de cada documento, das tabelas-resumo e das respostas registradas.** Eu **não reli os cerca de 1 MB de texto** das origens para esta página; vale sempre o texto das origens.
3. **A MP 1.399/2026 foi lida só por fontes secundárias na data do documento 196** (o texto oficial não abriu); o documento 216 já traz o texto dela.
4. **O leiaute da DeRE foi conhecido por fontes secundárias** no documento 198. **Na versão 2 o manual oficial chegou (v1.4.0)** e a seção 2.15 o compara com o dicionário; **o texto dos documentos 96 e 198 não foi alterado**, e as diferenças estão na seção 2.15.
5. **Prazos citados** (31/10/2026 e 02/11 a 30/11/2026, na seção 2.2) **vêm do documento 36 e não foram reconferidos**; já passaram em 07/12/2026.
6. **Os documentos deste destino foram escritos entre outubro e novembro de 2026.** Cada um traz no topo o que foi aplicado depois; **a seção 3.2 e a nota do topo valem sobre o texto antigo**. As contagens antigas (por exemplo «932 entidades e 10.130 campos») valem para a data do documento; as de hoje estão na seção 3.1.
7. **A lista de entidades da seção 3.1 é medida por citação** (limite descrito acima) e pode estar incompleta.
8. **Documentos da CBS que continuam em outros destinos:** o 55 (Plataforma da CBS no ERP), no **MO-06**; o 201, no **MO-15**; o 202, 204 a 207, 209, 215, 235, 238 e 239 (veículos, Imposto Seletivo de veículos, automotivo), no **MD-02**; o 146 a 149 (TEF, SAF e hotelaria), no **MD-08**; o 141 a 144 e 236 (Duimp e Gecex), no **MD-04**; o 210, no **MO-13**.

9. **A versão 2 (07/12/2026) não validou nada contra o ambiente da DeRE**: nenhum XML foi montado, assinado ou enviado, e as versões dos esquemas (15 em produção beta e 26 em produção restrita em 04/12/2026) **são as da página**, que **muda**.
10. **O pacote tem mais de 2 MB de texto e não o li inteiro.** Li o manual do usuário nos capítulos de prazos, fechamento e janelas; a lista de **tags de cada evento** (inventário); as **Tabelas 11, 12 e 33** por inventário e o **apêndice de versões**; o manual do desenvolvedor e o do Receita Integra. **Não li** o texto das **regras de validação** (Anexo II) nem o de cada evento campo a campo.
11. **Não comparei** a fórmula do documento 198 com a Tabela 12, nem os campos de cada evento com as entidades; o quadro do item 5 da seção 2.15 é **por nome** e **«não achei» não é «não existe»**. A contagem de **cerca de 800 códigos** da Tabela 11 vem de um parse do texto e é **aproximada**.
12. **Quem é declarante** (Q-N8-1) **decide a prioridade**: sem declarante, nada do item 5 vira código.
13. **A Resolução CGIBS nº 6/2026 foi lida só pelo sumário e pela contagem de artigos** (617). **Não sei** o que ela diz sobre cada ponto dos documentos; as ligações do item 6 são **hipóteses**.
14. **O prazo e a janela de cada evento transacional** (exceto o D-2201 e o D-2202 em P7D+7D) **não foram confirmados**; vale o quadro do manual (Tabela 9 do MOD).

# Origem: documento 36

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Plataforma da CBS, Regime Regular do Simples e Cooperativas — Documento 36

*Leitura dos 12 materiais oficiais que Alberto enviou em 05/10/2026 (Resolução CGSN nº 189, manuais do Simples e das cooperativas, Manual RTC, Manual da Plataforma CBS, Apuração Assistida, Glossário e Ambiente Beta) e o que eles pedem do dicionário. Revisão de 06/10/2026 (seção 12): APIs de apuração da CBS na versão 2 e Resoluções CGSN nº 190 e nº 191/2026. Proposta e perguntas: nada foi consolidado. O dicionário só muda depois do seu "consolidar".*

*Nota de 12/10/2026 (documento 48): chegou o texto oficial das Resoluções CGSN nº 190, 191 e 192. A Resolução nº 191 **revoga a nº 189** (seção 3 deste documento) e repete as regras do art. 59 da nº 140 com efeitos a partir de 01/11/2026 (não mais 01/09/2026); as seções 3 e 12.2 foram lidas contra o texto e confirmadas, com os pontos novos (fim do regime de caixa, Anexo XIII do MEI, receitas anteriores à opção até 20/12/2026 e 20/01/2027, declaração assistida) tratados no documento 48. O texto abaixo não foi reescrito.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

Os materiais trazem três coisas. A primeira é o **texto oficial da Resolução CGSN nº 189/2026**, que confirma a obrigatoriedade do Emissor Nacional para ME e EPP e traz regras que o desenho ainda não tinha (opção pendente e impedimento também emitem pelo nacional, vedação em operação só de ICMS). A segunda são **dois prazos que já estão correndo**: a opção das cooperativas pelo regime específico fecha em 31/10/2026, e o cancelamento da opção pelo regime regular de IBS/CBS no Simples vai de 02/11 a 30/11/2026, em caráter irretratável. A janela de opção do Simples e do regime regular para 2027 fechou em 30/09/2026. A terceira é a **Plataforma da CBS** (Receita Federal): a Apuração Assistida, a API de débitos, a Calculadora de Tributos e as formas de extinção do débito (Split Payment, RAD, PCONT). Em 2026 ela é simulada, sem pagamento real, mas o ERP precisa de um espelho dela para conferir a própria apuração.

A proposta é pequena: **4 entidades novas** (mais 2 opcionais, se houver cooperativa entre os clientes), campos novos em 4 entidades existentes e 7 decisões (D-N35 a D-N41). O dicionário já tinha `Cad_Participante_Regime_Ibs_Cbs` (regime híbrido do Simples), `Cad_Participante_Regime_Especifico`, `Mov_Credito_Fiscal`, `Mov_Perdcomp` e `Cad_Certificado_Digital`; eles cobrem boa parte do que os manuais descrevem.

## 2. Fontes lidas

| Arquivo | O que é | Uso |
|---|---|---|
| Resolução CGSN nº 189, de 23/04/2026 (DOU de 28/04/2026, p. 52) | Texto oficial; altera os arts. 59 e 79 da Resolução CGSN nº 140/2018 | Obrigatoriedade da NFS-e Nacional para ME e EPP (seção 3) |
| Manual da Opção pelo Regime Regular do IBS e da CBS no Simples Nacional (versão de 18/09/2026) | Passo a passo do portal | Eventos e prazos do regime híbrido (seção 4) |
| Roteiro da Opção pelo Regime Específico, Sociedades Cooperativas (v1.1, 15/09/2026) | Passo a passo, com leiaute do arquivo de associados | Seção 5 |
| Manual RTC (versão I, 13/01/2026), Manual da Plataforma da CBS (maio/2026), Comunicado do Ambiente Beta (v1, 26/12/2025), Apuração Assistida (Primeiros Passos 1 e 2, jul/2025), Glossário RTC (versão III, maio/2026) | Documentação do projeto piloto da CBS | Seção 6 |
| Documento XML de NF-e (14/11/2025, schema PL_010b) | Exemplo com IBS/CBS | Conferência de campos (seção 7) |
| Manual dos Contribuintes, API do Emissor Público Nacional (v1.2, out/2025) | Mesma versão que você já tinha enviado | Sem novidade |

Duas cópias idênticas (a página do DOU e o manual da API) foram removidas dos uploads. O XML de exemplo é fictício e os totais não batem com o item (item de R$ 22,90 e total de R$ 25,90): serve para conferir estrutura, não valores.

## 3. Resolução CGSN nº 189/2026

O texto oficial altera o art. 59 da Resolução CGSN nº 140 e entra em vigor em **01/09/2026**.

| Regra | O que diz | Efeito no desenho |
|---|---|---|
| Obrigatoriedade (§ 1º) | A ME ou EPP optante usa **obrigatoriamente** a NFS-e de padrão nacional, pelo emissor web ou por API | Confirma a rota do ERP por API para o cliente do Simples |
| Casos equiparados (§ 1º-A) | Também emite pelo nacional a ME ou EPP com opção pendente ou em discussão administrativa que possa gerar inclusão retroativa, e a que está sob efeito de impedimento (art. 12) | `Cad_Autoridade_Fiscal_Atendimento` ganha o motivo da rota: optante, opção pendente, discussão administrativa ou impedimento |
| Vedação (§ 1º-B) | É vedado à ME e à EPP emitir NFS-e em operação sujeita **apenas** ao ICMS | Regra de validação na emissão: bloquear NFS-e de optante do Simples quando o item for só de ICMS |
| Validade (§ 1º-C) | A NFS-e vale em todo o território nacional e basta para fundamentar e constituir o crédito tributário | Sem campo novo; reforça guardar o XML autorizado |
| Acesso dos entes (§§ 1º-D e 1º-E) | Municípios acessam pelo Painel Municipal e pelo ambiente compartilhado, com requisitos mínimos de segurança | Sem efeito no ERP |

A Resolução **não cita MEI** e **não traz a data de 01/11/2026**: ela fixa 01/09/2026, e a Prefeitura de São Paulo informa que a data do Simples no município foi adiada para 01/11/2026 pela Resolução CGSN nº 191, de 04/08/2026, que ainda não recebi. O documento 35 já usa 01/11/2026 por essa fonte.

## 4. Regime regular do IBS e da CBS no Simples (regime híbrido)

Por padrão, o optante do Simples apura IBS e CBS "por dentro" do DAS. Quem quer recolhê-los "por fora" opta pelo regime regular (híbrido). A opção abre em **setembro e março** de cada ano. Para 2027 a janela foi de 01/09 a 30/09/2026, e o regime começa em 01/01/2027. O cancelamento da opção do 1º semestre de 2027 vai de 02/11/2026 (previsão) a **30/11/2026**, e é irretratável. Quem ainda não é optante do Simples precisa optar primeiro (01/09 a 30/09/2026); mesmo com a opção pendente, pode pedir o regime regular até 30/09/2026.

O histórico do portal mostra, por solicitação: evento (opção, renúncia, inclusão administrativa, inclusão judicial), regime (regular de IBS e CBS, regular só de CBS, ou outros que surjam), data do evento, data de efeito, data do fato motivador (em processo administrativo ou judicial), origem (contribuinte ou de ofício), cancelada, fim do período e comprovante em PDF.

`Cad_Participante_Regime_Ibs_Cbs` já tem Semestre_Referencia, Regime, Data_Opcao, Data_Cancelamento, Bloqueado_Retorno_Ate e vigência. Faltam quatro campos, que proponho acrescentar: **Tipo_Evento** {opcao, renuncia, inclusao_administrativa, inclusao_judicial}, **Origem** {contribuinte, oficio}, **Data_Fato_Motivador** e **Comprovante** (referência do arquivo em PDF). O domínio de Regime passa a aceitar "regular só de CBS". Os prazos (30/09, 30/11 e março) são guardados para gerar alerta (decisão D-N40, respondida em 12/10/2026); como `Cad_Obrigacao_Acessoria` não tem campo de data, entram em `Cad_Regra_Vencimento` e `Cad_Obrigacao_Prazo_Entrega` (documento 46, seção 6), e o cálculo lê o registro da decisão com vigência, não o prazo.

## 5. Sociedades cooperativas (regime específico)

Fundamento: arts. 271 e 272 da LC 214/2025, arts. 391 a 395 do Decreto nº 12.955/2026 e da Resolução CGIBS nº 6/2026. No regime específico as alíquotas de IBS e CBS ficam reduzidas a zero nas operações que a lei prevê. A opção vale de **01/09 a 31/10** do ano anterior e produz efeito em 1º de janeiro seguinte; para 2027 o prazo final é **31/10/2026**. O deferimento exige a **listagem de associados** com a data de admissão. O arquivo é texto com separador ponto e vírgula: `REG001` (tipo de registro com 6 posições, `NUM_IDENTIFICADOR` com CPF ou CNPJ do associado em 14 posições, `DATA_ADMISSAO` em DDMMAAAA) e `REG099` (totalizador de 6 posições, igual à quantidade de `REG001`). A transmissão é assinada com certificado e gera recibo. A cooperativa pode cancelar a opção até o último dia do prazo.

`Cad_Participante_Regime_Especifico` (Tipo_Regime_Especifico, Papel, vigência) já guarda a opção. Faltam a lista de associados e o controle do envio. Proponho, **só se houver cooperativa entre os clientes** (decisão D-N39), duas entidades: `Cad_Cooperativa_Associado` (com vigência: cooperativa, documento do associado, data de admissão e de saída) e `Mov_Cooperativa_Listagem_Envio` (ano de efeito, quantidade de registros, hash do arquivo, recibo, data de transmissão e situação).

## 6. Plataforma da CBS

O piloto da Reforma Tributária (Receita Federal) opera em ambiente **Beta** (janeiro a dezembro de 2026), com os documentos fiscais reais alimentando a apuração, mas **sem pagamento real**: em 2026 o destaque de CBS (0,9%) e de IBS (0,1%) é declaratório e não soma ao total da nota. O ambiente definitivo vem em 2027. Os pontos que interessam ao ERP:

| Tema | O que os manuais dizem | Cobertura no dicionário e proposta |
|---|---|---|
| Apuração Assistida (AA) | Processa os documentos por data de emissão, a cada 10 minutos. Situação do período: em andamento, período de ajuste (em janeiro/2026, de 01 a 25/02) e concluída. Contas do resultado: débitos, redutores de débitos, créditos apropriados, redutores de créditos apropriados e pagamentos utilizados; o saldo atualizado, o pedido de ressarcimento e o saldo credor para o período seguinte | **Lacuna.** `Mov_Cbs_Apuracao_Espelho` (empresa, período, situação, última sincronização, intenção de ressarcimento) e `Mov_Cbs_Apuracao_Espelho_Conta` (aba, conta, valor), para conferir a apuração do ERP contra a da Receita |
| API de débitos | Três passos: token (`https://api.receitafederal.gov.br/token`, válido por 1 hora, com ClientId e ClientSecret), tíquete (`/rtc/apuracao-cbs/v1/{cnpj}`, com 8 dígitos do CNPJ e webhook; **2 por dia**, erro 429 ao exceder) e download (`/rtc/download/v1/{tiquete}`, **8 por dia**, um acesso por tíquete, arquivo disponível por 24 horas). Em maio/2026 só "Consultar débitos" está disponível; créditos, pagamentos e conclusão ainda não. Os campos do JSON **não constam** | **Lacuna.** `Cad_Autoridade_Fiscal_Credencial` (ClientId e referência do segredo no cofre, nunca o segredo) e `Mov_Cbs_Download` (tíquete, solicitação, download, chamadas consumidas, situação, hash e referência do arquivo bruto). O limite diário entra como campo de `Cad_Autoridade_Fiscal_Servico`. O desenho do JSON espera o leiaute |
| Calculadora de Tributos | Código aberto, **sem API pública hospedada**: o ERP integra pelo componente offline (Docker, JAR com Java 21 ou WSL), com API local em `localhost:8080/api`. Entrada: CST, cClassTrib, NCM ou NBS, local e data do fato gerador. Saída: alíquota, redução, base, CBS, IBS estadual e municipal, memória de cálculo e referência normativa | Campos novos `Memoria_Calculo` e `Referencia_Normativa` na linha de apuração por item (`Mov_Apuracao_Tributo_Item`). O componente é um serviço de `Cad_Autoridade_Fiscal_Servico` do tipo local (decisão D-N36) |
| Extinção do débito | **Split Payment** (separação na liquidação financeira), **RAD** (recolhimento pelo adquirente, vinculado a uma operação, mínimo de R$ 10,00, gera crédito ao adquirente) e **PCONT** (pagamento do contribuinte, aplicado em ordem cronológica). DARF simulado desde 19/05/2026, sem QR Code | Já tratado no documento 10 (RAD e split payment). Ligar o espelho às baixas existentes; sem entidade nova (decisão D-N37) |
| Crédito | Só é apropriado quando o débito do fornecedor é **extinto**; antes é "a apropriar". Estados: a apropriar, apropriado, utilizado, inapropriável. Tipos: básico, presumido, ressarcível e não ressarcível por base legal | `Mov_Credito_Fiscal.Status` ganha esses estados e a modalidade de extinção |
| Ressarcimento e transferência | Pedido na AA gera PER/DCOMP automático; "intenção de ressarcimento" reserva créditos. Excesso de pagamento gera **transferência automática** em até 3 dias úteis, por chave PIX | `Mov_Perdcomp` cobre o pedido. A transferência vira conta do espelho; a conciliação com o extrato bancário seria feita na Tesouraria (a confirmar) |
| Notas que corrigem a apuração | Nota **complementar** (finalidade 2, mesma partes, chave referenciada, só o acréscimo) e **nota de débito** (finalidade 6, tipos 02 anulação de crédito, 04 multa e juros, 06 pagamento antecipado e 07 perda em estoque). Pagamento antecipado é fato gerador. Evento de perecimento, perda, roubo ou furto estorna crédito | Já são lacunas do documento 34 (`tpNFDebito`, `tpNFCredito`, `gPagAntecipado`, eventos de perecimento). Estes manuais confirmam os quatro tipos de débito |
| Simples na AA | Aparece como regime regular, só informativo, sem crédito | Sem efeito |
| Acesso | Login gov.br prata ou ouro; representação por e-CNPJ, representante legal ou procurador digital; "Autorização de Acesso" vale após o aceite e pode ser cancelada | `Cad_Certificado_Digital` já existe; sem campo novo |

## 7. Conferência do XML de exemplo

Li as 128 tags do XML (schema PL_010b, NT 2025.002 v1.30). **Todas** estão na classificação do documento 34: 71 cobertas, 44 derivadas, 4 por entidade nova, 1 só no XML e 8 que já eram lacuna (`tpImp`, `finNFe`, `indIntermed`, `cEANTrib`, `uTrib`, `qTrib`, `vUnTrib` e `infCpl`). O exemplo usa emitente com CRT 2 (excesso de sublimite do Simples), `IBSCBS` com CST 000 e cClassTrib 000001, `IBSCBSTot` e `vNFTot`, e a observação do art. 20, § 1º, da LC 123. Não achei campo novo.

## 8. Decisões que preciso de você

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N35 | Integrar com a API de débitos da Apuração Assistida agora, só em leitura? | Sim, só leitura e espelho. Em 2026 não há pagamento real; o JSON de retorno ainda não tem leiaute publicado |
| D-N36 | Usar o componente oficial da Calculadora? | Como **conferência**: o cálculo principal continua próprio, e o resultado do componente (com a memória de cálculo) é guardado por item para comparar |
| D-N37 | Espelho da AA em entidades próprias (2) ou dentro de `Mov_Credito_Fiscal` e `Mov_Apuracao_Tributo_Item`? | Entidades próprias: as contas da Receita não são as do ERP e precisam ser comparadas |
| D-N38 | Histórico do regime regular do Simples: 4 campos novos em `Cad_Participante_Regime_Ibs_Cbs` ou entidade de evento separada? | 4 campos novos (a entidade já tem vigência) |
| D-N39 | Algum cliente da Mlegate é cooperativa? Se sim, aprova `Cad_Cooperativa_Associado` e `Mov_Cooperativa_Listagem_Envio` | **Respondida em 05/10/2026: sim.** As duas entidades entram na revisão 3. **Prazo: 31/10/2026** |
| D-N40 | Guardar os prazos de opção e cancelamento (30/09, 31/10, 30/11 e março) em `Cad_Obrigacao_Acessoria` para alertar? | **Respondida por Alberto (12/10/2026): sim, guardar, porque cada decisão influencia o cálculo do imposto e dos créditos.** "Sem entidade nova" não funciona: `Cad_Obrigacao_Acessoria` não tem campo de data. O desenho está no documento 46 (seção 6, D-N97): reaproveita `Cad_Regra_Vencimento` e `Cad_Obrigacao_Prazo_Entrega` e cria `Mov_Obrigacao_Prazo_Empresa` |
| D-N41 | DAS avulso e de auto de infração em `Mov_Simples_Das` (Origem, apuração opcional e motivo) ou adiar? | Incluir: são DAS reais que o Contas a Pagar precisa baixar |

## 9. DAS: tipos de emissão (página de serviços do gov.br)

A página "Emitir DAS para pagamento de tributos do Simples Nacional" (gov.br) lista quatro caminhos: o **PGDAS-D** (DAS da apuração mensal), as **Minhas Declarações do Simples Nacional**, o **DAS avulso** (para situações específicas) e o **DAS de Auto de Infração** (infrações lavradas pela Receita Federal). O serviço atende optante do Simples e também quem protocolou **impugnação de exclusão**. A página cobre IRPJ, IPI, CSLL, Cofins, PIS/Pasep, CPP, ICMS e ISS, e não traz formas de pagamento, Pix, segunda via nem juros.

`Mov_Simples_Das` (documento 33) nasce sempre de uma apuração (`ID_Apuracao_Simples`), então **não cobre o DAS avulso nem o de auto de infração**, que não têm apuração do PGDAS-D. Proponho dois campos em `Mov_Simples_Das`: **Origem** {pgdas_d, avulso, auto_infracao} e `ID_Apuracao_Simples` opcional (obrigatório só quando a origem for pgdas_d), mais **Motivo_Avulso** (texto). A situação de quem tem impugnação de exclusão já cabe em `Cad_Simples_Opcao` (Situacao) e na rota do Emissor Nacional (seção 3). Decisão D-N41, abaixo.

## 10. O que ainda falta

1. O texto das **Resoluções CGSN nº 190 e nº 191/2026**. *(06/10/2026: chegou só a notícia da Receita Federal de 11/08/2026, fonte secundária; ver seção 12.)*
2. ~~O leiaute do JSON da API de débitos e o cronograma das demais APIs~~ *(06/10/2026: resolvido pela documentação v2, seção 12; o Swagger oficial continua em falta)*.
3. Os eventos de apuração da AA e os CST além de 000 e 200 (o Beta só processa esses dois).
4. Os Anexos VI e VII da NT 007/2026, o schema da NFCom e o anexo de locação da NFS-e, do documento 34.
5. Divergências a conferir: o Manual RTC fixa o período de ajuste em 01 a 25/02/2026, com conclusão a partir de 26/02, e o Glossário diz 15 dias após o mês; o Comunicado do Beta (de 26/12/2025) cita um "Comunicado Conjunto RFB/CGIBS, de 02/12/2026", provável erro de ano.

## 11. Fontes e verificação

Li os textos extraídos dos PDFs e conferi no original os limites da API (2 tíquetes e 8 downloads por dia, erro 429), os endpoints e as datas do período de ajuste. As entidades propostas foram conferidas por script contra o modelo (539 entidades na época; hoje 543, sem colisão) e contra o documento 33: nenhum nome colide. A Resolução CGSN nº 189 foi lida no texto do DOU. Os resumos da Plataforma da CBS foram feitos por leitura integral dos manuais e conferidos nos pontos acima; o que o texto não diz aparece como "não consta".

## 12. Revisão de 06/10/2026: APIs de apuração da CBS (v2) e Resoluções CGSN nº 190 e nº 191/2026

Alberto enviou três materiais depois deste documento: a notícia do Ministério da Fazenda sobre a nova documentação das APIs de apuração da CBS, a página `docs.receitafederal.gov.br/apuracao-cbs` e a notícia da Receita Federal sobre as Resoluções CGSN nº 190 e nº 191/2026 (publicada em 11/08/2026). Li as duas páginas por WebFetch (resumo do conteúdo, não o Swagger) e o PDF da notícia. O dicionário não foi alterado.

### 12.1 APIs de apuração da CBS, versão 2 (revisa a D-N35)

A versão 2 substitui o desenho de "três passos e dois tíquetes por dia" da seção 6. O que mudou:

| Ponto | Seção 6 (maio/2026) | Documentação v2 (setembro/2026) |
|---|---|---|
| Serviços | Só "Consultar débitos" | **Quatro consultas**: débitos, créditos, pagamentos e recolhimentos. Cronograma: débitos e créditos em outubro/2026; pagamentos e recolhimentos como adquirente em novembro/2026; emissão do DARF de recolhimento do adquirente (RAD) e de pagamento do contribuinte (PCONT) no fim de novembro/2026 |
| Chamada | Token, tíquete e download | **Assíncrona com webhook**: POST com a URL de retorno (HTTPS, validada por HEAD) devolve o tíquete; o processamento leva até 240 minutos; o webhook entrega a URL assinada do arquivo, que fica disponível por 48 horas; há consulta de situação (pendente, em processamento, concluída, erro, com código de erro) |
| Limite | 2 tíquetes e 8 downloads por dia | **4 aberturas por dia** |
| Janela | Não descrita | **8 dias** no máximo por retorno; a primeira consulta devolve desde o dia 1 do mês corrente; o retorno é incremental (só o que mudou desde a última consulta) |
| Acesso | ClientId e ClientSecret | OAuth2 com credenciais do cliente (Client Id e Secret), token Bearer; CNPJ base de 8 dígitos no caminho. Produção em `api.receitafederal.gov.br/apuracao-cbs/v2/...` e ambiente restrito em `/apuracao-cbs-prr/v2/...` |
| JSON | Sem leiaute | **Débitos**: apuração por período com a origem (normal, devolução por PCONT, RAD ou crédito, cancelamentos, perecimento no transporte FOB e CIF e nota de crédito de multa e juros), o documento (55, 57, 62, 63, 64, 65, 66, 67, 91, 92, 93, 94 e 97), a chave e os valores da CBS (apurado, excedente, inexigível, suspenso, extinto e saldo devedor). **Créditos**: apropriação (inapropriável, suspenso, prescrito, a apropriar, apropriado) e utilização (inutilizável, utilizado, restabelecido, não utilizado, com saldo credor e pedido de ressarcimento). **Pagamentos e recolhimentos**: DARF, tipo (contribuinte, adquirente ou split payment) e composição por período, vencimento, chave do documento, principal, multa, juros e total |

**Efeito no desenho.** As duas entidades do espelho propostas na D-N37 (`Mov_Cbs_Apuracao_Espelho` e a linha de débito e crédito) continuam certas, mas agora têm leiaute: a origem do débito, o estado de apropriação do crédito e a composição do DARF viram colunas e domínios, não texto livre. O controle do tíquete (tíquete, situação, código de erro, URL assinada e vencimento da URL) cabe nos campos de controle da camada de integração (documento 31) e não precisa de entidade nova; confirmo isso ao desenhar a consolidação. O limite de 4 aberturas por dia entra como parâmetro com vigência do conector, e a janela de 8 dias como regra de agendamento.

### 12.2 Resoluções CGSN nº 190 e nº 191/2026 (notícia da Receita Federal)

A fonte é secundária: o texto das resoluções continua em falta. A Resolução nº 190 produz efeitos, em regra, a partir de **01/01/2027**; a nº 191 é a que a notícia soma a ela, sem descrever o conteúdo. O que a notícia diz e o que muda no desenho:

| Tema | O que diz | Efeito |
|---|---|---|
| IBS e CBS no Simples | Passam a integrar a lista de tributos do regime; o "Simples híbrido" tira a CBS e o IBS do DAS e os apura pelas regras próprias | Já coberto por `Cad_Participante_Regime_Ibs_Cbs` e pelos campos `regApIBSCBSSN` do documento 41 |
| Prazos de opção para 2027 | Ingresso no Simples: 1º a 30/09/2026, cancelável até 30/11. Regime regular de IBS e CBS no 1º semestre: 1º a 30/09, cancelável até 30/11 (a CGSN pode adiar o cancelamento conforme a publicação da alíquota de referência da CBS). 2º semestre: 1º a 31/03/2027, cancelável até 31/05. A opção continua nos períodos seguintes, salvo renúncia | **A janela de setembro de 2026 já fechou em 30/09.** Falta só o cancelamento (até 30/11/2026). Datas e continuidade como parâmetro com vigência (D-N40) |
| Reconhecimento da receita | O faturamento do Simples passa a seguir a **emissão do documento fiscal** da operação ou da prestação, inclusive entrega futura e documentos que alterem ou complementem valores | A receita bruta do ERP deriva dos documentos emitidos, inclusive das notas complementares e de ajuste; sem lançamento manual paralelo. É o que o documento 41 já faz com `vReceitaBrutaSN` (campo derivado) |
| Receita bruta | Abrange bens materiais e imateriais, direitos e serviços; o IBS e a CBS pagos pelo regime regular **não** entram na receita bruta do Simples. Conceitos de início de atividade, RBT12 e FS12 atualizados | Parâmetro de composição da receita bruta com vigência |
| Sublimite | R$ 3,6 milhões passam a valer também para o IBS (junto com ICMS e ISS); o limite extra de R$ 3,6 milhões para exportação continua; some a referência de R$ 1,8 milhão | Parâmetro com vigência (sem entidade nova); a hipótese do Q-12 do documento 41 (excesso do sublimite estadual) continua sem confirmação |
| Fiscalização | Omissão de receita de origem não identificável: autuação com a maior alíquota. Regras de crédito de ICMS, IBS e CBS do adquirente (LC 123) | Sem entidade nova |
| MEI | Documento fiscal em toda venda de mercadoria e prestação de serviço; NFS-e Nacional para serviço e **Nota Fiscal Fácil** preferencial para mercadoria e certas prestações de transporte | O ERP recebe notas de MEI (crédito presumido do documento 42); a NFF já tem tratamento no documento 34 |
| **DEFIS** | **Deixa de existir como declaração separada**: as informações socioeconômicas e fiscais passam a ser prestadas uma vez por ano, entre janeiro e março, no próprio PGDAS-D | **Responde a dúvida da D-N46.** A DEFIS "campo a campo" vira registro anual dentro da apuração do PGDAS-D, só com o período de janeiro a março; a notícia não diz a partir de que ano-calendário isso vale, então a data fica como parâmetro até o texto da resolução chegar |

### 12.3 Decisões novas

| Nº | Decisão | Recomendação |
|---|---|---|
| D-N81 | Integrar as quatro APIs de apuração da CBS v2 (débitos, créditos, pagamentos e recolhimentos) em leitura, no modelo assíncrono com webhook, OAuth2, limite de 4 aberturas por dia e janela de 8 dias, e desenhar o espelho (D-N37) com as origens, os estados de crédito e a composição do DARF da seção 12.1? A emissão do RAD e do PCONT pelo ERP fica para depois de a API liberar a emissão | **Sim.** Revisa a D-N35 (que previa só débitos e 2 tíquetes por dia). Só leitura e espelho; sem pagamento real em 2026 |
| D-N82 | Tratar as Resoluções CGSN nº 190 e nº 191 como parâmetros com vigência a partir de 01/01/2027 (opções e prazos, receita por emissão do documento, composição da receita bruta, sublimite com IBS) e a DEFIS como registro anual do PGDAS-D (janeiro a março), até o texto das resoluções chegar? | **Sim.** Nada fixo no código; conferir com o texto das resoluções e com o contador quando chegarem |

**Posso consolidar?** (as duas decisões, junto com as D-N35 a D-N41 ainda abertas)

# Origem: documento 86

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Detalhamento das Perguntas Q70-1 a Q70-13 — Documento 86

*As treze perguntas da conferência do Decreto 12.955/2026 (documento 70): para cada uma, o que o texto do decreto diz, o que o dicionário tem, as opções, a recomendação e o efeito. Os artigos 5, 121, 122, 196, 417, 418, 28 a 30 e 584 foram relidos no texto do decreto que você colou em 13/10/2026. Consolidado em 20/10/2026 na revisão 17 (documento 89): D-N272 a D-N277 e D-N279; D-N269 e D-N278, D-N280 e D-N281, D-N283 a D-N290 esperam a aprovação dos campos (documento 90); D-N267, D-N268 e D-N282 ficaram de fora; o texto abaixo é o da proposta. **Respostas de Alberto em 20/10/2026: Q70-2, Comércio Exterior com módulo completo (opção B, 12 entidades; o desenho fica em documento próprio); Q70-3, a qualificação dos participantes tem de ser guardada (a estrutura recomendada, a entidade única com vigência, segue como proposta até ele confirmar); Q70-4, opção A (estrutura genérica `Cad_Lista_Legal_Item` mais `Cad_Taxa_Depreciacao_Cbs`, o Motor sugere e o usuário confirma na linha); Q70-5, opção A, com a condição de que a situação do participante tenha ajuste e varie no tempo (seção 6.1); Q70-6, o redutor da DeRE é um percentual que reduz a base de cálculo e varia por tipo de informação e por período (seção 7.1); Q70-9, adiada (seção 10.1); Q70-10, opção A, repasse documento a documento (seção 11.1); Q70-11, só registrar, com situação ativo ou encerrado (seção 12.1); Q70-12, texto colado como resposta, lido como opção A (seção 13.1; Q86-10 respondida, a opção da doação segue o cadastro do participante; Q86-3 respondida, parte relacionada na entidade existente; Q86-13 respondida; Q86-14 respondida; Q70-12 sem pendência); Q70-7, a suspensão é uma alíquota zero com um marcador de suspensão em `Cad_Aliquota`, e não uma regra à parte (seção 8.1).***

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

O documento 70 achou **cerca de 160 artigos sem cobertura** e **242 com cobertura parcial**. Em vez de desenhar tudo, ele pediu treze decisões. Aqui cada uma tem recomendação. Há **três pontos novos** que mudam a leitura do documento 70:

1. **A fórmula "por dentro" da base é só de 2026.** O art. 584 começa com "para o ano de 2026" e se aplica ao serviço financeiro com dedução de base; o documento 70 a tratava como regra permanente. Muda a Q70-6: o que existe é um parâmetro **com vigência de um ano**, não uma troca da lógica do redutor.
2. **Respostas suas já dadas apontam clientes de perfil específico.** Cliente com comercialização no exterior (Q69-11), locadores (Q69-5), cliente equiparado à instituição financeira, entre eles administradora de consórcio e instituição de pagamento (Q69-6): três perfis do documento 70 já têm, ao menos, um candidato real. Isso responde em parte a Q70-1 e pesa nas Q70-2 e Q70-9.
3. **O split payment, no texto do decreto, é obrigação do prestador de serviço de pagamento** (art. 28), e o fornecedor só transmite as informações (art. 29, §§ 1º a 3º). O ERP, como sistema do fornecedor, precisa **mandar os dados e deixar o vínculo com o pagamento no documento fiscal**; o lado do prestador de pagamento só entra se houver cliente que seja um.

**Recomendação geral:** primeiro o que vale para qualquer cliente (Q70-3, 4, 5, 6, 7, 11, 12), depois o Comércio Exterior em versão mínima, com o completo só se houver cliente importador ou exportador de peso. Efeito estimado se tudo o que recomendo for aceito: **cerca de 14 entidades novas e 30 campos** (seção 15). Nada foi alterado.

## 2. Q70-1: quais perfis de cliente existem?

**Por que decide tudo.** A maior parte das lacunas do documento 70 vale só para certos perfis (combustíveis, saúde, SAF, cooperativa, ZFM). O princípio do projeto é não limitar o tipo de cliente, então tudo pode entrar; o que a pergunta decide é a **ordem**.

**O que já sei pelas suas respostas:**

| Perfil | Evidência | Pesa em |
|---|---|---|
| Cliente com exportação ou importação | Q69-11 (blocos X, Y e W da ECF dependem de operação com o exterior) | Q70-2 |
| Locadora de imóvel ou bem móvel | Q69-5 | Regime de bens imóveis, já bem coberto |
| Equiparado à instituição financeira (administradora de consórcio, instituição de pagamento, cooperativa de crédito são os candidatos do documento 81) | Q69-6 | Q70-9 e regimes de serviços financeiros |
| Optante do Simples e MEI | Q69-9, Q69-10 | Já coberto |

**Para você preencher** (uma linha por perfil, só "hoje", "previsto" ou "não"): distribuidora de energia, água, gás ou telecomunicações; prestador de serviço de pagamento; câmbio; marketplace; combustíveis; seguradora; plano de saúde; loteria ou aposta; SAF ou clube; cooperativa; agência de turismo; bar, restaurante e hotel; venda a órgão público; Zona Franca de Manaus ou Áreas de Livre Comércio; montadora; ensino superior; importador; exportador; comercial exportadora; Repetro; Reporto; participante do PNCT.

**Recomendação:** responder só os "hoje" e "previsto" que você conhece; o resto fica como gancho (estrutura genérica sem tela). **Quem responde:** você.

## 3. Q70-2: Comércio Exterior, módulo completo ou mínimo?

**O que o dicionário tem.** Dados da DI e da Duimp por item da nota de entrada, e nada do processo (valor aduaneiro, câmbio, pagamento, prazo de comprovação, regimes). O Histórico põe o Comércio Exterior em Compras e Vendas, e o documento 03 deixou as compras internacionais de fora.

**Opções.**

| Opção | O que entra | Tamanho |
|---|---|---|
| A. Só o dado da nota e o controle de suspensão (recomendada) | `Mov_Suspensao_Cbs` com eventos, `Cad_Regime_Suspensao_Parametro` (prazos e percentuais com vigência), `Cad_Acrescimo_Legal_Cbs` | 4 entidades |
| B. Importação e exportação completas | A opção A mais `Mov_Importacao` (com item e componente da base), `Cad_Regra_Comex_Cbs`, `Mov_Declaracao_Exportacao`, `Mov_Exportacao_Comprovacao`, `Cad_Ato_Concessorio` (drawback), `Mov_Importacao_Suspensao_Zfm_Alc` | 12 entidades |
| C. Adiar tudo | Nada; o dado da nota basta | 0 |

**Recomendação: A**, e abrir a B quando houver cliente importador ou exportador de peso (a Q70-1 diz). A Duimp: o ERP **só registra** o que o despachante devolve; gerar e transmitir exige integração com o Portal Único que ninguém pediu. **Quem responde:** você (opção) e a TI (Duimp).

## 4. Q70-3: qualificação do participante perante a CBS

**O problema.** O decreto trata de forma diferente o não contribuinte (condomínio, consórcio, sociedade em conta de participação, nanoempreendedor, fundo), o produtor rural, o transportador autônomo, a administração pública, entidades de saúde com certificação, e outros. O dicionário não guarda essa condição; guarda o regime (Simples, MEI) e a classe comercial do participante.

**Opções.**

| Opção | Como | Risco |
|---|---|---|
| A. Uma entidade `Cad_Participante_Qualificacao_Cbs`, com vigência e tipo em domínio aberto (recomendada) | O Motor de Regras lê; novo tipo é carga de domínio | Uma entidade nova |
| B. Ampliar `Cad_Participante_Classe` | Sem entidade nova | Mistura papel comercial com enquadramento tributário; o histórico some |
| C. Uma entidade por regime | Cada regime tem os campos que precisa | Muitas entidades pequenas, sem ponto único de consulta |

**Recomendação: A**, com mais `Participa_Pnct` em `Cad_Empresa_Perfil_Fiscal` e a natureza jurídica no cadastro da situação do CNPJ (compra governamental). **Efeito:** 1 entidade e 2 campos. **Quem responde:** você.

## 5. Q70-4: listas legais por NCM e NBS

**O problema.** Os anexos do decreto são listas por NCM com vigência (taxas de depreciação, 258 linhas; Repetro e GNL, 581 itens; Reporto; bens de capital do art. 196, 17 NCM; art. 197, 81 NCM). O dicionário tem NCM em qualquer nível e a carga de tabelas oficiais, mas não a tabela que liga item de lista ao tratamento.

**Opções.** (A) Estrutura genérica `Cad_Lista_Legal_Item`, com vigência, NCM em qualquer nível, grupo do item e restrição técnica (potência, capacidade, "exceto"), mais `Cad_Taxa_Depreciacao_Cbs` para a tabela de depreciação; o Motor **sugere** e o usuário confirma na linha, como na habilitação do REIDI (recomendada). (B) Uma tabela por anexo. (C) Só texto de apoio, sem tabela.

**Recomendação: A.** A carga provisória das cerca de mil linhas dos anexos do decreto sai do texto que você colou, **com marca de provisória** até a conferência com o Diário Oficial; os Anexos I a XV da LC 214 **não vieram**, e sem eles o enquadramento por NCM nasce vazio. **Efeito:** 2 entidades e a carga. **Quem responde:** você (estrutura e carga) e quem tiver os Anexos da LC 214 (envio).

## 6. Q70-5: revisar a D-N132, bloquear ou só alertar?

**O texto.** Art. 121: as situações cadastrais inapta, suspensa, nula e baixada **impedem a emissão** de documento fiscal. Art. 122: não é idôneo o documento emitido por sujeito com inscrição nessas situações (II) ou que indique como adquirente alguém com essa situação (III); o parágrafo único diz que ato conjunto da RFB e do CGIBS dirá quando a irregularidade do adquirente pode ser considerada sanada (I) e quando o erro é escusável (II). Hoje a D-N132 diz "sem bloqueio".

**Opções.**

| Opção | Efeito |
|---|---|
| A. Bloqueia a emissão e marca o documento recebido como não idôneo, sem crédito (recomendada) | Cumpre o texto; a regularização posterior do adquirente (art. 122, parágrafo único, I) reabre o crédito por evento, quando o ato conjunto sair |
| B. Só alerta e libera com justificativa | O ERP deixa emitir o que a lei impede |
| C. Bloqueia, com liberação por perfil e justificativa registrada | Intermediário; o bloqueio vira decisão do usuário |

**Recomendação: A para o emissor** (o art. 121 é categórico) **e, para o documento recebido, marcar a situação de idoneidade com motivo, sem apagar nada**, porque o ato conjunto ainda vai disciplinar o que é sanável. **Efeito:** `Situacao_Idoneidade` e motivo em `Mov_Documento_Fiscal` e um parâmetro de situação impeditiva em `Cad_Dfe_Parametro_Regra`: 3 campos; a D-N132 é revista. **Quem responde:** você (opção) e o contador (ato conjunto).

### 6.1 Resposta de Alberto: a situação do participante varia no tempo

Você escolheu a opção A (bloquear a emissão e marcar o documento recebido, sem apagar nada) e pediu que a situação do participante possa ser **ajustada** e **não seja estática**: ele pode ficar irregular por um período e voltar a ser regular a partir de uma data.

**O que o dicionário já tem.** `Cad_Participante_Situacao_Cnpj` é um cadastro mestre com versões, e cada versão tem a sua janela (`Vigencia_Inicio` e `Vigencia_Fim`), a situação cadastral, a data e o motivo. Então a situação **já é um histórico**, e "irregular de 01/03 a 14/06 e regular desde 15/06" são duas versões. O que falta para a sua condição:

| Ponto | Hoje | Proposta (D-N272) |
|---|---|---|
| Ajuste manual | A versão nasce da consulta à Receita (`ID_Consulta`); não há campo que diga se foi o sistema ou uma pessoa, nem quem | `Origem` (enumeração {consulta_receita, ajuste_manual}) e `ID_Usuario_Ajuste` (referência a `Cad_Usuario`, opcional, obrigatório no ajuste manual), mais `Motivo_Vigencia` obrigatório no ajuste manual |
| Data do fato, não a de hoje | A entidade diz "desde quando vale"; nenhuma regra diz qual versão o emissor ou o documento recebido lê | Regra de texto: o emissor lê a situação **na data da emissão**; o documento recebido, **na data de emissão do documento** (a situação do dia de hoje só vale para documentos de hoje) |
| Período passado corrigido | Não dito | O ajuste pode ter `Vigencia_Inicio` no passado (a convenção da Fase 0 já permite versão retroativa); ao gravar, o ERP **reavalia** os documentos do período afetado |
| Documento recebido | Sem marca | `Situacao_Idoneidade` (enumeração {idoneo, nao_idoneo, a_reavaliar}) e `Motivo_Situacao_Idoneidade` em `Mov_Documento_Fiscal`; **recalculados** quando a situação do participante muda, com a trilha de auditoria do valor anterior; nada é apagado |
| Parâmetro | Não existe | Em `Cad_Dfe_Parametro_Regra`, o campo da situação cadastral que impede (domínio `situacao_cadastral_cnpj`, lista aberta: hoje inapta, suspensa, nula e baixada) |

**Regra de reabertura (revista com as suas respostas Q86-4 e Q86-5, D-N274 e D-N275).** Quando uma versão de situação regular passa a valer retroativamente e cobre a data de emissão de documentos que estavam `nao_idoneo`, o documento vai para `a_reavaliar` e o crédito **não reabre sozinho**. Como o ato conjunto do art. 122, parágrafo único, **não necessariamente define** a regularização e o erro escusável, e pode haver ato jurídico que torne a situação regular (você), **o usuário pode corrigir**: reavalia o documento e marca `idoneo` (ou mantém `nao_idoneo`) informando o motivo e o fundamento (por exemplo, a decisão ou o ato que regularizou), e a mudança fica na trilha de auditoria com usuário, data e valor anterior. O ERP não espera o ato conjunto para permitir a correção; quando o ato sair, vira parâmetro de validação (aviso, não bloqueio). A permissão para corrigir é a ação `aprovar` (a mesma da Q84-2), **confirmada por Alberto em 20/10/2026 (D-N276)**. A **situação da própria empresa emitente** fica na mesma entidade (`Cad_Participante_Situacao_Cnpj`): a empresa é um participante, e a regra lê a situação do participante qualquer que seja o seu papel, emitente ou destinatário, sempre na data do fato.

**Efeito (revisão da recomendação).** Eram 3 campos; passam a ser **5**: `Situacao_Idoneidade` e `Motivo_Situacao_Idoneidade` em `Mov_Documento_Fiscal`, o parâmetro em `Cad_Dfe_Parametro_Regra`, e `Origem` e `ID_Usuario_Ajuste` em `Cad_Participante_Situacao_Cnpj`. Domínio: um valor de enumeração novo para a situação de idoneidade, sem entidade nova. **Q86-4 e Q86-5 foram respondidas por Alberto em 20/10/2026** (acima); resta ao contador confirmar se algum ato já define a "regularização" e o "erro escusável", e à TI, que a empresa tem um participante associado em `Cad_Participante`.

## 7. Q70-6: o redutor da DeRE e a fórmula "por dentro"

**O texto.** Art. 584: para **2026**, PIS e Cofins não integram a base calculada conforme o art. 274, § 1º, II, e a base da CBS no período mensal é [(faturamento bruto menos deduções previstas) menos ISS, PIS e Cofins] dividido por (1 mais alíquota do IBS mais alíquota da CBS). As parcelas de PIS e Cofins da fórmula são as dos **serviços financeiros** com dedução de base.

**Achado.** O documento 70 tratava a fórmula como regra geral; ela é de 2026 e de um grupo de regimes. O dicionário hoje tem `Cad_Redutor_Base_Dere.Percentual_Redutor` (receita menos dedução vezes o percentual), com vigência.

**Opções.** (A) Manter o redutor só para importação e para a Estimativa da DeRE, e calcular a base legal de cada regime com dedução na aferição mensal, com a fórmula de 2026 como parâmetro de vigência anual (recomendada). (B) Trocar o redutor pela fórmula. (C) Deixar como está.

**Recomendação: A.** Como a fórmula só vale em 2026, em 2027 o parâmetro volta à base sem exclusão de PIS e Cofins, e a vigência cuida disso. **Efeito:** `Mov_Regime_Especifico_Afericao` (1 entidade) e 2 campos em `Cad_Redutor_Base_Dere`. **A fórmula vale para quais clientes:** os do serviço financeiro com dedução; sem cliente nesse perfil (Q70-1), fica como parâmetro. **Quem responde:** você e o contador.

### 7.1 Resposta de Alberto: o redutor varia por tipo de informação e por período

Você explicou que o redutor da DeRE é **um percentual que reduz a base de cálculo do imposto e pode variar por tipo de informação e por período**. Isso fecha uma parte da pergunta e muda outra:

- **O redutor fica.** Trocá-lo pela fórmula "por dentro" (opção B) não combina com o que você descreve: a base continua sendo (receita menos dedução) vezes o percentual. A opção B sai.
- **Por período já está resolvido.** `Cad_Redutor_Base_Dere` tem vigência: a linha anterior encerra e nunca é sobrescrita.
- **Por tipo de informação é novo.** Na revisão 8 você confirmou que o redutor era **por regime inteiro**, sem variar por operação ou produto dentro do regime (`Tipo_Regime_Especifico`). A sua resposta de hoje revisa isso: o mesmo regime pode ter percentuais diferentes conforme o tipo de informação. Hoje a identidade da linha é o regime mais a vigência, e não há onde dizer o tipo de informação.

**Proposta (D-N273).** Campo novo em `Cad_Redutor_Base_Dere`: `ID_Cod_Trib` (referência a `Cad_Cod_Trib_Dere`, **opcional**), o código que classifica o tipo de informação na DeRE (Tabela 11 do Anexo I, hierárquica, de 6 a 12 dígitos). Vazio, o redutor vale para o regime inteiro, como hoje; preenchido, vale para aquele código e seus filhos. A busca é **do mais específico para o geral**: primeiro a linha do regime com o código mais longo que contém o da informação, depois a do regime sem código; só vale a linha com vigência na data da competência. A identidade da linha passa a ser regime mais código mais vigência.

**O que preciso confirmar com você (Q86-6).** "Tipo de informação" é o `codTrib` da DeRE (a Tabela 11, por conta contábil), ou é outra classificação (por exemplo receita, dedução e exclusão, ou o tipo de operação do regime)? Li como o `codTrib`, porque é o que a DeRE já usa para classificar cada conta; se for outra coisa, o campo muda de referência, não de lugar.

**Efeito (revisão da recomendação).** A fórmula de 2026 do art. 584 segue como parâmetro anual, só para o serviço financeiro com dedução (Q86-2); o redutor ganha o campo do código. Eram 1 entidade e 2 campos; passam a ser **1 entidade e 3 campos**.

## 8. Q70-7: suspensão da CBS sem habilitação (art. 196)

**O texto.** Art. 196: as importações e aquisições no mercado interno, por contribuinte do regime regular, de bens de capital da Tabela I do Anexo IV são feitas com **suspensão do pagamento da CBS**, sem aplicar o art. 195 (que trata da habilitação); a suspensão vira alíquota zero com a incorporação ao ativo imobilizado; se o bem não for incorporado, recolhe-se a CBS com multa e juros do art. 27, § 2º; vale também para o Simples inscrito no regime regular (§ 3º). **Contradiz a regra da revisão 43** de que a suspensão só nasce com habilitação.

**Opções.** (A) `Mov_Suspensao_Cbs` em entidade própria, com eventos (incorporação, baixa, transferência, reexportação, destruição, conversão), decidida pelo Motor com a NCM do Anexo IV mais a destinação "imobilizado"; a suspensão passa a existir sem habilitação (recomendada). (B) Continuar exigindo habilitação, e tratar o art. 196 como exceção em código. (C) Não tratar.

**Recomendação: A.** É a mesma entidade da Q70-2 (opção A), então não soma custo. **Efeito:** a revisão 43 é corrigida em texto; `Mov_Suspensao_Cbs` e o evento já contados na Q70-2. **Quem responde:** você.

### 8.1 Resposta de Alberto (Q70-7, 20/10/2026) e como fica

**Sua resposta.** É mais simples usar a tabela de alíquotas por período: no período da suspensão a alíquota fica **zero** e um **marcador** diz que é suspensão; sendo só alíquota zero, o marcador fica desligado. Como é um marcador genérico, vale no futuro para outros impostos.

**Proposta (D-N277).** Campo novo em `Cad_Aliquota`: `Eh_Suspensao` (booleano, padrão falso, seguindo o nome `Eh_Aliquota_Referencia`). Regras:

- `Eh_Suspensao` ligado exige `Percentual` zero; o ERP rejeita a gravação de suspensão com percentual diferente de zero. Desligado, o zero continua sendo alíquota zero comum (isenção, alíquota zero legal), sem controle de suspensão.
- Entra na regra de unicidade da alíquota: pode haver, no mesmo tributo, ente, local e vigência, uma linha de alíquota zero comum e uma de suspensão, sem uma bloquear a outra.
- Vale para qualquer imposto (IPI suspenso, por exemplo), porque o marcador está na tabela genérica e não na CBS.
- A vigência é a da data da operação, como nas demais alíquotas: se a lei mudar o período da suspensão, é uma versão nova da linha.

**O que o marcador não resolve sozinho (preciso da sua confirmação).** A tabela de alíquotas não tem NCM nem destinação, e o art. 196 vale só para os bens do Anexo IV, Tabela I, adquiridos para o ativo imobilizado. Por isso proponho que a **linha do item da lista legal (`Cad_Lista_Legal_Item`, D-N269) aponte para a alíquota de suspensão**: o Motor acha o item pela NCM e pela destinação "imobilizado", lê a alíquota ligada a ele, vê `Eh_Suspensao` ligado e **abre o registro de acompanhamento** em `Mov_Suspensao_Cbs`. O marcador diz *que* é suspensão; o registro guarda *o que acontece depois*: a incorporação ao ativo (a suspensão passa a alíquota zero), a baixa, a transferência, a reexportação, a destruição, ou a cobrança da CBS com multa e juros do art. 27, § 2º, quando o bem não é incorporado. Sem esse registro, o ERP não saberia quanto está suspenso nem o que fazer quando o bem não é incorporado; por isso ele continua, como já estava na opção B da Q70-2.

**Efeito.** `Mov_Suspensao_Cbs` e os eventos continuam nas 12 entidades da Q70-2; soma-se **1 campo** em `Cad_Aliquota` (`Eh_Suspensao`) e a ligação do item da lista à alíquota (a confirmar se `Cad_Lista_Legal_Item` já traz a referência ao tratamento; se não, **+1 campo**). A revisão 43, que dizia que a suspensão só nasce com habilitação, é corrigida em texto. A suspensão com habilitação (REIDI, Reporto e semelhantes) usa o mesmo marcador, mudando só o gatilho: a habilitação em vez da lista.

**Q86-7, respondida por Alberto (D-N278).** Ele concordou com a ligação e deu o motivo: pode haver um **grupo de NCM com alíquotas diferenciadas**. Isso amplia a proposta: a referência do item da lista à alíquota (`ID_Aliquota`, opcional, em `Cad_Lista_Legal_Item`) serve para **qualquer alíquota própria de um grupo de NCM** (suspensão, alíquota zero, alíquota reduzida), e não só para a suspensão do art. 196. Regra de busca: o Motor acha o item pela NCM mais específica que cobre o produto, na data da operação e com a destinação exigida pelo item; se o item tem alíquota ligada, usa **essa** alíquota (a versão vigente na data do fato, porque a ligação é à identidade, como nas demais referências); se não tem, vale a busca geral da alíquota (regra da D-N199). O campo `ID_Aliquota` pertence à entidade nova `Cad_Lista_Legal_Item`, então **não muda a contagem de campos em entidades existentes** (continua 1, o `Eh_Suspensao`).

**Q86-8, respondida por Alberto (D-N279): a suspensão é sempre alíquota zero.** Redução de base de cálculo é outra coisa, tratada pelo redutor (Q70-6, D-N273, com a sua tarifa/percentual), e não pelo marcador de suspensão. Portanto `Eh_Suspensao` ligado exige `Percentual` zero, sem exceção, e não existe suspensão parcial: o que reduz parte da base ou da carga é redutor ou alíquota reduzida (sem marcador).

## 9. Q70-8: nota de aquisição com crédito presumido

**O ponto.** Nas compras de produtor rural, resíduos, bens usados e transportador autônomo o crédito presumido nasce de uma nota que **o adquirente emite** (as decisões D-N71 e D-N23 já dizem que o ERP emite). A pergunta é se isso vale também para as quatro situações do decreto.

**Opções.** (A) Seguir a D-N71 e a D-N23: o ERP emite a nota de aquisição nas quatro situações, com o coeficiente do crédito por ano e categoria (arts. 247 e 253) como parâmetro (recomendada). (B) Só o produtor rural, e as outras três entram por lançamento manual. (C) Esperar o ato regulamentar de cada situação.

**Recomendação: A**, com a ressalva de que o ressarcimento é permitido ao produtor rural e vedado ao transportador e aos resíduos (campo `Permite_Ressarcimento`). **Efeito:** 2 campos (coeficiente por categoria e `Permite_Ressarcimento`); a emissão usa o fluxo existente. **Quem responde:** você e o contador.

### 9.1 Resposta de Alberto (Q70-8, 20/10/2026)

**Sua resposta.** Sim, vale para **qualquer nota emitida de entrada**, isto é, a nota que o adquirente emite sobre a compra, e não só para as quatro situações do decreto.

**Como leio (D-N280).** É a opção A, com a regra ampliada: o ERP emite a nota de entrada sempre que o fato exigir que o adquirente a emita, e o fluxo de emissão é **o mesmo para todos os casos**, sem fluxo por situação. A diferença entre os casos fica só nos parâmetros: se a nota de entrada gera crédito presumido (produtor rural, resíduos, bens usados e transportador autônomo) e com qual coeficiente por ano e categoria (arts. 247 e 253). Nota de entrada que não gera crédito presumido emite do mesmo jeito e só não abre o crédito. O efeito continua sendo **2 campos** (o coeficiente por categoria e `Permite_Ressarcimento`); a emissão usa o fluxo existente da D-N71 e da D-N23.

**A ressalva (Q86-9, confirmada).** A ressalva da recomendação, de que o ressarcimento é permitido ao produtor rural e vedado ao transportador e aos resíduos (`Permite_Ressarcimento`), você não comentou; ficou como proposta e **foi confirmada por Alberto em 20/10/2026 (Q86-9, D-N281)**: ressarcimento permitido ao produtor rural e vedado ao transportador e aos resíduos.

## 10. Q70-9: split payment

**O texto.** Art. 28: quem segrega e recolhe a CBS na liquidação financeira é o **prestador de serviço de pagamento** ou a instituição operadora do sistema. Art. 29: no procedimento padrão, o fornecedor ou o adquirente (quem inicia a transação) **transmite** ao prestador informações que vinculem a operação ao pagamento e identifiquem a CBS; o recebedor pode não transmitir, e então o fornecedor inclui no documento fiscal as informações de vinculação (§ 3º). Art. 30: o procedimento simplificado é opcional e usa percentual fixado por ato conjunto; originar a transação **sem** identificar a CBS implica adotá-lo (§ 3º), e nele o comprador não gera crédito (art. 30, § 7º, II, segundo o documento 70).

**O ERP como fornecedor.** Precisa registrar o canal e o procedimento de cada pagamento e guardar o vínculo no documento fiscal. Hoje `Canal_Split` não tem cartão, voucher nem subtipos de Pix.

**Opções.** (A) Ampliar `Canal_Split` e acrescentar `Procedimento_Split` (padrão ou simplificado); o lado do prestador de pagamento só se houver cliente que seja um (recomendada). (B) Já abrir o módulo do prestador de pagamento (arts. 579 a 581). (C) Ficar com Pix, boleto e TED.

**Recomendação: A.** Atenção à Q70-1: a instituição de pagamento (tipo Y) é candidata a cliente equiparado (documento 81); se for, a B passa a ser pedida. **Efeito:** 2 campos e valores novos de enumeração. **Quem responde:** você.

### 10.1 Resposta de Alberto (Q70-9, 20/10/2026): adiada

**Sua resposta.** Deixar o split payment **para depois**: há várias indefinições no momento e, segundo você, a entrada em vigor foi adiada para 2028; o desenho espera até saber como funcionará de fato.

**Como fica (D-N282).** Nenhuma das opções A, B ou C é escolhida; a pergunta fica **adiada, não decidida**. Nada do split entra na revisão 17: nem `Procedimento_Split`, nem os valores novos de `Canal_Split`, nem o módulo do prestador de pagamento. O dicionário segue com o que já tem (Pix, boleto e TED, na revisão em vigor). A contagem do efeito perde os **2 campos** desta pergunta. **Gatilho para reabrir:** a regulamentação definitiva do split (ato conjunto do art. 30 e as regras do prestador de pagamento) ou um cliente que seja prestador de pagamento (Q70-1, tipo Y). Registro a data de 2028 como informação sua, ainda sem conferência no texto legal.

## 11. Q70-10: agência de turismo

**O texto.** Art. 418: a base é o valor da operação menos os valores **repassados aos fornecedores intermediados**, com base no documento da operação; para deduzir, o valor deduzido deve coincidir com o declarado no documento fiscal do fornecedor (§ 2º, I), o documento do fornecedor deve referenciar o da agência (II), e o valor em moeda estrangeira converte-se pela taxa de fechamento do Banco Central do dia anterior à emissão (III). Hoje o dicionário usa a Estimativa da DeRE por conta contábil.

**Opções.** (A) Repasse **documento a documento** em `Mov_Agencia_Turismo_Repasse`, com a conferência de coincidência e a referência cruzada; a Estimativa só onde a DeRE exigir (recomendada). (B) Continuar só pela Estimativa. (C) Os dois sempre.

**Recomendação: A**, que é o que o texto manda. Só entra se a Q70-1 trouxer agência de turismo. **Efeito:** 1 entidade (cerca de 8 campos). **Quem responde:** você.

### 11.1 Resposta de Alberto (Q70-10, 20/10/2026)

**Sua resposta.** Opção A: repasse documento a documento em `Mov_Agencia_Turismo_Repasse`, com a conferência de coincidência e a referência cruzada; a Estimativa da DeRE só onde a DeRE exigir.

**Como leio (D-N283).** A recomendação trazia a condição "só entra se houver cliente agência de turismo". Você não falou dessa condição, e a regra do projeto é que o ERP não limite o tipo de cliente; por isso **leio a opção A como escolhida sem a condição**: a entidade entra na revisão 17, e a Q70-1 só diz quando ela será usada. Se preferir que ela espere por um cliente real, diga e eu a marco como condicionada. Conteúdo proposto (art. 418): o repasse liga o documento da operação da agência ao documento do fornecedor intermediado; a conferência exige que o valor deduzido **coincida** com o declarado no documento do fornecedor (§ 2º, I), que o documento do fornecedor **referencie** o da agência (II) e que o valor em moeda estrangeira use a taxa de fechamento do Banco Central do **dia anterior** à emissão (III). A base da agência é o valor da operação menos os repasses conferidos; repasse que não passa na conferência não entra na dedução. **Efeito:** 1 entidade (cerca de 8 campos), sem campo em entidade existente. Os nomes dos campos saem no desenho de consolidação.

## 12. Q70-11: auto de infração e procedimento fiscal

**O ponto.** Os arts. 557 a 578 tratam do procedimento fiscal, do auto de infração, do catálogo de multas e das faixas de redução no pagamento, e do Regime Especial de Fiscalização.

**Opções.** (A) O ERP **só registra** o auto, o prazo e o resultado, ligado a `Cad_Processo` (recomendada). (B) Registra e calcula a exposição a multas. (C) Não trata.

**Recomendação: A.** Calcular multa exige o catálogo e as regras que o texto remete a atos posteriores; registrar e acompanhar o prazo é seguro e útil. O auto fica em Contabilidade & Fiscal, ligado ao processo do Jurídico. **Efeito:** 1 entidade pequena (cerca de 8 campos). **Quem responde:** você.

### 12.1 Resposta de Alberto (Q70-11, 20/10/2026)

**Sua resposta.** Só registrar, com **data de inclusão**, e a situação **ativo** ou **encerrado**; se encerrado, a **data do encerramento**.

**Como fica (D-N284).** Opção A, com o seu desenho: o ERP só registra o auto de infração e o procedimento fiscal, sem calcular exposição a multa (a B fica de fora). Campos propostos, além da ligação a `Cad_Processo`, do número e da data do auto, do prazo e do resultado que a opção A já previa: `Data_Inclusao` (a data em que o auto foi registrado no ERP, preenchida pelo sistema e não alterável), `Situacao` (enumeração {ativo, encerrado}) e `Data_Encerramento` (**obrigatória** quando a situação é encerrado, e vazia quando é ativo; o ERP rejeita encerrado sem data e ativo com data). Reabrir um auto encerrado, se algum dia for preciso, é ação à parte com motivo, na trilha de auditoria; não proponho isso agora. **Efeito:** 1 entidade pequena, cerca de 8 a 10 campos, sem campo em entidade existente. Sem catálogo de multas e sem redução no pagamento, que dependem de atos posteriores.

## 13. Q70-12: brindes, bonificações, doações e retiradas

**O texto.** Art. 5º: a CBS também incide no fornecimento não oneroso ou abaixo do mercado de bens e serviços cuja aquisição deu crédito, para o próprio contribuinte pessoa física, sócios, administradores, empregados e parentes até o terceiro grau (I); em brindes e bonificações (II); na transmissão a sócio que não seja contribuinte do regime regular (III); e em demais fornecimentos a parte relacionada (IV). Brinde é o bem ou serviço dado a consumidor final fora da atividade; bonificação é o fornecimento a maior em lugar de desconto. O § 2º, I, tira da regra a bonificação que **consta do documento fiscal** e não depende de evento posterior. Os §§ 3º e 4º definem parte relacionada (influência, controle, 20% ou 25%, parentes até o terceiro grau).

**Achado (corrigido em 20/10/2026).** A opção de "tributar ou anular crédito" na doação **não está no art. 5º**, como eu tinha dito, mas no **art. 6º, VIII e § 2º, do decreto** (conferido no texto que você colou em 13/10/2026): a doação sem contraprestação não sofre incidência, e, se o bem ou serviço doado permitiu crédito ao doador, inclusive na produção, a doação é tributada pelo valor de mercado (I) **ou, por opção do contribuinte, os créditos são anulados** (II). O § 3º tira a opção das operações do art. 5º, I, III e IV, e do FAR; o § 4º põe na não incidência a **amostra grátis** (bem ou serviço de diminuto ou nenhum valor comercial, objeto da atividade do fornecedor, com requisitos de quantidade e prazo de 31 dias para serviço, e ato conjunto da RFB e do CGIBS).

**Sobre o texto que você colou (20/10/2026).** Tratei como dado, sem fonte além de nomear a LC 214, o decreto e a Resolução CGIBS 6/2026. Conferi com o decreto: **bonificação** (consta do documento fiscal e não depende de evento posterior, art. 5º, § 2º, I), **doação** (art. 6º, VIII e § 2º) e **brinde** (consumidor final, fora da atividade) batem. Não bate por completo a **retirada por sócio**: o texto colado diz "se a aquisição gerou crédito" e omite que o art. 5º, III, só alcança a transmissão a sócio **que não seja contribuinte do regime regular**. Não conferi a **base presumida do brinde no preço de aquisição** (não localizei no trecho lido) nem a **Resolução CGIBS 6/2026** (o lado do IBS), que não li.

**Opções.** (A) `Cad_Regra_Operacao_Equiparada_Cbs` (tipo: brinde, doação, bonificação, amostra, retirada, parte relacionada; tributa ou não; efeito no crédito) e `Tipo_Onerosidade` no item de saída (oneroso, não oneroso, equiparado), decididos pelo Motor; e `Cad_Participante_Relacao` para as partes relacionadas pelo art. 5º, §§ 3º e 4º (recomendada). (B) Só o campo no item, e o usuário decide. (C) Não tratar.

**Pergunta Q86-10 (você; contador no que a lei deixa aberto).** O art. 6º, § 2º, II, diz "por opção do contribuinte" e não diz **onde** a opção se exerce. Recomendo que a escolha (`tributar` ou `anular_creditos`) fique **em cada doação**, com um **padrão da empresa** que o Motor sugere, porque a lei não a prende à empresa nem ao item e a trilha de auditoria precisa mostrar quem escolheu. O campo da opção entra na regra ou na doação conforme a sua resposta; a contagem de campos só muda depois dela.

**Q86-11, respondida por Alberto: sim, o texto que ele colou é a sua resposta à Q70-12** (seção 13.1).

**Recomendação: A.** A parte relacionada do art. 5º é a mesma do art. 4º da Lei 14.596 que o documento 76 usa na ECF (`Cad_Participante_Vinculacao`): vale conferir se uma entidade serve às duas (pergunta Q86-3). **Efeito:** 2 entidades e 1 campo. **Quem responde:** você, e o contador no que o decreto trata como opção.

### 13.1 Resposta de Alberto (Q70-12, 20/10/2026)

**Sua resposta.** O texto colado (tratamento por operação de brinde, bonificação, doação e retirada por sócio) é a sua resposta. Como o texto descreve **regras por tipo de operação** que o Motor aplica, e não só um campo para o usuário decidir, leio como **opção A** (D-N285). Se não era essa a intenção, diga.

**Regras por tipo, como você as descreveu** (a regra do ERP é o seu texto, e onde o decreto restringe, vale o decreto, como parâmetro com vigência):

| Operação | Regra | Base e efeito |
|---|---|---|
| Brinde | Incide, em regra, quando dado ao consumidor final e não é objeto da atividade do fornecedor | Base presumida no preço de aquisição (do seu texto; **não conferida** no decreto) |
| Bonificação | Não incide se consta do documento fiscal da operação principal e não depende de fato futuro (art. 5º, § 2º, I); senão incide | Tributada, é fornecimento a maior em lugar de desconto |
| Doação | Não incide, salvo se o bem ou serviço permitiu crédito ao doador (inclusive na produção) (art. 6º, VIII e § 2º) | Valor de mercado, **ou**, por opção, anulação dos créditos |
| Retirada por sócio ou acionista | Incide na transmissão de bem cuja aquisição ou produção gerou crédito, por devolução de capital, dividendos in natura ou outra forma | Neutraliza o crédito aproveitado; **condição do decreto (art. 5º, III): sócio que não seja contribuinte do regime regular**, que o Motor aplica |
| Amostra grátis | Não incide, com os requisitos do art. 6º, § 4º | Sem base |

**Estrutura (D-N285).** `Cad_Regra_Operacao_Equiparada_Cbs`: tipo (brinde, bonificação, doação, amostra grátis, retirada por sócio, parte relacionada), se tributa, efeito no crédito (nenhum, estorno, anulação opcional) e critério da base (valor de mercado ou preço de aquisição), tudo com vigência; `Tipo_Onerosidade` no item de saída (oneroso, não oneroso, equiparado), decidido pelo Motor; e a entidade das partes relacionadas (art. 5º, §§ 3º e 4º), cuja forma depende da Q86-3 (uma entidade serve também à Lei 14.596?). A documentação fiscal do registro da bonificação é determinante, como no seu texto: sem o registro no documento, o Motor trata a bonificação como tributada. **Efeito:** 2 entidades e 1 campo, como na recomendação.

**Q86-10, respondida por Alberto (D-N286): a opção da doação segue o cadastro do participante; sem especificação, pergunta.** Em suas palavras: se não houver especificação por participante, faz-se o questionamento; se o cadastro do participante definir a regra, usa-se o cadastrado. Como fica:

- **No cadastro do participante** (o donatário): campo opcional (na Q86-14 passou a se chamar `Regra_Fornecimento_Gratuito_Cbs`, enumeração {tributar, anular_creditos, equiparado_art5}), na entidade versionada do participante, então com vigência e histórico. Vazio significa que não há especificação.
- **Na doação:** o Motor lê o cadastro do participante na data da operação. Se há opção, usa essa e grava `Origem_Opcao_Doacao` = `cadastro_participante`. Se não há, a operação fica **pendente** e o ERP **pergunta** ao usuário: a resposta vale para aquela operação, grava `Origem_Opcao_Doacao` = `perguntado` e o padrão de confirmação já existente (`ID_Usuario_Confirmacao`, `Data_Hora_Confirmacao`). Não há valor assumido por falta de resposta: doação sem opção não emite.
- **Escopo:** a pergunta só existe onde a opção existe; nas operações do art. 5º, I, III e IV, e no FAR, o § 3º do art. 6º tira a opção, e o Motor nem pergunta.
- **Quem pode responder à pergunta e mudar a opção do cadastro:** a ação `aprovar`, como na Q84-2 e na D-N276, **confirmada por Alberto em 20/10/2026 (Q86-12, D-N287)**.

**Efeito (revisão).** Em vez de 1 campo (`Tipo_Onerosidade`), a Q70-12 passa a **6 campos em entidades existentes**: `Regra_Fornecimento_Gratuito_Cbs` no participante, e no item de saída `Tipo_Onerosidade`, `Opcao_Doacao_Cbs`, `Origem_Opcao_Doacao`, `ID_Usuario_Confirmacao` e `Data_Hora_Confirmacao`. As 2 entidades não mudam. É estimativa até a consolidação.

**Q86-3, respondida por Alberto (D-N288): uma só entidade serve às duas.** A parte relacionada do art. 5º da LC 214 (e do decreto) e a do art. 4º da Lei 14.596 (ECF) usam **a entidade que já existe, `Cad_Participante_Vinculacao`** (por empresa e participante, com vigência, `Tipo_Vinculacao` e `Fundamento_Vinculacao`). Não nasce `Cad_Participante_Relacao`. Como fica:

- O Motor, ao tratar o fornecimento não oneroso ou abaixo do mercado, lê a vinculação do participante com a empresa **na data da operação**. Qualquer tipo diferente de `nao_relacionada` conta como parte relacionada para o art. 5º, IV; sem linha, o participante é tratado como não classificado e o Motor **avisa** em vez de assumir (como a ECF já faz).
- Em `outra_parte_relacionada`, o `Fundamento_Vinculacao` cita a hipótese legal; passa a poder citar o art. 5º, §§ 3º e 4º, da LC 214 além do art. 4º da Lei 14.596.
- **Q86-13, respondida por Alberto (D-N289): as duas definições não devem divergir.** Segue sem campo novo. É a sua leitura, **não conferida** com os textos das duas leis nem confirmada pelo contador; se aparecer divergência (percentuais ou hipóteses), a solução é um campo que diga a que lei a linha atende, e não uma segunda entidade.
- **Q86-14, respondida por Alberto (D-N290): sem vínculo de parentesco; vale a regra do participante, para qualquer operação.** O art. 5º, I, alcança sócios, administradores, empregados e parentes até o terceiro grau, que não são parte relacionada no sentido da vinculação. Você disse que **não precisa dessa vinculação de parentesco** e que se trata **como a definição de regras de doação do participante, que vale para qualquer coisa**. Leio assim: não se acrescentam tipos a `Tipo_Vinculacao`, não há campo de parentesco e o Motor não consulta o quadro societário nem a Folha. O **cadastro do participante** passa a dizer o tratamento do que se fornece a ele sem contraprestação, para **qualquer tipo de operação** (doação, brinde, bonificação sem registro no documento, retirada), e não só para a doação. O campo da D-N286 é por isso **generalizado**: `Regra_Fornecimento_Gratuito_Cbs`, com os valores `tributar` (valor de mercado), `anular_creditos` (os dois valem só onde a lei dá a opção, art. 6º, § 2º) e **`equiparado_art5`** (o participante é alguém do art. 5º, I: o Motor tributa pelo valor de mercado, **sem opção**, como manda o § 3º do art. 6º, e sem perguntar). Quem classifica o participante como `equiparado_art5` é o usuário com a ação `aprovar`, com histórico, e fica registrado o fundamento no motivo da vigência. Sem valor no cadastro, vale a pergunta da D-N286.

**Efeito (revisão).** A entidade `Cad_Participante_Relacao` sai: a Q70-12 passa a **1 entidade** (`Cad_Regra_Operacao_Equiparada_Cbs`) e **6 campos** em entidades existentes; o total do documento 86 passa a **19 entidades** e 19 campos.

## 14. Q70-13: textos que faltam

Os textos pedidos são: art. 27 (multa e juros de mora, usados no art. 196, § 2º), art. 274 (regimes com dedução da base, citado no art. 584), LC 225/2026 (PNCT e selos), Decreto 13.133/2026 e a confirmação de que os anexos do decreto estão consolidados com o Decreto 13.075/2026. Sem o art. 27, o acréscimo legal da CBS (`Cad_Acrescimo_Legal_Cbs`) fica sem regra de cálculo; sem o art. 274, a Q70-6 fica sem a lista de regimes com dedução. **Recomendação:** enviar o art. 27 e o art. 274 primeiro; os demais podem esperar. **Quem responde:** você.

### 14.1 Atualização de 20/10/2026: o art. 27 e o art. 274 já estavam no texto do decreto

Ao receber o endereço da LC 214 na Câmara, fui conferir o que pedíamos e vi que **os dois artigos já estão no decreto que você colou em 13/10/2026**; eu os tinha pedido por engano. O que dizem (achados, **sem decisão**):

- **Art. 27, § 2º (acréscimo legal).** O pagamento após o vencimento leva **multa de mora de 0,33% por dia de atraso** e **juros de mora pela Selic**, do primeiro dia do mês seguinte ao vencimento até o mês anterior ao do pagamento, mais **1% no mês do pagamento**. A multa conta do dia seguinte ao vencimento até o pagamento (§ 3º) e fica **limitada a 20%** (§ 4º); os juros incidem também sobre multas punitivas inadimplidas (§ 5º). É essa a regra que o art. 196, § 2º, usa para o bem de capital não incorporado, com os juros e a multa contados **desde a data de ocorrência dos fatos geradores**. Isso resolve a regra de cálculo de `Cad_Acrescimo_Legal_Cbs`: percentuais e limite entram como **parâmetros com vigência** (0,33% ao dia, teto de 20%, 1% no mês do pagamento, taxa Selic). **Como você lembrou, esses percentuais valem pela definição de lei de hoje, que pode mudar a qualquer momento:** nenhum entra em código; cada mudança é uma versão nova com a sua vigência, e o cálculo de um período usa os percentuais vigentes na data do fato (para o art. 196, § 2º, os da data de cada fato gerador), preservando o histórico para reprocessar período fechado. É a regra geral do projeto, reafirmada aqui.
- **Art. 274 (regime de serviços financeiros).** Não traz uma lista de regimes; diz que a aferição é **mensal** e que, nos fornecimentos em que o regulamento **prevê deduções de base**, o contribuinte tira o ISS do faturamento bruto e divide pelo inteiro mais a soma das alíquotas de CBS e IBS (§ 1º, II, e fórmula do § 2º). O art. 584 apenas acrescenta, para 2026, o desconto do PIS e da Cofins dessa fórmula. Logo, a "lista de regimes com dedução" da Q70-6 é **o conjunto dos fornecimentos do capítulo de serviços financeiros em que o regulamento prevê dedução expressa**, e a fórmula de 2026 segue como parâmetro anual (Q86-2), sem lista própria.

**O que continua faltando.** LC 225/2026 (PNCT e selos), Decreto 13.133/2026, a confirmação de que os anexos do decreto estão consolidados com o Decreto 13.075/2026 e os **Anexos I a XV da LC 214** (Q70-4). Os dois endereços que você enviou **não me entregam os Anexos**: o da publicação original na Câmara só traz o texto até o art. 50, e o do Planalto (texto compilado) traz só cerca de 84 mil caracteres, até o art. 32; o conteúdo é cortado e os anexos não aparecem. Para os Anexos, preciso do texto colado ou de um arquivo (PDF ou DOCX do texto atualizado) anexado aqui.

## 15. Efeito se aceitar as recomendações

| Pergunta | Entidades novas | Campos novos em entidades existentes |
|---|---:|---:|
| Q70-2 (**opção B, escolhida por Alberto**) e Q70-7 | 12 | 1 |
| Q70-3 | 1 | 2 |
| Q70-4 | 2 | 0 |
| Q70-5 | 0 | 5 |
| Q70-6 | 1 | 3 |
| Q70-8 | 0 | 2 |
| Q70-9 (**adiada por Alberto, D-N282**) | 0 | 0 |
| Q70-10 (**opção A, escolhida por Alberto**) | 1 | 0 |
| Q70-11 | 1 | 0 |
| Q70-12 | 1 | 6 |
| **Total** | **19** | **19** |

Mais os campos das entidades novas (cerca de 100 no total), o que dá algo como **920 entidades e cerca de 9.900 campos** sobre a revisão 16; é estimativa de ordem de grandeza, e a conferência real vem na consolidação. As propostas de nomes vêm do documento 70, que sugeriu 114 nomes e juntou as duplicatas; nenhum deles foi comparado com o desenho dos documentos 84, 85 e 87.

## 16. Perguntas

| Nº | Pergunta | Quem | Recomendação |
|---|---|---|---|
| Q70-1 | Perfis de cliente "hoje" e "previstos" (lista da seção 2) | Alberto | Responder só o que conhece |
| Q70-2 | Comércio Exterior: A, B ou C; a Duimp só registra? | Alberto | **Respondida: módulo completo (B)**; falta a Duimp (só registra?) |
| Q70-3 | Qualificação: entidade única, ampliar a classe, ou uma por regime? | Alberto | **Respondida em parte: tem de guardar**; estrutura: entidade única com vigência |
| Q70-4 | Lista legal genérica e carga provisória dos anexos do decreto? | Alberto | **Estrutura respondida: opção A (D-N269)**; a carga provisória e o envio dos Anexos I a XV da LC 214 seguem abertos |
| Q70-5 | D-N132: bloquear a emissão e marcar o documento recebido | Alberto e contador | **Respondida: A (D-N272)**, com a situação do participante ajustável e variável no tempo |
| Q70-6 | Redutor da DeRE e fórmula de 2026 como parâmetro de vigência anual | Alberto e contador | **Redutor respondido: fica, varia por tipo de informação e por período (D-N273)**; fórmula de 2026 segue como parâmetro anual |
| Q70-7 | Suspensão sem habilitação, em entidade própria | Alberto | **Respondida por Alberto: alíquota zero com marcador de suspensão em `Cad_Aliquota`, valendo para outros impostos (D-N277)**; o acompanhamento fica em `Mov_Suspensao_Cbs` |
| Q70-8 | Nota de aquisição com crédito presumido segue a D-N71 e a D-N23 | Alberto e contador | **Respondida por Alberto: sim, vale para qualquer nota de entrada emitida pelo adquirente (D-N280)**; `Permite_Ressarcimento` confirmado (Q86-9, D-N281); Q70-8 sem pendência |
| Q70-9 | Split: ampliar o canal e o procedimento no lado do fornecedor | Alberto | **Adiada por Alberto (D-N282):** indefinições e entrada adiada para 2028; reabrir com a regulamentação ou com cliente prestador de pagamento |
| Q70-10 | Agência de turismo: repasse por documento | Alberto | **Respondida por Alberto: A (D-N283)**, lida sem a condição "se houver cliente" |
| Q70-11 | Auto de infração: só registrar | Alberto | **Respondida por Alberto: A, com data de inclusão, situação ativo ou encerrado e data do encerramento (D-N284)** |
| Q70-12 | Operações equiparadas no Motor, e parte relacionada em uma só entidade? | Alberto e contador | **Respondida por Alberto com o texto colado, lida como A (D-N285)**; Q86-10 respondida (D-N286); Q86-3 respondida: uma entidade serve às duas, a existente (D-N288); Q86-13 respondida (D-N289); Q86-14 respondida (D-N290): Q70-12 sem pendência |
| Q70-13 | Enviar o art. 27 e o art. 274 | Alberto | **Já estavam no decreto colado (seção 14.1)**; faltam LC 225/2026, Decreto 13.133/2026, a confirmação da consolidação com o Decreto 13.075/2026 e os Anexos I a XV da LC 214 |
| Q86-1 | O ato conjunto do art. 122, parágrafo único, já saiu? | Contador | Sem resposta, vale o texto do decreto |
| Q86-2 | A fórmula do art. 584 vale só para o serviço financeiro com dedução, ou para outros regimes com dedução do art. 274, § 1º, II? | Contador | Só o financeiro, até o art. 274 vir |
| Q86-4 | O ato conjunto do art. 122, parágrafo único, define a "regularização" do adquirente e o "erro escusável"? | Contador | **Respondida por Alberto (D-N274):** não necessariamente; o usuário corrige, com motivo e fundamento (ato jurídico) |
| Q86-5 | A situação da própria empresa emitente fica em `Cad_Participante_Situacao_Cnpj` ou em outro lugar? | TI | **Respondida por Alberto (D-N275):** na mesma entidade; emitente e destinatário são participantes |
| Q86-6 | "Tipo de informação" do redutor da DeRE é o `codTrib` (Tabela 11) ou outra classificação? | Alberto | O `codTrib` |
| Q86-3 | A parte relacionada do art. 5º do decreto e a do art. 4º da Lei 14.596 (ECF) cabem em uma só entidade? | Contador | **Respondida por Alberto (D-N288):** uma só, a `Cad_Participante_Vinculacao` existente |

## 17. Limites

Reli no texto colado só os artigos 5, 121, 122, 196, 417, 418, 28 a 30 e 584; as demais afirmações vêm do documento 70 e do seu anexo, que a minha leitura **não reconferiu** artigo por artigo. O texto colado não é consolidado com os decretos posteriores, e as partes que citei de memória do documento 70 (como o § 7º, II, do art. 30) devem ser conferidas antes do desenho. Não consultei fonte oficial. Os números da seção 15 são estimativas.

# Origem: documento 96

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Propostas Pendentes de Aprovação: DeRE Mensal por Conta e Ligação Operação × Categoria — Documento 96 (reescrito em 22/10/2026)

> **Aplicado na revisão 24 (26/10/2026, documento 122, D-N366).** Entraram a entidade `Mov_Dere_Linha_Mes` (15 campos), o texto "Tipo NS (numérico com sinal)" na `Descricao` dos 34 campos NS da carga do leiaute (Q96-7), o texto de `Mov_Apuracao_Tributo_Item_Complemento.Codigo_Classificacao` (Q96-8) e o texto de `Cad_Credito_Presumido_Ibs_Cbs.ID_Categoria_Credito_Presumido` (Q96-9; o campo já era opcional desde a revisão 19). Onde o texto abaixo diz que nada está no dicionário, vale esta nota; o que esse documento ainda traz como proposta sem resposta continua no documento 38.

*Este documento foi reescrito depois das suas respostas de 22/10/2026 (Q96-1 a Q96-14). A primeira versão propunha dois cadastros para repartir o valor das contas redutoras da DeRE; as suas respostas mudaram o desenho, e a proposta antiga **saiu**. O que você aprovou com campos já vistos entrou na revisão 20 (documento 97). O que sobra aqui é proposta: **nada abaixo está no dicionário**. Os nomes de entidade e de campo são meus.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Entrou na revisão 20 (documento 97):** o tipo do lançamento contábil em três valores (normal, encerramento e extemporâneo) com a regra do lote (Q96-13 e Q96-14), e o sufixo `Com_Sinal` nos dois campos do ERP na ECF que não têm indicador de natureza (Q96-6).
- **Proposta nova da DeRE (seção 3):** uma entidade mensal única, com uma linha por conta contábil e tipo de informação (valor base ou dedução). Ela substitui as duas entidades que eu tinha proposto. Falta a sua aprovação da lista de campos (Q96-15 a Q96-17).
- **Continua em aberto:** Q96-7 (texto "Tipo NS" na carga), Q96-8 (ligação operação → categoria do crédito presumido) e Q96-9 (categoria opcional), seções 4 e 5.

## 2. O que você decidiu sobre a DeRE

| Pergunta | Sua resposta (22/10/2026) | Efeito |
|-----------------|----------------------------------------------|-------------------------------------|
| Q96-1 | A linha da DeRE aponta um **valor** e a **conta contábil** a que ele se refere. A conta pode ser de resultado, ativo ou passivo, sem restrição pelo tipo. O valor da dedução ou o valor a tributar (valor base) é **informado pelo usuário**. O ERP confere a soma contra o valor da conta e avisa se der diferente, maior ou menor. É sempre a movimentação do período, sem os lançamentos de encerramento. | Desenho da seção 3 |
| Q96-2 | Pode criar a entidade mensal; as informações são sempre de **um período (mês)**. | Entidade por mês |
| Q96-3 | A repartição de uma conta redutora entre contas de receita **perdeu o sentido**. | Sai `Mov_Dere_Deducao_Alocacao` |
| Q96-10 | O usuário informa o `codTrib` na linha, preenchido a partir do mapeamento da conta quando houver. | `ID_Cod_Trib` na linha; saem `Regra_Redutor` e `ID_Redutor` |
| Q96-11 | A conferência é **isolada por tipo**: a soma dos valores base tem de bater com a conta, e a soma das deduções também; não se soma base com dedução. | Duas conferências por conta |
| Q96-12 | A movimentação segue a **natureza da conta** no plano de contas (devedora: débitos menos créditos; credora: créditos menos débitos), sem lançamentos de encerramento, para conta de qualquer tipo. | Fórmula da seção 3.3 |
| Q96-4, Q96-13, Q96-14 | Lançamento com tipo normal, encerramento ou extemporâneo; no extemporâneo, o período a que se refere; o lote tem um só tipo, um só período e uma só data. | **Já na revisão 20** |

## 3. Proposta: entidade mensal única da DeRE

### 3.1 O que muda em relação à primeira versão

- **Sai:** `Mov_Dere_Conta_Redutora_Mes`, `Mov_Dere_Deducao_Alocacao`, os campos `Regra_Redutor` e `ID_Redutor` no mapeamento da conta e o valor novo `encerramento_resultado` no domínio (o domínio já tem `encerramento`, na revisão 20).
- **Fica como está:** `Cad_Redutor_Base_Dere` (o percentual do redutor é parâmetro da lei, com vigência), `Cad_Cod_Trib_Dere` e `Cad_Conta_Contabil_Cod_Trib_Dere`.
- **Entra:** `Mov_Dere_Linha_Mes`, abaixo.

### 3.2 `Mov_Dere_Linha_Mes` (Contabilidade & Fiscal, sem vigência)

Uma linha por empresa, mês, conta contábil, tipo de informação e `codTrib`.

| Campo | Tipo | Observação |
|---------------------|------------------------------------|-------------------------------------------|
| `ID_Dere_Linha_Mes` | identificador | Chave. |
| `ID_Empresa` | referência (`Cad_Empresa`) | Identidade. |
| `ID_Periodo_Referencia` | referência (`Cad_Periodo_Fechamento`, bloco contabilidade) | Identidade. O mês da DeRE. |
| `ID_Conta_Contabil` | referência (`Cad_Conta_Contabil`) | Identidade. Qualquer tipo de conta: resultado, ativo ou passivo (Q96-1). |
| `Tipo_Informacao` | enumeração {valor_base, deducao} | Identidade. Valor a tributar ou dedução. |
| `ID_Cod_Trib` | referência (`Cad_Cod_Trib_Dere`), opcional | Identidade quando preenchido. Vem do mapeamento `Cad_Conta_Contabil_Cod_Trib_Dere` quando houver, e o usuário confirma ou informa (Q96-10). |
| `Valor_Informado` | número | O valor que o usuário informa e que vai à DeRE. |
| `Valor_Movimentacao_Conta` | número | Calculado: movimentação do mês da conta, pela natureza dela, sem lançamentos de encerramento (seção 3.3). |
| `Valor_Encerramento_Excluido` | número | Calculado: o que o encerramento lançou no mês e foi retirado da movimentação; só para o usuário conferir. |
| `Valor_Total_Informado_Tipo` | número | Calculado: soma de `Valor_Informado` das linhas da mesma empresa, mês, conta e tipo. |
| `Valor_Diferenca_Conferencia` | número | Calculado: `Valor_Total_Informado_Tipo` menos `Valor_Movimentacao_Conta`. Positivo: informou a mais; negativo: informou a menos. |
| `Possui_Diferenca_Conferencia` | booleano | Ligado quando a diferença não é zero. **Só avisa**, não bloqueia a geração (Q96-1 e a decisão de 21/10). |
| `Data_Hora_Conferencia` | data/hora | Quando o ERP calculou a conferência. |
| `ID_Usuario_Informacao` | referência (`Cad_Usuario`) | Quem informou o valor. |
| `Data_Hora_Informacao` | data/hora | Quando informou. |

O campo de diferença pode ficar negativo, mas **não leva** `Com_Sinal`: o sufixo vale só para a ECF (D-N326), e a DeRE é outra obrigação. Se você quiser o sufixo também aqui, é só dizer.

### 3.3 Como a conferência é calculada

## 1. **Movimentação do mês da conta** = soma dos lançamentos da conta no mês (por `Data_Lancamento`), **menos** os lançamentos do tipo `encerramento` (e o estorno de um encerramento, que também é desse tipo). Conta devedora: débitos menos créditos. Conta credora: créditos menos débitos. 2. **Conferência por tipo**, isolada: para cada conta e tipo, a soma dos `Valor_Informado` é comparada com a movimentação da conta. O valor base é conferido sozinho, e a dedução também, sem somar uma na outra. 3. **Diferença:** qualquer diferença, para mais ou para menos, liga o aviso; o usuário decide se envia assim.

### 3.4 Contagem se você aprovar

| | Revisão 20 | Com esta proposta |
|---------------------------|-----------------------------|--------------------------------------------|
| Entidades | 915 | 916 |
| Campos | 9.878 | 9.893 (15 novos) |
| Domínios | 272 | 272 |

## 4. Ligação entre a operação e a categoria do crédito presumido (Q96-8 e Q96-9)

**Como entendo o seu "é a operação da nota que indica qual".** A nota traz o código do crédito presumido (`cCredPres`), hoje em `Mov_Apuracao_Tributo_Item_Complemento.Codigo_Classificacao` (texto). O código é cadastrado em `Cad_Credito_Presumido_Ibs_Cbs` e aponta para a categoria (`ID_Categoria_Credito_Presumido`), e a categoria guarda coeficiente, ressarcimento e vigência. Então **não precisa campo novo na nota**: o Motor lê o código da operação, acha a categoria e aplica. Você confirmou só que a empresa pode ter várias categorias; a ligação 1:1 não foi confirmada.

**Risco que vi no que eu mesmo desenhei.** `ID_Categoria_Credito_Presumido` ficou **obrigatório** no código, e o domínio só tem quatro categorias. A tabela cCredPres tem 13 códigos (01 a 13, IT 2025.002 v1.70). Se algum deles não for de produtor rural, resíduos, bens usados ou transportador autônomo, o campo obrigatório me força a classificar errado. Duas saídas: tornar o campo opcional, ou ampliar o domínio com uma categoria para os demais. Recomendo opcional, porque não vou inventar a categoria dos códigos que não conheço.

## 5. Perguntas para você

| Nº | Pergunta | Recomendação |
|---------|--------------------------------------------------------------|-----------------------------|
| Q96-7 | Escrever "Tipo NS (numérico com sinal)" na `Descricao` dos 34 campos NS da carga do leiaute da ECF, sem mudar o nome do campo do leiaute? | Sim |
| Q96-8 | A ligação operação → código → categoria do crédito presumido (seção 4) é a que você quis? | Sim, sem campo novo na nota |
| Q96-9 | `ID_Categoria_Credito_Presumido` passa a opcional (seção 4)? | Sim |
| Q96-15 | Aprova a entidade `Mov_Dere_Linha_Mes` e os 15 campos da seção 3.2? | Sim |
| Q96-16 | A movimentação do mês conta o lançamento extemporâneo no mês em que ele foi **lançado** (regra da revisão 41: compõe o período aberto) e não no período a que se refere? | Sim, no mês lançado |
| Q96-17 | Guardar o cálculo da conferência na própria linha (movimentação, total, diferença e aviso), como o resto do dicionário faz com valores calculados, em vez de recalcular a cada consulta? | Guardar |

## 6. Limites

Não executei cálculo da DeRE: não há dados de cliente nem apuração desenhada. A apuração completa da DeRE (o que vai ao arquivo, por `codTrib`) continua na fila do documento 94 (bloco B4); esta entidade cobre só o valor informado pelo usuário e a conferência contra a conta. A fórmula da movimentação é a leitura das suas respostas.

# Origem: documento 115

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026 · Versão 4 (27/10/2026).*

## Detalhamento da Q94-1: Ordem de Desenho dos Blocos da CBS — Documento 115

*Você pediu para detalhar a Q94-1 do documento 94: "aprova os oito blocos e a ordem? Qual desenho escrevo primeiro?". Reli o documento 94, o documento 70 (conferência do Decreto 12.955/2026 e Anexo A) e o documento 86, e conferi os nomes de entidade de cada bloco contra o dicionário da revisão 22. **Achei um erro de contagem no documento 94** (seção 2) e uma forma de partir o bloco B0 em duas partes (seção 4), que muda o que escrevo primeiro. É proposta de ordem: **nada foi alterado no dicionário**, que segue na revisão 22.*

Mlegate · Alberto Beyeler · Outubro de 2026 · Versão 4 (27/10/2026)

**Versão 4 (27/10/2026): Q94-2 respondida.** Você respondeu "sim, só registra" à pergunta da Duimp (recomendação do documento 94): o ERP **só registra** a Duimp que o despachante ou o Siscomex devolve; **não gera nem transmite** pelo Portal Único. Com isso o B1 deixa de depender de resposta sua. Sua mensagem seguinte, "Q94-2 - Entra no cadastro", **li como resposta à Q94-4** (o campo `Tipo_Servico_Agencia` entra no cadastro, e não no repasse), porque a Q94-2 já estava respondida e a palavra "cadastro" só aparece na Q94-4; **confirme se era isso**. **Nada foi aplicado ao dicionário** (revisão 24; 0 entidades e 0 campos neste documento).

**Suas respostas (26/10/2026):** "sim, pode dividir" à **Q115-3** (o B0 fica em B0a e B0b, seção 4); **Q115-1 = B** (escrevo o B2 sozinho primeiro e depois o B0a); **Q115-2 = sim** (os acréscimos do art. 27 saem do B1 e vão para o B0a). Com isso a **Q94-1 está respondida**. O B2 está no documento 116.

**Correção da versão 3.** A versão 2 dizia que o texto do art. 27 ainda faltava e que o art. 274 não estava resolvido. Estava errado: **os dois artigos já estavam no decreto que você colou em 13/10/2026** (documento 86, seção 14.1). Os valores do art. 27, § 2º (multa de 0,33% por dia, teto de 20%, juros pela Selic mais 1% no mês do pagamento) vêm do texto, não são "a confirmar", e seguem como parâmetros com vigência. O art. 274 não traz lista de regimes: só o B4 depende dele, e dele já se sabe o que diz. **Faltam apenas** a LC 225/2026, o Decreto 13.133/2026, a confirmação da consolidação com o Decreto 13.075/2026 e os Anexos I a XV da LC 214.

## 1. Resumo

- **Recomendo escrever primeiro a qualificação do participante (B2), sozinha, e em seguida a parte do B0 que já tem texto (B0a).** O B2 é pequeno (4 nomes que viram 1 entidade) e é pré-requisito de três blocos (B1, B3 e B5). O B0 inteiro é grande (19 nomes) e **duas partes dele dependem de texto que ainda falta**; por isso proponho dividi-lo (seção 4).
- O documento 94 recomendava "B2 e B0 juntos". A diferença é **juntos num documento só, ou em dois**: um documento com 19 nomes mais a qualificação teria dezenas de perguntas, e os documentos grandes demoram mais para você responder.
- **Depois**, a ordem vai pela **prontidão**: o B1 (comércio exterior) **já não espera a Duimp** (Q94-2 respondida em 27/10/2026: só registra), mas ainda depende do B2 e dos acréscimos do art. 27 (B0a); o B5 (setoriais) também pode andar, porque só depende do B2.
- Nenhum dos nomes de entidade novos dos oito blocos existe no modelo da revisão 22 (conferi um a um). **Total deste documento: 0 entidades e 0 campos.**

## 2. Correção ao documento 94

O documento 94 diz que, dos 111 nomes que faltam, **78 caem nos oito blocos**, 11 foram superados e 33 não têm perfil. A conta **não fecha**: 78 + 11 + 33 = 122. Recontei por bloco, com os números que o próprio documento dá:

| Bloco | B0 | B1 | B2 | B3 | B4 | B5 | B6 | B7 | **Soma** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nomes | 19 | 16 | 4 | 10 | 8 | 5 | 4 | 1 | **67** |

**O certo é 67 nos blocos**, e 67 + 11 + 33 = **111**. O 78 era a soma dos blocos com os 11 superados. Corrigi o texto do documento 94 (aviso no topo). A ordem e as dependências não mudam; só o número.

## 3. Os oito blocos em detalhe

"Pronto" quer dizer: tenho o texto do decreto que você colou em 13/10/2026 e não falta resposta sua para escrever a lista de campos. O texto colado é o original, **sem** a confirmação das consolidações posteriores (Decreto 13.075/2026), que ainda é a Q70-13.

| Bloco | Nomes | Já decidido por você | Falta de você | Falta de fonte | Pronto? |
|---|---:|---|---|---|---|
| **B2** Qualificação do participante | 4 (viram 1) | Tem de ser guardada (D-N268); estrutura única com vigência e tipo em domínio aberto (Q94-3, que o documento 38 lê como confirmada) | Nada além do "escreva" | Nenhuma | **Sim** |
| **B0a** Vale para qualquer cliente, com texto | 13 (14 com os acréscimos do art. 27, seção 4) | Base de cálculo e fato gerador como parâmetros com vigência (regra do projeto) | Nada | Nenhuma | **Sim** |
| **B0b** Selo de conformidade e serviço financeiro do tomador | 6 | — | Q94-7 (textos) | **LC 225 completa** (só há resumo); serviço financeiro do tomador depende do B4 | Não |
| **B1** Comércio exterior | 16 | Módulo completo (D-N267); suspensão sem habilitação no caso do art. 196 (D-N277) | ~~Q94-2 (Duimp)~~ **respondida: só registra** | Art. 27 (acréscimos, no B0a); B2 | **Não ainda** (depende do B2 e do B0a, e não de resposta sua) |
| **B5** Regimes setoriais | 5 (+3 sem nome) | Agência de turismo: o campo `Tipo_Servico_Agencia` (Q94-4) | ~~Em que entidade o campo entra~~ **no cadastro** (resposta de 27/10/2026, lida como Q94-4); qual cadastro, no desenho do B5 | B2 (cooperado, ente do clube) | Quase |
| **B3** Governo e Zona Franca | 10 | — | — | B2 (tipo do ente) e B1 (importação com suspensão) | Não |
| **B4** Financeiro, seguro e saúde | 8 | Redutor da DeRE é percentual que varia por tipo e período (Q70-6) | Aprovar o documento 96 | Art. 274 (ver limites) | Não |
| **B6** Automotivo | 4 | — | — | B1 | Não |
| **B7** Marketplace e PSP | 1 + módulo | Split adiado para janeiro de 2028 (D-N282) | Q94-6 | — | Marketplace sim; PSP não |

**O que o B2 já tem de base.** Quatro leituras do documento 70 propuseram a mesma coisa com nomes diferentes (`Cad_Participante_Qualificacao_Cbs`, `Cad_Participante_Enquadramento_Cbs`, `Cad_Participante_Imunidade`, `Cad_Participante_Fundo`); o desenho é uma entidade só, com tipo em domínio aberto lido pelo Motor de Regras (condomínio, consórcio, SCP, nanoempreendedor, fundo, produtor rural, transportador autônomo, administração pública, entidade de saúde, ICT e outros) e o campo `Participa_Pnct` no perfil fiscal.

## 4. O B0 em partes

O B0 mistura coisas de prontidão diferente. Divido assim:

| Parte | O que tem | Texto |
|---|---|---|
| **B0a-1** Base e fato gerador | `Cad_Regra_Base_Calculo_Cbs`, `Cad_Regra_Fato_Gerador_Cbs`, `Mov_Fornecimento_Antecipacao` (arts. 11, 13 e 57 a 64 **do Decreto 12.955**; correção de 04/11/2026, revisão 30: é a numeração do Decreto, e não da LC 214, em que a base é o art. 12 e o uso pessoal o art. 57) | Tenho |
| **B0a-2** Valor de mercado | `Cad_Regra_Valor_Mercado`, `Mov_Valor_Mercado_Apuracao`, `Cad_Valor_Mercado_Locacao_Parametro` | Tenho |
| **B0a-3** Ajuste, uso e consumo, devolução | `Mov_Cbs_Ajuste_Operacao` e o efeito, uso e consumo pessoal, devolução de venda | Tenho |
| **B0a-4** Transição | `Mov_Cbs_Transicao_2026_Periodo` e o campo da redução de 0,1 ponto da alíquota de 2027 e 2028 (**LC 214, art. 347, e Decreto, art. 585**; correção de 04/11/2026, revisão 31: o art. 585 é do Decreto, e não da LC) | Tenho |
| **B0a-5** Documento fiscal | Entrega do XML ao adquirente e evento cadastral da filial | Tenho |
| **B0b-1** Selo de conformidade | LC 225 | **Falta** |
| **B0b-2** Serviço financeiro do tomador e plano de saúde dos empregados | `Mov_Credito_Servico_Regime_Especifico`, `Cad_Arrendamento_Mercantil`, `Mov_Arrendamento_Parcela`, `Mov_Antecipacao_Recebivel`, `Mov_Rh_Beneficio_Credito_Cbs` | Tenho o decreto, mas o desenho conversa com o B4 (serviços financeiros) |

**Um item que está no bloco errado.** O parâmetro único dos **acréscimos do art. 27, § 2º** (`Cad_Acrescimo_Legal_Cbs`: multa por dia com limite e juros pela Selic mais um adicional) está no B1 no documento 94. Mas o documento 70 dizia que **mais de dez artigos** dependem dele em faixas diferentes (157, 161, 164, 167, 179, 181, 186, 187, 193, 196 e outros); **correção de 04/11/2026 (revisão 31, documento 157): são 22 artigos do Decreto**, inclusive de regimes que não são de comércio exterior. Proponho **tirá-lo do B1 e pô-lo no B0a**, como parâmetro com vigência. O B0a passa a 14 nomes e o B1 a 15. Os valores (0,33% ao dia, limite de 20%, Selic mais 1% no mês do pagamento) estão no art. 27, § 2º a § 5º, do decreto que você colou (documento 86, seção 14.1), e entram como parâmetros com vigência. **Aprovado por você (Q115-2).**

## 5. Opções de ordem

| Opção | Primeiro documento | Vantagem | Risco |
|---|---|---|---|
| **A** (documento 94) | B2 e B0 inteiro, juntos | Tudo o que vale para todos, de uma vez | Documento grande; duas partes do B0 dependem de texto que falta, então ficaria "pronto pela metade" |
| **B** (**escolhida, Q115-1**) | **B2 sozinho**, depois **B0a** (com os acréscimos do art. 27) | Documentos menores; o B2 destrava B1, B3 e B5; tudo do B0a já tem texto | O B0b espera a LC 225 e o B4 |
| **C** | B1 (comércio exterior) primeiro | É o maior bloco e tem três dos seus 14 perfis (importador, exportador, comercial exportadora) | Depende do B2 e do art. 27 (B0a); a Duimp já foi respondida (só registra) |
| **D** | Marketplace (B7) primeiro | Um nome só, sem dependência | Um perfil só, e o PSP, que é o grande, está adiado |

Depois do B2 e do B0a, o critério é **a prontidão**: B1 (a Duimp foi respondida em 27/10/2026, Q94-2), depois B5, B3, B4, B6 e B7. É a ordem do documento 94 (B1, B5, B3, B4, B6, B7); a troca de B1 por B5 só valeria se a Duimp demorasse, e não demorou. **Leitura minha**, aplicando o critério de prontidão que você aprovou; se preferir outra ordem, diga.

## 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q115-1** | Qual o primeiro desenho: **A**, **B**, **C** ou **D** da seção 5? | B (B2 sozinho, depois B0a). **Respondida: B** |
| **Q115-2** | Tirar `Cad_Acrescimo_Legal_Cbs` (acréscimos do art. 27) do B1 e pô-lo no B0a, com os valores do texto do art. 27 (parâmetros com vigência)? | Sim. **Respondida: sim** |
| **Q115-3** | Dividir o B0 em B0a (já tem texto) e B0b (selo da LC 225 e serviço financeiro do tomador, que esperam)? | Sim. **Respondida: sim** |

Com a **Q115-1** respondida, a Q94-1 está respondida. Os oito blocos (aprovação) valem desde que você não aponte um bloco a mais ou a menos; aponte se faltar algum.

## 7. Limites

- A contagem dos 19, 16, 4, 10, 8, 5, 4 e 1 nomes é a do documento 94; só **corrigi a soma** (67). Os nomes não foram reconferidos nas leituras do documento 70, e **não conferi artigo por artigo** que cada nome está no bloco certo; a associação por assunto é minha.
- "Tenho o texto" refere-se ao decreto que você colou em 13/10/2026, **sem** as consolidações posteriores. O **art. 274** também estava nesse decreto (documento 86, seção 14.1); a versão 2 errou ao tratá-lo como faltando.
- Não estimei campos por bloco: o número só sai do desenho; o documento 86 estimava cerca de 100 campos para as 19 entidades novas que ele propunha, ordem de grandeza.
- Os valores do art. 27 são os lidos no documento 86, seção 14.1, a partir do decreto que você colou; **não os conferi de novo contra o texto original nesta versão**, e valem pela lei de hoje (parâmetros com vigência).

# Origem: documento 116

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026 · Versão 1 (26/10/2026).*

## Desenho do B2: Qualificação do Participante perante a CBS — Documento 116

*Primeiro desenho da fila da CBS, na ordem que você escolheu (Q115-1, opção B: o B2 sozinho, depois o B0a). Reli o Anexo A e o documento 70 (seção 3.2), o documento 86 (seção 4, Q70-3), o documento 94 (bloco B2) e conferi no dicionário da revisão 22 as oito entidades vizinhas, para não duplicar o que já existe. Proponho **uma entidade nova com 20 campos**, mais **2 campos novos em entidades existentes**, **1 valor novo em um domínio fechado** e a carga de **dois domínios abertos** (30 tipos de qualificação e 2 critérios do Motor de Regras). É proposta: **nada foi alterado no dicionário**, que segue na revisão 22 até você pedir "consolidar".*

Mlegate · Alberto Beyeler · Outubro de 2026 · Versão 1 (26/10/2026)

**Respostas de 27/10/2026:** **Q116-7 sim** (só o usuário com permissão específica, uma linha em `Cad_Permissao`, cria ou altera a qualificação; a mudança fecha a janela anterior sem apagá-la) e **Q116-8 sim** (qualificação sem comprovante ou vencida: o Motor sugere e o usuário confirma na linha, sem aplicar sozinho e sem bloquear; regra de texto, sem campo novo). **Q116-5 sim** (o valor `cnpj_pessoa_fisica` entra em `Tipo_Inscricao`, o ERP guarda CPF e CNPJ, e a data de início é parâmetro do B0a; +1 valor de enumeração, sem campo novo). **Q116-4 sim**: entra o campo `ID_Natureza_Juridica` (opcional, referência a `Cad_Natureza_Juridica`) em `Cad_Participante_Situacao_Cnpj` (+1 campo e +1 chave estrangeira), e o tipo do ente é lido de `ID_Ente_Federativo`, sem campo novo. As demais perguntas (Q116-1 a Q116-3 e Q116-6) seguem abertas, e a entidade nova do B2 ainda não está aprovada. Nada foi aplicado ao dicionário.

**Suas respostas que valem aqui.** D-N268: a qualificação **tem de ser guardada**. Q94-3: a estrutura é **uma entidade com vigência e tipo em domínio aberto** (o documento 38 registra que você confirmou a estrutura; faltava a lista de campos, que é este documento). Q115-1 = B e Q115-2 = sim: este desenho vem antes do B0a, e os acréscimos do art. 27 vão para o B0a.

## 1. Resumo

- A qualificação é **um fato cadastral do participante que muda no tempo** e decide o enquadramento na CBS: não contribuinte (condomínio, consórcio, SCP, nanoempreendedor, fundos), produtor rural, transportador autônomo, administração pública, entidade de saúde com certificação, ICT, coletor incentivado, profissão do art. 202 e outros. O dicionário hoje não tem onde guardá-la; guarda o regime (Simples, MEI), o porte e a classe comercial.
- Proponho a entidade **`Cad_Participante_Qualificacao_Cbs`** (seção 3), **na janela com vigência**, no mesmo padrão de `Cad_Participante_Porte` e `Cad_Participante_Situacao_Cnpj`: o tipo é um valor do domínio aberto `qualificacao_cbs` em `Cad_Classe_Sistema`, e o Motor de Regras lê a qualificação como critério. **Novo tipo é carga de domínio, não é campo novo.**
- Um participante pode ter **mais de uma qualificação ao mesmo tempo** (por exemplo, sociedade profissional do art. 202 e entidade que opta pelo regime regular); a identidade é participante mais tipo mais vigência.
- A **empresa própria também é participante** (`Cad_Filial.ID_Participante`), então a mesma entidade serve ao emitente e ao cliente ou fornecedor. O participante é único para todo o ERP (não tem `ID_Empresa`), então a qualificação vale para qualquer empresa do grupo que negocie com ele.
- **Quatro itens de lista (seção 5)** ficam fora da entidade: o CNPJ da pessoa física, a natureza jurídica, o `Participa_Pnct` (que **proponho adiar para o B0b**, por depender da LC 225) e os critérios do Motor.
- Nenhuma percentagem nem data da lei vai para código ou para o campo: o limite de 80% de uso residencial, o prazo de 12 meses da opção e a data de 1º/1/2027 do CNPJ da pessoa física são **parâmetros com vigência**, que o B0a desenha. Aqui só se guarda **o que foi medido ou informado para aquele participante**.

## 2. O que o dicionário já tem e não muda

| Entidade | O que guarda | Relação com a qualificação |
|---|---|---|
| `Cad_Participante_Classe` | Papel comercial (cliente, fornecedor, funcionário, transportadora, licenciante, representante, estabelecimento próprio, outro), com vigência | **Fica separada.** Papel comercial não é enquadramento tributário; misturar apaga o histórico (opção B da Q70-3, recusada) |
| `Cad_Participante_Porte` | MEI, ME, EPP ou demais, com vigência | Fica. O MEI é **porte**, não qualificação; o documento 70 já tirava o MEI do tipo de transportador |
| `Cad_Participante_Regime_Ibs_Cbs` | A opção do Simples por semestre (unificado, híbrido, híbrido só CBS) | Fica. **Não confundir** com a `Opcao_Regime_Regular` do art. 25 (consórcio e SCP): aquela é a opção **do não contribuinte** por ser contribuinte |
| `Cad_Participante_Regime_Especifico` | Regime específico de atividade (instituição financeira, plano de saúde, cooperativa e outros) | Fica. Descreve **a atividade**; a qualificação descreve **a condição do sujeito** (o plano de autogestão do art. 25 é qualificação; o plano de saúde que presta serviço é regime específico) |
| `Cad_Participante_Situacao_Cnpj` | Situação cadastral do CNPJ (ativa, suspensa, inapta, baixada, nula), com ajuste manual e vigência | Fica. Ganha 1 campo (seção 5) |
| `Cad_Participante_Inscricao` | Inscrições (estadual, municipal, Suframa, NIRE, CAEPF) | Fica. Ganha 1 valor (seção 5) |
| `Cad_Participante_Deficiencia` | Deficiência da pessoa física, com acesso restrito | Fica. É do benefício na compra de veículo (arts. 226 e 227), que é **fato da operação** e não qualificação |
| `Cad_Documento` | O comprovante em arquivo (GED) | A qualificação aponta para ele |

## 3. A entidade `Cad_Participante_Qualificacao_Cbs`

Módulo proposto: **Contabilidade & Fiscal**, o mesmo de `Cad_Participante_Porte`. Com vigência (`Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia`) e identificador de versão, como as outras janelas do participante.

| # | Campo | Tipo | Para quê |
|---:|---|---|---|
| 1 | `ID_Participante_Qualificacao_Cbs` | identificador | Chave |
| 2 | `ID_Participante_Qualificacao_Cbs_Versao` | identificador da versão | Histórico da janela |
| 3 | `ID_Participante` | referência (`Cad_Participante`), identidade | Quem é qualificado |
| 4 | `ID_Tipo_Qualificacao` | referência (`Cad_Classe_Sistema`, domínio `qualificacao_cbs`), identidade | O tipo (seção 4) |
| 5 | `Indicador_Contribuinte_Cbs` | enumeração {contribuinte_regime_regular, nao_contribuinte, optante_regime_regular}, opcional | A condição na CBS **naquela vigência**; é o que o Motor lê primeiro |
| 6 | `Motivo_Condicao` | enumeração {por_natureza, por_limite_de_receita, por_opcao, por_ato_da_administracao}, opcional | **Por que** está nessa condição (o produtor rural sai de não contribuinte por limite de receita; o consórcio entra por opção) |
| 7 | `Data_Opcao` | data, opcional | Início da opção pelo regime regular |
| 8 | `Data_Renuncia` | data, opcional | Fim da opção (a lei prevê prazo mínimo e renúncia; o prazo é parâmetro do B0a) |
| 9 | `Percentual_Residencial` | número, opcional | Condomínio: percentual de unidades residenciais **apurado** (o limite da lei é parâmetro) |
| 10 | `Teste_Fii_Atendido` | booleano, opcional | FII e Fiagro: resultado do teste da lei para ser não contribuinte |
| 11 | `Registro_Dispensado_Por_Ato` | booleano, opcional | Art. 105, § 8º: a inscrição no CNPJ dispensada por ato |
| 12 | `Numero_Comprovante` | texto, opcional | CEBAS, título habilitante, filiação, registro do ICT, outros números |
| 13 | `ID_Documento_Comprovante` | referência (`Cad_Documento`), opcional | O arquivo do comprovante |
| 14 | `Data_Validade` | data, opcional | Fim da validade do comprovante (o CEBAS vence) |
| 15 | `Fundamento_Legal` | texto, opcional | Artigo ou ato que dá a qualificação |
| 16 | `Origem` | enumeração {informado_pelo_usuario, calculado_pelo_sistema, carga_inicial} | Quem criou a linha: pessoa, o sistema (por exemplo, o limite do produtor rural) ou a carga |
| 17 | `ID_Usuario_Registro` | referência (`Cad_Usuario`), opcional | **Quem registrou**; vazio quando o sistema calculou |
| 18 | `Vigencia_Inicio` | data | Início da janela |
| 19 | `Vigencia_Fim` | data | Fim da janela |
| 20 | `Motivo_Vigencia` | texto, opcional | Por que a janela abriu ou fechou |

**Regras de preenchimento (do desenho, não do dicionário).** Os campos 7 a 11 só se preenchem para os tipos a que se aplicam (seção 4): a opção vale para os tipos que a lei deixa optar, o percentual residencial só para condomínio, o teste só para fundo de investimento. Não é uma restrição de banco: é validação do cadastro, para que um tipo novo possa entrar sem alterar a estrutura.

**Quem altera.** Só o usuário com permissão específica: uma linha em `Cad_Permissao` (módulo "Qualificação do participante", ações visualizar, criar e editar), na carga de perfis, como você decidiu para os tipos de baixa (Q113-10). A mudança de qualificação **nunca apaga** a anterior: fecha a janela e abre outra.

**Qualificação vigente na data do fato.** O Motor lê a qualificação **vigente na data do fato gerador** do documento, e não a de hoje; assim um período fechado reprocessa com a qualificação que valia.

## 4. O domínio aberto `qualificacao_cbs`: 30 tipos iniciais

Juntei as duas listas que as leituras do documento 70 propuseram (a do art. 105 e a da faixa de 200 a 258). **Decisões minhas de unificação**, marcadas porque você ainda não as viu: (a) `produtor_rural` é **um** valor, porque pessoa física ou jurídica já está em `Cad_Participante.Tipo_Pessoa`; (b) `tac` e `transportador_autonomo_pf` são o **mesmo** tipo, chamado `transportador_autonomo_carga`; (c) `plataforma_digital` **sai** da lista (seção 6); (d) `condominio_civil` entra por constar da síntese do art. 25 que fiz no Anexo A, e a leitura do artigo precisa confirmá-lo.

| Grupo | Tipos | Campos que se aplicam além do tipo |
|---|---|---|
| **A. Não contribuinte do art. 25 e sujeitos do art. 105** (12) | entidade_imune_isenta, plano_autogestao, previdencia_complementar_fechada, fundo_investimento, fundo_patrimonial, condominio_edilicio, condominio_civil, nanoempreendedor, consorcio, scp, socio_ostensivo_scp, outro_nao_contribuinte_art25 | Opção e renúncia: consórcio, SCP e os que a lei permitir. Percentual residencial: condomínios. Teste: fundo_investimento. Dispensa de registro: os que o ato listar |
| **B. Produção rural, transporte de carga e coleta** (8) | produtor_rural, produtor_rural_integrado, associacao_cooperativa_produtores_rurais, transportador_autonomo_carga, coletor_incentivado_pf, coletor_incentivado_associacao_cooperativa, entidade_congregadora, rerrefinador_coletor_anp | Motivo da condição (limite de receita no produtor rural); comprovante nos coletores e no rerrefinador |
| **C. Profissão, saúde, ciência, transporte coletivo e outros** (9) | profissional_autonomo_art_202, sociedade_profissional_art_202, entidade_saude_imune_cebas, fabricante_medicamento_tac_cmed, ict_sem_fins_lucrativos, fundacao_apoio_ict, prestador_transporte_coletivo_titulo_habilitante, associacao_clube_desportivo_filiado, sociedade_seguranca_cibernetica_socio_brasileiro | Comprovante e validade (CEBAS, título habilitante, filiação, registro) |
| **D. Administração pública** (1) | administracao_publica_direta_autarquia_fundacao | Nenhum além do tipo; o **tipo do ente** (União, estado, DF, município) vem de outro lugar (seção 5, item 2) |

Os nomes são **códigos** de `Cad_Classe_Sistema` e ganham descrição em português na carga. O nome `fabricante_medicamento_tac_cmed` e os demais da faixa 200 a 258 vêm da leitura do documento 70, e **não reli artigo por artigo** para esta versão; a carga só sai depois de o contador conferir cada tipo com o artigo que o sustenta (seção 8).

## 5. O que fica fora da entidade (e o que entra nas outras)

| # | Onde | O que | Por quê |
|---:|---|---|---|
| 1 | `Cad_Participante_Inscricao.Tipo_Inscricao` | Ganha o valor **`cnpj_pessoa_fisica`** (o número cabe em `Numero_Inscricao`, com vigência) | Art. 105, § 4º-A: a pessoa física contribuinte terá CNPJ próprio, além do CPF, a partir de 1º/1/2027. **A data é parâmetro (B0a)**; o formato do número ainda não saiu, então o ERP guarda os dois |
| 2 | `Cad_Participante_Situacao_Cnpj` | **+1 campo** `ID_Natureza_Juridica` (referência a `Cad_Natureza_Juridica`, opcional) | A compra governamental depende da natureza jurídica do comprador; hoje só a empresa própria (`Cad_Empresa`) a tem. O **tipo do ente** já está em `ID_Ente_Federativo` (`Cad_Ente_Federativo_Responsavel`, com `Tipo_Ente`). O B3 lê os dois |
| 3 | `Cad_Empresa_Perfil_Fiscal` | `Participa_Pnct` (booleano) **adiado para o B0b** | O programa e os selos dependem da LC 225/2026, que ainda não está no Project. Um booleano sem o texto seria chute |
| 4 | `Cad_Classe_Sistema` | Dois valores novos no domínio `campo_criterio_regra`: **`qualificacao_cbs_do_adquirente`** e **`qualificacao_cbs_do_fornecedor`** | É por onde o Motor de Regras lê a qualificação nos dois lados da operação. Carga de domínio, sem campo novo |
| 5 | `Cad_Classe_Sistema.Dominio` | Dois valores novos na lista fechada de domínios: `qualificacao_cbs` (e o de critério é o item 4) | A lista de domínios é uma enumeração; cada domínio novo é um valor |

## 6. O que **não** entra na qualificação

- **`plataforma_digital` e `importador`:** são **papéis comerciais**, e o documento 70 já os propunha como valores de `Cad_Participante_Classe.Classe`. O importador é do B1; a plataforma é do B7. Ficam lá.
- **MEI:** é porte (`Cad_Participante_Porte`).
- **O benefício do veículo (táxi, pessoa com deficiência, TEA):** é um **fato da compra**, com laudo e uso único, proposto pelo documento 70 como entidade da operação. É do B3, não do cadastro do participante.
- **A apuração do limite do produtor rural (R$ 3,6 milhões):** é movimento mensal, entidade do B5 (rural). **Escreve** nesta qualificação (`Origem` = `calculado_pelo_sistema`, `Motivo_Condicao` = `por_limite_de_receita`), mas não mora aqui.
- **O associado da cooperativa:** o `Indicador_Contribuinte_Cbs` do associado **é lido desta qualificação** quando o associado é um participante cadastrado; o B5 decide o que fazer com o associado que só tem documento (`Cad_Cooperativa_Associado.Documento_Associado`).

## 7. Quem lê, e o que isso desbloqueia

| Bloco | O que lê |
|---|---|
| **B0a** | Parâmetros da lei (limite residencial, prazo da opção, data do CNPJ da pessoa física) que esta entidade cita; **esta entidade não os guarda** |
| **B1** (comércio exterior) | Responsável na importação; classe importador |
| **B3** (governo e Zona Franca) | Tipo de ente e natureza jurídica para o redutor da compra governamental e a regra por tipo de ente |
| **B5** (setoriais) | Cooperado e produtor rural; clube desportivo filiado |
| **B4** (financeiro e saúde) | Plano de autogestão, previdência complementar fechada e fundos |
| **Motor de Regras** | Os dois critérios novos, em qualquer regra de CST, cClassTrib ou crédito presumido |

## 8. Efeito, se tudo for aceito

| Item | Efeito |
|---|---|
| Entidades | 922 para **923** (`Cad_Participante_Qualificacao_Cbs`) |
| Campos | 9.998 para **10.019** (20 da entidade + 1 em `Cad_Participante_Situacao_Cnpj`) |
| Chaves estrangeiras | 2.685 para **2.690**: 4 na entidade nova (`ID_Participante`, `ID_Tipo_Qualificacao`, `ID_Documento_Comprovante`, `ID_Usuario_Registro`) e 1 em `Cad_Participante_Situacao_Cnpj` (`ID_Natureza_Juridica`) |
| Domínios | +2 valores em `Cad_Classe_Sistema.Dominio`; carga de **30** tipos e de **2** critérios |
| Valores de enumeração | +1 em `Cad_Participante_Inscricao.Tipo_Inscricao` |
| Decisões | A numerar na consolidação (revisão 23, junto das respostas pendentes) |

## 9. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q116-1** | Aprova os **20 campos** da seção 3? Em especial os valores de `Motivo_Condicao` {por_natureza, por_limite_de_receita, por_opcao, por_ato_da_administracao}, que são **proposta minha** | Sim |
| **Q116-2** | Aprova os **30 tipos iniciais** da seção 4, com as quatro unificações (produtor rural único, `tac` igual a transportador autônomo, `plataforma_digital` fora, `condominio_civil` dentro)? | Sim |
| **Q116-3** | `plataforma_digital` e `importador` ficam em `Cad_Participante_Classe` (B7 e B1), e **não** na qualificação? | Sim |
| **Q116-4** (**respondida em 27/10/2026: sim**) | Acrescentar `ID_Natureza_Juridica` em `Cad_Participante_Situacao_Cnpj` (1 campo) e ler o tipo do ente de `ID_Ente_Federativo`, sem campo novo? | Sim |
| **Q116-5** (**respondida em 27/10/2026: sim**) | O CNPJ da pessoa física entra como valor `cnpj_pessoa_fisica` de `Tipo_Inscricao` (o ERP guarda CPF e CNPJ), com a data de início como **parâmetro do B0a**? | Sim |
| **Q116-6** | `Participa_Pnct` espera o B0b (LC 225)? | Sim |
| **Q116-7** (**respondida em 27/10/2026: sim**) | Só o usuário com permissão específica cria ou altera a qualificação (linha em `Cad_Permissao`), e a mudança fecha a janela anterior, sem apagar? | Sim |
| **Q116-8** (**respondida em 27/10/2026: sim**) | Se o tipo exige comprovante (CEBAS, título habilitante, filiação) e a linha está **sem comprovante ou vencida**, o Motor **sugere e o usuário confirma na linha** (como na lista legal, Q70-4), em vez de aplicar sozinho ou de bloquear? | Sugerir e confirmar |

**Para o contador (não bloqueia a aprovação dos campos):** conferir cada um dos 30 tipos com o artigo que o sustenta; confirmar se `condominio_civil` é qualificação do art. 25; e dizer se a condição `optante_regime_regular` vale para algum tipo além de consórcio e SCP.

## 10. Limites

- Os **30 tipos** e os **campos 5 a 11** vêm das leituras do documento 70 (Anexo A, linhas 45 e 118, entidade E1) e do documento 86 (seção 4); **não reli os artigos** do decreto para esta versão, e a associação de campo a tipo na seção 4 é minha.
- Os valores de `Motivo_Condicao` e a regra "o campo só se preenche para tal tipo" são **proposta nova**, não estão nos documentos anteriores.
- Não desenhei a **tela** nem a integração com a consulta à Receita (que traz natureza jurídica e situação do CNPJ); a qualificação **não vem** da consulta, é cadastro do ERP.
- A LC 225/2026, o Decreto 13.133/2026 e os Anexos I a XV da LC 214 **não estão** no Project; o B2 não depende deles, mas a carga de tipos pode ganhar valores quando chegarem.
- Contagens de campos e de chaves são do **cálculo sobre a revisão 22** e só valem depois da consolidação.

# Origem: documento 137

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Outubro de 2026.*

## Anexos I a XV da LC 214 na versão da LC 227/2026 e o Decreto 13.075/2026 — Documento 137

> **Documento sobre o que você enviou em 29/10/2026: o PDF “LC 214/2025 sumarizada” (versão com a LC 227/2026), o link do site dos anexos e o texto do Decreto 13.075/2026.** **Nada foi aplicado ao dicionário.** O dicionário continua na **revisão 25** (932 entidades e 10.130 campos). O documento **não cria campo nem entidade**: a carga usa a `Cad_Lista_Legal_Item` do documento 90 (D-N269). As perguntas Q137-1 a Q137-6 (seção 8) esperam a sua resposta.

*Fontes: PDF “LC-214-2025-sumarizada-15-jan-26” (272 páginas), página* `leicomplementar214.com.br/anexos_lc_214_2025.html` *(lida no navegador do aplicativo), texto do Decreto 13.075/2026 que você colou, documentos 85, 86, 90, 38 e 14. As leituras são minhas e **não foram conferidas** com o Diário Oficial nem com o contador.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Os Anexos I a XV vieram, e fecham a pendência “Anexos I a XV da LC 214” (Q70-4, Q70-13 e Q94-7).** O PDF traz os 15 anexos na redação com a LC 227/2026. Extraí **476 linhas** de 14 anexos (o XIV está revogado) para a carga provisória da `Cad_Lista_Legal_Item`. O arquivo CSV acompanha este documento e entra no dicionário só depois da sua resposta à Q137-1.
- **O Anexo XIV (medicamentos, alíquota zero) foi revogado pela LC 227/2026.** O art. 146 passou a dizer que a alíquota zero vale para medicamentos registrados na Anvisa **conforme a indicação** (doenças raras, negligenciadas, oncologia, diabetes, HIV/aids e outras IST, cardiovasculares, Farmácia Popular) e para certas compras (órgãos públicos, entidades de saúde com Cebas, soros e vacinas); a lista sai por **ato conjunto do Ministério da Fazenda e do CGIBS, a cada 120 dias**. O site que você mandou ainda mostra o Anexo XIV com 383 itens: **está desatualizado e não serve como fonte** (seção 6).
- **A LC 227 mexeu em pelo menos 100 artigos da LC 214** (516 marcas “Redação dada pela Lei Complementar nº 227, de 2026” no PDF). O desenho do dicionário foi feito sobre a LC 214 e o Decreto 12.955; **a conferência do que a LC 227 mudou era só parcial** (os documentos 61 e 65 e o texto de 18/10 já usavam trechos dela). Proponho um documento de conferência completa (Q137-4, respondida “sim”; resultado no documento 138).
- **O Decreto 13.075/2026 confirma o que o dicionário já assume** sobre o CNPJ da pessoa física (01/01/2027) e **estende a mesma data à obrigação de emitir documento fiscal** (art. 115, § 3º): não só a locação (seção 7).

## 2. O que chegou e de onde vem

| Fonte                            | O que é                                                                                                                                                                                                                    | Como tratei                                                                                        |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| PDF “LC-214-2025-sumarizada”     | LC 214 consolidada, 272 páginas, com as marcas de revogação e de redação da LC 227/2026. O cabeçalho diz “atualizada 15/01/**2025** (com modificações da LC 227, de 13/01/2026)”: o ano 2025 só pode ser erro de digitação | **Fonte principal.** Não é o texto do Diário Oficial nem o do Planalto; a carga entra provisória   |
| Site `leicomplementar214.com.br` | Página privada, “última modificação 17/03/2026” segundo o navegador, que lista os anexos e aponta para o Planalto como fonte; cada anexo é um PDF separado (não baixei nenhum)                                             | **Só conferência.** As contagens batem com o PDF para os 14 anexos; o Anexo XIV está desatualizado |
| Texto do Decreto 13.075/2026     | Altera o Decreto 12.955/2026 (a regulamentação da CBS); traz o aviso “este texto não substitui o publicado no DOU de 22.7.2026”                                                                                            | Seção 7                                                                                            |

## 3. Como extraí

O PDF é uma página de internet impressa. A tabela de cada anexo tem as bordas desenhadas, então li as linhas pela **geometria**: cada linha da tabela é um retângulo, e o texto de cada coluna cai dentro dele. Isso evita o erro comum do texto corrido, em que o número do item aparece no meio da descrição ou depois dela. Separei três colunas quando o anexo tem código (NBS ou NCM/SH) e duas quando o código vem dentro da descrição (anexos I, VII, VIII e XV).

**Conferência feita:** (a) o número de linhas de cada anexo bate com o da página do site (os 14 anexos; no XII a página tem duas linhas em branco a mais, e a lista de itens é a mesma); (b) a numeração é contínua em todos (1 a 26, 1 a 9 e assim por diante, e 1.1 a 1.14 e 2.1 a 2.30 no Anexo XI); (c) olhei por amostra 15 linhas difíceis (códigos em duas linhas, item que atravessa a página, “Capítulo 31”). **Não conferi uma a uma as 476 linhas** com o Diário Oficial.

## 4. O que saiu, anexo por anexo

| Anexo     | Assunto                                                                   | Redução                       | Linhas                      | Coluna de código    |
|-----------|---------------------------------------------------------------------------|-------------------------------|-----------------------------|---------------------|
| I         | Alimentos da cesta                                                        | alíquota zero                 | 26                          | NCM/SH na descrição |
| II        | Serviços de educação                                                      | 60%                           | 9                           | NBS                 |
| III       | Serviços de saúde                                                         | 60%                           | 30                          | NBS                 |
| IV        | Dispositivos médicos                                                      | 60%                           | 105                         | NCM/SH              |
| V         | Dispositivos de acessibilidade (veículos, deficiência visual e auditiva)  | 60%                           | 29 (3 grupos e 26 subitens) | NCM/SH              |
| VI        | Nutrição enteral e parenteral e fórmulas para erros inatos                | 60%                           | 81                          | NCM/SH              |
| VII       | Alimentos                                                                 | 60%                           | 17                          | NCM/SH na descrição |
| VIII      | Higiene pessoal e limpeza de baixa renda                                  | 60%                           | 7                           | NCM/SH na descrição |
| IX        | Insumos agropecuários e aquícolas                                         | 60%                           | 35                          | NBS ou NCM/SH       |
| X         | Produções artísticas, culturais, de eventos, jornalísticas e audiovisuais | 60%                           | 57                          | NBS ou NCM          |
| XI        | Soberania, segurança nacional, da informação e cibernética                | 60%                           | 46 (2 grupos e 44 subitens) | NBS ou NCM/SH       |
| XII       | Dispositivos médicos                                                      | alíquota zero                 | 20 (17 itens e 3 subitens)  | NCM/SH              |
| XIII      | Dispositivos de acessibilidade                                            | alíquota zero                 | 8 (6 itens e 2 subitens)    | NCM/SH              |
| XIV       | Medicamentos                                                              | **revogado pela LC 227/2026** | 0                           | —                   |
| XV        | Hortícolas, frutas e ovos                                                 | redução de 100%               | 6                           | NCM/SH na descrição |
| **Total** |                                                                           |                               | **476**                     |                     |

Os valores de redução vêm do título de cada anexo e são **parâmetros com vigência** (a alíquota ligada pelo `ID_Aliquota`), não ficam gravados no item.

## 5. O que a carga tem de diferente do esperado

## 1. **Linhas de grupo sem código.** Sete linhas são títulos de grupo, com subitens que carregam o código (V 1, 2 e 3; XI 1 e 2; XII 1; XIII 2). Entram com `Grupo_Item` e sem NCM, e o motor não as usa para enquadrar. 2. **Itens vetados e itens sem classificação.** O Anexo XI tem quatro linhas com “(VETADO)” (1.4, 1.5, 1.8 e 1.9); duas ainda mostram NCM e as outras duas dizem “pendente de classificação”. Entram marcadas como `Vetado = sim` e **fora** do enquadramento. Mais cinco itens do XI (1.6, 1.7, 1.10, 1.11 e 1.12) não vetados trazem **“pendente de classificação” no lugar do código**: entram sem NBS, com pendência, e o motor não os encontra até a lei trazer o código. 3. **Linhas sem código no texto da lei.** O item 9 do Anexo II (educação especial), os itens 49 a 54 do Anexo X (obras teatrais) e o item 34 do Anexo IX (melhoramento genético) não têm NBS na lei (a página do site também não traz). Entram sem código e com pendência para o contador: sem NBS o motor não os encontra. 4. **Códigos fora do padrão.** O item 26 do Anexo I diz “NCM 2106.9090” (sem o ponto); a NBS do item 29 do Anexo III vem com um dígito a menos (1.2301.99.0); a do item 1 do Anexo II é “1.2201.1” (nível mais curto). Guardo como publicado, com marca de revisão. 5. **Anexos I, VII, VIII e XV: o código está dentro da frase.** Extraí por padrão **cerca de 180 códigos** das descrições (inclusive os que aparecem depois de “exceto”). A extração é automática: as cláusulas “exceto” dos itens 19 e 20 do Anexo I e as que dizem “capítulo” (item 15 do VII e item 4 do XV, sem código numérico) **precisam de leitura sua ou do contador** antes de virarem linha por NCM (Q137-2). 6. **Os códigos de dois valores na mesma linha** (por exemplo, NCM 9022.13, 9022.14 e 9022.19 no item 7 do XII) viram um item por código, com o mesmo texto de origem.

## 6. O Anexo XIV revogado e o art. 146

O texto do PDF diz, no art. 146 (redação da LC 227/2026): alíquota zero para medicamentos registrados na Anvisa **destinados, conforme o registro, a** doenças raras, doenças negligenciadas, oncologia, diabetes, HIV/aids e outras IST, doenças cardiovasculares ou ao Programa Farmácia Popular; também para medicamentos adquiridos por órgãos da administração pública direta, autarquias e fundações, por entidades de saúde imunes com Cebas (prestação de serviço ao SUS) e para os classificados como **soros ou vacinas**; as composições do Anexo VI entram quando adquiridas por esses órgãos e entidades (§ 2º). O § 3º manda divulgar, por ato conjunto, **a cada 120 dias**, a lista dos medicamentos com alíquota zero; o § 4º prevê inclusão temporária em emergência de saúde pública.

**O que isso muda no dicionário.** O enquadramento do medicamento **deixou de ser uma lista fixa de NCM** e passou a depender de três coisas: da indicação do registro sanitário, de quem compra e de uma lista que muda a cada 120 dias. O projeto não tem nenhum desenho para isso (procurei no Projeto e só achei a referência ao art. 144 dos dispositivos médicos). A estrutura certa já existe: lista legal com **domínio aberto de tipo de lista**, vigência por versão e destinação (a `Cad_Destinacao` da D-N278). Falta o dado do produto (registro na Anvisa e indicação) e o adquirente qualificado, que são campos de cadastro e de operação. **Não desenhei** os campos: fica para depois da sua resposta à Q137-3.

## 7. O Decreto 13.075/2026

O texto que você colou altera o Decreto 12.955/2026. O que li:

| Dispositivo                 | O que diz                                                                                                                                                                                    | Relação com o projeto                                                                                                                                                                                                                          |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Art. 105, § 4º-A            | A inscrição no CNPJ passa a ser obrigatória a partir de **01/01/2027** para a pessoa física contribuinte ou responsável tributário e para o produtor rural pessoa física do art. 239, I e II | Confirma a data da D-N264, do documento 85 (seção 2.2) e do `cnpj_pessoa_fisica` em `Cad_Participante_Inscricao.Tipo_Inscricao` (D-N393). O parâmetro B0a recebe **2027-01-01**, com fonte “Decreto 13.075/2026, alterando o art. 105, § 4º-A” |
| Art. 115, § 3º              | A obrigação de emitir documentos fiscais vale a partir de **01/01/2027** para as mesmas pessoas                                                                                              | **Novo.** O dicionário só usava essa data para a locação da pessoa física (D-N264); o texto a estende a toda pessoa física contribuinte e ao produtor rural do art. 239                                                                        |
| Art. 619, II, alíneas d a g | Acrescenta os arts. 531 e 539, o art. 105, § 3º, VI, “b” e “d”, e o art. 115, caput, VI, “b” e “c”                                                                                           | **Não sei o que o inciso II do art. 619 determina:** o texto do art. 619 do Decreto 12.955 não veio com o decreto de alteração. Provavelmente fixa a entrada em vigor desses dispositivos, mas **é leitura minha, sem prova**                  |

**O que o texto não resolve.** Não diz quem é o produtor rural do art. 239, I e II (preciso do texto desse artigo); não conferi o texto com o Diário Oficial de 22/07/2026; e a pendência “confirmação da consolidação com o Decreto 13.075” (Q94-7 e Q70-13) **continua em parte**: o decreto que você colou é a alteração, e o Decreto 12.955 consolidado com ela ainda não existe no Projeto.

## 8. Perguntas

| Id     | Pergunta                                                                                                                                                                                                                                                                                             | Recomendação                                                                                                    |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Q137-1 | Posso carregar as **476 linhas** do CSV na `Cad_Lista_Legal_Item` como carga provisória (`Situacao_Dado = provisorio`, fonte “LC 214, Anexo N, item X, versão LC 227/2026”)?                                                                                                                         | Sim. O arquivo vai para a carga e o contador valida depois                                                      |
| Q137-2 | Nos anexos I, VII, VIII e XV (código dentro da frase), carrego **um item por NCM extraído**, com a frase completa em `Restricao_Tecnica` e as cláusulas “exceto” como linhas `Eh_Excecao`, tudo provisório? Ou prefere uma linha por item do anexo, com a lista de NCM em texto, até o contador ler? | Um item por NCM, provisório, com a lista de “exceto” listada para o contador                                    |
| Q137-3 | Desenho o enquadramento de **medicamentos do art. 146** (lista por ato conjunto a cada 120 dias, indicação do registro, comprador qualificado) em um documento próprio? Até lá, o ERP trata medicamento como **sem enquadramento automático**, com aviso                                             | Sim, documento próprio depois da conferência da LC 227                                                          |
| Q137-4 | Faço a **conferência da LC 227/2026** (pelo menos 100 artigos da LC 214 alterados) contra as decisões D-N que citam esses artigos, em um documento próprio?                                                                                                                                          | Sim: é o risco maior que apareceu hoje (respondida “sim”; documento 138)                                        |
| Q137-5 | Extraio também os **Anexos XVI** (limite inferior da alíquota própria, por ano) e **XVII** (Imposto Seletivo) do mesmo PDF, para a `Cad_Lista_Legal_Item` (IS) e para os parâmetros da D-N295? Os anexos XVIII a XXIII (Simples e MEI) já foram conferidos no documento 136 só no que toca ao MEI    | Sim, o XVII fecha uma pendência do IS                                                                           |
| Q137-6 | O **art. 115, § 3º** (emissão de documento fiscal a partir de 01/01/2027 para a pessoa física contribuinte e o produtor rural do art. 239) vira parâmetro com vigência **separado da locação**, para o ERP exigir o documento nessas operações?                                                      | Sim, como parâmetro com vigência e carga provisória; preciso do texto do art. 239 para definir o produtor rural |

## 9. Limites

- O PDF é um texto **sumarizado**, não o do Diário Oficial; tratei a carga como provisória.
- A extração é automática; amostrei, mas não conferi as 476 linhas.
- O site dos anexos (`leicomplementar214.com.br`) é privado e mostrou o Anexo XIV antigo: usei só para contagem.
- Do Decreto 13.075 li só o texto que você colou (art. 105, § 4º-A, art. 115, § 3º e art. 619, II, d a g); não li o Decreto 12.955 consolidado.
- A LC 227/2026 altera muito mais do que os anexos: **nesta data eu só havia conferido alguns artigos** (documentos 61 e 65, texto de 18/10) contra o dicionário; a conferência completa é a Q137-4, respondida “sim” e entregue no documento 138.

# Origem: documento 138

*Título original, texto inteiro e sem alteração (os títulos descem um nível). O «# Sumário» vazio do início (resto da conversão do Word) foi retirado. Data da origem (linha de autoria): Outubro de 2026.*

## Conferência da LC 227/2026, respostas às Q137 e Q116 e medicamentos do art. 146 — Documento 138

> **Registra as suas respostas** às Q137-1 a Q137-6 (“Sim para todas”), às Q116-1, Q116-2, Q116-3 e Q116-6 (“Sim para todos os itens”) e à Q136-1 (planilha do leiaute 11 enviada), e entrega o que a Q137-4 e a Q137-3 pediram: a **conferência da LC 227/2026** contra o dicionário e a **proposta de desenho dos medicamentos do art. 146**. **Nada foi aplicado ao dicionário**: continua na **revisão 25** (932 entidades e 10.130 campos). O que você aprovou entra na revisão 26 no próximo “consolidar”. Este documento **não cria campo nem entidade**; a seção 6 só propõe.

*Fontes: o PDF “LC 214/2025 sumarizada” de 15/01/2026 (LC 214 com a LC 227/2026), o corpus do projeto (documentos 10, 14, 36, 55, 60, 61, 65, 67, 70, 86, 90, 94, 95, 115, 116, 133 e 137) e o CSV anexo* `conferencia_lc227_por_artigo.csv`*. Só existe o **texto novo**: o que a LC 227 mudou vem das marcas “Redação dada”, “Incluído” e “Revogado” do PDF. **O texto anterior não estava disponível** e não foi presumido.*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **As respostas estão registradas (D-N404).** As Q137-1 a Q137-6 e as Q116-1, Q116-2, Q116-3 e Q116-6 saíram das perguntas abertas do documento 38 e foram para a seção 0 (respondido, ainda não aplicado). **Você tinha razão em cobrar: eu não as havia tirado.**
- **Correção minha.** O documento 137 e a D-N403 diziam que “ninguém conferiu o que a LC 227 mudou”. Isso estava **errado**: os documentos 61 e 65 (créditos de PIS/Cofins e estoque de abertura) e o texto de 18/10 (locação, arts. 485 em diante) já usaram trechos da LC 227. A conferência era **parcial**, não inexistente. Corrigi o documento 137 e a D-N403.
- **Conferência feita (primeira passada completa):** **131 artigos** da LC 214 com marca da LC 227, cada um comparado ao corpus. Resultado: **11 ALTO**, **30 MÉDIO**, **43 SEM DESENHO** (assuntos que o projeto ainda não desenhou) e **47 BAIXO**. A tabela completa, artigo por artigo, está no CSV anexo.
- **Os três achados que mais pesam:** o **art. 293** (SAF/TEF: 1% de CBS e 1% de IBS, **sem escalonamento por ano**, contradiz o que o documento 70 leu no decreto); o **art. 280** (alimentação e bebida da hotelaria segue o regime de bares e restaurantes, contradiz o documento 10, seção 7) e o **art. 33** (split simplificado **não dá crédito** ao adquirente, contradiz a descrição do documento 10, seção 10).
- **Medicamentos (Q137-3):** o enquadramento deixou de ser lista fixa por NCM (Anexo XIV revogado). A proposta (seção 6) usa a `Cad_Lista_Legal_Item` já desenhada, com **3 campos novos** e a regra “exatamente um entre NCM, NBS e registro da Anvisa”.

## 2. Respostas registradas (D-N404)

| Itens  | Sua resposta     | Leitura e efeito                                                                                                                                                                                                                                            |
|--------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Q137-1 | Sim              | Carga provisória das 476 linhas dos Anexos I a XV na `Cad_Lista_Legal_Item`, fonte “LC 214, Anexo N, item X, versão LC 227/2026”; o contador valida depois. O Anexo XIV não entra (revogado)                                                                |
| Q137-2 | Sim              | Um item por NCM extraído nos anexos I, VII, VIII e XV, com a frase em `Restricao_Tecnica` e as cláusulas “exceto” como `Eh_Excecao` (CSV por código, 683 linhas)                                                                                            |
| Q137-3 | Sim              | Desenho dos medicamentos em documento próprio: seção 6                                                                                                                                                                                                      |
| Q137-4 | Sim              | Conferência da LC 227: seções 3 a 5                                                                                                                                                                                                                         |
| Q137-5 | Sim              | Anexo XVI (49 anos, 2029 a 2077) e Anexo XVII (25 linhas) extraídos em CSV provisório; o XVII fecha a pendência do Imposto Seletivo (D-N295) quando o contador validar                                                                                      |
| Q137-6 | Sim              | O art. 115, § 3º do Decreto 12.955 (emitir documento fiscal desde 01/01/2027, pessoa física contribuinte e produtor rural do art. 239, I e II) vira parâmetro com vigência, separado da locação, provisório. **Falta o texto do art. 239**; entra com o B0a |
| Q116-1 | Sim              | Os **20 campos** de `Cad_Participante_Qualificacao_Cbs`, com `Motivo_Condicao` {por_natureza, por_limite_de_receita, por_opcao, por_ato_da_administracao}                                                                                                   |
| Q116-2 | Sim              | Os **30 tipos iniciais**, com as quatro unificações (produtor rural único, `tac` igual a transportador autônomo, `plataforma_digital` fora, `condominio_civil` dentro)                                                                                      |
| Q116-3 | Sim              | `plataforma_digital` e `importador` ficam em `Cad_Participante_Classe` (B7 e B1)                                                                                                                                                                            |
| Q116-6 | Sim              | `Participa_Pnct` espera o B0b (LC 225)                                                                                                                                                                                                                      |
| Q136-1 | Planilha enviada | Resultado no documento 139                                                                                                                                                                                                                                  |

**Atenção (art. 26):** a conferência da seção 4 achou pontos no desenho do B2 que você **já aprovou** (Q116-1 a Q116-3). Não reabri nada: a Q138-5 pergunta se ajusto antes da revisão 26.

## 3. Como foi feita e limites

- **Método.** Do PDF extraí o texto de cada artigo com marca da LC 227 (134 blocos; 131 arquivos de artigo utilizáveis) e cinco leituras paralelas compararam cada artigo ao corpus (grep por número do artigo, por tema e por decisão D-N). **Reconferi eu mesmo no texto do PDF** oito dos onze artigos de impacto ALTO da seção 4: arts. 33, 81-A, 95, 146, 168, 280, 293 e 450. Os arts. 5º, 26 e 57 estão **só como lidos pela conferência**, sem a minha releitura.
- **Numeração.** Os documentos 70, 86, 90, 94 e 115 citam os artigos do **Decreto 12.955**, que têm número diferente dos da LC 214. O casamento foi **por conteúdo** e vem marcado nas colunas “Onde o projeto trata” do CSV. É inferência minha.
- **Extração falha.** Alguns arquivos vieram trocados ou truncados e **não permitem conclusão**: art. 6º (só dentro do arquivo do art. 12; o inciso XII, contribuições associativas, foi alterado), art. 12, art. 14 (é nota do CTN), art. 22 (alíneas faltam), art. 28 (é nota da Lei 5.764), art. 41, art. 59, art. 60, art. 195, art. 243 (conteúdo é o art. 5º, §§ 9º e 10) e art. 271 (conteúdo é o art. 7º-A). **Reextrair** é a Q138-7.
- **Sem texto anterior.** Não sei dizer, nos artigos em que só o caput tem “Redação dada”, **qual trecho mudou**.
- **Não conferi** o Decreto 13.075 contra os artigos que ele pode ter mexido (arts. 424 e 425 do decreto, TEF).

## 4. Os 11 achados de impacto ALTO

| Art.                            | O que a LC 227 trouxe                                                                                                                                                                                                                                                                          | Onde o projeto trata                                                                                                                                                                                                                     | O que não bate                                                                                                                                                                                                                                          |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **293** (SAF, TEF)              | § 4º, II e III: **CBS 1%** e **IBS 1%** (metade estadual e metade municipal), **sem escalonamento por ano**; §§ 3º, 4º, I e 7º sem marca                                                                                                                                                       | Documento 70 leu no decreto CBS de 0,9% em 2027 e 2028 e o IBS por ano, deixou 2029 a 2032 em branco; `Cad_Regime_Tef_Parametro` proposta (B5)                                                                                           | O texto da LC fecha a lacuna de 2029 a 2032 e **contradiz o escalonamento** do documento 70. Risco de **parâmetro**, não de campo (nada aplicado)                                                                                                       |
| **280** (hotelaria, parques)    | Parágrafo único: a alimentação e a bebida dos estabelecimentos da seção **seguem o regime de bares e restaurantes**                                                                                                                                                                            | Documento 10, seção 7: café da manhã, frigobar e lavanderia entram no pacote da diária com a alíquota reduzida de hotelaria. O documento 70 já tinha lido isso no decreto e **não ajustou o 10**                                         | O documento 10 diz o contrário. Rever a regra de nota por item, o `cClassTrib` de alimentos e bebidas e o crédito. O regime de bares e restaurantes **também não está desenhado** (B5)                                                                  |
| **33** (split simplificado)     | Opcional; originar a transação **sem identificar** IBS e CBS equivale a optar pelo simplificado (§ 2º-A); § 7º, II: o simplificado **não gera crédito** ao adquirente regular pelo valor segregado                                                                                             | Documento 10, seção 10: “esses R\$ 100 viram crédito de IBS/CBS para a Mlegate” sempre que o banco segrega; `Modalidade_Extincao_Debito` {split_payment, rad, pcont} não distingue padrão de simplificado. Split adiado (D-N282, D-N391) | O **texto** do documento 10 contradiz a lei. Corrigir o texto agora, sem campo; o campo só quando o split voltar (janeiro de 2028)                                                                                                                      |
| **146** (medicamentos)          | Caput e §§ 1º a 4º novos: alíquota zero por **indicação do registro** na Anvisa, comprador qualificado, soros e vacinas, lista por **ato conjunto a cada 120 dias**, inclusão em emergência                                                                                                    | Documento 137: Anexo XIV revogado; `Cad_Lista_Legal_Item` por NCM (D-N269) não basta; `Medicamento_Registro_Anvisa` só no item da nota                                                                                                   | Seção 6                                                                                                                                                                                                                                                 |
| **81-A** (exportação, incluído) | Sem comprovação em **180 dias** da emissão do documento fiscal, a operação é onerosa e exigem-se **CBS e IBS**, com acréscimos; o regulamento pode ampliar o prazo                                                                                                                             | Documento 70 propôs `Mov_Exportacao_Comprovacao` com prazo de 180 dias parametrizado, mas só com `ID_Debito_Cbs`. B1 sem desenho                                                                                                         | A proposta fala só de CBS; a lei manda **CBS e IBS**. O prazo segue como parâmetro com vigência                                                                                                                                                         |
| **95** (plataformas)            | § 13: a plataforma pode optar, com anuência do fornecedor, por ser **substituta tributária**; § 14 (acréscimos só ao fornecedor se emite o documento em 30 dias e paga); § 15 (alíquota de referência provisória com acerto); §§ 8º e 9º revogados                                             | Documento 70 propôs `Cad_Participante_Plataforma_Fornecedor` com três valores de responsabilidade; B7 (marketplace “previsto”, D-N342, D-N391)                                                                                           | Os três valores **não cobrem** a substituição tributária da plataforma nem a alíquota provisória. O § 7º depende de “split possível”, que está adiado                                                                                                   |
| **168** (crédito presumido)     | § 6º: os percentuais podem ser diferenciados por **bem ou serviço**, **nível de receita anual** e **tipologia de produtor rural**                                                                                                                                                              | `Cad_Credito_Presumido_Categoria` (D-N280, D-N281, D-N334): **um coeficiente por categoria e por ano** (já aplicada ao dicionário)                                                                                                       | A chave “categoria + ano” não comporta as três dimensões. Pode pedir dimensões novas. Depende de o regulamento definir as categorias                                                                                                                    |
| **450** (ZFM)                   | § 6º: o crédito presumido de IBS é calculado sobre o **saldo devedor do período**, aplicado a cada débito extinto, com ordem de apuração; o saldo a recuperar volta à indústria em **3 dias úteis**                                                                                            | Documento 10, seção 9: `Mov_Credito_Presumido_Zfm` nasce **por linha de nota de saída**, com percentual de 55% a 100% (D-N197, D-N147)                                                                                                   | O desenho calcula por nota; a lei calcula por saldo e por débito extinto. Sem “3 dias úteis” nem ordem no corpus. Leitura minha: os incisos III a V do art. 27 são as formas de extinção do débito (não li o art. 27)                                   |
| **5º** (operação equiparada)    | Inciso I: fornecimento **não oneroso ou a valor inferior ao de mercado**; alínea b (bem ou serviço **produzido ou prestado** pelo contribuinte a sócios, administradores, empregados e parentes); § 8º: exceção para o uso **preponderante na atividade** (critérios do art. 57, § 3º, IV e V) | D-N285 a D-N290 (aplicados na revisão 19): `Cad_Regra_Operacao_Equiparada_Cbs`, `Tipo_Onerosidade` {oneroso, nao_oneroso, equiparado}, `Regra_Fornecimento_Gratuito_Cbs`                                                                 | Nenhum nomeia **“abaixo do mercado”**; a exceção do § 8º não tem condição; a D-N290 fala de “sem vínculo de parentesco” e a lei lista **parentes até o 3º grau**                                                                                        |
| **57** (uso e consumo pessoal)  | Alínea g incluída; inciso II inclui “valor inferior ao de mercado”; § 3º, IV, f e h (plano de saúde; vale-transporte, refeição e alimentação); §§ 4º, 6º e 7º **revogados**; § 9º (exclusão da base na alienação de bem sem crédito)                                                           | D-N166 e documento 65 (estoque de abertura segue o art. 57 “com as alterações da LC 227”); fila B0a-3                                                                                                                                    | O parâmetro de classificação prometido **não está detalhado**; a alínea g e o inciso II **ampliam** a inelegibilidade do estoque                                                                                                                        |
| **26** (fundos)                 | Inciso V e §§ 5º-A a 10: quem **não é** contribuinte (FII e Fiagro com condições), quem **é** (FIDC e fundos que liquidam recebíveis), opção **irretratável** do FII/Fiagro pelo regime regular, nanoempreendedor                                                                              | Documento 116 (B2): `Cad_Participante_Qualificacao_Cbs`, **já aprovada por você mas ainda não aplicada**, com `Teste_Fii_Atendido` e `Data_Renuncia`                                                                                     | Um booleano não representa as quatro condições do § 5º-A; `Data_Renuncia` **não vale** para FII/Fiagro (opção irretratável); falta tipo para fundo que liquida recebíveis e fundo contribuinte; a regra de 25% do nanoempreendedor é cálculo, não campo |

## 5. Os demais

- **MÉDIO (30):** arts. 10, 11, 16, 29, 31, 32, 47, 64, 80, 89, 106, 126, 142, 172, 182, 183, 192, 195, 197, 243, 253, 330, 348, 408, 422, 471-C, 472, 473, 517 e 544. Podem mudar o desenho e precisam de leitura sua ou do contador. **Quatro merecem destaque:** o **art. 10** (fato gerador em operação continuada: a primeira entre exigibilidade e pagamento), o **art. 11** (local da operação não onerosa e da aquisição centralizada), o **art. 16** (a redução de alíquota é aplicada sobre a alíquota de **cada ente**, com ressalva para alíquota nacionalmente uniforme, consistente com a D-N199) e o **art. 253** (locação por até 90 dias: as operações entram nos limites do art. 251 e a pessoa física que os atende é contribuinte do regime regular).
- **SEM DESENHO (43):** assuntos que o projeto ainda não desenhou e que a LC 227 já alterou, entre eles a ordem de aplicação e cumulação (art. 7º-A), a consulta tributária (323-A a 323-E), o contencioso (323-G e 323-L), o PNCT (471-A a 471-F: o programa é o gancho que você deixou, D-N390, mas o 471-D e o 471-E trazem as penalidades do prestador de pagamento no split e o 471-F os prazos de impugnação), o regime de **multas** (341-B a 341-H: a UPF de R\$ 200,00, multa de ofício de 75%, 100% e 150%, 22 multas por obrigação acessória e reduções de 20% a 60%, com a regra de “bons antecedentes fiscais” no 341-H, § 1º), serviços financeiros (231: importação com alíquota zero; 233: IBS mais CBS de 10,85% em 2027 e 2028 a 12,50% em 2033) e plano de saúde (238). Quando cada desenho for escrito, **o texto da LC 227 deve ser a fonte**, e não o decreto lido no documento 70.
- **BAIXO (47):** sem efeito claro nos campos.
- **Ligações entre os achados:** os arts. 5º, 57 e 12 (base de cálculo) formam um bloco só (operação equiparada, uso e consumo e base), e os arts. 33, 95, 31 e 32 (split) dependem da volta do split (D-N282).

## 6. Medicamentos do art. 146: proposta de desenho (Q137-3)

**O que mudou.** O Anexo XIV (lista fixa de NCM) está **revogado**. O art. 146 passou a dar alíquota zero para medicamentos **registrados na Anvisa conforme a indicação do registro**: doenças raras, negligenciadas, oncologia, diabetes, HIV/aids e outras IST, cardiovasculares e Farmácia Popular. O § 1º estende a alíquota zero a medicamentos **comprados por órgãos públicos ou por entidades de saúde imunes com Cebas** e aos **soros e vacinas**. O § 2º estende a composições de nutrição enteral e parenteral e às fórmulas do Anexo VI quando comprados por esses mesmos compradores. O § 3º manda um **ato conjunto do Ministério da Fazenda e do CGIBS publicar a lista a cada 120 dias**. O § 4º permite incluir itens **durante** uma emergência de saúde pública, só enquanto ela durar.

**Por que a** `Cad_Lista_Legal_Item` **atual não basta.** Ela identifica o item por **NCM ou NBS** (exatamente um dos dois). O medicamento do art. 146 é identificado pelo **registro na Anvisa**, e a alíquota depende de **dois dados que o item da lista não guarda**: a indicação do registro e a qualificação do comprador.

**Proposta mínima (nenhuma entidade nova):**

| Mudança                                                                                                                            | Descrição                                                                                                                                                    |
|------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Lista_Legal_Item` · regra de identidade                                                                                       | “Exatamente um entre NCM, NBS e registro da Anvisa” (hoje: um entre NCM e NBS)                                                                               |
| `Codigo_Registro_Anvisa` *(novo, código até 13, opcional)*                                                                         | Registro do medicamento na Anvisa; o dicionário já tem `Medicamento_Registro_Anvisa` no item da nota (documentos 03 e 05), que é o campo que o Motor compara |
| `ID_Indicacao_Registro` *(novo, referência a* `Cad_Classe_Sistema`*, domínio aberto* `indicacao_registro_medicamento`*, opcional)* | Valores iniciais: doencas_raras, doencas_negligenciadas, oncologia, diabetes, hiv_aids_ist, cardiovasculares, farmacia_popular                               |
| `Condicao_Comprador` *(novo, enumeração {qualquer, orgao_publico_ou_entidade_saude_imune}, padrão qualquer)*                       | Quando o § 1º ou o § 2º exigem comprador qualificado                                                                                                         |
| Domínio `tipo_lista_legal` (`ID_Tipo_Lista`)                                                                                       | Valor novo `medicamento_art146`                                                                                                                              |
| `Grupo_Item` (campo existente)                                                                                                     | Valores `soro_vacina` e `nutricao_enteral_parenteral` (§ 1º e § 2º), sem campo novo                                                                          |
| `Vigencia_Inicio`, `Vigencia_Fim` (existentes)                                                                                     | A **janela de 120 dias** de cada ato conjunto é a vigência de cada versão; a emergência do § 4º é vigência com fim; sem integração, a carga é manual         |
| `Situacao_Dado` (existente)                                                                                                        | `provisorio` até o contador validar                                                                                                                          |

**Como o Motor usa.** A linha da nota de saída tem o `Medicamento_Registro_Anvisa` do item e o comprador. O Motor procura a linha da lista pela vigência na data do fato e, se `Condicao_Comprador` exige comprador qualificado, confere a qualificação do comprador no B2 (`entidade_saude_imune_cebas` já é um dos 30 tipos aprovados; “órgão público” vem do ente federativo, D-N392). **Só sugere**; o usuário confirma na linha, como na Q70-4. **Sem linha publicada** (hoje não há ato conjunto), o medicamento fica **sem enquadramento automático, com aviso**, como você já aprovou na Q137-3.

**Contagem.** Se aprovada, +3 campos em 1 entidade existente e +1 chave estrangeira (`ID_Indicacao_Registro`): revisão 26 **932 entidades e 10.133 campos** (com o que mais já estava pendente, as contagens serão refeitas na consolidação).

**O que não sei.** O formato do ato conjunto (se lista por registro, por NCM ou por princípio ativo) só se conhece quando for publicado; o desenho acima **pressupõe o registro**. A carga é manual e provisória até lá. O **tipo** `fabricante_medicamento_tac_cmed` do documento 116 (tabela de 60%) **não muda**, mas deve ser conferido, porque vem do decreto.

## 7. Perguntas

| Id          | Pergunta                                                                                                                                                                                                                                                    | Recomendação              |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| **Q138-1**  | No **art. 293** (SAF/TEF), o parâmetro `Cad_Regime_Tef_Parametro` parte da **LC 227** (CBS 1% e IBS 1%, sem escalonamento) e **não** do escalonamento lido no decreto, provisório, até conferir o Decreto 13.075?                                           | Sim                       |
| **Q138-2**  | No **art. 280**, corrijo o documento 10, seção 7: alimentação e bebida da hotelaria segue o regime de bares e restaurantes; o que muda para o café da manhã e o frigobar do pacote da diária fica **para o contador**                                       | Sim                       |
| **Q138-3**  | No **art. 33**, corrijo só o **texto** do documento 10, seção 10 (split simplificado não dá crédito ao adquirente), sem campo, até o split voltar (D-N282)?                                                                                                 | Sim                       |
| **Q138-4**  | Os **arts. 5º, 57 e 12** (operação equiparada com “valor abaixo do mercado”, exceção da atividade preponderante, uso e consumo pessoal e base de cálculo) viram **um desenho só**, em documento próprio, antes do B0a-3?                                    | Sim                       |
| **Q138-5**  | Ajusto no B2 (documento 116), **antes da revisão 26**, os pontos do **art. 26**: condições do FII/Fiagro e do FIDC, opção irretratável (sem `Data_Renuncia` para eles), tipo de fundo contribuinte? Sua aprovação das Q116-1 a Q116-3 vale para o resto     | Sim, em documento próprio |
| **Q138-6**  | Os ajustes dos **arts. 81-A** (exportação), **95** (plataformas), **168** (crédito presumido) e **450** (ZFM) são desenhados **junto dos blocos** B1, B7 e B3 e do crédito presumido, e não agora? O art. 168 vem antes, porque a entidade já está aplicada | Sim                       |
| **Q138-7**  | **Reextraio** do PDF os artigos mal extraídos (6º, 12, 14, 22, 28, 41, 59, 60, 195, 243 e 271) e refaço a conferência só desses?                                                                                                                            | Sim                       |
| **Q138-8**  | Aprova o **desenho mínimo dos medicamentos** da seção 6 (3 campos novos em `Cad_Lista_Legal_Item`, regra “um entre NCM, NBS e registro”, tipo de lista `medicamento_art146`)?                                                                               | Sim                       |
| **Q138-9**  | O Motor **sugere** o enquadramento pelo registro da Anvisa do item da nota e pela qualificação do comprador, e o usuário confirma na linha?                                                                                                                 | Sim                       |
| **Q138-10** | A lista do ato conjunto (a cada 120 dias) entra por **carga manual**, por usuário com permissão específica, como provisória até o contador validar?                                                                                                         | Sim                       |

# Origem: documento 140

*Título original, texto inteiro e sem alteração (os títulos descem um nível). O «# Sumário» vazio do início (resto da conversão do Word) foi retirado. Data da origem (linha de autoria): Outubro de 2026.*

## LC 225/2026 (Código de Defesa do Contribuinte), Decreto 13.133/2026 e o desenho do B0b-1 — Documento 140

> **Fecha a Q94-7** (você disse que os textos já foram enviados) e entrega o que ela pedia: a **leitura da LC 225/2026** contra o dicionário, a **proposta do B0b-1** (selo de conformidade, programas, devedor contumaz e bônus de adimplência da CSLL) e a **leitura do Decreto 13.133/2026** (alíquotas de CBS dos combustíveis). **Nada foi aplicado ao dicionário**: continua na **revisão 25** (932 entidades e 10.130 campos). A seção 5 só **propõe**: 5 entidades e 80 campos que você ainda não viu; entram na revisão 26 só depois do seu “sim”.

*Fontes: o texto integral da LC 225/2026 que você colou duas vezes (a primeira cópia saiu do meu contexto numa compactação e você a enviou de novo; usei a segunda, completa, com as marcas “(VETADO)” e “Vigência”); o texto do Decreto 13.133/2026 que você colou (a primeira cópia saiu do meu contexto; conferi com a segunda, de 28/10/2026, na seção 7); o Decreto 12.955 consolidado que você colou em 13/10/2026, pela conferência do documento 70; os documentos 38, 70, 94, 115, 116 e 138; o dicionário (revisão 25).*

Mlegate · Alberto Beyeler · Outubro de 2026

## 1. Resumo

- **Q94-7 fechada (D-N408).** Li “os anexos do item Q94-7 já foram enviados” como: **a LC 225, o Decreto 13.133 e o decreto consolidado já chegaram**, e a pergunta sai do documento 38. Se você quis dizer outra coisa (por exemplo, “ainda **não** foram enviados”), diga que reabro.
- **O B0b-1 tem texto.** A LC 225 cria **três programas** (Confia, Sintonia e OEA, art. 18), **três selos** (art. 40) e define o **devedor contumaz** (arts. 11 a 17). O dado que o ERP precisa guardar é pequeno: quem foi admitido em qual programa, qual selo está vigente, em que situação de contumácia a empresa está e, para a CSLL, o **bônus de adimplência** (art. 41: 1% de desconto, subindo a 3%, com teto anual de R\$ 250 mil a R\$ 1 milhão).
- **Proposta (seção 5):** 5 entidades novas, **80 campos**: programa por empresa (18), selo (11), condição de devedor contumaz (17), parâmetro do bônus (16) e bônus por apuração da CSLL (18). Mais **4 domínios** em `Cad_Classe_Sistema`, **1 campo** em `Mov_Cbs_Pedido_Ressarcimento` e **2 valores** no domínio de origem do parcelamento.
- **Padrão que mantive:** o ERP **só registra** (D-N284). Não calcula a contumácia nem decide se a empresa tem o selo; guarda o que o contador digita da notificação, do ato ou do portal. Só o **bônus** é calculado (por ser conta sobre a apuração que o ERP já faz), e entra **provisório**.
- **O que a Q116-6 esperava.** A `Participa_Pnct` **não** vem da LC 225: o texto colado **não cita o PNCT**. O prazo de 30 dias do ressarcimento fica ligado ao **selo Confia ou Sintonia** (leitura do art. 490 do decreto, doc. 70, linha 704), e proponho **não criar** `Participa_Pnct` agora (Q140-3).
- **Correção minha (D-N408):** o documento 137 e a D-N403 diziam que o texto do art. 619 do Decreto 12.955 não tinha vindo. **Tinha vindo** (documento 70, linhas do art. 619). A seção 3 corrige.
- **Decreto 13.133 (conferido no texto):** a CBS dos **oito combustíveis** do art. 172, I a VIII, da LC 214 passa a ser **divulgada pelo Ministro da Fazenda**, de 2027 em diante e nos reajustes anuais, inclusive nas operações iniciadas no exterior; o art. 476 fixa os biocombustíveis entre **40% e 90%** do fóssil e o art. 477 é **revogado**. A seção 7 propõe só **uma tabela de alíquota específica com vigência** (parte do B5), sem criar nada antes da sua resposta.
- **Vigência da LC 225 (art. 58), pela minha conta:** publicada no DOU de **09/01/2026**; os arts. 19 a 32 e 40 a 47 (Confia, Sintonia e selos) valem **90 dias depois**, ou seja, **09/04/2026**; o resto vale desde a publicação. **Reparo:** os arts. 33 a 39 (OEA) **não estão** na lista dos 90 dias; pelo texto, o programa OEA vale desde 09/01/2026 e **só o selo OEA** (art. 40, III) vale desde 09/04/2026. Leitura minha do art. 58, I e II.

## 2. A Q94-7 e as correções de leitura

| Item                                        | Leitura                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| “Os anexos do item Q94-7 já foram enviados” | Q94-7 pedia a LC 225, o Decreto 13.133 e a confirmação de que o Decreto 12.955 colado é o **consolidado**. Os dois textos chegaram. Sobre o consolidado, a prova que tenho é interna: a linha do art. 477 no documento 70 diz “Revogado pelo Decreto nº 13.133/2026”, e o 13.133 é de **09/10/2026**; o texto do 12.955 que você colou em **13/10/2026** já traz a revogação, então **já incorpora o 13.133** (e o 13.075, de 21/07/2026). **Adoto: o texto colado é consolidado.** O documento 86 (linha sobre “texto colado não é consolidado”) dizia o contrário; vale esta leitura, mais nova |
| Decreto 13.075 colado de novo               | O texto é o que o documento 137, seção 7, já tinha lido (arts. 105, § 4º-A, 115, § 3º e 619, II, “d” a “g”). **Não acrescenta nada.** Não reconferi palavra por palavra                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Texto da LC 225 colado duas vezes           | A primeira cópia saiu do meu contexto; a segunda foi a usada. Conferi a estrutura e os vetos contra duas fontes secundárias da internet (resumos sem texto oficial): bateram                                                                                                                                                                                                                                                                                                                                                                                                                      |

## 3. Correção ao documento 137, seção 7, e à D-N403

O documento 137 disse, sobre o art. 619, II, “d” a “g”, do Decreto 12.955: *“não sei o que o inciso II do art. 619 determina: o texto do art. 619 não veio”*. **Estava errado.** O documento 70 (conferência artigo a artigo do decreto que você colou em 13/10/2026) tem o art. 619 nas linhas “619, I”, “619, II, a e b”, “619, II, c, d, e” e “619, II, f e g”:

| Dispositivo            | O que o documento 70 leu                                                                                                                                                            | Bate com o 137?                                                              |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| 619, I                 | Arts. 104 a 111 (cadastro de identificação única) e art. 112 (emitir documento fiscal) valem no primeiro dia do quarto mês depois da publicação (01/08/2026, se publicado em abril) | Não estava no 137                                                            |
| 619, II, “a” e “b”     | Arts. 245 a 250 (crédito presumido do produtor rural e do transportador autônomo) e 252 a 258 valem em **01/01/2027**                                                               | Não estava no 137                                                            |
| 619, II, “c”, “d”, “e” | Arts. 518 a 528, 531 e 539 (crédito presumido de projetos e da ZFM) valem em **01/01/2027**                                                                                         | **Sim:** o 137 dizia que a alteração do 13.075 acrescenta os arts. 531 e 539 |
| 619, II, “f” e “g”     | Cadastro obrigatório (art. 105, § 3º, VI, “b” e “d”) e documento fiscal (art. 115, VI, “b” e “c”) de nanoempreendedor e transportador autônomo valem em **01/01/2027**              | **Sim:** é a data que o 137 supunha                                          |

**Efeito:** a data **01/01/2027** do documento 137 (parâmetro com vigência, art. 115, § 3º, Q137-6) **era leitura certa**; só faltava a prova, que estava no documento 70. Corrijo o texto do 137 e a D-N403 na revisão 26 (sem tocar no dicionário). **Não reli o art. 619 do decreto agora**: a fonte é o documento 70.

## 4. O que a LC 225 diz e o que o ERP precisa

| Arts.   | O que diz                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Dado que o ERP guarda                                               | Ficou fora                                                                                         |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| 1º a 7º | Direitos e deveres do contribuinte e da administração, resolução cooperativa, ambiente digital centralizado (art. 7º)                                                                                                                                                                                                                                                                                                                                                                                                                                             | Nenhum                                                              | Tudo: norma de conduta                                                                             |
| 8º a 10 | Contribuinte “bom pagador e cooperativo”: acesso a canais simplificados (inciso I; o II foi **vetado**)                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Nenhum                                                              | Sem critério na lei: “conforme lei ou regulamento próprio”                                         |
| 11 a 17 | **Devedor contumaz:** inadimplência **substancial** (federal: crédito irregular de **R\$ 15 milhões ou mais** e **mais de 100% do patrimônio conhecido**, o ativo da última ECF ou ECD), **reiterada** (4 períodos seguidos ou 6 alternados em 12 meses) e **injustificada**; parte relacionada de empresa baixada ou inapta (5 anos, R\$ 15 milhões); notificação, **30 dias**, revelia; medidas do art. 13; encerra ou suspende (art. 14; 75% é o adimplemento substancial); RFB registra no cadastro e no Cadin (art. 16)                                      | Condição da empresa por ente, com situação e datas (E3 da seção 5)  | O **cálculo** do enquadramento (valor, 100% do ativo, contagem de períodos): não proponho          |
| 18      | Cria Confia, Sintonia e OEA; Estados e Municípios podem regulamentar                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Programa por empresa (E1)                                           | Programas estaduais e municipais: só o domínio aberto                                              |
| 19 a 29 | **Confia:** adesão voluntária, plano de trabalho, certidão renovada, processos de revelação (confissão em **60 dias** sem multa de mora e de ofício, art. 24, § 2º) e de monitoramento (redução de **20%** da multa de ofício, art. 26, § 4º), regularização em até **120 dias** com **30% de entrada e 60 prestações** (art. 25), exclusão (art. 28), readmissão depois de **2 anos**                                                                                                                                                                            | Admissão, exclusão e motivo (E1); parcelamento do art. 25 (domínio) | Plano de trabalho, relatório de situação fiscal, interlocução: processo da RFB, não dado do ERP    |
| 30 a 32 | **Sintonia:** classificação por regularidade cadastral, de recolhimento, das acessórias e exatidão; prioridade em restituição e atendimento; autorregularização com prazo de **60 meses** para as contribuições do art. 195, I, “a” e II. **Vetados:** art. 31, § 2º, I; art. 32, I e III; art. 32, §§ 1º, 3º e 4º                                                                                                                                                                                                                                                | Classificação e admissão (E1); parcelamento do art. 32 (domínio)    | Os benefícios vetados (redução de multa e juros, prazo de 120 meses): **não existem**; não modelar |
| 33 a 39 | **OEA:** adesão por autorização, por prazo indeterminado; monitoramento e ações corretivas (60 dias); exclusão (ciência 15 dias, impugnação 30, recurso 20); **pagamento diferido** de II, IPI, PIS/Cofins-Importação, Cide-Combustíveis e taxa Siscomex até o **20º dia do mês seguinte** ao registro da DI (art. 38, § 2º); contribuinte caracterizado **contumaz não adere** e é **excluído** (arts. 33, VI, e 36, § 9º)                                                                                                                                       | Admissão e exclusão (E1). O **diferimento** vai ao B1 (seção 6)     | Acordos de reconhecimento mútuo, critérios do ato da RFB                                           |
| 40 a 47 | **Selos:** Confia e Sintonia valem **1 ano** (renovam sozinhos); OEA vale **até 4 anos**. **Bônus de adimplência** (art. 41) só para Confia e Sintonia: **1%** de desconto no pagamento à vista da CSLL até o vencimento, depois de **12 meses** de selo, mais **1 ponto por 12 meses** até **3%**; teto **R\$ 250 mil** (1º ano), **R\$ 500 mil** (2º), **R\$ 1 milhão** (do 3º em diante); a parte não aproveitada **não passa** para outro período; **não entra na base de nenhum tributo**; **não vale para o Simples Nacional**. Cancelamento: arts. 43 a 45 | Selo (E2); parâmetro e bônus (E4 e E5)                              | Preferência em licitação, vedação de arrolamento, informações prévias (art. 42): processo da RFB   |
| 48 a 56 | Altera a Lei 10.522 (Cadin), o Código Penal, as Leis 9.249, 9.430, 9.478, 10.684, 11.941 e 12.865; revoga o art. 38 da Lei 10.637                                                                                                                                                                                                                                                                                                                                                                                                                                 | Nenhum (ver seção 6, ganchos)                                       | —                                                                                                  |
| 57 e 58 | Entes adaptam a legislação em **1 ano** (do início da vigência); vigência (ver resumo)                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Nenhum                                                              | Prazo de adaptação dos entes: norma, sem dado                                                      |

## 5. Proposta do B0b-1 (**proposta minha, não aplicada**)

Marcação: tudo abaixo é desenho meu. Os valores da lei (1%, 3%, R\$ 250 mil, 12 meses) entram como **parâmetro com vigência**, nunca no código. Os nomes e a lista de campos **você ainda não viu**.

### 5.1. `Cad_Empresa_Programa_Conformidade` (tabela de janela de vigência)

Admissão da empresa em um programa de conformidade, com a classificação e o fim. Chave de negócio: empresa, programa e esfera. *Vigência: sim.*

| **Campo**                  | **Tipo lógico**                                                                            | **Descrição / regra**                                                                                                                                                                                      |
|----------------------------|--------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ID_Empresa_Programa**    | *identificador*                                                                            | —                                                                                                                                                                                                          |
| **ID_Empresa**             | *referência (Cad_Empresa)*                                                                 | A empresa admitida ou certificada.                                                                                                                                                                         |
| **ID_Programa**            | *referência (Cad_Classe_Sistema, domínio = programa_conformidade)*                         | Confia, Sintonia ou OEA (LC 225, art. 18). Domínio aberto, porque o art. 18, § 2º, deixa Estados, DF e Municípios regulamentarem programas próprios.                                                       |
| **Esfera**                 | *enumeração {federal, estadual, municipal}*                                                | Quem administra o programa. Os três programas da LC 225 são federais (RFB).                                                                                                                                |
| **ID_Estado**              | *referência (Cad_Estado), opcional*                                                        | Só em programa estadual.                                                                                                                                                                                   |
| **ID_Municipio**           | *referência (Cad_Municipio), opcional*                                                     | Só em programa municipal.                                                                                                                                                                                  |
| **Situacao**               | *enumeração {admitida, em_processo_de_exclusao, excluida}*                                 | Em processo de exclusão: o OEA fica sem as facilitações desde a ciência da abertura (art. 36, § 3º).                                                                                                       |
| **ID_Classificacao**       | *referência (Cad_Classe_Sistema, domínio = classificacao_programa_conformidade), opcional* | Grau de classificação no Sintonia (o selo só vem no maior grau, art. 40, II) ou modalidade e nível do OEA (art. 37, I, b). Domínio aberto e **sem carga**: quem define os valores é ato da RFB que não li. |
| **Numero_Ato_Admissao**    | *código (até 40), opcional*                                                                | Número do ato ou protocolo da admissão, digitado.                                                                                                                                                          |
| **Numero_Ato_Exclusao**    | *código (até 40), opcional*                                                                | Número do ato declaratório executivo de exclusão (art. 28, § 3º) ou do ato do OEA.                                                                                                                         |
| **Data_Ato_Exclusao**      | *data, opcional*                                                                           | Data do ato. **Difere de Vigencia_Fim:** a exclusão do Confia tem termo inicial na data do fato (art. 28, § 3º).                                                                                           |
| **ID_Motivo_Exclusao**     | *referência (Cad_Classe_Sistema, domínio = motivo_exclusao_programa), opcional*            | Cargas iniciais na seção 5.4.                                                                                                                                                                              |
| **Vigencia_Inicio**        | *data*                                                                                     | Primeiro dia em que esta versão vale.                                                                                                                                                                      |
| **Vigencia_Fim**           | *data, opcional*                                                                           | Último dia (fim inclusivo).                                                                                                                                                                                |
| **Motivo_Vigencia**        | *texto, opcional*                                                                          | Por que esta versão foi criada.                                                                                                                                                                            |
| **Observacao**             | *texto, opcional*                                                                          | —                                                                                                                                                                                                          |
| **Situacao_Dado**          | *enumeração {provisorio, validado}*                                                        | Padrão da Fase 0, seção 9: entra provisório até o contador validar.                                                                                                                                        |
| **ID_Instancia_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional*                                           | Quem validou, pelo padrão de aprovação do projeto.                                                                                                                                                         |

### 5.2. `Mov_Selo_Conformidade`

Um selo concedido a partir do programa, com a validade e o cancelamento. *Vigência: não* (cada renovação é uma linha nova).

| **Campo**                   | **Tipo lógico**                                                                 | **Descrição / regra**                                                                                                                                                                                                                  |
|-----------------------------|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ID_Selo**                 | *identificador*                                                                 | —                                                                                                                                                                                                                                      |
| **ID_Empresa_Programa**     | *referência (Cad_Empresa_Programa_Conformidade)*                                | O programa de que o selo decorre. O tipo do selo é o do programa (art. 40, I a III): não há campo separado.                                                                                                                            |
| **Data_Concessao_Original** | *data*                                                                          | Início da detenção **contínua** do selo. Conta os 12 meses do bônus (art. 41, § 1º) e os acréscimos de 1 ponto por período (§ 2º).                                                                                                     |
| **Data_Concessao**          | *data*                                                                          | Início da validade desta linha. A cada renovação nasce nova linha com a mesma Data_Concessao_Original.                                                                                                                                 |
| **Data_Validade**           | *data*                                                                          | Confia e Sintonia: 1 ano, renovado sem pedido enquanto as condições durarem (art. 40, § 1º). OEA: **até** 4 anos, com revalidação (art. 40, §§ 2º e 3º). Por ser “até” no OEA, a data é **digitada** a partir do ato, e não calculada. |
| **Situacao**                | *enumeração {ativo, vencido, cancelado}*                                        | —                                                                                                                                                                                                                                      |
| **Data_Cancelamento**       | *data, opcional*                                                                | —                                                                                                                                                                                                                                      |
| **ID_Motivo_Cancelamento**  | *referência (Cad_Classe_Sistema, domínio = motivo_cancelamento_selo), opcional* | Cargas iniciais na seção 5.4 (arts. 43 a 45).                                                                                                                                                                                          |
| **Numero_Controle**         | *código (até 40), opcional*                                                     | Número do selo, se a RFB emitir.                                                                                                                                                                                                       |
| **Situacao_Dado**           | *enumeração {provisorio, validado}*                                             | —                                                                                                                                                                                                                                      |
| **ID_Instancia_Aprovacao**  | *referência (Mov_Aprovacao_Instancia), opcional*                                | —                                                                                                                                                                                                                                      |

**Regras de validação (avisos, não bloqueios):** selo Sintonia só com `ID_Classificacao` no maior grau; selo Confia só com programa Confia admitido; o selo vence com a validade e **não é renovado pelo ERP**: o contador registra a nova linha ou o ERP avisa que venceu.

### 5.3. `Mov_Condicao_Devedor_Contumaz`

A situação da empresa no procedimento de contumácia de um ente. O ERP **só registra**: não calcula R\$ 15 milhões, 100% do ativo nem a contagem de períodos. *Vigência: não.*

| **Campo**                      | **Tipo lógico**                                                                                                                               | **Descrição / regra**                                                                                                |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| **ID_Condicao_Contumaz**       | *identificador*                                                                                                                               | —                                                                                                                    |
| **ID_Empresa**                 | *referência (Cad_Empresa)*                                                                                                                    | A empresa notificada ou caracterizada.                                                                               |
| **Esfera**                     | *enumeração {federal, estadual, municipal}*                                                                                                   | Cada ente tem cadastro e critérios próprios (art. 11, § 2º, I, “b”; art. 16, § 3º).                                  |
| **ID_Estado**                  | *referência (Cad_Estado), opcional*                                                                                                           | —                                                                                                                    |
| **ID_Municipio**               | *referência (Cad_Municipio), opcional*                                                                                                        | —                                                                                                                    |
| **Fundamento**                 | *enumeração {inadimplencia_substancial_reiterada_injustificada, parte_relacionada}*                                                           | Art. 11, caput e § 2º, ou art. 11, § 7º (parte relacionada de pessoa jurídica baixada ou inapta nos últimos 5 anos). |
| **Situacao**                   | *enumeração {notificada, em_defesa, caracterizada, suspensa_por_negociacao, suspensa_por_decisao, descaracterizada, encerrada_por_pagamento}* | Art. 12 (notificação, defesa, revelia), art. 14 (encerra ou suspende) e art. 15 (deixa de ser caracterizado).        |
| **Data_Notificacao**           | *data*                                                                                                                                        | Início do prazo de 30 dias do art. 12, III.                                                                          |
| **Data_Limite_Resposta**       | *data, opcional*                                                                                                                              | **Digitada** (padrão D-N284): o prazo de 30 dias vem do ato; o ERP não conta.                                        |
| **Data_Caracterizacao**        | *data, opcional*                                                                                                                              | Revelia (art. 12, § 1º) ou decisão final.                                                                            |
| **Data_Fim**                   | *data, opcional*                                                                                                                              | Descaracterização, pagamento integral ou fim da suspensão.                                                           |
| **Valor_Creditos_Motivadores** | *número, opcional*                                                                                                                            | Valor dos créditos que deram causa, como a notificação indica (art. 12, I). Digitado, sem cálculo.                   |
| **Efeito_Suspensivo**          | *booleano*                                                                                                                                    | Defesa com efeito suspensivo (art. 12, III, “b”); o § 5º lista as hipóteses sem efeito.                              |
| **Numero_Processo**            | *código (até 40), opcional*                                                                                                                   | Número do processo administrativo. Referência à entidade do processo da Fase 8 só depois de você dizer que quer.     |
| **Situacao_Dado**              | *enumeração {provisorio, validado}*                                                                                                           | —                                                                                                                    |
| **ID_Instancia_Aprovacao**     | *referência (Mov_Aprovacao_Instancia), opcional*                                                                                              | —                                                                                                                    |
| **Observacao**                 | *texto, opcional*                                                                                                                             | —                                                                                                                    |

**Efeitos que proponho como alerta** (não como bloqueio, porque a decisão é do processo): empresa **caracterizada** aparece com marca vermelha no cadastro; o **selo Sintonia é cancelado** (art. 44, V) e, sem selo, **não há bônus**; quem está admitido no **Confia** não pode ser qualificado contumaz enquanto durar a admissão (art. 26, § 5º), então a combinação “Confia admitido e contumaz caracterizado” gera aviso de inconsistência; a **adesão ao OEA** é vedada (art. 33, VI) e a empresa admitida é **excluída** (art. 36, § 9º). O art. 13, I, “a”, veda “utilização de créditos de prejuízo fiscal ou de base negativa da CSLL **para a quitação de tributos**”: **não** mexe na compensação limitada a 30% da apuração (`Valor_Compensacao_Prejuizo`); fica como **observação** na tela, sem regra.

### 5.4. `Cad_Parametro_Bonus_Adimplencia` (tabela de janela de vigência)

Os números do art. 41 como dado com vigência. Uma versão nova nasce se a lei mudar. *Vigência: sim.*

| **Campo**                        | **Tipo lógico**                                  | **Descrição / regra**                                               |
|----------------------------------|--------------------------------------------------|---------------------------------------------------------------------|
| **ID_Parametro_Bonus**           | *identificador*                                  | —                                                                   |
| **Percentual_Inicial**           | *número*                                         | 1 (art. 41, I).                                                     |
| **Meses_Minimos_Selo**           | *número*                                         | 12 (art. 41, § 1º): detenção mínima antes do primeiro bônus.        |
| **Incremento_Percentual**        | *número*                                         | 1 ponto por período adicional (art. 41, § 2º).                      |
| **Meses_Por_Periodo**            | *número*                                         | 12 (art. 41, § 2º).                                                 |
| **Percentual_Maximo**            | *número*                                         | 3 (art. 41, § 2º).                                                  |
| **Limite_Anual_Ano_1**           | *número*                                         | R\$ 250.000,00 (art. 41, § 3º, I).                                  |
| **Limite_Anual_Ano_2**           | *número*                                         | R\$ 500.000,00 (art. 41, § 3º, II).                                 |
| **Limite_Anual_Ano_3_Em_Diante** | *número*                                         | R\$ 1.000.000,00 (art. 41, § 3º, III).                              |
| **Aplica_Simples_Nacional**      | *booleano*                                       | Falso (art. 41, § 6º).                                              |
| **Fundamento_Legal**             | *texto*                                          | LC 225/2026, art. 41.                                               |
| **Vigencia_Inicio**              | *data*                                           | Primeiro dia em que esta versão vale.                               |
| **Vigencia_Fim**                 | *data, opcional*                                 | Último dia (fim inclusivo).                                         |
| **Motivo_Vigencia**              | *texto, opcional*                                | Por que esta versão foi criada.                                     |
| **Situacao_Dado**                | *enumeração {provisorio, validado}*              | Padrão da Fase 0, seção 9: entra provisório até o contador validar. |
| **ID_Instancia_Aprovacao**       | *referência (Mov_Aprovacao_Instancia), opcional* | Quem validou, pelo padrão de aprovação do projeto.                  |

### 5.5. `Mov_Bonus_Adimplencia_Csll`

O bônus de uma apuração de CSLL. Calculado pelo ERP **a partir da linha de CSLL que ele já tem**, entra provisório e só vale com a aprovação. *Vigência: não.*

| **Campo**                           | **Tipo lógico**                                  | **Descrição / regra**                                                                                                                        |
|-------------------------------------|--------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **ID_Bonus_Adimplencia**            | *identificador*                                  | —                                                                                                                                            |
| **ID_Apuracao_Item**                | *referência (Mov_Apuracao_Irpj_Csll_Item)*       | A linha **de CSLL** da apuração. Valida: o ID_Imposto da linha é CSLL.                                                                       |
| **ID_Selo**                         | *referência (Mov_Selo_Conformidade)*             | O selo (Confia ou Sintonia, art. 41, caput) que dá o direito. O selo OEA **não** dá o bônus.                                                 |
| **ID_Parametro_Bonus**              | *referência (Cad_Parametro_Bonus_Adimplencia)*   | A versão do parâmetro vigente na data do vencimento.                                                                                         |
| **Meses_Selo_Mantido**              | *número*                                         | Meses entre a Data_Concessao_Original e o vencimento. Menos de 12: sem bônus.                                                                |
| **Ano_Do_Beneficio**                | *número*                                         | 1, 2 ou 3 em diante, para escolher o limite anual. **Leitura minha:** conta períodos de 12 meses desde o primeiro direito ao bônus (Q140-4). |
| **Percentual_Aplicado**             | *número*                                         | Do parâmetro: 1% depois de 12 meses, mais 1 ponto por período de 12 meses, até 3%.                                                           |
| **Valor_Csll_Devida**               | *número*                                         | Cópia do Valor_A_Pagar da linha na data.                                                                                                     |
| **Valor_Bonus_Teorico**             | *número*                                         | Percentual_Aplicado vezes Valor_Csll_Devida.                                                                                                 |
| **Limite_Anual_Aplicavel**          | *número*                                         | O limite do Ano_Do_Beneficio.                                                                                                                |
| **Valor_Bonus_Ja_Concedido_No_Ano** | *número*                                         | Soma do que já foi concedido no mesmo ano do benefício.                                                                                      |
| **Valor_Bonus_Concedido**           | *número*                                         | O menor entre o teórico e o que sobra do limite anual. Zero se não pagou à vista até o vencimento.                                           |
| **Valor_Bonus_Nao_Aproveitado**     | *número*                                         | Parcela perdida: não passa para outro período (art. 41, § 4º). Informativo.                                                                  |
| **Pago_A_Vista_Ate_Vencimento**     | *booleano*                                       | O bônus só vale no pagamento à vista até o vencimento (art. 41, I). Preenchido pela baixa do título; pode ser corrigido pelo contador.       |
| **Data_Pagamento**                  | *data, opcional*                                 | —                                                                                                                                            |
| **Situacao**                        | *enumeração {calculado, confirmado, perdido}*    | Confirmado depois que o contador aprova (o mecanismo do desconto não está na lei: Q140-5).                                                   |
| **Situacao_Dado**                   | *enumeração {provisorio, validado}*              | —                                                                                                                                            |
| **ID_Instancia_Aprovacao**          | *referência (Mov_Aprovacao_Instancia), opcional* | —                                                                                                                                            |

### 5.6. Alterações em entidades existentes (**propostas**)

| Onde                           | O que muda                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Por quê                                                                                                                                                                                                                                |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cad_Classe_Sistema`           | 4 domínios novos: `programa_conformidade` (cargas: `confia`, `sintonia`, `oea`); `classificacao_programa_conformidade` (aberto, **sem carga**); `motivo_exclusao_programa` (cargas: `deixou_criterios_de_adesao` art. 28, I; `descumpriu_principios` art. 28, II; `ma_fe_fraude_ou_simulacao` art. 28, III; `devedor_contumaz` art. 36, § 9º; `nao_atendeu_criterios_oea` art. 36; `a_pedido` art. 36, § 10; `outro`); `motivo_cancelamento_selo` (cargas: `exclusao_do_programa` arts. 43 e 45; `medida_cautelar_fiscal` art. 44, I; `inadimplencia` art. 44, II; `falencia_ou_extincao` art. 44, III; `situacao_cadastral_irregular` art. 44, IV; `devedor_contumaz` art. 44, V; `outro`) | Padrão de domínio aberto do projeto; as cargas vêm do texto da lei                                                                                                                                                                     |
| `Mov_Cbs_Pedido_Ressarcimento` | Campo novo `ID_Selo_Conformidade` (referência a `Mov_Selo_Conformidade`, opcional): o selo que prova o enquadramento `programa_conformidade` e o prazo de 30 dias                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Era a proposta do documento 70 (art. 490, linha 704); agora tem a entidade a que apontar. O valor `programa_conformidade` de `Motivo_Enquadramento` fica **derivado** da existência do selo Confia ou Sintonia ativo na data do pedido |
| `Mov_Parcelamento_Tributario`  | 2 valores novos no domínio `origem_parcelamento_tributario`: `confia_art_25` (30% de entrada e até 60 prestações, art. 25) e `sintonia_art_32` (até 60 meses para as contribuições sociais, art. 32, II)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | O campo `Quantidade_Parcelas` já cobre o resto; os percentuais ficam no ato                                                                                                                                                            |
| `Cad_Empresa_Perfil_Fiscal`    | **Nada** (ver Q140-3: `Participa_Pnct` e `ID_Nivel_Pnct` não são criados)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | A LC 225 não cita o PNCT                                                                                                                                                                                                               |

### 5.7. Como o bônus é calculado (leitura minha)

## 1. A apuração de CSLL confirma o `Valor_A_Pagar` da linha de CSLL. 2. Se a empresa tem selo Confia ou Sintonia **ativo no vencimento**, o ERP conta os meses desde a `Data_Concessao_Original`. Menos de 12: sem bônus. 3. `Percentual_Aplicado` = 1% mais 1 ponto por período adicional de 12 meses, no máximo 3%. **Exemplo:** selo desde 01/06/2026, vencimento em 30/06/2028: 25 meses, bônus de **2%** (1% aos 12 meses e mais 1 ponto aos 24). 4. O bônus teórico é o percentual vezes a CSLL a pagar; o **concedido** é o menor entre esse valor e o que resta do limite do ano do benefício (R\$ 250 mil, R\$ 500 mil ou R\$ 1 milhão). **Exemplo:** CSLL de R\$ 20 milhões, 1% = R\$ 200 mil, dentro do limite do 1º ano. 5. Só vale se o título for **pago à vista até o vencimento**; senão `Valor_Bonus_Concedido` fica zero e a situação vira `perdido`. 6. Não vale para empresa no Simples Nacional (`Aplica_Simples_Nacional` falso). 7. **Prazo mínimo:** os arts. 40 a 47 só valem desde 09/04/2026 (pela minha conta); como o bônus exige 12 meses de selo, o **primeiro bônus só pode existir a partir de abril de 2027**. 8. O bônus **não entra na base de nenhum tributo** (art. 41, § 5º): o **tratamento contábil e na ECF** é ponto do contador (Q140-6).

## 6. Ganchos que a LC 225 deixa para outros blocos

| Gancho                                                                                                                                                                                                                                                             | Onde fica                                                                                                                                                                | Estado                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| **Pagamento diferido do OEA** (art. 38): II, IPI, PIS/Cofins-Importação, Cide-Combustíveis e Siscomex até o 20º dia do mês seguinte ao registro da DI; vedado para as DI seguintes se atrasar (§ 3º); a RFB pode estender ao AFRMM e às medidas antidumping (§ 1º) | **B1** (Comércio Exterior): campo no registro da declaração e vencimento do título derivado. Procurei no layout da Duimp (Nota 77) um campo com “diferid”: **não achei** | Sem desenho; entra no documento 141 como ponto do B1    |
| **Arranjos de pagamento** (art. 55, que cria o § 6º do art. 6º da Lei 12.865): participantes, prestadores e instituições de pagamento sujeitam-se às obrigações acessórias do regulamento                                                                          | **B0b-2** (serviço financeiro do tomador) e B4                                                                                                                           | Depende do regulamento; sem campo                       |
| **Capital mínimo ANP** (art. 52, § 2º da Lei 9.478): R\$ 1 milhão (revenda), R\$ 10 milhões (distribuição), R\$ 200 milhões (produção), com valores menores possíveis (§ 5º)                                                                                       | **B5** (combustíveis, junto com o agente do documento 70)                                                                                                                | Parâmetro com vigência quando o B5 for desenhado        |
| **Multa de mora dispensada** (art. 24, § 2º; art. 25, § 4º; art. 42, § 1º)                                                                                                                                                                                         | `Mov_Parcelamento_Tributario` (seção 5.6) e a regra de multa de mora do art. 27 do decreto                                                                               | Sem campo novo: o contador marca a dispensa manualmente |
| **Cadin e cadastro do contumaz** (arts. 16 e 48)                                                                                                                                                                                                                   | `Mov_Condicao_Devedor_Contumaz`                                                                                                                                          | O ERP não consulta o Cadin                              |
| **Licitações** (art. 13, I, “b” e “c”; art. 41, III)                                                                                                                                                                                                               | CRM e Vendas                                                                                                                                                             | Alerta só, quando o módulo de licitação existir         |

## 7. Decreto 13.133/2026 (combustíveis)

**Conferido palavra por palavra** contra o texto que você colou de novo em 28/10/2026 (a primeira cópia saiu do meu contexto numa compactação). A versão anterior desta seção usava só anotações; **duas coisas das anotações não estavam no decreto** e saíram (ver a última linha da tabela).

| Dispositivo    | O que o texto diz                                                                                                                                                                                                                                                                                                                                                                                                                 |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Art. 1º, caput | Delega ao **Ministro da Fazenda** divulgar as alíquotas da **CBS** nas operações, **“ainda que iniciadas no exterior”** (alcança a importação), com **oito combustíveis**: gasolina e suas correntes, EAC, óleo diesel e suas correntes, biodiesel (B100), GLP (inclusive GLGN), EHC, querosene de aviação e óleo combustível. Fundamento citado: art. 174, III, “b”, da LC 214 (a CBS é divulgada pelo chefe do Poder Executivo) |
| Art. 1º, § 1º  | Vale para as alíquotas **de 2027 em diante** e para os **reajustes anuais**                                                                                                                                                                                                                                                                                                                                                       |
| Art. 1º, § 2º  | A divulgação segue (I) os limites dos **arts. 174 e 175** da LC 214, (II) a **metodologia** aprovada por **ato conjunto** do Ministro e do CGIBS e (III) os **cálculos da RFB**                                                                                                                                                                                                                                                   |
| Art. 2º        | No Decreto 12.955: o art. 471, III, passa a dizer que as alíquotas são “divulgadas por ato do Ministro de Estado da Fazenda, por delegação de competência”; o art. 476 passa a dizer que a CBS dos **biocombustíveis** não pode ser **menor que 40% nem maior que 90%** da alíquota do combustível fóssil de comparação, observados o art. 472, parágrafo único, II, e o art. 473                                                 |
| Art. 3º        | **Revoga o art. 477** do Decreto 12.955                                                                                                                                                                                                                                                                                                                                                                                           |
| Art. 4º        | Vigência **na data da publicação** (09/10/2026)                                                                                                                                                                                                                                                                                                                                                                                   |

**O que conferi fora do decreto (PDF da LC 214 do documento 137):** os oito combustíveis são os **incisos I a VIII do art. 172**; o decreto **não cita o art. 172** e **não inclui** os incisos IX a XI (gás natural processado, biometano e GNV) nem o XII. **Leitura minha:** ficam fora porque o art. 172, § 3º (LC 227) deixa um ato conjunto adiar o regime desses três. O art. 174, I e II, da LC 214 diz que as alíquotas são **uniformes no país, específicas por unidade de medida e diferenciadas por produto**, e **reajustadas no ano anterior ao da vigência**, com **noventena** para a majoração. **A noventena é da LC 214, não do decreto.**

**Correções à versão anterior:** (1) escrevi que o decreto “vale a partir de 2027”: o decreto vale **desde a publicação**; só as **alíquotas** são de 2027 em diante; (2) atribuí ao decreto a noventena e o § 3º do art. 172: são da LC 214 e da LC 227.

**Efeito no dicionário (proposta mínima, junto com o B5):** o documento 70 (linhas 471 e 476) já notou que `Cad_Aliquota` guarda só **percentual** e que a alíquota **por unidade** só existe em `Cad_NCM_Imposto_Seletivo` (`Tipo_Aliquota`, `Valor_Especifico`, `ID_Unidade_Medida_Especifica`, `Fundamento_Legal`). Proponho **uma tabela de janela de vigência**, `Cad_Aliquota_Combustivel` (provisória, não aplicada), com: `ID_Produto_Anp`, `ID_Tributo` (CBS), `Valor_Especifico`, `ID_Unidade_Medida`, `Data_Publicacao`, `Numero_Ato_Divulgacao` (o ato do Ministro), `Fundamento_Legal`, a vigência padrão e `Situacao_Dado`. **Regra de aviso:** em **aumento**, `Vigencia_Inicio` menor que `Data_Publicacao` mais **90 dias** (parâmetro, art. 174, II, da LC 214) gera alerta. **O ERP não calcula a alíquota nem o percentual do biocombustível:** usa o valor divulgado. Não criei: aguardo a Q140-7.

## 8. Perguntas (Q140)

| \#         | Pergunta                                                                                                                                                                                                                                                    | Recomendação                                                                                     |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **Q140-1** | Aprova as 5 entidades e 80 campos da seção 5, com os 4 domínios, o campo `ID_Selo_Conformidade` e os 2 valores de parcelamento?                                                                                                                             | **Sim**, com `Situacao_Dado` provisório para os valores da lei até o contador validar            |
| **Q140-2** | O ERP **só registra** a contumácia (a empresa digita notificação, prazo e situação) ou deve **calcular o indicador** (R\$ 15 milhões, 100% do ativo, 4 ou 6 períodos em 12 meses) como **alerta de risco**?                                                 | **Só registrar** (padrão D-N284). O cálculo depende de leitura de dívida ativa que o ERP não tem |
| **Q140-3** | A `Participa_Pnct` e o `ID_Nivel_Pnct` (propostas do documento 70, Q116-6) **deixam de existir**, com o enquadramento `programa_conformidade` derivado do selo Confia ou Sintonia? A LC 225 não fala do PNCT                                                | **Sim, não criar agora.** Se o regulamento nomear o PNCT, crio depois                            |
| **Q140-4** | O “ano do benefício” do teto (R\$ 250 mil, R\$ 500 mil, R\$ 1 milhão, art. 41, § 3º) conta **períodos de 12 meses desde o primeiro direito ao bônus** (minha leitura) ou o **ano-calendário**?                                                              | Períodos de 12 meses; o parâmetro permite trocar                                                 |
| **Q140-5** | O bônus vale para cada **recolhimento** de CSLL (estimativa mensal, trimestre e ajuste anual) ou só para o da apuração final? E **como o desconto chega ao pagamento** (DARF com valor menor, crédito, outro)? A lei só diz “desconto no pagamento à vista” | Calcular em toda linha de CSLL paga à vista e manter `Situacao` provisória até a regra da RFB    |
| **Q140-6** | **Tratamento contábil e na ECF do bônus** (não entra na base de tributo algum, art. 41, § 5º): é redução de despesa, outra receita ou conta própria, e vai à Parte A do e-LALUR como exclusão?                                                              | **Ponto do contador**; só registro o campo                                                       |
| **Q140-7** | A tabela `Cad_Aliquota_Combustivel` entra **agora** (como parte da revisão 26) ou espera o desenho do B5?                                                                                                                                                   | Espera o B5; só vira linha de pendência                                                          |
| **Q140-8** | A **aba Duimp, o PCCE e as páginas do manual de importação** que você enviou entram agora no desenho do B1? Veja o documento 141                                                                                                                            | Sim, em documento próprio depois da Q141                                                         |

## 9. Limites desta leitura

- **Decreto 13.133:** conferido no texto colado (seção 7). Não li o ato do Ministro que divulgará as alíquotas, nem o ato conjunto da metodologia (arts. 1º, § 2º, II).
- **A LC 225 foi lida só no texto colado.** Não li o ato da RFB que a regulamenta (critérios do Confia, níveis do OEA, classificação do Sintonia). Por isso `ID_Classificacao` não tem carga.
- **Não conferi o texto do art. 490 do decreto** (o documento 70 diz que o trecho colado estava **truncado**). A ligação do prazo de 30 dias ao selo Confia ou Sintonia é **leitura minha** do que o documento 70 anotou.
- **Não li** os arts. 39, § 9º, da LC 214 nem as normas do PNCT; a Q140-3 depende disso.
- **Vigência do art. 58:** a contagem de 90 dias a partir de 09/01/2026 (09/04/2026) é minha; a publicação é a do DOU de 9.1.2026 que o rodapé do texto cita.
- Nada foi enviado à Receita nem a ninguém.

