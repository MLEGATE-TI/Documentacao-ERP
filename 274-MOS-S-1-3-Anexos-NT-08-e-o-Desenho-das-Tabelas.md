# MOS S-1.3 (até a NO 13/2026), Leiautes da NT 08/2026 e o desenho das tabelas — Documento 274

*Você mandou o **Manual de Orientação (MOS) S-1.3** consolidado até a Nota Orientativa nº 13 (e o consolidado até a nº 12, com marcações), os **Leiautes** (NT 07/2026 revisão de 20/10/2026 e NT 08/2026), a **NT 08/2026** com o **Anexo I (Tabelas)** e o **Anexo II (Regras de validação)**, os **esquemas XSD** de 14/12/2026 e 18/01/2027 e dois pacotes de código aberto (`sped-esocial` e `esociallib`). **Li o MOS nos itens que as notas nº 12 e nº 13 citam para as quatro tabelas que o ERP importa, as regras do Anexo II e as Tabelas 08, 10, 11, 12 e 22.** **Nada foi aplicado ao dicionário** (revisão 67: 1.289 entidades, 15.169 campos, 3.846 referências). Há **três perguntas novas** (Q270-9, Q270-10 e Q274-1), a **Q270-8 foi ampliada** e uma pergunta ao contador (C377, proposta).*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

1. **O que as notas nº 12 e nº 13 mudaram não quebra nenhum dos documentos 263, 265, 267 e 270.** O MOS **confirma** o desenho de S-1000 (período, alteração, exclusão, isenção), S-1005 e S-1010 e **não traz mudança de esquema** (só `indSiafi` no S-1000 e os códigos de salário-paternidade no S-1010, que o dicionário já tem, revisões 19 e 28).
2. **O Anexo II e as Tabelas trazem conferências que os documentos não tinham** (seções 3 a 5): **13 naturezas jurídicas não podem ser empregador**; **classificação 70 e 85** têm condição própria; **para administração pública só valem 80, 85 e 99**; e, no S-1020, o **tipo de lotação** e o **FPAS** têm de ser compatíveis com a classificação do S-1000 (**Tabelas 12 e 22**). O documento 265 dizia que isso não estava conferido porque eu não tinha o manual; **agora tenho**.
3. **O `tpAmb` tem cinco valores, não dois** (1 produção, 2 produção restrita, 7 validação, 8 teste, 9 desenvolvimento): a **Q270-8 passa a cobrir 2, 7, 8 e 9**.
4. **Caso novo: a Justiça do Trabalho pode ter enviado o primeiro S-1000 do empregador, incompleto** (MOS S-1000, itens 14 e 14.1). Depois o empregador **altera** esse evento. Pelo desenho atual (RM3) a alteração sem inclusão é barrada (`empregador_nao_cadastrado`): **Q270-9**.
5. **PIS/Pasep sobre a folha: a partir de 01/2027 o eSocial deixa de apurar** (MOS S-1010, item 21.3). **Não sei de onde passa a vir a obrigação**: pergunta ao contador (C377, proposta).
6. **Não li o código aberto** (seção 8): conferi só o que o manual e as tabelas dizem.

# 2. O que li

- **MOS S-1.3 consolidado até a NO 13/2026** (txt do PDF): S-1000 (itens 1 a 14.1), S-1005 (1.1 a 1.6 e 4.3), S-1010 (2.1, 7.2, 15 a 15.4, 21 a 21.3, 24 e 24.1) e S-1020 (1.6, 2.1 a 5.1). **O consolidado até a NO 12 com marcações** (dois arquivos idênticos) **serviu de conferência**: não comparei as marcações item a item.
- **Anexo II (Regras)**: `REGRA_VALIDA_EMPREGADOR`, `REGRA_VALIDA_CNPJ`, `REGRA_INFO_EMP_VALIDA_CLASSTRIB_NATJURID`, `REGRA_INFO_EMP_PERIODO_CONFLITANTE`, `REGRA_INFO_EMP_VALIDA_DTINICIAL`, `REGRA_VALIDA_DT_FUTURA`, `REGRA_TAB_PERMITE_EXCLUSAO`, `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS` e `REGRA_REMUN_CATEG_COMPATIVEL_TPLOTACAO` (texto integral).
- **Anexo I (Tabelas)**: **08** (classificação tributária), **09** (tipos de arquivo), **10** (tipos de lotação), **11** (categoria × classificação × lotação), **12** (lotação × classificação) e **22** (FPAS × classificação).
- **Leiautes**: o campo `tpLotacao` do S-1020 (validação «compatível com a classificação do S-1000, conforme Tabela 12»).
- **Esquemas XSD**: os pacotes de 14/12/2026 e 18/01/2027 são **idênticos** entre si; só `evtInfoEmpregador` (`indSiafi`) e `evtTabRubrica` (códigos de salário-paternidade) diferem do pacote de 01/12/2026, **como já constava** nos documentos 263 e 270.

# 3. S-1000: o que o MOS e o Anexo II dizem

| Item | O que diz | Efeito no documento 270 |
|---|---|---|
| 7.1 | Natureza da **administração pública federal** (101-5, 104-0, 107-4, 116-3, 134-1): `nrInsc` com **14 posições**; nos demais casos, 8 | **Já está** (conferência 11) |
| 7.2 | `cnpjEFR` obrigatório para natureza da administração pública | **Já está** (conferência 6) |
| 7.3 e 7.4 | Órgão público: **forma unificada** (um S-1000 e as unidades no S-1005, **mas cada CNPJ raiz ainda envia o seu S-1000**) ou **não unificada**. Na federal, vale também para CNPJ de mesma raiz | **Limite**: a regra «a raiz do CNPJ é a do participante da matriz» (RM2) vale para o S-1000; **o S-1005 do órgão público com unidade de outra raiz não foi conferido** (seção 7). A Mlegate é empresa privada: não bloqueia |
| 7.5 | Natureza da administração pública: `classTrib` só **80, 85 ou 99** (99 para direito privado, 80 para entidade beneficente, 85 para as demais) | **Nova conferência** (Q270-10) |
| 7.6 e 12.1 | `indOptRegEletron` só se `iniValid` for **anterior a 02/2026** | **Já está** (conferência 5) |
| 7.8 | Órgão federal com Siafi: **novo S-1000 com `iniValid` 01/01/2027** com `indSiafi` | **Já está** (conferência 12); a `REGRA_VALIDA_DT_FUTURA` explica por que só se envia a partir de 2027 |
| 11.1 | `dtTrans11096`: depois de 21/11/2005 e não futura | **Já está** (conferência 7) |
| 14 e 14.1 | A **Justiça do Trabalho** pode enviar o **primeiro S-1000 incompleto**; o empregador **altera** depois | **Q270-9** |
| `REGRA_VALIDA_EMPREGADOR` | Com CNPJ, **não pode ser empregador** quem tem natureza **119-8, 212-7, 228-3, 303-4, 310-7, 323-9, 324-7, 329-8, 402-2, 408-1, 409-0, 411-1 ou 412-0**; o CNPJ tem de existir na RFB | **Nova conferência** (a da natureza; a da RFB o ERP não faz): Q270-10 |
| `REGRA_INFO_EMP_VALIDA_CLASSTRIB_NATJURID` (a) e (b) | **70** só com `tpInsc` 1 e `nrInsc` **07752497**; **85** só com natureza do **grupo 1** (administração pública) | **Nova conferência**: Q270-10 |
| mesma regra (c) e (d) | Mudar a classificação (21 ⇄ 22, ou de pessoa jurídica) **só com as folhas abertas** no período todo | **Não é do importador** (o evento já foi aceito); **é do gerador**: se o ERP um dia gerar a alteração de classificação, tem de checar as folhas abertas. Fica anotado |
| `REGRA_INFO_EMP_PERIODO_CONFLITANTE` | Inclusão ou alteração **não pode** ter período conflitante com outro registro | **Confirma** a leitura de sobreposição = `empregador_divergente` (RM3) |
| `REGRA_TAB_PERMITE_EXCLUSAO` | A exclusão só vale se **nenhum evento anterior referir** o registro | **Confirma** «exclusão só avisa» (RM3): o ERP não sabe quais eventos referem |
| `REGRA_INFO_EMP_VALIDA_DTINICIAL` | `iniValid` não anterior ao início das atividades no CNPJ (RFB) | **Não é do ERP** (depende da base da RFB) |
| `REGRA_VALIDA_DT_FUTURA` | Evento de tabela **não pode** ter início ou fim de validade posterior à data de envio | **Nova conferência**, só aviso: Q270-10 |

**Sobre a natureza jurídica:** as conferências novas **só rodam se a natureza for conhecida** (do participante da matriz ou de `Cad_Empresa`, Q270-4/Q270-7); sem natureza, avisam e seguem, como as demais.

# 4. S-1005 e S-1010

**S-1005 (item 4.3 e gerais).** O MOS **confirma** o documento 267: RAT e FAP só com decisão (S-1070), processo de aprendiz e PCD **não** vem do S-1070, entidade educativa em `infoEntEduc`, e **o CNPJ do S-1000 tem de ser um dos estabelecimentos do S-1005** (item 1.4). **Nenhuma mudança.**

**S-1010.**

- **Item 21.3: a partir da apuração 01/2027 o eSocial deixa de apurar o PIS/Pasep sobre a folha.** O dicionário tem `Tributa_Folha_Pis_Pasep` (por versão do empregador) e `ID_Incidencia_Pis_Pasep` na rubrica (códigos 00, 11, 12, 91 e 92; documento 11, revisão 19). **O esquema não mudou** (o `codIncPisPasep` continua válido), então **a importação não muda**. **A pergunta é de negócio:** o PIS/Pasep sobre folha continua devido; **de que obrigação passa a vir** (a EFD-Contribuições, que o documento 44 desenha, ou outra)? **C377 (proposta ao contador, seção 6).**
- **Item 7.2: licença-maternidade.** Os motivos de afastamento **17, 35 e 43** (este, a prorrogação de 60 dias da Lei 15.156/2025, vigente desde **02/07/2025**, Tabela 18) têm códigos de incidência próprios. **O dicionário guarda o motivo de afastamento como domínio `motivo_afastamento_esocial` (revisão 19), mas não consegui conferir se a carga tem o valor 43 e as datas de vigência** (a carga está nos scripts, que não li neste passo). **É conferência minha** (seção 9), sem pergunta.
- **Itens 15 e 15.1 a 15.4: devolução de desconto** em rubrica **de mesma natureza e mesmo código de incidência** da rubrica do desconto (e retificação do evento original quando mexe em base de tributo). **É regra do motor da folha própria, não da importação.** Fica anotada para o desenho dos eventos do trabalhador (D-N744).
- **Itens 24 e 24.1: salário-paternidade.** O MOS diz que as orientações de incidência **só entram depois da regulamentação**. **Coincide** com o que o dicionário fez na revisão 19 (códigos 23, 24, 27 e 28 com a data mais restritiva, 14/12/2026, P-39). **Nada a mudar agora.**

# 5. S-1020: as Tabelas 12 e 22 fecham a lacuna do documento 265

**O que o documento 265 deixou aberto:** «qual `tpLotacao` cabe em cada classificação do S-1000 e o `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS` não são conferidos porque não li o manual». **Agora há o texto.**

- **O leiaute** diz do `tpLotacao`: **código válido na Tabela 10 e compatível com a classificação do S-1000, conforme a Tabela 12.** **A Tabela 12** tem **15 tipos de lotação × 18 classificações** (S ou N). Exemplos: **lotação 01 e 02** valem para todas **menos 21 e 22**; **03** (pessoa física tomadora) só para 01, 02, 03, 06, 80 e 99; **04** (pessoa jurídica tomadora) para 01, 02, 03, 06, 70, 80 e 99; **06 e 07** só para 99; **08** só para 09 (OGMO); **09** só para 10; **21 e 24** só para 21 e 22.
- **A regra `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS`:** o **FPAS** tem de ser compatível com a classificação (**Tabela 22**: 26 FPAS × 18 classificações; por exemplo, **FPAS 507 não vale para 80**; **639 só para 80**; **868 só para 21 e 22**); e **na lotação tipo 08 o FPAS é 680 e os terceiros 0131**.
- **A Tabela 11** (categoria × classificação × lotação) **não é do S-1020**: é o alerta da remuneração (`REGRA_REMUN_CATEG_COMPATIVEL_TPLOTACAO`, **só alerta**). **Fica para os eventos do trabalhador e a folha** (D-N744).
- **O MOS confirma o desenho de lotação do documento 265**: 2.1 (prestadora de cessão de mão de obra: lotação **01** da sede, **04** por tomador pessoa jurídica com o CNPJ do estabelecimento, **03** por tomador pessoa física com o CPF; mesmo FPAS e terceiros da prestadora), 4.1 (obra própria ou empreitada total: **uma lotação 01** serve para todas as obras de mesmos `codTercs`, como o documento 265 já faz), **4.2** (obra de terceiros em empreitada parcial: **uma lotação 02 por obra**, com o CNO e o `infoEmprParcial`; **a obra entra no S-1005 do contratante, não no da empreiteira**), 4.3 (proprietário da obra opcional; já com aviso, Q265-4), 1.6 (todos os declarantes informam FPAS e terceiros) e a lotação **90/91/92** (expatriado e acordo internacional: 91 com FPAS 590 e terceiros 0000).
- **Item 1.4.1 (regra nova de vigência):** **a partir da competência 05/2026**, a empresa que recolhia terceiros por **convênio** com as entidades (códigos **0067, 0071 ou 0075**) tem de criar **nova vigência** da lotação com início **2026-05**, com FPAS **507** (indústria) ou **833** (agroindústria) e terceiros **exclusivamente 0079** (a Tabela 04 dá 5,8%). **Item 1.5:** havendo vários estabelecimentos com o mesmo FPAS e terceiros, **não se cria uma lotação por estabelecimento** (o documento 265 já trabalha assim). **Consequência para a importação:** uma lotação com 0067, 0071 ou 0075 e vigência a partir de 05/2026 é o que o eSocial **deixou de aceitar**; **não sei se a regra de validação existe** (não está entre as regras do Anexo II que li), então proponho **aviso**, não barra (Q274-1).

**Proposta (Q274-1):** duas conferências novas no S-1020 (se aprovada, viram a **RL7** do documento 265): **(1)** tipo de lotação × classificação (Tabela 12) e **(2)** FPAS × classificação (Tabela 22), mais **tipo 08 = 680/0131**. A **classificação** vem da **versão do empregador** (`Cad_Rh_Empregador_Esocial`) **vigente no `iniValid` da lotação**; **sem versão do empregador, avisa e não confere** (o S-1000 se importa antes, mas pode não ter sido). **Como guardar as tabelas:** o dicionário **não tem** as matrizes (os domínios `tipo_lotacao_esocial` e `fpas_esocial` só têm os códigos): **proponho duas entidades de consulta com vigência** (uma linha por par permitido, **sem campo de texto livre**, carga das Tabelas 12 e 22) **em vez de fixar as matrizes no código**, porque o eSocial muda a Tabela 22 por nota técnica. Custo: **2 entidades e cerca de 10 campos**, e a carga: **124 pares permitidos na Tabela 12** (15 tipos) e **269 na Tabela 22** (26 FPAS), contados por script no texto do Anexo I. **A Tabela 04 (FPAS e terceiros) também tem vigência e muda por nota** (a de 05/2026, acima): **a carga atual dos domínios `fpas_esocial` e `codigo_terceiros_esocial` não foi conferida com ela** (o documento 265 já avisava); fica na seção 9.

# 6. Perguntas

| Nº | Pergunta | Recomendação |
|---|---|---|
| **Q270-8** (ampliada; documento 38, seção 1.56) | Evento com **`tpAmb` diferente de 1** (2 produção restrita, 7 validação, 8 teste, 9 desenvolvimento): **(a)** **barrar** nas cinco tabelas com `xml_fora_do_esquema`; **(b)** aceitar com aviso; **(c)** ignorar | **(a)**, como já recomendado; os valores **7, 8 e 9** são de uso interno do eSocial e **nunca** são o evento real |
| **Q270-9** (documento 270) | **Alteração de S-1000 quando o ERP não tem versão do empregador** (MOS S-1000, 14.1; e também a empresa que entra no ERP já com histórico no eSocial). **(a)** **aceitar** a alteração como **primeira versão**, com aviso «inclusão não importada (envio pela Justiça do Trabalho ou histórico anterior ao ERP)»; **(b)** manter a regra atual (`empregador_nao_cadastrado`, barra) | **(a).** A empresa que **migra para o ERP** só tem alterações para mandar; barrar obriga a importar um evento de inclusão que ela talvez nem tenha. Custo: a versão nasce sem evento de inclusão anterior (o `Mov_Esocial_Evento` do RM7 é o da alteração). **Leitura minha** do caso de migração |
| **Q270-10** (documento 270) | **Conferências novas do S-1000** (seção 3): **(1)** natureza **não pode ser empregador** (13 códigos); **(2)** `classTrib` **70** só com CNPJ raiz **07752497**; **(3)** `classTrib` **85** só com natureza do grupo 1; **(4)** natureza do grupo 1: `classTrib` só **80, 85 ou 99**; **(5)** validade (início ou fim) **posterior à data da importação** = **aviso**. **Barrar** (1) a (4) com `xml_fora_do_esquema` | **Aprovar.** O eSocial **recusa** esses eventos; a importação só repete a regra. Sem valor novo de enumeração e sem campo. Viram a **RM11** do documento 270 |
| **Q274-1** (documento 274, seção 5) | **Tabelas 12 e 22 no S-1020:** conferir tipo de lotação × classificação e FPAS × classificação (e tipo 08 = 680/0131), **barrando** com `xml_fora_do_esquema` (sem versão do empregador: aviso); **aviso** para terceiros 0067, 0071 ou 0075 com vigência de 05/2026 em diante (MOS 1.4.1). **Guardar as matrizes em duas entidades de consulta com vigência**, não no código | **Aprovar.** Custo e razão na seção 5. **Se aprovada, entra no próximo «consolidar»** (2 entidades, cerca de 10 campos) |

**Ao contador (C377, proposta; não escrita no documento 188):** *«O MOS do eSocial S-1.3 (item 21.3 do S-1010) diz que a partir da apuração 01/2027 o eSocial deixa de apurar o PIS/Pasep sobre a folha de pagamento. Esse PIS/Pasep (entidades sem fins lucrativos, entre outras) continua devido? Em que obrigação ele passa a ser apurado e declarado a partir de 01/2027 (EFD-Contribuições, DCTFWeb ou outra)? A Mlegate é contribuinte do PIS/Pasep sobre a folha?»*

# 7. Limites e pontos a conferir

- **S-1005 do órgão público na forma unificada** (unidades de outra raiz de CNPJ): **não conferi** como o documento 267 trata; **não bloqueia** (a Mlegate é privada).
- **MOS 12 com marcações:** usei como conferência; **não comparei as marcações** uma a uma com o consolidado da NO 13.
- **S-1000, item 7.3/7.4, 12 (dispensa de DCTFWeb):** a lista do item 12 do Capítulo I **não foi lida**.
- **S-1010, item 7.2:** li o quadro dos motivos 17, 35 e 43 só no começo; **os códigos de incidência de cada linha não foram comparados** com os do dicionário.
- **Item 1.4.1 do S-1020:** não sei se há regra de validação que recuse 0067, 0071 e 0075 a partir de 05/2026 (por isso só aviso).

# 8. Código aberto

Os dois pacotes (`sped-esocial` e `esociallib`) **estão aqui, descompactados, e eu não li o código**. **Não vou citar nada deles como regra**: a fonte de regra do ERP é o manual, o leiaute e o esquema. **Se quiser**, eu abro os construtores dos eventos S-1000 a S-1070 e **comparo** com as conferências do ERP, **em passo próprio** (serve como segunda opinião, não como fonte).

# 9. O que fica comigo (sem pergunta)

1. **Conferir o motivo 43** (e as datas de vigência da Tabela 18) na carga de `motivo_afastamento_esocial`.
2. **Conferir a carga de `fpas_esocial` e `codigo_terceiros_esocial` com a Tabela 04** (0079 e a mudança de 05/2026).
3. **Registrar a regra de devolução de desconto** (MOS 15.1 a 15.4) para o desenho do motor da folha própria.
4. **Regenerar o DDL e a auditoria** (o gerador foi perdido desde a revisão 66; continua declarado).

# 10. Decisões

- **D-N749 (04/12/2026): MOS S-1.3 (NO 13/2026), Leiautes da NT 08/2026 e Anexos I e II.** Alberto mandou o manual, os leiautes, as tabelas, as regras, os esquemas e o código aberto («segue manual e parte de códigos abertos do eSocial»). **Leitura minha:** quer o que mudou para o desenho das tabelas. **Resultado:** o MOS **confirma** os documentos 263, 265, 267 e 270; o **Anexo II e as Tabelas 12 e 22** trazem **conferências novas** (Q270-10, Q274-1); `tpAmb` tem **cinco valores** (Q270-8 ampliada); **alteração como primeira versão** (Q270-9); **PIS/Pasep sobre folha deixa de ser apurado pelo eSocial em 01/2027** (C377, proposta). **Código aberto não lido.** **Nada aplicado** (revisão 67).

# 11. Aplicado

**Nada.** O dicionário continua na **revisão 67** (1.289 entidades, 15.169 campos, 3.846 referências).

Próximos números: D-N750, contador C378 (a C377 está proposta na seção 6), documento 275, RM12 e Q270-11 (documento 270), seções do doc 38 a partir de 1.58 (a 1.57 tem a Q270-9, a Q270-10 e a Q274-1).

*Q274-1 aprovada em 07/12/2026 (D-N777; documento 288): conferências das Tabelas 12 e 22 no S-1020 (RL7), com duas entidades de consulta com vigência (cerca de 10 campos). **Aplicada na revisão 72 (07/12/2026; documento 290, D-N786):** as duas entidades `Cad_Rh_Lotacao_Classificacao_Permitida` (Tabela 12) e `Cad_Rh_Fpas_Classificacao_Permitida` (Tabela 22), 6 campos cada, com vigência, na Folha & RH (seção 36), e dois parâmetros (`esocial_terceiros_convenio_encerrado` e `esocial_lotacao_08_fpas_terceiros`). **A carga dos 124 e 269 pares ainda não entrou.***
