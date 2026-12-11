# MO-10 Motor de Apuração de ICMS e IPI e EFD ICMS/IPI: destino MO-10

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este destino tem **2 volumes** (destino acima de 300 KB vira volumes, Q289-9). O **volume 1** (este) traz as seções 1 a 5 e o texto inteiro dos documentos 167, 168, 172. O **volume 2** traz os documentos 175, 176, 189, 190, 191. Os volumes foram divididos por tamanho, e não por assunto.*

*Os **oito documentos** deste destino são os que o plano (documento 289, versão 8) deu ao MO-10: **167, 168, 172, 175, 176, 189, 190 e 191**. Entram **inteiros e sem alteração** (os títulos descem um nível; a linha de autoria com a data de cada um vem antes do texto). Os oito existiam em texto na pasta `Documentacao-ERP-completa\documentos`; **nenhum precisou de conversão do Word**. O **167** é o maior (cerca de 153 KB, porque traz os anexos A a F, registro por registro).*

# 1. O que o motor faz

É o **motor que apura o ICMS, o ICMS-ST, o IPI, o DIFAL e o CIAP e entrega a EFD-ICMS/IPI**, a escrituração fiscal digital das operações com mercadorias. O que os oito documentos tratam: **(1)** a **cobertura** do dicionário contra o **Guia Prático da EFD-ICMS/IPI v3.2.4** (documento 167: 270 registros, 1.843 campos); **(2)** o **desenho das lacunas de uso comum e de 2027** (documento 168, G1 a G14: `IND_BENEFICIO`, nota de crédito por redução, ST, FCP e DIFAL por item, ressarcimento de ST, CIAP, Bloco K e ISS do DF); **(3)** as **197 tabelas estaduais e nacionais do validador** (documento 172); **(4)** as **lacunas setoriais** (documento 175, G15 a G19: exportação, cupom e Redução Z, Convênio 115, bilhetes, GIAF de Pernambuco, DCTA e outras); **(5)** o **FAQ da Receita v7.8**, com o registro 1601 (documento 176); e **(6)** as **cinco normas e os anexos** sobre o **cadastro do CNPJ, a suspensão do IPI (IN 2.324, Lei 10.485), o Confia e o REIDI** (documentos 189, 190 e 191). O **Bloco 1 de combustíveis e usina** (registros 1300 a 1391) **não** é deste destino: foi adiado (Q167-6) e desenhado no documento 218, que vai para o **MD-03**.

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Motor** nº 19 (ICMS, ICMS-ST, IPI, DIFAL e CIAP): **parcial, 75%** (desenho 85, regras 75, código 60); **motor** nº 26 (EFD-ICMS/IPI): **parcial, 75%** (desenho 85, regras 70, código 55), segundo o documento 246. Os percentuais **não foram recalculados** por esta reunião |
| **No dicionário** | **Aplicado** (revisões 30, 32 e 35; seção 3.2). O que os documentos ainda tratam como proposta **já entrou**, salvo o que a seção 3.3 lista |
| **Entidades ligadas ao motor** | **83**, com **895 campos** e **207 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Perguntas em aberto para você** | **Nenhuma pergunta dos oito documentos** está aberta com você no 38, seção 1. Ficam **13 perguntas à equipe** no 38, seções 3.11, 3.13 e 3.14 (Q172-E1 a E5, Q175-E1 a E3 e Q176-E1 a E5), **sem bloqueio** (seção 4) |
| **Perguntas para o contador** | Só no documento 188: Parte 4, C180 a C185 (documento 172), C197 a C204 (documento 175) e C205 (documento 176); e Parte 6, C216 a C222 (documentos 189 a 191) |
| **Decisões** | Documento 14: D-N457 e D-N459 (a conferência do guia); D-N460 e D-N461 (o desenho das lacunas G1 a G14); D-N467 (a revisão 30); D-N474 e D-N479 (as tabelas do validador); D-N480 a D-N488 (o documento 175, o FAQ e a revisão 32); D-N511 a D-N515 e D-N522 (as normas, o liga e desliga do IPI e a revisão 35) |
| **O que não está pronto** | Os **18 avisos do Motor** dos documentos 175 e 176 estão **registrados, não programados**; a **classificação do código de receita** (730 das 2.162 linhas) é **sugestão provisória**; **a tabela de cClass da NFGás** segue aberta (parte da Q175-9); o **leiaute 2027** (`IND_BENEFICIO`, nota de crédito) vale a partir de **janeiro de 2027**; **a EFD nunca foi gerada nem validada no PVA** pelo ERP |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início de cada documento, das tabelas-resumo e das respostas registradas. **Vale o texto das origens** (volumes 1 e 2) e, onde houve resposta sua depois, o documento 14.*

## 2.1 Onde o motor se apoia

O dicionário já tinha a **apuração do ICMS** (própria, ST, DIFAL e subapuração), a do **IPI**, os **ajustes** com detalhe e documento, o **CIAP**, o **inventário**, o **ressarcimento de ST**, os documentos de **NF3e, NFGás e NFCom** de entrada, o **perfil fiscal da filial** e o mecanismo de **habilitação por empresa** (`Cad_Empresa_Modulo_Opcional`), que liga e desliga o que só certos negócios usam. As regras de desenho que os documentos repetem são as suas: **o ERP só registra**, o **arquivo é gerado dos dados** (sem tabela espelho por registro), **registros de abertura, encerramento, totais e analíticos são derivados** quando a origem existe, e **parâmetro com vigência, sem valor escondido**.

## 2.2 A cobertura contra o Guia Prático v3.2.4 (documento 167)

Resposta à sua pergunta de 03/11/2026 («o desenho já cobre?»). Dos **270 registros**, **151 estão cobertos ou saem por derivação (56%)**, **92 são parciais** (faltam campos) e **28 não têm onde guardar o dado**. **E, G, H e K estão sólidos**; o **Bloco C** tem a maior parte dos parciais (C170, C176 e o ressarcimento de ST cobrem o dado principal, mas faltam campos do leiaute novo); o **Bloco 1** concentra os ausentes, todos setoriais. Os pontos que mais pesam: os **campos do leiaute 2027** (`IND_BENEFICIO` em C197, C597, D197, D737, E111, E220 e 1921, e a **nota de crédito por redução**, `COD_SIT` 09 e 10, com a exceção 12 do C100); **ICMS-ST, FCP e DIFAL por item** e o **núcleo de ressarcimento de ST**; e o **material de terceiros no Bloco K**. O documento **corrige o 14, o 38 e o 166**: eu tinha registrado «nada a aplicar» ao ler a sua frase como afirmação. **Limites do próprio documento:** a listagem do dicionário usada **cortava as listas de valores longas**; **as cargas das tabelas oficiais não foram conferidas**; a extração do guia perdeu alguns campos; a contagem por registro é aproximada.

## 2.3 As lacunas de uso comum e de 2027 (documento 168)

Responde ao seu «sim, pode desenhar no próximo consolidar» (Q167-1) e ao «sim, controlar no controle de estoque de terceiros» (Q167-3). Desenha as **G1 a G14**: **11 entidades novas** e **26 alteradas**, todas na Contabilidade & Fiscal. Entre elas: `IND_BENEFICIO` (G1, três entidades alteradas); a **nota de crédito por redução** (G2), que as suas respostas (Q168-1, «finalidade própria») resolveram com as finalidades `credito` e `debito` na nota de entrada e a marca de escrituração invertida; os **municípios sentinela 9999999 e 9999998** (G3); **ST, FCP e DIFAL por item** (G5); o **ressarcimento e o complemento de ST** (G6: C176, C180 a C186, 1250 e 1255, com 4 entidades novas); o **processo e o histórico nas obrigações a recolher** (G7); o **CIAP** (G9, G130 de entrada legada e de saída); o **Bloco K e o estoque de terceiros** (G10), que **muda o que o documento 06 dizia** sobre o material do encomendante (antes «deliberadamente fora» do saldo); o **D130 do CT-e simplificado** (G12); o **ISS do DF** (G13: B020, B350 e B510); e o **C500, campos 39 e 40** (G14).

## 2.4 As tabelas do validador (documento 172)

Fecha o item P43-04 do documento 43 (códigos de ajuste e demais tabelas por UF). Li **197 tabelas distintas** (recebi 204 arquivos): **160 em 26 UFs (RR não tem)** e **37 de uso nacional**, com **42.679 linhas lidas em todas as versões**, **35.421 nas mais novas** e **31.212 chaves UF + código distintas**. O desenho acrescenta **4 entidades novas (46 campos)**, altera **6 existentes** e abre **4 domínios novos**. **Sete achados** merecem leitura: a versão mais nova **sempre contém a mais antiga** (só fecha datas ou acrescenta códigos), de modo que a regra de carga é «a mais nova substitui»; o **código do ajuste decodifica sem exceção** (3º caractere = apuração, 4º = tipo de ajuste); a **informação adicional (5.2) de ES e DF é, na prática, o catálogo de benefícios**, mas AL tem **2.304 códigos que são parcelas** e RJ, RS, SC e PR usam o campo para outra coisa, então **as duas listas ficam separadas, com ligação opcional** (Q172-1); **1.256 linhas têm vigência de um dia** (carregadas como vieram, com aviso); o **mesmo código muda de significado no tempo** (3.066 códigos em 89 tabelas), então **a chave é código mais início da vigência**; e **há linhas de teste da própria fonte** (7 linhas, não carregadas, Q172-5). As suas respostas de 04 e 05/11/2026 fixaram o resto.

## 2.5 As lacunas setoriais (documento 175)

Responde às suas decisões de 05/11/2026: as lacunas setoriais entram **todas** (Q167-2), **por habilitação da empresa**; as tabelas oficiais que faltam são **carregadas** (Q167-5); o **Bloco 1 de combustíveis e usina fica para um bloco próprio** (Q167-6). **28 entidades novas (235 campos)**, **11 existentes alteradas (30 campos novos)**, **5 domínios novos (47 valores)** e **13 valores de habilitação**. As lacunas: **G15** (exportação, crédito de ICMS fora da apuração, valores por município, energia, documentos em papel, DCTA e GIAF), **G16** (cupom, Redução Z, Convênio 115 e resumo do SAT), **G17** (campos do Bloco C: C105, C112, C130, C140, C165, C171, C173, C178 e C179), **G18** (bilhetes de passagem, comunicação na saída e conhecimento em papel) e **G19** (dois cadastros). **Achados:** a **tabela 5.1.2 é a da CPRB**, e o documento 172 a citou errado; o **ICMS da Redução Z não estava em lugar nenhum**; o **C591 (FCP) já sai por derivação** (o 167 estava errado nesse ponto); a **GIAF é só de Pernambuco** (catálogo de 36 campos, habilitação `efd_giaf_pe`); e o **registro 1400 não é calculável pelo ERP**, porque o guia não traz a regra de cada UF, então o valor é informado.

## 2.6 O FAQ da Receita v7.8 e o registro 1601 (documento 176)

Li o FAQ inteiro (`Perguntas Frequentes - 7.8.pdf`, 132 páginas, de 08/10/2026). **Não traz leiaute novo**: o resultado é de **ajuste fino**. A parte grande é o **Bloco K** (mais da metade das páginas), e o dicionário já tinha entidade para todos os registros dele; saem **nove avisos e dois ajustes**. Dez achados: **o 1601 não nasce da nota, nasce do dinheiro** (informa o que passou por instituição financeira, de pagamento ou marketplace, mesmo sem nota ou antes dela), então a origem certa é a **baixa do título**, que passou a guardar a instituição (3 campos na baixa, 1 no cadastro de instituição e a tabela por UF `Cad_Efd_1601_Regra_Uf`); a Receita só dá a regra de reconhecimento para **AL, CE, PB, RN, MG e SC**; o **valor líquido da NT 2026.008 não entra na EFD** (usa-se o valor bruto); o **C130 vale também na entrada**; o **C171 é do varejo de combustíveis** e vai junto com o Bloco 1; o **C178 não é preenchido na prática**; a **fatura do C140 vai com o valor original, sem rateio**; e a **dúvida D10** (`COD_INS_SUBST` do K275) **não se fecha**, e você respondeu «K235 e K255 Obsoletos não fazer; K275 não preencher» (D-N483).

## 2.7 O cadastro do CNPJ, a suspensão do IPI, o Confia e o REIDI (documentos 189, 190 e 191)

O **189** confere cinco normas que você mandou em 09/11/2026 sem mensagem (IN RFB 2.324, 2.308, 2.333, 2.119 e a LC 225). Pontos: as **cinco situações cadastrais** do art. 9º da IN 2.119; o **art. 51** (inidoneidade de nota de emitente inapto ou baixado, **diferente** da regra da CBS e do IBS, que vale na data de emissão); a **suspensão do IPI** da IN 2.324 (cinco hipóteses); o **Repetro-Industrialização**, que **continua como gancho** (Q189-4). O **190** lê os anexos: os **24 motivos de suspensão do CNPJ** (Anexo I da IN 2.333) viram domínio com vigência de 10/07/2026 e uma **entidade filha de 4 campos** (`Cad_Participante_Situacao_Cnpj_Motivo`); o **Anexo II da IN 2.333 não é carregado** (é atendimento na Receita); os **Anexos I e II da Lei 10.485** (51 + 15 = **66 linhas provisórias**) entram em **uma lista só** (`autopecas_lei_10485`), que serve à suspensão do IPI e ao regime de PIS/Cofins. O **191** registra as suas respostas (D-N513) e desenha o **liga e desliga do IPI**: **dois valores** (`ipi_suspensao` e `ipi_apuracao`) em `modulo_fiscal_opcional`, por empresa ou filial, **com vigência**, sem campo nem entidade nova. Confere a **IN RFB 2.295/2025 (Confia)** com o desenho do bônus e **corrige duas leituras minhas** (o bônus do Confia cai **a partir do período de apuração** do ADE de exclusão; os 12 meses contam **da publicação do ADE de admissão**), e lê o **ADE DRF/SOR 658/2026 (REIDI)**, com **1 lacuna** (a data de conclusão do projeto).

## 2.8 Regras que valem para o motor inteiro

1. **O ERP só registra**; o arquivo da EFD é **gerado dos dados**.
2. **A chave das tabelas do validador é código mais início da vigência**, nunca o código sozinho.
3. **Tabelas e catálogos têm vigência e situação do dado** (`provisorio` até o contador validar).
4. **O que só certos negócios usam entra por habilitação da empresa**, não por padrão.
5. **CBS, IBS e IS não são apurados na EFD-ICMS/IPI** (FAQ 19.1), e o **valor líquido da NT 2026.008 não alimenta a EFD** (usa-se o bruto).
6. **A tabela por UF de regras do 1601 só tem carga das UFs em que a Receita deu a regra**; nas outras o ERP **avisa**.

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao motor (medido na revisão 73)

O critério é meu: contei as entidades **que os oito documentos criam ou alteram e que só existem para este motor**, mais o núcleo de apuração, CIAP, ST e EFD que eles citam. **Fora da contagem**, por serem de **outros destinos** ou **compartilhadas**: `Mov_Apuracao_Tributo_Item`, `Mov_Credito_Fiscal` e `Mov_Credito_Fiscal_Aplicacao` (de todos os tributos); as notas fiscais de entrada e saída, as referenciadas e seus itens (**MO-05**); `Mov_Nfse_*` e `Mov_Iss_Fixo_Apuracao` (**MO-06**); `Mov_Bpe*` (documento 164, **MO-05**); `Mov_Nota_Fiscal_Entrada_Item_Tanque` e as entidades do Bloco 1 de combustíveis (**MD-03**); `Cad_Empresa_Programa_Conformidade`, `Mov_Condicao_Devedor_Contumaz`, `Mov_Parcelamento_Tributario` e o bônus da CSLL (**MO-08** e **MO-09**); e os cadastros gerais (`Cad_Participante*`, `Cad_Produto_Servico*`, `Cad_CFOP`, `Cad_Cst`, `Cad_Municipio`, `Cad_Estado` e outros). **Limite:** a contagem parte dos **nomes citados nos documentos** e da lista de entidades novas das revisões 30 e 32 (documento 14); uma entidade do motor que nenhum dos oito cite **não está aqui**.

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Apuração do ICMS, do IPI e do ISS do DF | 13 | 169 | 23 |
| B. Ajustes, benefícios, códigos de receita e tabelas do validador | 11 | 123 | 31 |
| C. Substituição tributária: complementos, ressarcimento e inventário | 10 | 117 | 28 |
| D. CIAP (crédito do ativo permanente) | 7 | 80 | 16 |
| E. Registro 1601, Bloco K, utilidades e catálogos do leiaute | 8 | 75 | 9 |
| F. Lacunas setoriais da EFD (exportação, cupom, SAT, Convênio 115, bilhetes, GIAF, DCTA e outras) | 30 | 274 | 83 |
| G. Cadastro do CNPJ, suspensão do IPI e REIDI (documentos 189 a 191) | 4 | 57 | 17 |
| **Total** | **83** | **895** | **207** |

**Entidades por grupo.** **A.** `Mov_Apuracao_Icms_Proprio`, `Mov_Apuracao_Icms_St`, `Mov_Apuracao_Icms_Difal`, `Mov_Apuracao_Icms_Subapuracao`, `Mov_Apuracao_Ipi`, `Mov_Apuracao_Tributo_Item_Parcela_Icms`, `Mov_Apuracao_Obrigacao_Recolher`, `Mov_Apuracao_Processo_Referenciado`, `Mov_Apuracao_Iss_Df`, `Mov_Apuracao_Iss_Deducao_Df`, `Mov_Nota_Iss_Df_Complemento`, `Mov_Iss_Df_Conta_Cosif`, `Cad_Iss_Df_Valor_Uniprofissional`. **B.** `Mov_Apuracao_Ajuste`, `Mov_Apuracao_Ajuste_Detalhe`, `Mov_Apuracao_Ajuste_Documento`, `Mov_Apuracao_Informacao_Adicional`, `Mov_Nota_Ajuste_Documento`, `Cad_Icms_Codigo_Ajuste`, `Cad_Icms_Beneficio_Ajuste_Codigo`, `Cad_Icms_Informacao_Adicional_Codigo`, `Cad_Icms_Obrigacao_Recolher`, `Cad_Beneficio_Fiscal_Icms`, `Cad_Efd_Codigo_Estadual`. **C.** `Mov_Icms_St_Complemento_Entrada`, `Mov_Icms_St_Complemento_Saida`, `Mov_Icms_St_Complemento_Saida_Entrada`, `Mov_Icms_St_Complemento_Devolucao_Saida`, `Mov_Icms_St_Ressarcimento`, `Mov_Icms_St_Ressarcimento_Consolidado`, `Mov_Nota_Fiscal_Saida_Item_St_Informacao`, `Mov_Nota_Fiscal_Icms_St_Uf_Recolhimento`, `Mov_Inventario_Item_Complemento_St`, `Mov_Inventario_Item_Tributacao`. **D.** `Mov_Ciap_Bem`, `Mov_Ciap_Bem_Item`, `Mov_Ciap_Apuracao_Periodo`, `Mov_Ciap_Apropriacao`, `Mov_Ciap_Apropriacao_Outro_Periodo`, `Mov_Ciap_Movimentacao`, `Mov_Ciap_Movimentacao_Documento`. **E.** `Cad_Efd_1601_Regra_Uf`, `Cad_Bloco_K_Exigencia_Registro`, `Cad_Utilidade_Classificacao_Efd`, `Mov_Nota_Fiscal_Utilidade`, `Cad_Faixa_Consumo_Sped`, `Cad_Informacao_Complementar_Fiscal`, `Cad_Observacao_Lancamento_Fiscal`, `Mov_Nota_Observacao_Lancamento`. **F.** `Mov_Exportacao_Declaracao`, `Mov_Nota_Fiscal_Saida_Item_Exportacao`, `Mov_Valor_Agregado_Municipio`, `Mov_Documento_Dispositivo_Utilizado`, `Mov_Documento_Dispositivo_Cancelado`, `Mov_Dcta_Apuracao`, `Cad_Efd_Giaf_Campo`, `Mov_Efd_Giaf_Apuracao`, `Mov_Efd_Giaf_Valor`, `Cad_Equipamento_Fiscal`, `Mov_Ecf_Reducao_Z`, `Mov_Ecf_Reducao_Z_Tributo`, `Mov_Ecf_Reducao_Z_Totalizador`, `Mov_Ecf_Reducao_Z_Totalizador_Item`, `Mov_Ecf_Reducao_Z_Analitico`, `Mov_Convenio115_Consolidacao`, `Mov_Convenio115_Consolidacao_Analitico`, `Mov_Convenio115_Consolidacao_Uf`, `Mov_Sat_Resumo_Observacao`, `Mov_Sat_Resumo_Ajuste`, `Mov_Nota_Fiscal_Documento_Arrecadacao`, `Mov_Nota_Fiscal_Fatura_Comercial`, `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms`, `Mov_Nota_Fiscal_Saida_Combustivel_Transporte`, `Mov_Nota_Fiscal_Entrada_Item_Lote`, `Mov_Bilhete_Passagem_Consolidado`, `Mov_Bilhete_Passagem_Cancelado`, `Mov_Bilhete_Passagem_Municipio`, `Mov_Nota_Fiscal_Saida_Terminal_Faturado`, `Mov_Cte_Simplificado_Prestacao`. **G.** `Cad_Participante_Situacao_Cnpj_Motivo`, `Cad_Empresa_Modulo_Opcional`, `Cad_Habilitacao_Regime_Especial`, `Cad_Lista_Legal_Item`.

**Entidades compartilhadas que entraram na contagem:** `Cad_Lista_Legal_Item` (a lista legal serve também ao MO-08) e `Cad_Empresa_Modulo_Opcional` (o liga e desliga serve a vários módulos), `Cad_Habilitacao_Regime_Especial` (o REIDI e outros regimes). **Campos que este motor acrescenta a entidades de outros módulos** não estão contados: os de `Mov_Nota_Fiscal_Saida` (6), `Mov_Nota_Fiscal_Saida_Item` (6), `Mov_Nota_Fiscal_Entrada_Item` (2), `Mov_Cte` (4), `Mov_Titulo_Baixa` (instituição de pagamento, intermediador e classe de incidência do 1601), `Cad_Instituicao_Financeira.ID_Participante`, `Cad_Filial_Perfil_Fiscal.Informa_Ordem_Producao_Bloco_K` e os campos do documento 168 em notas, ST, CIAP, estoque e IPI (revisões 30 e 32).

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| Cobertura do guia v3.2.4 (167) | nenhuma entidade (conferência) | D-N457 e D-N459 |
| Lacunas G1 a G14: 11 entidades novas e 26 alteradas (168) | 30 (relatório 169) | D-N460, D-N461 e D-N467 |
| Tabelas do validador: 4 entidades novas e domínios novos (172) | 32 (relatório 178) | D-N474 e D-N479 |
| Lacunas setoriais G15 a G19: 27 entidades novas e 5 domínios (175) | 32 (relatório 178) | D-N480 e D-N488 |
| FAQ da Receita v7.8: `Cad_Efd_1601_Regra_Uf` e campos na baixa e na filial (176) | 32 (relatório 178) | D-N481 a D-N484, D-N486 e D-N487 |
| Situações do CNPJ, 24 motivos, art. 51, suspensão do IPI e a lista da Lei 10.485 (189 e 190) | 35 (relatório 195) | D-N511, D-N512 e D-N513 |
| Liga e desliga do IPI, Confia e REIDI (191) | 35 (relatório 195) | D-N514, D-N515 e D-N522 |

## 3.3 O que não está no dicionário

- Os **18 avisos do Motor** dos documentos 175 e 176: registrados no anexo do documento 10, **não programados**.
- A **tabela de cClass da NFGás** (parte da Q175-9): segue aberta.
- A **retenção na fonte do art. 3º, § 3º, da Lei 10.485** (0,1% de PIS e 0,5% de Cofins, quinzenal): fica **para depois**, com o contador (Q190-5).
- A **tabela de enquadramento legal do IPI**: a Receita ainda não publicou (FAQ); o campo `COD_ENQ` do C170 fica vazio.
- O **Anexo II da IN 2.333** (documentos e orientações por natureza jurídica): **não carregado** (Q190-2).
- O **Bloco 1 de combustíveis e usina** (1300 a 1391) e o C171: no **MD-03**.
- **A EFD-ICMS/IPI nunca foi gerada nem validada no PVA da Receita** pelo ERP.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Nenhuma pergunta dos oito documentos está aberta com você no 38, seção 1.** Ficam, à equipe (38, seções 3.11, 3.13 e 3.14), **sem bloqueio**:

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q172-E1** | Há um arquivo de cBenef (por exemplo o da NF-e) para comparar com os códigos de ES e DF da informação adicional? | Confirma a ligação opcional da Q172-1 e dá a conferência |
| **Q172-E2** | Há interesse em relacionar o valor por profissional do DF ao ISS fixo do DF? | Sem interesse, o valor só é guardado |
| **Q172-E3** | Conferir os códigos de energia, água e gás (CLASCONS) com a fonte do documento 43: quem confere a diferença? | A carga só lista |
| **Q172-E4** | Em que UFs a Mlegate tem clientes? | A lista decide quais tabelas de UF o contador valida primeiro; pela D-N68, o que é só de um regime entra quando há cliente |
| **Q172-E5** | Como o validador novo chega à equipe (download manual do PVA, pacote do portal)? | Define a rotina de recarga e o aviso de «tabela mais nova disponível» |
| **Q175-E1** | A Mlegate (ou algum cliente) recebe nota modelo 02 **só consolidada**, sem as notas individuais? | Não há caso conhecido; fica sem estrutura |
| **Q175-E2** | `Mov_Cte` aceita o BP-e (modelo 63), sem `COD_PART`, `SUB` e `IND_FRT`? | A verificar |
| **Q175-E3** | Pela Q172-C1 («só o Guia»), as linhas dos catálogos do validador que o Guia não traz ficam com `Tabela_Origem` do validador. Está correto? | Sim |
| **Q176-E1** | A baixa de título por retorno bancário já traz a instituição do repasse? | A verificar |
| **Q176-E2** | A baixa por cartão ou por marketplace chega com a credenciadora? | A verificar |
| **Q176-E3** | A entrada em estoque por transferência acontece na entrada física da nota ou na saída da origem? | Na entrada física (FAQ 16.3.1.19) |
| **Q176-E4** | O Motor distingue produção sem ordem de ordem sem apontamento? | A verificar |
| **Q176-E5** | Cada conta contábil de banco corresponde a **uma só** conta bancária (para achar a filial que informa o 1601)? | Sim; se não, a baixa precisa apontar a conta bancária |

**Do contador, no documento 188:** Parte 4, **C180 a C185** (documento 172), **C197 a C204** (documento 175) e **C205** (documento 176); Parte 6, **C216 a C222** (documentos 189 a 191: art. 51 da IN 2.119, preponderância exportadora e produtora, enquadramento legal do IPI e extinção da suspensão, a lista da Lei 10.485, os motivos de suspensão do CNPJ, o Confia e o REIDI). **Limite:** não conferi quais delas o contador já respondeu; vale o 188.

*Nenhuma pergunta nova nasceu desta reunião.*

# 5. Fontes oficiais lidas e limites

**Lidas nos documentos de origem** (por quem os escreveu): Guia Prático da EFD-ICMS/IPI v3.2.4 (30/07/2026, e as v3.2.1 a 3.2.3 nas suas mudanças), as **197 tabelas do validador** (204 arquivos em 13 lotes), o **FAQ v7.8** da Receita (132 páginas, 08/10/2026), as **INs RFB 2.119, 2.324, 2.308, 2.333 e 2.295** (esta com as INs 2.317 e 2.328), a **Lei 10.485/2002**, a **LC 225/2026**, e o **ADE DRF/SOR 658/2026**.

**Limites que valem para tudo acima:**

1. **As leituras de norma são minhas e não foram conferidas** com o contador nem no Diário Oficial, salvo onde o documento de origem diz o contrário. O documento 189 diz que leu as normas nos portais Normas da Receita e Planalto, **não no DOU**.
2. **Este resumo vem do início de cada documento, das tabelas-resumo e das respostas registradas.** Eu **não reli os cerca de 430 KB de texto** das origens para esta página; vale sempre o texto das origens.
3. **A conferência do 167 foi feita contra a revisão 29** (1.020 entidades); as lacunas que ele aponta foram desenhadas depois (168, 172, 175 e 176) e já entraram. **Não reconferi** o guia contra o dicionário de hoje.
4. **A contagem de 56% de cobertura** é do 167 e vale para a revisão 29, não para a revisão 73.
5. **A carga da natureza do código de receita (Q172-6) não bate com a medição do documento 172** (703 de 1.935 códigos com um termo reconhecível): a lista de palavras original não sobreviveu e a consolidação usou uma reconstruída, com **730 das 2.162 linhas**. A sugestão é **provisória e visível**, e a classificação é de uma pessoa (D-N488, leitura 2).
6. **Os documentos deste destino foram escritos entre 03 e 09/11/2026.** Cada um traz no topo o que foi aplicado depois; **a seção 3.2 e a nota do topo valem sobre o texto antigo**. As contagens antigas (por exemplo «1.020 entidades», «1.135 entidades e 12.739 campos») valem para a data do documento; as de hoje estão na seção 3.1.
7. **A lista de entidades da seção 3.1 é medida por citação** e pode estar incompleta.
8. **Documentos de ICMS e IPI que continuam em outros destinos:** o 43 (tabelas externas do SPED), no **MO-07**; os de combustíveis (170, 171, 173, 194 e 218), no **MD-03**; os do automotivo (202, 204 a 207, 209, 215, 235, 238 e 239), no **MD-02**; o 177 (transação de cartão), no **MD-01**; o 160 e o 155 (parâmetros das obrigações), no **MO-15**; as consolidações das revisões 30 a 35 (169, 174, 178, 195 e outras), nos **R2** e **R3**.

# Origem: documento 167

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Cobertura do dicionário contra o Guia Prático da EFD-ICMS/IPI v3.2.4 — Documento 167

*Resposta à sua pergunta de 03/11/2026: o desenho já cobre a entrega do Guia v3.2.4 (30/07/2026)? Conferi registro a registro. Nada deste documento entrou no dicionário; só entra com o seu "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resposta curta

**Cobre em parte.** O desenho cobre bem os blocos E (apurações), G (CIAP), H (inventário) e K (produção e estoque), o núcleo do C100 e o C500 com NF3e e NFGás de entrada. Mas **não cobre inteiro**: de 270 registros do guia, **151 estão cobertos ou saem por derivação (56%)**, **92 estão parciais** (faltam campos) e **28 não têm onde guardar o dado**.

Eu tinha registrado "nada a aplicar" porque li a sua frase como afirmação. Era pergunta, e a conferência de verdade mostra lacunas. Corrigi os documentos 14, 38 e 166 (seção 7).

Os pontos que mais pesam, em ordem:

1. **Campos novos do leiaute 2027** (o guia 3.2.3 já os traz, com vigência a partir do período de janeiro de 2027): `IND_BENEFICIO` em C197, C597, D197, D737, E111, E220 e 1921, e a nota de crédito por redução (`COD_SIT` 09 e 10, exceção 12 do C100). **Não existem no dicionário.** O ERP nasce em 2026, então eles têm de estar prontos.
2. **ICMS-ST, FCP e DIFAL por item e o núcleo de ressarcimento de ST** (C101, C170, C176, C180 a C186, C191, 1250 e 1255): faltam valores unitários, alíquota de ST, FCP por item e a partilha DIFAL por item.
3. **Processo e histórico nas obrigações a recolher** (E116, E250, E316 e 1926): faltam `IND_PROC`, `PROC` e `TXT_COMPL`.
4. **Documentos referenciados e ajustes de documento fora do ERP** (C113, C114, C116, E113, E240, E313, E531): só se guarda a chave, e o guia pede modelo, série, número, data e participante.
5. **Blocos setoriais** (combustíveis, usina, DCTA, GIAF, faixa de documentos, exportação detalhada, controle de créditos, ECF/cupom em termos de ICMS, bilhetes de passagem): 13 registros do Bloco 1 e 9 do Bloco D estão sem estrutura. Você aprovou em 05/10/2026 que "todas as lacunas da EFD entram agora", por parâmetro de habilitação por empresa. A conferência de 05/10 olhou as lacunas dos blocos B, D, E, G, H e K num nível mais geral; o Bloco 1 e boa parte do C e do D só agora foram conferidos campo a campo.

## 2. Como conferi

Li o guia inteiro (270 registros, 1.843 campos) e comparei, registro a registro, com o dicionário da revisão 29 (1.020 entidades). Seis conferências paralelas, uma por bloco, cada uma com a tabela por registro (anexos A a F). Julguei pelas **suas regras**: o ERP só registra, o arquivo é gerado dos dados (não exige tabela espelho por registro), registros de abertura, encerramento, totais e analíticos contam como **derivados** quando a origem existe, e parâmetro com vigência, sem valor escondido.

Vereditos: **coberto** (cada campo tem origem), **coberto por derivação**, **parcial** (faltam campos) e **ausente** (não há onde guardar).

Limites da conferência, para você pesar o resultado:

- A listagem do dicionário que usei **corta as listas de valores longas** (enumerações). Onde o veredito dependia de um valor cortado, o anexo diz.
- **Não conferi as cargas** das tabelas oficiais (4.1.2, 5.3, 5.5, 5.6, 5.7, 5.9.1, 4.4.6 e cClass da NF3e e da NFGás). O documento 43 já diz que várias não foram carregadas; isso é pendência de carga, não de desenho.
- A extração do guia em texto perdeu alguns campos; os agentes conferiram esses no guia completo.
- A contagem por registro é aproximada (alguns registros foram avaliados em grupo).

## 3. Resultado por bloco

| Bloco | Registros | Cobertos | Por derivação | Parciais | Ausentes |
|---|---|---|---|---|---|
| 0, B, 9, G e H | 53 | 26 | 20 | 7 | 0 |
| C, parte 1 (C001 a C197) | 36 | 7 | 3 | 22 | 4 |
| C, parte 2 (C300 a C897) | 47 | 9 | 18 | 18 | 2 |
| D | 49 | 4 | 15 | 20 | 9 (6 são modelos obsoletos desde 2019) |
| E e K | 49 | 26 | 10 | 13 | 0 |
| 1 | 38 | 5 | 8 | 12 | 13 |
| **Total** | **272** | **77** | **74** | **92** | **28** |

O total passa de 270 porque alguns registros aparecem em dois grupos. Leitura: **E, G, H e K estão sólidos** (os ajustes são localizados). O **Bloco C** tem a maior parte dos parciais, porque o C170, o C176 e o ressarcimento de ST cobrem o dado principal mas faltam campos do leiaute novo. O **Bloco 1** concentra os ausentes, todos setoriais.

## 4. O que mudou nas versões 3.2.3 e 3.2.4

| Mudança do guia | Situação no dicionário |
|---|---|
| **3.2.4**: Nota Orientativa 2026.001, escrituração da NFGás modelo 76 em C500, C510 e C590 | **Coberta no essencial**: `Mov_Nfgas_Entrada` e filhas (revisão 29), chave em texto, C590 derivável. **Faltam**: `ENER_INJET` e `OUTRAS_DED` (C500 campos 39 e 40), o mapa do cClass para o campo da EFD que ele alimenta (como já existe para a NFCom), a tabela cClass (Q165-12) e a regra "NFGás só finalidade 1 e 2", que o dicionário não mostra. |
| 3.2.3: CNPJ de N para C (0000, 0100, 0150, C115, C175, 1320) | **Atendida** onde há campo (`Documento_Principal` do participante). **Falta** o CNPJ da concessionária no C175 (não há campo). |
| 3.2.3: chave de documento eletrônico de N para C (B020, C100, C113, C116, C176, C181, C186, C465, C500, C800, D100, D700, E113, E240, E313, E531, G130, 1105, 1110, 1210, 1923) | **Atendida**: `Chave_Acesso` é texto de até 50 posições. Ressalva: onde o documento não está no ERP, só a chave não basta (item 4 da seção 1). |
| 3.2.3: `IND_BENEFICIO` (C197, C597, D197, D737 campo 09; E111, E220, 1921 campo 05) | **Ausente.** Vigência: leiaute 2027 (subseção 16 do guia), obrigatório a partir do período de janeiro de 2027. |
| 3.2.3: `COD_PROD` no C180 (campo 12) | **Ausente.** |
| 3.2.3: `COD_SIT` 09 e 10 (nota de crédito por redução) e exceção 12 do C100 | **Depende da carga e do desenho.** A situação do documento é a tabela 4.1.2 em `Cad_Classe_Sistema`; falta confirmar os valores 09 e 10 na carga, e a finalidade da nota de entrada não tem "crédito" nem "débito". A exceção 12 vale a partir de 01/01/2027. |
| 3.2.3: validações de C500 campo 38, D700 campo 30, D530 campo 05, D100 campo 25, totais de E110, E210, E310 e 1920 | **Totais cobertos.** D100 campo 25: faltam os municípios sentinela 9999999 e 9999998 e a regra com vigência (9999998 vedado de 2027 em diante). |
| 3.2.2: `VL_DOC` do C100 inclui IBS/CBS exceto em 2026; documento só com IBS/CBS não se escritura | **Coberta**: o valor total é "tal como emitido" e o item não soma IBS, CBS e IS. |
| 3.2.1: `SER` do D700 de N para C | **Atendida** (série em texto). |

## 5. As lacunas, agrupadas

As lacunas vêm dos seis anexos. Ordenei por quando passam a ser exigidas ou por quão comum é o caso. Cada proposta segue o padrão do projeto: parâmetro com vigência, sem valor escondido, aviso e não bloqueio.

### 5.1 Obrigatórias a partir de janeiro de 2027 (leiaute 2027)

**G1. Indicador de benefício (`IND_BENEFICIO`).** Valores 0, 1, 2, 3 e 9; obrigatório quando o terceiro dígito do código de ajuste não é 9. Proposta: campo `Indicador_Beneficio` em `Mov_Apuracao_Ajuste` (E111, E220, 1921) e em `Mov_Nota_Ajuste_Documento` (C197, C597, D197, D737), com **sugestão por código de ajuste** em `Cad_Icms_Codigo_Ajuste` (padrão por código e UF, com vigência a partir de 01/01/2027).

**G2. Nota de crédito por redução (`COD_SIT` 09 e 10, exceção 12 do C100).** Confirmar 09 e 10 na tabela 4.1.2 e acrescentar a finalidade "nota de crédito de redução" na nota de entrada, com a regra de que o documento de terceiros entra como saída (`IND_OPER` 1, `IND_EMIT` 1).

**G3. Município sentinela e regra do D100 campo 25.** Aceitar 9999999 (exterior) e 9999998 (origem do CT-e simplificado) em `Cad_Municipio` sem o prefixo de UF, e guardar a regra "9999998 vedado a partir de 2027" em `Cad_Obrigacao_Leiaute_Campo.Valores_Validos` com vigência.

**G4. Obrigatoriedade por entrada e por saída.** `Cad_Obrigacao_Leiaute_Campo.Eh_Obrigatorio` é um só booleano; o guia distingue entrada, saída e "opcional condicional". Proposta: duas colunas (entrada e saída) com vigência.

### 5.2 De uso comum (empresa industrial ou comercial)

**G5. ICMS-ST, FCP e DIFAL por item.** Faltam alíquota do ST (`pICMSST`), FCP próprio, FCP do ST e FCP retido por item, e a partilha DIFAL por item (destino, remetente, FCP de destino). Atinge C101, C170, C191, D101, D731 e D761. Proposta: declarar as parcelas em `Cad_Imposto` (ICMS destino, ICMS remetente, FCP) e dar a cada linha de `Mov_Apuracao_Tributo_Item` um **tipo de parcela**.

**G6. Núcleo de ressarcimento e complemento de ST (C176, C180, C181, C185, C186, C330, C380, C430, C480, C815, C880, 1250, 1255).** Os valores unitários por movimento e de estoque médio não têm entidade; `Mov_Icms_St_Ressarcimento` segue o leiaute antigo do C176. Faltam também `COD_RESP_RET`, `COD_DA` e `NUM_DA`, a NF-e da retenção, base e alíquota do ICMS próprio da última entrada, `COD_PROD` (cProd do fornecedor, campo novo do C180) e os cinco valores da consolidação do 1255 com a tabela 5.7 de motivos.

**G7. Processo e histórico nas obrigações a recolher (E116, E250, E316, 1926).** Faltam `IND_PROC`, `PROC` e `TXT_COMPL`; `Numero_Processo` tem 15 posições (o guia admite 60); `Mes_Referencia` deve ser obrigatório.

**G8. Documentos referenciados e ajustes de documento fora do ERP (C113, C114, C116, C115, E113, E240, E313, E531).** Falta guardar modelo, série, subsérie, número, data de emissão, participante, equipamento e COO. Proposta: campos opcionais nas entidades de referência e de ajuste de documento, obrigatórios quando não há documento no ERP.

**G9. CIAP (G130).** O documento de saída (alienação e transferência, `TIPO_MOV` AT e outros) não tem ligação, e `Mov_Ciap_Bem.ID_Item_Nota_Entrada` é obrigatório, o que impede bem que entrou antes do ERP.

**G10. Bloco K.** (a) **K200 com `IND_EST` 1 e 2**: nada alimenta o material de terceiros em poder da Mlegate nem o próprio em poder de terceiros, e os documentos 04 e 06 se contradizem sobre o assunto; (b) K235 e K255 sem origem para a data de consumo; (c) obrigatoriedade dos registros do K por tipo de leiaute (tabela do K010) está escondida no código, não em parâmetro; (d) IPI decendial: `Mov_Apuracao_Ipi` só tem a competência, faltam as datas do decêndio (E500, K100).

**G11. Rótulos trocados em `Mov_Apuracao_Ipi`.** `Ipi_Recolher` e `Saldo_Credor_Transportar` estão com `VL_SD_IPI` e `VL_SC_IPI` invertidos nas descrições, e `Estornos` mistura `VL_OD_IPI` e `VL_OC_IPI`. É correção de descrição e separação de coluna.

**G12. CT-e simplificado (D130, desde janeiro de 2025).** Falta o detalhe por entrega (município de origem e destino, valor, componentes, documentos), a classe do componente de valor, o redespachado e `IND_FRT_RED`.

**G13. ISS no DF (Bloco B).** B020 sem `VL_MAT_TER`, `VL_SUB` e `VL_DED_BC` por documento (hoje só como total em `Mov_Apuracao_Iss_Df`, o que contraria "o ERP só registra"); B510 sem cadastro do profissional não habilitado e sem a regra de `IND_ESC`; B350 (instituição financeira) sem `QTD_OCOR`, `COD_SERV` e o vínculo com o COSIF.

**G14. NF3e e NFGás (C500).** `ENER_INJET` e `OUTRAS_DED`, e o mapa do cClass para o campo da EFD que ele alimenta (como já existe para a NFCom em `Cad_Nfcom_Classificacao_Servico`).

### 5.3 Setoriais (entram por habilitação por empresa, como você aprovou em 05/10)

**G15. Bloco 1.** Combustíveis (1300 a 1370: tanque, bomba, lacre, bico, medição e aferição), usina (1390 e 1391), faixa de documentos utilizados e cancelados (1700 e 1710), DCTA (1800), GIAF (1960 a 1980), valores agregados (1400, com a tabela 5.9.1), exportação detalhada (1100 e 1110: `IND_DOC`, `DT_DE`, `DT_RE`, `CHC_EMB`, `DT_CHC`, `TP_CHC`, `NR_MEMO`), controle de créditos (1200 e 1210: vínculo com o código 5.1.1, `CRED_RECEB`, tabela 5.5, `NR_DOC`, `CHV_DOCe`) e energia (1510: `IND_REC` e participante).

**G16. Cupom e ECF em termos de ICMS.** C420 (totalizadores parciais, tabela 4.4.6), C460, C465 e C470 (cupom), ICMS por totalizador na Redução Z (`Mov_Ecf_Reducao_Z_Tributo` só traz PIS e Cofins), C300 a C395 (nota modelo 02), C591 (FCP por item), C700, C895 e C897.

**G17. Combustíveis na entrada (C165, C171) e outros do C.** C112 (documento de arrecadação), C165 (`NR_PASSE`, `TEMPER`, motorista), C171 (tanque de recebimento), C179 (repasse, dedução e complemento de ST), C173 (`IND_MED`, `TP_PROD`), C178 (`CL_ENQ`), C140 (`IND_TIT`, `NUM_TIT`), C130 (`VL_SERV_NT`, IRRF e previdência), C105 (`UFST`).

**G18. Transporte de passageiros, comunicação e BP-e.** BP-e modelo 63 (sem estrutura); D300 a D420 (bilhetes e resumo de movimento diário); D500, D510 e D530 na saída (modelos 21 e 22); D695 e D696 (Convênio ICMS 115/03); D160 a D162 para CTRC em papel.

**G19. Cadastros.** 0220 (`COD_BARRA` por unidade convertida), H010 (`TXT_COMPL` e `COD_CTA`), e a consolidação do H005 por filial.

### 5.4 O que não é lacuna

O guia proíbe os modelos 07, 09, 10, 11, 26 e 27 com data de 2019 em diante, e o ERP nasce em 2026; por isso D110, D120, D140, D150, D170, D180 e parte de D160 a D162 **não precisam ser desenhados**. Também não desenhar o 0210 (revogado em 2021) nem o C495 (obsoleto desde 2014). Registros de abertura, encerramento e totais (X001, X990, 9900, 9990, 9999, C190, E110, E210 e E310) saem por derivação.

## 6. Perguntas para você

**Q167-1.** As lacunas G1 a G14 são de uso comum ou obrigação de 2027: posso desenhar todas na próxima revisão? *(Minha recomendação: sim.)*

**Q167-2.** As lacunas setoriais (G15 a G19) entram **todas agora**, por habilitação, como você decidiu em 05/10, ou só as que a Mlegate usa de fato? Se souber quais negócios a Mlegate tem (venda a consumidor com nota 02, ECF ou SAT, combustível, usina, fornecimento de energia, gás ou água, transporte de passageiros, Convênio 115), digo o que cai fora.

**Q167-3.** K200 com `IND_EST` 1 e 2 (documentos 04 e 06 se contradizem): (a) tratar o material de terceiros como movimento de estoque de propriedade de terceiros, sem valor, com participante; ou (b) calcular o saldo por nota (remessa menos consumo menos retorno)? *(Recomendo (a), porque o inventário H010 também precisa do mesmo saldo.)*

**Q167-4.** Nota de crédito por redução (G2): acrescento uma finalidade própria na nota de entrada e uma regra de que o documento de terceiros entra como saída, ou prefere tratar o caso só como situação do documento (`COD_SIT` 09 e 10)?

**Q167-5.** Tabelas oficiais ainda não carregadas (4.4.6, 5.3, 5.5, 5.6, 5.7, 5.9.1 e o cClass da NF3e e da NFGás): você manda os arquivos ou eu monto a carga de partida pelo guia e marco como provisória?

**Q167-6.** O Bloco 1 de combustíveis e usina (1300 a 1391) é grande (cadastros de tanque, bomba, bico e lacre, mais leituras diárias). Desenho em uma revisão só, ou separo em uma revisão própria?

## 7. O que corrigi nos documentos anteriores

- **Documento 14, D-N457 (item 4)**: tinha "nada a aplicar" para o guia. Agora diz que a conferência mostrou lacunas e remete a este documento.
- **Documento 38**: o guia passa a constar como pendência (lacunas e perguntas Q167-1 a Q167-6).
- **Documento 166, seção 4**: a linha do guia da EFD-ICMS/IPI foi corrigida.

---

## Anexos: tabelas por registro

Os anexos abaixo são a conferência bruta de cada agente. As tabelas por registro dizem, para cada registro do guia, o veredito, onde está no dicionário e quais campos faltam. Mantive o texto como veio, sem reescrever, para você poder conferir.



## Anexo A — Blocos 0, B, 9, G e H


Escopo: 53 registros (bloco 0: 23; bloco B: 13; bloco 9: 4; bloco G: 7; bloco H: 6).
Fontes: `guide_A.txt` (completado com `/tmp/efd324.txt` onde a extração perdeu campos: 0000 campos 09 UF, 10 IE e 12 IM; 0150 campo 07 IE; 0500 campo 05 NIVEL) e `dict_dump.txt`.
Critérios: regras do projeto (o ERP só registra; derivados contam como COBERTO-DERIVADO se a origem existe; parâmetros por empresa/filial com vigência).

###### Resumo por veredito

| Veredito | Qtde | Registros |
|---|---|---|
| COBERTO | 26 | 0000, 0002, 0005, 0015, 0100, 0150, 0190, 0200, 0205, 0206, 0221, 0300, 0305, 0450, 0460, 0500, 0600, B460, B470, B500, G110, G125, G126, G140, H020, H030 |
| COBERTO-DERIVADO | 20 | 0001, 0175, 0400, 0990, B001, B025, B030, B035, B420, B440, B990, 9001, 9900, 9990, 9999, G001, G990, H001, H005, H990 |
| PARCIAL | 7 | 0210 (obsoleto), 0220, B020, B350, B510, G130, H010 |
| AUSENTE | 0 | nenhum |

###### Bloco 0

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam |
|---|---|---|---|---|
| 0000 | Abertura do arquivo e identificação da entidade | COBERTO | `Mov_Escrituracao_Arquivo` (DT_INI/DT_FIN = Periodo_Inicio/Periodo_Fim; COD_FIN = Finalidade original/substituta; COD_VER = Versao_Leiaute, com a tabela `Cad_Obrigacao_Leiaute_Versao` e `Cad_Obrigacao_Acessoria` = SPED_FISCAL; ID_Filial). NOME, CNPJ/CPF, UF, COD_MUN, IE, IM, SUFRAMA vêm de `Cad_Filial.ID_Participante` → `Cad_Participante` (Nome_Razao_Social, Documento_Principal), `Cad_Participante_Endereco` (tipo fiscal, ID_Municipio → UF) e `Cad_Participante_Inscricao` (estadual, municipal, suframa). IND_PERFIL e IND_ATIV = `Cad_Filial_Perfil_Fiscal` (ID_Perfil_Efd, ID_Indicador_Atividade_Sped), com vigência. | nenhum (ver dúvida D1 sobre o Convênio 113/04) |
| 0001 | Abertura do bloco 0 | COBERTO-DERIVADO | IND_MOV deriva da existência de dados no bloco | nenhum |
| 0002 | Classificação do estabelecimento industrial | COBERTO | `Cad_Filial_Perfil_Fiscal.ID_Classe_Estabelecimento_Industrial` (CLAS_ESTAB_IND; só quando IND_ATIV = 0) | nenhum |
| 0005 | Dados complementares da entidade | COBERTO | `Cad_Participante.Nome_Fantasia` (FANTASIA), `Cad_Participante_Endereco` fiscal (CEP, Logradouro, Numero, Complemento, Bairro), `Cad_Participante_Telefone` (FONE e FAX por Tipo_Telefone), `Cad_Participante_Email` | nenhum (D2: FANTASIA é opcional no dicionário e obrigatória no guia) |
| 0015 | Contribuinte substituto ou responsável pelo ICMS destino | COBERTO | `Cad_Participante_Inscricao` com Tipo_Inscricao = estadual_substituto (ID_Estado = UF_ST, Numero_Inscricao = IE_ST), uma linha por UF | nenhum |
| 0100 | Dados do contabilista | COBERTO | `Cad_Empresa_Responsavel` (Tipo_Papel = contador, por empresa ou filial, com vigência) → ID_Participante (NOME, CPF, endereço, fone, e-mail) e ID_Participante_Escritorio (CNPJ do escritório, alfanumérico); CRC = ID_Estado_Crc + Numero_Sequencial_Crc | nenhum (D3: confirmar que Numero_Sequencial_Crc guarda o nº de inscrição no CRC e não só a certidão) |
| 0150 | Cadastro do participante | COBERTO | `Cad_Participante` (NOME; CNPJ ou CPF em Documento_Principal por Tipo_Pessoa), `Cad_Pais.Codigo_Bacen` (COD_PAIS, Brasil = 1058), `Cad_Participante_Inscricao` (IE, SUFRAMA), `Cad_Participante_Endereco` (COD_MUN via ID_Municipio, END, NUM, COMPL, BAIRRO). COD_PART é gerado a partir de ID_Participante. | nenhum |
| 0175 | Alteração do cadastro de participante | COBERTO-DERIVADO | Histórico de versões com vigência de `Cad_Participante`, `Cad_Participante_Endereco` e `Cad_Participante_Inscricao` (DT_ALT = Vigencia_Inicio; CONT_ANT = valor da versão anterior; NR_CAMPO = mapeamento do campo) | nenhum |
| 0190 | Unidades de medida | COBERTO | `Cad_Unidade_Medida` (UNID = Sigla; DESCR = Nome) | nenhum (D4: tamanho máximo de Sigla não declarado; guia: 6) |
| 0200 | Tabela de identificação do item | COBERTO | `Cad_Produto_Servico` (COD_ITEM = Codigo_Item, DESCR_ITEM = Descricao, TIPO_ITEM = ID_Tipo_Item_Sped), `Cad_Produto_Servico_Dados_Produto` (COD_BARRA = Gtin; UNID_INV = ID_Unidade_Medida; COD_NCM = ID_Classificacao_NCM; EX_IPI = ID_Ex_Tipi; CEST = ID_Cest), `Cad_Produto_Servico_Codigo_Anterior` (COD_ANT_ITEM), `Cad_Produto_Servico_Dados_Servico` + `Cad_Servico_Tributacao_Nacional` (COD_LST, item da LC 116). COD_GEN deriva dos 2 primeiros dígitos do NCM. ALIQ_ICMS deriva de `Cad_Aliquota` (ICMS interno por UF) pelo Motor de Regras. | nenhum (COD_GEN e ALIQ_ICMS são derivados, sem campo próprio) |
| 0205 | Alteração do item | COBERTO | `Cad_Produto_Servico_Codigo_Anterior` (DESCR_ANT_ITEM = Descricao_Anterior, COD_ANT_ITEM = Codigo_Item_Anterior, DT_INI = Data_Inicio_Uso, DT_FIM = Data_Fim_Uso) | nenhum (D5: Data_Inicio_Uso é opcional; DT_INI é O no guia) |
| 0206 | Código de produto ANP | COBERTO | `Cad_Produto_Anp` (Codigo = COD_COMB) via `Cad_Produto_Servico_Dados_Produto.ID_Produto_Anp` | nenhum |
| 0210 | Consumo específico padronizado (válido até 31/12/2021) | PARCIAL (obsoleto) | `Cad_Estrutura_Producao` e `Cad_Estrutura_Producao_Item` (COD_ITEM_COMP = ID_Produto_Servico_Componente; QTD_COMP = Quantidade_Padrao ÷ Quantidade_Base_Receita) | PERDA (perda/quebra normal percentual; só existe Percentual_Tolerancia_Ajuste, que é outro conceito). Registro revogado; não exigir. |
| 0220 | Fatores de conversão de unidades | PARCIAL | `Cad_Produto_Servico_Conversao_Unidade` (UNID_CONV = ID_Unidade_Origem; FAT_CONV = Fator, com vigência) | COD_BARRA da unidade convertida (OC). Só existe Gtin_Tributavel, que cobre uma única unidade; a conversão não tem GTIN próprio. |
| 0221 | Correlação entre códigos de itens comercializados | COBERTO | `Cad_Produto_Servico_Atomico` (COD_ITEM_ATOMICO = ID_Produto_Servico_Contido; QTD_CONTIDA = Quantidade_Contida) | nenhum |
| 0300 | Cadastro de bens ou componentes do ativo imobilizado | COBERTO | `Cad_Ativo_Imobilizado` (COD_IND_BEM = Codigo_Individual_Bem; IDENT_MERC = Identificacao_Bem; DESCR_ITEM = Descricao; COD_PRNC = ID_Ativo_Principal; COD_CTA = ID_Conta_Contabil), `Mov_Ciap_Bem.Numero_Parcelas` (NR_PARC) | nenhum |
| 0305 | Informação sobre a utilização do bem | COBERTO | `Cad_Ativo_Imobilizado` (COD_CCUS = ID_Dimensao_Contabil_Valor_Centro_Custo; FUNC = Funcao_Bem; VIDA_UTIL = Vida_Util_Meses, com padrão em `Cad_Ativo_Imobilizado_Classe.Vida_Util_Padrao_Meses`) | nenhum |
| 0400 | Natureza da operação/prestação | COBERTO-DERIVADO | `Natureza_Operacao` (texto) nos itens de `Mov_Nota_Fiscal_Entrada_Item` e `Mov_Nota_Fiscal_Saida_Item`; o dicionário diz que o 0400 sai dos textos distintos. COD_NAT é gerado. | nenhum |
| 0450 | Informação complementar do documento fiscal | COBERTO | `Cad_Informacao_Complementar_Fiscal` (COD_INF = Codigo, TXT = Texto) e `Mov_Nota_Fiscal_Informacao_Complementar` | nenhum |
| 0460 | Observações do lançamento fiscal | COBERTO | `Cad_Observacao_Lancamento_Fiscal` (COD_OBS = Codigo, TXT = Texto) e `Mov_Nota_Observacao_Lancamento` | nenhum |
| 0500 | Plano de contas contábeis | COBERTO | `Cad_Conta_Contabil` (DT_ALT = Vigencia_Inicio; COD_NAT_CC = Natureza, em que receita, despesa e custo mapeiam para 04; IND_CTA = Hierarquia; NIVEL deriva da árvore por ID_Conta_Pai; COD_CTA = Codigo; NOME_CTA = Descricao) | nenhum (NOME_CTA é C060; truncar na geração) |
| 0600 | Centro de custos | COBERTO | `Cad_Dimensao_Contabil` (Eh_Centro_Custo) e `Cad_Dimensao_Contabil_Valor` (COD_CCUS = Codigo; CCUS = Descricao; DT_ALT = Vigencia_Inicio) | nenhum (D6: regra dos códigos padrão 1 a 4 quando a empresa não adota centro de custos) |
| 0990 | Encerramento do bloco 0 | COBERTO-DERIVADO | contagem de linhas | nenhum |

###### Bloco B (ISS do Distrito Federal)

A habilitação do bloco por filial está em `Cad_Empresa_Modulo_Opcional` (filial, vigência, "Bloco B do DF").

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam |
|---|---|---|---|---|
| B001 | Abertura do bloco B | COBERTO-DERIVADO | IND_DAD deriva da existência de dados; habilitação em `Cad_Empresa_Modulo_Opcional` | nenhum |
| B020 | Nota fiscal de serviço (entrada e saída) | PARCIAL | IND_OPER = origem em `Mov_Nota_Fiscal_Entrada` (aquisição) ou `Mov_Nota_Fiscal_Saida` (prestação). COD_PART, SER, NUM_DOC, DT_DOC, VL_CONT = Valor_Total, CHV_NFE = Chave_Acesso (texto, 50 posições). COD_MOD via `Cad_Modelo_Documento_Fiscal_Codigo`; COD_SIT via ID_Situacao_Documento. COD_MUN_SERV = ID_Municipio_Incidencia_Iss do item. VL_BC_ISS, VL_ISS e VL_ISNT_ISS (Valor_Desonerado) via `Mov_Apuracao_Tributo_Item` (Imposto = iss). VL_ISS_RT e VL_BC_ISS_RT via Responsabilidade_Tributaria e `Mov_Titulo_Retencao`. COD_INF_OBS via `Mov_Nota_Observacao_Lancamento`. | VL_MAT_TER (material de terceiros) e VL_SUB (subempreitada) por documento: só existem como totais em `Mov_Apuracao_Iss_Df`; nenhum campo na nota. VL_DED_BC: só há Valor_Ajuste_Bc_Issqn na DPS da NFS-e emitida (`Mov_Nfse_Dps`) e os documentos de ajuste em `Mov_Nfse_Ajuste_Bc_Documento`; nota recebida e modelos 01/03/3B/04/08 não têm campo de dedução da base. |
| B025 | Detalhamento por alíquota e item da lista (filho do B020) | COBERTO-DERIVADO | Itens com ID_Servico_Tributacao (COD_SERV = item da LC 116) e `Mov_Apuracao_Tributo_Item` (Base_Calculo_Efetiva, Aliquota_Efetiva, Valor_Tributo, Valor_Desonerado), agrupados por alíquota e item | nenhum (herda a lacuna do B020 para VL_CONT_P quando há dedução) |
| B030 | NF de serviços simplificada (3A), por faixa | COBERTO-DERIVADO | Cada nota 3A lançada em `Mov_Nota_Fiscal_Saida`/`Mov_Documento_Fiscal` com Cad_Serie_Documento_Fiscal; faixa NUM_DOC_INI/FIN e QTD_CANC derivadas por série e data; valores somados | nenhum (D7: depende de o modelo 3A estar na tabela 4.1.1 carregada e de cada nota ser lançada individualmente) |
| B035 | Detalhamento do B030 por alíquota e item | COBERTO-DERIVADO | idem B025, sobre as notas da faixa | nenhum |
| B350 | Serviços prestados por instituições financeiras (COSIF) | PARCIAL | `Cad_Conta_Contabil` (COD_CTD, CTA_ISS = Descricao); `Mov_Desif_Apuracao_Subtitulo` traz receita, base, alíquota e ISS por subtítulo e `Mov_Desif_Balancete.Codigo_Cosif` traz o COSIF (modelagem da DES-IF municipal, não do bloco B) | QTD_OCOR (quantidade de ocorrências na conta); COD_SERV (item da lista por conta); ligação direta conta contábil → CTA_COSIF no plano de contas da própria empresa; COD_INF_OBS. Só se aplica a instituição financeira com estabelecimento no DF. |
| B420 | Totalização dos serviços prestados por alíquota e item | COBERTO-DERIVADO | soma de B025 e B035 | nenhum |
| B440 | Totalização dos valores retidos | COBERTO-DERIVADO | soma do B020 por participante e IND_OPER (VL_CONT_RT, VL_BC_ISS_RT, VL_ISS_RT) | nenhum |
| B460 | Deduções do ISS | COBERTO | `Mov_Apuracao_Iss_Deducao_Df` (IND_DED = Tipo_Deducao; VL_DED = Valor_Deducao; NUM_PROC; IND_PROC = Origem_Processo; PROC = Descricao_Processo; COD_INF_OBS = ID_Observacao; IND_OBR = Obrigacao_Aplicacao) | nenhum |
| B470 | Apuração do ISS | COBERTO | `Mov_Apuracao_Iss_Df` com os 14 campos do guia (VL_CONT a VL_ISS_REC_UNI), um a um, citados pelo nome do guia | nenhum (gravado, não derivado; ver lacuna L2) |
| B500 | Apuração do ISS da sociedade uniprofissional | COBERTO | `Mov_Iss_Fixo_Apuracao` (QTD_PROF = Quantidade_Profissionais; VL_ISS = Valor_Devido); VL_REC = receita mensal somada das notas de saída | nenhum (D8: a entidade é descrita como trimestral e o B500 é mensal) |
| B510 | Uniprofissional, empregados e sócios | PARCIAL | `Cad_Empresa_Profissional_Habilitado` (profissionais habilitados, com CPF e nome pelo participante), `Cad_Empresa_Socio` (IND_SOC), `Cad_Participante_Dados_Pessoa_Fisica.ID_Grau_Instrucao` (IND_ESC por mapeamento do código eSocial) | Profissional NÃO habilitado (empregado sem habilitação, IND_PROF = 1): não há cadastro desse perfil, só dos habilitados. IND_ESC depende de uma regra de mapeamento (nível superior ou médio) que não está definida. |
| B990 | Encerramento do bloco B | COBERTO-DERIVADO | contagem de linhas | nenhum |

###### Bloco 9

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam |
|---|---|---|---|---|
| 9001 | Abertura do bloco 9 | COBERTO-DERIVADO | sempre gerado | nenhum |
| 9900 | Registros do arquivo | COBERTO-DERIVADO | contagem por tipo de registro gerado; `Mov_Escrituracao_Arquivo` guarda o arquivo (ID_Documento_Arquivo, Hash) | nenhum |
| 9990 | Encerramento do bloco 9 | COBERTO-DERIVADO | contagem | nenhum |
| 9999 | Encerramento do arquivo digital | COBERTO-DERIVADO | contagem | nenhum |

###### Bloco G (CIAP)

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam |
|---|---|---|---|---|
| G001 | Abertura do bloco G | COBERTO-DERIVADO | IND_MOV deriva da existência de dados | nenhum |
| G110 | ICMS, ativo permanente, CIAP | COBERTO | `Mov_Ciap_Apuracao_Periodo` (DT_INI/DT_FIN = Competencia; SALDO_IN_ICMS = Saldo_Inicial; SOM_PARC = Total_Parcelas_Apropriadas; VL_TRIB_EXP = Total_Saidas_Tributadas; VL_TOTAL = Total_Saidas; IND_PER_SAI = Indice_Participacao; ICMS_APROP = Icms_Apropriado; SOM_ICMS_OC = Total_Outros_Creditos) | nenhum |
| G125 | Movimentação de bem ou componente do ativo imobilizado | COBERTO | `Mov_Ciap_Movimentacao` (DT_MOV = Data_Movimentacao; TIPO_MOV = Tipo_Movimentacao; VL_IMOB_ICMS_OP/ST/FRT/DIF; NUM_PARC) e `Mov_Ciap_Apropriacao` (VL_PARC_PASS = Valor_Parcela); COD_IND_BEM via ID_Bem → `Mov_Ciap_Bem` → `Cad_Ativo_Imobilizado.Codigo_Individual_Bem` | nenhum (D9: conferir que a enumeração de Tipo_Movimentacao tem os 9 valores SI, IM, IA, CI, MC, BA, AT, PE, OT; o dump trunca a lista) |
| G126 | Outros créditos CIAP | COBERTO | `Mov_Ciap_Apropriacao_Outro_Periodo` (DT_INI, DT_FIM, NUM_PARC, VL_PARC_PASS, VL_TRIB_OC, VL_TOTAL, IND_PER_SAI, VL_PARC_APROP), todos com o nome do guia na descrição | nenhum |
| G130 | Identificação do documento fiscal | PARCIAL | `Mov_Ciap_Bem_Item` → `Mov_Nota_Fiscal_Entrada_Item` → `Mov_Nota_Fiscal_Entrada` (COD_PART, COD_MOD, SERIE, NUM_DOC, DT_DOC, CHV_NFE_CTE = Chave_Acesso em texto, IND_EMIT derivado) e NUM_DA = `Mov_Ciap_Bem_Item.Numero_Documento_Arrecadacao` | Documento fiscal de SAÍDA (alienação ou transferência, TIPO_MOV = AT, e outras saídas): o guia diz que o G130 identifica "entrada ou saída", com COD_PART do adquirente, mas `Mov_Ciap_Bem_Item` e `Mov_Ciap_Bem` só apontam para item de nota de entrada (e `ID_Item_Nota_Entrada` é obrigatório). Também não há onde registrar o documento de bem que entrou antes do ERP (saldo inicial SI originado de IM, IA ou MC). |
| G140 | Identificação do item do documento fiscal | COBERTO | `Mov_Ciap_Bem_Item` (QTDE = Quantidade_Aplicada; VL_ICMS_OP/ST/FRT/DIF_APLICADO) e `Mov_Nota_Fiscal_Entrada_Item` (NUM_ITEM = Numero_Item; COD_ITEM = ID_Produto_Servico; UNID = ID_Unidade_Medida) | nenhum (herda a lacuna do G130 para saídas) |
| G990 | Encerramento do bloco G | COBERTO-DERIVADO | contagem | nenhum |

###### Bloco H (inventário)

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam |
|---|---|---|---|---|
| H001 | Abertura do bloco H | COBERTO-DERIVADO | IND_MOV deriva da existência de inventário no período (regra de fevereiro é de geração) | nenhum |
| H005 | Totais do inventário | COBERTO-DERIVADO | `Mov_Inventario` (DT_INV = Data_Hora_Inventario; MOT_INV = ID_Motivo_Inventario); VL_INV = soma de `Mov_Inventario_Item.Valor_Item` consolidada por filial, data e motivo (o inventário é por `Cad_Local_Estoque`) | nenhum |
| H010 | Inventário | PARCIAL | `Mov_Inventario_Item` (COD_ITEM = ID_Produto_Servico; QTD a partir de `Mov_Inventario_Contagem` e Quantidade_Sistema; VL_UNIT = Valor_Unitario; VL_ITEM = Valor_Item; IND_PROP = Propriedade; COD_PART = ID_Participante_Proprietario; VL_ITEM_IR = Valor_Item_Ir); UNID = unidade do produto | TXT_COMPL (OC, sem campo). COD_CTA (OC): não há conta contábil no item do inventário; só deriva do lançamento do fechamento de estoque (Motor de Regras), sem campo explícito. Ambos opcionais. |
| H020 | Informação complementar do inventário | COBERTO | `Mov_Inventario_Item_Tributacao` (CST_ICMS = ID_Cst; BC_ICMS = Base_Calculo_Icms; VL_ICMS = Valor_Icms) | nenhum |
| H030 | Informações complementares do inventário de ST | COBERTO | `Mov_Inventario_Item_Complemento_St` (VL_ICMS_OP, VL_BC_ICMS_ST, VL_ICMS_ST, VL_FCP, valores médios unitários) | nenhum |
| H990 | Encerramento do bloco H | COBERTO-DERIVADO | contagem | nenhum |

###### Mudanças do leiaute 2026 (guia 3.2.3 e 3.2.4) no escopo

1. CNPJ de N para C (0000, 0100, 0150; C115, C175 e 1320 ficam fora do escopo). Atendido: `Cad_Participante.Documento_Principal` é "código (14) --- CNPJ alfanumérico quando PJ" (revisão 41, tipo lógico CNPJ da seção 2.5), `CNPJ_Raiz` é código (8) com "caracteres", e a convenção do tipo "código" preserva zeros à esquerda e aceita letras (`Cad_Ente_Federativo_Responsavel.Cnpj_Ente`: "Texto com zeros à esquerda preservados e aceitando caracteres alfanuméricos"). O CNPJ do escritório do 0100 vem de ID_Participante_Escritorio (mesmo tipo). CPF continua numérico (N 011) e entra no mesmo campo por Tipo_Pessoa. Não verifiquei, por estar fora do escopo, a regra de dígito verificador alfanumérico.
2. Chave de documento eletrônico de N para C (B020 CHV_NFE, G130 CHV_NFE_CTE). Atendido: `Mov_Documento_Fiscal.Chave_Acesso`, `Mov_Nota_Fiscal_Entrada.Chave_Acesso` e `Mov_Nota_Fiscal_Saida.Chave_Acesso` são "código (até 50)", portanto texto; `Chave_Dfe` está explícito como "texto de 50 posições, porque a chave pode ter letras". Observação: `Mov_Inventario_Nota_Fiscal_Ajuste.Chave_Acesso` está como "código (44)" (de uso do bloco H por ajuste de inventário); 44 basta para a NF-e, mas difere dos 50 das demais.
3. IND_BENEFICIO (E111, E220, 1921, C197, C597, D197, D737) e COD_PROD do C180: fora do escopo A. Atenção: o guia (subseção 16, "Alterações no leiaute 2027") dá vigência a partir de janeiro de 2027, não 2026. Mesmo conferido por quem tiver o bloco E, a data de início é 2027.
4. Totais de E110, E210, E310, 1920: fora do escopo A; no guia 3.2.3 são só alterações de regra de validação.
5. Novos COD_SIT 09 e 10 (tabela 4.1.2): afetam C e D; o B020 aceita só [00, 02, 06, 08]. O dicionário descreve o domínio `situacao_documento_fiscal` como "regular, cancelado, denegado, inutilizado, complementar, extemporâneo e demais"; não dá para confirmar no dump que 09 e 10 estão na carga (ver D10).
6. Orientação do 0150 para DIFAL da EC 87/2015 (3.1.9 e 3.2.1): um 0150 específico com o município de entrada física. Origem existe: `Mov_Nota_Fiscal_Saida_Local` (Tipo_Local = entrega, ID_Endereco). Atende como derivado, se a geração criar o COD_PART distinto por documento.

###### Lacunas reais (o que precisaria ser desenhado)

L1. G130 de saída: ligar `Mov_Ciap_Movimentacao` (TIPO_MOV AT, BA, OT e demais com documento) a um documento fiscal de saída (`Mov_Nota_Fiscal_Saida` ou `Mov_Documento_Fiscal`), com COD_PART do adquirente; e tornar opcional `Mov_Ciap_Bem.ID_Item_Nota_Entrada` (ou prever documento legado) para bens que entraram antes do ERP (saldo inicial originado de IM, IA ou MC exige documento).
L2. B020: acrescentar, por documento de serviço, material fornecido por terceiros (VL_MAT_TER), subempreitada (VL_SUB) e dedução da base (VL_DED_BC) na nota recebida e nos modelos não NFS-e (hoje esses valores só existem como totais manuais em `Mov_Apuracao_Iss_Df`, o que contraria "o ERP só registra": o B470 não consegue ser derivado dos documentos).
L3. B510: cadastro ou marca de profissional não habilitado (empregado) da sociedade uniprofissional, e regra de mapeamento de grau de instrução para IND_ESC (superior ou médio). Hoje só há `Cad_Empresa_Profissional_Habilitado` (habilitados).
L4. B350 (só se algum estabelecimento no DF for instituição financeira): QTD_OCOR, COD_SERV por conta e vínculo conta contábil → COSIF no plano de contas da empresa.
L5. H010: TXT_COMPL (opcional) e COD_CTA (opcional; hoje só por lançamento do fechamento de estoque). Decidir se entram em `Mov_Inventario_Item` ou se COD_CTA é derivado pelo Motor de Regras.
L6. 0220: COD_BARRA por unidade convertida (opcional), hoje só `Gtin_Tributavel` do produto.
L7. 0210: obsoleto (válido até 2021); só PERDA falta. Recomendação: não desenhar.

###### Dúvidas

D1. 0000 em estabelecimento de outra UF com IE pelo Convênio 113/04 (comunicação ou energia): UF, IE e COD_MUN passam a ser os do tomador/consumidor, e COD_MUN deve ser a capital do estado. `Mov_Escrituracao_Arquivo` tem ID_Filial, mas não a UF da IE do arquivo, e `Cad_Estado` não tem o município da capital. Só importa se a Mlegate ou algum cliente cair no caso.
D2. 0005.FANTASIA é O no guia e `Nome_Fantasia` é opcional no dicionário; 0100.EMAIL e COD_MU são O e o e-mail do participante é opcional. Definir fallback (razão social) ou validação na geração.
D3. 0100.CRC (C015): `Numero_Sequencial_Crc` (até 12) é descrito como número sequencial da certidão de regularidade (ECD J930). Confirmar se é o mesmo dado que o número de inscrição no CRC do 0100, e como compor o formato com ID_Estado_Crc.
D4. `Cad_Unidade_Medida.Sigla` não declara tamanho; UNID do 0190 é C006 e deve bater com UNID do 0200, H010 e G140.
D5. 0205.DT_INI é O no guia; `Data_Inicio_Uso` é opcional. Pode derivar da vigência da versão anterior do item.
D6. 0600: quando a empresa não adota centro de custos, o guia manda informar códigos padrão (1 área operacional etc.); regra de geração, sem dado.
D7. B030/B035 (nota 3A): confirmar que o modelo 3A consta da carga de `Cad_Modelo_Documento_Fiscal` e `Cad_Modelo_Documento_Fiscal_Codigo` e que a emissão no DF seria registrada nota a nota.
D8. B500: `Mov_Iss_Fixo_Apuracao` descreve Periodo_Inicio/Fim como trimestre (regra de São Paulo); o B500 do DF é mensal. Confirmar que a entidade aceita período mensal (Periodicidade em `Cad_Empresa_Regime_Iss` já admite mensal).
D9. G125: o dump trunca a enumeração de `Mov_Ciap_Movimentacao.Tipo_Movimentacao`; conferir os 9 valores do guia. A descrição do dicionário chama MC de "mudança de classificação", e o guia define MC como "imobilização oriunda do ativo circulante" (só o rótulo difere).
D10. `situacao_documento_fiscal`: conferir se a carga tem os códigos 09 e 10 da tabela 4.1.2 (novos no guia 3.2.3) e o descontinuamento de 04 e 05 desde 2023.
D11. H005: o inventário é por `Cad_Local_Estoque`; confirmar a regra de consolidação por filial, data e motivo (um H005 por DT_INV e MOT_INV) e a origem do VL_INV (Valor_Item do inventário versus `Mov_Saldo_Estoque_Valor`).
D12. Nota sobre a extração: `guide_A.txt` perdeu campos de alguns registros (0000 campos 09, 10 e 12; 0150 campo 07; 0500 campo 05; nomes cortados em G125 e B470). Usei `/tmp/efd324.txt` para completar; os vereditos acima consideram os campos completos.


## Anexo B — Bloco C, parte 1 (C001 a C197)


Fontes: `guide_bloco_C1.txt` (extrato), `/tmp/efd324.txt` (guia completo, para os campos que o extrato perdeu) e `dict_dump.txt` (1.020 entidades). Em uma consulta ao Project "ERP" (doc 43, item P43-04) confirmei o estado de carga das tabelas 5.3, 5.6 e 5.7 do Guia.

Critérios do projeto: (1) o ERP só registra e o arquivo é gerado dos dados; (2) registros derivados (C190, C191, C001, C990) contam como COBERTO-DERIVADO quando a origem existe; (3) parâmetros com vigência, sem valor oculto.

###### 0. Contagem

| Veredito | Qtde | Registros |
|---|---|---|
| COBERTO | 7 | C100, C110, C141, C160, C172, C174, C195 |
| COBERTO-DERIVADO | 3 | C001, C190, C990 |
| PARCIAL | 22 | C101, C105, C111, C113, C114, C115, C116, C120, C130, C140, C165, C170, C173, C175, C176, C178, C180, C181, C185, C186, C191, C197 |
| AUSENTE | 4 | C112, C171, C177 (novo, a partir de 2019), C179 |
| Total | 36 | 35 registros do extrato + C990 (fora do extrato) |

O C177 antigo (selo de controle do IPI) valia só até 31/12/2018 e não entra na conta.

###### 1. Tabela por registro

Nomes de entidade abreviados: `Ent` = Mov_Nota_Fiscal_Entrada; `Ent_Item` = Mov_Nota_Fiscal_Entrada_Item; `Sai` = Mov_Nota_Fiscal_Saida; `Sai_Item` = Mov_Nota_Fiscal_Saida_Item; `Apur` = Mov_Apuracao_Tributo_Item.

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam (nomes do guia) |
|---|---|---|---|---|
| C001 | Abertura do bloco C | COBERTO-DERIVADO | IND_MOV sai da existência de notas no período (Ent, Sai). | — |
| C100 | NF 01/1B/04/55/65 | COBERTO | IND_OPER e IND_EMIT: Sai.Tipo_Operacao e a entidade de origem. COD_PART: ID_Participante_Fornecedor (Ent) e ID_Participante_Cliente (Sai). COD_MOD: ID_Modelo_Documento e Cad_Modelo_Documento_Fiscal_Codigo (Campo_Destino = COD_MOD). COD_SIT: ID_Situacao_Documento (tabela 4.1.2). SER, NUM_DOC, CHV_NFE: Serie, Numero, Chave_Acesso (texto de até 50). DT_DOC e DT_E_S: Data_Emissao e Data_Entrada (Ent), Data_Hora_Saida_Entrada (Sai). VL_DOC: Valor_Total "tal como emitido". IND_PGTO: Ent.Indicador_Pagamento e Sai_Pagamento.Indicador_Prazo. VL_ABAT_NT: Valor_Abatimento_Nao_Tributado. IND_FRT: ID_Modalidade_Frete. VL_FRT: Sai.Valor_Frete e soma de Valor_Frete_Item. VL_DESC, VL_SEG, VL_OUT_DA, VL_MERC: soma dos campos _Item. Totais de ICMS, ST, IPI, PIS, COFINS, PIS_ST, COFINS_ST: soma de Apur por item. | Nada falta como campo. Ressalvas na seção 3 (carga de COD_SIT 09 e 10, Finalidade da entrada sem "credito", domínio de modalidade_frete). |
| C101 | Inf. complementar EC 87/15 (DIFAL/FCP) | PARCIAL | Apur.ID_Estado_Destino ("UF de destino do DIFAL e do FCP de destino"); apuração periódica em Mov_Apuracao_Icms_Difal (E300/E310). | VL_FCP_UF_DEST, VL_ICMS_UF_DEST, VL_ICMS_UF_REM: não há campo por item para a partilha (vICMSUFDest, vICMSUFRemet, vFCPUFDest) nem um discriminador de "linha DIFAL" ou "linha FCP" em Apur. Cad_Imposto não lista FCP. |
| C105 | ICMS ST recolhido para UF diversa | PARCIAL | OPER=0 e UF: Ent_Item e Sai_Item.ID_Estado_Consumo_Combustivel (comb/UFCons, exceção 8 do guia). OPER=2: UF do local de retirada (Sai_Local, Tipo_Local = retirada, via ID_Endereco). | UF no caso OPER=1 (leasing ou faturamento direto): falta UFST. Só existe Apur.Percentual_Base_Operacao_Propria (pBCOp) e ID_Estado_Devedor (descrito só para CT-e). |
| C110 | Informação complementar | COBERTO | Mov_Nota_Fiscal_Informacao_Complementar (COD_INF via Cad_Informacao_Complementar_Fiscal, Texto_Complementar = TXT_COMPL). Texto livre em Informacoes_Complementares e Informacoes_Fisco. | — |
| C111 | Processo referenciado | PARCIAL | Mov_Apuracao_Processo_Referenciado liga Cad_Processo ao item de apuração (Origem_Tipo = apuracao_tributo_item) e traz o NUM_PROC. Cad_Processo.ID_Origem_Processo_Efd traz o IND_PROC. | Vínculo nota (C110) com processo ou ato concessório citado na infCpl. Cad_Processo é cadastro jurídico e não comporta "ato concessório" nem processo SEFAZ. IND_PROC 0, 2 e 3 (SEFAZ, Justiça Estadual, SECEX/SRF): o domínio origem_processo_efd foi desenhado para a EFD-Contribuições. |
| C112 | Documento de arrecadação referenciado | AUSENTE | Nada ligado à nota. Existem só NUM_DA em ajustes de apuração (E111/G130) e guias GARE/GNRE no módulo de obrigações. | COD_DA, UF, NUM_DA, COD_AUT, VL_DA, DT_VCTO, DT_PGTO. |
| C113 | Documento fiscal referenciado | PARCIAL | Mov_Nota_Fiscal_Saida_Referenciada e Mov_Nota_Fiscal_Entrada_Referenciada: Tipo_Referencia, Chave_Referenciada (texto), ID_Documento_Fiscal_Referenciado. Com a chave, derivam-se CNPJ do emitente, modelo, série e número. | SER, SUB e NUM_DOC nos modelos 01/1B/04 (a descrição diz "se identificam por outros campos", mas a entidade não os tem). DT_DOC (a chave só traz AAMM) quando o documento não está no ERP. COD_PART quando o emitente não é participante cadastrado. IND_EMIT e IND_OPER do referenciado. |
| C114 | Cupom fiscal referenciado | PARCIAL | Tipo_Referencia "cupom_fiscal" na Referenciada; Cad_Equipamento_Fiscal (Numero_Serie_Fabricacao = ECF_FAB, Numero_Caixa = ECF_CX). | Vínculo da nota com o equipamento (ID_Equipamento_Fiscal), NUM_DOC (COO) e DT_DOC na entidade Referenciada. |
| C115 | Local de coleta e/ou entrega | PARCIAL | Mov_Nota_Fiscal_Saida_Local (Tipo_Local retirada ou entrega; ID_Participante dá CNPJ ou CPF, texto de 14; ID_Endereco dá o município IBGE; IE em Cad_Participante_Inscricao). Só saída, como o guia pede. | IND_CARGA (0 rodoviário, 1 ferroviário, 2 rodo-ferroviário, 3 aquaviário, 4 dutoviário, 5 aéreo, 9 outros). "Modal" existe só em CT-e e MDF-e. ID_Modalidade_Frete é responsabilidade do frete, não modal. |
| C116 | CF-e referenciado | PARCIAL | Chave_Referenciada (texto). NR_SAT e NUM_CFE derivam da chave. Cad_Equipamento_Fiscal (SAT: Numero_Serie_Fabricacao de 9 dígitos). | DT_DOC (a chave não traz o dia). Não se vê, no dump, valor de Tipo_Referencia para CF-e (o enumerado está truncado no dump). |
| C120 | Complemento — importação | PARCIAL | Sai_Item_Importacao (Tipo_Declaracao di, dsi ou duimp = COD_DOC_IMP; Numero_Declaracao de até 15 = NUM_DOC_IMP) e Sai_Item_Importacao_Adicao.Numero_Drawback (NUM_ACDRAW). PIS_IMP e COFINS_IMP: Apur (pis e cofins) e Mov_Duimp_Item_Tributo. Cobre a nota de entrada própria (IND_EMIT = 0). | Nota de entrada de terceiro com DI na nota (importação por conta e ordem ou por encomenda, recebida): as FK de Sai_Item_Importacao apontam só para Sai_Item, e Ent_Item não tem grupo DI. |
| C130 | ISSQN, IRRF e previdência | PARCIAL | VL_BC_ISSQN e VL_ISSQN: Apur com ID_Imposto = iss. IRRF e INSS: Mov_Titulo_Retencao (Base_Calculo, Valor_Retido, ID_Tipo_Retencao irrf ou inss). | VL_SERV_NT (só existe em Mov_Nota_Fiscal_Utilidade, que é de energia, água, gás e comunicação). VL_BC_IRRF, VL_IRRF, VL_BC_PREV, VL_PREV como dado destacado na nota: o ERP guarda a retenção na baixa do título, não o destaque do documento. |
| C140 | Fatura | PARCIAL | QTD_PARC e VL_TIT: Mov_Titulo (Origem_Tipo = nota; Numero_Parcela, Valor_Titulo). IND_EMIT: derivado da nota. Mov_Nota_Fiscal_Entrada_Fatura é da NFCom/NFAg e não substitui. | IND_TIT (00 duplicata, 01 cheque, 02 promissória, 03 recibo, 99 outros), NUM_TIT, DESC_TIT. O único tipo de título é ID_Tipo_Documento_Cobranca (CNAB, só em cobrança). |
| C141 | Vencimento da fatura | COBERTO | Mov_Titulo (Numero_Parcela, Data_Vencimento, Valor_Titulo). | — (ver dúvida sobre nota à vista sem título) |
| C160 | Volumes transportados | COBERTO | COD_PART: ID_Participante_Transportadora. VEIC_ID e UF_ID: Mov_Nota_Fiscal_Saida_Transporte_Veiculo (Placa, ID_Estado_Placa) e Cad_Veiculo_Transporte. QTD_VOL, PESO_BRT, PESO_LIQ: Mov_Nota_Fiscal_Saida_Volume. | — |
| C165 | Operações com combustíveis | PARCIAL | COD_PART, VEIC_ID e UF_ID: como no C160. COD_AUT: Combustivel_Codigo_Codif (CODIF). HORA: Data_Hora_Saida_Entrada. QTD_VOL, PESO_BRT, PESO_LIQ: Sai_Volume. | NR_PASSE, TEMPER (só existe qTemp, a quantidade à temperatura ambiente), NOM_MOT, CPF do motorista. |
| C170 | Itens do documento | PARCIAL | NUM_ITEM, COD_ITEM, DESCR_COMPL, QTD, UNID, VL_ITEM, VL_DESC: Numero_Item, ID_Produto_Servico, Descricao_Produto_Servico, Quantidade, ID_Unidade_Medida, Valor_Total, Valor_Desconto_Item. IND_MOV: Cad_CFOP.Indicador_Sem_Movimentacao_Fisica. CST_ICMS: ID_Origem_Mercadoria mais Apur.ID_Cst. CFOP: ID_CFOP_Entrada e ID_CFOP_Saida. COD_NAT: Natureza_Operacao. Bases, alíquotas e valores de ICMS, ST, IPI, PIS e COFINS: Apur (Base_Calculo_Efetiva, Aliquota_Efetiva, Valor_Tributo, Base_Calculo_St, Valor_St_Retido; quantidade e valor por unidade em Quantidade_Tributada e Valor_Especifico_Unidade). COD_ENQ: ID_Enquadramento_Ipi. IND_APUR: Mov_Apuracao_Ipi.Tipo_Periodo. COD_CTA: ID_Conta_Contabil. | VL_ABAT_NT por item (campo 38): o dicionário só tem o total no cabeçalho, e o guia exige que C100 = soma dos C170. ALIQ_ST (campo 17): sem campo (nenhuma "Aliquota_St"). |
| C171 | Armazenamento de combustíveis | AUSENTE | Só Combustivel_Numero_Tanque nos itens, que é o tanque do bico no grupo encerrante (comb/encerrante/nTanque) da NF-e de venda. Não há entidade de tanque nem de recebimento por tanque; "LMC" não aparece no dicionário. | NUM_TANQUE (tanque onde foi armazenado) e QTDE por tanque (relação 1:N). |
| C172 | Operações com ISSQN | COBERTO | Apur com ID_Imposto = iss (base, Aliquota_Efetiva, Valor_Tributo) e ID_Servico_Tributacao ou Codigo_Servico_Municipal no item. | — |
| C173 | Operações com medicamentos | PARCIAL | LOTE_MED, QTD_ITEM, DT_FAB, DT_VAL: Sai_Item_Lote e Cad_Lote_Produto (Numero_Lote, Data_Fabricacao, Data_Validade). VL_TAB_MAX: Medicamento_Preco_Maximo_Consumidor (vPMC). | IND_MED (tipo de referência da base do ICMS ST) e TP_PROD (similar, genérico, ético). Lote por item na entrada: Ent_Item não tem lote (só Mov_Estoque_Movimento_Item.ID_Lote). |
| C174 | Operações com armas de fogo | COBERTO | Arma_Tipo = IND_ARM, Arma_Numero_Serie = NUM_ARM, Arma_Descricao = DESCR_COMPL (Ent_Item e Sai_Item). | — |
| C175 | Operações com veículos novos | PARCIAL | IND_VEIC_OPER: Veiculo_Tipo_Operacao. CHASSI_VEIC: Veiculo_Chassi (texto de 17). | CNPJ e UF da concessionária. O CNPJ é obrigatório com IND_VEIC_OPER = 1, e não há campo. O domínio é o da NF-e (tpOp), sem a distinção de "venda para a concessionária" (0) e "venda da concessionária" (3). |
| C176 | Ressarcimento de ICMS e FCP em ST | PARCIAL | Mov_Icms_St_Ressarcimento. COD_MOD_ULT_E, NUM_DOC_ULT_E, SER_ULT_E, DT_ULT_E, COD_PART_ULT_E, CHAVE_NFE_ULT_E, NUM_ITEM_ULT_E: via ID_Item_Entrada_Origem. QUANT_ULT_E: Quantidade_Ressarcida. VL_UNIT_BC_ST: Base_St_Unitaria. VL_UNIT_ICMS_ULT_E: Icms_St_Unitario ou Icms_Proprio_Unitario. VL_UNIT_RES: Valor_Ressarcimento dividido pela quantidade. COD_MOT_RES: ID_Motivo_Ressarcimento. VL_UNIT_RES_FCP_ST: Fcp_St_Unitario (é o FCP retido, não o ressarcimento; nome divergente). VL_UNIT_ULT_E: derivável de Ent_Item. | VL_UNIT_BC_ICMS_ULT_E (12). ALIQ_ICMS_ULT_E (13). VL_UNIT_LIMITE_BC_ICMS_ULT_E (14, derivado: o menor entre o 09 e o 12). ALIQ_ST_ULT_E (16). COD_RESP_RET (18). CHAVE_NFE_RET, COD_PART_NFE_RET, SER_NFE_RET, NUM_NFE_RET, ITEM_NFE_RET (20 a 24). COD_DA e NUM_DA (25 e 26). A entidade usa "VL_UNIT_ICMS_NF_ULT_E", do leiaute anterior. |
| C177 | Complemento do item (novo, desde 01/01/2019) | AUSENTE | Só Item_Observacao (obsCont e obsFisco, xCampo e xTexto da NF-e), que não é a tabela 5.6. | COD_INF_ITEM (código da tabela 5.6 publicada pela UF). O C177 antigo (selo IPI) está encerrado. |
| C178 | IPI por unidade ou quantidade | PARCIAL | VL_UNID: Apur.Valor_Especifico_Unidade. QUANT_PAD: Apur.Quantidade_Tributada (Forma_Tributacao = especifica_por_unidade). | CL_ENQ (classe de enquadramento, tabela 4.5.1, 5 posições). ID_Enquadramento_Ipi é o cEnq de 3 dígitos, que é outra coisa. |
| C179 | Informações complementares ST | AUSENTE | Só Base_Calculo_St e Valor_St_Retido, da operação própria. | BC_ST_ORIG_DEST, ICMS_ST_REP, ICMS_ST_COMPL, BC_RET, ICMS_RET (repasse, dedução, complemento e substituído intermediário). |
| C180 | Complemento — entrada de mercadoria sujeita à ST | PARCIAL | QUANT_CONV e UNID: Quantidade com Cad_Produto_Servico_Conversao_Unidade. VL_UNIT_CONV: derivado de Ent_Item. VL_UNIT_BC_ICMS_ST_CONV e VL_UNIT_ICMS_ST_CONV: derivados de Apur.Base_Calculo_St e Valor_St_Retido (retidos anteriormente) por unidade. | COD_RESP_RET. VL_UNIT_ICMS_OP_CONV (ICMS que teria no regime comum: só existe em Mov_Icms_St_Ressarcimento, e só após uma saída). VL_UNIT_FCP_ST_CONV (sem FCP por item). COD_DA e NUM_DA. COD_PROD (novo, cProd do fornecedor): Ent_Item não tem o código do produto do fornecedor. |
| C181 | Complemento — devolução de saída sujeita à ST | PARCIAL | Identificação da saída: Mov_Devolucao_Venda_Item.ID_Nota_Item para Sai_Item e nota (COD_MOD_SAIDA, SERIE_SAIDA, NUM_DOC_SAIDA, CHV_DFE_SAIDA, DT_DOC_SAIDA, NUM_ITEM_SAIDA); ECF_FAB_SAIDA via Cad_Equipamento_Fiscal. QUANT_CONV e UNID. VL_UNIT_CONV_SAIDA: derivável. Chaves em texto (até 50). | COD_MOT_REST_COMPL (tabela 5.7; ver seção 3). Núcleo calculado sem entidade: VL_UNIT_ICMS_OP_ESTOQUE_CONV_SAIDA, VL_UNIT_ICMS_ST_ESTOQUE_CONV_SAIDA, VL_UNIT_FCP_ICMS_ST_ESTOQUE_CONV_SAIDA, VL_UNIT_ICMS_NA_OPERACAO_CONV_SAIDA, VL_UNIT_ICMS_OP_CONV_SAIDA, valores de restituição e de complemento. |
| C185 | Complemento — saída de mercadoria sujeita à ST | PARCIAL | NUM_ITEM, COD_ITEM, CST_ICMS, CFOP, QUANT_CONV, UNID, VL_UNIT_CONV: Sai_Item e Apur. | COD_MOT_REST_COMPL (tabela 5.7). Todo o bloco calculado dos campos 10 a 18: VL_UNIT_ICMS_NA_OPERACAO_CONV, VL_UNIT_ICMS_OP_CONV, VL_UNIT_ICMS_OP_ESTOQUE_CONV, VL_UNIT_ICMS_ST_ESTOQUE_CONV, VL_UNIT_FCP_ICMS_ST_ESTOQUE_CONV, VL_UNIT_ICMS_ST_CONV_REST, VL_UNIT_FCP_ST_CONV_REST, VL_UNIT_ICMS_ST_CONV_COMPL, VL_UNIT_FCP_ST_CONV_COMPL. Os valores médios de estoque só existem em Mov_Inventario_Item_Complemento_St (H020, inventário com motivo 06). |
| C186 | Complemento — devolução de entrada sujeita à ST | PARCIAL | Identificação da entrada: Mov_Devolucao_Compra_Item.ID_Nota_Item para Ent_Item e nota (COD_MOD_ENTRADA, SERIE_ENTRADA, NUM_DOC_ENTRADA, CHV_DFE_ENTRADA, DT_DOC_ENTRADA, NUM_ITEM_ENTRADA). NUM_ITEM, COD_ITEM, CST_ICMS, CFOP, QUANT_CONV, UNID. | COD_MOT_REST_COMPL (tabela 5.7). VL_UNIT_CONV_ENTRADA, VL_UNIT_ICMS_OP_CONV_ENTRADA, VL_UNIT_BC_ICMS_ST_CONV_ENTRADA, VL_UNIT_ICMS_ST_CONV_ENTRADA, VL_UNIT_FCP_ST_CONV_ENTRADA (os valores que o C180 teria na entrada; não estão guardados). |
| C190 | Analítico do documento | COBERTO-DERIVADO | Agrupamento de Apur por CST, CFOP e Aliquota_Efetiva. VL_OPR: Valor_Total, ou Valor_Total_Liquido a partir de 2027 (sem IBS, CBS e IS), mais rateios e menos desconto. VL_BC_ICMS, VL_ICMS, VL_BC_ICMS_ST, VL_ICMS_ST, VL_IPI: Apur. VL_RED_BC: Base_Calculo_Bruta menos Base_Calculo_Efetiva (Mecanismo_Reducao = reducao_base_calculo). COD_OBS: Mov_Nota_Observacao_Lancamento. | — (ver dúvidas sobre VL_OPR e COD_OBS por combinação) |
| C191 | FCP na NF-e e NFC-e | PARCIAL | Existe só o fechamento periódico em Mov_Apuracao_Icms_Difal (Fcp_*, E310) e Fcp_St_Unitario no ressarcimento. Apur tem a estrutura (base, alíquota, valor, Responsabilidade_Tributaria), mas não declara FCP. | VL_FCP_OP, VL_FCP_ST, VL_FCP_RET por item (vBCFCP, pFCP, vFCP, vFCPST, vFCPSTRet). Cad_Imposto não traz FCP. |
| C195 | Observações do lançamento | COBERTO | Mov_Nota_Observacao_Lancamento (COD_OBS via Cad_Observacao_Lancamento_Fiscal, Texto_Complementar = TXT_COMPL). | — |
| C197 | Outras obrigações e ajustes do documento | PARCIAL | Mov_Nota_Ajuste_Documento: COD_AJ (Cad_Icms_Codigo_Ajuste, Tabela_Origem = documento_5_3), DESCR_COMPL_AJ, COD_ITEM, VL_BC_ICMS, ALIQ_ICMS, VL_ICMS, VL_OUTROS, ID_Subapuracao. | IND_BENEFICIO (campo 09, novo; 0, 1, 2, 3 ou 9; obrigatório quando o 3º dígito do COD_AJ for diferente de 9). Não aparece em Mov_Nota_Ajuste_Documento nem em Cad_Icms_Codigo_Ajuste. |
| C990 | Encerramento do bloco C | COBERTO-DERIVADO | Contagem de linhas do arquivo gerado (não está em `guide_bloco_C1.txt`). | — |

###### 2. Verificações pedidas

- **C100, COD_SIT 09 e 10 e exceção 12.** Ent.ID_Situacao_Documento e Sai.ID_Situacao_Documento apontam para a tabela 4.1.2 em Cad_Classe_Sistema. A descrição lista "regular, cancelado, denegado, inutilizado, complementar, extemporâneo e demais". Os valores 09 (emitido com redução de valores ou quantidades) e 10 (a extemporânea dele) dependem da carga do domínio, que o dump não mostra. Ent e Sai têm ID_Tipo_Nota_Credito (tpNFCredito). Mas Ent.Finalidade é {normal, complementar, ajuste, devolucao, substituicao}, sem crédito ou débito, enquanto Sai.Finalidade tem. A exceção 12 inverte o IND_OPER (nota de crédito de terceiro vai como saída; a própria, como entrada), o que é regra do gerador, não campo.
- **VL_DOC com IBS/CBS.** Cobre: Valor_Total é "tal como emitido". Para VL_OPR do C190, Sai_Item e Ent_Item têm Valor_Total_Liquido (vProdLiq, sem IBS, CBS e IS). Em 2026 o guia manda não somar IBS, CBS e IS no VL_DOC.
- **C197.IND_BENEFICIO.** AUSENTE no dicionário.
- **C180.COD_PROD.** AUSENTE: Ent_Item não guarda o cProd do fornecedor.
- **CNPJ e chave como texto.** OK onde há campo. Chave_Acesso (50), Chave_Referenciada (50), Chave_Acesso_Referenciada (44), Chave_Acesso_Devolucao (44) e Mov_Documento_Fiscal.Chave_Acesso (50) são código/texto. Documento_Principal (14) é "CNPJ alfanumérico". Numero_Declaracao (15) e Veiculo_Chassi (17) são texto. Não há campo para o CNPJ do C175, e os campos de CHV_DFE de C181 e C186 dependem de entidades que não existem para os valores.
- **C176, C180 a C186.** Ver a tabela. O dicionário modela o ressarcimento no leiaute antigo do C176 (por par saída e última entrada) mais o consolidado do 1255. O modelo "valor unitário médio de estoque" dos C180 a C186 só aparece no H020.
- **C101, C105, C111 a C114.** Ver a tabela.
- **C120, C130, C140, C141, C160, C165, C171 a C179.** Ver a tabela.

###### 3. Lacunas reais (ordem de gravidade)

1. **ICMS ST e FCP por item (alimenta C101, C170, C176, C180 a C186, C191).** Faltam ALIQ_ST (pICMSST), FCP próprio, FCP ST e FCP retido por item, e a partilha DIFAL por item (vICMSUFDest, vICMSUFRemet, vFCPUFDest). Sugestão: declarar FCP em Cad_Imposto e separar a linha DIFAL em Apur.
2. **Núcleo de ressarcimento e complemento de ST (C180, C181, C185, C186).** Os valores unitários por movimento e de estoque médio não têm entidade. COD_RESP_RET, COD_DA e NUM_DA faltam também no C176. O C176 não guarda a NF-e da retenção (CHAVE_NFE_RET e correlatos) e a base e alíquota do ICMS próprio da última entrada (campos 12, 13, 14, 16).
3. **C197.IND_BENEFICIO** (campo 09 novo), a ser guardado no ajuste do documento ou em Cad_Icms_Codigo_Ajuste.
4. **C180.COD_PROD** (campo 12 novo): código do produto no fornecedor (cProd) no item da entrada.
5. **C112** (documento de arrecadação referenciado): sem entidade.
6. **C171** (tanque de recebimento de combustível) e **C165** (NR_PASSE, TEMPER, NOM_MOT, CPF do motorista).
7. **C179** (repasse, dedução e complemento de ST): sem campos.
8. **Referências de documento (C113, C114, C116):** a entidade Referenciada só tem a chave. Faltam SER, SUB, NUM_DOC, DT_DOC, COD_PART, equipamento e COO para as referências a documentos fora do ERP.
9. **C115.IND_CARGA** (modal de transporte da nota).
10. **C140.IND_TIT e NUM_TIT.**
11. **C130:** VL_SERV_NT e os destaques de IRRF e previdência na nota.
12. **C173:** IND_MED e TP_PROD. **C175:** CNPJ e UF da concessionária. **C178:** CL_ENQ. **C105:** UFST do leasing. **C170:** VL_ABAT_NT por item. **C111:** vínculo nota com processo e ato concessório. **C120:** DI na nota de entrada de terceiro.
13. **C177 novo** (COD_INF_ITEM, tabela 5.6).

###### 4. Dúvidas

- **Cargas pendentes.** O doc 43 do Project (P43-04) registra que as tabelas 5.2, 5.3, 4.5.4, 5.6, 5.7, 5.8 e 5.9.1 ainda não foram carregadas. Isso atinge COD_AJ do C197 (5.3), COD_INF_ITEM do C177 (5.6) e COD_MOT_REST_COMPL dos C181, C185 e C186 (5.7). As tabelas 4.5.1 e 4.5.2 (CL_ENQ do C178 e selo) também não aparecem na carga citada.
- **Tabela 5.7 e o motivo de ressarcimento.** O domínio motivo_ressarcimento_icms_st é descrito com os motivos do C176 (saída para outra UF, isenção, perda, furto, exportação, Simples e outros) e usado também como COD_MOT_REST_COMPET do 1255. Esse campo segue a tabela 5.7 (5 posições, publicada pela UF). Os dois domínios são o mesmo? Se não, falta um domínio para a 5.7.
- **Modalidade de frete.** A descrição de modalidade_frete lista emitente, destinatário, terceiros e sem frete. O guia (a partir de 2018) aceita também 3 e 4 (transporte próprio do remetente e do destinatário).
- **Finalidade da entrada.** Ent.Finalidade tem ID_Tipo_Nota_Credito mas o enumerado não tem "credito" nem "debito". Falta registrar a finalidade 5 e 6 no recebimento, e a regra do IND_OPER da exceção 12 não está escrita.
- **Notas só com IBS, CBS e IS.** O guia manda não escriturar documentos que tragam só os novos tributos. A regra do gerador (ICMS ou IPI no item) deriva de Apur, mas não vi decisão registrada.
- **COD_SIT 08 em 2026** para documentos emitidos com redução (Ajuste SINIEF 49/2025): regra do gerador a confirmar.
- **C190.COD_OBS e C195.** Mov_Nota_Observacao_Lancamento liga a observação à nota, não a uma combinação CST, CFOP e alíquota. Como o COD_OBS do C190 é escolhido quando há mais de uma observação?
- **C141 em nota à vista.** O guia diz que o C140 deve refletir a parcela paga no ato. Mov_Titulo nasce em nota à vista?
- **C170.IND_APUR.** Hoje o período do IPI (mensal ou decendial) só aparece em Mov_Apuracao_Ipi.Tipo_Periodo, que é a apuração, não um parâmetro do estabelecimento (Cad_Filial_Perfil_Fiscal só tem Contribuinte_Ipi).
- **C175.IND_VEIC_OPER.** O domínio do dicionário (tpOp da NF-e) não separa 0 (venda para concessionária) e 3 (venda da concessionária). Mapeamento por papel do emitente?
- **C111.** IND_PROC no C111 tem 0 a 3 e 9, e origem_processo_efd foi desenhado para a EFD-Contribuições.
- **Guia, inconsistência interna.** No C176, o COD_RESP_RET lista 4 valores na tabela do campo, mas a validação diz [1, 2, 3].
- **VL_OPR.** Confirmar se o gerador usa Valor_Total_Liquido (opcional na nota) em 2027 em diante.
- **Divergência com o Project.** O doc 32 do Project classifica "EFD ICMS/IPI, Bloco C" como "Coberto". Este levantamento, campo a campo, aponta lacunas.

###### 5. Observações sobre as fontes

- O extrato `guide_bloco_C1.txt` perdeu campos: C112 (UF), C115 (CPF_COL), C165 (COD_PART, PESO_BRT, PESO_LIQ), C175 (UF), C180 (VL_UNIT_BC_ICMS_ST_CONV), toda a lista do C191 (VL_FCP_OP, VL_FCP_ST, VL_FCP_RET) e as descrições completas de C180 a C186 (nomes de campo cortados). Usei `/tmp/efd324.txt` para completar. O extrato traz só o C177 antigo (selo IPI, até 2018). O C177 vigente (COD_INF_ITEM) está só em `/tmp/efd324.txt`.
- `dict_dump.txt` corta a coluna de tipo em cerca de 80 caracteres e a de descrição em cerca de 200. Os enumerados longos aparecem truncados (por exemplo Tipo_Referencia, Tipo_Complemento, Responsabilidade_Tributaria e Origem_Tipo). Onde o veredito dependia do enumerado inteiro, marquei como dúvida.


## Anexo C — Bloco C, parte 2 (C300 a C897)


Fontes lidas: `guide_bloco_C2.txt`, trechos de `/tmp/efd324.txt` (C500 a C597 completos, C600, C800 a C897, Tabela 4.1.1, Tabela 4.4.6, lista de mudanças da v3.2.4), `dict_dump.txt` (entidades citadas abaixo) e, como contexto, os documentos 37, 43 e 10 do Project ERP (via busca).

Observações de método:
- O `guide_bloco_C2.txt` perdeu alguns campos na extração (C500 campos 26, 28 a 33; C591 campo 01 etc.). Usei o texto completo de `/tmp/efd324.txt` para esses.
- O dump do dicionário corta a coluna de tipo/enumeração em ~80 caracteres e as descrições em ~300. Onde isso impede ver uma lista de valores, está dito em "Dúvidas".
- As citações "C481/C485/C490/C491/C495" em `Mov_Ecf_Reducao_Z_Tributo` são da EFD-Contribuições (PIS/Cofins por item e CST). Não cobrem o C490/C495 da EFD-ICMS/IPI (CST/CFOP/alíquota de ICMS).
- Contexto do Project (doc 43, tabela tb131): a tabela de totalizadores parciais da Redução Z (Tabela 4.4.6) NÃO foi carregada, por decisão registrada ("legado, reavaliar se o desenho passar a gerar C300 a C495"). O doc 37 (sobre o Guia 3.2.2) lista C300–C495, C500/C510/C590 e C800–C890 como lacunas. Depois vieram o D-N93 (equipamento fiscal e Redução Z) e a revisão 29 (doc 165: entrada de NFGás e NF3e). Esta conferência mede o estado atual do dicionário.
- Perfil do emitente: `Cad_Modelo_Documento_Fiscal.Possui_Motor_Emissao` cita só 55, 65, 57, 58, 62 e NFS-e. Logo, "saída" de modelos 06/28/29/66/76 e a consolidação C600–C791 (feita por concessionária) só fazem sentido se a Mlegate tiver esse perfil. Marquei esses itens como "condicional".

###### 1. Mapa de origem (entidades do dicionário que sustentam o bloco)

| Assunto | Entidade / campo |
|---|---|
| Documento (entrada) | `Mov_Nota_Fiscal_Entrada` (Numero, Serie, Subserie, Chave_Acesso 50, Data_Emissao, Data_Entrada, Valor_Total, ID_Modelo_Documento, ID_Situacao_Documento, Finalidade, Status); itens em `Mov_Nota_Fiscal_Entrada_Item` |
| Documento (saída) | `Mov_Nota_Fiscal_Saida` (idem + Documento_Consumidor, Nome_Consumidor, Subserie, `ID_Equipamento_Fiscal`); itens em `Mov_Nota_Fiscal_Saida_Item` (Numero_Item, Valor_Desconto_Item, Valor_Outras_Despesas_Item, ID_Classificacao_Item_Utilidade, ID_Conta_Contabil) |
| ICMS por item (CST, base, alíquota, valor, ST, redução) | `Mov_Apuracao_Tributo_Item` (ID_Imposto=ICMS; Base_Calculo_Bruta/Efetiva, Aliquota_Efetiva, Valor_Tributo, Base_Calculo_St, Valor_St_Retido, Valor_Desonerado, Gera_Credito); CST sem origem + `ID_Origem_Mercadoria` do item = CST de 3 dígitos |
| Energia/água/gás (cabeçalho EFD) | `Mov_Nota_Fiscal_Utilidade` (faixa/classe de consumo, município, consumo, Valor_Fornecimento, Valor_Servico_Nao_Tributado_Icms, Valor_Cobrado_Terceiros, Valor_Despesas_Acessorias, Tipo_Ligacao, Grupo_Tensao) |
| Extensão NF3e / NFGás | `Mov_Nf3e_Entrada*` e `Mov_Nfgas_Entrada*` (só entrada), `Cad_Ponto_Servico_Utilidade`, `Mov_Nota_Fiscal_Entrada_Referenciada` |
| Observação / ajuste por documento | `Cad_Observacao_Lancamento_Fiscal` (0460), `Mov_Nota_Observacao_Lancamento` (C195/C595/C855/C895), `Mov_Nota_Ajuste_Documento` (C197/C597/C857/C897), `Cad_Icms_Codigo_Ajuste` (tabela 5.3) |
| Informação complementar | `Mov_Nota_Fiscal_Informacao_Complementar` (COD_INF) |
| ECF e SAT | `Cad_Equipamento_Fiscal` (C400, C860), `Mov_Ecf_Reducao_Z` (C405), `Mov_Ecf_Reducao_Z_Tributo` (só PIS/Cofins) |
| Ressarcimento de ST (parcial) | `Mov_Icms_St_Ressarcimento` (campos de C176) |

###### 2. Cobertura registro a registro

Legenda: COBERTO / COBERTO-DERIVADO / PARCIAL / AUSENTE. "(cond.)" = vale se a Mlegate lançar documentos desse tipo.

####### 2.1 NF venda a consumidor, modelo 02 (C300–C390)

| Registro | Nome | Veredito | Onde está no dicionário | Campos que faltam |
|---|---|---|---|---|
| C300 | Resumo diário NF venda a consumidor | COBERTO-DERIVADO (cond.) | `Mov_Nota_Fiscal_Saida` modelo 02: Serie, Subserie, Numero (INI/FIN), Data_Emissao, Valor_Total; PIS/Cofins em `Mov_Apuracao_Tributo_Item`; COD_CTA no item | Nenhum de dado. Não está dito que o modelo 02 entra como nota de saída (o doc 43 chama de "legado") |
| C310 | Documentos cancelados | COBERTO-DERIVADO (cond.) | Notas com Status=cancelada / ID_Situacao_Documento | — |
| C320 | Analítico do resumo diário | COBERTO-DERIVADO (cond.) | Agrupa `Mov_Apuracao_Tributo_Item` (ICMS) por CST, CFOP (ID_CFOP_Saida) e Aliquota_Efetiva; VL_RED_BC = Base_Calculo_Bruta − Base_Calculo_Efetiva | COD_OBS por combinação (ver Dúvidas) |
| C321 | Itens do resumo diário | COBERTO-DERIVADO (cond.) | Itens de saída: Codigo_Item do produto, Quantidade, unidade, Valor_Total, Valor_Desconto_Item, base/ICMS/PIS/Cofins | — |
| C330 | ST (restituição/complemento), mod. 02 | PARCIAL | `Mov_Icms_St_Ressarcimento` (só campos do C176) | QUANT_CONV, VL_UNIT_CONV, VL_UNIT_ICMS_NA_OPER, VL_UNIT_ICMS_OP_CON, VL_UNIT_ICMS_OP_ESTO, VL_UNIT_ICMS_ST_ESTO, FCP ST (estoque, restituição e complemento), ICMS ST complemento. Domínio COD_MOT_REST_COMPL (tabela 5.7) não identificado |
| C350 | NF venda a consumidor | COBERTO (cond.) | Cabeçalho de saída: SER, SUB_SER (Subserie), NUM_DOC, DT_DOC, CNPJ_CPF (Documento_Consumidor), VL_DOC; VL_DESC = soma de Valor_Desconto_Item; VL_PIS/VL_COFINS por item | — |
| C370 | Itens | COBERTO (cond.) | `Mov_Nota_Fiscal_Saida_Item`: Numero_Item, produto, Quantidade, unidade, Valor_Total, Valor_Desconto_Item | — |
| C380 | ST complementar | PARCIAL | Igual ao C330 | Igual ao C330, mais CST_ICMS e CFOP do item (estes existem) |
| C390 | Analítico NF venda a consumidor | COBERTO-DERIVADO (cond.) | Igual ao C320 | COD_OBS por combinação |

####### 2.2 ECF (C400–C495)

| Registro | Nome | Veredito | Onde está | Campos que faltam |
|---|---|---|---|---|
| C400 | Equipamento ECF | COBERTO | `Cad_Equipamento_Fiscal` (Tipo=ecf): COD_MOD via ID_Modelo_Documento, ECF_MOD = Modelo_Equipamento (20), ECF_FAB = Numero_Serie_Fabricacao (21), ECF_CX = Numero_Caixa | A descrição do campo cita modelos "02, 2D, 59 ou 65"; o 60 (CF-e-ECF), válido no C400, não é citado (basta existir na tabela de modelos) |
| C405 | Redução Z | COBERTO | `Mov_Ecf_Reducao_Z`: Data_Movimento, CRO, CRZ, Numero_Coo_Final, Grande_Total_Final, Valor_Venda_Bruta | Só o nome: o dicionário cita "GT_FINAL"; o campo do Guia é GT_FIN |
| C410 | PIS/Cofins totalizados no dia | COBERTO-DERIVADO | Soma de `Mov_Ecf_Reducao_Z_Tributo.Valor_Tributo` por imposto. Dispensado se houver EFD-Contribuições do mesmo período | — |
| C420 | Totalizadores parciais da Redução Z | **AUSENTE** | Nenhuma entidade. Tabela 4.4.6 (tb131) não carregada (doc 43). `Mov_Ecf_Reducao_Z_Tributo` é só PIS/Cofins | COD_TOT_PAR (Tnnnn, 01Tnnnn, Fn, In, Nn, Snnnn, DT, AT, Can-T, OPNF…), VLR_ACUM_TOT, NR_TOT, DESCR_NR_TOT; a tabela 4.4.6 |
| C425 | Resumo de itens do movimento diário | PARCIAL | `Mov_Ecf_Reducao_Z_Tributo`: produto (COD_ITEM), Valor_Item (VL_ITEM), Valor_Tributo (VL_PIS, VL_COFINS) | QTD e UNID do item vendido (só existe Quantidade_Base_Calculo, que é base por unidade, e opcional); vínculo ao totalizador do C420; linha única por item em vez de uma por imposto/CST |
| C430 | ST complementar (ECF) | PARCIAL | Igual ao C330 | Igual ao C330 |
| C460 | Documento fiscal emitido por ECF (cupom) | PARCIAL | Não há entidade de cupom ECF. Caberia em `Mov_Nota_Fiscal_Saida` (Numero=COO, Status/ID_Situacao_Documento=COD_SIT, Data_Emissao, Valor_Total, Documento_Consumidor/Nome_Consumidor, ID_Equipamento_Fiscal), mas o dicionário só cita essa ligação para C800/C860 | Decisão de que o cupom é nota de saída; vínculo cupom → Redução Z (C405) ou → equipamento+data; regra de cupom cancelado só com COD_MOD/COD_SIT/NUM_DOC |
| C465 | Complemento do CF-e-ECF (modelo 60) | PARCIAL | CHV_CFE = Chave_Acesso (texto até 50; 44 no arquivo) | NUM_CCF (contador de cupom fiscal) |
| C470 | Itens do cupom ECF | PARCIAL | Itens de saída: produto, Quantidade, unidade, Valor_Total, CFOP, CST e Aliquota_Efetiva do ICMS, PIS/Cofins (se o cupom for nota) | QTD_CANC (quantidade cancelada); a própria existência do cupom (C460) |
| C480 | ST complementar (ECF) | PARCIAL | Igual ao C330 | Igual ao C380 |
| C490 | Analítico do movimento diário (CST/CFOP/alíquota) | PARCIAL | Derivável do ICMS por item dos cupons, se existirem. Da Redução Z não: ela não guarda ICMS | Totais de ICMS por CST/CFOP/alíquota na Redução Z (conferência com o C420); COD_OBS |
| C495 | Resumo mensal de itens ECF | AUSENTE (sem relevância) | — | Só BA até 31/12/2013; a partir de 2014 usa-se o C425. Não é o C495 da EFD-Contribuições citado no dicionário |

####### 2.3 Energia / água / gás — documentos (C500–C597)

| Registro | Nome | Veredito | Onde está | Campos que faltam |
|---|---|---|---|---|
| C500 | NF/Conta energia (06), NF3e (66), água (29), gás (28), NFGás (76) | **PARCIAL** | Ver tabela 3 (campo a campo) | Campo 39 ENER_INJET e campo 40 OUTRAS_DED sem campo; mapa cClass → campo EFD ausente (ver Lacunas) |
| C510 | Itens (06, 28, 29; só saída, papel) | PARCIAL (cond.) | `Mov_Nota_Fiscal_Saida_Item`: COD_CLASS = ID_Classificacao_Item_Utilidade; QTD, UNID, VL_ITEM, VL_DESC, CST, CFOP, base, alíquota, ICMS, ST, PIS, Cofins, COD_CTA. Não vale para NF3e/NFGás (eletrônicas) nem para entrada | IND_REC (0 própria / 1 terceiros) e COD_PART do receptor da receita por item. `ID_Tipo_Receita_Comunicacao` é o D600.IND_REC, outro domínio |
| C590 | Analítico do documento | COBERTO-DERIVADO | Agrupa `Mov_Apuracao_Tributo_Item` (ICMS) por CST+CFOP+alíquota. VL_OPR = valor fornecido + outras despesas − desconto incondicional, a partir dos itens. VL_RED_BC derivado. Entrada: valores só se `Gera_Credito` (enfoque do declarante) | Regras de derivação a registrar: item sem CST de ICMS fora do C590; energia injetada fora (CST 40 com zero quando a injeção gera isenção); só funcionam por grupo de cClass, cuja tabela não veio |
| C591 | FCP na NF3e e na NFGás | PARCIAL | Informativo, sem efeito no bloco E | FCP da operação própria e FCP ST por item: `Mov_Apuracao_Tributo_Item` não tem campo de FCP; só existem FCP de apuração (E310) e `Fcp_St_Unitario` (ressarcimento) |
| C595 | Observações do lançamento (06, 28, 29, 66, 76) | COBERTO | `Mov_Nota_Observacao_Lancamento` (Origem_Tipo entrada/saída; COD_OBS + Texto_Complementar) e `Cad_Observacao_Lancamento_Fiscal` | — |
| C597 | Ajustes e outras obrigações do documento | **PARCIAL** | `Mov_Nota_Ajuste_Documento` (COD_AJ, descrição, item, base, alíquota, valor, outros) | **IND_BENEFICIO** (campo 09, valores 0, 1, 2, 3, 9; obrigatório se o 3º dígito do COD_AJ for ≠ 9) |

####### 2.4 Energia / água / gás — consolidação (C600–C791), cond. a perfil de concessionária

| Registro | Nome | Veredito | Onde está | Campos que faltam |
|---|---|---|---|---|
| C600 | Consolidação diária (06, 28, 29) | COBERTO-DERIVADO (cond.) | Notas de saída + `Mov_Nota_Fiscal_Utilidade`: COD_MUN = ID_Municipio_Consumo, COD_CONS = ID_Faixa_Consumo, CONS = Consumo_Total, VL_FORN, VL_SERV_NT, VL_TERC, VL_DA; contagens e somas | Confirmar que o domínio COD_CONS (01 a 08) está em `Cad_Faixa_Consumo_Sped` (ver Dúvidas) |
| C601 | Documentos cancelados da consolidação | COBERTO-DERIVADO (cond.) | Notas com Status=cancelada | — |
| C610 | Itens do documento consolidado | COBERTO-DERIVADO (cond.) | Itens de saída (ver C510); COD_CLASS só para modelo 06 | — |
| C690 | Analítico (06, 28, 29) | COBERTO-DERIVADO (cond.) | Como C590 | — |
| C700 | Consolidação Convênio 115 (06, 28, 66) | PARCIAL (cond.) | COD_MOD, SER, NRO_ORD_INI/FIN, DT_DOC_INI/FIN derivam das notas | NOM_MEST (nome do arquivo mestre) e CHV_COD_DIG (autenticação digital do mestre): não existem. `Hash_Convenio_115` é só da nota referenciada |
| C790 | Analítico (06, 28, 66) | COBERTO-DERIVADO (cond.) | Como C590 | — |
| C791 | ST por UF (06, 66) | COBERTO-DERIVADO (cond.) | Base_Calculo_St e Valor_St_Retido; UF possivelmente em ID_Estado_Devedor | Confirmar qual UF do item alimenta o campo UF (ver Dúvidas) |

####### 2.5 SAT CF-e (C800–C897)

| Registro | Nome | Veredito | Onde está | Campos que faltam |
|---|---|---|---|---|
| C800 | CF-e-SAT (59) | COBERTO | `Mov_Nota_Fiscal_Saida` (modelo 59): COD_SIT, NUM_CFE = Numero, DT_DOC, VL_CFE = Valor_Total, CNPJ_CPF = Documento_Consumidor, NR_SAT = Numero_Serie_Fabricacao do equipamento, CHV_CFE = Chave_Acesso (texto), VL_DESC, VL_MERC, VL_OUT_DA, VL_ICMS, VL_PIS/COFINS e ST somados dos itens | — |
| C810 | Itens do CF-e-SAT | COBERTO | `Mov_Nota_Fiscal_Saida_Item`: Numero_Item, produto, Quantidade, unidade, Valor_Total, CST, CFOP | — |
| C815 | ST complementar (SAT) | PARCIAL | Igual ao C330 | Igual ao C330 |
| C850 | Analítico do CF-e-SAT | COBERTO-DERIVADO | Agrupa ICMS por item (CST, CFOP, alíquota efetiva); VL_BC = VL_OPR quando maior que zero (alíquota efetiva) | COD_OBS por combinação (ver Dúvidas) |
| C855 | Observações do CF-e-SAT | COBERTO | `Mov_Nota_Observacao_Lancamento` | — |
| C857 | Ajustes do CF-e-SAT | COBERTO | `Mov_Nota_Ajuste_Documento`. O Guia 3.2.4 não tem IND_BENEFICIO no C857 (nem no C897). O campo existe só em C197, C597, D197, D737, E111, E220 e 1921 (guia, linhas 1076–1082) | — |
| C860 | Identificação do equipamento SAT | COBERTO-DERIVADO | `Cad_Equipamento_Fiscal` (Tipo=sat_cfe: COD_MOD, NR_SAT); DT_DOC, DOC_INI, DOC_FIM do menor e maior Numero por dia | — |
| C870 | Itens do resumo diário SAT | COBERTO-DERIVADO | Itens dos CF-e por dia e equipamento: COD_ITEM, QTD (5 casas), UNID, CST, CFOP | — |
| C880 | ST complementar (SAT) | PARCIAL | Igual ao C330 | Igual ao C330 |
| C890 | Resumo diário do CF-e-SAT por equipamento | COBERTO-DERIVADO | Soma por dia, equipamento, CST, CFOP e alíquota | COD_OBS por combinação |
| C895 | Observações do resumo diário SAT | PARCIAL | `Mov_Nota_Observacao_Lancamento` prende a observação à nota, não ao resumo diário/equipamento | Onde guardar a observação do C890 (nível equipamento/dia), quando a UF a exigir |
| C897 | Ajustes do resumo diário SAT | PARCIAL | `Mov_Nota_Ajuste_Documento` prende o ajuste à observação da nota | Idem C895 |
| C990 | Encerramento do bloco C | COBERTO-DERIVADO | Contagem de linhas do arquivo gerado | — |

###### 3. C500 campo a campo (inclui as regras da Nota Orientativa 2026.001 / NFGás modelo 76)

| Campo | Origem no dicionário | Situação |
|---|---|---|
| 02 IND_OPER, 03 IND_EMIT | Entrada (0) ou saída (1); emissão própria (0) ou terceiros (1). Saída de terceiros usa COD_SIT 08 (exceção 5) | OK |
| 04 COD_PART | `ID_Participante_Fornecedor` (entrada). 66/76 em saída só se IND_DEST=1 | OK |
| 05 COD_MOD | `Cad_Modelo_Documento_Fiscal_Codigo` (Campo_Destino=COD_MOD). Precisa de linha para 76; a Tabela 4.1.1 do Guia 3.2.4 não lista o 76 (só o campo C500 o cita) | OK, ver Dúvidas |
| 06 COD_SIT | `ID_Situacao_Documento` (Tabela 4.1.2) | OK |
| 07 SER, 08 SUB | Serie; Subserie (não preencher em 66/76) | OK |
| 09 COD_CONS | `Mov_Nota_Fiscal_Utilidade.ID_Faixa_Consumo` (não preencher em 66/76) | OK com ressalva |
| 10 a 12 NUM_DOC, DT_DOC, DT_E_S | Numero, Data_Emissao, Data_Entrada | OK |
| 13 VL_DOC | Valor_Total, que deve fechar com VL_FORN + VL_DA + VL_SERV_NT + VL_TERC − (VL_DESC + ENER_INJET + OUTRAS_DED) | OK, mas o fechamento depende dos campos 39 e 40 |
| 14 VL_DESC | Soma de Valor_Desconto_Item | Derivado |
| 15 VL_FORN, 16 VL_SERV_NT, 17 VL_TERC, 18 VL_DA | `Mov_Nota_Fiscal_Utilidade` (Valor_Fornecimento, Valor_Servico_Nao_Tributado_Icms, Valor_Cobrado_Terceiros, Valor_Despesas_Acessorias) | OK. Na NF3e a regra é por grupo de cClass (060–065, 085, 087 etc.); na NFGás, por natureza do item (dentro ou fora do campo de incidência do ICMS) |
| 19 a 22 | Soma de ICMS por item (base, valor, Base_Calculo_St, Valor_St_Retido) | Derivado; entrada só com `Gera_Credito` |
| 23 COD_INF | `Mov_Nota_Fiscal_Informacao_Complementar` | OK |
| 24, 25 PIS, Cofins | Por item. Dispensado se houver EFD-Contribuições | Derivado |
| 26 TP_LIGACAO | `Mov_Nota_Fiscal_Utilidade.Tipo_Ligacao` (mono/bi/trifásica = 1/2/3). Só saída modelo 06 | OK (a descrição diz "a conferir") |
| 27 COD_GRUPO_TENSAO | `Grupo_Tensao` (código 2). Só saída modelo 06 | OK (idem) |
| 28 CHV_DOCe | `Chave_Acesso` (texto até 50; 44 no arquivo; regra de exportação a registrar). Obrigatório em 66 e, desde 2026, em 76 | OK |
| 29 FIN_DOCe | `Mov_Nota_Fiscal_Entrada.Finalidade` {normal, complementar, ajuste, devolucao, substituicao}. Mapa: 1 normal, 2 substituicao, 3 normal com ajuste = `ajuste`. NFGás só 1 e 2 | OK para 1 e 2. A restrição "76 só 1 e 2" é regra de validação que o dicionário não mostra |
| 30 CHV_DOCe_REF | `Mov_Nota_Fiscal_Entrada_Referenciada.Chave_Referenciada` (Tipo=substituicao) | OK |
| 31 IND_DEST, 32 COD_MUN_DEST | Só saída: indicador de IE e município do participante | Derivado |
| 33 COD_CTA | `ID_Conta_Contabil` do item; no cabeçalho só se única | OK com ressalva |
| 34 COD_MOD_DOC_REF | Modelo do documento referenciado, ou `Modelo_Papel` (paper). 76 exige 28 ou 76; 66 exige 06 ou 66 | OK |
| 35 HASH_DOC_REF | `Hash_Convenio_115` (agora também para o 28) | OK |
| 36 SER_DOC_REF, 37 NUM_DOC_REF | `Serie_Papel` (3 posições; o campo do Guia tem 4), `Numero_Papel` | OK, ver Dúvidas |
| 38 MES_DOC_REF | `Competencia_Emissao` (mês da emissão do substituído) | OK, ver Dúvidas |
| **39 ENER_INJET** | Sem campo. Só derivável dos itens cClass grupos 560/085/087 da NF3e, e a tabela cClass não veio | **FALTA** |
| **40 OUTRAS_DED** | Sem campo. Só derivável dos itens cClass grupos 590/085/087 (NF3e) e dos grupos "deduções" da NFGás, e a tabela cClass não veio | **FALTA** |

Pontos específicos da NFGás (modelo 76) pedidos:
- Finalidades só 1 e 2: o dicionário aceita 5 finalidades na nota de entrada e nenhuma regra visível limita o 76. Ver Dúvidas.
- Grupos cClass: `Mov_Nfgas_Entrada_Item.ID_Classificacao_Item` guarda o cClass de 7 dígitos, mas a tabela não veio (Q165-12). Não há atributo que diga a que campo da EFD (VL_FORN, VL_SERV_NT, VL_TERC, OUTRAS_DED) cada grupo alimenta, como existe para a NFCom (`Cad_Nfcom_Classificacao_Servico` com indicadores).
- Itens sem CST não escriturados: o dicionário só registra o caso "sem CST" para a NFCom saída (`ID_CFOP_Saida` opcional). Para NF3e/NFGás de entrada a regra seria "item sem linha de ICMS em `Mov_Apuracao_Tributo_Item`", mas não está dita.
- C510/C590: documentos eletrônicos de emissão própria não têm C510; entrada de NF3e/NFGás tem C500 + C590 (+ C591, C595, C597). O dicionário cobre esse formato.

###### 4. Lacunas reais (por ordem de peso)

1. **IND_BENEFICIO (C597 campo 09)**: não existe em `Mov_Nota_Ajuste_Documento` nem em `Cad_Icms_Codigo_Ajuste`. O mesmo campo é exigido em C197, D197, D737, E111, E220 e 1921 (fora deste escopo); vale checar os mesmos pontos no resto do dicionário. No C857/C897 o Guia não tem o campo, então não há lacuna ali.
2. **C500 campos 39 e 40 (ENER_INJET, OUTRAS_DED)** sem campo, e sem mapa cClass → campo EFD (grupos da NF3e; grupos de deduções da NFGás). Sem os dois, o VL_DOC do C500 não fecha pela regra do Guia, para notas com energia injetada ou deduções. Falta também a carga da tabela cClass da NF3e e da NFGás.
3. **C420 (totalizadores parciais da Redução Z) e Tabela 4.4.6**: ausentes. Sem eles não saem C420, C425 (itens do dia) e a conferência do C490.
4. **Cupom ECF** (C460, C465, C470, C490): sem entidade nem decisão. Faltam NUM_CCF e QTD_CANC; `Mov_Ecf_Reducao_Z_Tributo` é só PIS/Cofins e não tem QTD/UNID do item.
5. **Família ST restituição/complemento** (C330, C380, C430, C480, C815, C880; e, em outro arquivo, C180/C181/C185/C186): sem entidade para QUANT_CONV, VL_UNIT_CONV, VL_UNIT_ICMS_NA_OPER, VL_UNIT_ICMS_OP_CON/ESTO, VL_UNIT_ICMS_ST_ESTO, FCP ST e ICMS ST de restituição/complemento. `Mov_Icms_St_Ressarcimento` só traz o equivalente ao C176. A obrigatoriedade é definida por UF.
6. **C591**: sem origem de FCP próprio e FCP ST por item (informativo, UF-dependente).
7. **C700**: NOM_MEST e CHV_COD_DIG (Convênio 115) sem campo (só concessionária).
8. **C510**: IND_REC e COD_PART do receptor da receita por item (só saída papel).
9. **C895/C897**: observação e ajuste no nível do resumo diário do equipamento SAT não têm onde ficar.

###### 5. Dúvidas (para Alberto ou para confirmar na carga)

1. **Perfil**: a Mlegate emite NF mod. 02, usa ECF/SAT ou fornece energia/gás/água? Se não, C300–C495, C510–C791 e parte do C8xx ficam como "legado, não gerar", como o doc 43 já tratou a tb131.
2. **COD_CONS (C500/C600, modelos 06 e 28)**: o Guia fixa 8 classes (01 Comercial a 08 Serviço público). `Cad_Faixa_Consumo_Sped` é descrito com limites de consumo (kWh/reais) e "4.4.5 energia, 4.4.3 gás". Confirmar que as linhas carregadas de energia e gás são as 8 classes e não uma tabela de faixas. Para água vale a Tabela 4.4.2.
3. **Grupo de tensão (01 a 14) e Tipo de ligação**: `Grupo_Tensao` é código de 2 posições sem domínio nomeado; `Tipo_Ligacao` e `Grupo_Tensao` trazem "a conferir".
4. **Finalidade do modelo 76**: confirmar a regra que barra finalidades diferentes de normal e substituição, e que `ajuste` (FIN_DOCe 3) é só NF3e. O próprio dicionário diz que o tpAjuste da NF3e foi descontinuado com a finalidade 3.
5. **Tabela de modelos**: o Guia 3.2.4 (subseção 1.4) não lista o 76, mas o C500 o aceita. Garantir a linha COD_MOD=76 em `Cad_Modelo_Documento_Fiscal_Codigo`. Verificar também 2D, 60, 59 e 28.
6. **MES_DOC_REF**: usar `Competencia_Emissao`. `Competencia_Apuracao_Papel` (doc 165) é competência de apuração, não mês de emissão. `Serie_Papel` tem 3 posições; SER_DOC_REF tem 4.
7. **COD_OBS no nível analítico** (C320, C390, C490, C590, C690, C790, C850, C890): o dicionário liga a observação à nota, não à combinação CST/CFOP/alíquota. Definir qual observação vai em qual combinação quando a nota tem várias.
8. **CST sob o enfoque do declarante (C590, entrada)**: o `ID_Cst` do item é "decidido pelo Motor de Regras". Confirmar que o CST do fornecedor, como veio na nota, também fica guardado.
9. **C791**: confirmar qual UF alimenta o campo UF (`ID_Estado_Devedor` ou `ID_Estado_Destino`).
10. **Truncamento do dump**: a enumeração de `Mov_Apuracao_Tributo_Item.Origem_Tipo` aparece cortada ("nota_fiscal_entrada, nota_fiscal_saida, evento_conta_financeira, pag…"). Não deu para confirmar se há origem para cupom ECF ou resumo diário, o que afeta C460 a C490 e C895/C897.
11. **C181/C186** (citados na tarefa): ficam no arquivo C1 e não aparecem pelo nome no dicionário. A chave do documento de entrada seria derivada da nota (`Chave_Acesso`), por `Mov_Icms_St_Ressarcimento.ID_Item_Entrada_Origem`; confirmar no escopo do outro arquivo.

###### 6. Resumo numérico

47 registros analisados: COBERTO 9, COBERTO-DERIVADO 18, PARCIAL 18, AUSENTE 2 (C420 e C495; este último sem relevância, obsoleto desde 2014). Os vereditos marcados "(cond.)" valem se a Mlegate lançar esses documentos no dicionário.


## Anexo D — Bloco D


Método: li o guide_bloco_D.txt inteiro, confrontei com o guia completo (/tmp/efd324.txt) e procurei no dict_dump.txt por entidade e por termo (CT-e, NFCom, Utilidade, Equipamento_Fiscal, Redução Z, Referenciada, Apuracao_Tributo_Item, Cad_Obrigacao_*).

Aviso sobre o guide_bloco_D.txt: a extração perdeu campos que existem no guia completo. Conferi no guia completo e já usei nos vereditos: D100.13 TP_CT-e, D190.05 VL_OPR, D530 (campo 05 está certo), D690.08 e .09 (VL_BC_ICMS_UF e VL_ICMS_UF), D696.02 e .05, D697.02 UF, D700.01 a 09, 22 CHV_DOCe, 23 FIN_DOCe, 26 CHV_DOCe_REF.
Aviso sobre o dict_dump.txt: as enumerações vêm cortadas em cerca de 80 caracteres (Tipo_Cte, Tipo_Referencia etc.). Onde o veredito depende de um valor de enumeração cortado, está dito.

Legenda: COBERTO / COBERTO-DERIVADO (origem existe, o registro é montado na geração) / PARCIAL (faltam campos) / AUSENTE (não há onde guardar).
Regras aplicadas: (1) "O ERP só registra", sem tabela espelho por registro; (2) analíticos e consolidações contam COBERTO-DERIVADO quando CST, CFOP, alíquota, base e ICMS por documento existem; (3) parâmetro com vigência, sem valor oculto. Como no res_1.md, registro setorial AUSENTE entra como lacuna a registrar, atrás do parâmetro de habilitação por empresa (Cad_Empresa_Modulo_Opcional), com uma exceção: os registros dos modelos 07, 09, 10, 11, 26 e 27 não podem mais ser apresentados (ver "Fato que muda a leitura").

###### Fato que muda a leitura

O guia, no D100 campo 11, diz: "Se COD_MOD for 07, 09, 10, 11, 26 ou 27, a data informada deverá ser menor que 01/01/2019". Logo, para qualquer arquivo de 2019 em diante (o ERP nasce em 2026) esses modelos não existem. Isso torna sem efeito prático D110, D120, D140, D150, D170 e D180 (e D160 a D162 para 09, 10, 11, 26, 27). Marquei esses registros AUSENTE (porque o dicionário não os tem) mas com a nota "N/A 2019+", e não os contei como lacuna a registrar. Continuam válidos em período corrente: modelo 08 (CTRC) e 8B (avulso), 57 (CT-e, inclusive simplificado), 63 (BP-e) e 67 (CT-e OS).

###### Caminho dos dados no dicionário (para ler a tabela)

- CT-e entra e sai como nota: Mov_Nota_Fiscal_Entrada (recebido) ou Mov_Nota_Fiscal_Saida (emitido), ligada a Mov_Documento_Fiscal (chave, protocolo) e a Mov_Cte (dados do transporte, 1 por documento fiscal). A descrição de Mov_Nota_Observacao_Lancamento diz isso: "inclui o CT-e, que entra como nota". O item da nota carrega CFOP, CST (ID_Cst), conta (COD_CTA), desconto e número do item. Os impostos do item ficam em Mov_Apuracao_Tributo_Item (Origem_Tipo nota_fiscal_entrada ou nota_fiscal_saida; base bruta e efetiva, alíquota, valor, valor desonerado, Gera_Credito, ID_Estado_Devedor para ICMS de outra UF, ID_Estado_Destino para DIFAL e FCP).
- Modelo (COD_MOD) vem de Cad_Modelo_Documento_Fiscal_Codigo (Campo_Destino, Registros_Aplicaveis, vigência). Situação (COD_SIT) vem de ID_Situacao_Documento (tabela 4.1.2).
- NFCom: saída em Mov_Nfcom (+ Cad_Nfcom_Assinante, _Terminal, Mov_Nfcom_Fatura, Mov_Nfcom_Item, Cad_Nfcom_Classificacao_Servico); entrada em Mov_Nfcom_Entrada (+ _Item) e Mov_Nota_Fiscal_Entrada_Fatura.
- Notas 21 e 22 (comunicação) usam a nota de entrada ou de saída mais Mov_Nota_Fiscal_Utilidade (valor não tributado, valor de terceiros, despesas acessórias, município de consumo, classe de consumo) e, no item de saída, ID_Tipo_Receita_Comunicacao e ID_Classificacao_Item_Utilidade.
- Observação (D195 e D735) em Mov_Nota_Observacao_Lancamento, ajuste (D197 e D737) em Mov_Nota_Ajuste_Documento, informação complementar (COD_INF) em Mov_Nota_Fiscal_Informacao_Complementar.
- Layout e regras por campo: Cad_Obrigacao_Leiaute_Registro e _Campo (com vigência), parâmetros em Cad_Obrigacao_Parametro_Definicao e _Valor.

###### Tabela por registro

| Registro | Nome | Veredito | Onde está | Campos que faltam |
| ---|---|---|---|--- |
| D001 | Abertura do Bloco D | COBERTO-DERIVADO | IND_MOV calculado pela existência de documentos nos registros do bloco; layout em Cad_Obrigacao_Leiaute_Registro e _Campo | nenhum |
| D100 | Notas de transporte (07, 08, 8B, 09, 10, 11, 26, 27), CT-e 57, CT-e OS 67, BP-e 63 | PARCIAL | IND_OPER e IND_EMIT: Papel e Mov_Nota_Fiscal_Entrada/Saida. COD_PART: ID_Participante_Fornecedor (entrada) ou tomador (Mov_Cte.ID_Participante_Tomador, saída). COD_MOD: Cad_Modelo_Documento_Fiscal_Codigo. COD_SIT: ID_Situacao_Documento. SER: Serie (código até 5, texto, serve ao "000" do CT-e). SUB: Subserie. NUM_DOC: Numero (até 15). CHV_CTE: Chave_Acesso (código até 50, texto, nunca número). DT_DOC: Data_Emissao. DT_A_P: Data_Entrada (entrada) ou Data_Hora_Saida_Entrada (saída). TP_CT-e: Mov_Cte.Tipo_Cte (0, 1, 3, 4, 5, 6 do schema 4.00). CHV_CTE_REF: Mov_Nota_Fiscal_Saida_Referenciada (Tipo_Referencia cte_substituido) e Mov_Nota_Fiscal_Entrada_Referenciada (substituicao). VL_DOC: Valor_Total. VL_DESC: soma de Valor_Desconto_Item. IND_FRT: ID_Modalidade_Frete. VL_SERV: Mov_Cte.Valor_Prestacao. VL_BC_ICMS, VL_ICMS: Mov_Apuracao_Tributo_Item (na entrada só com Gera_Credito). VL_NT: derivável do CST e do valor desonerado. COD_INF: Mov_Nota_Fiscal_Informacao_Complementar. COD_CTA: item.ID_Conta_Contabil. COD_MUN_ORIG e COD_MUN_DEST: Mov_Cte.ID_Municipio_Origem e _Destino | (a) BP-e 63: nenhuma estrutura (Mov_Cte só cobre CT-e e CT-e OS; sem tipo de BP-e, sem município de origem e destino do bilhete). (b) 9999999 (exterior) e 9999998 (origem do CT-e simplificado, campo 24): não há onde guardar o código; Cad_Municipio.Codigo_IBGE exige 2 primeiros dígitos iguais à UF. O campo 25 (destino) não aceita mais 9999998 e, a partir de 2027, o guia veda o 9999998: a regra precisa viver em Cad_Obrigacao_Leiaute_Campo.Valores_Validos com vigência, não em código. (c) Modelos 08 e 8B de saída: município de origem e destino (obrigatório em toda saída desde 2022) só existe em Mov_Cte, que é eletrônico. (d) Sub-quadro por modelo abaixo |
| D100 por modelo | (sub-quadro) | | 57 CT-e: COBERTO, salvo (b). 67 CT-e OS: COBERTO (a descrição de Tipo_Cte cita "CT-e e CT-e OS"), salvo (b). 63 BP-e: AUSENTE (a). 08 e 8B: entrada COBERTO via nota de entrada com o modelo; saída PARCIAL por (c); o ERP não tem motor de emissão desses modelos. 07, 09, 10, 11, 26, 27: N/A em 2019+ | ver (a), (b), (c) |
| D101 | Informação complementar, EC 87/15 (57, 63, 67) | PARCIAL | Mov_Apuracao_Tributo_Item tem ID_Estado_Destino ("UF de destino do DIFAL e do FCP de destino"). A regra de não apresentar (UFs iguais ou 9999999) deriva de Mov_Cte | VL_FCP_UF_DEST, VL_ICMS_UF_DEST e VL_ICMS_UF_REM: não há como separar as três parcelas por documento. Cad_Imposto (Sigla aberta, sem FCP nem DIFAL nominal) e a linha de tributo não dizem qual linha é qual. VL_ICMS_UF_REM é zero desde 2019, mas o zero precisa de parâmetro com vigência |
| D110 | Itens da NF de transporte 07 | COBERTO-DERIVADO (N/A 2019+) | NUM_ITEM: Numero_Item; COD_ITEM: ID_Produto_Servico; VL_SERV: Valor_Total do item; VL_OUT: Valor_Outras_Despesas_Item | nenhum |
| D120 | Complemento da NF de transporte 07 | AUSENTE (N/A 2019+) | nada no dicionário para município de origem e destino em nota que não seja CT-e | COD_MUN_ORIG, COD_MUN_DEST, VEIC_ID, UF_ID. Sem efeito prático |
| D130 | Complemento do CTRC 08, 8B e CT-e simplificado 57 (TP_CT-e 5 e 6, desde 01/2025) | PARCIAL | COD_PART_CONSG no CT-e simplificado: o tomador (Mov_Cte.ID_Participante_Tomador). VEIC_ID e UF_ID (OC): Cad_Veiculo_Transporte (Placa, ID_Estado_Licenciamento) via Mov_Mdfe_Documento pela chave. VL_FRT, VL_LIQ_FRT: só o total do CT-e (Mov_Cte.Valor_Prestacao, Mov_Cte_Componente_Valor) | (a) CT-e simplificado exige 1 registro por entrega ("identificar individualmente cada entrega/prestação"), com município de origem e destino e VL_FRT próprios, e o D100.VL_SERV deve ser igual à soma dos VL_FRT. Mov_Cte tem um só origem, um só destino e um só valor; não há entidade de detalhe por entrega. (b) VL_SEC_CAT, VL_DESP, VL_PEDG, VL_OUT: Mov_Cte_Componente_Valor guarda só Nome_Componente em texto livre; falta a classe do componente (frete peso, Sec/Cat, despacho, pedágio, outros) para somar por campo. (c) COD_PART_RED e IND_FRT_RED (0, 1, 2, 9): Mov_Cte tem Tipo_Servico (redespacho) mas não o participante redespachado nem quem paga o frete do redespacho. (d) COD_PART_CONSG do CTRC 08 de saída: sem campo, sem efeito prático |
| D140 | Complemento do conhecimento aquaviário 09 | AUSENTE (N/A 2019+) | Mov_Cte.Modal aceita aquaviario mas não há grupo do modal | IND_VEIC, VEIC_ID (IRIM), IND_NAV, VIAGEM, VL_DESP_PORT, VL_DESP_CAR_DESC, VL_FRT_MM e demais. Sem efeito prático |
| D150 | Complemento do conhecimento aéreo 10 | AUSENTE (N/A 2019+) | idem (Modal aereo sem grupo) | VEIC_ID (aeronave), VIAGEM, IND_TFA, VL_PESO_TX, taxas. Sem efeito prático |
| D160 | Carga transportada (08, 8B, 09, 10, 11, 26, 27) | PARCIAL (só 08 e 8B contam) | CNPJ_CPF_REM, IE_REM, CNPJ_CPF_DEST, IE_DEST: participantes remetente e destinatário de Mov_Cte; COD_MUN_ORI e COD_MUN_DEST: Mov_Cte | DESPACHO (número do despacho, OC). O CT-e 57 não usa D160 (exceção 4 do D100) |
| D161 | Local da coleta e entrega (08, 8B, 09, 10, 11, 26) | PARCIAL (só 08 e 8B contam) | Mov_Cte tem expedidor e recebedor (participantes) e o modal | IND_CARGA (tipo de transporte da carga coletada: 0 rodoviário a 5 aéreo, 9 outros) sem campo próprio (parece derivar de Mov_Cte.Modal, mas a lista difere: falta "rodo-ferroviário"); município do local de coleta e de entrega: só se for o do participante expedidor ou recebedor; confirmar a regra |
| D162 | Documentos fiscais da carga (08, 8B, 09, 10, 11, 26, 27) | PARCIAL (só 08 e 8B contam) | Mov_Cte_Documento_Transportado: Serie, Numero_Documento, Data_Emissao, Valor_Documento (VL_DOC), Valor_Produtos (VL_MERC), Peso_Kg (PESO_BRT, só nota em papel), Modelo_Nf_Papel (COD_MOD); para NF-e, chave e ID_Documento_Fiscal | QTD_VOL (obrigatório) e PESO_LIQ: sem campo por documento transportado; PESO_BRT só existe para NF em papel |
| D170 | Complemento do conhecimento multimodal 26 | AUSENTE (N/A 2019+) | nada | COD_PART_CONSG, COD_PART_RED, OTM, IND_NAT_FRT, VL_GRIS, VL_PDG e demais. Sem efeito prático |
| D180 | Modais (26) | AUSENTE (N/A 2019+) | nada | todos. Sem efeito prático |
| D190 | Analítico dos documentos de transporte | COBERTO-DERIVADO | Agrupa os itens por CST (ID_Cst), CFOP (ID_CFOP_Entrada ou _Saida) e alíquota (Aliquota_Efetiva). VL_OPR: itens mais frete, seguro e outras despesas; VL_BC_ICMS e VL_ICMS: Base_Calculo_Efetiva e Valor_Tributo; VL_RED_BC: Base_Calculo_Bruta menos Base_Calculo_Efetiva (Mecanismo_Reducao); COD_OBS: Mov_Nota_Observacao_Lancamento | nenhum campo. Ver dúvida 9 (COD_OBS por combinação) |
| D195 | Observações do lançamento fiscal | COBERTO | Mov_Nota_Observacao_Lancamento: ID_Observacao (COD_OBS, Cad_Observacao_Lancamento_Fiscal), Texto_Complementar (TXT_COMPL) | nenhum |
| D197 | Outras obrigações e ajustes do documento | PARCIAL | Mov_Nota_Ajuste_Documento: COD_AJ (ID_Codigo_Ajuste, tabela 5.3), DESCR_COMPL_AJ, COD_ITEM (Tipo_Item_Origem e ID_Item_Origem), VL_BC_ICMS, ALIQ_ICMS, VL_ICMS, VL_OUTROS, sub-apuração | IND_BENEFICIO (campo 09, novo em 01/2027; 0, 1, 2, 3 ou 9; obrigatório quando o 3º dígito do COD_AJ não é 9). Não existe em nenhuma entidade do dicionário |
| D300 | Analítico dos bilhetes consolidados (13, 14, 15, 16) | COBERTO-DERIVADO (condicional) | Só se cada bilhete for lançado como Mov_Nota_Fiscal_Saida de modelo do tipo "passagem" (domínio aberto de Cad_Modelo_Documento_Fiscal): faixa por série e subsérie, datas, CST, CFOP, alíquota, base e ICMS vêm dos itens | nada no nível de campo. O dicionário não diz que o bilhete individual é lançado; ver dúvida 1 |
| D301 | Bilhetes cancelados | COBERTO-DERIVADO (condicional) | Notas da faixa com ID_Situacao_Documento = cancelado (mesma condição do D300) | nenhum |
| D310 | Complemento dos bilhetes, por município de origem | PARCIAL | Valores por município: derivados do bilhete | COD_MUN_ORIG do bilhete: Mov_Nota_Fiscal_Saida não tem município de origem do serviço (Mov_Cte tem, mas é CT-e) |
| D350 | Equipamento ECF (2E, 13, 14, 15, 16) | COBERTO | Cad_Equipamento_Fiscal (Tipo_Equipamento = ecf): Modelo_Equipamento (ECF_MOD), Numero_Serie_Fabricacao (ECF_FAB), Numero_Caixa (ECF_CX), ID_Modelo_Documento (COD_MOD) | nenhum campo. Dúvida 6: a descrição do campo lista só os modelos 02, 2D, 59 e 65 |
| D355 | Redução Z | COBERTO | Mov_Ecf_Reducao_Z: Data_Movimento (DT_DOC), Contador_Reinicio_Operacao (CRO), Contador_Reducao_Z (CRZ), Numero_Coo_Final, Grande_Total_Final (GT_FIN), Valor_Venda_Bruta (VL_BRT). As descrições citam C405, os dados são os mesmos | nenhum |
| D360 | PIS e COFINS totalizados no dia | COBERTO-DERIVADO | Soma de Mov_Ecf_Reducao_Z_Tributo.Valor_Tributo por ID_Imposto (PIS, Cofins) e Redução Z. Dispensado quando há EFD-Contribuições do mesmo período | nenhum |
| D365 | Totalizadores parciais da Redução Z | AUSENTE | Mov_Ecf_Reducao_Z_Tributo só tem PIS e Cofins; nada para ICMS por totalizador | COD_TOT_PAR, VLR_ACUM_TOT, NR_TOT, DESCR_NR_TOT. É a mesma lacuna do C420 (ECF de mercadoria); confirmar se há tratamento no Bloco C |
| D370 | Complemento dos documentos informados (13 a 16 e 2E) | AUSENTE | nada | COD_MUN_ORIG, QTD_BILH, VL_SERV, VL_BC_ICMS, VL_ICMS por município de origem |
| D390 | Analítico do movimento diário (ECF) | AUSENTE | Mov_Ecf_Reducao_Z_Tributo não tem ICMS, CST, CFOP, alíquota nem ISSQN. Não é derivável de documentos porque a fonte é a Redução Z | todos os valores (VL_OPR, VL_BC_ISSQN, ALIQ_ISSQN, VL_ISSQN, VL_BC_ICMS, VL_ICMS, COD_OBS) |
| D400 | Resumo de movimento diário, RMD (18) | PARCIAL | Pode ser nota de saída de modelo 18 (Numero, Serie, Subserie, Data_Emissao, ID_Situacao_Documento, Valor_Total, itens, impostos, COD_CTA) | COD_PART é a agência, filial ou posto: Mov_Nota_Fiscal_Saida só tem cliente e filial emitente. Depende do modelo 18 estar na carga de Cad_Modelo_Documento_Fiscal_Codigo |
| D410 | Documentos informados no RMD (13 a 16) | PARCIAL | Faixas e totais derivam dos bilhetes (mesma condição do D300) | vínculo entre bilhete e RMD (o bilhete do D400 não pode repetir no D300); não há campo |
| D411 | Bilhetes cancelados do RMD | PARCIAL | ID_Situacao_Documento do bilhete | mesmo vínculo com o RMD |
| D420 | Complemento do RMD, por município de origem | PARCIAL | Valores derivados | COD_MUN_ORIG do bilhete (como D310) |
| D500 | NF de comunicação 21 e telecomunicação 22 | PARCIAL | Mov_Nota_Fiscal_Entrada/Saida com modelo 21 ou 22, mais Mov_Nota_Fiscal_Utilidade: VL_SERV_NT (Valor_Servico_Nao_Tributado_Icms), VL_TERC (Valor_Cobrado_Terceiros), VL_DA (Valor_Despesas_Acessorias). Demais campos como no D100 (Subserie, DT_A_P, COD_INF, VL_PIS e VL_COFINS em Mov_Apuracao_Tributo_Item, COD_CTA). Entrada fica COBERTO | TP_ASSINANTE (campo 24, obrigatório na saída): domínio próprio do D500 (1 comercial/industrial, 2 poder público, 3 residencial/PF, 4 público, 5 semi-público, 6 outros). O dicionário só tem tipo_assinante_nfcom (Cad_Nfcom_Assinante e Cad_Ponto_Servico_Utilidade), com outros códigos, e só para NFCom. Sem efeito prático se o Mlegate não escritura saída de 21 e 22 |
| D510 | Itens da NF 21 e 22 (só saída) | PARCIAL | Numero_Item; ID_Produto_Servico (COD_ITEM); ID_Classificacao_Item_Utilidade (COD_CLASS, tabela 4.4.1); Quantidade; ID_Unidade_Medida; Valor_Total; Valor_Desconto_Item; CST, CFOP, base, alíquota e ICMS em Mov_Apuracao_Tributo_Item; base e ICMS de outras UFs por ID_Estado_Devedor; ID_Tipo_Receita_Comunicacao (IND_REC); VL_PIS e VL_COFINS; ID_Conta_Contabil | COD_PART (campo 17, participante da receita de terceiros): o item de saída não tem participante. A regra "IND_REC 1, 5 ou 9 obriga base, alíquota e ICMS zero" é validação, não campo |
| D530 | Terminal faturado (21 e 22, só saída) | PARCIAL | Para NFCom: Cad_Nfcom_Assinante (ID_Tipo_Servico_Utilizado dá IND_SERV, Numero_Terminal_Principal dá COD_AREA e TERMINAL) e Mov_Nfcom_Fatura (Data_Uso_Inicio, Data_Uso_Fim, Competencia dá PER_FISCAL). Os dados de uso existem, mas só no pacote NFCom | Para nota 21 e 22 de saída: nenhuma entidade de terminal (Cad_Nfcom_Assinante é 1:1 com Mov_Nfcom). Campo 05 PER_FISCAL agora é N com 6 posições (MMAAAA): Competencia serve se a geração formatar assim. Os 7 tipos de tpServUtil (inclui "vários") não casam um a um com IND_SERV (0, 1, 2, 3, 4, 9) |
| D590 | Analítico da NF 21 e 22 | COBERTO-DERIVADO | Mesmo mecanismo do D190, mais VL_BC_ICMS_UF e VL_ICMS_UF (linhas com ID_Estado_Devedor diferente da UF do informante) | nenhum |
| D600 | Consolidação 21 e 22 (não obrigadas ao Convênio 115) | COBERTO-DERIVADO (condicional) | Soma das notas de saída 21 e 22 por município (Mov_Nota_Fiscal_Utilidade.ID_Municipio_Consumo), classe de consumo (ID_Faixa_Consumo, Servico = comunicacao, Modelos_Aplicaveis 21 e 22, Consolida_Documentos), série, subsérie e data; QTD_CONS é contagem; VL_SERV_NT, VL_TERC, VL_DA da Utilidade | nenhum campo. Condição: nota individual lançada; escolha entre D500 e D600 é parâmetro (dúvida 8) |
| D610 | Itens do consolidado | COBERTO-DERIVADO | Itens agrupados: COD_CLASS (ID_Classificacao_Item_Utilidade), COD_ITEM, QTD, UNID, VL_ITEM, VL_DESC, CST, CFOP, alíquota, base, ICMS, base e ICMS de outras UFs, redução, PIS, COFINS, COD_CTA | nenhum |
| D690 | Analítico do consolidado | COBERTO-DERIVADO | Como D590 | nenhum |
| D695 | Consolidação 21 e 22 (Convênio ICMS 115/03) | AUSENTE | nada. O único traço do Convênio 115 é Hash_Convenio_115 nas notas referenciadas | NRO_ORD_INI, NRO_ORD_FIN, DT_DOC_INI, DT_DOC_FIN, NOM_MEST (nome do arquivo mestre), CHV_COD_DIG (hash de 32). Só vale se o Mlegate for prestador sujeito ao convênio |
| D696 | Analítico do D695 | PARCIAL | Os valores por CST, CFOP e alíquota derivam das notas, como no D590 | vínculo da nota com o intervalo do D695 (série e faixa de ordem do arquivo mestre) |
| D697 | Outras UFs, TV por assinatura via satélite | COBERTO-DERIVADO (condicional) | Base e ICMS por UF do tomador: UF do participante (endereço) ou ID_Estado_Devedor | nenhum campo; só tem sentido com D695 |
| D700 | NFCom (62), entrada e saída | PARCIAL | IND_OPER, IND_EMIT, COD_PART (só entrada), COD_MOD, COD_SIT (00 e 08), SER (Serie, texto), NUM_DOC, DT_DOC, DT_E_S, VL_DOC, VL_DESC, COD_INF, VL_PIS, VL_COFINS, CHV_DOCe (Chave_Acesso). FIN_DOCe: Finalidade (normal, ajuste, substituicao, nos dois sentidos). TIP_FAT: ID_Tipo_Faturamento (Mov_Nfcom e Mov_Nfcom_Entrada). VL_SERV, VL_SERV_NT (itens sem destaque), VL_TERC (item com Cnpj_Cobranca_Terceiro), VL_DA (Valor_Outras_Despesas_Item), DED (itens com Natureza_Valor = deducao, o "grupo 590"), VL_BC_ICMS e VL_ICMS: itens. COD_MUN_DEST (saída): município do assinante (Cad_Nfcom_Assinante.ID_Municipio_Terminal ou endereço). Referências: Competencia_Emissao (MES_DOC_REF, campo 30), Hash_Convenio_115 (HASH_DOC_REF), Chave_Referenciada (CHV_DOCe_REF); na entrada também Modelo_Papel, Serie_Papel, Numero_Papel | (a) Saída: Mov_Nota_Fiscal_Saida_Referenciada não tem modelo, série nem número do documento 21 ou 22 substituído (COD_MOD_DOC_REF, SER_DOC_REF, NUM_DOC_REF); isso trava também a emissão do gSub/gNF. (b) Entrada: Serie_Papel tem 3 posições e SER_DOC_REF tem 4; as descrições dessas colunas falam só de NFGas e NF3e. (c) Nas entradas, VL_DOC, VL_DESC, VL_SERV, VL_SERV_NT, VL_TERC e VL_DA ignoram os cClass 110, 120 e 130: o dicionário não diz que flag de Cad_Nfcom_Classificacao_Servico marca esses grupos (dúvida 7). (d) NFCom de ajuste de entrada exige COD_PART igual ao próprio informante (dúvida 10) |
| D730 | Analítico da NFCom | COBERTO-DERIVADO | Itens por CST, CFOP e alíquota; VL_OPR só dos serviços próprios (exclui o que não é próprio, pela classificação do cClass) | nenhum campo |
| D731 | FCP da NFCom | PARCIAL | Mov_Nfcom_Item_Processo.Valor_Fcp existe, mas só no grupo de processo (gProcRef) | VL_FCP_OP do item comum: sem campo nem imposto nominal (mesma lacuna do D101) |
| D735 | Observações do lançamento (62) | COBERTO | Mov_Nota_Observacao_Lancamento | nenhum |
| D737 | Outras obrigações e ajustes (62) | PARCIAL | Mov_Nota_Ajuste_Documento, como D197 | IND_BENEFICIO (campo 09, 01/2027) |
| D750 | Escrituração consolidada da NFCom | COBERTO-DERIVADO | Soma das NFCom de saída normais (Finalidade normal, COD_SIT 00) por SER, DT_DOC e IND_PREPAGO (Mov_Nfcom.Indicador_Pre_Pago: 0 pré, 1 pós); DED pela classificação | nenhum campo. Falta definir o parâmetro "a UF manda consolidar a NFCom de saída" (dúvida 8) |
| D760 | Analítico do D750 | COBERTO-DERIVADO | Como D730 | nenhum |
| D761 | FCP do D760 | PARCIAL | Como D731 | VL_FCP_OP |
| D990 | Encerramento do Bloco D | COBERTO-DERIVADO | QTD_LIN_D é contagem na geração | nenhum |

###### Lacunas reais (para registrar)

1. IND_BENEFICIO em D197 e D737 (período 01/2027 em diante). Não existe em lugar nenhum do dicionário. É o mesmo buraco de C197, C597, E111, E220 e 1921 (ver res_1.md, lacuna 1). Mov_Nota_Ajuste_Documento precisa do campo Indicador_Beneficio (0, 1, 2, 3, 9), obrigatório quando o terceiro dígito do código de ajuste não é 9, com sugestão por código de ajuste em Cad_Icms_Codigo_Ajuste (parâmetro com vigência).
2. FCP e DIFAL por documento (D101, D731, D761). Mov_Apuracao_Tributo_Item tem ID_Estado_Destino, mas nada diz qual linha é o ICMS de destino, o ICMS do remetente e o FCP. Faltam linhas nominais em Cad_Imposto (ou um tipo de parcela na linha de tributo) e o item de NFCom/CT-e passa a guardá-las. D101.VL_ICMS_UF_REM (zero após 2019) precisa de parâmetro com vigência.
3. CT-e simplificado, D130 (desde 01/2025): falta uma entidade de detalhe por entrega (município de origem e destino, valor líquido, valor do frete, componentes, documentos transportados), a classe do componente de valor (frete peso, Sec/Cat, despacho, pedágio, outros) em Mov_Cte_Componente_Valor, o participante redespachado e o tipo do frete do redespacho (IND_FRT_RED).
4. Municípios sentinela. 9999999 (exterior) e 9999998 (origem do CT-e simplificado, D100.24) não têm lugar. Cad_Municipio.Codigo_IBGE exige UF pelos 2 primeiros dígitos. O campo 25 do D100 não aceita 9999998 e, de 2027 em diante, o guia veda o 9999998; isso deve estar em Cad_Obrigacao_Leiaute_Campo.Valores_Validos com vigência e não em código.
5. BP-e (63): sem estrutura para tipo de BP-e (TP_CT-e do D100), origem e destino, e para a regra do D101 (obrigatório no BP-e interestadual). Só importa se o Mlegate emitir passagem.
6. Cad_Obrigacao_Leiaute_Campo.Eh_Obrigatorio é um único booleano. O guia tem obrigatoriedade separada para Entradas e Saídas e a condicional "OC" (por exemplo D100.24 e .25, D700.31 N na entrada e O na saída, D500.24 OC e O, todo o D130 a D420 "Não" na entrada). Falta onde guardar a coluna de entrada e a de saída.
7. D700 saída: modelo, série e número do documento 21 ou 22 substituído em Mov_Nota_Fiscal_Saida_Referenciada. Efeito colateral na emissão da NFCom de substituição.
8. D500, D510 e D530 de saída (modelos 21 e 22): TP_ASSINANTE (domínio 1 a 6 próprio), COD_PART do D510 e o terminal faturado do D530 só existem para NFCom. Só entra se o Mlegate escriturar saída 21 e 22.
9. D695 (Convênio ICMS 115/03): nenhuma entidade do arquivo mestre. D696 sem vínculo com o intervalo. Só se o Mlegate for sujeito ao convênio.
10. ECF no Bloco D e bilhetes (D365, D370, D390, D400 a D420, D310): sem totalizador parcial nem ICMS na Redução Z, sem município de origem do bilhete, sem vínculo bilhete e RMD. Só se o Mlegate presta transporte de passageiros; entram pelo parâmetro de habilitação por empresa.
11. D160 a D162 (só CTRC 08 e 8B): faltam DESPACHO, QTD_VOL e PESO_LIQ por documento transportado. Sem efeito prático se o Mlegate não escritura CTRC em papel.
12. Fora do Bloco D, mas visto no caminho: nenhum registro de totalizador parcial de ICMS da Redução Z (C420, C490), pois Mov_Ecf_Reducao_Z_Tributo só tem PIS e Cofins.

Registros sem efeito prático por serem de 2018 para trás (não contam como lacuna): D110, D120, D140, D150, D170, D180 e D160 a D162 para os modelos 09, 10, 11, 26 e 27.

###### Dúvidas

1. O Mlegate presta ou lança transporte de passageiros (13 a 16, 18, 2E, BP-e), serviço 21 e 22 de saída ou arquivos do Convênio 115? Se não, vale declarar esses registros fora de escopo, sem lançar como lacuna. D300 e D301 só ficam COBERTO-DERIVADO se o bilhete individual for lançado como nota de saída; o dicionário não afirma isso.
2. Enumerações cortadas no dict_dump.txt: Mov_Cte.Tipo_Cte (a lista parece ter "anulacao", "substituto" e "substituicao", e a descrição diz que o schema 4.00 só tem 0, 1, 3, 4, 5, 6) e Tipo_Referencia das duas Referenciada. Confirmar o mapa para TP_CT-e e que a entrada também aceita CT-e substituído (hoje só a saída lista cte_substituido; a entrada tem "substituicao" genérico).
3. ID_Modalidade_Frete (domínio modalidade_frete) é o modFrete da NF-e (emitente, destinatário, terceiros, sem frete). O D100.IND_FRT tem 0, 1, 2, 9 com outro significado (0 emitente, 1 destinatário/remetente, 2 terceiros, 9 sem frete). Confirmar se o mesmo domínio serve ou se precisa de mapa por modelo (Mov_Cte.Papel_Tomador ajuda).
4. 9999999 e 9999998 em Cad_Municipio: a descrição de Mov_Cte.ID_Municipio_Envio diz "9999999 nas operações com o exterior", mas Cad_Municipio.Codigo_IBGE exige 2 dígitos de UF. Como o código entra? (lacuna 4)
5. Carga de Cad_Modelo_Documento_Fiscal_Codigo para o COD_MOD do Bloco D: 08, 8B, 13 a 16, 18, 21, 22, 2E, 57, 62, 63, 67 (e 07, 09, 10, 11, 26, 27 apenas com vigência até 2018). A estrutura permite; não vi a carga. Subserie é descrita para C395, C500 e C600 e precisa valer também para D100, D400 e D500.
6. Cad_Equipamento_Fiscal.ID_Modelo_Documento descreve "02, 2D, 59 ou 65"; o D350 usa 2E, 13, 14, 15 e 16. Um ECF que emite mais de um modelo precisa de mais de uma linha D350.
7. Cad_Nfcom_Classificacao_Servico: os cClass 110, 120 e 130 (excluídos dos totais de entrada do D700) correspondem aos flags Indicador_Faturamento_Centralizado, Indicador_Cofaturamento e Indicador_Ressarcimento? Se não, falta um atributo de grupo do cClass. O mesmo vale para DED, que o guia amarra ao "grupo 590" enquanto a tabela usa Natureza_Valor (código iniciado por 5 deduz).
8. Parâmetros por UF com vigência (em Cad_Obrigacao_Parametro_Definicao): "a UF manda escriturar a NFCom de saída de forma consolidada (D750) ou individual (D700)"; "empresa não obrigada ao Convênio 115 escritura 21 e 22 por D500 ou por D600"; "o Mlegate está sujeito ao Convênio 115". Não vi a definição desses parâmetros; a estrutura comporta.
9. D190.COD_OBS: a observação está por nota (Mov_Nota_Observacao_Lancamento), e o D190 pede o COD_OBS por combinação de CST, CFOP e alíquota. Com várias observações na mesma nota, qual vai para qual linha analítica? Falta uma regra ou um vínculo com o item.
10. D700 NFCom de ajuste de entrada: COD_PART deve apontar o próprio informante. Mov_Nota_Fiscal_Entrada.ID_Participante_Fornecedor é obrigatório; confirmar que a própria filial existe como participante (0150).
11. As descrições de ID_Tipo_Receita_Comunicacao, ID_Classificacao_Item_Utilidade (D600, D601, D605), Mov_Ecf_Reducao_Z (C405) e Mov_Ecf_Reducao_Z_Tributo (C481 e C485) citam só registros da EFD-Contribuições ou do Bloco C. Confirmar que os mesmos campos alimentam D510, D610, D355 e D360 da EFD-ICMS/IPI e acrescentar os registros às descrições.
12. D100.SER: "se não existir série para CT-e, informar 000". Esse valor padrão precisa ser parâmetro com vigência (regra 3) ou vir sempre da chave de acesso. No CT-e recebido a série vem na chave; no emitido vem de Cad_Serie_Documento_Fiscal.
13. MDF-e não tem registro no Bloco D. Entrou na conferência só como origem opcional de VEIC_ID e UF_ID (Mov_Mdfe_Documento liga a chave do CT-e ao veículo de tração).


## Anexo E — Blocos E e K


Fontes: /tmp/efd324.txt (leiaute campo a campo, linhas 13895-15760 para o E e 16542-17780 para o K), guide_EK.txt, dict_dump.txt.
Regras aplicadas: (1) o ERP só registra, o arquivo é gerado; (2) totais, abertura e encerramento são COBERTO-DERIVADO se a origem existe; (3) parâmetros com vigência e sem valor oculto.

Limitação da fonte: o dict_dump.txt corta o tipo em cerca de 80 caracteres e a descrição em cerca de 200. As listas de enumeração longas ficaram truncadas (Cad_Icms_Codigo_Ajuste.Natureza, Mov_Producao_Correcao.Origem_Correcao, Mov_Ordem_Producao_Apontamento.Tipo_Registro_Bloco_K, Mov_Apuracao_Ajuste_Detalhe.Tipo_Documento_Vinculado). Admiti que cobrem os valores citados na descrição ("1 a 9", "0 a 3 e 9"), mas não consegui conferir um a um. Para K200/Propriedade e para a industrialização por encomenda li também os documentos 04 e 06 do Project (busca).

Correções de premissa sobre o Guia 3.2.4:
- IND_BENEFICIO só existe em E111 (campo 05), E220 (campo 05), 1921 (campo 05), C197, C597, D197 e D737 (campo 09), e vale a partir do período de janeiro de 2027. O E311 não tem esse campo.
- MES_REF é o campo 10 de E116, E250 e E316 (obrigatório desde 2011). Não é novidade do E116 apenas.
- CHV_DOCe é o campo 10 do E113 e do E240, e o campo 07 do E313. O E531 usa CHV_NFE (campo 10, só modelo 55).

###### 1. Bloco E

| Registro | Nome | Veredito | Onde está | Campos que faltam |
|---|---|---|---|---|
| E001 | Abertura do bloco E | COBERTO-DERIVADO | IND_MOV sai da existência de apuração de ICMS/IPI (Mov_Apuracao_Icms_Proprio, _St, _Difal, Mov_Apuracao_Ipi) | nenhum |
| E100 | Período da apuração do ICMS | COBERTO-DERIVADO | Mov_Apuracao_Icms_Proprio.Competencia (DT_INI e DT_FIN = mês) | só existe período mensal; sem lacuna para apuração mensal (ver dúvida D3) |
| E110 | Apuração do ICMS - operações próprias (15 campos) | COBERTO | Mov_Apuracao_Icms_Proprio: Total_Debitos, Ajustes_Debito_Documento, Ajustes_Debito, Estornos_Credito, Total_Creditos, Ajustes_Credito_Documento, Ajustes_Credito, Estornos_Debito, Saldo_Credor_Anterior, Saldo_Apurado, Deducoes, Icms_Recolher, Saldo_Credor_Transportar, Debitos_Especiais. As validações da 3.2.3 têm origem: documentos em Mov_Apuracao_Tributo_Item (com ID_Situacao_Documento para COD_SIT 01, 07 e 10), C197/D197 em Mov_Nota_Ajuste_Documento (3º e 4º caracteres do código em Cad_Icms_Codigo_Ajuste.Natureza e Indicador_Subapuracao) e E111 em Mov_Apuracao_Ajuste | nenhum campo. Regras de cálculo sem parâmetro explícito: ver D1 |
| E111 | Ajuste/benefício/incentivo da apuração | PARCIAL | Mov_Apuracao_Ajuste (Tipo_Apuracao = icms_proprio) + Cad_Icms_Codigo_Ajuste: COD_AJ_APUR (Codigo), DESCR_COMPL_AJ, VL_AJ_APUR | IND_BENEFICIO (campo 05, obrigatório, valores 0/1/2/3/9, LC 214/2025 art. 385 V a/b/c, a partir de 01/2027). Não existe em Mov_Apuracao_Ajuste, Cad_Icms_Codigo_Ajuste nem Cad_Beneficio_Fiscal_Icms |
| E112 | Informações adicionais dos ajustes | COBERTO | Mov_Apuracao_Ajuste_Detalhe: Numero_Documento_Arrecadacao (NUM_DA), Numero_Processo (até 60), Origem_Processo (0/1/2/9), Descricao_Processo (PROC), Texto_Complementar | nenhum |
| E113 | Identificação dos documentos fiscais do ajuste | PARCIAL (só no caso de documento fora do ERP) | Mov_Apuracao_Ajuste_Documento: ID_Documento_Fiscal ou Item de origem (dá COD_PART, COD_MOD, SER, SUB, NUM_DOC, DT_DOC e COD_ITEM), Valor (VL_AJ_ITEM), Chave_Documento (código até 50, texto; CHV_DOCe tem 44 posições, o gerador precisa validar o tamanho e o DV) | Quando só há Chave_Documento (documento de terceiro ou fora do ERP): COD_PART, COD_MOD, SER, SUB, NUM_DOC e DT_DOC. A chave só dá modelo, série, número e AAMM, não o dia de emissão |
| E115 | Valores declaratórios | COBERTO | Mov_Apuracao_Informacao_Adicional: COD_INF_ADIC (Cad_Classe_Sistema, tabela 5.2), Valor_Informacao, Descricao_Complementar | nenhum (ver D6 sobre UF da tabela 5.2) |
| E116 | Obrigações do ICMS recolhido ou a recolher | PARCIAL | Mov_Apuracao_Obrigacao_Recolher + Cad_Icms_Obrigacao_Recolher: COD_OR, COD_REC (Codigo_Receita), VL_OR (Valor), DT_VCTO (Data_Vencimento), MES_REF (Mes_Referencia), NUM_PROC | IND_PROC, PROC e TXT_COMPL. NUM_PROC está com até 15 posições (o Guia admite 60). MES_REF está como opcional "quando a UF exige", mas o Guia o exige sempre desde 2011 |
| E200 | Período da apuração do ICMS-ST | COBERTO-DERIVADO | Mov_Apuracao_Icms_St.ID_Estado + Competencia | nenhum |
| E210 | Apuração do ICMS-ST (15 campos) | COBERTO | Mov_Apuracao_Icms_St: Saldo_Credor_Anterior, Devolucoes, Ressarcimentos (de Mov_Icms_St_Ressarcimento), Outros_Creditos, Ajustes_Credito_Documento, Icms_Retido, Outros_Debitos, Ajustes_Debito_Documento, Saldo_Devedor, Deducoes, Icms_Recolher, Saldo_Credor_Transportar, Debitos_Especiais | IND_MOV_ST não é campo, mas é derivável (existência de operação com ST na UF e no período) |
| E220 | Ajuste/benefício/incentivo ICMS-ST | PARCIAL | Mov_Apuracao_Ajuste (Tipo_Apuracao = icms_st) | IND_BENEFICIO (igual ao E111) |
| E230 | Informações adicionais dos ajustes ST | COBERTO | Mov_Apuracao_Ajuste_Detalhe | nenhum |
| E240 | Documentos fiscais dos ajustes ST | PARCIAL (só no caso de documento fora do ERP) | Mov_Apuracao_Ajuste_Documento | Mesmos campos do E113. Aqui COD_PART é obrigatório no Guia |
| E250 | Obrigações do ICMS-ST a recolher | PARCIAL | Mov_Apuracao_Obrigacao_Recolher (Tipo_Apuracao = icms_st) + Cad_Icms_Obrigacao_Recolher (COD_REC da UF do substituído) | IND_PROC, PROC, TXT_COMPL; NUM_PROC com tamanho 15 em vez de 60; MES_REF opcional em vez de obrigatório |
| E300 | Período do DIFAL/FCP por UF | COBERTO-DERIVADO | Mov_Apuracao_Icms_Difal.ID_Estado_Destino + Competencia | nenhum (o nome do campo diz "destino" e o E300 também aceita UF de origem, ver D5) |
| E310 | Apuração do FCP e DIFAL (21 campos, leiaute desde 2017) | COBERTO | Mov_Apuracao_Icms_Difal: Indicador_Movimento (IND_MOV_FCP_DIFAL) e as colunas Difal_* e Fcp_* (saldo anterior, débitos, outros débitos, créditos, outros créditos, saldo devedor antes das deduções, deduções, a recolher, saldo a transportar, débitos especiais). Totais de C101/D101 vêm de Mov_Apuracao_Tributo_Item.ID_Estado_Destino | nenhum |
| E311 | Ajuste da apuração FCP/DIFAL | COBERTO | Mov_Apuracao_Ajuste (Tipo_Apuracao = icms_difal; 3º caractere do código 2 = DIFAL, 3 = FCP, em Cad_Icms_Codigo_Ajuste.Tipo_Apuracao difal/fcp) | nenhum. O E311 não tem IND_BENEFICIO no Guia 3.2.4 |
| E312 | Informações adicionais dos ajustes DIFAL/FCP | COBERTO | Mov_Apuracao_Ajuste_Detalhe | nenhum |
| E313 | Documentos fiscais dos ajustes DIFAL/FCP | PARCIAL (só no caso de documento fora do ERP) | Mov_Apuracao_Ajuste_Documento (CHV_DOCe no campo 07) | Mesmos campos do E113 |
| E316 | Obrigações DIFAL/FCP a recolher | PARCIAL | Mov_Apuracao_Obrigacao_Recolher (Tipo_Apuracao = icms_difal) | IND_PROC, PROC, TXT_COMPL; NUM_PROC 15 em vez de 60; MES_REF opcional em vez de obrigatório |
| E500 | Período da apuração do IPI | PARCIAL | Mov_Apuracao_Ipi.Tipo_Periodo (IND_APUR) e Competencia | DT_INI e DT_FIN do decêndio. Só há Competencia (mês); não dá para guardar os até três decêndios do mês |
| E510 | Consolidação dos valores do IPI | COBERTO-DERIVADO | Itens de nota (CFOP em ID_CFOP_Saida e ID_CFOP_Entrada; Valor_Total do item) + Mov_Apuracao_Tributo_Item com ID_Imposto = IPI (ID_Cst = CST_IPI, Base_Calculo_Efetiva, Valor_Tributo), somados por CFOP + CST | nenhum |
| E520 | Apuração do IPI (7 campos) | COBERTO-DERIVADO, com defeitos de rótulo | Mov_Apuracao_Ipi: Saldo_Credor_Anterior, Debitos, Creditos, Estornos, Ipi_Recolher, Saldo_Credor_Transportar. VL_OD_IPI e VL_OC_IPI vêm da soma de Mov_Apuracao_Ajuste (Tipo_Apuracao = ipi) por natureza (IND_AJ 0 e 1) | Não falta dado, mas: (a) a coluna Estornos diz guardar VL_OD_IPI e VL_OC_IPI juntos, e são dois valores distintos que incluem créditos presumidos e outros ajustes; (b) as descrições trocaram os campos: Ipi_Recolher aparece como VL_SC_IPI (saldo credor a transportar) e Saldo_Credor_Transportar como VL_SD_IPI (saldo devedor a recolher). Os nomes estão certos e os códigos do Guia estão invertidos |
| E530 | Ajustes da apuração do IPI | COBERTO | Mov_Apuracao_Ajuste (Tipo_Apuracao = ipi; IND_AJ pela Natureza débito/crédito do código; VL_AJ) + Cad_Icms_Codigo_Ajuste (COD_AJ de 3 posições, tabela 4.5.4) + Mov_Apuracao_Ajuste_Detalhe (IND_DOC em Tipo_Documento_Vinculado, NUM_DOC em Numero_Documento_Vinculado) | Nenhum campo. Ressalvas de obrigatoriedade em D7 (IND_DOC e DESCR_AJ são obrigatórios no Guia e aqui são opcionais; Tabela_Origem não tem a tabela 4.5.4) |
| E531 | Documentos fiscais dos ajustes do IPI (modelos 01 e 55) | PARCIAL (só no caso de documento fora do ERP) | Mov_Apuracao_Ajuste_Documento (CHV_NFE em Chave_Documento) | Mesmos campos do E113. No modelo 01 não há chave, então COD_PART, SER, SUB, NUM_DOC e DT_DOC dependem de haver nota no ERP |
| E990 | Encerramento do bloco E | COBERTO-DERIVADO | contagem de linhas do arquivo gerado (Mov_Escrituracao_Arquivo) | nenhum |

###### 2. Bloco K

| Registro | Nome | Veredito | Onde está | Campos que faltam |
|---|---|---|---|---|
| K001 | Abertura do bloco K | COBERTO-DERIVADO | IND_MOV = existe K100 com filho; habilitação em Cad_Filial_Perfil_Fiscal.Tipo_Leiaute_Bloco_K (vazio = não entrega) e Cad_Empresa_Modulo_Opcional | nenhum |
| K010 | Tipo de leiaute | COBERTO | Cad_Filial_Perfil_Fiscal.Tipo_Leiaute_Bloco_K {simplificado, completo, restrito_saldos}, com vigência | nenhum. A tabela de obrigatoriedade dos registros por leiaute não está em nenhuma entidade (ver L5) |
| K100 | Período de apuração ICMS/IPI | COBERTO-DERIVADO no caso mensal; PARCIAL se o IPI for decendial | Competencia do ICMS (mês). O período mais curto só aparece em Mov_Ordem_Producao_Apontamento.Data_Inicio_Periodo e Data_Fim_Periodo | Entidade de período decendial (mesma lacuna do E500). Sem apontamento no período, o K100 do decêndio não tem de onde sair, e o K200 por decêndio depende do saldo calculado até a data |
| K200 | Estoque escriturado | PARCIAL | Mov_Saldo_Estoque (Quantidade_Final por local, posição, produto, lote, competência; Propriedade = IND_EST; ID_Participante_Proprietario = COD_PART). O tipo de item vem de Cad_Produto_Servico (TIPO_ITEM) | IND_EST = 0 está coberto. IND_EST = 1 e 2 não têm origem: (a) o material do encomendante (documento 06, seção 8.2) nunca entra em Mov_Estoque_Movimento ("a Mlegate nunca é dona desse material"; "saldo de material de terceiro fica deliberadamente fora"), contradizendo o documento 04, que diz "entra no saldo sem valorização"; (b) o material próprio remetido ao industrializador sai por nota de remessa e não entra em local do tipo "terceiros". Mov_Estoque_Movimento_Item não tem Propriedade nem participante. Ver L2 |
| K210 | Desmontagem - item de origem | COBERTO | Mov_Producao_Desmontagem: Data_Inicio_Os, Data_Fim_Os, Codigo_Documento_Os, ID_Produto_Servico_Origem, Quantidade_Origem (6 casas) | nenhum. No Guia DT_INI_OS e COD_DOC_OS são condicionais e aqui são obrigatórios (ver D8) |
| K215 | Desmontagem - itens de destino | COBERTO | Mov_Producao_Desmontagem_Destino: ID_Produto_Servico_Destino, Quantidade_Destino | nenhum |
| K220 | Outras movimentações internas | COBERTO | Mov_Estoque_Reclassificacao: Data_Movimento, Produto_Origem, Produto_Destino, Quantidade_Origem, Quantidade_Destino | nenhum |
| K230 | Itens produzidos | COBERTO | Mov_Ordem_Producao (Data_Abertura = DT_INI_OP, Data_Conclusao = DT_FIN_OP, Codigo_Op_Sped = COD_DOC_OP até 30, ID_Produto_Servico) + Mov_Ordem_Producao_Apontamento (Tipo_Registro_Bloco_K = producao_k230, Quantidade_Produzida_Periodo = QTD_ENC, Encerrada) | nenhum. O parâmetro "informar por OP ou por período" não existe (ver D9) |
| K235 | Insumos consumidos | PARCIAL | Mov_Ordem_Producao_Item (COD_ITEM = ID_Produto_Servico_Componente, QTD = Quantidade_Consumida); DT_SAÍDA vem da data do movimento de estoque ligado (ID_Movimento_Estoque_Item_Saida) | DT_SAÍDA no caso da OP com Tipo_Ordem = industrializacao_terceiro: o material do encomendante não tem movimento de estoque, só a nota de remessa recebida, e o consumo não tem data. COD_INS_SUBST é descontinuado desde 2022 e não é necessário |
| K250 | Industrialização por terceiros - itens produzidos | COBERTO | Mov_Ordem_Producao_Apontamento (Tipo = terceiros_k250, Data_Producao_Terceiro = DT_PROD, Quantidade_Produzida_Periodo, Variacao_Estoque_Terceiro) | nenhum |
| K255 | Industrialização em terceiros - insumos consumidos | PARCIAL | Mov_Ordem_Producao_Item com Terceirizado = verdadeiro (COD_ITEM, QTD, nota de remessa e de retorno) | DT_CONS (data do reconhecimento do consumo). A saída por remessa dá a data da nota, não a do reconhecimento do consumo. Pode ser a Data_Producao_Terceiro, mas o dicionário não diz |
| K260 | Reprocessamento/reparo | COBERTO | Mov_Producao_Reprocesso: Codigo_Documento_Op_Os, ID_Produto_Servico, Data_Saida, Quantidade_Saida, Data_Retorno, Quantidade_Retorno | nenhum |
| K265 | Reprocessamento - mercadorias consumidas e/ou retornadas | COBERTO | Mov_Producao_Reprocesso_Item: ID_Produto_Servico_Insumo, Quantidade_Consumida, Quantidade_Retornada | nenhum |
| K270 | Correção de apontamento (K210, K220, K230, K250, K260, K291, K292, K301, K302) | COBERTO | Mov_Producao_Correcao (Tipo_Registro_Correcao = apontamento_producao; Origem_Correcao = ORIGEM 1 a 9; Data_Inicio_Apontamento, Data_Fim_Apontamento; ID_OP ou Codigo_Documento_Os; ID_Produto_Servico; Quantidade_Corrigida_Positiva e Negativa; vínculo com os dois inventários) | nenhum |
| K275 | Correção de apontamento e retorno de insumos | COBERTO | Mov_Producao_Correcao com Tipo_Registro_Correcao = insumo_ou_retorno e ID_Correcao_Principal apontando o K270 | COD_INS_SUBST sem campo, mas o registro 0210 foi descontinuado em 2023 (ver D10) |
| K280 | Correção de apontamento - estoque escriturado | COBERTO | Mov_Producao_Correcao com Tipo_Registro_Correcao = estoque: Data_Estoque_Corrigido, ID_Produto_Servico, Quantidades, Propriedade (IND_EST), ID_Participante_Proprietario | nenhum |
| K290 | Produção conjunta - ordem de produção | COBERTO | Mov_Ordem_Producao (mesmos campos do K230) + Mov_Ordem_Producao_Subproduto.Eh_Coproduto + Apontamento com Tipo = producao_conjunta_k290 | nenhum |
| K291 | Produção conjunta - itens produzidos | COBERTO | Mov_Ordem_Producao_Apontamento.ID_Produto_Servico (coproduto) + Quantidade_Produzida_Periodo | nenhum |
| K292 | Produção conjunta - insumos consumidos | COBERTO | Mov_Ordem_Producao_Item (COD_ITEM, QTD) | nenhum |
| K300 | Produção conjunta - industrialização por terceiros | COBERTO | Apontamento com Data_Producao_Terceiro (DT_PROD) | nenhum |
| K301 | Produção conjunta por terceiros - itens produzidos | COBERTO | Apontamento (terceiros em produção conjunta): ID_Produto_Servico, Quantidade_Produzida_Periodo, Variacao_Estoque_Terceiro | nenhum |
| K302 | Produção conjunta por terceiros - insumos consumidos | COBERTO | Mov_Ordem_Producao_Item (Terceirizado = verdadeiro) | nenhum (K302 não tem campo de data) |
| K990 | Encerramento do bloco K | COBERTO-DERIVADO | contagem de linhas do arquivo gerado | nenhum |

###### 3. Lacunas reais

L1. IND_BENEFICIO (E111 e E220, obrigatório, valores 0/1/2/3/9, vigente a partir de 01/2027). Não há campo no ajuste, no código de ajuste nem no cadastro de benefício. Proposta: Cad_Icms_Codigo_Ajuste.Indicador_Beneficio (padrão por código e UF, com vigência a partir de 01/01/2027) e Mov_Apuracao_Ajuste.Indicador_Beneficio (obrigatório, padrão 0, sobrescreve o do código). O mesmo campo falta em Mov_Nota_Ajuste_Documento (C197, C597, D197, D737, fora do escopo deste exame) e no ajuste da sub-apuração (1921, que usa Mov_Apuracao_Ajuste com icms_subapuracao).

L2. K200 com IND_EST = 1 e 2. O saldo tem as colunas Propriedade e participante, mas nada as alimenta nos dois casos de industrialização por encomenda: material do encomendante em poder da Mlegate (documento 06, seção 8.2, deixa o saldo fora do Estoque) e material próprio remetido para industrializar (a remessa baixa o saldo próprio e não entra em local "terceiros"). Também há contradição entre os documentos 04 ("entra no saldo sem valorização") e 06 ("deliberadamente fora"). É preciso decidir entre (a) movimento de estoque de propriedade de terceiros, sem valor, com participante, ou (b) saldo calculado por nota (remessa menos consumo menos retorno). Em qualquer das duas, Mov_Estoque_Movimento_Item precisa carregar Propriedade e participante.

L3. K235 (DT_SAÍDA) e K255 (DT_CONS) sem origem de data no consumo de material de terceiros e no consumo em terceiros. Proposta: campo Data_Consumo em Mov_Ordem_Producao_Item, obrigatório quando o item não tem ID_Movimento_Estoque_Item_Saida.

L4. Período decendial do IPI (E500, K100, K200). Mov_Apuracao_Ipi só tem Competencia. Proposta: Data_Inicio_Periodo e Data_Fim_Periodo em Mov_Apuracao_Ipi (ou entidade de período de apuração da filial) e usar a mesma fonte no K100.

L5. Parâmetro da obrigatoriedade dos registros do Bloco K por tipo de leiaute (tabela do K010: K210, K215, K235, K255, K260, K265, K275, K292, K302 não exigidos no simplificado; K230 com quantidade zero também dispensado; leiaute 2 só saldos). Cad_Obrigacao_Leiaute_Registro tem só Ocorrencia. A regra ficaria escondida no código; deveria ser parâmetro com vigência (registro x tipo de leiaute x obrigatório).

L6. E116, E250 e E316: faltam IND_PROC, PROC e TXT_COMPL em Mov_Apuracao_Obrigacao_Recolher; Numero_Processo está com 15 posições (Guia: 60); Mes_Referencia deve ser obrigatório. Sem IND_PROC e PROC não é possível cumprir a validação "NUM_PROC preenchido exige IND_PROC e PROC".

L7. E113, E240, E313 e E531 com documento que não está no ERP. Faltam em Mov_Apuracao_Ajuste_Documento: modelo, série, subsérie, número, data de emissão e participante (obrigatórios quando não há ID_Documento_Fiscal nem item de origem). A chave não supre a data de emissão. Também não há vínculo com o cabeçalho de nota de entrada ou saída (só item ou Mov_Documento_Fiscal); ajuste sem COD_ITEM em nota não eletrônica não tem como apontar a nota (ver D4).

L8. Rótulos trocados e coluna ambígua em Mov_Apuracao_Ipi (ver E520): Ipi_Recolher = VL_SD_IPI; Saldo_Credor_Transportar = VL_SC_IPI; separar Estornos em Outros_Debitos (VL_OD_IPI) e Outros_Creditos (VL_OC_IPI), ou declarar que são derivados de Mov_Apuracao_Ajuste.

###### 4. Dúvidas

D1. Regras de cálculo do E110 que dependem de parâmetro e não aparecem no dicionário: CFOP 5605 e 1605 (transferência de saldo devedor, excluído ou incluído em débitos e créditos); o envio de COD_SIT 01, 07 e 10 ao DEB_ESP e ao primeiro período; para o DIFAL, o envio ao primeiro período de apuração. Cad_CFOP não tem indicador para 5605/1605. É regra de geração ou deve ser parâmetro com vigência?

D2. IND_MOV_ST (E210) fica derivado e não gravado, enquanto o DIFAL grava Indicador_Movimento. Confirmar que o critério de derivação fica documentado (qualquer valor de ST diferente de zero, ou qualquer documento com ST na UF?). O mesmo vale para IND_MOV do E001 e do K001.

D3. E100 e E200/E300 aceitam mais de um período por mês quando a UF assim determina. O dicionário só tem competência mensal. Há UF de interesse com período menor?

D4. Mov_Apuracao_Ajuste_Documento aponta o documento só por Mov_Documento_Fiscal (opcional) ou item. Toda nota (inclusive modelo 01) tem Mov_Documento_Fiscal? Se não, o ajuste de documento inteiro (sem COD_ITEM) de nota não eletrônica fica sem vínculo.

D5. Mov_Apuracao_Icms_Difal.ID_Estado_Destino: o E300 aceita a UF de origem (entradas e devoluções, até 2018 obrigatória). O nome do campo restringe o conceito.

D6. E115: o COD_INF_ADIC é da tabela 5.2 de cada SEFAZ, modelada como domínio de Cad_Classe_Sistema, que não tem coluna de UF. Funciona se o código já carrega a UF no prefixo; confirmar.

D7. E530: IND_DOC e DESCR_AJ são obrigatórios; Mov_Apuracao_Ajuste_Detalhe e Descricao_Complementar são opcionais. Exigir quando Tipo_Apuracao = ipi. Cad_Icms_Codigo_Ajuste.Tabela_Origem só tem apuracao_5_1_1 e documento_5_3; falta a tabela 4.5.4 do IPI (códigos de 3 posições).

D8. K210/K215: no Guia a ordem de serviço é opcional (e o K215 é obrigatório no controle sem OS, com saída e entrada no mesmo período). No dicionário Codigo_Documento_Os e Data_Inicio_Os são obrigatórios. Se o ERP sempre gera um código interno de OS, o arquivo sempre informa OS e o K215 pode vir em período posterior; confirmar que é a intenção. O Guia também não diz se o K210 de OS aberta se repete nos meses seguintes (como o K230), e não há apontamento por período para a desmontagem.

D9. K230/K290: o Guia permite informar a produção por período, sem OP (DT_INI_OP, DT_FIN_OP e COD_DOC_OP em branco). O dicionário exige ID_OP no apontamento. A escolha "por OP ou por período" é do contribuinte; não há parâmetro dela.

D10. K275.COD_INS_SUBST não tem campo. O Guia 3.2.4 só manda não preencher o campo nos K235 e K255 (a partir de 2022), mas o 0210 foi descontinuado em 2023. Confirmar que o campo pode ser considerado obsoleto.

D11. Cad_Icms_Obrigacao_Recolher tem identidade (UF, obrigação) e um só Codigo_Receita por vigência. Há UF com mais de um COD_REC para o mesmo COD_OR (por atividade ou por tipo de débito)? Se houver, a identidade precisa incluir o código de receita.

D12. Mov_Saldo_Estoque é único por (local, posição, produto, lote, competência); Propriedade e participante não entram na chave. Dois proprietários no mesmo local para o mesmo item, ou estoque próprio e de terceiro no mesmo local, colidem. Também o K200 usa 3 casas decimais e os demais registros do K usam 6; conferir a precisão das colunas de quantidade.


## Anexo F — Bloco 1

> **Atualização de 16/11/2026 (revisão 44):** os registros 1300, 1310, 1320, 1350, 1360, 1370, 1390 e 1391 e o C171 foram desenhados no documento 218 e entraram no dicionário na revisão 44 (9 entidades; habilitação `efd_combustivel_lmc_1300` e `efd_usina_1390`). Os vereditos abaixo são os da conferência de 05/10/2026 e ficam como histórico; a cobertura campo a campo está no Anexo A do documento 218.


Método: li as descrições do guia_bloco_1.txt e comparei com o guia completo (/tmp/efd324.txt) e com dict_dump.txt.
Aviso sobre o guia_bloco_1.txt: a extração compacta perdeu campos que existem no guia completo. Conferi contra o guia completo: 1200.07 SLD_CRED_FIM, 1210.05 CHV_DOCe, 1391.11 SAÍDAS, 1923.10 CHV_DOCe e 1926.10 MES_REF. Os campos deste aviso já entram nos vereditos abaixo.

Legenda: COBERTO / COBERTO-DERIVADO (origem existe, o registro é montado na geração) / PARCIAL (faltam campos) / AUSENTE (não há onde guardar).
Regra aplicada: "O ERP só registra", sem tabela espelho por registro. Registro setorial AUSENTE conta como lacuna a registrar, por causa da aprovação de 05/10/2026 (parâmetro de habilitação por empresa).

###### Tabela por registro

| Registro | Nome | Veredito | Onde está | Campos que faltam |
| ---|---|---|---|--- |
| 1001 | Abertura do Bloco 1 | COBERTO-DERIVADO | IND_MOV é calculado: há dados em algum registro do bloco | nenhum |
| 1010 | Obrigatoriedade de registros | COBERTO-DERIVADO | Cad_Empresa_Modulo_Opcional (empresa e filial, com vigência, ID_Modulo_Opcional do domínio aberto modulo_fiscal_opcional, Habilitado, Ato_Habilitacao). Cada IND_* sai da habilitação mais a existência de dados no período. IND_EXP vem de haver averbação no mês | nenhum campo. Ver Dúvida 1: o domínio precisa de um valor por indicador (CCRF, COMB, USINA, VA, EE, CART, FORM, AER, GIAF1/3/4, REST_RESSARC) |
| 1100 | Informações sobre exportação | PARCIAL | Mov_Nota_Fiscal_Saida_Item_Exportacao.Numero_Registro_Exportacao (NRO_RE; também Numero_Drawback e Chave_Nota_Exportacao). Mov_Dfe_Evento_Item: Numero_Due (NRO_DE, 14 posições), Data_Hora_Averbacao (DT_AVB) e Data_Hora_Embarque, mas só quando o evento de averbação 790700 foi recebido. PAIS sai de Cad_Participante_Endereco.ID_Pais do destinatário. NAT_EXP sai de haver ou não Chave_Nota_Exportacao (indireta) | IND_DOC (DE/DSE/DU-E); DT_DE; DT_RE; CHC_EMB (nº do conhecimento de embarque); DT_CHC; TP_CHC (tipo do conhecimento, tabela de 20 códigos). NRO_DE e DT_AVB dependem do evento 790700; sem ele não há onde guardar (a coluna "Onde está" mostra só o que existe) |
| 1105 | Documentos fiscais de exportação | COBERTO-DERIVADO | Mov_Nota_Fiscal_Saida e Mov_Nota_Fiscal_Saida_Item, ligados pelo Item_Exportacao.ID_Item. COD_MOD, SERIE, NUM_DOC, CHV_NFE (Chave_Acesso), DT_DOC e COD_ITEM vêm da nota; o vínculo com o 1100 é o Numero_Registro_Exportacao | nenhum |
| 1110 | Exportação indireta, mercadorias de terceiros | PARCIAL | Item_Exportacao.Chave_Nota_Exportacao (CHV_NFE, texto de 44 posições) e Quantidade_Exportada (QTD, opcional). COD_PART, COD_MOD, SER, NUM_DOC e DT_DOC derivam da Mov_Nota_Fiscal_Entrada achada pela chave. UNID vem do item | NR_MEMO (memorando de exportação). Não há referência ao item da entrada para COD_MOD 01, 1B e 04 (sem chave): só existe o campo de chave de 44 posições, então SER/NUM_DOC/DT_DOC/COD_PART dessas notas não têm origem |
| 1200 | Controle de créditos fiscais ICMS | PARCIAL | Mov_Credito_Fiscal (ID_Imposto = ICMS, Valor_Credito, Competencia_Apuracao, Status) e Mov_Credito_Fiscal_Aplicacao (Competencia, Valor_Aplicado). Dão CRED_APR, CRED_UTIL, SLD_CRED e SLD_CRED_FIM por soma | COD_AJ_APUR: nenhum campo liga o crédito a Cad_Icms_Codigo_Ajuste (tabela 5.1.1, código com 4º caractere 9; a Natureza controle_extra_apuracao existe só no cadastro). CRED_RECEB para ICMS: só existe transferência por sucessão (Participante_Cedente/Ato_Societario), não transferência entre estabelecimentos ou de terceiros |
| 1210 | Utilização de créditos fiscais ICMS | PARCIAL | Mov_Credito_Fiscal_Aplicacao (Valor_Aplicado = VL_CRED_UTIL, Competencia) | TIPO_UTIL (tabela 5.5 ou da UF; Forma_Utilizacao é uma lista de PIS/Cofins/CBS, sem os códigos 5.5); NR_DOC; CHV_DOCe (chave NF-e/CT-e/CT-e OS usada na baixa) |
| 1250 | Saldos consolidados restituição, ressarcimento e complementação do ICMS | PARCIAL | Mov_Icms_St_Ressarcimento_Consolidado (Valor_Credito, Valor_Debito, Valor_Total por motivo e mês). O 1250 é a soma dos 1255 | VL_CREDITO_ICMS_OP, VL_ICMS_ST_REST, VL_FCP_ST_REST, VL_ICMS_ST_COMPL e VL_FCP_ST_COMPL não estão abertos: a consolidação só tem Crédito, Débito e Total |
| 1255 | Idem, por motivo | PARCIAL | Mesma entidade, chave por filial, competência e ID_Motivo_Ressarcimento | O guia manda somar os campos VL_UNIT_*_CONV_REST/COMPL × QUANT_CONV dos C181, C185, C330, C380, C430, C480, C815 e C880. No dicionário só há Mov_Icms_St_Ressarcimento (base do C176): faltam QUANT_CONV, unitários de complemento (ICMS-ST e FCP-ST), e o motivo da tabela 5.7 (o domínio motivo_ressarcimento_icms_st é o COD_MOT_RES do C176). Ver Dúvida 3 |
| 1300 | Movimentação diária de combustíveis | PARCIAL | Mov_Estoque_Movimento e Movimento_Item (data/hora, produto, local) dão ESTQ_ABERT, VOL_ENTR e VOL_SAIDAS por dia e produto. Cad_Produto_Anp. Mov_Saldo_Estoque é só mensal | FECH_FISICO (medição física diária), VAL_AJ_PERDA e VAL_AJ_GANHO em litros por dia; saldo diário (o dicionário só guarda saldo mensal) |
| 1310 | Movimentação diária por tanque | AUSENTE | Só existe o texto Combustivel_Numero_Tanque no item da nota (NF-e/NFC-e) | Cadastro de tanque (NUM_TANQUE, CAP_TANQUE, novo em 2026), produto do tanque, medição diária por tanque (ESTQ_ABERT, VOL_ENTR, VOL_DISP, VOL_SAIDAS, ESTQ_ESCR, perda, ganho, FECH_FISICO). Um Cad_Local_Estoque poderia servir de tanque, mas sem capacidade nem aferição |
| 1320 | Volume de vendas por bico | AUSENTE | Só os campos de encerrante inicial e final no item da nota (Combustivel_Encerrante_Inicial/Final, Numero_Bico) | Leitura diária do contador por bico (VAL_ABERT, VAL_FECHA), VOL_AFERI, intervenção (NR_INTERV, MOT_INTERV, NOM_INTERV, CNPJ_INTERV, CPF_INTERV) |
| 1350 | Bombas | AUSENTE | só Combustivel_Numero_Bomba (texto) no item da nota | Cadastro de bomba: SERIE, FABRICANTE, MODELO, TIPO_MEDICAO |
| 1360 | Lacres da bomba | AUSENTE | (Mov_Nota_Fiscal_Saida_Volume_Lacre é lacre de volume de transporte, outra coisa) | NUM_LACRE, DT_APLICACAO, ligados à bomba |
| 1370 | Bicos da bomba | AUSENTE | só Numero_Bico, Numero_Tanque e produto no item da nota | Cadastro bico (NUM_BICO, produto, tanque) ligado à bomba |
| 1390 | Controle de produção de usina | AUSENTE | nada | Cadastro dos produtos da usina por COD_PROD (tabela 5.8, 2 dígitos) |
| 1391 | Produção diária da usina | AUSENTE | nada (Mov_Ordem_Producao não tem estes campos: esmagamento, mel residual, anidro/hidratado, resíduos DDG/WDG/bagaço) | QTD_MOID, ESTQ_INI, QTD_PRODUZ, ENT_ANID_HID, OUTR_ENTR, PERDA, CONS, SAI_ANI_HID, SAÍDAS, ESTQ_FIN, ESTQ_INI_MEL, PROD_DIA_MEL, UTIL_MEL, PROD_ALC_MEL, OBS, COD_ITEM (insumo), TP_RESIDUO, QTD_RESIDUO, QTD_RESIDUO_DDG, QTD_RESIDUO_WDG, QTD_RESIDUO_CANA |
| 1400 | Valores agregados | PARCIAL | Município do participante (Cad_Participante_Endereco, Cad_Municipio) e valores das notas permitem somar por município | Tabela 5.9.1 (itens por UF, COD_ITEM_IPM) e o mapa de CFOP/produto para o item IPM; regra de origem/destino do município (MUN) |
| 1500 | Nota/conta de energia elétrica, saída interestadual | COBERTO-DERIVADO | Mov_Nota_Fiscal_Saida (modelo 06/66; participante, série, número, datas, valores, situação, ID_Observacao para COD_INF) e Mov_Nota_Fiscal_Utilidade com Origem_Tipo = nota_fiscal_saida (COD_CONS via Cad_Faixa_Consumo_Sped, VL_FORN, VL_SERV_NT, VL_TERC, VL_DA, Tipo_Ligacao, Grupo_Tensao) | nenhum campo. Ver Dúvidas 2 e 5 (as marcas "a conferir" em Tipo_Ligacao e Grupo_Tensao; o ERP não emite NF3e de saída, só escritura) |
| 1510 | Itens da nota/conta de energia | PARCIAL | Mov_Nota_Fiscal_Saida_Item: COD_ITEM, QTD, UNID, VL_ITEM, VL_DESC, CST, CFOP, base/alíquota/valor de ICMS e ST, ID_Classificacao_Item_Utilidade (COD_CLASS, tabela 4.4.1), ID_Conta_Contabil (COD_CTA) | IND_REC (0 receita própria, 1 de terceiros; o ID_Tipo_Receita_Comunicacao é do D600 e tem outro domínio); COD_PART do terceiro receptor da receita |
| 1600 | Operações com cartão (válido até 31/12/2021) | COBERTO-DERIVADO | Mov_Nota_Fiscal_Saida_Pagamento (ID_Forma_Pagamento tPag crédito/débito, Valor_Pagamento, ID_Participante_Credenciadora) | nenhum; só histórico anterior a 2022 |
| 1601 | Instrumentos de pagamento eletrônico (desde 2022) | COBERTO-DERIVADO | COD_PART_IP = ID_Participante_Credenciadora; COD_PART_IT = Mov_Nota_Fiscal_Saida.ID_Participante_Intermediador; TOT_VS e TOT_ISS = Valor_Pagamento agrupado por tipo de nota (ICMS x ISS) | nenhum campo. Ver Dúvida 4 sobre TOT_OUTROS e pagamento sem nota |
| 1700 | Documentos fiscais utilizados | AUSENTE | só Cad_Serie_Documento_Fiscal (série, numeração) e Mov_Serie_Documento_Controle (último número) | COD_DISP (00 a 05), NUM_AUT (autorização de impressão, 60 posições), faixa utilizada NUM_DOC_INI e NUM_DOC_FIN, SUB do dispositivo; COD_MOD e SER saem da série |
| 1710 | Documentos cancelados/inutilizados | PARCIAL | Mov_Dfe_Inutilizacao (série, Numero_Inicial/Final) para eletrônicos; Mov_Nota_Fiscal_Saida.Status = cancelada | Para papel: vínculo com a autorização do 1700 e faixa cancelada/inutilizada dentro dela (só depende do 1700) |
| 1800 | DCTA, crédito do ICMS sobre transporte aéreo | AUSENTE | nada | VL_CARGA, VL_PASS, VL_FAT, IND_RAT (8 posições, 6 decimais), VL_ICMS_ANT, VL_BC_ICMS, VL_ICMS_APUR, VL_BC_ICMS_APUR. VL_FAT, IND_RAT e os apurados são cálculo; as bases (créditos e BC) não têm onde ficar |
| 1900 | Indicador de sub-apuração | COBERTO | Mov_Apuracao_Icms_Subapuracao.Indicador_Apuracao_Separada (3 a 8) e Descricao_Apuracao | nenhum |
| 1910 | Período da sub-apuração | COBERTO | Mov_Apuracao_Icms_Subapuracao.Data_Inicio_Periodo/Data_Fim_Periodo | nenhum. Ver Dúvida 6 (cobertura contínua dos períodos) |
| 1920 | Sub-apuração do ICMS | COBERTO | Mov_Apuracao_Icms_Subapuracao: Transferencia_Debitos, Ajustes_Debito, Estornos_Credito, Transferencia_Creditos, Ajustes_Credito, Estornos_Debito, Saldo_Credor_Anterior, Saldo_Devedor_Apurado, Deducoes, Icms_Recolher, Saldo_Credor_Transportar, Debitos_Especiais (os 12 campos) | nenhum |
| 1921 | Ajuste/benefício/incentivo da sub-apuração | PARCIAL | Mov_Apuracao_Ajuste (Tipo_Apuracao = icms_subapuracao): ID_Codigo_Ajuste (COD_AJ_APUR), Descricao_Complementar, Valor_Ajuste | IND_BENEFICIO (0, 1, 2, 3 ou 9; obrigatório O desde 01/2027, repercussão econômica dos benefícios onerosos, arts. 384 a 405 da LC 214/2025). Não existe em nenhum lugar do dicionário (busca por IND_BENEFICIO e repercussão: nenhum resultado) |
| 1922 | Informações adicionais dos ajustes | COBERTO | Mov_Apuracao_Ajuste_Detalhe (NUM_DA, NUM_PROC, IND_PROC, PROC, TXT_COMPL) | nenhum |
| 1923 | Identificação dos documentos fiscais do ajuste | COBERTO-DERIVADO | Mov_Apuracao_Ajuste_Documento (ID_Documento_Fiscal, Chave_Documento, ID_Item_Origem, Valor = VL_AJ_ITEM). COD_PART, COD_MOD, SER, SUB, NUM_DOC, DT_DOC, COD_ITEM e CHV_DOCe saem do documento/item | nenhum campo. Ver Dúvida 7 (documento fora do ERP sem chave) |
| 1925 | Valores declaratórios da sub-apuração | COBERTO | Mov_Apuracao_Informacao_Adicional (Tipo_Apuracao = icms_subapuracao): COD_INF_ADIC, VL_INF_ADIC, DESCR_COMPL_AJ | nenhum |
| 1926 | Obrigações a recolher da sub-apuração | PARCIAL | Mov_Apuracao_Obrigacao_Recolher (Tipo_Apuracao = icms_subapuracao): COD_OR, VL_OR, DT_VCTO, MES_REF (Mes_Referencia), NUM_PROC; COD_REC sai de Cad_Icms_Obrigacao_Recolher.Codigo_Receita | IND_PROC, PROC, TXT_COMPL (só existem no Mov_Apuracao_Ajuste_Detalhe, que é do ajuste). NUM_PROC: o dicionário tem até 15 posições, o guia pede 60 |
| 1960 | GIAF 1 (indústria, crédito presumido, PE) | AUSENTE | nada | IND_AP (tabela de sub-apuração por benefício) e G1_01 a G1_11 |
| 1970 | GIAF 3 (importação) | AUSENTE | nada | IND_AP, G3_01 a G3_08, G3_09 e G3_T (dedução de incentivo) |
| 1975 | GIAF 3, saídas internas por faixa de alíquota | AUSENTE | nada | ALIQ_IMP_BASE, G3_10, G3_11, G3_12 (um registro por alíquota) |
| 1980 | GIAF 4 (central de distribuição) | AUSENTE | nada | IND_AP, G4_01 a G4_12 |
| 1990 | Encerramento do Bloco 1 | COBERTO-DERIVADO | QTD_LIN_1 é contagem na geração | nenhum |

###### Lacunas reais (para registrar)

1. 1921.IND_BENEFICIO (obrigatório O a partir do período 01/2027): não existe em lugar nenhum. O mesmo campo é obrigatório em E111, E220, C197, C597, D197 e D737 no guia (subseção 16), então o buraco está também em Mov_Apuracao_Ajuste (E111, E220, 1921) e em Mov_Nota_Ajuste_Documento (C197, C597, D197, D737). Proposta: campo Indicador_Beneficio (0, 1, 2, 3, 9) nas duas entidades, com sugestão por código de ajuste (parâmetro com vigência em Cad_Icms_Codigo_Ajuste).
2. Exportação (1100): faltam IND_DOC, DT_DE, DT_RE, CHC_EMB, DT_CHC e TP_CHC. NRO_DE e DT_AVB só vêm se o evento 790700 for recebido. 1110: falta NR_MEMO e o vínculo com a entrada para notas sem chave (modelos 01, 1B e 04).
3. Controle de créditos de ICMS (1200/1210): falta o vínculo do crédito com o código de ajuste 5.1.1 (COD_AJ_APUR), CRED_RECEB para transferência entre estabelecimentos ou de terceiros, o tipo de utilização da tabela 5.5 (TIPO_UTIL), NR_DOC e CHV_DOCe.
4. Restituição/ressarcimento/complemento de ST (1250/1255): a consolidação não abre os cinco valores (ICMS próprio, ST e FCP-ST de restituição; ST e FCP-ST de complemento) e não existe a origem C181/C185/C330/C380/C430/C480/C815/C880 (QUANT_CONV e unitários de restituição e complemento) nem a tabela 5.7 de motivos.
5. Combustíveis (1310, 1320, 1350, 1360, 1370, e a parte de medição física e perdas do 1300): sem cadastro de tanque, bomba, lacre, bico, medição diária por tanque, leitura diária por bico, aferição e intervenção. Usina (1390 e 1391): sem nada. Faixa 1700/1710 (papel): sem autorização (COD_DISP, NUM_AUT, faixa). DCTA (1800): sem nada. GIAF 1960, 1970, 1975 e 1980: sem nada. Todos entram pelo parâmetro de habilitação por empresa.
6. Valores agregados (1400): falta a tabela 5.9.1 da UF e o mapa de item IPM.
7. Energia (1510): faltam IND_REC (receita própria ou de terceiro) e COD_PART do terceiro receptor.
8. 1926: faltam IND_PROC, PROC e TXT_COMPL, e NUM_PROC com 60 posições. A mesma entidade serve o E116, que também exige IND_PROC, PROC e TXT_COMPL (fora do Bloco 1, mas a lacuna é a mesma).

###### Dúvidas

1. Domínio modulo_fiscal_opcional: não vi a lista de valores. A cobertura do 1010 supõe um valor para cada IND_* (CCRF, COMB, USINA, VA, EE, CART, FORM, AER, GIAF1, GIAF3, GIAF4, REST_RESSARC). Confirmar a lista.
2. Tipo_Ligacao (monofásica, bifásica, trifásica) e Grupo_Tensao estão marcados "EFD ICMS/IPI (a conferir)" em Mov_Nota_Fiscal_Utilidade. Confirmar os códigos do guia (TP_LIGACAO 1 a 3; COD_GRUPO_TENSAO de 2 posições).
3. A origem dos registros C181 e C185 (e C330, C380, C430, C480, C815, C880), que o guia exige para validar o 1255, não apareceu na minha busca pelo dicionário. Mov_Icms_St_Ressarcimento parece ser o C176. Confirmar se C181/C185 estão cobertos em outro bloco da conferência.
4. 1601: TOT_OUTROS (compras de cartão presente, saques, fatura de telefone) não tem origem identificada, e o pagamento só existe em Mov_Nota_Fiscal_Saida_Pagamento (grupo de pagamento da NF-e). Recebimentos de PIX, cartão ou boleto sem nota (baixa de título) não indicam a instituição pagadora. Confirmar se Mov_Titulo_Baixa serve de origem.
5. 1500: Possui_Motor_Emissao não inclui o modelo 06 nem a NF3e de saída. O ERP só escritura a nota de energia emitida pela distribuidora; a cobertura vale se Mov_Nota_Fiscal_Saida aceitar o modelo 06 sem motor de emissão. Confirmar.
6. 1910: o guia exige períodos sem lacuna nem sobreposição cobrindo toda a escrituração, e um 1900 por IND_APUR_ICMS por arquivo. Mov_Apuracao_Icms_Subapuracao tem uma linha por filial, competência e indicador, com um par de datas. Não vi chave única nem regra de cobertura contínua; ela é validação, não campo.
7. 1923: se o documento do ajuste não está no ERP e não tem chave (nota em papel de terceiro), só existe Chave_Documento (até 50) e nenhum campo de série, número, data, participante ou modelo. Provavelmente todo documento entra como Mov_Nota_Fiscal_Entrada, mas confirmar.
8. 1900 também serve para a diferença entre preço ao consumidor e base de cálculo da ST (ressarcimento, restituição ou complemento), por critério da UF. Confirmar se o Indicador_Apuracao_Separada atende esse uso.

# Origem: documento 168

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho das lacunas de uso comum e de 2027 da EFD-ICMS/IPI — Documento 168

*Resposta ao seu "sim, pode desenhar no próximo consolidar" (Q167-1) e ao "sim, controlar no controle de estoque de terceiros" (Q167-3). Este documento desenha as lacunas G1 a G14 do documento 167, entidade por entidade e campo por campo. **Nada entra no dicionário agora**: tudo entra no seu próximo "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O desenho acrescenta **11 entidades novas** e altera **26 existentes** (campos novos, valores novos de enumeração ou descrição corrigida). Nenhum campo é removido e nenhuma entidade muda de módulo. Todas as entidades novas ficam na Contabilidade & Fiscal.

| Lacuna | O que resolve | Entidades novas | Entidades alteradas |
|---|---|---|---|
| G1 | `IND_BENEFICIO` (C197, C597, D197, D737, E111, E220, 1921) | 0 | 3 |
| G2 | Nota de crédito por redução (`COD_SIT` 09 e 10, exceção 12 do C100) | 0 | 3 |
| G3 | Municípios 9999999 e 9999998 | 0 | 2 |
| G4 | Obrigatoriedade separada de entrada e saída | 0 | 1 |
| G5 | ST, FCP e DIFAL por item | 1 | 1 |
| G6 | Ressarcimento e complemento de ST (C176, C180 a C186, 1250, 1255) | 4 | 2 |
| G7 | Processo e histórico nas obrigações a recolher (E116, E250, E316, 1926) | 0 | 1 |
| G8 | Documentos referenciados e ajustes de documento fora do ERP | 0 | 3 |
| G9 | CIAP (G130 de entrada legada e de saída) | 1 | 1 |
| G10 | Bloco K, estoque de terceiros, IPI decendial | 1 | 5 |
| G11 | Rótulos de `Mov_Apuracao_Ipi` | 0 | (mesma de G10) |
| G12 | D130 do CT-e simplificado | 1 | 1 |
| G13 | ISS do DF (B020, B350, B510) | 2 | 2 |
| G14 | C500 campos 39 e 40 (NF3e e NFGás) | 1 | 1 |

Um ponto de atenção: a **G10 muda o que o documento 06 (seção 8.2) diz** sobre o material do encomendante, que hoje fica "deliberadamente fora" do saldo. Com a sua resposta, ele passa a ser controlado no estoque de terceiros, sem valor. A consolidação corrige o texto do documento 06 e o do documento 04, que hoje se contradizem.

## 2. Regras que segui

1. **Parâmetro com vigência, sem valor escondido.** Obrigações que mudam por data (por exemplo, `IND_BENEFICIO` obrigatório a partir de 01/01/2027) ficam em `Cad_Obrigacao_Leiaute_Campo` com vigência, não no código.
2. **Avisos, não bloqueios.** Faltou um campo da EFD, o ERP avisa na geração e não impede o lançamento.
3. **O ERP só registra.** O que a EFD calcula (C190, E110, K200, valores unitários convertidos e valores de entrega do D130) sai por derivação dos dados de origem, sem coluna redundante.
4. **Extensão 1:1 e filho 1:N**, no padrão da D-N67: o campo que só uma minoria de notas usa vai para entidade própria.
5. **Nomes** em português com sublinhado; o prefixo `Valor_` só nos campos número, referência, texto e enumeração (regra H2 da auditoria).
6. **Campos opcionais de ligação**: quando o documento existe no ERP, a referência vale; quando não existe (documento de terceiro ou anterior ao ERP), os campos de identificação ficam preenchidos à mão.
7. **Uma entidade tem um motivo** (Q165 e anteriores): onde a lacuna cabe em campo novo de entidade existente, não crio entidade.

## 3. Desenho por lacuna

### 3.1 G1 — Indicador de benefício (`IND_BENEFICIO`)

O guia 3.2.3 (subseção 16, leiaute 2027) pede o campo nos ajustes de documento (C197, C597, D197, D737) e nos ajustes de apuração (E111, E220 e 1921). Valores: 0 (não compõe o cálculo da repercussão econômica), 1, 2 e 3 (alíneas a, b e c do inciso V do art. 385 da LC 214/2025) e 9 (outra repercussão). É obrigatório quando o **terceiro dígito do código de ajuste não é 9**. O E311 (DIFAL e FCP) não tem o campo.

**Domínio novo** em `Cad_Classe_Sistema.Dominio`: `indicador_beneficio_icms`, com cinco valores: `nao_compoe` (0), `alinea_a` (1), `alinea_b` (2), `alinea_c` (3) e `repercussao_outra` (9). A carga usa a descrição do guia.

**`Cad_Icms_Codigo_Ajuste` (altera; entidade com vigência)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Indicador_Beneficio_Padrao` | referência (`Cad_Classe_Sistema`, domínio = `indicador_beneficio_icms`), opcional | Sugestão do indicador para este código de ajuste. O usuário confirma no lançamento. A sugestão muda por versão (vigência), porque a UF pode reclassificar o código. Vazio nos códigos cujo terceiro dígito é 9 (não exigem o indicador). |

**`Mov_Apuracao_Ajuste` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Indicador_Beneficio` | referência (`Cad_Classe_Sistema`, domínio = `indicador_beneficio_icms`), opcional | IND_BENEFICIO do E111, E220 e 1921 (campo 05). Obrigatório no arquivo a partir de 01/2027 quando o terceiro dígito do código não é 9. Sem valor escondido: o ERP **sugere** o padrão do código e o usuário confirma; sem confirmação, a geração avisa e deixa o campo em branco. |

**`Mov_Nota_Ajuste_Documento` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Indicador_Beneficio` | referência (`Cad_Classe_Sistema`, domínio = `indicador_beneficio_icms`), opcional | IND_BENEFICIO do C197, C597, D197 e D737 (campo 09). Mesma regra do campo acima. |

**Parâmetro de obrigatoriedade.** Duas linhas novas de carga em `Cad_Obrigacao_Leiaute_Campo`, com `Vigencia_Inicio` = 01/01/2027: C197 campo 09 e E111 campo 05 (e as quatro equivalentes). Valor de `Valores_Validos` = `0; 1; 2; 3; 9`.

### 3.2 G2 — Nota de crédito por redução (`COD_SIT` 09 e 10)

O que o guia diz: `COD_SIT` 09 é o "documento fiscal emitido com redução de valores ou quantidades" e 10 é a "escrituração extemporânea" do mesmo; a exceção 12 do C100 vale a partir de 01/01/2027 e dispensa a maior parte dos campos (basta REG, `IND_OPER`, `IND_EMIT`, `COD_PART`, `COD_MOD`, `COD_SIT`, `NUM_DOC`, `CHV_NFE` e `DT_DOC`). **A nota de terceiro entra como saída** (`IND_OPER` = 1, `IND_EMIT` = 1); a nota própria entra como entrada. Em 2026 o item pode ter quantidade zero (Ajuste SINIEF 49/2025).

O dicionário já tem `ID_Tipo_Nota_Credito` (tipo da nota de crédito, 6 tipos, um deles a redução de valores) nas duas notas. Faltam a finalidade na nota de entrada e a regra de escrituração. **Este desenho é a minha recomendação para a Q167-4 (finalidade própria); se você preferir só a situação do documento, o G2 encolhe para a primeira linha da tabela 4.1.2.**

| Entidade | Mudança |
|---|---|
| `Cad_Classe_Sistema` (domínio `situacao_documento_fiscal`) | Carga: valores 09 e 10 da tabela 4.1.2, com as descrições do guia. A situação é decidida pelo Motor de Regras: 09 quando a finalidade é crédito e o tipo é redução de valores ou quantidades; 10 quando a escrituração é extemporânea. |
| `Mov_Nota_Fiscal_Entrada.Finalidade` | Valores novos `credito` e `debito` (a nota de saída já os tem). |
| `Mov_Nota_Fiscal_Entrada.Escriturada_Como_Saida` | Novo, booleano, opcional: verdadeiro na nota de crédito de redução **emitida por terceiro** (a EFD a registra com `IND_OPER` 1). Só preenchido na finalidade `credito`. |
| `Mov_Nota_Fiscal_Saida.Escriturada_Como_Entrada` | Novo, booleano, opcional: verdadeiro na nota de crédito de redução **de emissão própria** (a EFD a registra na entrada). |
| `Mov_Nota_Fiscal_Entrada_Item.Quantidade` | Descrição corrigida: a quantidade zero é aceita na nota de crédito de redução (2026); o aviso de "quantidade maior que zero" não dispara nessa finalidade. |

### 3.3 G3 — Municípios sentinela e regra do D100 campo 25

O dicionário diz que o CT-e usa 9999999 (exterior) em `Mov_Cte.ID_Municipio_Envio`, mas `Cad_Municipio` exige os dois primeiros dígitos iguais à UF. A regra da casa (linha de `Cad_Participante_Endereco`) é não cadastrar município estrangeiro, só a sentinela da NF-e. O guia pede também 9999998 (origem do CT-e simplificado, `COD_MUN_ORIG` do D100, campo 24).

**`Cad_Estado`** (carga): uma linha `EX`, com `Codigo_IBGE` 99, nome "Exterior". Sem campo novo.

**`Cad_Municipio` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Tipo_Municipio` | enumeração {municipio, exterior, origem_nao_informada}, opcional | `exterior`: a sentinela 9999999. `origem_nao_informada`: a sentinela 9999998, usada só no `COD_MUN_ORIG` do CT-e simplificado. Vazio nos municípios reais. A regra de integridade do código ignora as sentinelas. |

**`Mov_Cte.ID_Municipio_Envio` (altera só a descrição):** o 9999999 passa a existir como linha de `Cad_Municipio` (e não mais como valor solto).

Carga: duas linhas (9999999 "EXTERIOR" e 9999998 "ORIGEM NÃO INFORMADA — CT-E SIMPLIFICADO"), ambas apontando para o estado `EX`.

**Regra do campo 25 do D100** (`COD_MUN_DEST`): o guia diz para não usar o 9999998 no destino (preencher com o município real ou 9999999 se for exterior) e, a partir de 2027, a validação passa a rejeitá-lo. O campo é obrigatório na entrada dos modelos 57, 63 e 67. Entra como duas linhas de `Cad_Obrigacao_Leiaute_Campo` (D100 campo 24 aceita 9999998 no CT-e simplificado; campo 25 aceita 9999999 e, com vigência a partir de 01/01/2027, deixa de aceitar 9999998), não como código.

### 3.4 G4 — Obrigatoriedade de entrada e de saída

`Cad_Obrigacao_Leiaute_Campo.Eh_Obrigatorio` é um booleano único. A EFD-ICMS/IPI tem colunas separadas de entrada e saída, com "O", "OC", "N" e "não apresentar".

**`Cad_Obrigacao_Leiaute_Campo` (altera; entidade com vigência)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Exigencia_Entrada` | enumeração {obrigatorio, opcional, condicional, nao_apresentar}, opcional | Coluna "Entr." do guia. Vazio quando a obrigação não separa entrada e saída: vale `Eh_Obrigatorio`. |
| `Exigencia_Saida` | enumeração {obrigatorio, opcional, condicional, nao_apresentar}, opcional | Coluna "Saída" do guia. Mesma regra. |

`condicional` é o "OC" do guia (obrigatório se uma condição escrita na validação se cumpre). `Eh_Obrigatorio` continua e passa a ser a resposta para as obrigações que não separam entrada e saída (ECF, ECD, EFD-Contribuições).

### 3.5 G5 — ICMS-ST, FCP e DIFAL por item

O item de apuração (`Mov_Apuracao_Tributo_Item`) guarda um tributo por linha, com base e alíquota próprias. Faltam: (a) a **alíquota do ICMS-ST** (`pICMSST`, usada no C170 e no C176); (b) o **FCP** do item em três versões (próprio, do ST e retido anteriormente), que a NF-e destaca em grupos separados; (c) a **partilha do DIFAL** por item (ICMS de destino, ICMS de remetente e FCP de destino). Sem isso, C101, C170 (campos de ST), C191, D101, D731 e D761 não se montam.

**`Mov_Apuracao_Tributo_Item` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Aliquota_St` | número, opcional | `pICMSST`: alíquota do ICMS retido por substituição, em percentual. Só quando `Responsabilidade_Tributaria` não é operação própria. |

**`Mov_Apuracao_Tributo_Item_Parcela_Icms` (nova; filho 1:N do item de apuração)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Apuracao_Tributo_Item_Parcela_Icms` | identificador | --- |
| `ID_Apuracao` | referência (`Mov_Apuracao_Tributo_Item`) | A linha de ICMS do item a que a parcela pertence. |
| `Tipo_Parcela` | enumeração {fcp, fcp_st, fcp_retido_anteriormente, difal_destino, difal_remetente, fcp_destino} | `fcp`: FCP da operação própria (`vFCP`). `fcp_st`: FCP do ST (`vFCPST`). `fcp_retido_anteriormente`: FCP retido em operação anterior (`vFCPSTRet`). `difal_destino`: ICMS devido à UF de destino (`vICMSUFDest`). `difal_remetente`: ICMS devido à UF do remetente (`vICMSUFRemet`; zero desde 2019, mantido pelo guia). `fcp_destino`: FCP da UF de destino (`vFCPUFDest`). |
| `Base_Calculo` | número, opcional | A base da parcela (`vBCFCP`, `vBCFCPST`, `vBCFCPSTRet`, `vBCUFDest`). |
| `Aliquota_Percentual` | número, opcional | A alíquota da parcela (`pFCP`, `pFCPST`, `pFCPSTRet`, `pICMSUFDest`, `pFCPUFDest`). |
| `Aliquota_Interestadual` | número, opcional | `pICMSInter`: alíquota interestadual do DIFAL. Só nas parcelas de DIFAL. |
| `Valor` | número | O valor da parcela, tal como na nota (nunca recalculado). |

**Regras.** (1) Uma linha por `Tipo_Parcela` e por item, no máximo. (2) O C191, o D731 e o D761 somam a parcela por documento; o ERP não guarda total. (3) O campo da EFD que recebe cada parcela é o do registro (por exemplo, `VL_FCP_OP` do C191); o mapa fica nas linhas de `Cad_Obrigacao_Leiaute_Campo`. (4) A parcela `difal_remetente` aceita zero, e a obrigatoriedade dela, depois de 2019, é regra com vigência em `Cad_Obrigacao_Leiaute_Campo`.

### 3.6 G6 — Ressarcimento e complemento de ST

O ressarcimento hoje cobre o C176 do leiaute antigo (`Mov_Icms_St_Ressarcimento`) e uma consolidação genérica (`Mov_Icms_St_Ressarcimento_Consolidado`). O guia 3.2.4 traz os registros C180 e C181 (entradas), C185 e C186 (saídas) e, no Bloco 1, o 1250 e o 1255, todos "a critério da UF". **Todos entram, com habilitação por UF** (`Cad_Empresa_Modulo_Opcional`, do desenho da sua resposta de 05/10/2026).

**`Mov_Icms_St_Ressarcimento` (C176; altera)** — acrescenta os campos que o guia 3.2.4 lista e que faltavam:

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Responsavel_Retencao` | referência (`Cad_Classe_Sistema`, domínio = `responsavel_retencao_icms_st`), opcional | `COD_RESP_RET` (campo 18): 1 remetente direto, 2 remetente indireto, 3 próprio declarante. |
| `Base_Icms_Ultima_Entrada_Unitaria` | número, opcional | `VL_UNIT_BC_ICMS_ULT_E` (12): base unitária do ICMS próprio na última entrada. |
| `Aliquota_Icms_Ultima_Entrada` | número, opcional | `ALIQ_ICMS_ULT_E` (13). |
| `Limite_Base_Unitaria` | número, opcional | `VL_UNIT_LIMITE_BC_ICMS_ULT_E` (14): o menor entre a base e o limite da legislação. |
| `Aliquota_St_Ultima_Entrada` | número, opcional | `ALIQ_ST_ULT_E` (16). |
| `Chave_Nfe_Retencao` | código (até 50), opcional | `CHAVE_NFE_RET` (20): NF-e da retenção do ST. |
| `ID_Participante_Retencao` | referência (`Cad_Participante`, opcional) | `COD_PART_NFE_RET` (21). |
| `Serie_Nfe_Retencao` | código (até 5), opcional | `SER_NFE_RET` (22). |
| `Numero_Nfe_Retencao` | código (até 15), opcional | `NUM_NFE_RET` (23). |
| `Numero_Item_Retencao` | número, opcional | `ITEM_NFE_RET` (24). |
| `Tipo_Documento_Arrecadacao` | enumeração {estadual, gnre}, opcional | `COD_DA` (25). |
| `Numero_Documento_Arrecadacao` | texto, opcional | `NUM_DA` (26). |

**Mantidos como estão:** `Icms_St_Unitario` (`VL_UNIT_ICMS_ULT_E`, 15), `Fcp_St_Unitario` (27) e `ID_Motivo_Ressarcimento` (19). **Derivados:** o `VL_UNIT_RES` (17) é o `Valor_Ressarcimento` dividido pela quantidade; `COD_MOD_ULT_E`, `NUM_DOC_ULT_E`, `SER_ULT_E`, `DT_ULT_E`, `COD_PART_ULT_E`, `VL_UNIT_ULT_E` e `CHAVE_NFE_ULT_E` vêm do item de entrada de origem. O campo `Icms_Proprio_Unitario`, que a entidade já tem, não tem equivalente nominal no guia 3.2.4 (pergunta Q168-3).

**`Mov_Icms_St_Complemento_Entrada` (nova; C180)** — filho 1:1 do item da nota de entrada de mercadoria sujeita a ST. Não pode existir junto com o C181 do mesmo item.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Complemento_Entrada` | identificador | --- |
| `ID_Item_Entrada` | referência (`Mov_Nota_Fiscal_Entrada_Item`) | O item (1:1). |
| `ID_Responsavel_Retencao` | referência (`Cad_Classe_Sistema`, domínio = `responsavel_retencao_icms_st`) | `COD_RESP_RET`. |
| `Quantidade_Convertida` | número | `QUANT_CONV` (6 decimais). |
| `ID_Unidade_Conversao` | referência (`Cad_Unidade_Medida`) | `UNID`: a unidade usada em `QUANT_CONV`. |
| `Valor_Unitario_Convertido` | número | `VL_UNIT_CONV`. |
| `Icms_Operacao_Propria_Unitario` | número | `VL_UNIT_ICMS_OP_CONV`: o ICMS próprio que daria crédito no regime comum. |
| `Base_St_Unitaria_Convertida` | número, opcional | `VL_UNIT_BC_ST_CONV` (campo 07 do guia). |
| `Icms_St_Unitario_Convertido` | número | `VL_UNIT_ICMS_ST_CONV`. |
| `Fcp_St_Unitario_Convertido` | número, opcional | `VL_UNIT_FCP_ST_CONV`. |
| `Tipo_Documento_Arrecadacao` | enumeração {estadual, gnre}, opcional | `COD_DA`. |
| `Numero_Documento_Arrecadacao` | texto, opcional | `NUM_DA`. |
| `Codigo_Produto_Fornecedor` | código (até 60), opcional | `COD_PROD` (campo 12, novo no leiaute 2026): o `cProd` do fornecedor para o item. |

**`Mov_Icms_St_Complemento_Devolucao_Saida` (nova; C181)** — devolução de saída de mercadoria com ST; filho do item de entrada.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Complemento_Devolucao_Saida` | identificador | --- |
| `ID_Item_Entrada` | referência (`Mov_Nota_Fiscal_Entrada_Item`) | O item da nota de devolução. |
| `ID_Motivo_Restituicao_Complemento` | referência (`Cad_Classe_Sistema`, domínio = `motivo_restituicao_complemento_icms_st`) | `COD_MOT_REST_COMPL`, tabela 5.7. |
| `Quantidade_Convertida` e `ID_Unidade_Conversao` | número e referência | `QUANT_CONV` e `UNID`. |
| `ID_Item_Saida` | referência (`Mov_Nota_Fiscal_Saida_Item`, opcional) | O item da saída devolvida, quando está no ERP. |
| `ID_Modelo_Documento_Saida` | referência (`Cad_Modelo_Documento_Fiscal`, opcional) | `COD_MOD_SAIDA`, quando a saída não está no ERP. |
| `Serie_Saida`, `Numero_Documento_Saida`, `Chave_Documento_Saida`, `Data_Emissao_Saida`, `Numero_Item_Saida`, `Numero_Fabricacao_Ecf_Saida` | código, número, código, data, número, código, todos opcionais | `SERIE_SAIDA`, `NUM_DOC_SAIDA`, `CHV_DFE_SAIDA`, `DT_DOC_SAIDA`, `NUM_ITEM_SAIDA` e `ECF_FAB_SAIDA`: só quando `ID_Item_Saida` está vazio. |
| `Valor_Unitario_Convertido_Saida` | número | `VL_UNIT_CONV_SAIDA`. |

**`Mov_Icms_St_Complemento_Saida` (nova; C185)** — complemento da nota de saída de mercadoria com ST; filho 1:1 do item de saída.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Complemento_Saida` | identificador | --- |
| `ID_Item_Saida` | referência (`Mov_Nota_Fiscal_Saida_Item`) | O item (1:1). `NUM_ITEM`, `COD_ITEM`, `CST_ICMS` e `CFOP` vêm dele. |
| `ID_Motivo_Restituicao_Complemento` | referência (`Cad_Classe_Sistema`, domínio = `motivo_restituicao_complemento_icms_st`) | `COD_MOT_REST_COMPL`. |
| `Quantidade_Convertida` e `ID_Unidade_Conversao` | número e referência | `QUANT_CONV` e `UNID`. |
| `Valor_Unitario_Convertido` | número | `VL_UNIT_CONV`. |
| `Icms_Unitario_Na_Operacao` | número | `VL_UNIT_ICMS_NA_OPERACAO`. |
| `Icms_Operacao_Propria_Unitario` | número | `VL_UNIT_ICMS_OP_CONV`. |
| `Icms_Operacao_Propria_Estoque_Unitario`, `Icms_St_Estoque_Unitario`, `Fcp_St_Estoque_Unitario` | número | Os valores unitários do estoque (`VL_UNIT_ICMS_OP_ESTOQUE_CONV`, `VL_UNIT_ICMS_ST_ESTOQUE_CONV`, `VL_UNIT_FCP_ICMS_ST_ESTOQUE_CONV`). |
| `Icms_St_Unitario_Convertido`, `Fcp_St_Unitario_Convertido` | número | `VL_UNIT_ICMS_ST_CONV_REST` e `VL_UNIT_FCP_ST_CONV_REST` (restituição). |
| `Icms_St_Complemento_Unitario`, `Fcp_St_Complemento_Unitario` | número | `VL_UNIT_ICMS_ST_CONV_COMPL` e `VL_UNIT_FCP_ST_CONV_COMPL` (complemento). |

**`Mov_Icms_St_Complemento_Saida_Entrada` (nova; C186)** — filho 1:N do C185: as entradas ligadas à saída.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_St_Complemento_Saida_Entrada` | identificador | --- |
| `ID_Icms_St_Complemento_Saida` | referência (`Mov_Icms_St_Complemento_Saida`) | O C185 pai. |
| `ID_Item_Entrada` | referência (`Mov_Nota_Fiscal_Entrada_Item`, opcional) | A entrada, quando está no ERP. |
| `ID_Motivo_Restituicao_Complemento` | referência (domínio = `motivo_restituicao_complemento_icms_st`) | `COD_MOT_REST_COMPL`. |
| `Quantidade_Convertida` e `ID_Unidade_Conversao` | número e referência | `QUANT_CONV` e `UNID`. |
| `ID_Modelo_Documento_Entrada`, `Serie_Entrada`, `Numero_Documento_Entrada`, `Chave_Documento_Entrada`, `Data_Emissao_Entrada`, `Numero_Item_Entrada` | referência, código, código, código, data, número | `COD_MOD_ENTRADA`, `SERIE_ENTRADA`, `NUM_DOC_ENTRADA`, `CHV_DFE_ENTRADA`, `DT_DOC_ENTRADA`, `NUM_ITEM_ENTRADA`: só quando `ID_Item_Entrada` está vazio. |
| `Valor_Unitario_Convertido_Entrada` | número | `VL_UNIT_CONV_ENTRADA`. |
| `Icms_Operacao_Propria_Unitario_Entrada`, `Base_St_Unitaria`, `Icms_St_Unitario_Entrada`, `Fcp_St_Unitario_Entrada` | número | `VL_UNIT_ICMS_OP_CONV_ENTRADA`, `VL_UNIT_BC_ICMS_ST_ENTRADA`, `VL_UNIT_ICMS_ST_CONV_ENTRADA` e `VL_UNIT_FCP_ST_CONV_ENTRADA`. |

**Consolidação do 1250 e do 1255 — `Mov_Icms_St_Ressarcimento_Consolidado` (altera).** O guia pede, por motivo, cinco valores. O 1250 (totais do período) é a soma dos 1255 e sai por derivação.

| Campo | Tipo | Descrição |
|---|---|---|
| `Valor_Credito` | número | Descrição corrigida: passa a ser o `VL_CREDITO_ICMS_OP_MOT` do 1255 (crédito do ICMS da operação própria no motivo). |
| `Icms_St_Restituicao` | número | `VL_ICMS_ST_REST_MOT`. |
| `Fcp_St_Restituicao` | número | `VL_FCP_ST_REST_MOT`. |
| `Icms_St_Complemento` | número | `VL_ICMS_ST_COMPL_MOT`. |
| `Fcp_St_Complemento` | número | `VL_FCP_ST_COMPL_MOT`. |

`Valor_Debito` e `Valor_Total`, que a entidade já tem, não têm equivalente no guia 3.2.4; ficam como informativos (pergunta Q168-4).

**Domínios novos em `Cad_Classe_Sistema`:** `responsavel_retencao_icms_st` (3 valores) e `motivo_restituicao_complemento_icms_st` (tabela 5.7; a carga depende da tabela, Q167-5; até lá o ERP avisa).

**Habilitação.** Cada registro tem uma linha em `Cad_Empresa_Modulo_Opcional` (domínio `modulo_fiscal_opcional`, um valor por registro: `efd_c176`, `efd_c180`, `efd_c181`, `efd_c185`, `efd_c186`, `efd_1250_1255`), com vigência e por empresa e filial. Cinco valores novos no domínio.

### 3.7 G7 — Processo e histórico nas obrigações a recolher

**`Mov_Apuracao_Obrigacao_Recolher` (altera)** — serve E116, E250, E316 e 1926, que têm os mesmos campos 06 a 10.

| Campo | Tipo | Descrição |
|---|---|---|
| `Numero_Processo` | código (até **60**), opcional | Passa de 15 para 60 posições (`NUM_PROC`). |
| `ID_Origem_Processo` | referência (`Cad_Classe_Sistema`, domínio = `origem_processo_icms`), opcional | `IND_PROC`: 0 SEFAZ, 1 Justiça Federal, 2 Justiça Estadual, 9 outros. Obrigatório quando há `Numero_Processo` (aviso). |
| `Descricao_Processo` | texto, opcional | `PROC`: descrição resumida do processo que embasou o lançamento. Obrigatória quando há `Numero_Processo` (aviso). |
| `Texto_Complementar` | texto, opcional | `TXT_COMPL`: descrição complementar da obrigação. |
| `Mes_Referencia` | competência, opcional | Descrição corrigida: o guia exige o mês de referência (`MES_REF`, formato mmaaaa) em todo arquivo; o ERP avisa quando vazio e não gera valor. |

### 3.8 G8 — Documentos referenciados e ajustes de documento fora do ERP

A chave de acesso basta para documento eletrônico que o ERP não tem **só quando** o leiaute pede nada mais que a chave. C113, C114, C116 e os registros de ajuste de documento (E113, E240, E313 e E531) pedem também modelo, série, número, data e participante. A chave não traz a data de emissão.

**`Mov_Nota_Fiscal_Entrada_Referenciada` e `Mov_Nota_Fiscal_Saida_Referenciada` (alteram, mesmos campos)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Modelo_Documento_Referenciado` | referência (`Cad_Modelo_Documento_Fiscal`), opcional | `COD_MOD` do C113, C114 e C116 (campo de modelo). |
| `Serie_Referenciada` e `Subserie_Referenciada` | código, opcionais | `SER` e `SUB` do C113. |
| `Numero_Referenciado` | código (até 15), opcional | `NUM_DOC` do C113, C114 e C116. |
| `Data_Emissao_Referenciada` | data, opcional | `DT_DOC` do C113, C114 e C116. |
| `ID_Participante_Emitente_Referenciado` | referência (`Cad_Participante`), opcional | `COD_PART` do C113. |
| `Numero_Fabricacao_Ecf` e `Numero_Caixa_Ecf` | código, opcionais | `ECF_FAB` e `ECF_CX` do C114 (cupom referenciado). |
| `Numero_Sat` | código (até 9), opcional | `NR_SAT` do C116. |

Obrigatórios (aviso) quando `ID_Documento_Fiscal_Referenciado` está vazio; ignorados quando o documento está no ERP, porque os dados saem dele.

**`Mov_Apuracao_Ajuste_Documento` (altera)** — para E113, E240, E313 e E531.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante` | referência (`Cad_Participante`), opcional | `COD_PART`. |
| `ID_Modelo_Documento` | referência (`Cad_Modelo_Documento_Fiscal`), opcional | `COD_MOD`. |
| `Serie` e `Subserie` | código, opcionais | `SER` e `SUB`. |
| `Numero_Documento` | código (até 15), opcional | `NUM_DOC`. |
| `Data_Emissao` | data, opcional | `DT_DOC`. |
| `ID_Produto_Servico` | referência (`Cad_Produto_Servico`), opcional | `COD_ITEM`, quando o ajuste é de item de nota que não está no ERP. |

Obrigatórios (aviso) quando `ID_Documento_Fiscal` e `Tipo_Item_Origem` estão vazios.

### 3.9 G9 — CIAP (G130 legado e de saída)

`Mov_Ciap_Bem_Item.ID_Item_Nota_Entrada` é obrigatório; por isso o bem que entrou antes do ERP não tem como ser lançado, e a alienação (G125 com `TIPO_MOV` AT e outros) não tem documento de saída ligado.

**`Mov_Ciap_Bem_Item` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Item_Nota_Entrada` | referência (`Mov_Nota_Fiscal_Entrada_Item`), **agora opcional** | Obrigatório (aviso) só quando os campos do documento anterior estão vazios. |
| `Indicador_Emitente_Documento_Anterior` | enumeração {proprio, terceiros}, opcional | `IND_EMIT` do G130. |
| `ID_Participante_Documento_Anterior` | referência (`Cad_Participante`), opcional | `COD_PART` do G130. |
| `ID_Modelo_Documento_Anterior` | referência (`Cad_Modelo_Documento_Fiscal`), opcional | `COD_MOD`. |
| `Serie_Documento_Anterior` | código, opcional | `SERIE`. |
| `Numero_Documento_Anterior` | código (até 15), opcional | `NUM_DOC`. |
| `Chave_Documento_Anterior` | código (até 50), opcional | `CHV_NFE_CTE`. |
| `Data_Emissao_Documento_Anterior` | data, opcional | `DT_DOC`. |
| `Numero_Item_Documento_Anterior` | número, opcional | `NUM_ITEM` do G140. |

Todos os campos do documento anterior são obrigatórios (aviso) quando `ID_Item_Nota_Entrada` está vazio.

**`Mov_Ciap_Movimentacao_Documento` (nova; G130 filho do G125)** — documento de saída ou de transferência da movimentação.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Ciap_Movimentacao_Documento` | identificador | --- |
| `ID_Movimentacao` | referência (`Mov_Ciap_Movimentacao`) | A movimentação (`TIPO_MOV` AT, BA, OT e os demais que pedem documento). |
| `ID_Nota_Saida` | referência (`Mov_Nota_Fiscal_Saida`), opcional | O documento, quando a Mlegate emitiu a saída no ERP. |
| `ID_Nota_Entrada` | referência (`Mov_Nota_Fiscal_Entrada`), opcional | O documento, quando é nota de entrada própria. |
| `Indicador_Emitente`, `ID_Participante`, `ID_Modelo_Documento`, `Serie`, `Numero_Documento`, `Chave_Documento`, `Data_Emissao` | enumeração, referência, referência, código, código, código, data | `IND_EMIT`, `COD_PART`, `COD_MOD`, `SERIE`, `NUM_DOC`, `CHV_NFE_CTE`, `DT_DOC`: só quando nenhuma nota está ligada. |
| `Numero_Documento_Arrecadacao` | texto, opcional | `NUM_DA`. |

### 3.10 G10 e G11 — Bloco K, estoque de terceiros e IPI

#### Estoque de terceiros no controle de estoque (Q167-3, opção a)

**Decisão.** O material do encomendante em poder da Mlegate (K200 `IND_EST` 1) e o material próprio em poder de terceiros (`IND_EST` 2) passam a ser movimentos de estoque de **propriedade de terceiros**, sem valor, com o participante dono ou possuidor. Isso **substitui** a regra do documento 06 (seção 8.2), que deixava o material do encomendante fora do saldo.

**`Cad_Tipo_Movimento_Estoque` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Metodo_Valoracao` | enumeração, **valor novo** `sem_valor` | O movimento não tem valor: `Valor_Total` é zero e ele não entra no custo médio, no saldo de valor nem na contabilidade. Só para os tipos de material de terceiros. |
| `Propriedade_Movimento` | enumeração {proprio, de_terceiros_em_poder_da_empresa}, **obrigatório** | De quem é o material que o tipo movimenta. A carga dos tipos existentes é `proprio`. A remessa **da Mlegate para terceiros** continua sendo transferência para um local `Tipo = terceiros` (que já tem o participante do operador), e o saldo dela é derivado do local, sem tipo próprio. |

Tipos novos de carga (nomes livres, como os atuais): "Entrada de material de terceiros (remessa para industrialização)", "Consumo de material de terceiros" e "Retorno de material de terceiros".

**`Mov_Estoque_Movimento_Item` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Propriedade` | enumeração {proprio, de_terceiros_em_poder_da_empresa}, obrigatório | Copiado do tipo de movimento no lançamento, e guardado para que a mudança futura do tipo não reescreva o passado. |
| `ID_Participante_Proprietario` | referência (`Cad_Participante`), opcional | O dono do material. Obrigatório (aviso) quando `Propriedade` não é `proprio`. |

**`Mov_Saldo_Estoque` (altera só a descrição e o índice)** — o saldo passa a ser único por local, posição, produto, lote, competência, **propriedade e participante**; os campos `Propriedade` e `ID_Participante_Proprietario` já existem. O K200 e o H010 saem do saldo por propriedade; o custo médio (`Mov_Estoque_Custo_Medio`) ignora tudo o que não é `proprio`.

**`Mov_Ordem_Producao_Item` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Movimento_Estoque_Item_Saida` | referência, opcional | Descrição corrigida: na ordem `industrializacao_terceiro`, o componente do encomendante também tem a saída física (movimento de propriedade de terceiros). Isso dá o `DT_SAÍDA` do K235 por derivação. |
| `Data_Consumo_Terceiro` | data, opcional | `DT_CONS` do K255: data em que o terceiro consumiu o insumo da Mlegate. Obrigatório (aviso) quando `Terceirizado` é verdadeiro. |

#### Obrigatoriedade dos registros do K por tipo de leiaute

Hoje a regra "K210, K215, K235, K255 e outros não são exigidos no leiaute simplificado" mora no código. Vira parâmetro.

**`Cad_Bloco_K_Exigencia_Registro` (nova; mestre com vigência)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Bloco_K_Exigencia_Registro` | identificador | --- |
| `ID_Bloco_K_Exigencia_Registro_Versao` | identificador da versão | Chave primária da versão (tabela física `Cad_Bloco_K_Exigencia_Registro_Versao`). |
| `Tipo_Leiaute_Bloco_K` | enumeração {simplificado, completo, restrito_saldos} --- identidade | O tipo do K010 (o mesmo domínio de `Cad_Filial_Perfil_Fiscal.Tipo_Leiaute_Bloco_K`). |
| `Codigo_Registro` | código (4) --- identidade | K210, K215, K230, K235 e os demais. |
| `Exigencia` | enumeração {obrigatorio, dispensado, dispensado_se_quantidade_zero} | A tabela do guia para o K010. `dispensado_se_quantidade_zero` cobre o K230 com quantidade zero. |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Padrão da Fase 0. |

#### IPI decendial e rótulos do `Mov_Apuracao_Ipi` (G11)

**`Mov_Apuracao_Ipi` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Data_Inicio_Periodo` | data | `DT_INI` do E500: início do decêndio ou do mês. Fonte também do `DT_INI` do K100 quando o IPI é decendial. |
| `Data_Fim_Periodo` | data | `DT_FIN` do E500. |
| `Ipi_Recolher` | número | **Descrição corrigida:** é o `VL_SD_IPI` do E520 (saldo devedor a recolher). A descrição atual dizia `VL_SC_IPI`. |
| `Saldo_Credor_Transportar` | número | **Descrição corrigida:** é o `VL_SC_IPI` (saldo credor a transportar). |
| `Outros_Debitos` | número | `VL_OD_IPI`: outros débitos (estornos de crédito), soma dos ajustes de débito. |
| `Outros_Creditos` | número | `VL_OC_IPI`: outros créditos (estornos de débito). |
| `Estornos` | número | **Descrição corrigida:** passa a ser a soma de `Outros_Debitos` e `Outros_Creditos`, só para a leitura; o valor sai das duas colunas novas. |

### 3.11 G12 — D130 do CT-e simplificado

Desde janeiro de 2025 o CT-e simplificado (modelo 57, tipos 5 e 6) tem um D130 **por entrega**. Os valores de cada entrega saem dos componentes do CT-e; falta só a identificação da entrega e a classe do componente.

**`Mov_Cte_Componente_Valor` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Classe_Componente` | enumeração {frete_liquido, sec_cat, despacho, pedagio, outros}, opcional | A classe do guia (`VL_LIQ_FRT`, `VL_SEC_CAT`, `VL_DESP`, `VL_PEDG`, `VL_OUT`). Vazio nos CT-e que não são simplificados. |
| `ID_Cte_Simplificado_Prestacao` | referência (`Mov_Cte_Simplificado_Prestacao`), opcional | A entrega a que o componente pertence. |

**`Mov_Cte_Simplificado_Prestacao` (nova; D130)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Cte_Simplificado_Prestacao` | identificador | --- |
| `ID_Cte` | referência (`Mov_Cte`) | O CT-e simplificado. |
| `ID_Participante_Consignatario` | referência (`Cad_Participante`), opcional | `COD_PART_CONSG`. |
| `ID_Participante_Redespachado` | referência (`Cad_Participante`), opcional | `COD_PART_RED`. |
| `ID_Tipo_Frete_Redespacho` | referência (`Cad_Classe_Sistema`, domínio = `tipo_frete_redespacho`), opcional | `IND_FRT_RED`. |
| `ID_Municipio_Origem` | referência (`Cad_Municipio`) | `COD_MUN_ORIG` (aceita as sentinelas da G3). |
| `ID_Municipio_Destino` | referência (`Cad_Municipio`) | `COD_MUN_DEST`. |
| `Placa_Veiculo` | código (7), opcional | `VEIC_ID`. |
| `ID_Estado_Placa` | referência (`Cad_Estado`), opcional | `UF_ID`. |

`VL_LIQ_FRT`, `VL_SEC_CAT`, `VL_DESP`, `VL_PEDG`, `VL_OUT` e `VL_FRT` (total) são **derivados** dos componentes por classe. O valor da prestação do CT-e continua em `Mov_Cte.Valor_Prestacao`, e o ERP avisa quando a soma das entregas diverge.

### 3.12 G13 — ISS do DF (Bloco B)

**`Mov_Nota_Iss_Df_Complemento` (nova; B020, filho 1:1 da nota)** — o que o B020 pede além do valor contábil.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Iss_Df_Complemento` | identificador | --- |
| `Origem_Tipo` | enumeração {nota_fiscal_entrada, nota_fiscal_saida} | Direção da nota (mesmo padrão de `Mov_Nota_Fiscal_Utilidade`). |
| `ID_Nota` | referência genérica | A nota de serviço. |
| `Valor_Material_Terceiros` | número, opcional | `VL_MAT_TER`. |
| `Valor_Subempreitada` | número, opcional | `VL_SUB`. |
| `Valor_Deducao_Base_Calculo` | número, opcional | `VL_DED_BC`. |

**`Mov_Apuracao_Iss_Df` (altera só as descrições)** — `Valor_Material_Terceiros` (B), `Valor_Subempreitadas` (D) e `Valor_Deducoes_Base` (F) passam a ser **derivados** da soma dos complementos das notas do mês; a digitação direta deixa de ser a regra. Quando a empresa lança só o total (sem as notas), o ERP aceita o valor no próprio campo e avisa que o B470 não se confere com os documentos.

**`Cad_Empresa_Profissional_Habilitado` (altera; B510)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Indicador_Habilitacao` | enumeração {habilitado, nao_habilitado} | `IND_PROF` do B510: o profissional é habilitado (conselho) ou não (empregado). A entidade passa a cobrir os dois; os campos do conselho ficam opcionais para o não habilitado. |
| `Escolaridade_Efd` | enumeração {superior, medio}, opcional | `IND_ESC`: escolaridade do profissional. O `IND_SOC` (sócio ou não) sai de `ID_Empresa_Socio`. |

Os campos `ID_Conselho` e `Registro_Conselho` passam a opcionais quando `Indicador_Habilitacao` é `nao_habilitado`.

**`Mov_Iss_Df_Conta_Cosif` (nova; B350)** — só para a instituição financeira com estabelecimento no DF. Habilitação por `Cad_Empresa_Modulo_Opcional`.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Iss_Df_Conta_Cosif` | identificador | --- |
| `ID_Apuracao_Iss_Df` | referência (`Mov_Apuracao_Iss_Df`) | A apuração do mês. |
| `ID_Conta_Contabil` | referência (`Cad_Conta_Contabil`) | `COD_CTD` e `CTA_ISS` (código e descrição saem da conta). |
| `Codigo_Cosif` | código (8) | `CTA_COSIF`: conta do COSIF a que a conta se subordina. |
| `Quantidade_Ocorrencias` | número, opcional | `QTD_OCOR`. |
| `Codigo_Item_Lista_Servicos` | código (4) | `COD_SERV`. |
| `Observacao_Lancamento` | referência (`Cad_Observacao_Lancamento_Fiscal`), opcional | `COD_INF_OBS`. |

`VL_CONT`, `VL_BC_ISS`, `ALIQ_ISS` e `VL_ISS` são derivados do saldo da conta e da alíquota do item da lista.

### 3.13 G14 — NF3e e NFGás: `ENER_INJET` e `OUTRAS_DED`

O C500 (campos 39 e 40) soma os itens por **grupo de cClass** (NF3e: 560 e 085 e 087 para a energia injetada, 590 para outras deduções; NFGás: os grupos "deduções"). O dicionário guarda o cClass do item, mas não diz a que campo da EFD cada grupo alimenta (a NFCom já tem esse mapa em `Cad_Nfcom_Classificacao_Servico`).

**`Cad_Utilidade_Classificacao_Efd` (nova; mestre com vigência)**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Utilidade_Classificacao_Efd` | identificador | --- |
| `ID_Utilidade_Classificacao_Efd_Versao` | identificador da versão | Chave primária da versão. |
| `Documento` | enumeração {nf3e, nfgas} --- identidade | Qual nota. |
| `Grupo_Classificacao` | código (3) --- identidade | Os três primeiros dígitos do cClass (o grupo). |
| `Campo_Efd_Destino` | enumeração {fornecimento, servico_nao_tributado, terceiros, despesas_acessorias, energia_injetada, outras_deducoes} | O campo do C500 que recebe a soma do grupo (`VL_FORN`, `VL_SERV_NT`, `VL_TERC`, `VL_DA`, `ENER_INJET`, `OUTRAS_DED`). |
| `Natureza_Valor` | enumeração {soma, deducao} | Sinal do item nos totais. |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Padrão da Fase 0. |

**`Mov_Nota_Fiscal_Utilidade` (altera)**

| Campo | Tipo | Descrição |
|---|---|---|
| `Valor_Energia_Injetada` | número, derivado | `ENER_INJET` (campo 39 do C500): soma dos itens dos grupos com destino `energia_injetada`. |
| `Valor_Outras_Deducoes` | número, derivado | `OUTRAS_DED` (campo 40): soma dos itens dos grupos com destino `outras_deducoes`. |
| `Tipo_Ligacao` e `Grupo_Tensao` | --- | Descrição corrigida: a marca "(a conferir)" sai; são `TP_LIGACAO` (1 monofásica, 2 bifásica, 3 trifásica) e `COD_GRUPO_TENSAO` (código de 2 dígitos da tabela 4.4.3), **só em nota de saída do modelo 06**. |

**Regra da NFGás (modelo 76).** Finalidades só 1 (normal) e 2 (substituição) no C500. Entra como linha de `Cad_Dfe_Parametro_Regra` (que já guarda as regras de validação, com vigência), com aviso quando a nota de entrada do modelo 76 traz finalidade diferente. A carga do mapa `Cad_Utilidade_Classificacao_Efd` depende da tabela cClass (Q165-12, Q167-5); até lá o ERP avisa que `ENER_INJET` e `OUTRAS_DED` não foram calculados.

## 4. Pontos em aberto deste desenho

| Pergunta | O que está desenhado | Alternativa |
|---|---|---|
| **Q168-1 (herda a Q167-4)** Nota de crédito por redução: finalidade própria na nota de entrada e marca de escrituração como saída | O desenho da seção 3.2: valores `credito` e `debito` na finalidade da entrada e dois booleanos | Só a situação do documento (`COD_SIT` 09 e 10), sem finalidade nova. O Motor de Regras decide pela situação |
| **Q168-2** Índice do saldo: acrescentar propriedade e participante à unicidade do `Mov_Saldo_Estoque` | Sim (seção 3.10) | Manter a unicidade atual e distinguir o terceiro por local próprio |
| **Q168-3** `Mov_Icms_St_Ressarcimento.Icms_Proprio_Unitario` não tem campo equivalente no guia 3.2.4 | Mantido, sem uso pelo gerador | Aposentar o campo (nenhum campo foi removido até hoje; só com a sua ordem) |
| **Q168-4** `Valor_Debito` e `Valor_Total` do consolidado de ressarcimento | Mantidos como informativos | Aposentar |
| **Q168-5** B350 (instituição financeira no DF) entra agora ou só quando houver uma | Entra agora, por habilitação (você aprovou "todas as lacunas" em 05/10/2026) | Ficar para quando houver estabelecimento financeiro no DF |

As cinco perguntas **não impedem o consolidar**: o desenho acima já vale com as minhas recomendações, e uma resposta contrária só muda a linha citada.

## 5. O que entra no próximo "consolidar"

- **11 entidades novas:** `Mov_Apuracao_Tributo_Item_Parcela_Icms`, `Mov_Icms_St_Complemento_Entrada`, `Mov_Icms_St_Complemento_Devolucao_Saida`, `Mov_Icms_St_Complemento_Saida`, `Mov_Icms_St_Complemento_Saida_Entrada`, `Mov_Ciap_Movimentacao_Documento`, `Cad_Bloco_K_Exigencia_Registro`, `Mov_Cte_Simplificado_Prestacao`, `Mov_Nota_Iss_Df_Complemento`, `Mov_Iss_Df_Conta_Cosif` e `Cad_Utilidade_Classificacao_Efd`. Dois são mestres com versão (`Cad_Bloco_K_Exigencia_Registro` e `Cad_Utilidade_Classificacao_Efd`).
- **26 entidades alteradas** (lista nas seções 3.1 a 3.13).
- **Domínios novos em `Cad_Classe_Sistema.Dominio`:** `indicador_beneficio_icms`, `responsavel_retencao_icms_st`, `motivo_restituicao_complemento_icms_st`, `origem_processo_icms` e `tipo_frete_redespacho`; mais cinco valores em `modulo_fiscal_opcional` (um por registro de ressarcimento de ST) e dois valores de `situacao_documento_fiscal` (09 e 10).
- **Cargas:** as linhas de `Cad_Obrigacao_Leiaute_Campo` com vigência 2027, o estado `EX` e os dois municípios sentinela, os tipos de movimento de material de terceiros, e a regra do modelo 76 em `Cad_Dfe_Parametro_Regra`.
- **Documentos corrigidos junto:** 06 (seção 8.2) e 04, pela mudança do estoque de terceiros.
- **Fora do consolidar, por falta de tabela oficial** (Q167-5): `motivo_restituicao_complemento_icms_st` (tabela 5.7), `Cad_Utilidade_Classificacao_Efd` (cClass) e as tabelas 5.3 e 5.5 em `Cad_Icms_Codigo_Ajuste`; o ERP avisa nas gerações.

Continuam **sem desenho** (Q167-2, a sua resposta pendente): os blocos setoriais da seção 5.3 do documento 167 (G15 a G19), a Q167-4 já herdada acima e a Q167-6.

# Origem: documento 172

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho das tabelas estaduais e nacionais do validador da EFD-ICMS/IPI — Documento 172

*Resposta ao seu envio de 04/11/2026: as tabelas do validador da EFD-ICMS/IPI, enviadas em 13 lotes, mais a sua confirmação de que **RR não tem tabela no validador**. Este documento fecha o item P43-04 do documento 43 (códigos de ajuste e demais tabelas por UF), parte do P43-05 (para que servem a tb14 e a tb13957) e a Q167-5 no que toca à tabela 5.7, para as UFs que a trazem. Valem as suas respostas de 04/11/2026 às quatro perguntas de desenho (Q172-1 a Q172-4, seção 10.1). **Nada entra no dicionário agora; tudo vai no próximo "consolidar".***

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

Li **as 197 tabelas distintas** (recebi 204 arquivos: seis do RN vieram de novo, idênticos, e um do AM veio duplicado). São 160 arquivos em 26 UFs (**RR não tem**) e 37 de uso nacional: GENERICA (4), GLOBAL (14), CARDOC (3), CLASCONS (5), IPI (5) e ST (6). Medi tudo por script antes de desenhar: **42.679 linhas lidas em todas as versões, 35.421 nas versões mais novas e 31.212 chaves "UF + código" distintas.** Não achei nenhuma sobreposição de vigência nem fim anterior ao início em nenhum arquivo.

O desenho acrescenta **4 entidades novas (46 campos)**, altera **6 existentes** (8 campos novos, 3 campos que mudam de regra e 4 que mudam de destino) e abre **4 domínios novos** em `Cad_Classe_Sistema`. Nenhuma tabela nacional é carregada duas vezes: as de GLOBAL são das mesmas famílias do documento 43 (CFOP versão 14 e municípios versão 20 coincidem com as que ele já trata; o CEST traz as mesmas 1.038 linhas vigentes) e entram só na **conferência**.

**Sete achados que você precisa ler.**

1. **A versão mais nova do arquivo sempre contém a mais antiga.** Há 14 pares de versões (CE, ES, GO ×2, MT, PI, PR, RJ, RS ×3, SC ×3). Comparei linha a linha: nenhuma chave some; a versão nova só **fecha datas de fim** de linhas que estavam abertas ou **acrescenta códigos**. Por isso a regra de carga é simples: a mais nova substitui, e o fim de uma linha pode mudar.
2. **O código do ajuste da apuração decodifica sem exceção.** Nas 10.626 linhas de UF, o 3º caractere é a apuração (0 própria, 1 ST, 2 Difal, 3 FCP) e o 4º é o tipo de ajuste (0 a 5 e 9). Isso preenche `Tipo_Apuracao` e `Natureza` da `Cad_Icms_Codigo_Ajuste` **sem escrever nada à mão**. O que o arquivo **não diz** é se o código é da 5.1.1 (E111) ou da 5.3 (C197): `Tabela_Origem` fica vazia até o contador classificar (sua resposta à Q172-3).
3. **O código de receita não traz a obrigação nacional.** Dos 1.935 códigos de receita, só **703 (36%)** têm um único termo reconhecível no texto (ICMS-ST, Difal, multa, juros, parcelamento etc.); **1.041 (54%) não têm nenhum** (por exemplo "ICMS Normal", "OP. INTERNA/MADEIRA EM TORA") e 191 têm mais de um. A lista de cada UF também mistura o que não é ICMS da apuração (IPVA, ITCD, IRRF, taxas, receitas patrimoniais). Por isso a classificação em obrigação e em natureza **não vem do arquivo**; o desenho dá o campo e deixa a classificação para a pessoa (seção 6).
4. **A "informação adicional" (5.2) de ES e DF é, na prática, o catálogo de benefícios fiscais**: "Isenção do ICMS — Art. 5º do RICMS/ES…", com o código no formato UF + 6 dígitos (o mesmo do cBenef). Mas **AL tem 2.304 códigos que são parcelas** ("Prodesin, parcela: 25 de 01"), e RJ, RS, SC e PR usam o campo para outras coisas. Não dá para tratar tudo como cBenef; as duas listas ficam separadas, com ligação opcional (sua resposta à Q172-1).
5. **1.256 linhas têm vigência de um dia** (início igual ao fim) em todas as versões lidas (**1.065** só nas mais novas). O MT concentra 793 (**723 entraram de uma vez na versão 115, todas de 01/01/2025**), o GO tem 106, o RJ 88 e o RS 77. No RS, linhas abertas em 01/01/2025 na versão 93 aparecem fechadas no mesmo dia na 105, o que parece cancelamento. Não corrijo nada: carrego como veio, com aviso (Q172-2).
6. **O mesmo código muda de significado ao longo do tempo**: 3.066 códigos em 89 tabelas têm mais de um texto (1.038 deles são o CEST, cujo texto é só um aviso). Por isso a chave é **código + início da vigência**, nunca o código sozinho.
7. **Há linhas de teste da própria fonte**: RO tem `TESTE_ED` e `TESTE_EC` (benefícios) e o RS tem cinco linhas "exclusivo para teste da Receita Estadual — não usar" (fevereiro a abril de 2024). São 7 linhas; proponho não carregá-las (Q172-5).

## 2. Regras que segui

Valem as dos documentos 156, 157, 150, 170 e 171 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória; "O ERP só registra"; avisa e nunca bloqueia; D-N68). Mais estas:

1. **A chave de cada linha é a tabela, a UF, o código e o início da vigência.** A UF vem do arquivo (o nome diz), nunca do prefixo do código.
2. **A versão mais nova do arquivo substitui a anterior** (achado 1). As versões lidas ficam em `Mov_Carga_Tabela_Oficial`, como no documento 43.
3. **Só decodifico o que o arquivo dá sem dúvida**: apuração e natureza do código do ajuste (achado 2) e a letra C ou D do ajuste de IPI. Base legal, percentual, remissão entre códigos e vencimento ficam no texto, **sem extração por script** (Q172-3).
4. **Toda linha carregada sai `provisorio`** com `ID_Instancia_Aprovacao` vazio, até o contador validar a tabela da UF (área `validacao_dado_legal`, como nos documentos 170 e 171).
5. **Cada aviso da carga vai por extenso em `Alerta_Carga`** (vigência de um dia, texto truncado, aspas ou tabulação no texto) **e no relatório de conferência**. O aviso nunca bloqueia.
6. **O texto vai exatamente como veio**: 838 linhas têm espaço sobrando e 20 de ES têm aspas ou tabulação; o ERP preserva e avisa, não "limpa".
7. **UF sem tabela própria: o ERP avisa e pede o código** (Q172-4). A GENERICA entra como tabela nacional, com `ID_Estado` vazio, e **só vale para todas as UFs nos códigos que o Guia define assim** (por exemplo `UF099999`).
8. **Nada nacional entra duas vezes.** Onde a tabela do validador é a mesma de um arquivo do documento 43, a carga **confere** (versão, linhas vigentes) e lista a diferença.

## 3. O que li

| Grupo | Arquivos | O que é |
|---|---|---|
| 26 UFs (sem RR) | 160 | Ajustes da apuração (5.1.1), ajustes de benefício (5.1.2), informação adicional (5.2), códigos de receita (5.4), tipos de utilização de crédito, itens do IPM, produtos de usina, motivos de restituição do ST e listas de uma UF só (PE, SC, DF) |
| GENERICA | 4 | Modelos nacionais com o prefixo literal `UF` (ajustes, receita, utilização de crédito, usina) |
| GLOBAL | 14 | ANP, CFOP, CEST, municípios, países (duas numerações), UF, tipos de conhecimento e de CT-e, versões de leiaute e outras |
| CARDOC, CLASCONS, IPI, ST | 19 | Modelo e situação do documento, classes de consumo, tabelas de IPI e situação tributária |

**Formato.** Cada arquivo tem uma linha de cabeçalho ("versão=N COD…, DESC…, DT_INI, DT_FIM") e linhas separadas por barra vertical, com datas em DDMMAAAA e fim vazio quando a linha está aberta. **22 arquivos trazem só "versão=N" no cabeçalho, sem os nomes das colunas** (21 com dados e o ENQ_LEGAL_IPI, que está vazio). A codificação é Windows-1252, com **uma exceção**: o terceiro bloco do arquivo de receitas de SP está em UTF-8, então a leitura decide **linha a linha** (UTF-8 primeiro, Windows-1252 se falhar).

**Pares de versões (14).** Em todos a mais nova é superconjunto da mais antiga (achado 1). Exemplos: MT AJ_APUR_DED 109 → 115 (+732 linhas, 5 fins fechados), RS BENEF 92 → 94 (+15, 12 fins fechados), SC INF_ADIC 15 → 21 (+16, 4 fins fechados).

| Tipo de tabela | Arquivos | Linhas (versão mais nova) | Chaves "UF + código" | Linhas de um dia |
|---|---|---|---|---|
| Ajuste da apuração (AJ_APUR_DED) | 33 | 10.657 | 9.081 | 861 |
| Informação adicional (INF_ADIC_APUR) | 25 | 6.831 | 6.177 | 88 |
| Ajuste de benefício (AJ_BENEF_INCENTIVO) | 23 | 3.383 | 3.042 | 68 |
| Código de receita (REC_REF_OBRIGACAO) | 27 | 2.162 | 1.935 | 25 |
| Item do IPM (COD_ITEM_IPM e _ST) | 17 | 568 | 533 | 1 |
| Tipo de utilização de crédito (TP_UTIL_CRED_FISCAIS) | 18 | 257 | 215 | 14 |
| Item da informação de PE (COD_INF_ITEM) | 1 | 196 | 196 | 0 |
| Motivo de restituição do ST (COD_MOT_REST_COMPL_ST) | 7 | 117 | 111 | 0 |
| Subapuração de PE (IND_SUBAP) | 1 | 49 | 49 | 0 |
| Produto de usina (COD_PROD_USINAS) | 6 | 39 | 34 | 0 |
| ISS do DF (4 tabelas) | 4 | 273 | 272 | 0 |
| IPI (5 tabelas) | 5 | 104 | 104 | 0 |
| GLOBAL (14), CARDOC (3), CLASCONS (5), ST (6), mensagens do SC (1) e obrigações a recolher da PB (1) | 30 | 10.785 | 9.463 | 8 |

*(Cada tabela, uma por uma, está no Anexo A. O total de arquivos é 197.)*

## 4. O que o dicionário já tem e o que falta

| Entidade existente | O que ela cobre | O que falta |
|---|---|---|
| `Cad_Icms_Codigo_Ajuste` (documento 10, com os ajustes do documento 43) | Código, descrição, apuração, natureza, tabela de origem, subapuração, sugestão de indicador de benefício (documento 168) | Carga dos 10.657 códigos (31 da GENERICA entre eles) e dos 13 de IPI; `Tabela_Origem` obrigatória, mas o arquivo não a traz; situação do dado |
| `Cad_Icms_Obrigacao_Recolher` | Obrigação nacional (tb19) mais código de receita por UF | A identidade é a obrigação nacional, que **o arquivo de receitas não traz**; falta a UF vazia (genérica) e a natureza |
| `Mov_Apuracao_Informacao_Adicional` | COD_INF_ADIC como referência a um domínio de `Cad_Classe_Sistema` | O domínio não tem UF nem vigência por UF e não comporta 9.000 códigos |
| `Cad_Beneficio_Fiscal_Icms` (cBenef) | Código de benefício por UF com vigência | Não é a lista da 5.2 nem a da 5.1.2 (achado 4) |
| `Mov_Icms_St_Complemento_*` (três entidades) | COD_MOT_REST_COMPL como domínio sem carga (Q167-5) | As 7 UFs que publicam a tabela 5.7 |
| `Cad_Pais`, `Cad_Municipio`, `Cad_CFOP`, `Cad_Cest`, `Cad_Produto_Anp`, `Cad_Estado` | Já recebem as tabelas do documento 43 | Conferência de versão |
| `Cad_Tabela_Oficial` e `Mov_Carga_Tabela_Oficial` | Cadastro de tabelas e controle de cada carga | Nenhuma mudança: as 197 entram como linhas |
| IPM (registro 1400), controle de créditos (1200), produtos de usina | **Nada** (nenhum campo cita IPM ou utilização de crédito) | O registro não está desenhado; a tabela entra como catálogo, sem uso até o desenho do registro (seção 7) |

## 5. Ajustes e informações adicionais

### 5.1 `Cad_Icms_Codigo_Ajuste`: o que muda

A entidade já existe e já aceita `ID_Estado` vazio (códigos genéricos). A carga de **AJ_APUR_DED** (33 arquivos, 26 UFs e a GENERICA) usa os campos que ela tem e acrescenta o que falta:

| Campo | Mudança | Regra |
|---|---|---|
| `Tipo_Apuracao` | carga | 3º caractere do código nas linhas de UF: 0 `icms_proprio`, 1 `icms_st`, 2 `difal`, 3 `fcp`. Nas linhas de IPI (13 códigos, sem UF) é `ipi`. |
| `Natureza` | carga | 4º caractere: 0 `debito`, 1 `estorno_credito`, 2 `credito`, 3 `estorno_debito`, 4 `deducao`, 5 `debito_especial`, 9 `controle_extra_apuracao`. Nos códigos de IPI vem da letra C (crédito) ou D (débito) que o próprio texto traz. |
| `Tabela_Origem` | **passa a opcional** | Fica vazia na carga: o arquivo não distingue 5.1.1 de 5.3 (Q172-3). O contador classifica, e o ERP avisa quando um ajuste de documento (C197) usa código sem classificação. |
| `Situacao_Dado` | **novo** | `provisorio` na carga; `validado` quando o contador aprova a tabela da UF. |
| `ID_Instancia_Aprovacao` | **novo**, opcional | A validação do contador (área `validacao_dado_legal`). |
| `Alerta_Carga` | **novo**, texto opcional | O aviso da carga, por extenso (vigência de um dia, texto truncado, aspas ou tabulação). |

**O que a leitura mostrou nos textos (fica no texto, sem extração).** Há base legal ("Art. 5º do RICMS/00"), percentuais, remissão entre códigos (ES013000 ↔ ES023000), códigos de receita (DF), regras ("obrigatório informar descrição complementar", só em ES, 25 códigos) e remissões a registros ("Registro 1200", 150 códigos, sobretudo RS, GO e AP). Nada disso vira campo (Q172-3).

**Conferência com o documento 10.** O campo `Indicador_Subapuracao` diz "quarto caractere do código (3 a 8)". **Nas 10.626 linhas de UF o 4º caractere vai de 0 a 5 e 9** e é o tipo do ajuste; o documento 10 e a tabela não batem. Não mexo no campo e levo ao contador (C2).

### 5.2 `Cad_Icms_Beneficio_Ajuste_Codigo` (nova): ajuste de benefício (5.1.2)

Catálogo da AJ_BENEF_INCENTIVO: 23 arquivos, **3.383 linhas** e 3.042 chaves, **todas no formato UF + 8 dígitos**. Os textos dos códigos de SP citam o artigo do RICMS; o DF repete as hipóteses da 5.1.1 com outros códigos. **O vínculo entre o código de benefício e o ajuste da 5.1.1 não está no arquivo e não se deduz do código**; fica em campo opcional, preenchido por pessoa.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_Beneficio_Ajuste_Codigo` | identificador | --- |
| `ID_Icms_Beneficio_Ajuste_Codigo_Versao` | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| `ID_Estado` | referência (Cad_Estado) --- identidade | A UF do arquivo. |
| `Codigo` | código (10) --- identidade | O código como a UF o publica. Mais o início da vigência, a chave de cada versão. |
| `Descricao` | texto | Como veio, sem limpeza. |
| `ID_Icms_Codigo_Ajuste` | referência (Cad_Icms_Codigo_Ajuste), opcional | O ajuste da 5.1.1 a que o benefício se liga. **Só preenchido por pessoa.** |
| `Situacao_Dado` | enumeração {provisorio, validado} | `provisorio` na carga. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Alerta_Carga` | texto, opcional | O aviso da carga. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale (DT_INI). |
| `Vigencia_Fim` | data | Último dia (inclusive); 31/12/9999 quando o DT_FIM vem vazio. |
| `Motivo_Vigencia` | texto, opcional | Por exemplo "fim fechado pela versão 94 do arquivo". |

### 5.3 `Cad_Icms_Informacao_Adicional_Codigo` (nova): informação adicional (5.2)

Catálogo da INF_ADIC_APUR: 25 arquivos, **6.831 linhas** e 6.177 chaves, todas em UF + 6 dígitos. É o que o E115 (e o 1925) chama de COD_INF_ADIC. **Três comportamentos diferentes**: em ES e DF é o catálogo de benefícios fiscais (ES999999, DF890000 e DF890001 são "outros"); no AL são 2.304 códigos de parcela ("Prodesin, parcela: 01 de 02"); nas demais UFs mistura valores de controle e benefícios. A entidade guarda **só o código e o texto**, com ligação opcional ao cBenef.

Os campos são os da `Cad_Icms_Beneficio_Ajuste_Codigo`, trocando o último campo de ligação:

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_Informacao_Adicional_Codigo` | identificador | --- |
| `ID_Icms_Informacao_Adicional_Codigo_Versao` | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| `ID_Estado` | referência (Cad_Estado) --- identidade | A UF do arquivo. |
| `Codigo` | código (8) --- identidade | O código como a UF o publica; com o início da vigência, a chave. |
| `Descricao` | texto | Como veio. |
| `ID_Beneficio_Fiscal_Icms` | referência (Cad_Beneficio_Fiscal_Icms), opcional | O cBenef correspondente, **só quando uma pessoa liga**. Nenhuma ligação por igualdade de código. |
| `Situacao_Dado` | enumeração {provisorio, validado} | `provisorio` na carga. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Alerta_Carga` | texto, opcional | O aviso da carga. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia (inclusive); 31/12/9999 quando em aberto. |
| `Motivo_Vigencia` | texto, opcional | Por que a versão foi criada. |

**Alteração em `Mov_Apuracao_Informacao_Adicional`:** `ID_Codigo_Informacao_Adicional` deixa de apontar para o domínio de `Cad_Classe_Sistema` e passa a apontar para esta entidade. O domínio `codigo_informacao_adicional_apuracao_icms` sai da lista.

## 6. Códigos de receita (5.4): `Cad_Icms_Obrigacao_Recolher`

27 arquivos (26 UFs mais a GENERICA), **2.162 linhas** e 1.935 chaves. O formato do código varia por UF: SP e ES "NNN-N", TO e MS e GO 3 dígitos, a maioria 4 dígitos, AL 5 ou 6, PI e CE 6, **SC 9 dígitos**, GENERICA 6. **No SC o vencimento vem escrito no texto** (por exemplo "venc. dia 10"); fica no texto, e o contador diz se vira parâmetro (C6).

**A entidade existente tem a obrigação nacional (tb19, nove valores) na identidade; o arquivo de receitas não a traz** (achado 3). Mudanças:

| Campo | Mudança | Regra |
|---|---|---|
| `ID_Estado` | **passa a opcional** | Vazio nos 16 códigos da GENERICA (códigos nacionais de 6 dígitos, como "100013 ICMS Comunicação"). |
| `ID_Obrigacao_Recolher` | **sai da identidade e passa a opcional** | Vazio na carga. A identidade passa a ser **UF + `Codigo_Receita` + início da vigência**. |
| `ID_Natureza_Receita` | **novo**, referência (Cad_Classe_Sistema, domínio `natureza_receita_icms_uf`), opcional | O que a receita é. Ver abaixo. |
| `Forma_Recolhimento` | **novo**, enumeração {por_apuracao, por_operacao}, opcional | Só quando o texto diz "por Apuração" ou "por Operação". |
| `Situacao_Dado`, `ID_Instancia_Aprovacao`, `Alerta_Carga` | **novos** | Como na seção 5.1. |

**Domínio novo `natureza_receita_icms_uf`** (19 valores): `icms_normal`, `icms_st`, `difal`, `fcp`, `antecipacao`, `importacao`, `simples_nacional`, `divida_ativa`, `parcelamento`, `autuacao_fiscal`, `autorregularizacao`, `multa`, `juros`, `taxa`, `ipva`, `itcd`, `irrf`, `receita_patrimonial` e `outra`. A lista é aberta, como todo domínio.

**Como a natureza é preenchida.** Por palavra no texto, **só nas 703 receitas com um único termo reconhecível**, e a sugestão sai `provisorio` e visível (a pessoa confirma ou troca). As outras 1.232 ficam **vazias** até alguém classificar. Não há classificação por palavra para "ICMS Normal": ela não tem palavra-chave, e o desenho não cria regra para ela (Q172-6).

**Obrigações nacionais (tb19).** `OBR_ICMS_RECOL` (GLOBAL e PB) tem 9 linhas e **é a tb19 que o documento 43 já trata**; entra só na conferência.

## 7. Listas pequenas por UF: `Cad_Efd_Codigo_Estadual` (nova)

Sete tipos de tabela têm **menos de 600 linhas** cada, são por UF e **não têm onde ficar**: o domínio de `Cad_Classe_Sistema` não tem UF. O documento 43 não criou uma entidade genérica de tabelas externas porque ela repetiria `Cad_Tabela_Oficial` e `Cad_Classe_Sistema`; **aqui o caso é outro**: o que falta é a UF, e uma entidade só para todas as listas pequenas por UF evita sete entidades quase iguais.

| Tabela | Arquivos | Linhas | Para que serve |
|---|---|---|---|
| TP_UTIL_CRED_FISCAIS | 18 | 257 | Tipo de utilização do crédito fiscal (registro 1200), do modelo nacional UF01 Dedução, UF21 Compensação, UF41 Transferência, UF61 Restituição, UF81 Estorno e UF99 Outros, mais os tipos de cada UF (BA 18, MG 27, RJ 58, RS 34). É a **tb14** do P43-05 (o nome "ajustes" enganava). |
| COD_ITEM_IPM e COD_ITEM_IPM_ST | 17 | 568 | Itens do índice de participação dos municípios (registro 1400). Os códigos vão de "1001" (AL) a nomes de 40 caracteres (MG) e até "AAA 9.9" com espaço (RN). |
| COD_PROD_USINAS | 6 | 39 | Produtos de usina (álcool hidratado, anidro, açúcar etc.), com vigência por UF. É a **tb13957** do P43-05. |
| COD_MOT_REST_COMPL_ST | 7 | 117 | Motivo da restituição ou complementação do ICMS-ST (tabela 5.7): MG, MS, PA, RJ, RO, RS e SE. |
| COD_INF_ITEM | 1 | 196 | Informação do item de PE. |
| IND_SUBAP | 1 | 49 | Subapuração de PE ("sub-apuração 02 (Uso exclusivo Central de Distribuição)"). |

As tabelas de ISS do DF não entram aqui: têm tratamento próprio (seção 8).

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Efd_Codigo_Estadual` | identificador | --- |
| `ID_Efd_Codigo_Estadual_Versao` | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| `ID_Tabela_Oficial` | referência (Cad_Tabela_Oficial) --- identidade | Qual das sete tabelas (`tp_util_cred_fiscais`, `cod_item_ipm`, `cod_prod_usinas`, `cod_mot_rest_compl_st`, `cod_inf_item`, `ind_subap`). |
| `ID_Estado` | referência (Cad_Estado), opcional --- identidade | A UF; vazio na GENERICA. |
| `Codigo` | código (40) --- identidade | Como a UF publica; com o início da vigência, a chave. |
| `Descricao` | texto | Como veio. |
| `Situacao_Dado` | enumeração {provisorio, validado} | `provisorio` na carga. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Alerta_Carga` | texto, opcional | O aviso da carga. |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia (inclusive); 31/12/9999 quando em aberto. |
| `Motivo_Vigencia` | texto, opcional | Por que a versão foi criada. |

**Alteração nas três entidades `Mov_Icms_St_Complemento_Devolucao_Saida`, `_Saida` e `_Saida_Entrada`:** `ID_Motivo_Restituicao_Complemento` deixa de apontar para o domínio `motivo_restituicao_complemento_icms_st` e passa a apontar para esta entidade (tabela `cod_mot_rest_compl_st`). **Isso resolve a Q167-5 só nas 7 UFs que publicam a tabela**; nas demais o ERP continua avisando. O campo `COD_MOT_REST_COMPET` do 1255 (`Mov_Icms_St_Ressarcimento_Consolidado.ID_Motivo_Ressarcimento`) **não muda** até o contador dizer se usa a mesma tabela (C5).

**IPM, controle de créditos (1200) e usinas: tabela sem registro.** Nenhum campo do dicionário cita IPM ou utilização de crédito; o desenho dos registros 1200, 1400 e das usinas é dos blocos setoriais do documento 167 e **não faz parte deste documento**. As listas entram como catálogo, `provisorio`, sem uso até esse desenho (D-N68).

## 8. ISS do DF, IPI e tabelas nacionais

### 8.1 ISS do DF (4 tabelas)

| Tabela | Linhas | Destino |
|---|---|---|
| ISS_UNIPROF | 4 | **`Cad_Iss_Df_Valor_Uniprofissional` (nova, abaixo).** O arquivo traz o valor **no campo de descrição, com vírgula decimal** ("297,04" em 2019 a "358,42" em 2022), cada ano numa linha, com código DF2019 a DF2022. Guardar como texto seria guardar número como descrição. |
| TAB_ISS_DF | 201 | Lista de serviços da LC 116 na versão do DF. **Confere com a lista do documento 41 (NFS-e Nacional)** e não vira entidade: o código 1105 entra em 21/09/2021 (201 linhas, todas vigentes), e a carga lista qualquer código que a NFS-e Nacional não tenha. |
| TAB_DOC_ISS | 8 | Tipos de documento do ISS do DF. Entra no domínio existente de documento fiscal de ISS se houver correspondência; sem ela, em `Cad_Classe_Sistema` (domínio `tipo_documento_iss_df`). |
| TAB_CONTA_ISS_DF | 60 | Contas COSIF do B350, que o documento 168 (G13) já trata em `Mov_Iss_Df_Conta_Cosif`. A carga confere a conta informada com a lista. |

**`Cad_Iss_Df_Valor_Uniprofissional` (nova, 10 campos).** Valor fixo anual do ISS por profissional, da sociedade uniprofissional do DF. Parâmetro com vigência.

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Iss_Df_Valor_Uniprofissional` | identificador | --- |
| `ID_Iss_Df_Valor_Uniprofissional_Versao` | identificador da versão | Chave primária da versão (convenção da Fase 0, seção 2). |
| `ID_Estado` | referência (Cad_Estado) --- identidade | O DF. |
| `Valor_Por_Profissional` | número | O valor do ano, **em número** (a vírgula do arquivo vira ponto na carga; os valores lidos são 297,04 em 2019, 307,05 em 2020, 323,02 em 2021 e 358,42 em 2022). |
| `Situacao_Dado` | enumeração {provisorio, validado} | `provisorio` na carga. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador. |
| `Alerta_Carga` | texto, opcional | O aviso da carga. |
| `Vigencia_Inicio` | data | 01/01 do ano (DT_INI). |
| `Vigencia_Fim` | data | 31/12 do ano (DT_FIM). |
| `Motivo_Vigencia` | texto, opcional | Por que a versão foi criada. |

A relação entre este valor e `Mov_Apuracao_Iss_Df.Valor_Iss_Recolher_Unico` não está no arquivo; **o ERP não calcula um a partir do outro** e a equipe diz se há interesse (E2).

### 8.2 IPI (5 tabelas, 104 linhas)

| Tabela | Linhas | Destino |
|---|---|---|
| AJ_APUR_IPI | 13 | **`Cad_Icms_Codigo_Ajuste`** com `Tipo_Apuracao = ipi` e `ID_Estado` vazio. Fecha o P43-04 no que toca aos ajustes de IPI. O texto traz "Estorno de débito; C; montante do débito…", e a letra C ou D dá a `Natureza`. |
| CL_ENQ_IPI | 31 | Domínio novo `classe_enquadramento_ipi` em `Cad_Classe_Sistema` (classes I, II, III-M…, com NCM e artigo do Decreto 4.544/2002 no texto). |
| SELO_CONT_IPI | 50 | Domínio novo `selo_controle_ipi` (relógios, bebidas etc., com a cor do selo no texto). |
| CLASS_CONTRIB_IPI | 10 | Domínio novo `classificacao_contribuinte_ipi` (00 Industrial — Transformação, 01 Beneficiamento, 02 Montagem…). |
| ENQ_LEGAL_IPI | 0 | **Vazia**: só o cabeçalho. Fica registrada em `Cad_Tabela_Oficial`; os códigos de enquadramento legal (cEnq) continuam sem fonte. |

O uso dos três domínios novos nos registros da EFD **não está no dicionário**; entram como catálogo, sem uso, até o contador dizer onde se aplicam (C7).

### 8.3 Tabelas nacionais: só conferência

| Tabela | Linhas | O que a carga faz |
|---|---|---|
| CFOP (v14) | 648 (619 vigentes) | Confere com a tb15236 do documento 43 (mesma versão e mesmo número de vigentes). |
| COD_CEST (v18) | 2.185 (1.038 vigentes) | Confere com a tb16643. **Os 1.038 textos vigentes são o aviso "Verificar, para o CEST, a descrição vigente…"**, como no documento 43; a descrição vem do Convênio ICMS 142/18. |
| MUNICIPIOS (v20) | 5.578 (5.573 vigentes, com os dois códigos não municipais) | Confere com a tb16896 (versão 20). Os códigos 9999998 (CT-e simplificado) e 9999999 (Exterior) **não são municípios** e ficam fora de `Cad_Municipio`, como no documento 43; a conferência usa os 5.571 restantes. |
| ANP (v16) | 981 (916 vigentes) | Confere com `Cad_Produto_Anp`. |
| PAISES (v10) e PAIS_SISCOMEX (v13) | 251 e 261 | **Duas numerações.** O Bacen tem 4 dígitos (132 = Afeganistão) e o Siscomex 3 (13 = Afeganistão), sem coluna comum. **Ligo as duas por nome, normalizado**; o par sai `provisorio` e o que não tem par fica sem Siscomex (Q172-8). Responde ao P43-06. |
| UF_COD_SIG e UF_SIG_NOM | 27 e 27 | Confere com `Cad_Estado` (código IBGE, sigla e nome). |
| VERSOES_LEIAUTE (v19) | 18 (1 aberta) | Confere com as versões de leiaute do documento 43 (`Cad_Obrigacao_Leiaute`). |
| GEN_ITEM_MERC_SERV | 100 | Tipo de item (00 Serviço, 01 Animais vivos…), o mesmo do documento 43. |
| TP_CONHEC_TRANS e TP_CT_E | 22 e 13 | Domínios que o documento 43 já trata. `TP_CT_E` (versão 6, 13 linhas, 6 vigentes) reabre o código 0 em 01/01/2018 com o texto "CT-e ou BP-e Normal" e fecha o 2 (anulação de débito) em 31/12/2024; o código 3 muda de texto três vezes. |
| CARDOC: MOD_DOC (41), COD_SIT (12), IND_EMIT (2) | 55 | Modelo do documento e situação do documento. Conferência com os domínios existentes. |
| CLASCONS: 5 tabelas | 210 | Classes de consumo de água, gás, comunicação e energia (faixas). O documento 43 já trata o consumo de telecomunicação (CONSUMO_TELECOM); a carga confere o que coincide, código a código, e lista a diferença (E3). Água, gás e energia não tinham arquivo antes. |
| ST: SIT_TRIB_PIS, COFINS, IPI, ICMS, ICMS_A e ICMS_B | 310 | Ver 8.4. |
| TOT_PARC_REDZ | 21 | Totalizadores parciais da redução Z (ECF), a **tb131 já tratada como legado** no documento 43. Não carrega. |
| COD_MSG_PRE_VALIDACAO (SC) | 60 | Mensagens do pré-validador do SC ("Arquivo enviado é nulo ou está vazio."). Sem função no ERP, como a MENSAGENS_USUARIO do documento 43. Fica registrada em `Cad_Tabela_Oficial` e não carrega. |

### 8.4 Situação tributária (ST)

O **composto de ICMS** (SIT_TRIB_ICMS, 200 linhas, 140 códigos) junta a origem da mercadoria (0 a 8) e a tributação (CST ou CSOSN) em três dígitos. **O dicionário já separa os dois** (`Cad_Cst.Codigo` com 2 dígitos ou os 3 do CSOSN; origem em domínio próprio; D-N78 do documento 43); por isso **nada do composto é carregado** e ele serve para conferir. Três achados:

- **O 102 e o 202 passam a valer como CSOSN e como composto** (origem 1 + CST 02 e origem 2 + CST 02, monofásico de combustíveis) a partir de 01/04/2023; o 300, o 400 e o 500 mudam de significado em 01/01/2013 (de Simples para origem + CST 00). Como o composto não é carregado, não há colisão na chave `(ID_Imposto, Codigo)` de `Cad_Cst` (D-N78 e P43-12 do documento 43).
- **Os textos de origem 4 (processo produtivo básico) trazem um sufixo de ano da lei que sobe de linha em linha** (erro da fonte); a carga não usa esse texto.
- **A tabela A (origem, versão 2) vai de 0 a 7: não tem a origem 8 e mantém o texto antigo da origem 3 ("superior a 40%", sem o limite de 70%); a tabela B (tributação, versão 1.0) não tem os CST 02, 15, 53 e 61.** O composto tem a origem 8 (800 a 890) e esses quatro CST (002, 015, 053 e 061); é mais completo que as duas. A carga confere o `Cad_Cst` e o domínio de origem contra o composto e lista as lacunas.

SIT_TRIB_PIS e SIT_TRIB_COFINS **têm os mesmos códigos e vigências** (37 linhas, 33 vigentes cada) e diferem só na grafia de alguns textos (hífen, maiúscula, "Não-Tributada"); SIT_TRIB_IPI tem 14 códigos. Todos conferem com `Cad_Cst` do documento 43.

## 9. O que entra no próximo "consolidar"

**4 entidades novas (46 campos).**

| Entidade | Tipo | Campos | Vigência | Módulo | Capítulo |
|---|---|---|---|---|---|
| `Cad_Icms_Beneficio_Ajuste_Codigo` | parâmetro por UF (carga provisória) | 12 | sim | Contabilidade & Fiscal | 5 |
| `Cad_Icms_Informacao_Adicional_Codigo` | parâmetro por UF (carga provisória) | 12 | sim | Contabilidade & Fiscal | 5 |
| `Cad_Efd_Codigo_Estadual` | parâmetro por UF (carga provisória) | 12 | sim | Contabilidade & Fiscal | 5 |
| `Cad_Iss_Df_Valor_Uniprofissional` | parâmetro do DF (carga provisória) | 10 | sim | Contabilidade & Fiscal | 5 |

**6 entidades alteradas.**

| Entidade | O que muda |
|---|---|
| `Cad_Icms_Codigo_Ajuste` | `Situacao_Dado`, `ID_Instancia_Aprovacao` e `Alerta_Carga` novos; `Tabela_Origem` passa a opcional |
| `Cad_Icms_Obrigacao_Recolher` | `ID_Estado` opcional; `ID_Obrigacao_Recolher` sai da identidade e passa a opcional (identidade: UF + `Codigo_Receita`); `ID_Natureza_Receita`, `Forma_Recolhimento`, `Situacao_Dado`, `ID_Instancia_Aprovacao` e `Alerta_Carga` novos |
| `Mov_Apuracao_Informacao_Adicional` | `ID_Codigo_Informacao_Adicional` passa a apontar para `Cad_Icms_Informacao_Adicional_Codigo` |
| `Mov_Icms_St_Complemento_Devolucao_Saida`, `Mov_Icms_St_Complemento_Saida` e `Mov_Icms_St_Complemento_Saida_Entrada` | `ID_Motivo_Restituicao_Complemento` passa a apontar para `Cad_Efd_Codigo_Estadual` |

**4 domínios novos em `Cad_Classe_Sistema`** (abertos): `natureza_receita_icms_uf` (19 valores), `classe_enquadramento_ipi` (31), `selo_controle_ipi` (50) e `classificacao_contribuinte_ipi` (10). O domínio `codigo_informacao_adicional_apuracao_icms` sai da lista.

**Cargas provisórias (todas `Situacao_Dado = provisorio`, com fonte "validador da EFD-ICMS/IPI, versão N do arquivo"):**

| Carga | Linhas (versão mais nova) |
|---|---|
| Ajustes da apuração (UF e GENERICA) e de IPI | 10.670 |
| Ajustes de benefício | 3.383 menos as 5 de teste do RS e as 2 de RO que ficam fora (Q172-5): **3.376** |
| Informação adicional | 6.831 |
| Códigos de receita (UF e GENERICA) | 2.162 |
| Listas pequenas por UF (seção 7) | 1.226 |
| ISS do DF (valor por profissional) | 4 |
| Domínios de IPI | 91 |

**Regra D-N68 aplicada.** Nenhuma entidade deste documento é de regime com cliente: são tabelas que o ERP lê para gerar a EFD, e entram todas. A única exceção são os **registros 1200, 1400 e de usina**, que não estão desenhados (seção 7).

**A carga é feita uma vez por versão do arquivo.** Cada versão nova do validador (o PVA publica atualizações) é uma nova carga em `Mov_Carga_Tabela_Oficial` e aplica a regra 2 da seção 2.

## 10. Perguntas

### 10.1 Respondidas por você em 04/11/2026 (viram decisão no consolidar)

| Nº | Pergunta | Sua resposta | Como apliquei |
|---|---|---|---|
| Q172-1 | Informação adicional (5.2) e benefício (cBenef): uma lista ou duas? | **Duas entidades novas por UF**, ligadas por campo opcional | `Cad_Icms_Beneficio_Ajuste_Codigo` (seção 5.2) e `Cad_Icms_Informacao_Adicional_Codigo` (seção 5.3), com `ID_Beneficio_Fiscal_Icms` opcional (seção 5) |
| Q172-2 | Linhas com vigência de um dia (1.065 nas versões mais novas) | **Carregar como veio, com aviso** | Achado 5; o aviso vai em `Alerta_Carga` e no relatório de conferência |
| Q172-3 | O que decodificar por script | **Só a apuração e a natureza** | Regra 3 da seção 2: base legal, percentual, remissão e vencimento ficam no texto |
| Q172-4 | UF sem tabela no validador (RR) | **Avisar e pedir o código** | Regra 7 da seção 2 |

### 10.2 Para você confirmar (recomendação em cada uma)

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q172-5 | As **7 linhas de teste da própria fonte** (RO `TESTE_ED` e `TESTE_EC`; RS011522, RS021900, RS23002106, RS25002106 e RS53002113, vigentes de 01/02 a 30/04/2024) entram? | **Não carregar.** Ficam no registro da carga (`Mov_Carga_Tabela_Oficial`) com o motivo "linha de teste da fonte", visíveis no relatório, para a decisão ser auditável. |
| Q172-6 | A natureza do código de receita (19 valores do domínio `natureza_receita_icms_uf`) é sugerida por palavra no texto? | **Sim, só nas 703 receitas com um único termo reconhecível**, como `provisorio`. As outras 1.232 ficam vazias até alguém classificar. Não há classificação em lote por palavra para o resto. |
| Q172-7 | Abro os três domínios de IPI (classe de enquadramento, selo de controle e classificação do contribuinte) como catálogo, sem uso por enquanto? E as tabelas nacionais (GLOBAL, CARDOC, CLASCONS, ST) só conferem? | **Sim às duas.** O uso dos domínios nos registros da EFD espera o contador (C7); as nacionais não entram duas vezes. |
| Q172-8 | Países: ligar o Bacen (4 dígitos) ao Siscomex (3) **por nome normalizado**, `provisorio`? | **Sim.** O que não tem par fica sem o código Siscomex e entra no relatório; a ligação por código precisa de uma fonte que traga os dois na mesma linha (P43-06 continua aberta nesse ponto). |
| Q172-9 | `Cad_Efd_Codigo_Estadual` (12 campos) guarda as sete listas pequenas por UF, e as três entidades de complemento do ST passam a apontar para ela? | **Sim.** Evita sete entidades quase iguais; o tipo da lista é o campo `ID_Tabela_Oficial`, que entra na identidade. O `COD_MOT_REST_COMPET` do registro 1255 não muda até o contador responder C5. |
| Q172-10 | `Cad_Iss_Df_Valor_Uniprofissional` (nova, 10 campos) para o valor anual por profissional do DF, e o domínio `tipo_documento_iss_df`? | **Sim.** O valor entra como número (a vírgula do arquivo vira ponto) e o ERP não o usa em cálculo (E2). |

### 10.3 Para o contador

| Nº | Pergunta | Por que importa |
|---|---|---|
| C1 | Qual ajuste da apuração é da 5.1.1 (E111) e qual é da 5.3 (C197)? Existe regra pelo 4º caractere ou só por tabela do Guia? | `Tabela_Origem` fica vazia até lá; sem ela o ERP só avisa quando um ajuste de documento usa código não classificado. |
| C2 | O documento 10 diz que `Indicador_Subapuracao` é "o 4º caractere, de 3 a 8"; nas 10.626 linhas de UF o 4º caractere vai de 0 a 5 e 9 e é o tipo do ajuste. Qual vale? | Não mexi no campo; os dois não batem. |
| C3 | Onde se informa o código da tabela 5.1.2 (ajuste de benefício), e o validador traz alguma regra de uso? | O arquivo só traz o catálogo. |
| C4 | As 793 linhas de um dia do MT (723 de 01/01/2025 acrescentadas de uma vez na versão 115) são legítimas ou erro da SEFAZ? E as 77 do RS fechadas no mesmo dia em que estavam abertas na versão 93? | Carregam como vieram, com aviso; a resposta decide se o aviso some. |
| C5 | O `COD_MOT_REST_COMPET` do registro 1255 usa a mesma tabela 5.7 dos sete estados que trazem `COD_MOT_REST_COMPL_ST`? | Decide se o 1255 também aponta para `Cad_Efd_Codigo_Estadual`. |
| C6 | No SC o vencimento vem escrito no texto do código de receita ("venc. dia …"). Posso ler esse dia, ou fica só no texto? | Hoje fica só no texto (Q172-3). |
| C7 | Onde se aplicam a classe de enquadramento, o selo de controle e a classificação do contribuinte de IPI na EFD? | Os três domínios ficam como catálogo, sem uso. |
| C8 | As remissões entre códigos (por exemplo ES013000 ↔ ES023000) devem virar ligação entre registros? | Hoje ficam no texto. |
| C9 | Em AL, os 2.304 códigos de "Prodesin, parcela n de m" são um código por parcela. Esse volume é esperado? | Entram como vieram; o volume infla `Cad_Icms_Informacao_Adicional_Codigo`. |

### 10.4 Para a equipe

| Nº | Pergunta | Por que importa |
|---|---|---|
| E1 | Há um arquivo de cBenef (por exemplo o da NF-e) para comparar com os códigos de ES e DF da informação adicional? | Confirma a ligação opcional da Q172-1 e dá a conferência. |
| E2 | Há interesse em relacionar o valor por profissional do DF ao ISS fixo do DF? | Sem interesse, o valor só é guardado. |
| E3 | Conferir os códigos de energia, água e gás (CLASCONS) com a fonte do documento 43: quem confere a diferença? | A carga só lista. |
| E4 | Em que UFs a Mlegate tem clientes? (repete a Q171-E2) | Pela D-N68, o que é só de um regime entra quando há cliente; aqui a lista decide quais tabelas de UF o contador valida primeiro. |
| E5 | Como o validador novo chega à equipe (download manual do PVA, pacote do portal)? | Define a rotina de recarga e o aviso de "tabela mais nova disponível". |

## 11. Limites

- **Li o conteúdo dos 197 arquivos, mas não o Guia Prático da EFD-ICMS/IPI.** O número das tabelas do Guia (5.1.1, 5.1.2, 5.2, 5.3, 5.4, 5.7) vem do que o documento 43 e o documento 10 já trazem; a ligação de cada arquivo do validador a uma tabela do Guia é **minha leitura**, confirmada só pelo contador (C1 a C3).
- **A classificação do código de receita em natureza e obrigação vem de palavras no texto** e só vale para 703 de 1.935 códigos (achado 3). O restante exige uma pessoa.
- **Não desenhei** os registros 1200 (controle de crédito de ICMS) e os de usina; as listas de IPM, de utilização de crédito e de usina entram como catálogo, sem o registro que as usa (seção 7).
- **22 arquivos não trazem os nomes das colunas** (21 com dados, mais o vazio ENQ_LEGAL_IPI). Os de dados foram lidos pela posição (código, texto, início, fim), que é a das tabelas que trazem o nome; não há como confirmar pela fonte.
- **O validador muda** (os arquivos trazem versão); o que li é a versão de 04/11/2026. Cada recarga é uma nova carga, com a regra 2 da seção 2.
- **Não consultei nenhuma SEFAZ**: o significado dos códigos é o texto do arquivo.

## Anexo A. As 49 tabelas do validador, uma por uma

Cada linha é um **tipo de tabela**; os 197 arquivos estão agrupados por tipo. "Linhas" é a soma das versões mais novas de cada UF; "vigentes" são as linhas sem fim.

| Tabela | Arquivos | UFs | Linhas (mais nova) | Vigentes | Destino |
|---|---|---|---|---|---|
| `AJ_APUR_DED` | 33 | 26 UF + GENERICA | 10.657 | 6.333 | Cad_Icms_Codigo_Ajuste (carga provisória) |
| `INF_ADIC_APUR` | 25 | 19 UF | 6.831 | 3.020 | Cad_Icms_Informacao_Adicional_Codigo (nova) |
| `MUNICIPIOS` | 1 | GLOBAL | 5.578 | 5.573 | Conferência (tb16896, documento 43) |
| `AJ_BENEF_INCENTIVO` | 23 | 21 UF | 3.383 | 1.629 | Cad_Icms_Beneficio_Ajuste_Codigo (nova) |
| `COD_CEST` | 1 | GLOBAL | 2.185 | 1.038 | Conferência (tb16643, documento 43) |
| `REC_REF_OBRIGACAO` | 27 | 26 UF + GENERICA | 2.162 | 1.467 | Cad_Icms_Obrigacao_Recolher (alterada) |
| `ANP` | 1 | GLOBAL | 981 | 916 | Conferência (Cad_Produto_Anp) |
| `CFOP` | 1 | GLOBAL | 648 | 619 | Conferência (tb15236, documento 43) |
| `COD_ITEM_IPM` | 16 | 16 UF | 567 | 475 | Cad_Efd_Codigo_Estadual (nova) |
| `PAIS_SISCOMEX` | 1 | GLOBAL | 261 | 258 | Cad_Pais: ligação por nome (provisória) |
| `TP_UTIL_CRED_FISCAIS` | 18 | 17 UF + GENERICA | 257 | 190 | Cad_Efd_Codigo_Estadual (nova) |
| `PAISES` | 1 | GLOBAL | 251 | 249 | Cad_Pais: ligação por nome (provisória) |
| `TAB_ISS_DF` | 1 | 1 UF | 201 | 201 | Conferência com a lista da NFS-e Nacional (documento 41) |
| `SIT_TRIB_ICMS` | 1 | ST | 200 | 140 | Conferência (composto; não carrega) |
| `COD_INF_ITEM` | 1 | 1 UF | 196 | 196 | Cad_Efd_Codigo_Estadual (nova) |
| `COD_MOT_REST_COMPL_ST` | 7 | 7 UF | 117 | 111 | Cad_Efd_Codigo_Estadual (nova) |
| `GEN_ITEM_MERC_SERV` | 1 | GLOBAL | 100 | 100 | Conferência (documento 43) |
| `CL_ITENS_ENG_COM_TELECOM` | 1 | CLASCONS | 90 | 90 | Conferência (CONSUMO_TELECOM, documento 43) |
| `COD_MSG_PRE_VALIDACAO` | 1 | 1 UF | 60 | 52 | Não carrega; só registro |
| `TAB_CONTA_ISS_DF` | 1 | 1 UF | 60 | 59 | Conferência (Mov_Iss_Df_Conta_Cosif, documento 168) |
| `SELO_CONT_IPI` | 1 | IPI | 50 | 50 | Domínio selo_controle_ipi |
| `IND_SUBAP` | 1 | 1 UF | 49 | 49 | Cad_Efd_Codigo_Estadual (nova) |
| `MOD_DOC` | 1 | CARDOC | 41 | 39 | Conferência (domínios de documento) |
| `COD_PROD_USINAS` | 6 | 5 UF + GENERICA | 39 | 31 | Cad_Efd_Codigo_Estadual (nova) |
| `SIT_TRIB_COFINS` | 1 | ST | 37 | 33 | Conferência (Cad_Cst) |
| `SIT_TRIB_PIS` | 1 | ST | 37 | 33 | Conferência (Cad_Cst) |
| `CL_CONS_COMUN_TELECOM` | 1 | CLASCONS | 35 | 35 | Conferência (CONSUMO_TELECOM, documento 43) |
| `CL_CONS_GAS` | 1 | CLASCONS | 34 | 8 | Conferência |
| `CL_ENQ_IPI` | 1 | IPI | 31 | 31 | Domínio classe_enquadramento_ipi |
| `UF_SIG_NOM` | 1 | GLOBAL | 27 | 27 | Conferência (Cad_Estado) |
| `UF_COD_SIG` | 1 | GLOBAL | 27 | 27 | Conferência (Cad_Estado) |
| `CL_CONS_AGUA` | 1 | CLASCONS | 26 | 26 | Conferência |
| `FAIXA_CONS_ENG_ELET` | 1 | CLASCONS | 25 | 8 | Conferência |
| `TP_CONHEC_TRANS` | 1 | GLOBAL | 22 | 22 | Conferência (documento 43) |
| `TOT_PARC_REDZ` | 1 | GLOBAL | 21 | 21 | Não carrega (legado ECF. tb131); só registro |
| `OBR_ICMS_RECOL` | 2 | 1 UF + GLOBAL | 18 | 18 | Conferência com o domínio obrigacao_icms_recolher (tb19) |
| `VERSOES_LEIAUTE` | 1 | GLOBAL | 18 | 1 | Conferência (versões de leiaute, documento 43) |
| `SIT_TRIB_IPI` | 1 | ST | 14 | 14 | Conferência (Cad_Cst) |
| `AJ_APUR_IPI` | 1 | IPI | 13 | 13 | Cad_Icms_Codigo_Ajuste (Tipo_Apuracao ipi) |
| `TP_CT_E` | 1 | GLOBAL | 13 | 6 | Conferência (documento 43) |
| `COD_SIT` | 1 | CARDOC | 12 | 7 | Conferência (domínios de documento) |
| `SIT_TRIB_ICMS_A` | 1 | ST | 11 | 8 | Conferência (origem) |
| `SIT_TRIB_ICMS_B` | 1 | ST | 11 | 11 | Conferência (Cad_Cst) |
| `CLASS_CONTRIB_IPI` | 1 | IPI | 10 | 10 | Domínio classificacao_contribuinte_ipi |
| `TAB_DOC_ISS` | 1 | 1 UF | 8 | 8 | Domínio tipo_documento_iss_df |
| `ISS_UNIPROF` | 1 | 1 UF | 4 | 0 | Cad_Iss_Df_Valor_Uniprofissional (nova) |
| `IND_EMIT` | 1 | CARDOC | 2 | 2 | Conferência (domínios de documento) |
| `COD_ITEM_IPM_ST` | 1 | 1 UF | 1 | 1 | Cad_Efd_Codigo_Estadual (nova) |
| `ENQ_LEGAL_IPI` | 1 | IPI | 0 | 0 | Vazia: só registro em Cad_Tabela_Oficial |
| **Total** | **197** | | **35.421** | | |

## Anexo B. Matriz UF × tipo de tabela

Cada célula é o número de linhas da versão mais nova; "·" = a UF não enviou o arquivo; "(2)" = a UF enviou duas versões. **RR não tem arquivo nenhum.** Estão fora da matriz as tabelas de uma só UF (COD_INF_ITEM e IND_SUBAP, de PE, e as do DF) e as nacionais.

| UF | AJ | INF | BEN | REC | IPM | CRED | RESTST | USIN |
|---|---|---|---|---|---|---|---|---|
| AC | 84 | 63 | 34 | 38 | 39 | · | · | · |
| AL | 209 | 2.304 | 194 | 188 | 76 | · | · | 9 |
| AM | 298 | 67 | 56 | 359 | · | · | · | · |
| AP | 100 | 99 | 23 | 8 | · | 10 | · | · |
| BA | 273 | 19 | · | 91 | 52 | 18 | · | · |
| CE | 188 (2) | · | · | 44 | · | · | · | · |
| DF | 202 | 540 | 106 | 21 | · | · | · | · |
| ES | 127 | 289 (2) | 99 | 164 | 31 | · | · | · |
| GO | 846 (2) | 345 (2) | 138 | 41 | · | 13 | · | · |
| MA | 186 | · | 99 | 13 | 7 | 1 | · | · |
| MG | 184 | 8 | 193 | 130 | 7 | 27 | 8 | 5 |
| MS | 144 | · | 57 | 40 | · | 5 | 5 | · |
| MT | 1.450 (2) | 351 | 95 | 80 | · | 7 | · | 5 |
| PA | 106 | · | 160 | 268 | 47 | · | 4 | · |
| PB | 127 | 45 | 62 | 70 | · | 7 | · | 5 |
| PE | 3.056 | · | · | 32 | 8 | 6 | · | · |
| PI | 474 (2) | 67 | · | 29 | 11 | 11 | · | · |
| PR | 478 | 538 (2) | 7 | 30 | 7 | 14 | · | 10 |
| RJ | 321 | 720 (2) | 141 | 32 | 193 | 58 | 7 | · |
| RN | 590 | 2 | 198 | 61 | 22 | 13 | · | · |
| RO | 153 | · | 289 | 108 | · | 7 | 9 | · |
| RS | 288 (2) | 731 (2) | 949 (2) | 53 | 6 | 34 | 74 | · |
| SC | 353 (2) | 612 (2) | 311 (2) | 84 | 26 | · | · | · |
| SE | 61 | 1 | 92 | 41 | · | 14 | 10 | · |
| SP | 158 | · | 80 | 102 | 13 | 6 | · | · |
| TO | 170 | 30 | · | 19 | 22 | · | · | · |
| GENERICA | 31 | · | · | 16 | · | 6 | · | 5 |

AJ = AJ_APUR_DED; INF = INF_ADIC_APUR; BEN = AJ_BENEF_INCENTIVO; REC = REC_REF_OBRIGACAO; IPM = COD_ITEM_IPM; CRED = TP_UTIL_CRED_FISCAIS; RESTST = COD_MOT_REST_COMPL_ST; USIN = COD_PROD_USINAS.
## Anexo C. Avisos e higiene da carga

Tudo abaixo é **aviso**: a linha carrega como veio, com o texto em `Alerta_Carga` e no relatório de conferência, exceto as 7 de teste (Q172-5).

| Aviso | Quantas | Onde | Tratamento |
|---|---|---|---|
| Vigência de um dia (início = fim) | 1.065 nas versões mais novas (1.256 em todas as lidas) | MT 793, GO 106, RJ (informação adicional) 88, RS (informação adicional) 77, outras | Carrega com aviso (Q172-2); C4 pergunta ao contador |
| Linha de teste da fonte | 7 | RO `TESTE_ED`, `TESTE_EC`; RS011522, RS021900, RS23002106, RS25002106, RS53002113 | **Não carrega**; registro da carga com o motivo (Q172-5) |
| Texto truncado | 1 | TO, `TO450002` ("ARCELA SUJEITA…", sem a primeira letra) | Preserva e avisa |
| Aspas ou tabulação no texto | 20 | ES | Preserva e avisa |
| Espaço sobrando no texto | 838 | várias UFs | Preserva e avisa |
| Código com mais de um texto ao longo do tempo | 3.066 códigos em 89 tabelas (1.038 são o CEST, cujo texto é só um aviso) | maiores: GO e MT (ajuste da apuração), AM (receita), PR, RN, PE, RS | Chave = código + início da vigência |
| Formato de data fora de DDMMAAAA | 0 | --- | --- |
| Vigências sobrepostas ou fim anterior ao início | 0 | --- | --- |
| Arquivo reenviado idêntico | 6 (RN) e 1 (AM) | --- | Contado uma vez; os 204 recebidos viram 197 |
| UF sem nenhum arquivo | 1 (RR) | --- | O ERP avisa e pede o código (Q172-4) |
| Arquivos sem nome de coluna | 22 | ver seção 3 | Lidos pela posição |
| Terceiro bloco do arquivo de receitas de SP em UTF-8 | 1 | SP | Leitura linha a linha (UTF-8 primeiro, Windows-1252 se falhar) |

