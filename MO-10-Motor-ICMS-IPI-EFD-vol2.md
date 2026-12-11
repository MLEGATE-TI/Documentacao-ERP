# MO-10 Motor de Apuração de ICMS e IPI e EFD ICMS/IPI, volume 2: documentos 175, 176, 189, 190, 191

*Mlegate · ERP · 07/12/2026 · versão 1*

*Volume 2 de 2 do **destino MO-10** (motores nº 19 e 26). O volume 1 traz o resumo do desenho vigente, o que está no dicionário, as perguntas em aberto, as fontes e os limites. Aqui estão, **inteiros e sem alteração**, os documentos 175, 176, 189, 190, 191.*

# Origem: documento 175

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho das lacunas setoriais da EFD-ICMS/IPI (G15 a G19), sem o Bloco 1 de combustíveis — Documento 175

*Responde às suas decisões de 05/11/2026 sobre os documentos 167 e 172: as lacunas setoriais entram **todas** (Q167-2), por habilitação da empresa; as tabelas oficiais que faltam são **carregadas** (Q167-5); o Bloco 1 de combustíveis e usina (1300 a 1391) **fica para um bloco próprio** (Q167-6). **Nada entra no dicionário agora**: tudo vai no seu próximo "consolidar". A base é o Guia Prático da EFD-ICMS/IPI, versão 3.2.4 (30/07/2026), lido registro por registro.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

As lacunas G15 a G19 do documento 167 reuniam os registros da EFD-ICMS/IPI que só certos negócios escrituram: exportação, crédito de ICMS controlado fora da apuração, valores agregados por município, energia, documentos em papel, DCTA, GIAF (G15); cupom, Redução Z, Convênio 115 e resumo do SAT (G16); campos do Bloco C que faltavam (G17); bilhetes, comunicação e conhecimento em papel no Bloco D (G18); e dois cadastros (G19). Antes de desenhar, conferi cada registro contra o dicionário da revisão 31. **O documento acrescenta 28 entidades novas (235 campos)** e altera **11 existentes** (**30 campos novos**), mais **5 domínios novos** (47 valores) em `Cad_Classe_Sistema` e **13 valores** de habilitação por empresa (seção 10).

| Lacuna | Assunto | Entidades novas | Campos novos nelas |
|---|---|---|---|
| G15 | Bloco 1 sem combustíveis e usina (1100 a 1110, 1200 a 1210, 1400, 1500 a 1510, 1700 a 1710, 1800, 1960 a 1980) | 8 | 67 |
| G16 | Cupom, Redução Z, Convênio ICMS 115/03 e resumo do SAT | 8 | 75 |
| G17 | Bloco C: C105, C112, C130, C140, C165, C171, C173, C178 e C179 | 8 | 51 |
| G18 | Bilhetes de passagem, comunicação na saída e conhecimento em papel (D160 a D162, D300 a D420, D500 a D530, D695 a D697) | 4 | 42 |
| G19 | Cadastros: 0220 e H010 (só alterações) | 0 | 0 |

**Nove achados que você precisa ler.**

1. **A tabela 5.1.2 é a da CPRB, e o documento 172 a citou errado.** Você disse que ela preenche o P100 e o P110. Confirmei no documento 43: `COD_DETALHAM` é a Tabela 5.1.2 do Guia da EFD-Contribuições (detalhamento da CPRB, P110, cinco linhas) e já tem desenho. O Guia da EFD-ICMS/IPI v3.2.4 **não tem Bloco P e não tem tabela 5.1.2**. O catálogo de ajustes de benefício do validador (`AJ_BENEF_INCENTIVO`, 3.376 linhas) que o documento 172 chamou de "5.1.2" **não tem número no Guia**. A correção é só de texto (seção 9.4; Q175-7).
2. **O Bloco 1 de combustíveis e usina (1300 a 1391) ficou de fora, como você decidiu**, e com ele o que depende dele: `Mov_Nota_Fiscal_Entrada_Item_Tanque` guarda o tanque por **código** até esse bloco ser desenhado (Q175-E4). *(Atualização de 16/11/2026: o bloco foi desenhado no documento 218 e entrou na revisão 44; a entidade nasceu lá, com o tanque por referência.)*
3. **Os indicadores do registro 1010 não se guardam.** São derivados: o 1010 diz se o estabelecimento tem exportação, crédito, combustível e os demais, e isso sai de existir ou não o registro correspondente no mês. Só entra a habilitação por empresa, que decide **se o ERP gera** o registro.
4. **O ICMS da Redução Z não estava em lugar nenhum.** `Mov_Ecf_Reducao_Z_Tributo` só tem PIS e Cofins. O registro C420 (totalizadores parciais) e o C490 (analítico por CST, CFOP e alíquota) precisam de entidade. O C490 não se deriva de documentos, porque a fonte é a Redução Z, e o CST e o CFOP de cada totalizador dependem do cadastro do produto **no dia**; guardar evita reescrever a história.
5. **O C591 (FCP) já sai por derivação.** O documento 167 disse que não havia campo; havia: `Mov_Apuracao_Tributo_Item_Parcela_Icms` guarda o FCP por item. Corrijo o documento 167 (Anexo C).
6. **A identidade de `Cad_Utilidade_Classificacao_Efd` (documento 168) estava curta.** O grupo de cClass da NF3e 085 e o 087 alimentam **cinco** campos do C500 (`VL_FORN`, `VL_SERV_NT`, `VL_TERC`, `ENER_INJET`, `OUTRAS_DED`). A identidade passa a ser documento, grupo **e** campo de destino. A carga é só a da NF3e, que o Guia descreve; **a da NFGás não tem fonte** (seção 9.2).
7. **A GIAF é só de Pernambuco.** Os registros 1960, 1970, 1975 e 1980 são exclusivos de contribuintes daquele Estado (Guia, seção 3). Entram como catálogo de 36 campos, com habilitação `efd_giaf_pe`, e o valor de cada campo é informado.
8. **O registro 1400 (valores agregados por município) não é calculável pelo ERP.** O Guia traz a tabela de itens, mas **não a regra** de cada UF (de que CFOP e produto vem o valor, e se o município conta pela origem ou pelo destino). O valor é informado, com um campo que reserva o cálculo para quando o contador trouxer a regra (Q175-C1).
9. **A tabela 4.4.6 (totalizadores da Redução Z, 21 padrões de código) passa a ser carregada**, no catálogo de códigos estaduais do documento 172 (`Cad_Efd_Codigo_Estadual`, sem UF). A decisão antiga do documento 43 ("legado, reavaliar se o desenho passar a gerar C300 a C495") fica revogada: o desenho passa a gerar o C420. O catálogo vai de 1.226 para **1.247 linhas** (seção 9.1).

## 2. Regras que segui

Valem as dos documentos 156 a 172 (parâmetro com vigência e fim em 31/12/9999; sem valor padrão escondido; carga provisória com `Situacao_Dado = provisorio` e `ID_Instancia_Aprovacao` até o contador validar; o ERP avisa e nunca bloqueia; nomes em português com sublinhado; mestre só onde outra tabela aponta para a versão aplicada; lado comprador só quando há cliente, D-N68). Específicas deste documento:

1. **O ERP só registra.** O que se deriva de notas, apurações e inventários não se grava: o 1105 e o 1110 saem do item da nota de exportação, o 1500 da nota de saída de energia, o C591 do FCP do item, o H005 da soma dos itens do inventário, o 1010 dos registros do mês. **Grava-se o que uma mudança futura reescreveria** (o C490, o C420, o 1800) **e o que não tem outra fonte** (o 1400 e a GIAF, o 1700).
2. **O dado entra "tal como emitido".** Os valores de IRRF e previdência do C130, a fatura do C140 e o documento de arrecadação do C112 são os que o documento traz; o ERP não os recalcula.
3. **Habilitação por empresa, sem padrão escondido.** Cada conjunto de registros só é gerado para a empresa que o tem em `Cad_Empresa_Modulo_Opcional` (domínio `modulo_fiscal_opcional`, seção 10). Quem não habilita nada não gera nenhum.
4. **Pai genérico quando a regra vale em entrada e saída** (`Origem_Tipo` mais `ID_Nota`), como em `Mov_Nota_Observacao_Lancamento`.
5. **Extensão 1:1 quando o dado é só de um tipo de nota** (C130, C165, C179) e **filho 1:N quando se repete** (C171, C173, C112).
6. **Uma leitura minha é sempre dita como minha** e vai ao contador.

## 3. G15: Bloco 1 sem combustíveis e usina

### 3.1 O que o texto pede e o que o dicionário já tinha

O Guia (Bloco 1) lista os registros abaixo. A coluna da direita diz o que já existe e o que falta; o detalhe de cada registro está no Anexo B.

| Registro | O que é | Já existia | O que falta |
|---|---|---|---|
| 1100, 1105, 1110 | Exportação: declaração, nota e nota de origem (exportação indireta) | `Mov_Nota_Fiscal_Saida_Item_Exportacao` (chave, RE, data de embarque) e o evento de averbação da DU-E | A declaração em si (`IND_DOC`, `DT_DE`, `DT_RE`, `CHC_EMB`, `DT_CHC`, `TP_CHC`, país) e o vínculo da nota à declaração; a nota de origem sem chave (modelos 01, 1B e 04) |
| 1200, 1210 | Controle de créditos de ICMS fora da apuração | `Mov_Credito_Fiscal` e `Mov_Credito_Fiscal_Aplicacao` (saldo, apropriação, aplicação) | O código da tabela 5.1.1 do crédito, o código do tipo de utilização (tabela 5.5), o documento da baixa, `CRED_RECEB` |
| 1400 | Valores agregados por município (índice de participação) | Nada | A entidade inteira; a tabela de itens (5.9.1 e 5.9.2) já está na carga do documento 172 |
| 1500, 1510 | Energia elétrica na saída interestadual | A nota de saída (modelo 06) e o item | `IND_REC` (receita própria ou de terceiros) e o participante por item |
| 1700, 1710 | Documentos fiscais em papel utilizados e cancelados | `Cad_Serie_Documento_Fiscal` (série e numeração) | A faixa mensal, o tipo de dispositivo e o número da autorização |
| 1800 | DCTA (transporte aéreo) | Nada | O demonstrativo (quatro entradas; o resto é cálculo) |
| 1960, 1970, 1975, 1980 | GIAF 1, 3 e 4 (só Pernambuco) | Nada | O catálogo de campos e o valor de cada um |

**Como ficam as ligações.** A nota de exportação (`Mov_Nota_Fiscal_Saida_Item_Exportacao`) passa a apontar para `Mov_Exportacao_Declaracao`; por ela o 1105 (nota por declaração) e o 1110 (nota de origem) saem **por derivação**, sem entidade própria. Na exportação indireta o item aponta a nota de origem recebida com fim específico (`ID_Nota_Fiscal_Entrada`), o que cobre as notas sem chave, onde `Chave_Nota_Exportacao` não existe.

### 3.2 Entidade nova: `Mov_Exportacao_Declaracao`

A declaração de exportação concluída no mês, uma linha por registro de exportação (RE) quando há mais de um para a mesma declaração (registro 1100). A nota de saída de exportação liga-se a ela pelo item (`Mov_Nota_Fiscal_Saida_Item_Exportacao.ID_Exportacao_Declaracao`); com isso o 1105 e o 1110 saem por derivação, sem entidade própria. Só existe para quem exporta (habilitação `efd_exportacao_1100`).

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 15.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Exportacao_Declaracao` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento efetivo exportador, direto ou indireto. |
| `Competencia` | competência | O mês em que a exportação se concluiu, e em que o 1100 sai (o Guia manda preencher "no mês em que se concluir a exportação"). |
| `Tipo_Documento` | enumeração {declaracao_exportacao, declaracao_simplificada, declaracao_unica} | IND_DOC 0, 1 e 2 (DE, DSE e DU-E). |
| `Numero_Declaracao` | código (até 14) | NRO_DE. A DU-E tem 14 posições; já existe em `Mov_Dfe_Evento_Item.Numero_Due` quando o evento de averbação 790700 foi recebido. |
| `Data_Declaracao` | data | DT_DE. |
| `Natureza_Exportacao` | enumeração {direta, indireta} | NAT_EXP 0 e 1. Na indireta o item da nota traz a nota de origem (1110). |
| `Numero_Registro_Exportacao` | código (até 12), opcional | NRO_RE: obrigatório quando o tipo é declaração de exportação (IND_DOC 0). |
| `Data_Registro_Exportacao` | data, opcional | DT_RE. |
| `Numero_Conhecimento_Embarque` | código (até 18), opcional | CHC_EMB. |
| `Data_Conhecimento_Embarque` | data, opcional | DT_CHC. |
| `Data_Averbacao` | data | DT_AVB. Quando o evento 790700 existe (`Mov_Dfe_Evento_Item.Data_Hora_Averbacao`), a data é copiada dele e o usuário confirma. |
| `ID_Tipo_Conhecimento_Embarque` | referência (Cad_Classe_Sistema, domínio = tipo_conhecimento_embarque) | TP_CHC: AWB, MAWB, HAWB, BL, CRT e os demais 22 códigos do Guia. |
| `ID_Pais_Destino` | referência (Cad_Pais) | PAIS: país de destino da mercadoria, pela tabela do Siscomex (`Cad_Pais`). |
| `ID_Dfe_Evento_Item` | referência (Mov_Dfe_Evento_Item), opcional | O evento de averbação de onde vieram a DU-E e a data, quando existe. |

### 3.3 Entidade nova: `Mov_Valor_Agregado_Municipio`

O valor mensal por município e por item do índice de participação dos municípios (registro 1400), exigido só pela UF que o pede. A tabela de itens (5.9.1 e 5.9.2) é o catálogo `Cad_Efd_Codigo_Estadual` (`cod_item_ipm`, 568 linhas do documento 172); a regra de cálculo de cada UF (de qual CFOP e produto vem o valor, e qual município conta, origem ou destino) **não está no Guia**, então o valor é informado e não calculado (Q175-C1).

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 8.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Valor_Agregado_Municipio` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento declarante, ou com inscrição de substituto tributário na UF. |
| `Competencia` | competência | O mês. |
| `ID_Efd_Codigo_Estadual` | referência (Cad_Efd_Codigo_Estadual), opcional | COD_ITEM_IPM quando é código da tabela 5.9.1 (ou 5.9.2, no ST). Exatamente um entre este campo e `ID_Produto_Servico`. |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico), opcional | COD_ITEM_IPM quando é o código do item do registro 0200. |
| `ID_Municipio` | referência (Cad_Municipio) | MUN: município de origem ou destino, conforme a regra da UF. |
| `Valor_Agregado` | número | VALOR: valor mensal do município. |
| `Origem_Valor` | enumeração {informado, calculado_pelo_erp} | `informado` hoje. `calculado_pelo_erp` fica reservado para quando o contador trouxer a regra da UF (Q175-C1). |

### 3.4 Entidade nova: `Mov_Documento_Dispositivo_Utilizado`

A faixa de dispositivos autorizados e utilizados na emissão de documentos fiscais em papel no mês (registro 1700), exigida só pela UF que controla a utilização (a UF diz). O número da autorização de impressão (NUM_AUT, até 60 posições) e o tipo do dispositivo não estão em `Cad_Serie_Documento_Fiscal`, que só guarda série e numeração.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 9.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Documento_Dispositivo_Utilizado` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento. |
| `Competencia` | competência | O mês da EFD. |
| `ID_Serie_Documento_Fiscal` | referência (Cad_Serie_Documento_Fiscal) | COD_MOD e SER saem da série. |
| `Subserie` | código (até 3), opcional | SUB do dispositivo autorizado. |
| `ID_Tipo_Dispositivo` | referência (Cad_Classe_Sistema, domínio = tipo_dispositivo_documento_fiscal) | COD_DISP 00 a 05: formulário de segurança (impressor autônomo), FS-DA, formulário de segurança da NF-e, formulário contínuo, blocos e jogos soltos. |
| `Numero_Inicial` | número | NUM_DOC_INI: primeiro número utilizado (12 posições). |
| `Numero_Final` | número | NUM_DOC_FIN: último número utilizado. |
| `Numero_Autorizacao` | código (até 60) | NUM_AUT: número da autorização do dispositivo. |

### 3.5 Entidade nova: `Mov_Documento_Dispositivo_Cancelado`

A faixa cancelada ou inutilizada dentro da faixa utilizada (registro 1710). Os documentos eletrônicos inutilizados ficam em `Mov_Dfe_Inutilizacao`; esta entidade é só para o papel.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 4.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Documento_Dispositivo_Cancelado` | identificador | --- |
| `ID_Documento_Dispositivo_Utilizado` | referência (Mov_Documento_Dispositivo_Utilizado) | A faixa utilizada (1700) que contém a faixa cancelada. |
| `Numero_Inicial` | número | NUM_DOC_INI do 1710. |
| `Numero_Final` | número | NUM_DOC_FIN do 1710. |

### 3.6 Entidade nova: `Mov_Dcta_Apuracao`

O demonstrativo de crédito do ICMS sobre o transporte aéreo (DCTA, registro 1800), um por estabelecimento e mês. Guarda só as **quatro entradas**; o faturamento, o índice de rateio, o crédito e a base apurados e a diferença são cálculo do Motor. A diferença (VL_DIF) vira o estorno de crédito da apuração, ligado em `ID_Apuracao_Ajuste`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 8.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Dcta_Apuracao` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | A empresa de transporte aéreo. |
| `Competencia` | competência | O mês. |
| `Valor_Prestacao_Carga_Tributada` | número | VL_CARGA: valor das prestações de carga (tributado). |
| `Valor_Prestacao_Passageiro_Nao_Tributada` | número | VL_PASS: valor das prestações de passageiros e cargas (não tributado). |
| `Valor_Creditos_Icms` | número | VL_ICMS_ANT: total dos créditos do ICMS. |
| `Valor_Base_Calculo_Icms` | número | VL_BC_ICMS: valor da base de cálculo do ICMS. |
| `ID_Apuracao_Ajuste` | referência (Mov_Apuracao_Ajuste), opcional | O ajuste de estorno de crédito (E111) que recebe a diferença VL_DIF. Vazio até o Motor gerá-lo. |

### 3.7 Entidade nova: `Cad_Efd_Giaf_Campo`

O catálogo dos campos das GIAF 1, 3 e 4 (registros 1960, 1970, 1975 e 1980), **exclusivos de contribuintes de Pernambuco** (Guia, seção 3). Os campos são numerados `G1_01` a `G4_12`, com descrição e sem fórmula no Guia; por isso entram como catálogo com vigência, e o valor de cada um é informado. Carga provisória do Guia (Anexo A.1).

*Tipo: catálogo com vigência (carga provisória). Mestre: sim. Vigência: sim. Campos: 13.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Efd_Giaf_Campo` | identificador | --- |
| `ID_Efd_Giaf_Campo_Versao` | identificador da versão | Chave primária da versão (tabela física Cad_Efd_Giaf_Campo_Versao). |
| `Modelo_Giaf` | enumeração {giaf_1_industria, giaf_3_importacao, giaf_4_central_distribuicao} --- identidade | GIAF 1 (1960), GIAF 3 (1970 e 1975) ou GIAF 4 (1980). |
| `Codigo_Campo` | código (até 6) --- identidade | G1_01, G3_T, G4_12 etc., como no Guia. |
| `Descricao` | texto | Como no Guia. |
| `Tipo_Valor` | enumeração {valor, percentual} | `percentual` nos campos que o Guia chama de percentual (G1_01, G3_04, G4_01 e G4_04). |
| `Registro_Efd` | enumeração {r1960, r1970, r1975, r1980} | O registro que traz o campo; o G3_10 a G3_12 saem no 1975, por alíquota. |
| `Ordem` | número | A posição do campo no registro. |
| `Situacao_Dado` | enumeração {provisorio, validado} | A carga sai provisória até o contador validar. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A validação do contador (área validacao_dado_legal). |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale. |
| `Vigencia_Fim` | data | Último dia em que esta versão vale (inclusive). 31/12/9999 quando o fim é indefinido. |
| `Motivo_Vigencia` | texto, opcional | Por que esta versão foi criada. |

### 3.8 Entidade nova: `Mov_Efd_Giaf_Apuracao`

Uma GIAF do mês por estabelecimento, modelo e indicador de sub-apuração por tipo de benefício (IND_AP, tabela 4.7.1): é o cabeçalho de 1960, 1970 e 1980. Habilitação `efd_giaf_pe`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 5.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Efd_Giaf_Apuracao` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) --- identidade | O estabelecimento de Pernambuco. |
| `Competencia` | competência --- identidade | O mês. |
| `Modelo_Giaf` | enumeração {giaf_1_industria, giaf_3_importacao, giaf_4_central_distribuicao} --- identidade | Qual GIAF. |
| `ID_Efd_Codigo_Estadual` | referência (Cad_Efd_Codigo_Estadual) --- identidade | IND_AP: a linha de `ind_subap` (49 linhas de PE, documento 172) que o Guia chama de tabela 4.7.1. |

### 3.9 Entidade nova: `Mov_Efd_Giaf_Valor`

O valor de cada campo da GIAF. No 1975 há uma linha por alíquota das importações-base (até quatro), com os campos G3_10 a G3_12.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 5.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Efd_Giaf_Valor` | identificador | --- |
| `ID_Efd_Giaf_Apuracao` | referência (Mov_Efd_Giaf_Apuracao) --- identidade | A GIAF. |
| `ID_Efd_Giaf_Campo` | referência (Cad_Efd_Giaf_Campo) --- identidade | O campo. |
| `Aliquota_Importacao_Base` | número, opcional --- identidade | ALIQ_IMP_BASE do 1975. Obrigatório nos campos G3_10 a G3_12; vazio nos demais. |
| `Valor` | número | O valor informado, ou o percentual quando `Tipo_Valor` é `percentual`. |

As alterações em entidades existentes que servem ao G15 (`Mov_Nota_Fiscal_Saida_Item_Exportacao`, `Mov_Credito_Fiscal`, `Mov_Credito_Fiscal_Aplicacao` e o item de saída, para o 1510) estão na seção 8.

## 4. G16: cupom, Redução Z, Convênio ICMS 115/03 e resumo do SAT

### 4.1 O que o texto pede e o que o dicionário já tinha

O dicionário tem a Redução Z (`Mov_Ecf_Reducao_Z`), o equipamento (`Cad_Equipamento_Fiscal`) e o PIS e a Cofins por totalizador, mas **o ICMS e o ISSQN da Redução Z não estavam em lugar nenhum**. Cada totalizador parcial do C420 tem um código da tabela 4.4.6 (por exemplo, `T1800` é a carga tributária efetiva de 18,00%, e `02T1800` é o totalizador de número 02 com a mesma carga). O Guia manda conferir que o valor acumulado do totalizador é a soma dos valores de operação do C490; o ERP **avisa** quando a conta não fecha.

| Registro | O que é | Onde fica |
|---|---|---|
| C420 | Totalizadores parciais da Redução Z | `Mov_Ecf_Reducao_Z_Totalizador` (nova) |
| C425 | Resumo de itens do movimento diário | `Mov_Ecf_Reducao_Z_Totalizador_Item` (nova) |
| C460, C465, C470 | Cupom fiscal emitido por ECF, número do contador e itens | `Mov_Nota_Fiscal_Saida` (modelos 02, 2D e 60) com `ID_Reducao_Z`, `Numero_Contador_Cupom_Fiscal` e, no item, `Quantidade_Cancelada` (seção 8) |
| C490 | Analítico do movimento diário (CST, CFOP, alíquota) | `Mov_Ecf_Reducao_Z_Analitico` (nova) |
| C591 | FCP por item (NF3e e NFGás) | **Derivado** do FCP do item, em `Mov_Apuracao_Tributo_Item_Parcela_Icms` |
| C700, C790, C791, D695 a D697 | Arquivo mestre do Convênio 115/03 | `Mov_Convenio115_Consolidacao`, `_Analitico` e `_Uf` (novas) |
| C895, C897 | Observação e ajuste do resumo diário do SAT | `Mov_Sat_Resumo_Observacao` e `Mov_Sat_Resumo_Ajuste` (novas) |

**Nota modelo 02 (C300 a C395).** O C350 e o C370 (nota individual e itens) já saem de `Mov_Nota_Fiscal_Saida`; o C300 (resumo diário) é derivado delas. **Falta decidir o caso em que só existe o resumo consolidado, sem as notas individuais**, que é o padrão do Convênio 115 (Q175-E1): se existir, cria-se uma consolidação igual à seção 4.5.

### 4.2 Entidade nova: `Mov_Ecf_Reducao_Z_Totalizador`

Os totalizadores parciais da Redução Z (registro C420, e D365 no ECF de bilhete): o ICMS e o ISSQN da Redução Z não estavam em lugar nenhum (`Mov_Ecf_Reducao_Z_Tributo` só tem PIS e Cofins). O código é do padrão da tabela 4.4.6 (Tnnnn, xxTnnnn, Fn, In, Nn, Snnnn, DT, AT, CAN-T e os demais), e o "nnnn" é a carga tributária efetiva em duas casas.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 7.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Reducao_Z_Totalizador` | identificador | --- |
| `ID_Reducao_Z` | referência (Mov_Ecf_Reducao_Z) | A Redução Z do equipamento (de mercadoria ou de bilhete). |
| `ID_Efd_Codigo_Estadual` | referência (Cad_Efd_Codigo_Estadual) | O padrão da tabela 4.4.6 (`tot_parc_redz`, 21 linhas) a que o código obedece. |
| `Codigo_Totalizador` | código (até 7) | COD_TOT_PAR como o equipamento o grava (T1800, 02T1800, F1, I1, S0500, OPNF, DT...). O Motor confere o código contra o padrão e avisa quando não confere. |
| `Numero_Totalizador` | número, opcional | NR_TOT: o número do totalizador quando há mais de um para a mesma situação tributária ou alíquota. |
| `Descricao_Situacao_Tributaria` | texto, opcional | DESCR_NR_TOT: descrição da situação tributária do totalizador. |
| `Valor_Acumulado` | número | VLR_ACUM_TOT: valor acumulado no totalizador, relativo à Redução Z. |

### 4.3 Entidade nova: `Mov_Ecf_Reducao_Z_Totalizador_Item`

O resumo de itens do movimento diário (registro C425): o item, a quantidade e o valor por totalizador. É obrigatório quando o totalizador é Tnnnn, xxTnnnn, Fn, In ou Nn, e não se informa para OPNF nem para cancelamentos (Guia, C425); o item não repete dentro do mesmo totalizador. O PIS e a Cofins do item continuam em `Mov_Ecf_Reducao_Z_Tributo`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 6.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Reducao_Z_Totalizador_Item` | identificador | --- |
| `ID_Reducao_Z_Totalizador` | referência (Mov_Ecf_Reducao_Z_Totalizador) --- identidade | O totalizador (C420) a que o item pertence. |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico) --- identidade | COD_ITEM. |
| `Quantidade` | número | QTD: quantidade acumulada do item. Só existia `Quantidade_Base_Calculo`, que é outra coisa. |
| `ID_Unidade_Medida` | referência (Cad_Unidade_Medida) | UNID. |
| `Valor_Item` | número | VL_ITEM: valor acumulado do item. |

### 4.4 Entidade nova: `Mov_Ecf_Reducao_Z_Analitico`

O registro analítico do movimento diário por CST, CFOP e alíquota (C490, e D390 no ECF de bilhete). Não se deriva de documentos: a fonte é a Redução Z, que totaliza por situação tributária, e o CST e o CFOP que classificam cada totalizador dependem do cadastro do produto **no dia**; guardar evita reescrever a história quando o cadastro muda (regra da seção 2).

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 12.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Reducao_Z_Analitico` | identificador | --- |
| `ID_Reducao_Z` | referência (Mov_Ecf_Reducao_Z) | A Redução Z. |
| `ID_Cst` | referência (Cad_Cst) | CST_ICMS. |
| `ID_CFOP` | referência (Cad_CFOP) | CFOP. |
| `Aliquota_Icms` | número, opcional | ALIQ_ICMS. |
| `Valor_Operacao` | número | VL_OPR: valor da operação na combinação. |
| `Base_Calculo_Icms` | número | VL_BC_ICMS. |
| `Valor_Icms` | número | VL_ICMS. |
| `Base_Calculo_Iss` | número, opcional | VL_BC_ISSQN: só no D390 (ECF de bilhete). |
| `Aliquota_Iss` | número, opcional | ALIQ_ISSQN: só no D390. |
| `Valor_Iss` | número, opcional | VL_ISSQN: só no D390. |
| `ID_Observacao_Lancamento` | referência (Cad_Observacao_Lancamento_Fiscal), opcional | COD_OBS da combinação (tabela 0460). |

### 4.5 Entidade nova: `Mov_Convenio115_Consolidacao`

A consolidação do arquivo mestre do Convênio ICMS 115/03 por série e faixa de ordem: energia, gás e NF3e (C700, modelos 06, 28 e 66) e comunicação e telecomunicação (D695, modelos 21 e 22). Só o prestador sujeito ao convênio a escritura (habilitação `efd_convenio_115`); as notas individuais **não** ficam na EFD, só o mestre.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 11.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Convenio115_Consolidacao` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento prestador. |
| `Competencia` | competência | O mês da EFD em que o arquivo mestre é escriturado. |
| `ID_Modelo_Documento` | referência (Cad_Modelo_Documento_Fiscal) | COD_MOD: 06, 28 ou 66 (C700); 21 ou 22 (D695). O modelo decide o registro. |
| `Serie` | código (até 4), opcional | SER. |
| `Numero_Ordem_Inicial` | número | NRO_ORD_INI. |
| `Numero_Ordem_Final` | número | NRO_ORD_FIN. |
| `Data_Emissao_Inicial` | data | DT_DOC_INI. |
| `Data_Emissao_Final` | data | DT_DOC_FIN. |
| `Nome_Arquivo_Mestre` | código (até 33), opcional | NOM_MEST: nome do arquivo mestre de documento fiscal. |
| `Chave_Codificacao_Digital` | código (até 32), opcional | CHV_COD_DIG: chave de codificação digital do arquivo mestre (hash de 32 posições). Não é a `Hash_Convenio_115` da nota referenciada. |

### 4.6 Entidade nova: `Mov_Convenio115_Consolidacao_Analitico`

O registro analítico da consolidação (C790 e D696) por CST, CFOP e alíquota. Guardado porque as notas do mestre não estão no ERP: não há de onde derivar.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 14.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Convenio115_Consolidacao_Analitico` | identificador | --- |
| `ID_Convenio115_Consolidacao` | referência (Mov_Convenio115_Consolidacao) | A consolidação. |
| `ID_Cst` | referência (Cad_Cst) | CST_ICMS. |
| `ID_CFOP` | referência (Cad_CFOP) | CFOP. |
| `Aliquota_Icms` | número, opcional | ALIQ_ICMS. |
| `Valor_Operacao` | número | VL_OPR. |
| `Base_Calculo_Icms` | número | VL_BC_ICMS. |
| `Valor_Icms` | número | VL_ICMS. |
| `Base_Calculo_Icms_St` | número, opcional | VL_BC_ICMS_ST: só no C790. |
| `Valor_Icms_St` | número, opcional | VL_ICMS_ST: só no C790. |
| `Base_Calculo_Icms_Outras_Ufs` | número, opcional | VL_BC_ICMS_UF: só no D696. |
| `Valor_Icms_Outras_Ufs` | número, opcional | VL_ICMS_UF: só no D696. |
| `Valor_Reducao_Base_Calculo` | número | VL_RED_BC. |
| `ID_Observacao_Lancamento` | referência (Cad_Observacao_Lancamento_Fiscal), opcional | COD_OBS. |

### 4.7 Entidade nova: `Mov_Convenio115_Consolidacao_Uf`

Os valores por UF da consolidação: ICMS ST por UF nas energias e na NF3e (C791) e ICMS de outras UFs na TV por assinatura via satélite, serviço não medido (D697, Convênio ICMS 52/05).

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 7.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Convenio115_Consolidacao_Uf` | identificador | --- |
| `ID_Convenio115_Consolidacao` | referência (Mov_Convenio115_Consolidacao) | A consolidação. |
| `ID_Estado` | referência (Cad_Estado) | UF. |
| `Base_Calculo_Icms` | número, opcional | VL_BC_ICMS do D697. |
| `Valor_Icms` | número, opcional | VL_ICMS do D697. |
| `Base_Calculo_Icms_St` | número, opcional | VL_BC_ICMS_ST do C791. |
| `Valor_Icms_St` | número, opcional | VL_ICMS_ST do C791. |

### 4.8 Entidade nova: `Mov_Sat_Resumo_Observacao`

A observação do lançamento do resumo diário do CF-e-SAT por equipamento (registro C895, filho do C890). O C890 é derivado das notas; a observação não pode ficar na nota porque pertence à combinação de equipamento, dia, CST, CFOP e alíquota.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 8.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Sat_Resumo_Observacao` | identificador | --- |
| `ID_Equipamento_Fiscal` | referência (Cad_Equipamento_Fiscal) | O SAT. |
| `Data_Movimento` | data | O dia do resumo. |
| `ID_Cst` | referência (Cad_Cst) | CST da linha do C890. |
| `ID_CFOP` | referência (Cad_CFOP) | CFOP da linha. |
| `Aliquota_Icms` | número, opcional | Alíquota da linha. |
| `ID_Observacao_Lancamento` | referência (Cad_Observacao_Lancamento_Fiscal) | COD_OBS. |
| `Texto_Complementar` | texto, opcional | TXT_COMPL. |

### 4.9 Entidade nova: `Mov_Sat_Resumo_Ajuste`

O ajuste que vem da observação do resumo diário do SAT (registro C897). Mesmos campos de `Mov_Nota_Ajuste_Documento`, com o item pelo produto, porque o resumo não tem item de nota. O valor soma direto na apuração (E110 ou sub-apuração) pelas mesmas regras do C197.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 10.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Sat_Resumo_Ajuste` | identificador | --- |
| `ID_Sat_Resumo_Observacao` | referência (Mov_Sat_Resumo_Observacao) | A observação (C895) a que o ajuste pertence. |
| `ID_Codigo_Ajuste` | referência (Cad_Icms_Codigo_Ajuste) | COD_AJ: código da tabela 5.3 da UF. |
| `Descricao_Complementar` | texto, opcional | DESCR_COMPL_AJ. |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico), opcional | COD_ITEM. |
| `Base_Calculo_Icms` | número, opcional | VL_BC_ICMS. |
| `Aliquota_Icms` | número, opcional | ALIQ_ICMS. |
| `Valor_Icms` | número, opcional | VL_ICMS: soma direto na apuração quando o ajuste não é só informativo. |
| `Valor_Outros` | número, opcional | VL_OUTROS. |
| `ID_Subapuracao` | referência (Mov_Apuracao_Icms_Subapuracao), opcional | A sub-apuração que recebe o valor quando o quarto caractere do código é 3 a 8. |

## 5. G17: campos do Bloco C que faltavam

### 5.1 O que o texto pede e o que o dicionário já tinha

| Registro | O que é | Onde fica |
|---|---|---|
| C105 | UF do recolhimento do ICMS ST, quando difere da do destinatário | `Mov_Nota_Fiscal_Icms_St_Uf_Recolhimento` (nova) |
| C112 | Documento de arrecadação citado na nota | `Mov_Nota_Fiscal_Documento_Arrecadacao` (nova) |
| C130 | Serviço sem ICMS, IRRF e previdência destacados | `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms` (nova); o ISSQN sai da apuração do item |
| C140, C141 | Fatura comercial e vencimentos | `Mov_Nota_Fiscal_Fatura_Comercial` (nova); os vencimentos já saem de `Mov_Titulo` |
| C165 | Transporte da nota de combustível | `Mov_Nota_Fiscal_Saida_Combustivel_Transporte` (nova) |
| C171 | Armazenamento por tanque na entrada | `Mov_Nota_Fiscal_Entrada_Item_Tanque` (nova) |
| C173 | Medicamento: lote, tipo de base e tipo de produto | `Mov_Nota_Fiscal_Entrada_Item_Lote` (nova) e `IND_MED` e `TP_PROD` no item (seção 8); na saída o lote já existe |
| C178 | Classe de enquadramento do IPI | `ID_Classe_Enquadramento_Ipi` no item de saída (seção 8) |
| C179 | Informações complementares do ICMS ST do item | `Mov_Nota_Fiscal_Saida_Item_St_Informacao` (nova) |

### 5.2 Entidade nova: `Mov_Nota_Fiscal_Documento_Arrecadacao`

O documento de arrecadação citado nas informações complementares da nota (registro C112): guia estadual ou GNRE. Obrigatório quando a nota cita a guia. É referência da nota; **não** substitui a guia do módulo de obrigações, a que se liga quando ela está no ERP.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 11.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Documento_Arrecadacao` | identificador | --- |
| `Origem_Tipo` | enumeração {nota_fiscal_entrada, nota_fiscal_saida} | Direção da nota: o C112 vale em entrada e em saída. |
| `ID_Nota` | referência genérica | A nota de entrada ou de saída, conforme `Origem_Tipo`. |
| `Tipo_Documento_Arrecadacao` | enumeração {estadual, gnre} | COD_DA 0 e 1. |
| `ID_Estado` | referência (Cad_Estado) | UF: a unidade federada beneficiária do recolhimento. |
| `Numero_Documento_Arrecadacao` | código (até 60), opcional | NUM_DA. |
| `Codigo_Autenticacao_Bancaria` | código (até 60), opcional | COD_AUT: código completo da autenticação bancária. |
| `Valor_Documento` | número | VL_DA: valor total do documento (principal, atualização monetária, juros e multa). |
| `Data_Vencimento` | data | DT_VCTO. |
| `Data_Pagamento` | data | DT_PGTO; no ICMS antecipado a recolher, a data do vencimento (regra do Guia). |
| `ID_Apuracao_Obrigacao_Recolher` | referência (Mov_Apuracao_Obrigacao_Recolher), opcional | A guia do módulo de obrigações, quando existe. |

### 5.3 Entidade nova: `Mov_Nota_Fiscal_Fatura_Comercial`

A fatura comercial das notas modelo 01 e 1A (registro C140): o tipo e o número do título de crédito. A quantidade de parcelas e o valor total saem de `Mov_Titulo` (um título por parcela) e o emitente do título sai da nota; os vencimentos (C141) já saem de `Mov_Titulo`. Não é `Mov_Nota_Fiscal_Entrada_Fatura`, que é da NFCom e da NFAg.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 6.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Fatura_Comercial` | identificador | --- |
| `Origem_Tipo` | enumeração {nota_fiscal_entrada, nota_fiscal_saida} | Direção da nota. |
| `ID_Nota` | referência genérica | A nota, conforme `Origem_Tipo`. |
| `Tipo_Titulo_Credito` | enumeração {duplicata, cheque, promissoria, recibo, outros} | IND_TIT 00, 01, 02, 03 e 99. Havendo mais de um tipo de título na fatura, `outros`. |
| `Descricao_Titulo` | texto, opcional | DESC_TIT: obrigatório quando `outros`, com os números e os valores de cada título. |
| `Numero_Titulo` | código (até 60) | NUM_TIT: número ou código identificador do título. |

### 5.4 Entidade nova: `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms`

O serviço sem ICMS e as retenções destacadas na nota de saída (registro C130): o ISSQN sai da apuração do ISS do item (`Mov_Apuracao_Tributo_Item`, imposto ISS); o IRRF e a previdência, **como estão destacados no documento**, não existiam (o ERP guarda a retenção na baixa do título, não o destaque da nota). Valores como emitidos, nunca recalculados.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 7.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Saida_Servico_Nao_Icms` | identificador | --- |
| `ID_Nota` | referência (Mov_Nota_Fiscal_Saida) --- identidade | A nota de saída (1:1, opcional). |
| `Valor_Servico_Nao_Tributado_Icms` | número, opcional | VL_SERV_NT: valor dos serviços sob não incidência ou não tributados pelo ICMS. |
| `Base_Calculo_Irrf` | número, opcional | VL_BC_IRRF. |
| `Valor_Irrf` | número, opcional | VL_IRRF. |
| `Base_Calculo_Previdencia` | número, opcional | VL_BC_PREV. |
| `Valor_Previdencia` | número, opcional | VL_PREV. |

### 5.5 Entidade nova: `Mov_Nota_Fiscal_Saida_Combustivel_Transporte`

Os dados de transporte da nota de combustível (registro C165): passe fiscal, temperatura e motorista. A placa, a UF da placa, o transportador, a hora, os volumes e os pesos já existem na nota; o código de autorização (COD_AUT) é o `Combustivel_Codigo_Codif` do item. Habilitação `efd_combustivel_c165`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 6.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Saida_Combustivel_Transporte` | identificador | --- |
| `ID_Nota` | referência (Mov_Nota_Fiscal_Saida) --- identidade | A nota de saída (1:1, opcional). |
| `Numero_Passe_Fiscal` | código (até 30), opcional | NR_PASSE. |
| `Temperatura_Celsius` | número, opcional | TEMPER: temperatura em graus Celsius usada para o cálculo do volume (uma casa decimal). Não é a `Combustivel_Quantidade_Temperatura_Ambiente` (qTemp), que é uma quantidade. |
| `Nome_Motorista` | texto (até 60), opcional | NOM_MOT. |
| `Cpf_Motorista` | código (11), opcional | CPF do motorista. |

### 5.6 Entidade nova: `Mov_Nota_Fiscal_Entrada_Item_Tanque`

O armazenamento do combustível recebido por tanque (registro C171, exigência do livro de movimentação de combustíveis, Ajuste SINIEF 01/92): o item recebido pode ir a vários tanques. O tanque é por ora um código; vira referência quando o Bloco 1 de combustíveis for desenhado (Q167-6). **Atualização de 16/11/2026 (revisão 44):** esta entidade nasceu no documento 218 (seção 6.4), já com o tanque por referência a `Cad_Lmc_Tanque` (Q175-E4 e D-N482); o desenho desta seção, com o tanque por código, nunca entrou no dicionário e fica como histórico.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 4.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Entrada_Item_Tanque` | identificador | --- |
| `ID_Item_Entrada` | referência (Mov_Nota_Fiscal_Entrada_Item) --- identidade | O item de combustível recebido. |
| `Numero_Tanque` | código (até 3) --- identidade | NUM_TANQUE. |
| `Quantidade_Armazenada` | número | QTDE: quantidade ou volume armazenado no tanque. |

### 5.7 Entidade nova: `Mov_Nota_Fiscal_Entrada_Item_Lote`

O lote do item recebido (para o C173 de medicamentos na entrada: lote, quantidade, fabricação e validade). A saída já tem `Mov_Nota_Fiscal_Saida_Item_Lote`; a entrada só tinha o lote no movimento de estoque. Fabricação e validade saem de `Cad_Lote_Produto`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 4.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Entrada_Item_Lote` | identificador | --- |
| `ID_Item_Entrada` | referência (Mov_Nota_Fiscal_Entrada_Item) | O item recebido. |
| `ID_Lote` | referência (Cad_Lote_Produto) | O lote: LOTE_MED, DT_FAB e DT_VAL. |
| `Quantidade_Lote` | número | QTD_ITEM: quantidade do item no lote. |

### 5.8 Entidade nova: `Mov_Nota_Fiscal_Saida_Item_St_Informacao`

As informações complementares do ICMS ST do item da nota de saída (registro C179): base na origem e no destino, repasse ou dedução, complemento, e a retenção em remessa por substituído. Só existiam a base e o valor retido da operação própria.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 7.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Saida_Item_St_Informacao` | identificador | --- |
| `ID_Item` | referência (Mov_Nota_Fiscal_Saida_Item) --- identidade | O item de saída (1:1, opcional). |
| `Base_Calculo_St_Origem_Destino` | número | BC_ST_ORIG_DEST: base de cálculo do ICMS ST na origem ou no destino, nas operações interestaduais. |
| `Valor_Icms_St_Repasse_Deducao` | número | ICMS_ST_REP: valor do ICMS ST a repassar ou deduzir. |
| `Valor_Icms_St_Complemento` | número, opcional | ICMS_ST_COMPL: valor do ICMS ST a complementar à UF. |
| `Base_Calculo_Retencao_Remessa` | número, opcional | BC_RET: base de retenção em remessa. |
| `Valor_Icms_Retido_Remessa` | número, opcional | ICMS_RET: parcela do imposto retido em remessa promovida por substituído. |

### 5.9 Entidade nova: `Mov_Nota_Fiscal_Icms_St_Uf_Recolhimento`

A UF a que o ICMS ST é recolhido quando é diversa da do destinatário (registro C105): combustíveis e lubrificantes, leasing ou faturamento direto, e recusa de recebimento. Para os dois primeiros o Motor **copia** a UF no momento da emissão (UF de consumo do item; local de retirada); só no leasing ela é digitada. Vale em entrada e saída.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 6.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Icms_St_Uf_Recolhimento` | identificador | --- |
| `Origem_Tipo` | enumeração {nota_fiscal_entrada, nota_fiscal_saida} | Direção da nota. |
| `ID_Nota` | referência genérica | A nota (modelo 55), conforme `Origem_Tipo`. |
| `Tipo_Operacao` | enumeração {combustiveis_lubrificantes, leasing_faturamento_direto, recusa_recebimento} | OPER 0, 1 e 2. |
| `ID_Estado` | referência (Cad_Estado) | UF: sigla da UF de destino do ICMS ST. |
| `Origem_Dado` | enumeração {copiado_da_nota, informado} | `copiado_da_nota` quando o Motor copiou a UF de consumo ou do local de retirada. |

## 6. G18: bilhetes, comunicação na saída e conhecimento em papel

### 6.1 O que o texto pede e o que o dicionário já tinha

O bilhete de passagem rodoviário, aquaviário, de bagagem e ferroviário (modelos 13 a 16) é consolidado em D300 (por série e faixa) e, quando reunido num resumo de movimento diário (modelo 18, D400), em D410. A catraca não emite bilhete individual: usa a série 9999 e informa a quantidade de passageiros do dia na faixa final. Por isso a consolidação **é guardada**, e, se cada bilhete for nota de saída, o D300 sai por derivação e a linha não se cria.

| Registro | O que é | Onde fica |
|---|---|---|
| D160, D161, D162 | Conhecimento de transporte em papel: despacho, carga e documentos transportados | Campos novos em `Mov_Cte` e `Mov_Cte_Documento_Transportado` (seção 8) |
| D300, D301, D310, D410, D411, D420 | Bilhetes consolidados, cancelados e município | `Mov_Bilhete_Passagem_Consolidado`, `_Cancelado` e `_Municipio` (novas) |
| D350 a D390 | ECF de bilhete: equipamento, Redução Z, totalizador e analítico | Equipamento e Redução Z já existem; D365 em `Mov_Ecf_Reducao_Z_Totalizador`, D370 em `Mov_Bilhete_Passagem_Municipio`, D390 em `Mov_Ecf_Reducao_Z_Analitico` |
| D400 | Resumo de movimento diário (modelo 18) | `Mov_Nota_Fiscal_Saida` com `ID_Participante_Agencia` (seção 8) |
| D500, D510, D530 | Comunicação e telecomunicação na saída (modelos 21 e 22) | Tipo de assinante na nota e receita de terceiros no item (seção 8); `Mov_Nota_Fiscal_Saida_Terminal_Faturado` (nova) |
| D695, D696, D697 | Convênio 115/03 em comunicação | Seção 4 (`Mov_Convenio115_Consolidacao` e filhas) |

### 6.2 Entidade nova: `Mov_Bilhete_Passagem_Consolidado`

Os bilhetes de passagem (rodoviário 13, aquaviário 14, bagagem 15 e ferroviário 16) **consolidados** por série, faixa, CST, CFOP e alíquota (D300 e D410). Existe porque a catraca não emite bilhete individual (série 9999, a quantidade do dia na faixa final) e porque o resumo pode vir importado; se cada bilhete for nota de saída, o D300 sai por derivação e esta linha não se cria. Com `ID_Nota_Rmd` preenchido é o D410; sem, o D300. Habilitação `efd_bilhete_passagem`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 23.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Bilhete_Passagem_Consolidado` | identificador | --- |
| `ID_Filial` | referência (Cad_Filial) | O estabelecimento. |
| `ID_Nota_Rmd` | referência (Mov_Nota_Fiscal_Saida), opcional | O RMD (modelo 18, D400) que reúne esta linha. Preenchido = D410; vazio = D300. O bilhete do D400 não pode aparecer no D300. |
| `ID_Modelo_Documento` | referência (Cad_Modelo_Documento_Fiscal) | COD_MOD: 13, 14, 15 ou 16. |
| `Serie` | código (até 4) | SER; "9999" quando a catraca conta os passageiros. |
| `Subserie` | código (até 3), opcional | SUB. |
| `Numero_Inicial` | número | NUM_DOC_INI; zero na catraca. |
| `Numero_Final` | número | NUM_DOC_FIN; na catraca, a quantidade diária de passageiros. |
| `Data_Emissao` | data | DT_DOC; no D410 igual à do RMD. |
| `ID_Cst` | referência (Cad_Cst) | CST_ICMS. |
| `ID_CFOP` | referência (Cad_CFOP) | CFOP. |
| `Aliquota_Icms` | número, opcional | ALIQ_ICMS. |
| `Valor_Operacao` | número | VL_OPR. |
| `Valor_Desconto` | número, opcional | VL_DESC. |
| `Valor_Servico` | número | VL_SERV. |
| `Valor_Seguro` | número, opcional | VL_SEG (só no D300). |
| `Valor_Outras_Despesas` | número, opcional | VL_OUT_DESP (só no D300). |
| `Base_Calculo_Icms` | número, opcional | VL_BC_ICMS. |
| `Valor_Icms` | número, opcional | VL_ICMS. |
| `Valor_Reducao_Base_Calculo` | número, opcional | VL_RED_BC (só no D300). |
| `ID_Observacao_Lancamento` | referência (Cad_Observacao_Lancamento_Fiscal), opcional | COD_OBS (só no D300). |
| `ID_Conta_Contabil` | referência (Cad_Conta_Contabil), opcional | COD_CTA (só no D300). |
| `Origem_Dado` | enumeração {catraca, resumo_importado, lancamento_manual} | De onde veio a linha. |

### 6.3 Entidade nova: `Mov_Bilhete_Passagem_Cancelado`

Os bilhetes cancelados da linha consolidada (D301 e D411).

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 3.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Bilhete_Passagem_Cancelado` | identificador | --- |
| `ID_Bilhete_Passagem_Consolidado` | referência (Mov_Bilhete_Passagem_Consolidado) | A linha consolidada. |
| `Numero_Documento_Cancelado` | número | NUM_DOC_CANC. |

### 6.4 Entidade nova: `Mov_Bilhete_Passagem_Municipio`

O complemento por município de origem do serviço (D310, D370 e D420). Pertence a uma linha consolidada (D310 e D420) **ou** a uma Redução Z do ECF de bilhete modelo 2E (D370): exatamente um dos dois pais.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 8.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Bilhete_Passagem_Municipio` | identificador | --- |
| `ID_Bilhete_Passagem_Consolidado` | referência (Mov_Bilhete_Passagem_Consolidado), opcional | O pai no D300 ou no D410. |
| `ID_Reducao_Z` | referência (Mov_Ecf_Reducao_Z), opcional | O pai no ECF de bilhete (D370). |
| `ID_Municipio_Origem` | referência (Cad_Municipio) --- identidade | COD_MUN_ORIG. |
| `Valor_Servico` | número | VL_SERV. |
| `Quantidade_Bilhetes` | número, opcional | QTD_BILH: só no D370. |
| `Base_Calculo_Icms` | número, opcional | VL_BC_ICMS. |
| `Valor_Icms` | número, opcional | VL_ICMS. |

### 6.5 Entidade nova: `Mov_Nota_Fiscal_Saida_Terminal_Faturado`

O terminal faturado das notas de comunicação (21) e telecomunicação (22) de saída (registro D530). Hoje o terminal existe só no pacote da NFCom (`Cad_Nfcom_Assinante`). Habilitação `efd_comunicacao_saida`.

*Tipo: fato (sem vigência). Mestre: não. Vigência: não. Campos: 8.*

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Nota_Fiscal_Saida_Terminal_Faturado` | identificador | --- |
| `ID_Nota` | referência (Mov_Nota_Fiscal_Saida) | A nota de saída (modelos 21 e 22). |
| `ID_Tipo_Servico_Terminal` | referência (Cad_Classe_Sistema, domínio = tipo_servico_terminal_efd) | IND_SERV: telefonia, comunicação de dados, TV por assinatura, acesso à Internet, multimídia e outros (0 a 4 e 9). Não casa um a um com o `tpServUtil` da NFCom. |
| `Data_Inicio_Servico` | data, opcional | DT_INI_SERV. |
| `Data_Fim_Servico` | data, opcional | DT_FIN_SERV. |
| `Periodo_Fiscal` | competência | PER_FISCAL (MMAAAA, 6 posições). |
| `Codigo_Area` | código (até 4), opcional | COD_AREA: código de área do terminal. |
| `Numero_Terminal` | código (até 12), opcional | TERMINAL. |

**BP-e (modelo 63).** O Guia só pede o D100 com campos reduzidos (sem `COD_PART`, `SUB` e `IND_FRT`). Não verifiquei se `Mov_Cte` aceita o modelo 63; pergunto à equipe (Q175-E2).

## 7. G19: cadastros

Só alterações (seção 8): `Codigo_Barras` na conversão de unidade (0220, `COD_BARRA`), e `Texto_Complementar` e `ID_Conta_Contabil` no item do inventário (H010). O total do H005 por filial é a soma dos itens do inventário e **não se grava**.

## 8. Mudanças em entidades existentes

11 entidades mudam, com **30 campos novos**. As demais mudanças são valores de domínio e textos.

| Entidade | Registros | O que muda |
|---|---|---|
| `Mov_Nota_Fiscal_Saida_Item_Exportacao` | 1105, 1110 | 3 campos novos |
| `Mov_Credito_Fiscal` | 1200 | 1 campo novo; valor novo `transferencia_icms_recebida` em `Origem` (CRED_RECEB); texto de `ID_Participante_Cedente` passa a cobrir a transferência entre estabelecimentos e a terceiros |
| `Mov_Credito_Fiscal_Aplicacao` | 1210 | 3 campos novos |
| `Mov_Nota_Fiscal_Saida_Item` | 1510, D510, C470, C173, C178 | 6 campos novos |
| `Mov_Nota_Fiscal_Entrada_Item` | C173 | 2 campos novos |
| `Mov_Nota_Fiscal_Saida` | C460, C465, D310, D400, D410, D500 | 6 campos novos |
| `Mov_Cte` | D160, D161 | 4 campos novos |
| `Mov_Cte_Documento_Transportado` | D162 | 2 campos novos; texto de `Peso_Kg` passa a dizer que vale também como PESO_BRT do D162 |
| `Cad_Produto_Servico_Conversao_Unidade` | 0220 | 1 campo novo |
| `Mov_Inventario_Item` | H010 | 2 campos novos |
| `Cad_Utilidade_Classificacao_Efd` | C500 (cClass) | a identidade passa a ser documento, grupo **e** campo de destino (o grupo 085 e o 087 alimentam cinco campos do C500); nenhum campo novo |

**`Mov_Nota_Fiscal_Saida_Item_Exportacao`** (3 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `ID_Exportacao_Declaracao` | referência (Mov_Exportacao_Declaracao), opcional | A declaração (1100) a que o item pertence. É o que liga a nota ao 1100 e dá o 1105 por derivação. |
| `ID_Nota_Fiscal_Entrada` | referência (Mov_Nota_Fiscal_Entrada), opcional | Na exportação indireta, a nota recebida com fim específico de exportação (1110): cobre as notas sem chave (modelos 01, 1B e 04), em que a `Chave_Nota_Exportacao` não existe. |
| `Numero_Memorando_Exportacao` | código (até 20), opcional | NR_MEMO do 1110. |

**`Mov_Credito_Fiscal`** (1 campo novo; valor novo `transferencia_icms_recebida` em `Origem` (CRED_RECEB); texto de `ID_Participante_Cedente` passa a cobrir a transferência entre estabelecimentos e a terceiros)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `ID_Icms_Codigo_Ajuste` | referência (Cad_Icms_Codigo_Ajuste), opcional | COD_AJ_APUR do 1200: o código da tabela 5.1.1 que identifica o crédito controlado fora da apuração (natureza `controle_extra_apuracao`). Obrigatório quando `ID_Imposto` é ICMS e o estabelecimento escritura o 1200. |

**`Mov_Credito_Fiscal_Aplicacao`** (3 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `ID_Efd_Codigo_Estadual_Tipo_Utilizacao` | referência (Cad_Efd_Codigo_Estadual), opcional | TIPO_UTIL do 1210: o tipo de utilização da tabela 5.5 (`tp_util_cred_fiscais`: UF01 dedução, UF21 compensação, UF41 transferência, UF61 restituição, UF81 estorno, UF99 outros e os da UF). |
| `Numero_Documento_Baixa` | código (até 60), opcional | NR_DOC: número do documento usado na baixa do crédito. |
| `Chave_Documento_Eletronico` | código (44), opcional | CHV_DOCe: chave da NF-e, do CT-e ou do CT-e OS usada na baixa. |

**`Mov_Nota_Fiscal_Saida_Item`** (6 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Indicador_Receita_Energia` | enumeração {propria, terceiros}, opcional | IND_REC do 1510 (energia, saída interestadual): 0 receita própria e 1 de terceiros. Domínio próprio: o `ID_Tipo_Receita_Comunicacao` é do D600 e tem sete valores. |
| `ID_Participante_Receita_Terceiro` | referência (Cad_Participante), opcional | COD_PART do 1510 e do D510: o terceiro que recebe a receita. Obrigatório quando a receita é de terceiros. |
| `Quantidade_Cancelada` | número, opcional | QTD_CANC do C470: quantidade cancelada no cupom emitido por ECF. |
| `Medicamento_Indicador_Base_Calculo` | enumeração {preco, margem_valor, lista_negativa, lista_positiva, lista_neutra}, opcional | IND_MED do C173: o tipo de referência da base do ICMS (0 a 4). |
| `Medicamento_Tipo_Produto` | enumeração {similar, generico, etico_ou_marca}, opcional | TP_PROD do C173 (0 a 2). |
| `ID_Classe_Enquadramento_Ipi` | referência (Cad_Classe_Sistema, domínio = classe_enquadramento_ipi), opcional | CL_ENQ do C178: a classe de enquadramento do IPI (5 posições; 31 linhas do documento 172). **Não é** o `ID_Enquadramento_Ipi` (cEnq, 3 dígitos). |

**`Mov_Nota_Fiscal_Entrada_Item`** (2 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Medicamento_Indicador_Base_Calculo` | enumeração {preco, margem_valor, lista_negativa, lista_positiva, lista_neutra}, opcional | IND_MED do C173 na entrada (NF-e de terceiros). |
| `Medicamento_Tipo_Produto` | enumeração {similar, generico, etico_ou_marca}, opcional | TP_PROD do C173 na entrada. |

**`Mov_Nota_Fiscal_Saida`** (6 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Numero_Contador_Cupom_Fiscal` | número, opcional | NUM_CCF do C465: contador de cupom fiscal do CF-e-ECF (modelo 60). |
| `ID_Reducao_Z` | referência (Mov_Ecf_Reducao_Z), opcional | A Redução Z do dia a que o cupom emitido por ECF pertence (C460 filho do C405). Preenchido só nos modelos 02, 2D e 60. |
| `ID_Tipo_Assinante` | referência (Cad_Classe_Sistema, domínio = tipo_assinante_comunicacao_efd), opcional | TP_ASSINANTE do D500 (nota 21 e 22 de saída): comercial/industrial, poder público, residencial, público, semi-público e outros. Não é o `tipo_assinante_nfcom`. |
| `ID_Municipio_Origem_Servico` | referência (Cad_Municipio), opcional | COD_MUN_ORIG do bilhete de passagem (modelos 13 a 16), para o D310 e o D420 quando o bilhete é nota. |
| `ID_Participante_Agencia` | referência (Cad_Participante), opcional | COD_PART do D400: a agência, filial ou posto do resumo de movimento diário (modelo 18). A nota só tinha o cliente. |
| `ID_Nota_Rmd` | referência (Mov_Nota_Fiscal_Saida), opcional | O RMD (modelo 18) que reúne o bilhete (D410). O bilhete do D400 não pode repetir no D300. |

**`Mov_Cte`** (4 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Numero_Despacho` | código (até 30), opcional | DESPACHO do D160: número do despacho, nos conhecimentos em papel (modelos 08 e 8B). |
| `ID_Tipo_Transporte_Carga` | referência (Cad_Classe_Sistema, domínio = tipo_transporte_carga_efd), opcional | IND_CARGA do D161: rodoviário, ferroviário, rodo-ferroviário, aquaviário, dutoviário, aéreo e outros (0 a 5 e 9). Não casa com o `Modal` do CT-e, que não tem "rodo-ferroviário". |
| `ID_Municipio_Coleta` | referência (Cad_Municipio), opcional | COD_MUN_COL do D161 (9999999 no exterior). |
| `ID_Municipio_Entrega` | referência (Cad_Municipio), opcional | COD_MUN_ENTG do D161 (9999999 no exterior). |

**`Mov_Cte_Documento_Transportado`** (2 campos novos; texto de `Peso_Kg` passa a dizer que vale também como PESO_BRT do D162)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Quantidade_Volumes` | número, opcional | QTD_VOL do D162: obrigatório no conhecimento em papel. |
| `Peso_Liquido_Kg` | número, opcional | PESO_LIQ do D162, em quilogramas. |

**`Cad_Produto_Servico_Conversao_Unidade`** (1 campo novo)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Codigo_Barras` | código (até 14), opcional | COD_BARRA do 0220: o código de barras da unidade convertida (a conversão não tinha GTIN próprio). |

**`Mov_Inventario_Item`** (2 campos novos)

| Campo novo | Tipo | Descrição |
|---|---|---|
| `Texto_Complementar` | texto, opcional | TXT_COMPL do H010. |
| `ID_Conta_Contabil` | referência (Cad_Conta_Contabil), opcional | COD_CTA do H010: a conta contábil do item. Sem o campo o dado só se deduzia do lançamento do fechamento de estoque. |

## 9. Tabelas oficiais: o que se carrega (Q167-5) e correções ao documento 172

### 9.1 Tabela 4.4.6 (totalizadores parciais da Redução Z)

Você aprovou carregar as tabelas oficiais que faltam. A 4.4.6 está **no Guia, no fim** (subseção 1.6), e cada linha é um **padrão de código**, não um código fixo: `Tnnnn` (ICMS tributado, "nnnn" é a carga com duas casas), `xxTnnnn` (o mesmo com número de totalizador de 01 a 30), `Snnnn` e `xxSnnnn` (ISSQN), `Fn`, `In`, `Nn` (substituição, isento e não incidência do ICMS), `FSn`, `ISn`, `NSn` (os mesmos do ISSQN), `OPNF`, `DT`, `DS`, `DO`, `AT`, `AS`, `AO`, `Can-T`, `Can-S`, `Can-O` e `IOF`. São **21 padrões**, com vigência desde 01/01/2009. Carrega em `Cad_Efd_Codigo_Estadual` com o domínio `tot_parc_redz`, **sem UF** (vale para todos). O catálogo do documento 172 passa de **1.226 para 1.247 linhas**. O Motor confere o código digitado contra o padrão e **avisa** quando não confere (por exemplo, `T1800` com alíquota 12% no C490).

### 9.2 Mapa de cClass da NF3e para o C500

O Guia diz, campo a campo, de que grupos de cClass cada valor do C500 é a soma. Isso vira o conteúdo de `Cad_Utilidade_Classificacao_Efd` (documento 168), com **23 linhas** (campo e grupo) para **15 grupos** de cClass:

| Campo da EFD | Grupos de cClass | Natureza |
|---|---|---|
| `VL_FORN` (fornecimento) | 060, 061, 062, 063, 064, 065, 085, 087 | soma |
| `VL_SERV_NT` (servico nao tributado) | 070, 084, 085, 087 | soma |
| `VL_TERC` (terceiros) | 080, 081, 085, 086, 087 | soma |
| `ENER_INJET` (energia injetada) | 560, 085, 087 | dedução (subtrai do total) |
| `OUTRAS_DED` (outras deducoes) | 590, 085, 087 | dedução (subtrai do total) |

**Correção ao documento 168.** A identidade da entidade passa a ser **documento + grupo + campo de destino**; antes era só documento e grupo, e os grupos 085 e 087 alimentam todos os cinco campos. Nenhum campo novo. **A tabela de cClass em si (os códigos de item) não está nos arquivos do Project**; só o mapa de grupos vem do Guia. **Na NFGás não há fonte** para o cClass: o Guia só diz, em texto, que `VL_FORN` é o consumo de gás e o serviço de distribuição, `VL_SERV_NT` o que está fora do campo do ICMS, `VL_TERC` o cobrado em nome de terceiros e `OUTRAS_DED` os itens do grupo deduções. A carga da NFGás fica **vazia**, com aviso do Motor (Q175-9).

### 9.3 Domínios novos e demais cargas

| Carga | Linhas | Fonte |
|---|---|---|
| `Cad_Efd_Codigo_Estadual`, domínio `tot_parc_redz` | 21 | Guia, subseção 1.6 |
| `Cad_Efd_Giaf_Campo` | 36 | Guia, registros 1960 a 1980 |
| `Cad_Utilidade_Classificacao_Efd` (NF3e) | 23 | Guia, C500, campos 15, 16, 17, 39 e 40 |
| `Cad_Classe_Sistema`, 5 domínios novos | 47 | Guia (registros 1100, 1700, D161, D500 e D530) |
| `Cad_Classe_Sistema`, valores de `modulo_fiscal_opcional` | 13 | Seção 10 |

Tudo com `Situacao_Dado = provisorio`. Como você decidiu em Q172-C1, **a origem da linha é só o Guia** (campo `Tabela_Origem`); nenhuma outra fonte é consultada por ora.

### 9.4 Correção ao documento 172: a "tabela 5.1.2"

Pelo que você disse e pelo que li no documento 43, a **Tabela 5.1.2 é o detalhamento da CPRB**, do P110, da EFD-Contribuições. O Guia da EFD-ICMS/IPI não tem Bloco P nem essa tabela. No documento 172, a seção 5.2 e o título de `Cad_Icms_Beneficio_Ajuste_Codigo` dizem "5.1.2": **é erro de rótulo**. A entidade, os campos e a carga (3.376 linhas) **não mudam**; só o texto passa a dizer "catálogo de ajustes de benefício do validador (`AJ_BENEF_INCENTIVO`), sem número no Guia v3.2.4". A pergunta Q172-C3 do documento 38 ("onde se informa o código da tabela 5.1.2") fica **respondida pelo seu esclarecimento** para a tabela da CPRB e é reescrita para o catálogo do validador (Q175-7).

## 10. Habilitação por empresa e domínios novos

### 10.1 Habilitação por empresa (`modulo_fiscal_opcional`)

Valores novos de `Cad_Empresa_Modulo_Opcional`, como você aprovou em 05/10. **Nenhum vem habilitado.** A empresa liga cada um, com a vigência.

| Valor | Registros que a habilitação libera | Lacuna |
|---|---|---|
| `efd_exportacao_1100` | 1100, 1105 e 1110 (exportação) | G15 |
| `efd_credito_icms_1200` | 1200 e 1210 (controle de créditos de ICMS) | G15 |
| `efd_valor_agregado_1400` | 1400 (valores agregados, IPM) | G15 |
| `efd_energia_1500` | 1500 e 1510 (energia, saída interestadual) | G15 |
| `efd_documento_utilizado_1700` | 1700 e 1710 (documentos em papel) | G15 |
| `efd_dcta_1800` | 1800 (DCTA, transporte aéreo) | G15 |
| `efd_giaf_pe` | 1960, 1970, 1975 e 1980 (GIAF de Pernambuco) | G15 |
| `efd_cupom_ecf` | C400 a C490 e D350 a D390 (ECF) | G16 |
| `efd_convenio_115` | C700, C790, C791 e D695 a D697 | G16 |
| `efd_sat_resumo_obs` | C895 e C897 (observação do resumo do SAT) | G16 |
| `efd_combustivel_c165` | C165 e C171 (combustíveis, nota) | G17 |
| `efd_bilhete_passagem` | D300 a D420 (bilhetes e RMD) | G18 |
| `efd_comunicacao_saida` | D500, D510 e D530 de saída (modelos 21 e 22) | G18 |

### 10.2 Domínios novos em `Cad_Classe_Sistema`

**`tipo_conhecimento_embarque`** (TP_CHC do 1100, 22 valores): 01 AWB; 02 MAWB; 03 HAWB; 04 COMAT; 06 R. EXPRESSAS; 07 ETIQ. REXPRESSAS; 08 HR. EXPRESSAS; 09 AV7; 10 BL; 11 MBL; 12 HBL; 13 CRT; 14 DSIC; 16 COMAT BL; 17 RWB; 18 HRWB; 19 TIF/DTA; 20 CP2; 91 NÃO IATA; 92 MNAO IATA; 93 HNAO IATA; 99 OUTROS.

**`tipo_dispositivo_documento_fiscal`** (COD_DISP do 1700, 6 valores): 00 Formulário de segurança, impressor autônomo; 01 FS-DA, formulário de segurança para impressão de DANFE; 02 Formulário de segurança, NF-e; 03 Formulário contínuo; 04 Blocos; 05 Jogos soltos.

**`tipo_transporte_carga_efd`** (IND_CARGA do D161, 7 valores): 0 Rodoviário; 1 Ferroviário; 2 Rodo-ferroviário; 3 Aquaviário; 4 Dutoviário; 5 Aéreo; 9 Outros.

**`tipo_assinante_comunicacao_efd`** (TP_ASSINANTE do D500, 6 valores): 1 Comercial/industrial; 2 Poder público; 3 Residencial/pessoa física; 4 Público; 5 Semi-público; 6 Outros.

**`tipo_servico_terminal_efd`** (IND_SERV do D530, 6 valores): 0 Telefonia; 1 Comunicação de dados; 2 TV por assinatura; 3 Provimento de acesso à Internet; 4 Multimídia; 9 Outros.

## 11. O que entra no próximo "consolidar"

**28 entidades novas (235 campos)**, todas na Contabilidade & Fiscal.

| Entidade | Lacuna | Campos | Mestre | Vigência | Seção |
|---|---|---|---|---|---|
| `Mov_Exportacao_Declaracao` | G15 | 15 | não | não | 3.2 |
| `Mov_Valor_Agregado_Municipio` | G15 | 8 | não | não | 3.3 |
| `Mov_Documento_Dispositivo_Utilizado` | G15 | 9 | não | não | 3.4 |
| `Mov_Documento_Dispositivo_Cancelado` | G15 | 4 | não | não | 3.5 |
| `Mov_Dcta_Apuracao` | G15 | 8 | não | não | 3.6 |
| `Cad_Efd_Giaf_Campo` | G15 | 13 | sim | sim | 3.7 |
| `Mov_Efd_Giaf_Apuracao` | G15 | 5 | não | não | 3.8 |
| `Mov_Efd_Giaf_Valor` | G15 | 5 | não | não | 3.9 |
| `Mov_Ecf_Reducao_Z_Totalizador` | G16 | 7 | não | não | 4.2 |
| `Mov_Ecf_Reducao_Z_Totalizador_Item` | G16 | 6 | não | não | 4.3 |
| `Mov_Ecf_Reducao_Z_Analitico` | G16 | 12 | não | não | 4.4 |
| `Mov_Convenio115_Consolidacao` | G16 | 11 | não | não | 4.5 |
| `Mov_Convenio115_Consolidacao_Analitico` | G16 | 14 | não | não | 4.6 |
| `Mov_Convenio115_Consolidacao_Uf` | G16 | 7 | não | não | 4.7 |
| `Mov_Sat_Resumo_Observacao` | G16 | 8 | não | não | 4.8 |
| `Mov_Sat_Resumo_Ajuste` | G16 | 10 | não | não | 4.9 |
| `Mov_Nota_Fiscal_Documento_Arrecadacao` | G17 | 11 | não | não | 5.2 |
| `Mov_Nota_Fiscal_Fatura_Comercial` | G17 | 6 | não | não | 5.3 |
| `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms` | G17 | 7 | não | não | 5.4 |
| `Mov_Nota_Fiscal_Saida_Combustivel_Transporte` | G17 | 6 | não | não | 5.5 |
| `Mov_Nota_Fiscal_Entrada_Item_Tanque` | G17 | 4 | não | não | 5.6 |
| `Mov_Nota_Fiscal_Entrada_Item_Lote` | G17 | 4 | não | não | 5.7 |
| `Mov_Nota_Fiscal_Saida_Item_St_Informacao` | G17 | 7 | não | não | 5.8 |
| `Mov_Nota_Fiscal_Icms_St_Uf_Recolhimento` | G17 | 6 | não | não | 5.9 |
| `Mov_Bilhete_Passagem_Consolidado` | G18 | 23 | não | não | 6.2 |
| `Mov_Bilhete_Passagem_Cancelado` | G18 | 3 | não | não | 6.3 |
| `Mov_Bilhete_Passagem_Municipio` | G18 | 8 | não | não | 6.4 |
| `Mov_Nota_Fiscal_Saida_Terminal_Faturado` | G18 | 8 | não | não | 6.5 |

**11 entidades alteradas** (30 campos novos), na seção 8. **5 domínios novos** (47 valores) e **13 valores de habilitação**, na seção 10. **Cargas provisórias:** 21 padrões da 4.4.6, 36 campos de GIAF, 23 linhas do mapa de cClass da NF3e.

**Textos que a consolidação corrige:** o "5.1.2" do documento 172 (seção 9.4); a identidade de `Cad_Utilidade_Classificacao_Efd` (documento 168); o C591 do documento 167, que sai por derivação; o texto de `ID_Participante_Cedente` em `Mov_Credito_Fiscal` e o de `Peso_Kg` em `Mov_Cte_Documento_Transportado`; e a contagem do catálogo do documento 172 (1.226 para 1.247).

## 12. Perguntas

### 12.1 Para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q175-1** | G15 sem o Bloco 1 de combustíveis: as 8 entidades novas (exportação, valores agregados, documentos em papel, DCTA e GIAF) e as alterações dos créditos e do item de exportação, como nas seções 3 e 8? | Sim |
| **Q175-2** | G16: totalizador, item e analítico da Redução Z (a nota 02 individual continua derivada), consolidação do Convênio 115 e resumo do SAT, como na seção 4? | Sim |
| **Q175-3** | G17: C105, C112, C130, C140, C165, C171, C173, C178 e C179, como na seção 5? O C165 e o C171 ficam sob a habilitação `efd_combustivel_c165`, **sem** o Bloco 1 de combustíveis. | Sim |
| **Q175-4** | G18: bilhete consolidado (que não se cria se cada bilhete for nota), terminal faturado e campos do conhecimento em papel, como na seção 6? | Sim |
| **Q175-5** | G19: `Codigo_Barras` no 0220 e `Texto_Complementar` e `ID_Conta_Contabil` no H010; o H005 fica derivado? | Sim |
| **Q175-6** | Habilitação por empresa: os 13 valores novos de `modulo_fiscal_opcional` (seção 10), **nenhum ligado por padrão**? | Sim |
| **Q175-7** | A tabela 5.1.2 é a do detalhamento da CPRB (P110), da EFD-Contribuições, e o "5.1.2" do documento 172 é só erro de rótulo do catálogo `AJ_BENEF_INCENTIVO` (sem número no Guia)? Corrijo só o texto? | Sim |
| **Q175-8** | A tabela 4.4.6 (21 padrões) entra em `Cad_Efd_Codigo_Estadual` com o domínio `tot_parc_redz`, sem UF, e o catálogo vai a 1.247 linhas? | Sim |
| **Q175-9** | `Cad_Utilidade_Classificacao_Efd`: identidade com o campo de destino, carga só da NF3e (23 linhas) e NFGás **vazia**, com aviso do Motor? Você tem a tabela de cClass da NFGás? | Sim; se tiver a tabela, mande |

### 12.2 Para o contador

| Nº | Pergunta | Minha leitura |
|---|---|---|
| **Q175-C1** | Registro 1400: qual é a regra de cada UF (de que CFOP e produto vem o valor, e se o município é o da origem ou o do destino)? O Guia só traz a tabela de itens. | Informado, não calculado; o campo `Origem_Valor` reserva o cálculo. |
| **Q175-C2** | COD_OBS no nível analítico (C190, C320, C390, C590, C790, C850, C890, D190 e os de bilhete e Redução Z): uma observação por combinação de CST, CFOP e alíquota, ou uma por documento? | Por combinação, como o Guia; a nota guarda as observações e o Motor as distribui. |
| **Q175-C3** | DCTA (1800): a diferença apurada (`VL_DIF`) vira o estorno de crédito (E111) da apuração, e o ERP só guarda as quatro entradas? | Sim; o Motor calcula. |
| **Q175-C4** | C112 e C130: o valor é o do documento, sem recálculo (IRRF e previdência destacados na nota)? O C112 liga-se à guia do módulo de obrigações quando ela existe? | Sim, "tal como emitido". |
| **Q175-C5** | C105: o Motor copia a UF do recolhimento do ICMS ST (UF de consumo do item, ou local de retirada) e só no leasing ela é digitada? | Sim. |
| **Q175-C6** | 1200: o código da tabela 5.1.1 é obrigatório em todo crédito controlado fora da apuração, e `CRED_RECEB` é a origem "transferência recebida"? | Sim, com aviso. |
| **Q175-C7** | GIAF de Pernambuco: a GIAF 1, 3 e 4 se preenche só com valores informados (o Guia não traz fórmula)? Existe regra no Manual da Sefaz-PE? | Informado, sem fórmula. |
| **Q175-C8** | Tabela 4.4.6: o Motor deve avisar quando o código do C420 não casa com o padrão e a alíquota do C490? | Sim, só aviso. |

### 12.3 Para a equipe

| Nº | Pergunta | Minha leitura |
|---|---|---|
| **Q175-E1** | A Mlegate (ou algum cliente) recebe nota modelo 02 **só consolidada**, sem as notas individuais? Se sim, criamos uma consolidação como a do Convênio 115. | Não há caso conhecido; fica sem estrutura. |
| **Q175-E2** | `Mov_Cte` aceita o BP-e (modelo 63), sem `COD_PART`, `SUB` e `IND_FRT`? | A verificar. |
| **Q175-E3** | Consequência de Q172-C1 ("só o Guia"): as linhas dos catálogos do validador que o Guia não traz ficam com `Tabela_Origem` do validador. Está correto manter assim? | Sim. |
| **Q175-E4** | O tanque (C171) fica como código até o Bloco 1 de combustíveis ser desenhado; depois vira referência. Aceito? | Sim. |

## 13. Limites

1. **Nada deste documento entra no dicionário agora.** Tudo vai no próximo "consolidar".
2. **O Bloco 1 de combustíveis e usina (1300 a 1391) está fora** (Q167-6). O C165, o C171 e a habilitação `efd_combustivel_c165` entram sem ele.
3. **A regra do registro 1400 por UF não está no Guia.** O valor é informado.
4. **A tabela de cClass da NF3e e qualquer cClass da NFGás não estão nos arquivos.** O mapa de grupos vem do Guia, e a NFGás fica sem carga.
5. **A GIAF não tem fórmulas no Guia.** Os 36 campos entram como catálogo, e os valores são informados.
6. **Não verifiquei** se `Mov_Cte` aceita o BP-e, nem a existência de nota 02 só consolidada (Q175-E1 e E2).
7. **As leituras minhas** (COD_OBS por combinação, `VL_DIF` como estorno, cópia da UF no C105) vão ao contador; nenhuma vira regra no código.

## Anexo A. Cargas provisórias (todas com `Situacao_Dado = provisorio`)

### A.1 `Cad_Efd_Giaf_Campo`: 36 linhas

| Modelo | Registro | Campo | Descrição | Tipo |
|---|---|---|---|---|
| `giaf_1_industria` | 1960 | `G1_01` | Percentual de crédito presumido | percentual |
| `giaf_1_industria` | 1960 | `G1_02` | Saídas não incentivadas de PI | valor |
| `giaf_1_industria` | 1960 | `G1_03` | Saídas incentivadas de PI | valor |
| `giaf_1_industria` | 1960 | `G1_04` | Saídas incentivadas de PI para fora do Nordeste | valor |
| `giaf_1_industria` | 1960 | `G1_05` | Saldo devedor do ICMS antes das deduções do incentivo | valor |
| `giaf_1_industria` | 1960 | `G1_06` | Saldo devedor do ICMS relativo à faixa incentivada de PI | valor |
| `giaf_1_industria` | 1960 | `G1_07` | Crédito presumido nas saídas incentivadas de PI para fora do Nordeste | valor |
| `giaf_1_industria` | 1960 | `G1_08` | Saldo devedor relativo à faixa incentivada de PI após o crédito presumido nas saídas para fora do Nordeste | valor |
| `giaf_1_industria` | 1960 | `G1_09` | Crédito presumido | valor |
| `giaf_1_industria` | 1960 | `G1_10` | Dedução de incentivo da Indústria (crédito presumido) | valor |
| `giaf_1_industria` | 1960 | `G1_11` | Saldo devedor do ICMS após deduções | valor |
| `giaf_3_importacao` | 1970 | `G3_01` | Importações com ICMS diferido | valor |
| `giaf_3_importacao` | 1970 | `G3_02` | ICMS diferido nas importações | valor |
| `giaf_3_importacao` | 1970 | `G3_03` | Saídas não incentivadas de PI | valor |
| `giaf_3_importacao` | 1970 | `G3_04` | Percentual de incentivo nas saídas para fora do Estado | percentual |
| `giaf_3_importacao` | 1970 | `G3_05` | Saídas incentivadas de PI para fora do Estado | valor |
| `giaf_3_importacao` | 1970 | `G3_06` | ICMS das saídas incentivadas de PI para fora do Estado | valor |
| `giaf_3_importacao` | 1970 | `G3_07` | Crédito presumido nas saídas para fora do Estado | valor |
| `giaf_3_importacao` | 1970 | `G3_T` | Dedução de incentivo da Importação (crédito presumido) | valor |
| `giaf_3_importacao` | 1970 | `G3_08` | Saldo devedor do ICMS antes das deduções do incentivo | valor |
| `giaf_3_importacao` | 1970 | `G3_09` | Saldo devedor do ICMS após deduções do incentivo | valor |
| `giaf_3_importacao` | 1975 | `G3_10` | Saídas incentivadas de PI | valor |
| `giaf_3_importacao` | 1975 | `G3_11` | Importações-base para o crédito presumido | valor |
| `giaf_3_importacao` | 1975 | `G3_12` | Crédito presumido nas saídas internas | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_01` | Entradas (percentual de incentivo) | percentual |
| `giaf_4_central_distribuicao` | 1980 | `G4_02` | Entradas não incentivadas de PI | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_03` | Entradas incentivadas de PI | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_04` | Saídas (percentual de incentivo) | percentual |
| `giaf_4_central_distribuicao` | 1980 | `G4_05` | Saídas não incentivadas de PI | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_06` | Saídas incentivadas de PI | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_07` | Saldo devedor do ICMS antes das deduções do incentivo (PI e itens não incentivados) | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_08` | Crédito presumido nas entradas incentivadas de PI | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_09` | Crédito presumido nas saídas incentivadas de PI | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_10` | Dedução de incentivo da Central de Distribuição (entradas/saídas) | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_11` | Saldo devedor do ICMS após deduções do incentivo | valor |
| `giaf_4_central_distribuicao` | 1980 | `G4_12` | Índice de recolhimento da central de distribuição | valor |

### A.2 Padrões da tabela 4.4.6: 21 linhas

| Padrão | Nome | Conteúdo |
|---|---|---|
| `Tnnnn` | Tributado ICMS | Carga tributária efetiva em duas casas (T1800 = 18,00%) |
| `xxTnnnn` | Tributado ICMS | xx = nº do totalizador, 01 a 30 (02T1800) |
| `Snnnn` | Tributado ISSQN | Carga efetiva (S0500 = 5,00%) |
| `xxSnnnn` | Tributado ISSQN | xx = nº do totalizador, 01 a 30 |
| `Fn` | Substituição tributária, ICMS | n = nº do totalizador |
| `In` | Isento, ICMS | n = nº do totalizador |
| `Nn` | Não incidência, ICMS | n = nº do totalizador |
| `FSn` | Substituição tributária, ISSQN | n = nº do totalizador |
| `ISn` | Isento, ISSQN | n = nº do totalizador |
| `NSn` | Não incidência, ISSQN | n = nº do totalizador |
| `OPNF` | Operações não fiscais | Soma dos totalizadores de operações não fiscais |
| `DT` | Desconto, ICMS |  |
| `DS` | Desconto, ISSQN |  |
| `DO` | Desconto, operações não fiscais |  |
| `AT` | Acréscimo, ICMS |  |
| `AS` | Acréscimo, ISSQN |  |
| `AO` | Acréscimo, operações não fiscais |  |
| `Can-T` | Cancelamento, ICMS |  |
| `Can-S` | Cancelamento, ISSQN |  |
| `Can-O` | Cancelamento, operações não fiscais |  |
| `IOF` | Imposto sobre operações financeiras | Acrescido ao valor das operações |

### A.3 Mapa de cClass da NF3e: 23 linhas

Está na tabela da seção 9.2 (campo da EFD, grupos e natureza); cada par campo e grupo é uma linha.

## Anexo B. Cobertura registro por registro

| Registro | Situação | Onde fica |
|---|---|---|
| 1010 | Derivado | Os indicadores saem da existência dos registros; só a habilitação por empresa decide se o ERP os gera |
| 1100 | Novo | `Mov_Exportacao_Declaracao` |
| 1105 | Derivado | Item da nota de exportação com `ID_Exportacao_Declaracao` |
| 1110 | Derivado + 2 campos | `ID_Nota_Fiscal_Entrada` e `Numero_Memorando_Exportacao` no item |
| 1200 | Alterado | `Mov_Credito_Fiscal.ID_Icms_Codigo_Ajuste`; valor `transferencia_icms_recebida` |
| 1210 | Alterado | `Mov_Credito_Fiscal_Aplicacao` (3 campos) |
| 1300 a 1391 | Fora (Q167-6) | Bloco próprio de combustíveis e usina |
| 1400 | Novo | `Mov_Valor_Agregado_Municipio` |
| 1500 | Derivado | Nota de saída de energia (modelo 06) interestadual |
| 1510 | Alterado | `Indicador_Receita_Energia` e `ID_Participante_Receita_Terceiro` no item |
| 1700, 1710 | Novo | `Mov_Documento_Dispositivo_Utilizado` e `_Cancelado` |
| 1800 | Novo | `Mov_Dcta_Apuracao` |
| 1960, 1970, 1975, 1980 | Novo | `Cad_Efd_Giaf_Campo`, `Mov_Efd_Giaf_Apuracao` e `_Valor` |
| C105 | Novo | `Mov_Nota_Fiscal_Icms_St_Uf_Recolhimento` |
| C112 | Novo | `Mov_Nota_Fiscal_Documento_Arrecadacao` |
| C130 | Novo | `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms` |
| C140, C141 | Novo e existente | `Mov_Nota_Fiscal_Fatura_Comercial`; vencimentos em `Mov_Titulo` |
| C165 | Novo | `Mov_Nota_Fiscal_Saida_Combustivel_Transporte` |
| C171 | Novo | `Mov_Nota_Fiscal_Entrada_Item_Tanque` |
| C173 | Novo e alterado | `Mov_Nota_Fiscal_Entrada_Item_Lote`; `IND_MED` e `TP_PROD` nos itens |
| C178 | Alterado | `ID_Classe_Enquadramento_Ipi` no item de saída |
| C179 | Novo | `Mov_Nota_Fiscal_Saida_Item_St_Informacao` |
| C300 a C395 | Derivado (individual) | Nota modelo 02 individual; só consolidada: Q175-E1 |
| C420 | Novo | `Mov_Ecf_Reducao_Z_Totalizador` |
| C425 | Novo | `Mov_Ecf_Reducao_Z_Totalizador_Item` |
| C460, C465, C470 | Alterado | `ID_Reducao_Z`, `Numero_Contador_Cupom_Fiscal` e `Quantidade_Cancelada` |
| C490 | Novo | `Mov_Ecf_Reducao_Z_Analitico` |
| C591 | Derivado | `Mov_Apuracao_Tributo_Item_Parcela_Icms` |
| C500 (cClass) | Alterado | `Cad_Utilidade_Classificacao_Efd` (identidade e carga da NF3e) |
| C700, C790, C791 | Novo | `Mov_Convenio115_Consolidacao`, `_Analitico` e `_Uf` |
| C895, C897 | Novo | `Mov_Sat_Resumo_Observacao` e `Mov_Sat_Resumo_Ajuste` |
| D160, D161, D162 | Alterado | `Mov_Cte` (4 campos) e `Mov_Cte_Documento_Transportado` (2 campos) |
| D300, D301, D310, D410, D411, D420 | Novo | `Mov_Bilhete_Passagem_Consolidado`, `_Cancelado` e `_Municipio` |
| D350, D355, D360 | Existente | Equipamento e Redução Z de bilhete |
| D365, D370, D390 | Novo | `Mov_Ecf_Reducao_Z_Totalizador`, `Mov_Bilhete_Passagem_Municipio` e `Mov_Ecf_Reducao_Z_Analitico` |
| D400 | Alterado | `ID_Participante_Agencia` e `ID_Nota_Rmd` em `Mov_Nota_Fiscal_Saida` |
| D500, D510 | Alterado | `ID_Tipo_Assinante` na nota e `ID_Participante_Receita_Terceiro` no item |
| D530 | Novo | `Mov_Nota_Fiscal_Saida_Terminal_Faturado` |
| D695, D696, D697 | Novo | `Mov_Convenio115_Consolidacao` e filhas |
| D100 (BP-e 63) | A verificar | Q175-E2 |
| 0220 | Alterado | `Codigo_Barras` na conversão de unidade |
| H005 | Derivado | Soma dos itens do inventário |
| H010 | Alterado | `Texto_Complementar` e `ID_Conta_Contabil` |

# Origem: documento 176

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Respostas da Receita: o FAQ da EFD-ICMS/IPI v7.8 contra o dicionário — Documento 176

*Responde ao seu envio de 05/11/2026 (`Perguntas Frequentes - 7.8.pdf`, 132 páginas, versão de 08/10/2026). Li o FAQ inteiro e conferi cada resposta com o dicionário (revisão 31) e com os documentos 167, 168, 172 e 175. O que a Receita responde, confirma ou corrige está aqui; o que depende de você está na seção 10.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

O FAQ é o documento oficial de perguntas e respostas da Receita sobre a EFD-ICMS/IPI. Ele não traz leiaute novo: explica como preencher o que o Guia Prático (versão 3.2.4, de 30/07/2026) já define. Por isso o resultado do confronto é de **ajuste fino**, não de desenho novo. A parte grande do FAQ é o Bloco K (a seção 16, mais da metade das 132 páginas), e o dicionário já tinha entidade para todos os registros dele.

**Dez achados que você precisa ler.**

1. **O 1601 não nasce da nota, nasce do dinheiro (responde a Dúvida 4 do documento 167).** O registro é financeiro: informa o que transitou por instituição financeira, instituição de pagamento ou marketplace, mesmo sem nota, mesmo antes da nota (adiantamento) e inclusive depósito de dinheiro e cheque. A origem que o documento 167 tinha (`Mov_Nota_Fiscal_Saida_Pagamento`) cobre só a venda com nota. A origem certa é a **baixa do título recebido**, e hoje a baixa não guarda a instituição por onde o dinheiro passou. Proponho três campos na baixa, um campo no cadastro de instituição e uma tabela de regras por UF (seção 5).
2. **A Receita só dá a regra de reconhecimento do 1601 para algumas UFs.** Para AL, CE, PB e RN vale a competência (data da autorização do cartão, do Pix, da emissão do boleto, da compensação do cheque); para as demais a resposta geral é "cartão pela competência e o resto pelo caixa". MG e SC têm respostas próprias sobre quem informa e sobre factoring. Para as outras UFs o FAQ não diz nada. Pelo princípio de não ter padrão escondido, a tabela por UF sai com carga provisória só dessas linhas e o ERP avisa nas outras (seção 5.4).
3. **O valor líquido da NT 2026.008 não entra na EFD.** O item 19.2 confirma: `VL_DOC` do C100 continua sendo o `vNF`, `VL_MERC` o `vProd` e `VL_ITEM` do C170 o `vProd` do item (I11), todos **brutos**. Os campos `Valor_Total_Liquido` e `Valor_Unitario_Liquido` das notas (revisão 3) não alimentam a EFD. O 19.3 diz o mesmo para CT-e, NF3e, NFCom, BP-e e NFGás. E o 19.1 repete que CBS, IBS e IS **não são apurados** na EFD-ICMS/IPI.
4. **O C130 vale também na entrada.** A Receita diz que nota conjugada (mercadoria e serviço) autorizada pelo Fisco estadual é escriturada "tanto na tomada quanto na prestação". O documento 175 criou a extensão só para a nota de saída. Passa a pai genérico (seção 4.1). O DF fica de fora: usa o Bloco B.
5. **O C171 é só do varejo de combustíveis e vem junto com o Bloco 1 (1300).** Isso o põe no bloco que você deixou para depois (Q167-6). Sai do documento 175. O C165, ao contrário, **não** é de posto: o FAQ diz que posto não o apresenta e o Guia 3.2.4 o reserva às distribuidoras, refinarias e revendedoras, só na saída (seção 4.2).
6. **O C178 não é preenchido na prática e o `COD_ENQ` do C170 fica vazio.** O FAQ diz as duas coisas. O Guia diz "não preencher" para o `COD_ENQ`. O campo `ID_Classe_Enquadramento_Ipi` (CL_ENQ) do documento 175 passa a ser opcional sem habilitação (seção 4.3).
7. **A fatura do C140 vai com o valor original, sem rateio.** Quando uma fatura cobre várias notas, cada nota leva o valor inteiro da fatura. O valor do título **não sai** de `Mov_Titulo` (que guarda a parcela da nota), então a extensão do C140 ganha um campo (seção 4.4).
8. **Bloco K: tudo o que o FAQ descreve já tem entidade; saem nove avisos e dois ajustes.** O principal: quando o estabelecimento não controla por ordem de produção, `COD_DOC_OP`, `DT_INI_OP` e `DT_FIN_OP` saem em branco. O dicionário hoje imprime o número interno da ordem. Falta um indicador no perfil fiscal da filial (seção 7).
9. **A dúvida D10 do documento 167 (`COD_INS_SUBST` do K275) não se fecha.** Conferi no Guia 3.2.4: o K235 e o K255 mandam **não preencher** desde 01/01/2022, mas o K275 ainda diz que o campo é informado quando há substituição, só para as origens 1 e 2. O FAQ não ajuda: as respostas sobre substituição de insumo são de antes de 2022, e a própria Receita anotou na versão 7.2 que o 0210 deixou de existir em janeiro de 2022 (o documento 167 e o Guia falam de 2023 em alguns trechos). Fica aberta, com pergunta ao contador (C176-5).
10. **A Receita ainda não publicou a tabela de enquadramento legal do IPI.** O FAQ diz para informar o campo vazio enquanto não sair. O dicionário não precisa de nada: `ID_Enquadramento_Ipi` (cEnq, 3 dígitos) é da NF-e e não vai para o C170.

| Assunto | Alteração | Quantidade |
|---|---|---|
| Entidade nova | `Cad_Efd_1601_Regra_Uf` | 1 entidade, 12 campos |
| Entidades existentes com campo novo | `Mov_Titulo_Baixa`, `Cad_Instituicao_Financeira`, `Cad_Filial_Perfil_Fiscal` | 3 entidades, 5 campos |
| Entidades do documento 175 alteradas | `Mov_Nota_Fiscal_Fatura_Comercial` (+1 campo), C130 (vira genérica, +1 campo), C171 (sai) | 3 entidades |
| Valores novos em domínio | `bloco_destino_baixa` (+1), `Motivo_Reclassificacao` (+4), habilitação C165 (texto) | 5 valores |
| Avisos novos do Motor | Bloco K (9), 1601 (2), C420 (1), C197 (1), C500 (1) | 14 avisos |

## 2. O que o FAQ é e quanto pesa

O FAQ é resposta da Receita, e o próprio texto lembra que "considerando as especificidades das legislações de cada UF" a segurança jurídica vem da consulta à UF. Em vários pontos aparecem respostas separadas de MG, SP, SC, AL, CE, PB e RN. Regra que segui: **o que a Receita responde sem citar UF vale para todas e entra no dicionário; o que é resposta de uma UF vira parâmetro por UF, com carga provisória e aprovação do contador.**

A versão 7.8 (08/10/2026) alterou só a seção 19 (reforma tributária): atualizou o 19.1 e incluiu o 19.2 e o 19.3. O resto do FAQ é texto de versões de 2013 a 2025. Isso importa para o Bloco K: boa parte das respostas fala em "0210", registro que a própria Receita registrou como extinto desde janeiro de 2022. Usei essas respostas só para as regras que não dependem do 0210.

## 3. O que o FAQ confirma e já está no dicionário

Conferi cada resposta com o dicionário. Estas **batem** e não pedem nenhuma alteração.

| Seção do FAQ | O que a Receita diz | Onde está no dicionário |
|---|---|---|
| 16.3.1.20 e 16.3.1.2 | Quem só informa saldo escriturado usa K010 opção 2 (restrito a saldos); atacadista e equiparado informam K200, K220, K270/K275/K280 | `Cad_Filial_Perfil_Fiscal.Tipo_Leiaute_Bloco_K` (simplificado, completo, restrito_saldos) e `Cad_Bloco_K_Exigencia_Registro` |
| 16.3.1.6, 16.3.1.13, 16.3.1.17 | Estoque próprio em poder de terceiro é IND_EST 1; em recinto alfandegado, o participante é o próprio informante | `Mov_Saldo_Estoque.Propriedade` e `ID_Participante_Proprietario` |
| 16.3.1.9 e 16.3.1.14 | Estoque zero não precisa ser informado | `Mov_Saldo_Estoque` (o Motor não gera K200 de saldo zero) |
| 16.4 (K220) | Um K220 por item de destino; o tipo do item pode mudar; troca de código obriga o K220 | `Mov_Estoque_Reclassificacao` (origem, destino, quantidade de cada lado) |
| 16.5.1.2 e 16.5.1.3 | OP aberta sai com `DT_FIN_OP` em branco e se repete até concluir, desde que haja apontamento | `Mov_Ordem_Producao_Apontamento.Encerrada` |
| 16.5.1.1 | OP reaberta em outro período é nova OP | `Mov_Ordem_Producao` (nova ordem; não reabre a anterior) |
| 16.10 (K210/K215) | Desmontagem não é industrialização; o destino sempre sai no K215 | `Mov_Producao_Desmontagem` e `Mov_Producao_Desmontagem_Destino` |
| 16.11 (K260/K265) | Reprocesso mantém o código; K260 sem K265 é aceito | `Mov_Producao_Reprocesso` e `Mov_Producao_Reprocesso_Item` (opcional) |
| 16.12 e 11.9.3.1 | Fator de conversão do 0220; código genérico de uso e consumo leva 0220 com fator 1 para cada unidade | `Cad_Produto_Servico_Conversao_Unidade` |
| 16.13 (K270/K275/K280) | Correção de período anterior; K280 corrige o K200, não o inventário | `Mov_Producao_Correcao` (K270, K275, K280 numa entidade com `Tipo_Registro_Correcao`) |
| 11.16.1.1 | Duas Reduções Z no mesmo ECF após intervenção: dois C405 | `Mov_Ecf_Reducao_Z` com `Contador_Reinicio_Operacao` e `Contador_Reducao_Z` |
| 11.15.1.1 | Perfil do contribuinte decide os filhos do C400 | `Cad_Filial_Perfil_Fiscal.ID_Perfil_Efd` |
| 19.1 | IBS, CBS e IS não são apurados na EFD | Documento 167 (já assumido) |
| 17.6.1.2 | O 1601 tem dois participantes: a instituição que pagou e o intermediador | `COD_PART_IP` e `COD_PART_IT` do documento 167 (agora com origem nova, seção 5) |

## 4. O que o FAQ muda no documento 175

### 4.1 C130: pai genérico, entrada e saída

**O que o FAQ diz (11.6.1.1 e 11.6.2.1).** Devem ser informadas na EFD as notas autorizadas pelo Fisco estadual que tratam de mercadoria e serviço (notas conjugadas), e quando houver destaque de ISSQN, IRRF ou previdência o C130 é preenchido. A nota conjugada deve ser escriturada "tanto na tomada quanto na prestação". Nota de serviço de município não entra, e os contribuintes do DF não preenchem o C130 (usam o Bloco B).

**Ajuste.** `Mov_Nota_Fiscal_Saida_Servico_Nao_Icms` passa a se chamar `Mov_Nota_Fiscal_Servico_Nao_Icms`, com `Origem_Tipo` mais `ID_Nota` no lugar de `ID_Nota` da saída (regra 4 do documento 175: pai genérico quando a regra vale em entrada e saída). Um campo a mais (de 7 para 8). Valores como o documento traz, nunca recalculados. O Motor não gera o C130 para estabelecimento do DF (a UF vem de `Cad_Filial`; sem campo novo).

### 4.2 C165 e C171: o C171 sai, o C165 fica só para distribuidora, refinaria e revendedora

**O que o FAQ diz (11.8.1.1, 11.10.1.1 e 11.10.2.1).** O posto de combustível não apresenta o C165. O C171 é só do comércio varejista de combustíveis, nas entradas, para o volume recebido em litros por item (livro de movimentação de combustíveis); os postos informam também o 1300 e os filhos. Combustível comprado para consumo próprio (usina com posto interno) não leva o C171.

**Ajuste.**

1. `Mov_Nota_Fiscal_Entrada_Item_Tanque` (4 campos) **sai do documento 175**. O C171 depende do tanque do Bloco 1 (1300 a 1391), que você deixou para depois, em bloco próprio (Q167-6). Entra nesse bloco quando ele for desenhado.
2. A habilitação `efd_combustivel_c165` passa de "C165 e C171 (combustíveis, nota)" para "C165 (combustível na nota de saída: distribuidora, refinaria e revendedora; não posto)". O número de valores de habilitação continua 13.
3. A extensão `Mov_Nota_Fiscal_Saida_Combustivel_Transporte` (C165, 6 campos) continua como está.

### 4.3 C178 e COD_ENQ: nada a gerar

**O que o FAQ diz (11.12.1.1 e 11.9.1.1).** Os setores do C178 (cigarros e bebidas quentes) são obrigados à NF-e modelo 55, "este registro não é preenchido na EFD"; foi criado para fabricante ou importador e varejista e atacadista não o apresentam. O `COD_ENQ` do C170: a tabela não foi publicada pela Receita e o campo vai vazio. O Guia 3.2.4 também manda não preencher.

**Ajuste.**

1. `Mov_Nota_Fiscal_Saida_Item.ID_Classe_Enquadramento_Ipi` (CL_ENQ do C178) fica **opcional e sem habilitação**: nenhum bloco depende dele e a carga das 31 linhas (domínio `classe_enquadramento_ipi`) continua provisória. É a opção que não perde nada se a Receita voltar atrás (Q176-7).
2. Regra de geração, sem campo: o Motor deixa o `COD_ENQ` do C170 vazio. `ID_Enquadramento_Ipi` (cEnq da NF-e) **nunca** alimenta esse campo.

### 4.4 C140: valor original da fatura

**O que o FAQ diz (11.7.1.1 a 11.7.1.3).** O leiaute permite um C140 por nota. Havendo mais de um tipo de título, informa-se um registro com `IND_TIT` 99, descrevendo os outros títulos com números e valores, e `VL_TIT` com a soma. Várias notas podem ser consolidadas numa fatura, e nesse caso "para cada nota apresentada no C100, a fatura deve ser informada no registro C140, sempre com o seu valor original, sem nenhum rateio".

**O que o documento 175 tinha.** O valor total do C140 saía de `Mov_Titulo` (um título por parcela). Isso vale quando a fatura é de uma nota só. Na fatura consolidada, o título de cada nota guarda a parte da nota, não o valor original.

**Ajuste.** `Mov_Nota_Fiscal_Fatura_Comercial` ganha `Valor_Titulo_Original` (VL_TIT): o valor da fatura inteira como está no documento. Obrigatório quando a fatura cobre mais de uma nota ou quando o tipo é `outros`; vazio na fatura de uma nota só (o Motor deriva de `Mov_Titulo`, sem divergência). De 6 para 7 campos. Estava descrito como "derivado" e isso era a premissa errada.

### 4.5 C420 e C197: duas regras de validação

1. **C420, `NR_TOT`.** O FAQ (11.15.2.1) diz que, havendo mais de uma carga tributária efetiva com o mesmo totalizador, o código vem no formato `xxTnnnn` (tabela 4.4.6) e o número do totalizador (`NR_TOT`, de 01 a 30) é obrigatório: no exemplo, `01T0700`, `02T0700` e `03T0700`, com `NR_TOT` 01, 02 e 03. Com um totalizador `T0700` único, um só C420. `Mov_Ecf_Reducao_Z_Totalizador.Numero_Totalizador` continua opcional na tabela (os outros padrões não usam), e o Motor **avisa** quando o código segue o padrão `xxTnnnn` e o número vem vazio, ou quando o número vem fora de 01 a 30.
2. **C197.** O FAQ (11.14) diz que só se informa o C197 em UF que publicou a tabela 5.3 do Ato COTEPE. Nas outras, o ajuste vai na apuração (E111, tabela 5.1.1). Regra de geração, sem campo novo: o Motor só gera C197 quando existe a carga da tabela 5.3 da UF em `Cad_Efd_Codigo_Estadual`; sem ela, aviso e ajuste na apuração.

### 4.6 C500: como o FAQ lê os cinco valores

**O que o FAQ diz (11.17).**

1. `VL_FORN` é quantidade vezes preço do kWh ou do m³, com os impostos já incluídos.
2. `VL_DA` (despesas acessórias) recebe os valores, excluído o consumo, sobre os quais incide ICMS ou contribuição.
3. `VL_TERC` recebe tudo o que é receita de terceiros, **inclusive a taxa de iluminação pública**.
4. O campo de informação complementar (campo 23) **só aceita um código**, cuja descrição vai no 0450 e pode juntar mais de uma ocorrência; só as de interesse fiscal.
5. A aquisição de água canalizada (modelo 29) vai no C500 e no C590.

**Conferência.** Os cinco valores já têm origem no mapa de cClass da NF3e (documento 175, anexo). Falta apenas escrever as regras 3 e 4 na descrição dos campos de origem. A taxa de iluminação pública só entra em `VL_TERC` se o grupo de cClass dela estiver no mapa (080, 081, 085, 086 ou 087); se a taxa vier em outro grupo, o Motor avisa. Para o campo 23, o Motor gera **um** código no 0450 e concatena as observações de interesse fiscal no texto dele. Sem campo novo.

### 4.7 C100 e C170: o custo do que não gera crédito

O FAQ (11.13.2.1) diz que o adquirente sem direito a crédito de IPI ou de ICMS-ST **soma** esses valores ao `VL_MERC` do C100 e ao `VL_ITEM` do C170 (compõem o custo) e **não informa** `VL_IPI` e `VL_ICMS_ST` nos C100, C170 e C190. É regra de geração do Motor, sem campo novo (o direito a crédito já existe na apuração). Registro aqui porque contradiz o princípio "tal como emitido" só na aparência: o valor da nota continua guardado como veio; é o arquivo que soma.

## 5. O registro 1601 (instrumentos de pagamento)

### 5.1 O que o FAQ diz

A seção 17.6 é a mais rica do FAQ para o desenho. Em resumo:

1. **O que informar.** O valor total das vendas e prestações **recebidas** pelo declarante, ainda que de outros estabelecimentos do informante, por cartão de débito, crédito, loja (private label), transferência, Pix e demais instrumentos eletrônicos, mais o que o intermediador informa sobre as transações intermediadas. Excluídos estornos, cancelamentos e o que não é da atividade (multa e juros pagos pelo cliente). O total se divide em três campos: incidência de ICMS (`TOT_VS`), de ISS (`TOT_ISS`) e o restante (`TOT_OUTROS`).
2. **Quem é o participante.** Dois: a instituição que recebeu do cliente e repassou (banco, financeira, plataforma digital) e o intermediador da transação (marketplace, app de delivery). Se há intermediador mas o pagamento foi em dinheiro direto ao contribuinte, não se informa. O 1601 é obrigatório sempre que o dinheiro passa por instituição financeira, de pagamento ou marketplace.
3. **O que entra e o que não entra.** Entra: venda no balcão com cartão, Pix ou boleto; delivery que recebe e repassa; troca com complemento pago por terceiro; **depósito em dinheiro ou cheque** recebido por venda ou serviço. Não entra: venda em dinheiro direto ao contribuinte; troca sem complemento ou com complemento em dinheiro; venda pelo site com pagamento direto em dinheiro. Pagamento misto: só o que passou por instituição, e o dinheiro ou cheque só se for depositado (aí entra, com o banco depositante como participante).
4. **Regime.** A EFD é por competência, mas o 1601 é financeiro: "operações de pagamento garantidas (cartão de crédito) informa pela competência e as demais pelo regime de caixa". As respostas de AL, CE, PB e RN são mais específicas (seção 5.4).
5. **Valor.** O bruto, para dar para cruzar com os documentos fiscais; no marketplace que repassa já descontada a comissão, informa-se com a comissão incluída (frete FOB e juros do comprador que não chegam ao vendedor ficam de fora). Fatura de telecom com itens negativos: informa-se o valor pago com os negativos deduzidos.
6. **Valores antecipados** antes do fato gerador, "ainda que antes da emissão da nota fiscal, devem ser declarados".
7. **Quem informa** (matriz que concentra o recebimento): a resposta geral é "o estabelecimento em que está concentrado o recebimento"; AL, CE e RN e MG respondem o contrário: o estabelecimento que realizou a venda, sem importar o contrato centralizado.
8. **Factoring.** Liquidação antecipada do boleto no mês do fato gerador: informa-se o valor da operação, e a factoring é a instituição (`COD_PART_IP`).
9. **Divisão do total.** Resposta específica de telecom, mas que dá a regra geral de classificação do valor: com CST e CFOP diferente de 5933 vai em `TOT_VS`; com CFOP 5933 vai em `TOT_ISS`; sem CST (indicador `indSemCST`, sem CFOP) vai em `TOT_OUTROS`. Co-billing: a operadora local informa em `TOT_OUTROS` o que recebe em nome da de longa distância, e esta informa em `TOT_VS` o que recebe da local.
10. **Dispensa.** Produtor rural informa se a UF obriga.

### 5.2 O que o dicionário tinha, e por que não basta

O documento 167 mapeou o 1601 como derivado: `COD_PART_IP` vinha de `Mov_Nota_Fiscal_Saida_Pagamento.ID_Participante_Credenciadora`, `COD_PART_IT` de `Mov_Nota_Fiscal_Saida.ID_Participante_Intermediador`, e `TOT_VS` e `TOT_ISS` do `Valor_Pagamento` por tipo de nota. Três lacunas aparecem com o FAQ:

1. **Recebimento sem nota ou antes da nota** (adiantamento, depósito, pagamento por Pix sem documento) não está em `Mov_Nota_Fiscal_Saida_Pagamento`. Ele só existe como **baixa de título** (`Mov_Titulo_Baixa`) ou como adiantamento.
2. **A baixa não guarda a instituição.** `Mov_Titulo_Baixa` aponta a conta contábil de entrada do dinheiro (`ID_Conta_Contabil`), não a instituição de pagamento que repassou. Para a baixa por retorno bancário a instituição sai de `Cad_Conta_Bancaria`; para cartão, Pix de intermediador e marketplace ela é um participante que não é a conta onde o dinheiro caiu.
3. **A instituição financeira não é um participante.** `Cad_Instituicao_Financeira` (ISPB, COMPE) não tem ligação com `Cad_Participante`, e o `COD_PART_IP` do 1601 é um código do 0150, ou seja, participante.

O que já existe e serve: o mecanismo `Cad_Tipo_Baixa_Bloco` (documento 111), criado para o Y520 com `Base` igual a `nao_entra`, `valor_financeiro` ou `valor_bruto`, e o domínio aberto `bloco_destino_baixa`, que hoje só tem `y520`. O 1601 é o segundo bloco que o mecanismo previa.

### 5.3 Proposta

Princípio mantido: **o 1601 não se grava, é derivado das baixas.** Gravamos só o que a baixa precisa guardar para que a derivação seja possível.

1. **Domínio `bloco_destino_baixa` ganha `efd_1601`.** Cada tipo de baixa diz, por `Cad_Tipo_Baixa_Bloco`, se entra no 1601 e por qual base (`valor_bruto` na maioria, conforme 17.6.1.7). Carga provisória: recebimento por cartão, Pix, TED, boleto, cheque depositado, dinheiro depositado e adiantamento entram; baixa por encontro de contas, compensação, desconto e cancelamento não entram (`nao_entra`).
2. **`Mov_Titulo_Baixa` ganha três campos.**

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Participante_Instituicao_Pagamento` | referência (Cad_Participante), opcional | COD_PART_IP: a instituição financeira, de pagamento ou plataforma por onde o dinheiro passou. Aviso quando o tipo de baixa entra no 1601 e o campo está vazio. Na baixa por retorno bancário, o Motor propõe a instituição da conta (`Cad_Conta_Bancaria`). |
| `ID_Participante_Intermediador` | referência (Cad_Participante), opcional | COD_PART_IT: o marketplace ou app que intermediou a venda. Na baixa de título de nota de saída, sai da nota (`Mov_Nota_Fiscal_Saida.ID_Participante_Intermediador`); preenchido aqui só quando não há nota. |
| `Classe_Incidencia_1601` | enumeração {icms, iss, outros}, opcional | Em qual dos três campos do 1601 o valor entra (TOT_VS, TOT_ISS, TOT_OUTROS). **Só quando a baixa não tem nota** (adiantamento, depósito, pagamento sem documento). Com nota, o Motor deriva pela regra do item 9 da seção 5.1 (CST, CFOP 5933) e o campo fica vazio, para não gravar o que muda se a nota mudar. |

3. **`Cad_Instituicao_Financeira` ganha `ID_Participante`** (referência a `Cad_Participante`, opcional): o participante (0150) que representa a instituição. Sem ele, o Motor não tem como preencher o `COD_PART_IP` a partir da conta bancária.
4. **Entidade nova `Cad_Efd_1601_Regra_Uf`** (seção 5.4).

### 5.4 A regra por UF

Entidade nova `Cad_Efd_1601_Regra_Uf`, catálogo com vigência, carga provisória (`Situacao_Dado = provisorio`, com `ID_Instancia_Aprovacao`). Campos:

| Campo | Tipo | Descrição |
|---|---|---|
| `ID_Efd_1601_Regra_Uf` | identificador | --- |
| `ID_Efd_1601_Regra_Uf_Versao` | identificador da versão | Chave da versão (padrão dos mestres). |
| `ID_Estado` | referência (Cad_Estado) --- identidade | A UF a que a regra se aplica. |
| `Obrigatorio` | booleano | Se a UF obriga a entrega do 1601 (FAQ 17.6.1.9 e 17.6.1.10: o PR desobriga, MG e SC obrigam; produtor rural segue a UF). |
| `Criterio_Reconhecimento` | enumeração {competencia_da_transacao, cartao_competencia_demais_caixa} | Como se escolhe a data do valor: pela transação financeira entre o cliente e o contribuinte, ou pela regra geral do FAQ (cartão de crédito pela competência, o resto pelo caixa). |
| `Estabelecimento_Informante` | enumeração {quem_vendeu, quem_recebeu} | Qual estabelecimento escritura quando o recebimento é centralizado na matriz. |
| `Fonte` | texto | A resposta do FAQ ou a norma da UF que sustenta a linha. |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto | Trio de vigência; fim em 31/12/9999 quando indefinido. |
| `Situacao_Dado` | enumeração {provisorio, validado} | Padrão do dicionário. |
| `ID_Instancia_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | A aprovação do contador. |

Carga provisória (só o que o FAQ diz; as demais UFs **não ganham linha** e o Motor avisa):

| UF | Obrigatório | Critério | Quem informa | Fonte |
|---|---|---|---|---|
| AL, CE, PB, RN | sim | competência da transação (cartão na autorização, Pix e TED na transferência, boleto na emissão, cheque na compensação; adiantamento pelo meio usado) | AL, CE e RN: quem vendeu (PB: o FAQ não diz) | FAQ 17.6.1.5 e 17.6.1.9 |
| MG | sim | regra geral do FAQ | quem vendeu, sem duplicar na matriz de outra UF | FAQ 17.6.1.9 |
| SC | sim (a pergunta 17.6.1.9 parte de filial de SC não dispensada) | regra geral do FAQ | a resposta de SC trata só de factoring; vale a regra geral (quem recebeu) | FAQ 17.6.1.6 e 17.6.1.9 |
| PR | não (matriz que concentra o recebimento) | não se aplica | não se aplica | FAQ 17.6.1.9 |

Pergunta de leitura minha, para o contador (C176-2): a linha do PR é a matriz sem obrigação; dela não dá para concluir que o PR dispense o 1601 de todo contribuinte, e por isso ela entra só com a observação do exemplo.

### 5.5 Efeito no documento 167

A linha do 1601 no documento 167 (Anexo C) passa de "COBERTO-DERIVADO, nenhum campo faltando" para "COBERTO-DERIVADO, com os campos desta seção", e a Dúvida 4 se fecha. A Receita também respondeu a segunda parte: o `TOT_OUTROS` tem origem identificada (nota sem CST) e o recebimento sem nota tem a classe na própria baixa.

## 6. Valores brutos, reforma tributária e o que não entra na EFD

1. **Item 19.2.** `VL_DOC` (C100) = `vNF` (W16), `VL_MERC` (C100) = `vProd` (W07), `VL_ITEM` (C170) = `vProd` do item (I11). São os valores brutos, antes da dedução de IBS, CBS e IS que a NT 2026.008 passou a tratar no valor líquido.
2. **Item 19.3.** Nos CT-e, CT-e OS, CT-e Simp, NF3e, NFCom, BP-e e NFGás, os valores de produto, item e serviço continuam sendo o **valor bruto** do documento.
3. **Item 19.1.** CBS, IBS e IS não são apurados na EFD-ICMS/IPI, mas a EFD "segue a correlação dos campos dos documentos fiscais" dos itens 19.2 e 19.3.

**Efeito.** `Mov_Nota_Fiscal_Saida_Item.Valor_Total_Liquido` e `Valor_Unitario_Liquido` (vProdLiq e vUnComLiq, NT 2026.008), e os iguais da entrada, **nunca** alimentam o C100 nem o C170. A descrição desses quatro campos ganha a frase "Não vai para a EFD-ICMS/IPI: o arquivo usa o valor bruto (FAQ 19.2)". É texto de campo; não muda estrutura.

## 7. Bloco K: o que confere e o que muda

O Bloco K do FAQ (seção 16) tem 13 subseções e mais de uma centena de perguntas. Conferi as respostas por registro contra as entidades de produção e de estoque do dicionário. O resultado é favorável: **nenhum registro do Bloco K ficou sem entidade**, e o desenho de Revisão 30 (documento 168) já separa K210/K215, K220, K230/K235, K250/K255, K260/K265, K270/K275/K280 e K290/K300. A seção 3 lista o que bate. O que muda é pouco e está abaixo.

### 7.1 Ajuste 1: ordem de produção em branco quando o estabelecimento não controla por ordem

**FAQ 16.5.1.6.** Quando o estabelecimento não controla o processo por ordem de produção, `DT_INI_OP`, `DT_FIN_OP` e `COD_DOC_OP` do K230 ficam em branco, como diz o Guia. A produção e os insumos continuam informados.

**Dicionário hoje.** `Mov_Ordem_Producao.Codigo_Op_Sped`: "vazio usa o número interno da ordem". Isso imprime um número no `COD_DOC_OP` mesmo para quem não controla por ordem.

**Proposta.** `Cad_Filial_Perfil_Fiscal` ganha `Informa_Ordem_Producao_Bloco_K` (booleano, obrigatório, sem valor padrão; carga provisória pelo contador). Falso: o Motor gera os três campos em branco e agrupa a produção do período por item. Verdadeiro: o comportamento atual. O perfil já tem vigência, então a mudança de política da empresa fica no histórico (Q176-8).

### 7.2 Ajuste 2: motivos da reclassificação (K220)

**FAQ 16.4.1.** Os casos que a Receita manda lançar no K220: item deteriorado que passa a subproduto vendável (16.4.1.21, tipo 05); obsolescência com reaproveitamento como insumo (16.4.1.15); estoque segregado por cliente com código próprio (16.4.1.20); aglutinação de insumos de cores diferentes em um código único (16.4.1.18); reprovação no controle de qualidade, exceto o que vira reprocesso ou desmontagem (16.4.1.23).

`Mov_Estoque_Reclassificacao.Motivo_Reclassificacao` tem três valores: `solicitacao_cliente`, `controle_qualidade` e `outro`. Proponho quatro valores novos: `deterioracao`, `obsolescencia_reaproveitamento`, `estoque_por_cliente` e `aglutinacao_insumo`. O campo é interno (não vai ao arquivo), serve à auditoria; o `outro` continua para o que não couber. Q176-9.

### 7.3 Avisos do Motor (sem campo, sem bloqueio)

O ERP avisa e nunca bloqueia. Nove avisos que o FAQ justifica:

| # | Aviso | FAQ |
|---|---|---|
| 1 | Insumo igual ao produto no mesmo K230/K235 (o PVA rejeita): é reprocesso e vai em `Mov_Producao_Reprocesso` | 16.11.1.4 |
| 2 | Reprocesso em outra fase ou com produto de código diferente: não é K260, é K230/K235 | 16.11.1.5 e 16.11.1.7 |
| 3 | Desmontagem encerrada (`Data_Fim_Os` preenchida) sem item de destino: o K215 é obrigatório até o fim da ordem | 16.10.1.8 |
| 4 | Item tipo 06 (produto intermediário) em estrutura de produção ou consumo: só vai no K200, não no K235/K255 | 16.3.1.3 e 16.3.1.15 |
| 5 | Produção em elaboração informada no K200: ela não é quantificada | 16.3.1.7 e 16.5.1.7 |
| 6 | K270 com origem K220 sem K275 filho, mesmo no leiaute simplificado (exceção da regra de dispensa do K275) | 16.13.1.7 |
| 7 | K280 usado para ajustar diferença entre o K200 e o inventário: o K280 só corrige o K200; a diferença tem de ser rastreada ao K270/K275 ou ao C170/NF-e | 16.13.1.6 |
| 8 | Correção de apontamento conhecida dentro do próprio mês: corrige-se o registro original, não se usa K270 | 16.13.1.1 |
| 9 | Nota de ajuste de inventário com data diferente da data do inventário (a NF-e é emitida com a data de 31/12 para refletir no estoque) | 16.3.1.18 |

Mais três regras de geração, sem aviso: (a) a transferência entre filiais só entra no estoque da filial de destino quando entra no C170, não quando sai no C100 da origem (16.3.1.19); (b) a ordem reaberta em outro período é nova ordem (16.5.1.1, já assim no dicionário); (c) o K200 de quem não teve movimento no mês repete o saldo do mês anterior (16.3.1.11).

Os avisos 4 e 5 ficam em `Mov_Ordem_Producao_Item` e `Mov_Saldo_Estoque`; os outros em `Mov_Producao_*` e `Mov_Estoque_Reclassificacao`. O Motor lê a regra, não grava.

### 7.4 O que o FAQ não responde

1. **A UF decide a correção de ordem aberta (16.13.1.4).** A Receita transcreve duas respostas diferentes: Minas Gerais só admite correção **negativa** via K270/K275 em ordem aberta (a positiva vai no K230/K235); São Paulo não recomenda corrigir ordem aberta direto no K230/K235. Não é regra nacional. O dicionário não impede nenhum dos caminhos (o K270 aceita as duas quantidades) e o aviso fica por UF, no contador (C176-6).
2. **Em qual UF o consumo interno exige NF-e.** O FAQ diz "se a legislação estadual permitir". Depende da UF, e isso é parâmetro por UF no documento 172 (`Cad_Efd_Parametro_Uf`), sem ação nova aqui.

## 8. A dúvida D10 do documento 167 (`COD_INS_SUBST` do K275)

O documento 167 tratou o campo como obsoleto porque o 0210 acabou. Conferi com o Guia 3.2.4:

| Registro | Texto do Guia | Situação |
|---|---|---|
| K235 (campo 05) | "informar o código do insumo previsto no 0210 e substituído... **a partir de 01/01/2022 não preencher**" | obsoleto |
| K255 (campo 05) | o mesmo texto | obsoleto |
| K275 (campo 05) | "este campo deverá ser informado quando se estiver escriturando quantidade consumida não apontada em período anterior, e desde que exista a substituição"; só existe nas origens 1 e 2 do K270 | **sem a frase "não preencher"** |

O FAQ (16.2) trata a substituição de insumo em dezenas de respostas, mas todas pressupõem o 0210, que a Receita registrou como extinto. Portanto nem o Guia nem o FAQ dão uma resposta definitiva sobre o K275. Duas leituras: (a) o campo ficou por esquecimento da Receita e permanece sem uso; (b) ainda é exigido nas correções das origens 1 e 2. **Esta é a leitura que o ERP precisa de uma resposta e não tem.** Pergunta ao contador (C176-5). Enquanto isso, o dicionário não cria o campo, e a dúvida D10 permanece aberta, com um aviso a mais na lista do documento 38.

## 9. Correções de texto nos documentos 167 e 175

Para a próxima consolidação, sem alterar o dicionário agora (você aprova na Q176-10):

| Onde | Texto atual | Texto novo |
|---|---|---|
| Documento 167, Anexo C, linha do 1601 | "COBERTO-DERIVADO, nenhum campo" | "COBERTO-DERIVADO, com campos novos na baixa e regra por UF (documento 176, seção 5)" |
| Documento 167, Dúvida 4 | Aberta | Fechada pelo FAQ 17.6 (documento 176) |
| Documento 167, linha do C130 | só a saída | entrada e saída (documento 176, seção 4.1) |
| Documento 175, seção 6.4 | C165 e C171 | só C165; C171 vai ao bloco de combustíveis (documento 176, seção 4.2) |
| Documento 175, habilitação `efd_combustivel_c165` | "C165 e C171 (combustíveis, nota)" | "C165 (combustível na nota de saída: distribuidora, refinaria e revendedora; não posto)" |
| Documento 175, `Mov_Nota_Fiscal_Saida_Item.ID_Classe_Enquadramento_Ipi` | com habilitação | opcional, sem habilitação (documento 176, seção 4.3) |
| Documento 175, `Mov_Nota_Fiscal_Fatura_Comercial` | valor total "sai de Mov_Titulo" | `Valor_Titulo_Original` na fatura consolidada (documento 176, seção 4.4) |
| Documentos 167 e 168, K275 | `COD_INS_SUBST` "obsoleto" | dúvida aberta, com a leitura do Guia (documento 176, seção 8) |
| Descrição de `Valor_Total_Liquido` e `Valor_Unitario_Liquido` (notas de entrada e saída) | sem menção à EFD | "Não vai para a EFD (FAQ 19.2)" |

## 10. Perguntas

### 10.1 Para você, Alberto (Q176-1 a Q176-10)

**Q176-1. O 1601 passa a ser derivado das baixas de título, com `efd_1601` no mecanismo de blocos da baixa (seção 5.3)?** Recomendo sim. Alternativas: manter só a nota como origem (perde adiantamento, depósito e Pix sem nota), ou deixar o 1601 para depois.

**Q176-2. `Cad_Instituicao_Financeira` ganha `ID_Participante` (0150) para o `COD_PART_IP`?** Recomendo sim. Alternativa: o Motor cria o participante da instituição na primeira baixa que precisar, sem cadastro prévio (mais automático, mas cria participante sem conferência).

**Q176-3. Tabela `Cad_Efd_1601_Regra_Uf` com a carga provisória de AL, CE, PB, RN, MG, SC e PR (seção 5.4), e as demais UFs sem linha, com aviso?** Recomendo sim. Alternativa: sem tabela, com regra única (a geral do FAQ) para todas as UFs, o que esconde a diferença de AL, CE, PB e RN.

**Q176-4. `Classe_Incidencia_1601` (icms, iss ou outros) na baixa, preenchida só quando a baixa não tem nota (seção 5.3)?** Recomendo sim. Alternativa: tratar todo recebimento sem nota como `TOT_OUTROS`, que é errado para o adiantamento de venda que vai ter nota de mercadoria.

**Q176-5. C130 vira extensão genérica de entrada e saída (seção 4.1)?** Recomendo sim. Alternativa: manter só a saída e deixar a tomada conjugada para depois.

**Q176-6. O C171 sai do documento 175 e entra no Bloco 1 de combustíveis, e a habilitação do C165 fica "distribuidora, refinaria e revendedora, não posto" (seção 4.2)?** Recomendo sim. Alternativa: manter o C171 com o tanque como código, como estava.

**Q176-7. `ID_Classe_Enquadramento_Ipi` (CL_ENQ do C178) fica opcional e sem habilitação (seção 4.3)?** Recomendo sim. Alternativa: tirar o campo e as 31 linhas da carga, já que a Receita diz que o C178 não é preenchido.

**Q176-8. `Cad_Filial_Perfil_Fiscal` ganha `Informa_Ordem_Producao_Bloco_K` (seção 7.1)?** Recomendo sim. Alternativa: sempre imprimir o número interno da ordem, como hoje (arrisca divergir do Guia para quem não controla por ordem).

**Q176-9. `Motivo_Reclassificacao` ganha os quatro valores da seção 7.2?** Recomendo sim. Alternativa: manter os três e deixar tudo o que não for cliente ou qualidade em `outro`.

**Q176-10. Aplicar os ajustes das seções 4 e 6 e as correções de texto da seção 9 na próxima consolidação?** Recomendo sim. Alternativa: aplicar já, em revisão própria (o que fragmenta a consolidação, que já tem os documentos 158, 172 e 175 esperando).

### 10.2 Para o contador (C176-1 a C176-7)

**C176-1.** A leitura de 17.6.1.9 (a matriz do PR que concentra o recebimento está dispensada) vale para toda empresa do PR ou só para o caso do exemplo?

**C176-2.** A linha do PR na carga provisória do 1601 é a leitura correta, ou o PR obriga o 1601 como as outras UFs?

**C176-3.** Para as UFs fora da carga (SP, RJ, RS, PE, DF, BA e as demais): qual o critério de reconhecimento do 1601 e quem informa quando o recebimento é centralizado? O FAQ não diz.

**C176-4.** No cartão de crédito, a data da autorização que o FAQ pede é a `dPag` da nota (`Mov_Nota_Fiscal_Saida_Pagamento.Data_Pagamento`) ou há outra data na transação (arquivo da credenciadora)?

**C176-5.** O K275 ainda exige o `COD_INS_SUBST` nas origens 1 e 2 (Guia 3.2.4) ou o campo ficou sem uso depois do fim do 0210? (seção 8)

**C176-6.** Para as UFs em que a Mlegate atende: ordem de produção aberta aceita correção positiva via K270/K275 ou só pelo K230/K235? (MG e SP respondem de formas diferentes)

**C176-7.** O C130 de entrada (tomada de serviço em nota conjugada) leva os mesmos campos de IRRF e previdência da saída, ou a tomada retém e destaca de outra forma?

### 10.3 Para a equipe (E176-1 a E176-4)

**E176-1.** A baixa de título por retorno bancário já traz a instituição do repasse? (Para propor o `ID_Participante_Instituicao_Pagamento` a partir de `Cad_Conta_Bancaria`.)

**E176-2.** A baixa por cartão ou por marketplace chega com a credenciadora? Hoje ela só está na nota (`Mov_Nota_Fiscal_Saida_Pagamento`).

**E176-3.** A entrada em estoque por transferência acontece na entrada física da nota (C170 da filial de destino), ou na saída da origem? (FAQ 16.3.1.19)

**E176-4.** O Motor consegue distinguir produção sem ordem (aviso 1 e Q176-8) de ordem sem apontamento? Pergunta de viabilidade, não de desenho.

## Anexo A. Campos novos e alterados neste documento

| Entidade | Alteração | Campos |
|---|---|---|
| `Cad_Efd_1601_Regra_Uf` | nova | 12 campos (seção 5.4) |
| `Mov_Titulo_Baixa` | 3 campos | `ID_Participante_Instituicao_Pagamento`, `ID_Participante_Intermediador`, `Classe_Incidencia_1601` |
| `Cad_Instituicao_Financeira` | 1 campo | `ID_Participante` |
| `Cad_Filial_Perfil_Fiscal` | 1 campo | `Informa_Ordem_Producao_Bloco_K` |
| `Mov_Nota_Fiscal_Fatura_Comercial` (doc. 175) | 1 campo | `Valor_Titulo_Original` |
| `Mov_Nota_Fiscal_Servico_Nao_Icms` (antes `..._Saida_...`, doc. 175) | renomeada e 1 campo | `Origem_Tipo` no lugar de `ID_Nota` da saída |
| `Mov_Nota_Fiscal_Entrada_Item_Tanque` (doc. 175) | sai | vai ao Bloco 1 de combustíveis |
| `bloco_destino_baixa` | 1 valor | `efd_1601` |
| `Motivo_Reclassificacao` | 4 valores | seção 7.2 |

## Anexo B. Onde cada achado está no FAQ

| Achado | Seção do FAQ |
|---|---|
| 1601 | 17.6.1.1 a 17.6.1.15 |
| Valor bruto e reforma | 19.1, 19.2 e 19.3 |
| C130 | 11.6.1.1 e 11.6.2.1 |
| C165 e C171 | 11.8.1.1, 11.10.1.1 e 11.10.2.1 |
| C178 e COD_ENQ | 11.12.1.1 e 11.9.1.1 |
| C140 | 11.7.1.1 a 11.7.1.3 |
| C420 e C197 | 11.15.2.1, 11.14.1.1 e 11.14.2.1 |
| C500 | 11.17.1.1 a 11.17.5.1 |
| Custo sem crédito (C100 e C170) | 11.13.2.1 |
| K200 | 16.3.1.1 a 16.3.1.20 |
| K220 | 16.4.1.1 a 16.4.1.23 |
| K230 | 16.5.1.1 a 16.5.1.43 |
| K210/K215 | 16.10.1.1 a 16.10.1.8 |
| K260/K265 | 16.11.1.1 a 16.11.1.7 |
| 0220 | 16.12.1.1 |
| K270/K275/K280 | 16.13.1.1 a 16.13.1.7 |

# Origem: documento 189

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Conferência de Cinco Normas: IN RFB 2.324, 2.308, 2.333, 2.119 e LC 225 — Documento 189

*Você enviou em 09/11/2026, sem mensagem, as normas abaixo e, perguntado, escolheu "conferir as cinco contra o dicionário". Este documento diz o que cada uma traz, o que o dicionário (revisão 34: 1.135 entidades e 12.739 campos) já cobre e o que falta. É **proposta**: **nada foi alterado no dicionário**. Só entra depois das suas respostas e do seu "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **IN 2.119/2022 (CNPJ) com as INs 2.333 e 2.340 e 2.345 já incorporadas.** O art. 9º lista as **cinco situações cadastrais** (ativa, suspensa, inapta, baixada e nula); o dicionário deixava esses valores "a conferir". O **art. 51** trata a inidoneidade das notas de emitente **inapto ou baixado** para o IRPJ, a CSLL, o IPI, o PIS e a Cofins, com datas de início próprias e uma exceção para quem comprova o pagamento; o dicionário só tem a regra da CBS e do IBS (art. 121 do Decreto 12.955), que é **outra** e vale **na data de emissão**. Proposta: 3 campos (Q189-2).
- **IN 2.333/2026.** Troca os Anexos VI (motivos de suspensão por inconsistência cadastral) e VIII (documentos e orientações) da IN 2.119 e revoga o art. 57, que deixava a Cocad alterar os anexos por ato próprio. **Os dois anexos são PDFs que não vieram**; sem eles não consigo carregar a lista de motivos (Q189-5).
- **IN 2.324/2026 (suspensão do IPI).** Cinco hipóteses de suspensão (arts. 2º a 19). O dicionário tem a estrutura (habilitação com número do ato, situação da suspensão, texto da nota, lista legal por NCM) mas **não tem** o registro da pessoa jurídica preponderantemente exportadora, a extinção da suspensão do art. 18 nem as listas da Lei 10.485. Proposta sem entidade nem campo novo: 6 valores de domínio (Q189-3).
- **IN 2.308/2026 (Repetro-Industrialização).** Muda as condições de habilitação (art. 4º, § 1º, da IN 1.901). O Repetro é **gancho** desde a Q94-5; proponho que continue assim e registro o que a norma exige para quando você marcar o perfil (Q189-4).
- **LC 225/2026.** É a mesma lei que você enviou em 03/11 e que sustenta os documentos 140, 185 e 187. **Conferi contra esta cópia as citações do dicionário listadas abaixo: conferem.** Duas observações sem campo novo (seção 6).

## 2. O que recebi e como li

| Norma | Data e publicação | Assunto | Como li |
|---|---|---|---|
| IN RFB 2.324 | 24/04/2026, DOU de 05/05/2026 | Suspensão do IPI (art. 5º da Lei 9.826/1999 e art. 29 da Lei 10.637/2002); revoga a IN 948/2009, o art. 1º da IN 1.364/2013 e o art. 2º da IN 1.424/2013 | Inteira. O Anexo Único (formulário do registro) é PDF e **não veio** |
| IN RFB 2.308 | 24/02/2026, DOU de 27/02/2026 | Altera a IN 1.901/2019 (Repetro-Industrialização) | Inteira (um artigo, que muda o art. 4º, § 1º) |
| IN RFB 2.333 | 30/06/2026, DOU de 10/07/2026 | Troca os Anexos VI e VIII da IN 2.119 e revoga o art. 57 | Inteira; **os Anexos I e II dela são PDFs que não vieram** |
| IN RFB 2.119 | 06/12/2022, DOU de 08/12/2022; visão multivigente até a IN 2.345 | CNPJ | Li os capítulos de formato, situações, efeitos e inidoneidade (arts. 2º, 9º, 10, 37, 38 e 48 a 51) e os anexos citados; **não li** os demais títulos (inscrição, alteração, baixa a pedido, procedimentos) nem os anexos em PDF |
| LC 225 | 08/01/2026; cópia impressa em 27/01/2026 ("este texto não substitui o publicado no DOU de 9.1.2026") | Código de Defesa do Contribuinte | Li os arts. 7º a 13, 28, 36, 40, 48 e 58 e os títulos de todos os capítulos; os arts. 41 a 47 estão nos documentos 185 e 187; não li com atenção os arts. 49 a 55 (alterações do Código Penal e de outras leis) |

Todos os textos são a visão do portal Normas da Receita ("este texto não substitui o publicado oficialmente"); para dado legal que vai à carga como `validado`, o contador confere com o DOU (Fase 0, seção 9).

## 3. IN 2.119 e IN 2.333: CNPJ

### 3.1 As cinco situações cadastrais (art. 9º)

O art. 9º diz que a inscrição pode ser **ativa, suspensa, inapta, baixada ou nula**, e o parágrafo único diz que a situação cadastral **não se confunde** com a condição de atividade ou inatividade para fins tributários. O dicionário tem `Cad_Participante_Situacao_Cnpj.ID_Situacao_Cadastral`, ligado ao domínio aberto `situacao_cadastral_cnpj`, cuja descrição diz que "o anexo da IN 2.345 não lista os valores; os iniciais são ativa, suspensa, inapta, baixada e nula, a conferir". **Confere com o art. 9º.** A carga dos cinco valores já pode ser registrada com a norma como fundamento (Q189-1).

### 3.2 Efeitos de cada situação (arts. 48 a 50)

| Situação | Efeitos que a norma lista | Já no dicionário? |
|---|---|---|
| Suspensa (art. 48) | Não obter incentivos fiscais e financeiros; não fazer operações de crédito com recursos públicos; não transacionar com bancos; **não emitir documento fiscal eletrônico** | A emissão é impedida pelo parâmetro `Cad_Dfe_Parametro_Regra.ID_Situacao_Cadastral_Impeditiva` (D-N272, art. 121 do Decreto 12.955), que hoje lista inapta, suspensa, nula e baixada |
| Inapta (art. 49) | Cadin; não participar de concorrência pública; não celebrar convênios e contratos com desembolso público; os mesmos efeitos da suspensão; **não emitir documento fiscal eletrônico** | Só a emissão; o resto é efeito sobre a empresa titular, que o ERP não decide |
| Baixada (art. 50) | Os mesmos efeitos, a partir da data da baixa; perde a validade o certificado e-CNPJ (§ 1º) | Só a emissão |

A **nula** aparece no art. 9º mas não tem artigo de efeitos nesta norma; o dicionário a inclui no impedimento por causa do Decreto 12.955, não da IN. Nada a mudar aqui; o ERP só registra.

### 3.3 Inidoneidade da nota de emitente inapto ou baixado (art. 51): a diferença

**O que a norma diz.** É **inidôneo**, e não produz efeitos tributários em favor de terceiro interessado, o documento emitido por entidade **declarada inapta ou baixada** (caput). Os valores do documento não podem ser: I, deduzidos como custo ou despesa na base do IRPJ e da CSLL; II, deduzidos na base do IRPF; III, usados como crédito não cumulativo de IPI, PIS/Pasep e Cofins; IV, usados para justificar qualquer outra dedução, abatimento, redução, compensação ou exclusão de tributos da RFB (§ 1º).

**Desde quando (§ 2º).** Depende do caso: entidade omissa, a partir da publicação do ADE; irregularidade em comércio exterior, desde a data do fato; inaptidão por inexistência de fato e demais hipóteses dos incisos III a IX do art. 38, a partir da data de produção de efeitos definida no ADE; entidade suspensa por um ano ou mais, a partir da publicação do ADE do art. 46; baixa, a partir da data da baixa informada; baixa de ofício, desde a data dos fatos que a causaram. Baixa a pedido: a partir da data da baixa (§ 3º).

**Exceção e consequência (§§ 5º a 8º).** O § 1º **não se aplica** se o adquirente ou tomador comprovar o **pagamento do preço e o recebimento dos bens ou a utilização dos serviços** (§ 5º); sem essa comprovação, a entidade fica sujeita ao IRRF do art. 61 da Lei 8.981/1995 sobre o valor pago (§ 6º). A inidoneidade por inaptidão ou baixa **não exclui** as outras formas de inidoneidade nem legitima os documentos emitidos antes das datas do § 2º (§ 7º), e o restabelecimento da inscrição não elide a inidoneidade dos períodos sem existência de fato comprovada (§ 8º).

**Como o dicionário trata hoje.** `Mov_Documento_Fiscal.Situacao_Idoneidade` ({idoneo, nao_idoneo, a_reavaliar}) só existe no documento recebido e marca `nao_idoneo` se o emitente estava em situação impeditiva **na data de emissão** (art. 121 do Decreto 12.955), com os quatro estados do parâmetro (inapta, suspensa, nula, baixada). Isso é a regra da CBS e do IBS. Para os tributos do art. 51 da IN 2.119 as diferenças são:

| Ponto | Regra do dicionário (Decreto 12.955, art. 121) | Art. 51 da IN 2.119 |
|---|---|---|
| Situações que tornam a nota inidônea | Inapta, suspensa, nula e baixada (parâmetro) | **Só inapta e baixada** |
| Data de início | Data de emissão do documento, com a situação vigente nela | **Data definida no ADE** (publicação, fato, produção de efeitos ou baixa, conforme o caso) |
| Efeito | Marca o documento; o crédito não reabre sozinho | Veda dedução (IRPJ, CSLL, IRPF), crédito de IPI, PIS e Cofins e outras reduções |
| Exceção | Correção manual com motivo e fundamento (D-N274 e D-N276) | **Comprovar pagamento e recebimento** (§ 5º); sem comprovação, IRRF do art. 61 da Lei 8.981 (§ 6º) |
| Número do ato e data de início do efeito | Não guarda | O § 2º exige a data do ADE; o dicionário não tem campo para o ato nem para a data |

**Proposta (Q189-2), 0 entidades e 3 campos:**

| **Entidade** | **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|---|
| `Cad_Participante_Situacao_Cnpj` | **Numero_Ato_Declaratorio** | *código (até 40), opcional* | Número do ADE que declarou a suspensão, a inaptidão ou a baixa, como veio da Receita ou digitado pelo contador. |
| `Cad_Participante_Situacao_Cnpj` | **Data_Inicio_Efeito_Inidoneidade** | *data, opcional* | A partir de quando os documentos do participante são inidôneos para os tributos do art. 51 da IN 2.119 (§ 2º). Só para inapta e baixada; digitada pelo contador a partir do ADE (o ERP não calcula, padrão D-N284). |
| `Mov_Documento_Fiscal` | **Situacao_Idoneidade_Federal** | *enumeração {idoneo, inidoneo_art_51, comprovado_pagamento_recebimento}, opcional* | Só no documento recebido. `inidoneo_art_51` quando o emitente era inapto ou baixado e o documento é de data igual ou posterior a `Data_Inicio_Efeito_Inidoneidade`; `comprovado_pagamento_recebimento` quando o usuário com a ação aprovar registra a comprovação do § 5º. O motivo e o fundamento usam o `Motivo_Situacao_Idoneidade` que já existe. |

**Regra do Motor (aviso, não bloqueio):** na apuração do IRPJ e da CSLL (despesa), do IPI, do PIS e da Cofins (crédito), o Motor **avisa** quando o documento está `inidoneo_art_51`; não retira o crédito sozinho (padrão D-N272). O IRRF do § 6º fica como **aviso**, sem cálculo, até o contador dizer o contrário (C216). A regra da CBS e do IBS (`Situacao_Idoneidade`) **não muda**.

### 3.4 IN 2.333: os anexos e o art. 57

A IN 2.333 troca o **Anexo VI** (tabela de motivos de suspensão por inconsistência cadastral, citada no art. 37, II) e o **Anexo VIII** (tabela de documentos e orientações) e revoga o **art. 57**, pelo qual a Cocad podia editar atos complementares para alterar os anexos. Consequências para o dicionário:

- **Anexo VI:** é a lista fechada de motivos de suspensão do inciso II do art. 37. Hoje `Motivo_Situacao_Cadastral` é texto livre "como veio da Receita". Com a lista, daria para ter o domínio `motivo_suspensao_cnpj` com vigência. **Não tenho a lista** (PDF não enviado): Q189-5 pede os anexos. Sem eles, nada muda.
- **Art. 57 revogado:** a partir de 10/07/2026 a Cocad deixa de poder alterar os anexos por ato próprio. Para o dicionário, a lista de motivos é dado legal com vigência e fundamento (a IN 2.333), carregada como `provisório` até o contador conferir.
- **Anexo VIII** (documentos para os atos cadastrais): fora do escopo do ERP (atendimento na Receita); sem proposta.

### 3.5 Outros pontos da IN 2.119

- **CNPJ alfanumérico (art. 2º, parágrafo único, e Anexo XV):** 14 posições, com previsão de implementação a partir de **julho de 2026** (IN 2.229, de 15/10/2024). O documento 50 já cobre; sem mudança.
- **Art. 38, VIII e IX, na redação da IN 2.340 (24/08/2026):** a inaptidão passa a alcançar também quem incorra em cancelamento, ausência ou indeferimento de **autorização da ANP** para comercializar combustíveis ou operar armazenamento. O dicionário tem `Cad_Participante_Autorizacao_Anp` (situação e motivo); a ligação é só informativa: o ERP pode **avisar** que a autorização cancelada é causa possível de inaptidão. Sem campo novo.
- **Comprovante (art. 10 e Anexo III):** substituído pela IN 2.345; já tratado no documento 56.

## 4. IN 2.324: suspensão do IPI

A norma disciplina o art. 5º da Lei 9.826/1999 e o art. 29 da Lei 10.637/2002. Vigência na publicação (art. 28); não se aplica ao Simples Nacional, nem nas compras, nem nas saídas, nem a estabelecimento equiparado a industrial (art. 25, salvo a hipótese do art. 5º).

| Cap. | Arts. | Quem compra com suspensão | Condição que a norma põe | Dicionário (revisão 34) |
|---|---|---|---|---|
| I | 2º a 5º | Industrial que produz ou monta autopropulsados (84.29, 84.32, 84.33, 87.01 a 87.06 e 87.11 da Tipi) | Produtos dos **Anexos I e II da Lei 10.485/2002**, empregados na produção das peças ou na montagem (art. 4º) | Sem lista dos anexos; falta a carga em `Cad_Lista_Legal_Item` |
| II | 6º a 8º | Fabricante **preponderante** de componentes, chassis, carroçarias, partes e peças para máquinas, implementos e veículos | Declaração do adquirente ao vendedor sob as penas da lei (art. 6º, § 1º); **informação à DRF ou Derat**, sem processo, com recibo de entrega para o desembaraço (arts. 7º e 8º) | Sem registro da informação |
| III | 9º | Fabricante preponderante de partes de aeronaves (Cap. 88) e de bens de TIC (art. 16-A da Lei 8.248) | Idem (declaração e informação) | Idem |
| IV | 10 a 18 | **Pessoa jurídica preponderantemente exportadora** | Exportação **superior a 50%** da receita bruta total de bens e serviços do ano anterior, todos os estabelecimentos, sem impostos sobre a venda (art. 12); **registro prévio por ADE** da DRF ou Derat do estabelecimento matriz, válido para todos os estabelecimentos (arts. 13 e 15); recurso em 10 dias (art. 15, § 2º); cancelamento a pedido ou de ofício, com recolhimento do imposto suspenso e **novo registro só depois de 2 anos** (art. 16, § 7º) | `Cad_Habilitacao_Regime_Especial` guarda o ato (`Numero_Habilitacao`), o titular e a situação, mas o tipo não existe e `Percentual_Minimo_Exportacao` é só do REPES |
| V | 19 | Estabelecimento que elabora produtos dos Caps. 2 a 4, 7 a 12, 15 a 20, 23 (com exceções), 28 a 31 e 64 e alguns códigos | Preponderante (mais de **60%** da receita bruta, art. 21); declaração e informação, como nos Caps. II e III | Idem |
| VII | 21 a 26 | Todos | Nota com a expressão **"Saída com suspensão do IPI"**, com o dispositivo legal, **sem destaque do imposto** (art. 24); crédito do remetente mantido (art. 23); uso só no processo produtivo (art. 22) | `Texto_Nota_Fiscal_Bens` já guarda a frase da habilitação |

**Extinção da suspensão (art. 18).** Para matérias-primas, produtos intermediários e embalagens comprados por preponderantemente exportadora, a suspensão **se extingue** com: I, a exportação (ou venda a comercial exportadora com fim específico) do produto em que foram usados; II, a venda no mercado interno; III, furto, roubo, inutilização, deterioração ou destruição, ou incorporação a produto que caiu em I ou II. No caso do inciso III há pagamento do IPI com acréscimos (parágrafo único). O dicionário tem o domínio `situacao_suspensao_regime_especial` com **suspensa, convertida em alíquota zero e revertida**, que é a lógica do REIDI e do REPES: **não tem as três extinções do art. 18**.

**Proposta (Q189-3): 0 entidades, 0 campos, 6 valores de domínio e 1 descrição.**

| Domínio ou campo | Mudança |
|---|---|
| `tipo_regime_especial_federal` (+2) | `ipi_pj_preponderantemente_exportadora` (arts. 10 a 17: o `Numero_Habilitacao` guarda o número do ADE; o titular é a pessoa jurídica, com o ADE emitido para o CNPJ do estabelecimento matriz, e a habilitação vale para todos os estabelecimentos) e `ipi_informacao_preponderante` (arts. 6º, 7º, 9º e 19: o número guardado é o do recibo de entrega da informação à DRF ou Derat) |
| `situacao_suspensao_regime_especial` (+3) | `extinta_exportacao`, `extinta_venda_mercado_interno` e `extinta_sinistro` (art. 18, I a III) |
| `tipo_lista_legal` (+1) | `ipi_suspensao_lei_10485` (Anexos I e II da Lei 10.485/2002, arts. 2º, 3º, 6º e 7º); **sem carga** até você enviar os anexos |
| `Cad_Habilitacao_Regime_Especial.Percentual_Minimo_Exportacao` | Só a **descrição**: passa a valer também para a pessoa jurídica preponderantemente exportadora (superior a 50%, art. 12; 60% de preponderância do art. 21 fica como regra de texto). O valor continua parâmetro com vigência |
| Regras de texto (avisos, sem bloqueio) | (a) o Motor **avisa** que a saída com suspensão do IPI exige a frase "Saída com suspensão do IPI" e o dispositivo legal, sem destaque (art. 24); (b) o ERP **avisa** quando o adquirente é optante do Simples Nacional ou equiparado a industrial (art. 25); (c) o ERP **avisa** quando o registro foi cancelado de ofício há menos de 2 anos e há novo pedido (art. 16, § 7º); (d) a venda com suspensão exige o número do ADE e a declaração do adquirente (art. 17), guardados na habilitação do cliente que a linha já referencia (`ID_Habilitacao` em `Mov_Nota_Fiscal_Saida_Item`) |

**O que continua com o contador (C217 e C218):** como apurar a preponderância (50% e 60%) e qual código de enquadramento legal do IPI (`enquadramento_ipi`, 3 dígitos) cada hipótese usa na nota.

## 5. IN 2.308: Repetro-Industrialização

A IN 2.308 reescreve o art. 4º, § 1º, da IN 1.901/2019, que fixa o que a pessoa jurídica precisa ter para ser **habilitada** no Repetro-Industrialização:

- **I:** objeto social no contrato ou estatuto e **CNAE** no CNPJ compatíveis com a atividade industrial admitida no regime;
- **II, a:** quem for **fabricante e fornecedor dos produtos finais** (art. 458, § 8º, do Decreto 6.759/2009) apresenta **contrato com ao menos uma pessoa jurídica beneficiária do Repetro ou do Repetro-Sped** que demonstre a obrigação de fabricar, ainda que a fabricação não tenha começado;
- **II, b:** o **fabricante intermediário** apresenta contrato com ao menos uma beneficiária do Repetro-Industrialização **habilitada na condição da alínea "a"**, que demonstre a obrigação de fabricar os produtos que fornecerá a ela.

**Dicionário.** O Repetro está como **gancho** desde a Q94-5 (você respondeu que os oito perfis sem resposta, entre eles o Repetro, "ficam como gancho para futuramente desenhar"). Há, porém, duas peças que já servem: `Cad_Habilitacao_Regime_Especial.ID_Contrato` (hoje "na co-habilitação, o contrato de empreitada") e `ID_Habilitacao_Principal` (hoje a habilitação do titular do projeto). A condição do fabricante intermediário (II, b) tem a **mesma forma** da co-habilitação: depende de um contrato e de uma habilitação principal de outra pessoa jurídica. Quando você marcar o perfil, o desenho é: um valor novo em `tipo_regime_especial_federal`, a condição (a ou b) como texto em `Fundamento_Legal` e as duas referências existentes. **Sem campo novo.**

**Proposta (Q189-4): continuar como gancho.** Nada é criado agora; esta seção fica registrada no documento 14. Se você quiser desenhar o Repetro-Industrialização, a lista legal por NCM do Decreto 12.955 (documento 90, tipo `repetro`) é o outro pedaço.

## 6. LC 225: conferência

**As citações do dicionário conferem com esta cópia.** Conferi: art. 11, § 2º, I, a (R$ 15 milhões e mais de 100% do patrimônio conhecido) e II (4 períodos consecutivos ou 6 alternados em 12 meses); § 7º (parte relacionada de pessoa jurídica baixada ou inapta nos últimos 5 anos, com R$ 15 milhões ou mais); art. 12, III (prazo de 30 dias) e § 5º (casos sem efeito suspensivo); art. 28, § 3º (a exclusão do Confia tem termo inicial na data do fato) e § 7º (readmissão após 2 anos); art. 36, § 3º (o OEA perde as facilitações desde a ciência do processo de exclusão); art. 40, §§ 1º a 3º (selos Confia e Sintonia por 1 ano, OEA por até 4 anos); art. 58 (os arts. 19 a 32 e 40 a 47 em 90 dias da publicação de 09/01/2026, ou seja, **09/04/2026**; o resto na publicação). Os vetos (art. 8º, II, e art. 31, § 2º, I, entre outros) batem com a D-N409.

**Duas observações, sem campo novo:**

1. **Art. 13 (medidas contra o devedor contumaz).** Lista o impedimento de benefícios fiscais, de uso de prejuízo fiscal e base negativa da CSLL para quitar tributos, de licitações e de vínculos com a administração, de recuperação judicial, a **inaptidão do CNPJ** enquanto durar a contumácia, e o rito do art. 23 da Lei 13.988. Pela Q140-2 (D-N447) a contumácia **só é registrada** em `Mov_Condicao_Devedor_Contumaz`; nada muda. A ligação com este documento é o art. 13, II: a contumácia pode levar à inaptidão da inscrição, e então vale o art. 51 da IN 2.119 (seção 3.3).
2. **Art. 48 (Lei 10.522, art. 2º, VI, § 10).** O devedor contumaz passa a constar no **Cadin**, e Estados, DF e Municípios informam a inclusão e a exclusão ao Ministério da Fazenda. O dicionário não guarda o registro no Cadin, nem para a contumácia nem para a inaptidão (IN 2.119, art. 49, I). Proponho **não criar** (o Cadin é do órgão; o ERP só registra).

## 7. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Q189-2: `Cad_Participante_Situacao_Cnpj` (2) e `Mov_Documento_Fiscal` (1) | 0 | 3 |
| Q189-1: carga de 5 valores em `situacao_cadastral_cnpj` | 0 | 0 |
| Q189-3: 6 valores de domínio e 1 descrição | 0 | 0 |
| **Total do documento 189** | **0** | **3** |

Sobre a revisão 34 (1.135 entidades e 12.739 campos): **1.135 entidades e 12.742 campos** se você aprovar tudo. A revisão 34 segue intacta até o "consolidar".

## 8. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q189-1** | Carregar as **cinco situações cadastrais** do art. 9º da IN 2.119 (ativa, suspensa, inapta, baixada, nula) em `situacao_cadastral_cnpj`, com `Situacao_Dado` provisório até o contador conferir com o DOU? | **Sim** |
| **Q189-2** | Criar os **3 campos** da seção 3.3 e o aviso do Motor para a inidoneidade do **art. 51** da IN 2.119 (só inapta e baixada; data do ADE; exceção do § 5º; IRRF do § 6º só como aviso)? A regra da CBS e do IBS não muda. | **Sim** |
| **Q189-3** | Aprovar a suspensão do IPI da IN 2.324 como na seção 4 (**6 valores de domínio**, 1 descrição e 4 avisos, sem entidade nem campo novo), com a carga dos Anexos I e II da Lei 10.485 só quando você enviar os anexos? | **Sim** |
| **Q189-4** | O **Repetro-Industrialização** continua como **gancho** (Q94-5), com a IN 2.308 registrada no documento 14 para o desenho futuro? | **Sim, continua gancho** |
| **Q189-5** | Enviar os PDFs que faltam: **Anexo I e Anexo II da IN 2.333** (motivos de suspensão do CNPJ e documentos), **Anexo Único da IN 2.324** (formulário do registro) e os **Anexos I e II da Lei 10.485/2002**? Sem eles não há carga nem domínio de motivos. | **Enviar** quando puder; nada trava |

## 9. Perguntas para o contador

Entram no **documento 188**, na Parte 6 (C216 a C218), e não aqui (D-N501): **C216**, como o ERP deve tratar o art. 51 da IN 2.119 (IRRF do § 6º, comprovação do § 5º e datas do § 2º); **C217**, como apurar a preponderância exportadora (50%) e produtora (60%) e se o ERP só avisa ou calcula; **C218**, quais códigos de enquadramento legal do IPI valem para cada hipótese de suspensão da IN 2.324.

## 10. Limites do que eu li

- Li os textos do portal Normas da Receita e do Planalto, impressos em 09/11/2026 e 27/01/2026; **não conferi no DOU**.
- **Não li** os anexos em PDF (IN 2.324, IN 2.333 e IN 2.119, Anexos VI, VIII e XV) nem a IN 2.340 e a IN 2.345 em si; só a redação delas como aparece na IN 2.119 multivigente.
- **Não li** os títulos da IN 2.119 sobre inscrição, alteração e baixa a pedido, nem a IN 1.901, nem a Lei 10.485/2002, nem o art. 121 do Decreto 12.955 (cito a regra como o dicionário a descreve).
- Não li o recibo nem os atos da Receita de nenhuma habilitação real; não há dados de cliente.
- O desenho é proposta minha; nenhuma recomendação foi confirmada pelo contador.

# Origem: documento 190

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Carga dos Anexos Recebidos: IN RFB 2.333, Lei 10.485/2002 e IN RFB 2.324 — Documento 190

*Você enviou em 09/11/2026, sem mensagem, o DOU de 10/07/2026 com a IN 2.333 (com os Anexos I e II), a Lei 10.485/2002 compilada (com os Anexos I e II) e o DOU de 05/05/2026 com a IN 2.324 (com o Anexo Único). Li como resposta à Q189-5. Este documento lê os anexos, propõe a carga e o desenho e faz as perguntas. É **proposta**: **nada foi alterado no dicionário** (revisão 34: 1.135 entidades e 12.739 campos).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **Anexo I da IN 2.333 (motivos de suspensão do CNPJ).** São **21 incisos**, e o inciso XVI tem 4 alíneas: **24 valores**. Hoje o motivo é texto livre. Proponho carregar a lista como domínio com vigência a partir de **10/07/2026** e ligar cada motivo à situação cadastral por **1 entidade filha pequena, com 4 campos**, porque uma inscrição pode ser suspensa por mais de um motivo (Q190-1).
- **Anexo II da IN 2.333 (documentos e orientações por natureza jurídica).** É a lista do que a Receita pede para inscrever e alterar cada tipo de entidade. É atendimento na Receita; **proponho não carregar** (Q190-2).
- **Anexos I e II da Lei 10.485/2002.** O Anexo I tem **51 códigos** (5 com Ex da Tipi) e o Anexo II tem **15 itens**, cada um com restrição de uso ("próprio para" certas máquinas). Servem a **duas regras**: a suspensão do IPI (art. 4º, parágrafo único, da Lei 10.485 e IN 2.324) e o regime de PIS/Cofins dos arts. 3º e seguintes (alíquotas de 1,65% e 7,6%, de 2,3% e 10,8% e de 0%, e retenção na fonte). Proponho **uma lista só**, com **66 linhas provisórias**, no lugar do valor `ipi_suspensao_lei_10485` que eu tinha proposto na Q189-3 (Q190-3).
- **Anexo Único da IN 2.324 (requerimento do registro).** É um formulário de identificação e declaração; todos os dados já existem no cadastro do participante e na habilitação. **Sem campo novo** (Q190-4).
- **Duas portarias vieram na mesma página do DOU.** A **Portaria RFB 703/2026** fixa a jurisdição dos contribuintes do **Confia** por carteira setorial e cita a **IN RFB 2.295/2025**, que parece ser o ato do Confia que a Q187-3 pedia (Q190-6). A Portaria RFB 702/2026 trata do órgão de julgamento de recurso de devedor contumaz; sem mudança.
- **Uma lacuna que apareceu:** a **retenção na fonte do art. 3º, § 3º, da Lei 10.485** (0,1% de PIS e 0,5% de Cofins, quinzenal) não está no dicionário. Proponho desenhar depois, com o contador (Q190-5).
- **Contagem:** este documento propõe **1 entidade e 4 campos**; com os 3 campos do documento 189, a revisão 34 iria a **1.136 entidades e 12.746 campos** se tudo for aprovado.

## 2. O que recebi e como li

| Arquivo | O que é | Como li |
|---|---|---|
| IN RFB 2.333/2026 (DOU 10/07/2026, seção 1, p. 102 e 103) | Substitui os Anexos VI e VIII da IN 2.119 e revoga o art. 57 | Texto e **Anexo I inteiro**. O **Anexo II** é uma tabela longa de várias colunas que o PDF desmonta ao extrair; li o que a tabela é e **não a transcrevi** |
| Lei 10.485/2002 compilada (Planalto, impressa em 09/11/2026) | PIS/Cofins de máquinas, veículos e autopeças; suspensão do IPI (art. 4º altera o art. 5º da Lei 9.826) | Lei inteira e os dois anexos. O texto avisa que "não substitui o publicado no DOU de 4.7.2002" |
| IN RFB 2.324/2026 (DOU 05/05/2026, p. 64) | Suspensão do IPI | Mesmo texto do documento 189; li o **Anexo Único** e o art. 13 |

A mesma página do DOU da IN 2.333 traz ainda a Portaria RFB 702/2026 e a Portaria RFB 703/2026 (seção 6).

## 3. Anexo I da IN 2.333: motivos de suspensão do CNPJ

O art. 37, II, da IN 2.119 manda suspender a inscrição por inconsistência cadastral; o Anexo I (que passa a ser o Anexo VI da IN 2.119) lista os motivos. Os 24 valores, como proponho carregar (resumidos por mim; o texto integral fica no `Fundamento_Legal`):

| Inciso | Motivo (resumido) |
|---|---|
| I | Omissão da identificação do representante (art. 6º da IN 2.119) |
| II | CPF do representante inexistente ou cancelado, titular falecido, nulo ou suspenso |
| III | Omissão do Quadro de Sócios e Administradores (QSA) |
| IV | Divergência entre o QSA e o quadro do órgão de registro (entidades do Anexo V) |
| V | CPF de integrante do QSA (pessoa física) inexistente, cancelado, nulo ou suspenso |
| VI | CNPJ de integrante do QSA (pessoa jurídica) suspenso, inapto, baixado ou nulo |
| VII | Omissão do ente federativo responsável (administração pública) |
| VIII | Omissão da atividade econômica |
| IX | Divergência entre a atividade econômica informada e a constatada |
| X | Atividade sem autorização do órgão competente |
| XI | Omissão, total ou parcial, de endereço |
| XII | Omissão do capital social ou erro na somatória (entidades obrigadas a informar) |
| XIII | Suspensão do registro ou de ato alterador no órgão de registro |
| XIV | CPF do titular da empresa individual como titular falecido, sem a situação especial de inventário |
| XV | Informações cadastrais inválidas, para burlar ou dificultar a localização ou o contato |
| XVI, a | Termo no nome empresarial ou nome fantasia em desacordo com as normas do DREI |
| XVI, b | Termo que reproduz ou imita nome ou sigla de tributo, órgão ou entidade pública, ou marca notoriamente conhecida |
| XVI, c | Termo com caracteres inespecíficos, fragmentação ou substituições alfanuméricas que impedem a identificação |
| XVI, d | Termo que indica incompatibilidade manifesta e relevante com o tipo societário |
| XVII | E-mail que remete ao nome empresarial ou fantasia de outra entidade |
| XVIII | Incompatibilidade manifesta e relevante entre o CNAE e a natureza jurídica, finalidade, nome ou título do estabelecimento |
| XIX | Uso, sem autorização, de endereço ou telefone de terceiro |
| XX | Incompatibilidade entre a capacidade econômica de integrante do QSA e sua participação no capital |
| XXI | Informação cadastral manifestamente falsa, inconsistente ou contraditória com os documentos constitutivos |

**Dicionário hoje.** `Cad_Participante_Situacao_Cnpj` tem `Motivo_Situacao_Cadastral` (texto "como veio da Receita"). Um campo de texto não guarda **mais de um motivo** nem permite filtrar.

**Proposta (Q190-1): 1 entidade e 4 campos, mais 24 valores de domínio.**

| Item | Mudança |
|---|---|
| Domínio `motivo_suspensao_cnpj` (em `Cad_Classe_Sistema`) | 24 valores, `Situacao_Dado` provisório, vigência a partir de **10/07/2026** (data de publicação, art. 3º da IN 2.333), fundamento "IN RFB 2.333/2026, Anexo I (Anexo VI da IN 2.119), inciso X". A lista antiga do Anexo VI **não veio**: o que a Receita informou antes de 10/07/2026 fica no texto livre |
| Entidade nova `Cad_Participante_Situacao_Cnpj_Motivo` | `ID_Participante_Situacao_Cnpj_Motivo` (identidade); `ID_Participante_Situacao_Cnpj_Versao` (referência à versão da situação que tem o motivo); `ID_Motivo_Suspensao` (referência, domínio `motivo_suspensao_cnpj`); `Texto_Origem` (texto, opcional: como a consulta trouxe o motivo) |
| `Motivo_Situacao_Cadastral` | Continua, como texto de origem da situação; a descrição passa a dizer que o motivo estruturado está na entidade filha |

O ERP **não decide o motivo**: quem liga o texto da Receita a um inciso é o contador ou a carga da consulta, e o ERP **avisa** (sem bloquear) quando a situação é suspensa e não há motivo ligado. Como o art. 37 vale só para suspensão, a entidade filha só é usada nessa situação.

## 4. Anexo II da IN 2.333: documentos e orientações

O Anexo II (Anexo VIII da IN 2.119) é uma tabela por **natureza jurídica** (Empresário Individual, sociedades, associações, fundações, consórcios, partidos, condomínios, entidades estrangeiras e outras): para cada uma diz a **data que vale** (registro, transmissão, ato), os **documentos** que acompanham a inscrição e a **base legal** (Código Civil, Lei 6.015, Lei 8.934, Lei 11.107 e outras). Abre com regras sobre o **nome empresarial** (fiel ao ato constitutivo; ME e EPP sem a partícula "ME" ou "EPP"; padrão de nome para os órgãos de partido político).

Isso é o balcão da Receita para inscrever e alterar o CNPJ; o ERP **não faz inscrição**. O que o dicionário já guarda (`Cad_Natureza_Juridica` com vigência) cobre o que o ERP usa. **Proposta (Q190-2): não carregar, sem campo novo.** Se um dia o ERP cadastrar entidade nova para o cliente, o desenho nasce desta tabela.

## 5. Anexos I e II da Lei 10.485/2002

### 5.1 Para que servem

O mesmo par de anexos é citado em **três lugares** da lei:

| Dispositivo | Regra |
|---|---|
| Art. 3º, I e II | Fabricantes e importadores de autopeças dos anexos: PIS 1,65% e Cofins 7,6% nas vendas **para fabricante** dos produtos do art. 1º (ou de autopeças dos anexos para fabricação deles); 2,3% e 10,8% nas vendas a atacadista, varejista ou consumidor |
| Art. 3º, § 2º | **0%** para o atacadista ou varejista que vende esses produtos |
| Art. 3º, §§ 3º a 7º | **Retenção na fonte** de 0,1% (PIS) e 0,5% (Cofins) nos pagamentos de autopeças dos anexos (exceto pneus) feitos por pessoa jurídica fabricante; vale como antecipação; recolhimento até o último dia útil da quinzena seguinte; não se aplica ao optante do Simples nem ao atacadista ou varejista; alcança a industrialização por encomenda |
| Art. 4º, parágrafo único | A suspensão do IPI do art. 5º, § 2º, I, da Lei 9.826 vale **só** para produtos dos anexos destinados à produção dos autopropulsados |

O texto traz em vários artigos a nota "(Vide Lei Complementar nº 214, de 2025) Produção de efeitos": o regime de PIS/Cofins da lei pode ter fim ou mudança pela reforma, e o prazo de cada artigo é matéria do contador (C219).

### 5.2 Anexo I: 51 códigos

Li o anexo em duas colunas e contei **51 linhas** (5 com Ex da Tipi). Ordenei por código para a carga; o anexo não tem ordem. Dois códigos têm nota: 8536.50.90 Ex 01 ("redação dada pelo Decreto nº 6.006, de 2006", e o art. 3º, § 1º, autoriza o Executivo a alterar a relação).

| Nº | NCM (como no anexo) | Nível | Ex da Tipi |
|---:|---|---|---|
| 1 | 68.13 | posição |  |
| 2 | 85.11 | posição |  |
| 3 | 87.07 | posição |  |
| 4 | 87.08 | posição |  |
| 5 | 4016.10.10 | item (NCM completa) |  |
| 6 | 4016.99.90 | item (NCM completa) | Ex 03 e 05 |
| 7 | 7007.11.00 | item (NCM completa) |  |
| 8 | 7007.21.00 | item (NCM completa) |  |
| 9 | 7009.10.00 | item (NCM completa) |  |
| 10 | 7320.10.00 | item (NCM completa) | Ex 01 |
| 11 | 8301.20.00 | item (NCM completa) |  |
| 12 | 8302.30.00 | item (NCM completa) |  |
| 13 | 8407.33.90 | item (NCM completa) |  |
| 14 | 8407.34.90 | item (NCM completa) |  |
| 15 | 8408.20 | subposição |  |
| 16 | 8409.91 | subposição |  |
| 17 | 8409.99 | subposição |  |
| 18 | 8413.30 | subposição |  |
| 19 | 8413.91.00 | item (NCM completa) | Ex 01 |
| 20 | 8414.80.21 | item (NCM completa) |  |
| 21 | 8414.80.22 | item (NCM completa) |  |
| 22 | 8415.20 | subposição |  |
| 23 | 8421.23.00 | item (NCM completa) |  |
| 24 | 8421.31.00 | item (NCM completa) |  |
| 25 | 8431.41.00 | item (NCM completa) |  |
| 26 | 8431.42.00 | item (NCM completa) |  |
| 27 | 8433.90.90 | item (NCM completa) |  |
| 28 | 8481.80.99 | item (NCM completa) | Ex 01 e 02 |
| 29 | 8483.10 | subposição |  |
| 30 | 8483.20.00 | item (NCM completa) |  |
| 31 | 8483.30 | subposição |  |
| 32 | 8483.40 | subposição |  |
| 33 | 8483.50 | subposição |  |
| 34 | 8505.20 | subposição |  |
| 35 | 8507.10.00 | item (NCM completa) |  |
| 36 | 8512.20 | subposição |  |
| 37 | 8512.30.00 | item (NCM completa) |  |
| 38 | 8512.40 | subposição |  |
| 39 | 8512.90.00 | item (NCM completa) |  |
| 40 | 8527.2 | subposição parcial |  |
| 41 | 8536.50.90 | item (NCM completa) | Ex 01 (redação do Decreto 6.006/2006; ver art. 3º, § 1º) |
| 42 | 8539.10 | subposição |  |
| 43 | 8544.30.00 | item (NCM completa) |  |
| 44 | 8706.00 | subposição |  |
| 45 | 9029.20.10 | item (NCM completa) |  |
| 46 | 9029.90.10 | item (NCM completa) |  |
| 47 | 9030.39.21 | item (NCM completa) |  |
| 48 | 9031.80.40 | item (NCM completa) |  |
| 49 | 9032.89.2 | item parcial |  |
| 50 | 9104.00.00 | item (NCM completa) |  |
| 51 | 9401.20.00 | item (NCM completa) |  |

Os códigos de 4 dígitos ou menos precisos (por exemplo 87.08, 8527.2 e 9032.89.2) valem para tudo o que está abaixo; `Cad_Lista_Legal_Item.ID_Classificacao_Mercadoria` já aceita a NCM em qualquer nível.

### 5.3 Anexo II: 15 itens com destino restrito

| Item | NCM | Produto | Próprio(a) para |
|---|---|---|---|
| 1 | 40.09 | Tubos de borracha vulcanizada não endurecida, com acessórios | máquinas e veículos das posições 84.29, 8433.20, 8433.30.00, 8433.40.00, 8433.5 e 87.01 a 87.06 |
| 2 | 84.31 | Partes reconhecíveis como exclusiva ou principalmente destinadas às máquinas | posições 84.29 |
| 3 | 8408.90.90 | Motores | 84.29, 8433.20, 8433.30.00, 8433.40.00 e 8433.5 |
| 4 | 8412.21.10 | Cilindros hidráulicos | 84.29, 8433.20, 8433.30.00, 8433.40.00 e 8433.5 |
| 5 | 8412.21.90 | Outros motores hidráulicos de movimento retilíneo (cilindros) | 84.29, 8433.20, 8433.30.00, 8433.40.00 e 8433.5 |
| 6 | 8412.31.10 | Cilindros pneumáticos | 8701.20.00, 87.02 e 87.04 |
| 7 | 8413.60.19 | Bombas volumétricas rotativas | 84.29, 8433.20, 8433.30.00, 8433.40.00, 8433.5, 8701.20.00, 87.02 e 87.04 |
| 8 | 8414.80.19 | Compressores de ar | 8701.20.00, 87.02 e 87.04 |
| 9 | 8414.90.39 | Caixas de ventilação para veículos autopropulsados | (sem restrição de destino além do próprio texto) |
| 10 | 8432.90.00 | Partes | máquinas das posições 8432.40.00 e 8432.80.00 |
| 11 | 8481.10.00 | Válvulas redutoras de pressão | máquinas e veículos 84.29, 8433.20, 8433.30.00, 8433.40.00, 8433.5 e 87.01 a 87.06 |
| 12 | 8481.20.90 | Válvulas para transmissões óleo-hidráulicas ou pneumáticas | 84.29, 8433.20, 8433.30.00, 8433.40.00 e 8433.5 |
| 13 | 8481.80.92 | Válvulas solenóides | máquinas e veículos 84.29, 8433.20, 8433.30.00, 8433.40.00, 8433.5 e 87.01 a 87.06 |
| 14 | 8483.60.1 | Embreagens de fricção | 84.29, 8433.20, 8433.30.00, 8433.40.00 e 8433.5 |
| 15 | 8501.10.19 | Outros motores de corrente contínua | acionamento elétrico de vidros de veículos autopropulsados |

Cada item vale **só quando próprio para** as máquinas e os veículos da última coluna. O Motor **sugere**; o usuário confirma na linha da operação (a regra da `Restricao_Tecnica`).

### 5.4 Proposta (Q190-3): 66 linhas e nenhum campo novo

`Cad_Lista_Legal_Item` já tem o que precisa. A carga, toda `provisório`:

| Campo | Valor |
|---|---|
| `ID_Tipo_Lista` | `autopecas_lei_10485` (**uma lista só**, usada pelo IPI e pelo PIS/Cofins; substitui o `ipi_suspensao_lei_10485` da Q189-3) |
| `Codigo_Anexo` | "Anexo I" (51 linhas) e "Anexo II, item N" (15 linhas) |
| `ID_Classificacao_Mercadoria` | A NCM em qualquer nível, como no anexo |
| `Restricao_Tecnica` | Anexo I: o **Ex da Tipi**, quando houver ("Ex 03 e 05"). Anexo II: o texto "próprio para" da seção 5.3 |
| `Eh_Excecao` | Falso em todas as linhas (os anexos não têm "exceto") |
| `Fundamento_Legal` | "Lei 10.485/2002, Anexo I (ou Anexo II, item N), cópia compilada do Planalto de 09/11/2026" |
| `Vigencia_Inicio` | **01/11/2002**: o art. 7º da lei dá efeitos a partir do primeiro dia do quarto mês seguinte ao da publicação (4/7/2002). Alterações por decreto (art. 3º, § 1º) ficam para o contador (C219) |
| `ID_Aliquota` | Vazio na carga: a alíquota depende do uso (IPI suspenso, PIS/Cofins do art. 3º), e o Motor busca pela regra geral (D-N199) |

**O que muda no documento 189.** O valor de domínio `ipi_suspensao_lei_10485` sai e entra `autopecas_lei_10485`, para não carregar a mesma lista duas vezes. Os outros cinco valores da Q189-3 ficam como estavam.

**Retenção do art. 3º, § 3º (Q190-5).** Não achei no dicionário a retenção de 0,1% e 0,5% do fabricante (`Cad_Retencao_Federal_Parametro` hoje tem as retenções do Mafon, por órgão pagador, e os campos `Percentual_Pis` e `Percentual_Cofins` serviriam, mas o `Ente_Pagador` não cabe). Proponho **não desenhar agora**: pergunto ao contador (C219) como ele quer ver essa retenção e desenho depois.

## 6. Anexo Único da IN 2.324 e as duas portarias

### 6.1 Requerimento de registro (Anexo Único da IN 2.324)

O formulário "Requerimento de registro para pessoa jurídica preponderantemente exportadora, regime de suspensão do IPI" tem: identificação da pessoa jurídica (CNPJ), endereço, representante legal (nome, CPF e telefone), a declaração de que cumpre o art. 29 da Lei 10.637 e de que está ciente das penas por falsidade, a assinatura e o carimbo de recepção da Receita. O art. 13 lista os documentos que o acompanham: ato constitutivo; relação de sócios e administradores com CPF; relação das pessoas jurídicas sócias com CNPJ; declaração das condições do art. 12 com comprovantes; **relação dos principais fornecedores** (nome, CNPJ, endereço e valor adquirido no ano anterior).

Tudo isso é dado que o ERP **já tem** (participante, endereço, representante, quadro societário) ou é documento que se entrega na Receita. O ERP **só registra** o ADE de concessão no `Numero_Habilitacao` (documento 189). **Proposta (Q190-4): sem campo novo.** A relação de principais fornecedores é um relatório possível sobre as notas de entrada do ano anterior, se você quiser, em outro documento.

### 6.2 Portaria RFB 703/2026: jurisdição do Confia

Fixa que os contribuintes do **Programa de Conformidade Cooperativa Fiscal (Confia)** ficam sob a jurisdição de quatro unidades, conforme a **carteira setorial** do Anexo Único: **DRF Manaus (12 carteiras), DRF Salvador (14), DRF Florianópolis (10) e Deope São Paulo (19)**, num total de **55 carteiras**. Os contribuintes que já estavam na Deinf/SPO e na Demac/RJO ficam onde estão (art. 3º). Cita a **IN RFB 2.295/2025** e os Comitês Permanentes da Portaria RFB 658/2026.

Para o ERP isso é informação de quem atende o contribuinte, não regra de cálculo. **Proposta (Q190-4): não criar campo**; a carteira e a unidade ficam registradas só neste documento e no 14. Se você quiser mostrar ao usuário "sua carteira é X, atendida por Y", é uma tabela de 55 linhas, e eu desenho.

**A IN 2.295/2025 muda a Q187-3.** Perguntei se você tinha o ato da Receita que regulamenta o Confia (LC 225, art. 29). A portaria diz que a regra do programa está na IN 2.295/2025. **Não a li.** Proponho que você a envie (Q190-6) para eu conferir contra o desenho do Confia dos documentos 185 e 187.

### 6.3 Portaria RFB 702/2026

Altera a Portaria RFB 309/2023 (contencioso administrativo): os recursos de quem for **qualificado definitivamente como devedor contumaz** vão às turmas recursais, e o órgão se define pela situação do sujeito passivo **na data do recurso** (art. 2º, § 2º); a qualificação ou o seu afastamento não muda o órgão de recurso já interposto (§ 3º). O dicionário tem `Mov_Condicao_Devedor_Contumaz`; o processo administrativo fiscal não é do ERP. **Sem mudança.**

## 7. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Q190-1: `Cad_Participante_Situacao_Cnpj_Motivo` | 1 | 4 |
| Q190-1: 24 valores de domínio `motivo_suspensao_cnpj` | 0 | 0 |
| Q190-3: 66 linhas de carga em `Cad_Lista_Legal_Item` (troca de nome do valor da Q189-3) | 0 | 0 |
| **Total do documento 190** | **1** | **4** |

Sobre a revisão 34 (1.135 entidades e 12.739 campos): **1.136 entidades e 12.746 campos** se você aprovar os documentos 189 e 190 inteiros (3 campos do 189 e 4 do 190). A revisão 34 segue intacta até o "consolidar". As cargas (24 valores e 66 linhas) não contam como campos.

## 8. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q190-1** | Carregar os **24 motivos** do Anexo I da IN 2.333 como domínio `motivo_suspensao_cnpj` (provisório, a partir de 10/07/2026) e criar a entidade filha `Cad_Participante_Situacao_Cnpj_Motivo` (**4 campos**) para ligar mais de um motivo a cada situação suspensa? | **Sim** |
| **Q190-2** | O **Anexo II da IN 2.333** (documentos por natureza jurídica) fica **fora** do ERP, sem carga? | **Sim, fora** |
| **Q190-3** | Carregar os **Anexos I e II da Lei 10.485** (51 + 15 = 66 linhas, provisórias, vigência 01/11/2002) em **uma lista só**, `autopecas_lei_10485`, no lugar do `ipi_suspensao_lei_10485` da Q189-3? | **Sim** |
| **Q190-4** | O **Anexo Único da IN 2.324** e a **carteira setorial do Confia** (Portaria 703) ficam **sem campo novo**? | **Sim, sem campo** |
| **Q190-5** | A **retenção do art. 3º, § 3º, da Lei 10.485** (0,1% PIS e 0,5% Cofins) fica para ser desenhada depois, com a resposta do contador (C219)? | **Sim, depois** |
| **Q190-6** | Você pode enviar a **IN RFB 2.295/2025** (Confia) e a Portaria RFB 658/2026, para fechar a Q187-3? | **Enviar** quando puder |

## 9. Perguntas para o contador

Entram no **documento 188**, na Parte 6, e não aqui (D-N501): **C219**, sobre a lista da Lei 10.485 (conferência com decretos e Tipi atual, vigência de cada uso até a reforma, relação com a tabela 4.3.10 da EFD-Contribuições e como ver a retenção do art. 3º, § 3º); **C220**, sobre os motivos de suspensão do CNPJ (como a Receita informa o motivo, se vem mais de um e o que vale antes de 10/07/2026).

## 10. Limites do que eu li

- O **Anexo I da IN 2.333** e o **Anexo Único da IN 2.324** vieram do DOU; a **Lei 10.485** é a cópia compilada do Planalto, **não** o DOU, e traz só as alterações que o Planalto registra. Por regra da Fase 0, toda carga sai `provisório` até o contador conferir.
- Não transcrevi o **Anexo II da IN 2.333**: o PDF extrai a tabela em colunas misturadas, e uma transcrição minha poderia trocar a base legal de uma natureza por outra. Li o que ele é e a estrutura.
- Contei os 51 códigos do Anexo I a partir das duas colunas do PDF; a ordem original não é crescente e eu ordenei. Conferi a contagem por página (18 na página 3 e 33 na página 4).
- **Não conferi** se os códigos do anexo existem na Tipi e na NCM atuais, nem decretos que tenham alterado a relação depois de 2006 (art. 3º, § 1º).
- **Não li** a IN 2.295/2025, a Portaria RFB 658/2026 nem o resto do DOU além das duas portarias da mesma página.
- O desenho é proposta minha; nenhuma recomendação foi confirmada pelo contador.

# Origem: documento 191

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Respostas aos Documentos 189 e 190, o Liga e Desliga do IPI e a IN RFB 2.295 (Confia) — Documento 191

*Você respondeu em 09/11/2026 às perguntas dos documentos 189 e 190 e enviou três PDFs sem mensagem: a IN RFB 2.295/2025 (Confia), um ADE da DRF/SOR nº 658/2026 e uma portaria nº 658 de 2021. Este documento registra as respostas, desenha o que a Q189-3 mudou ("ligar e desligar o IPI a partir de um momento"), confere a IN 2.295 contra o dicionário e lê o ADE. É **proposta**: **nada foi alterado no dicionário** (revisão 34: 1.135 entidades e 12.739 campos).*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

- **Respostas registradas (D-N513):** Q189-1, Q189-2, Q189-4 e Q190-1 a Q190-5 "Sim"; Q189-5 "Fechado"; **Q189-3 com ajuste**: o IPI pode ser prorrogado e precisa ter um **liga e desliga a partir de uma data**. Tudo entra no próximo "consolidar", com o ajuste da Q189-3 desenhado abaixo.
- **Liga e desliga do IPI (seção 3):** o dicionário já tem o mecanismo: `Cad_Empresa_Modulo_Opcional` guarda, por empresa ou filial, `Habilitado` verdadeiro ou falso **com vigência**. Proponho **2 valores novos** no domínio `modulo_fiscal_opcional`, sem campo nem entidade nova. Você precisa confirmar o alcance (Q191-1).
- **IN RFB 2.295/2025 (Confia):** a multivigente tem as alterações das INs 2.317 (vigência 09/04/2026, o bônus da CSLL) e 2.328 (18/06/2026, troca "certificação" por **admissão**). **Confere** com o desenho do bônus dos documentos 185 e 187 (percentuais, limites, 12 meses, +1 ponto até 3%, fora da estimativa mensal, ECF e DCTFWeb). **Corrige duas leituras minhas**: o bônus do Confia é revogado **a partir do período de apuração** em que sai o ADE de exclusão (e não "até o fim do mês", que é regra do Sintonia), e os 12 meses do primeiro bônus contam **da publicação do ADE de admissão**, não do selo.
- **Acrescenta:** 2 campos em `Cad_Empresa_Programa_Conformidade` (data do ADE de admissão e data do fato da exclusão), 4 motivos de exclusão novos, 1 valor de origem de parcelamento (o plano de regularização do art. 34) e 3 avisos (devedor contumaz, 12 meses e 60 dias).
- **ADE DRF/SOR 658/2026 (REIDI):** é uma habilitação real. Confere com `Cad_Habilitacao_Regime_Especial`, com **1 lacuna** (a data de conclusão do projeto, que dispara o pedido de cancelamento em 30 dias) e **1 dúvida para o contador** (o prazo de 5 anos conta da habilitação, não da aprovação do projeto).
- **Dois arquivos podem estar errados:** a "Portaria 658" que veio é a Portaria da **Casa Civil de 2021 sobre entrada no país na pandemia** (revogada); a Portaria que a 703/2026 cita é a **Portaria RFB 658/2026** (comitês do Confia). Proponho dispensar (Q191-8).
- **Contagem:** este documento propõe **0 entidades e 3 campos** (1 a mais que o documento 189 sozinho). Aprovados os documentos 189, 190 e 191: **1.136 entidades e 12.749 campos**.

## 2. O que você respondeu e como entra

| Pergunta | Sua resposta | Como registro |
|---|---|---|
| Q189-1 | Sim | Carga das 5 situações cadastrais do art. 9º da IN 2.119 em `situacao_cadastral_cnpj`, provisória |
| Q189-2 | Sim | 3 campos e aviso do Motor para a inidoneidade do art. 51 da IN 2.119 |
| Q189-3 | "Pode ser prorrogado o IPI, tenho que deixar ele como eu ligar e desligar ele a partir de um momento" | **Aprovada com ajuste:** os 6 valores de domínio, a descrição e os 4 avisos entram, e o IPI ganha o liga e desliga da seção 3. O valor `ipi_suspensao_lei_10485` virou `autopecas_lei_10485` (Q190-3) |
| Q189-4 | Sim | Repetro-Industrialização continua gancho |
| Q189-5 | Fechado | Fechada com o envio dos anexos (documento 190) |
| Q190-1 | Sim | 24 motivos de suspensão do CNPJ e a entidade filha `Cad_Participante_Situacao_Cnpj_Motivo` (4 campos) |
| Q190-2 | Sim | Anexo II da IN 2.333 fora do ERP |
| Q190-3 | Sim | 66 linhas da Lei 10.485 em `autopecas_lei_10485`, provisórias |
| Q190-4 | Sim | Anexo Único da IN 2.324 e carteira do Confia sem campo novo |
| Q190-5 | Sim | Retenção do art. 3º, § 3º, da Lei 10.485 fica para depois, com o contador |
| Q190-6 | Enviou a IN 2.295/2025 | Lida na seção 4; a Q187-3 fica **fechada**. A Portaria RFB 658/2026 não veio (seção 6) |

## 3. Liga e desliga do IPI

### 3.1 Como leio a sua resposta

"Pode ser prorrogado o IPI" tem duas leituras, e o desenho cobre as duas com o mesmo mecanismo:

1. **A suspensão do IPI da IN 2.324** (e a lista da Lei 10.485) pode ter o prazo prorrogado: não posso gravar uma data final fixa no sistema.
2. **O IPI como tributo** pode continuar sendo cobrado depois do momento em que a reforma o reduz: o usuário precisa poder ligar ou desligar a apuração do IPI a partir de uma data.

**Dicionário hoje.** `Cad_Empresa_Modulo_Opcional` já é exatamente isso: empresa (e filial, se for o caso), módulo, `Habilitado` (verdadeiro liga, falso desliga sem apagar o histórico), `Ato_Habilitacao` e vigência. Cada mudança abre uma versão nova. O domínio `modulo_fiscal_opcional` é aberto (já tem os módulos do Bloco K, do DF, da sub-apuração, da EFD e da ECD).

### 3.2 Proposta (Q191-1): 0 entidades, 0 campos, 2 valores de domínio

| Valor novo em `modulo_fiscal_opcional` | O que liga e desliga |
|---|---|
| `ipi_suspensao` | As hipóteses de suspensão da IN 2.324 (arts. 2º a 19): o Motor só oferece a suspensão, a lista `autopecas_lei_10485` e os textos da nota quando o módulo está ligado na data do fato. Desligado, a saída segue com o IPI normal |
| `ipi_apuracao` | A apuração e o destaque do IPI da empresa ou da filial: o Motor só calcula o IPI quando ligado. Desligado a partir de uma data, as notas dessa data em diante saem sem IPI e o EFD-ICMS/IPI não gera os blocos do IPI para o período |

**Regras (todas avisos, sem bloqueio, como o resto do ERP):**

- A data de corte é a do **fato** (emissão, entrada ou saída), nunca a data em que o usuário mexeu no cadastro: ligar ou desligar com data retroativa **avisa** que há notas já emitidas no período.
- A **prorrogação legal** não pede código: o dado legal (lista, alíquota e regime) tem `Vigencia_Fim`, e prorrogar é abrir uma versão nova com o fim novo. O ERP **avisa** quando o fim legal que ele tem já passou e o módulo continua ligado, para o contador conferir se houve prorrogação.
- O que o módulo desligado **não apaga**: as notas e os créditos já registrados continuam como estão.

**O que o módulo `ipi_apuracao` não decide:** a alíquota do IPI em 2027 em diante (a redução da reforma e a exceção dos produtos que concorrem com os da Zona Franca) continua dado com vigência em `Cad_Aliquota` e na lista do IS e do IPI (D-N295). O liga e desliga é a **chave da empresa**; a alíquota continua sendo o **dado**. Se você só queria o liga e desliga da suspensão, o valor `ipi_apuracao` sai e nada mais muda.

## 4. IN RFB 2.295/2025: o Confia

Publicada no DOU de 08/12/2025 (p. 89), visão multivigente com a **IN 2.317** (25/03/2026, vigência **09/04/2026**) e a **IN 2.328** (17/06/2026, vigência **18/06/2026**). Os Anexos I (autoavaliação), II (Termo de Compromisso) e III (Plano de Trabalho) são PDFs que **não vieram**; o Anexo IV lista 20 ADEs do piloto de 2024.

### 4.1 O que confere com o dicionário

| Dispositivo | O que diz | Dicionário | Resultado |
|---|---|---|---|
| Art. 5º, XIII e § 4º | Bônus de 1% da CSLL à vista até o vencimento; +1 ponto a cada 12 meses de selo, até 3%; limites de R$ 250 mil, R$ 500 mil e R$ 1 milhão por ano; não vale para estimativa mensal; informado na ECF e confessado na DCTFWeb; fora da base de qualquer tributo | `Cad_Parametro_Bonus_Adimplencia` e `Mov_Bonus_Adimplencia_Csll` | **Confere** |
| Art. 5º, § 5º | A parcela não aproveitada não passa para o período seguinte | `Valor_Bonus_Nao_Aproveitado` | **Confere** |
| Art. 5º, § 3º | Valor devido da CSLL é o apurado no lucro real, presumido ou arbitrado | `Valor_Csll_Devida` | **Confere** |
| Art. 47, § 3º | Readmissão só depois de **2 anos** do ADE de exclusão | Aviso da Q187-2 | **Confere** (agora com o texto do próprio Confia) |
| Art. 45, I e II, a, b, f | Exclusão a pedido, por princípios, por critérios, por simulação | `motivo_exclusao_programa`: `a_pedido`, `descumpriu_principios`, `deixou_criterios_de_adesao`, `ma_fe_fraude_ou_simulacao` | **Confere** |
| Art. 21 | A admissão é por ADE da Comac, publicado no DOU; não homologa as informações | `Numero_Ato_Admissao` | Confere, mas falta a **data** (4.2) |
| Art. 2º e 20 a 21 (IN 2.328) | O termo passa de "certificação" para **admissão** | `Numero_Ato_Admissao`, `admitida` | Confere; só a **descrição** de `ID_Empresa` ainda diz "admitida ou certificada" |

### 4.2 O que corrige ou acrescenta

**1. Quando começa a contar o bônus do Confia (art. 5º, § 4º, III).** O primeiro bônus só vem **depois de 12 meses da publicação do ADE de admissão**; os pontos adicionais (IV) contam por período de 12 meses de selo. O dicionário conta tudo de `Data_Concessao_Original`, a data do selo, e **não guarda a data do ADE**. Proposta: **+1 campo** `Data_Ato_Admissao` (data da publicação do ADE no DOU) em `Cad_Empresa_Programa_Conformidade`; o Motor **avisa** se há bônus antes de 12 meses dela. Os 12 meses do primeiro bônus passam a ser o maior entre a data do ADE e a do selo, para o contador decidir (C221).

**2. Quando o bônus acaba (art. 5º, § 4º, V).** O bônus é revogado **a partir do período de apuração** em que o ADE de exclusão é publicado. Isso **corrige a Q187-1**, em que eu estendi ao Confia a regra do Sintonia ("o selo vale até o fim do mês do cancelamento"). Para o Confia: a apuração (trimestre ou ano) que contém a data de publicação do ADE de exclusão **já não tem bônus**. O Sintonia continua com a regra dele. Proposta: a regra do Motor passa a ser **por programa** (aviso, como já aprovado).

**3. Efeitos da exclusão (art. 47, caput e § 1º).** Pela redação da IN 2.317, a exclusão produz efeitos **desde a data do fato** que a motivou, formalizada por ADE; **depois** da publicação do ADE a fruição dos benefícios é interrompida e voltam as **majorações de multa** (art. 44, §§ 1º e 2º, da Lei 9.430). O campo `Data_Ato_Exclusao` do dicionário mistura as duas datas na descrição ("data do ato; termo inicial na data do fato"). Proposta: `Data_Ato_Exclusao` fica como **a publicação do ADE** e entra **+1 campo**, `Data_Fato_Exclusao` (a data do fato que motivou). Com isso, o total do item é **2 campos** (este e o do item 1) em `Cad_Empresa_Programa_Conformidade`.

**4. Motivos de exclusão (art. 45, II).** Três motivos da lista do art. 45, II, **não existem** no domínio `motivo_exclusao_programa`, mais um sobre o selo. Proposta: **+4 valores** de domínio, sem campo:

| Valor novo | Dispositivo |
|---|---|
| `plano_trabalho_nao_cumprido` | Art. 45, II, c: não pactuar, não renovar periodicamente ou não cumprir o Plano de Trabalho |
| `inconformidade_tributaria_nao_corrigida` | Art. 45, II, d: não corrigir inconformidades tributárias identificadas |
| `falha_governanca_nao_corrigida` | Art. 45, II, e: não corrigir falhas de gestão e de governança tributária |
| `uso_indevido_selo` | Art. 45, II, g (IN 2.317): uso indevido do selo, nos termos do manual da marca |

**5. Devedor contumaz (art. 5º-A, IN 2.317).** Enquanto admitido no Confia, o contribuinte **não está sujeito à qualificação de devedor contumaz**, nos termos da legislação específica. O dicionário tem `Mov_Condicao_Devedor_Contumaz` e `Cad_Empresa_Programa_Conformidade` sem ligação entre eles. Proposta: **aviso** do Motor quando houver condição de contumácia aberta para empresa com Confia **admitida** na data (sem bloqueio, sem campo): quem decide o efeito é a Receita.

**6. Confissão sem multa nos 60 dias (art. 21, § 3º).** Em até **60 dias da publicação do ADE de admissão**, o contribuinte pode confessar crédito não constituído e pagar tributo e juros, **sem multa de mora nem de ofício** (medida do art. 7º, § 1º, II, da Lei 14.689). Com a `Data_Ato_Admissao`, o ERP **avisa** o prazo de 60 dias. Sem campo novo.

**7. Plano de regularização (art. 34).** Se há concordância sobre a questão tributária, o contribuinte pode pagar **30% de entrada** e o saldo em até **60 parcelas** mensais, com Selic acumulada desde o mês seguinte ao da consolidação e **1%** no mês do pagamento; sem multa de mora se paga nos prazos; **confissão irrevogável e irretratável** (§ 4º). O prazo de reconhecimento do débito pode ser de até 120 dias (art. 33, § 5º). O dicionário tem `Mov_Parcelamento_Tributario` com o domínio `origem_parcelamento_tributario`. Proposta: **+1 valor** `plano_regularizacao_confia`, sem campo; o ERP só registra as parcelas, e as regras (30%, 60, Selic) ficam como texto do fundamento (C221).

**8. Coisas da norma que o ERP não precisa guardar.** Etapas da admissão, vagas, autoavaliação, Plano de Trabalho anual (de 1º de janeiro a 31 de dezembro), pontos focais, reuniões, Fórum de Diálogo, renovação cooperativa de CND, sigilo e recursos são **processo da Receita e do contribuinte**; o ERP **só registra** a admissão, o selo, a exclusão e o bônus. O ponto focal do contribuinte e o substituto (art. 14, II) são pessoas que o cadastro de contatos já comporta.

**9. Fechamento da Q187-3.** O ato do Confia que a LC 225 (art. 29) pedia é a **IN 2.295/2025**, com as INs 2.317 e 2.328. A Q187-1 fica corrigida pelo item 2.

## 5. ADE DRF/SOR nº 658/2026: um REIDI real

**O que é.** Ato Declaratório Executivo da DRF/SOR, de 14/04/2026 (DOU de 15/04/2026, p. 55), que concede a habilitação ao REIDI a uma pessoa jurídica para um projeto aprovado por portaria do Ministério de Minas e Energia (Portaria nº 3.033/SNTP/MME, de 15/12/2025), com previsão de conclusão em 30/01/2026. Cita os arts. 646 a 663 da **IN RFB 2.121/2025** (que **não li**) e o Decreto 6.144/2007.

| O que o ato diz | Dicionário (`Cad_Habilitacao_Regime_Especial`) | Resultado |
|---|---|---|
| Habilitação ao REIDI do titular do projeto (CNPJ) | `ID_Participante_Titular`, `Tipo_Habilitacao` = habilitação | Confere |
| Número e data do ADE | `Numero_Habilitacao`; a data é o início da vigência | Confere |
| Projeto aprovado por portaria do ministério (número e data) | `Numero_Ato_Aprovacao` e `Data_Aprovacao_Projeto` | Confere |
| **Previsão de conclusão** do projeto (30/01/2026) | **Sem campo** | **Lacuna** |
| Art. 2º: benefício nas aquisições, locações e importações **no período de 5 anos contados da data da habilitação** | `Data_Aprovacao_Projeto`: "o período entre a aprovação do projeto e a habilitação é acrescido aos 5 anos" | **Dúvida:** o ADE não fala em acréscimo (C222) |
| Art. 3º: concluída a participação, **cancelar a habilitação em 30 dias** do adimplemento, sob pena de sanção | `Situacao_Habilitacao` (cancelada) | Falta a **data** que dispara o prazo |
| Art. 4º: cancelamento de ofício se faltar requisito | `Situacao_Habilitacao` | Confere |

**Proposta (Q191-7): +1 campo** `Data_Conclusao_Projeto` (data, opcional) em `Cad_Habilitacao_Regime_Especial`: a prevista no ADE, atualizada pela real; o Motor **avisa** o prazo de 30 dias para pedir o cancelamento. O ERP não pede o cancelamento.

**Observação.** O ato traz o nome e o CNPJ de uma empresa real, mas é publicação oficial; não uso nenhum dado dele na carga nem em exemplo do dicionário.

## 6. Os dois outros arquivos

- **"Portaria-658-21-ccvimpressao.pdf"** é a **Portaria nº 658, de 5 de outubro de 2021, da Casa Civil**, que fixava medidas excepcionais de entrada no país por causa da covid-19, **revogada** pela Portaria 660/2021. **Não tem relação com o ERP**; deve ter vindo da busca pelo número 658. Não usei.
- A que a Portaria RFB 703/2026 cita (art. 4º) é a **Portaria RFB nº 658, de 9 de março de 2026**, dos Comitês Permanentes do Confia, que conduzem os Planos de Trabalho. É processo interno da Receita e **não muda o ERP**. Proponho dispensá-la (Q191-8).

## 7. Contagem

| Item | Entidades | Campos |
|---|---|---|
| Q191-2: `Data_Ato_Admissao` e `Data_Fato_Exclusao` em `Cad_Empresa_Programa_Conformidade` | 0 | 2 |
| Q191-7: `Data_Conclusao_Projeto` em `Cad_Habilitacao_Regime_Especial` | 0 | 1 |
| Q191-1: 2 valores em `modulo_fiscal_opcional` | 0 | 0 |
| Q191-5: 4 valores em `motivo_exclusao_programa` | 0 | 0 |
| Q191-6: 1 valor em `origem_parcelamento_tributario` | 0 | 0 |
| Avisos do Motor (devedor contumaz, 12 meses, 60 dias, REIDI 30 dias) | 0 | 0 |
| **Total do documento 191** | **0** | **3** |

Sobre a revisão 34 (1.135 entidades e 12.739 campos): os documentos 189 e 190, que você aprovou, somam **1 entidade e 7 campos** (1.136 e 12.746); com o 191, **1.136 entidades e 12.749 campos**. Nada entra antes do "consolidar".

## 8. Perguntas para você

| Nº | Pergunta | Minha recomendação |
|---|---|---|
| **Q191-1** | O liga e desliga do IPI é o módulo opcional por empresa e filial, com data de início e fim, com **2 valores novos** (`ipi_suspensao` e `ipi_apuracao`)? Ou você só queria o da suspensão da IN 2.324? | **Os dois valores** |
| **Q191-2** | Criar `Data_Ato_Admissao` e `Data_Fato_Exclusao` em `Cad_Empresa_Programa_Conformidade` (2 campos), com os avisos de 12 meses e de 60 dias? | **Sim** |
| **Q191-3** | A regra do bônus do Confia passa a ser **por programa**: o Confia perde o bônus a partir do período de apuração do ADE de exclusão (corrige a Q187-1) e o Sintonia segue com o fim do mês? | **Sim** |
| **Q191-4** | Aviso do Motor quando há condição de devedor contumaz para empresa com o Confia admitido (art. 5º-A)? | **Sim**, só aviso |
| **Q191-5** | Acrescentar os 4 motivos de exclusão do art. 45, II, c, d, e e g? | **Sim** |
| **Q191-6** | O plano de regularização do Confia (art. 34) entra como valor `plano_regularizacao_confia` do parcelamento tributário, sem campo? | **Sim** |
| **Q191-7** | Criar `Data_Conclusao_Projeto` na habilitação do REIDI, com aviso de 30 dias para pedir o cancelamento? | **Sim** |
| **Q191-8** | Dispensar a Portaria RFB 658/2026 (comitês do Confia) e descartar a Portaria da Casa Civil de 2021 que veio no lugar? | **Dispensar** |

## 9. Perguntas para o contador

Entram no **documento 188**, na Parte 6, e não aqui (D-N501): **C221**, sobre o Confia (de quando contam os 12 meses do primeiro bônus, o prazo de confissão de 60 dias e o plano de regularização do art. 34); **C222**, sobre o prazo de 5 anos do REIDI (da habilitação, como diz o ADE, ou com o acréscimo desde a aprovação do projeto, como o dicionário descreve).

## 10. Limites do que eu li

- A IN 2.295 é a visão multivigente do portal Normas da Receita ("este texto não substitui o publicado oficialmente"); **não conferi no DOU**. Li o texto inteiro, mas o PDF traz a redação antiga e a nova lado a lado; usei a **vigente** (INs 2.317 e 2.328). Os Anexos I a III são PDFs que não vieram; o Anexo IV é só uma lista de 20 ADEs de 2024.
- **Não li** a IN RFB 2.121/2025 (que o ADE cita), o Decreto 6.144/2007, a Lei 14.689/2023 nem a Portaria RFB 658/2026.
- O ADE do REIDI é de **uma** habilitação; não tiro dele regra geral, só confiro os campos.
- O desenho do liga e desliga é proposta minha, e a leitura da sua resposta (seção 3.1) precisa da sua confirmação na Q191-1.
- Nenhuma recomendação foi confirmada pelo contador.

