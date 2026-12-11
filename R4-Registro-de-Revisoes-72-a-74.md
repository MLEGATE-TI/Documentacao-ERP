# Registro de revisões 72 a 74 (volume 4): destino R4

*Mlegate · ERP · 07/12/2026 · versão 1*

*Este é o **quarto volume** do **Registro de revisões e validações** (documento 289, Q289-3), **acrescentado depois** dos três do plano, porque o R3 vai só até a revisão 71. Reúne, **em ordem cronológica e com o texto inteiro**, os **3 relatórios** das revisões **72, 73 e 74** (documentos 290, 291 e 293), que estavam em documentos numerados separados. **Nenhum texto foi alterado**: cada relatório está numa seção com o número e o título originais (o título do relatório passou para a linha «Origem» e os demais títulos descem dois níveis), e os arquivos originais **não foram apagados**. **Nada foi aplicado ao dicionário** (continua na revisão 74).*

# 1. Como usar

1. **O que é.** O histórico do que entrou no dicionário a cada «consolidar», nas revisões **72** (18 entidades novas: o motor de mensagens, o pagamento de loja e as Tabelas 12 e 22 do eSocial), **73** (o certificado de procurador: 3 campos, nenhuma entidade) e **74** (só carga: a linha do modelo DIR). **Não é o desenho de um motor ou de um módulo.**
2. **Os números dentro de cada relatório valem para a data dele.** Para o número de hoje vale a auditoria do dicionário (documento 29) e o último relatório (revisão 74, documento 293, neste volume). **Na revisão 74 as contagens são as da 73** (1.326 entidades, 15.692 campos, 3.983 chaves estrangeiras, 1.614 tabelas físicas esperadas).
3. **As referências antigas continuam achando o caminho.** Quem citou «documento 290» procura a seção dele aqui.
4. **O que não está aqui.** O **documento 292** (desenho da NF-e Ouro e da DAO, pacote de esquemas v1.00.01) **não é relatório de revisão** e fica sem destino por enquanto; o **documento 288** está nos motores MO-03, MO-04 e MO-14.

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| B. Revisão 72 | 290 | Consolidação da Revisão 72 — Documento 290 | 9 |
| B. Revisão 73 | 291 | Consolidação da Revisão 73 — Documento 291 | 6 |
| B. Revisão 74 | 293 | Consolidação da Revisão 74 — Documento 293 | 5 |

# 3. Os relatórios

## Revisão 72: documento 290

*Origem: documento 290 (`290-Consolidacao-Revisao-72`), título original: Consolidação da Revisão 72 — Documento 290.*

*Mlegate · ERP · Dicionário de dados · 07/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as Q270-8, Q270-9, Q270-10, Q274-1, Q287-1 e as perguntas do documento 288 (D-N776, D-N777, D-N779 a D-N785). Este documento diz o que entrou no dicionário e o que mudou em relação ao que eu tinha proposto.*

### 1. Resumo

A **revisão 72** põe no dicionário **18 entidades novas**: as **16 do documento 288** (8 do **motor de mensagens por WhatsApp**, na Fase 0, e 8 do **motor de pagamento de loja** com PicPay e Celcoin, na Tesouraria) e as **2 das Tabelas 12 e 22 do eSocial** (Folha & RH). Os **13 textos em chave única** passam a `texto (200)` (Q287-1). As regras de importação **RM3, RM10, RM11 e RL7** foram aplicadas ao texto dos documentos 263, 265, 267, 268, 270 e 274, **sem campo novo**.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 71 | Revisão 72 | Diferença |
|---|---|---|---|
| Entidades | 1.308 | **1.326** | +18 |
| Campos | 15.442 | **15.689** | +247 (109 de mensagens, 126 de pagamento de loja, 12 das Tabelas 12 e 22) |
| Campos de referência (FK) | 3.926 | **3.981** (3.979 para entidade; 2 autorreferências) | +55 |
| Entidades mestres | 285 | **288** | +3 (`Cad_Msg_Canal`, `Cad_Msg_Modelo`, `Cad_Pgto_Loja_Canal`) |
| Domínios em `Cad_Classe_Sistema` | 398 | **401** | +3 |
| Tabelas físicas esperadas | 1.593 | **1.614** | +21 (18 entidades e 3 versões de mestre) |

**Nenhum erro de integridade** (nome repetido, campo duplicado, versão fora do padrão, domínio fora da lista, FK para entidade inexistente); avisos iguais (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0 (revisão 109)**, **Tesouraria (revisão 17)**, **Folha & RH (revisão 41)**, **Contabilidade e Fiscal (revisão 77)** e **Jurídico (revisão 12)**; o texto dos documentos 250, 263, 265, 267, 268, 270 e 274 ganhou notas. Os outros módulos não foram alterados.

**Correção da minha estimativa.** O documento 288 dizia **236 campos novos**; o que entrou foram **235**. O modelo de mensagem (`Cad_Msg_Modelo`) tem **16 campos**, não 17 (o motor de mensagens tem **109**, não 110). O erro vinha da contagem da versão 5 do documento 288 e só apareceu na medição.

**O DDL foi regerado e executado no PostgreSQL 16 sem erro:** **1.614 tabelas, 4.268 chaves estrangeiras, 4.670 índices, 2.277 CHECK, 575 chaves únicas e 13.505 comentários**. O T-SQL foi gerado, e **não foi executado no SQL Server**. Pacote: `DDL-Revisao72.zip`.

### 2. O que entrou

| Módulo | Entidade | Campos | Mestre | Origem |
|---|---|---|---|---|
| Fase 0 (seção 45) | `Cad_Msg_Canal` | 20 | sim | Documento 288 (MS12, MS13) |
| Fase 0 (seção 45) | `Cad_Msg_Modelo` | 16 | sim | Documento 288 (MS3, MS4) |
| Fase 0 (seção 45) | `Cad_Msg_Modelo_Variavel` | 7 | não | Documento 288 |
| Fase 0 (seção 45) | `Mov_Msg_Mensagem` | 27 | não | Documento 288 (MS1, MS7, MS10) |
| Fase 0 (seção 45) | `Mov_Msg_Anexo` | 9 | não | Documento 288 (MS5) |
| Fase 0 (seção 45) | `Mov_Msg_Status_Evento` | 9 | não | Documento 288 (MS8; trilha `nenhum`) |
| Fase 0 (seção 45) | `Cad_Msg_Janela_Envio` | 14 | não (com vigência) | Documento 288 (MS6; Q288-6) |
| Fase 0 (seção 45) | `Cad_Fuso_Horario_Regiao` | 7 | não (com vigência) | Documento 288 (Q288-6) |
| Tesouraria (seção 17) | `Cad_Pgto_Loja_Canal` | 21 | sim | Documento 288 (PL9, PL13; Q288-13) |
| Tesouraria (seção 17) | `Cad_Pgto_Loja_Taxa` | 12 | não (com vigência) | Documento 288 (Q288-12, Q288-15) |
| Tesouraria (seção 17) | `Cad_Comissao_Titularidade` | 11 | não (com vigência) | Documento 288 (PL17; Q288-17) |
| Tesouraria (seção 17) | `Mov_Comissao_Parceria` | 23 | não | Documento 288 (PL14, PL18; Q288-17 (b)) |
| Tesouraria (seção 17) | `Mov_Pgto_Loja_Cobranca` | 28 | não | Documento 288 (PL1 a PL8) |
| Tesouraria (seção 17) | `Mov_Pgto_Loja_Evento` | 9 | não | Documento 288 (PL4; trilha `nenhum`) |
| Tesouraria (seção 17) | `Mov_Pgto_Loja_Estorno` | 12 | não | Documento 288 (PL7) |
| Tesouraria (seção 17) | `Cad_Pgto_Loja_Retorno` | 10 | não (com vigência) | Documento 288 (PL12) |
| Folha & RH (seção 36) | `Cad_Rh_Lotacao_Classificacao_Permitida` | 6 | não (com vigência) | Documento 274 (Tabela 12; Q274-1) |
| Folha & RH (seção 36) | `Cad_Rh_Fpas_Classificacao_Permitida` | 6 | não (com vigência) | Documento 274 (Tabela 22; Q274-1) |

**Regras** do documento 288 (**MS1 a MS13** e **PL1 a PL18**) entraram **por inteiro** nas seções 45.1 da Fase 0 e 17.1 da Tesouraria. **Domínios novos (3, abertos e provisórios):** `provedor_mensagem`, `provedor_pagamento_loja` e `tipo_operacao_provedor`. **Valores novos:** `tipo_notificacao_sistema` (+3), `tipo_segredo_cofre` (+`token_api`, que vai de 8 para 9 valores) e `Mov_Lgpd_Consentimento.Meio_Coleta` (+`whatsapp` e `contrato`). **Ações novas** em `Cad_Permissao.Acao` (4): `gerir_canal_mensagem`, `enviar_mensagem`, `gerir_pagamento_loja` e `estornar_pagamento_loja`.

**Parâmetros novos (10, provisórios, com vigência):** `msg_max_tentativas` (3), `msg_palavra_saida` (PARAR), `msg_retencao_texto_recebido_dias` (30, você troca), `pgto_loja_expiracao_minutos` (10), `pgto_loja_estorno_aprovacao_valor` (0), `pgto_loja_consulta_intervalo_segundos` (60), `comissao_prazo_alerta_dias` (60), `comissao_titular_padrao` (`empresa`), `esocial_terceiros_convenio_encerrado` (0067, 0071, 0075; vigência de 01/05/2026) e `esocial_lotacao_08_fpas_terceiros` (680 / 0131).

**Q287-1 (13 textos em chave única, `texto (200)`):** `Cad_Imposto.Sigla`, `Cad_Dado_Sensivel.Entidade` e `.Campo`, `Cad_Parametro_Efeito_Obrigacao.Quando_Valor`, `Cad_Lmc_Bomba.Numero_Serie`, `Cad_Lgpd_Tratamento.Nome`, `Cad_Politica_Uso_Equipamento.Nome`, `Cad_Conta_Consolidada_Mapa.Codigo_Conta_Empresa`, `Cad_Rastreio_Relacao` (3 campos), `Cad_Transmissao_Familia.Nome` e `Cad_Transmissao_Resultado_Mapa.Valor_Local`. Nenhuma coluna do banco mudou.

**Regras de importação aplicadas (sem campo novo):** **RM10** (evento com `tpAmb` diferente de 1 barra, nas cinco tabelas do eSocial), **RM3 alterada** (alteração de S-1000 sem versão do empregador no ERP vira primeira versão, com aviso), **RM11** (conferências do Anexo II no S-1000) e **RL7** (Tabelas 12 e 22 no S-1020, que usam as duas entidades novas).

### 3. O que não entrou

- **As cargas:** os **124 e 269 pares** das Tabelas 12 e 22 do eSocial (dependem do Anexo I do MOS); as **janelas e os fusos** iniciais de envio (Q288-6); os **códigos de retorno** do provedor de loja; a linha «comunicação por WhatsApp» de `Cad_Lgpd_Tratamento`. A taxa e a comissão **não têm carga**: são do contrato de cada empresa (Q288-15).
- **A conferência da Tabela 04** (FPAS e terceiros) com a carga atual de `fpas_esocial` e `codigo_terceiros_esocial`.
- **O T-SQL executado numa instância do SQL Server.**
- **A prova com o provedor:** nada foi testado com o WhatsApp, o PicPay ou a Celcoin; a Mlegate ainda **não tem contrato** com a Celcoin.

### 4. Leituras minhas, para você corrigir

- **`Cad_Msg_Modelo_Variavel` aponta o modelo, não a versão dele** (o documento 288 dizia «presas à versão»). Motivo: o modelo aprovado no provedor não se edita; mudar o texto ou as variáveis é **cadastrar outro modelo**, e a versão do mestre guarda só a vigência e a situação.
- **`pgto_loja_estorno_aprovacao_valor` começa em 0**, ou seja, **todo estorno passa pela régua de aprovação** até você fixar o valor (o documento 288 dizia «a definir»).
- **Dois parâmetros do eSocial que não estavam na Q274-1:** `esocial_terceiros_convenio_encerrado` (o aviso dos terceiros 0067, 0071 e 0075 com vigência de 05/2026 em diante) e `esocial_lotacao_08_fpas_terceiros` (680 e 0131 na lotação tipo 08). Pela regra D-N752 (tudo que tem validade é parâmetro), não os deixei no código.
- **Identidade das entidades:** marquei como identidade (chave única) o que o documento 288 chama de «único»: empresa e número do remetente no canal de mensagem; canal, código e idioma no modelo; empresa, provedor, produto e ambiente no canal de loja; e a `Chave_Idempotencia` na mensagem, na cobrança e no estorno. As entidades com vigência que não são mestres ficaram sem chave única por identidade, para não impedir uma segunda vigência.
- **Motores nº 62 e nº 63 no inventário (documento 246):** entraram como **parciais, 70%** cada (D 85, R 75, C 30 e 20). **São notas minhas.**

### 5. Perguntas para você

Nenhuma nova. **Seguem abertas, sem bloquear:** A1 ou A3 (o A3 exige agente local ou HSM para assinar), certificado próprio ou procurador e as 37 perguntas por banco do documento 250. O destino MO-01 (auditoria, cofre e assinador) e o MO-14 (eSocial) da concentração da documentação (documento 289) são os próximos.

**Próximos números: D-N787, documento 291.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*

## Revisão 73: documento 291

*Origem: documento 291 (`291-Consolidacao-Revisao-73`), título original: Consolidação da Revisão 73 — Documento 291.*

*Mlegate · ERP · Dicionário de dados · 07/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as Q-MO01-1 e Q-MO01-2 (D-N789). Este documento diz o que entrou no dicionário e o que ficou do meu lado.*

### 1. Resumo

A **revisão 73** aplica o que a D-N789 aprovou: o **certificado de procurador**. **Nenhuma entidade nova.** A entidade `Cad_Certificado_Digital_Uso` (Fase 8) ganhou **3 campos**, o assinador ganhou a **regra (10)** e o parâmetro **`certificado_terceiro_aceito`** entrou com **8 linhas de carga provisória**. A **Q-MO01-1** (o A1 é o padrão; o agente local do A3 espera um caso real) **não muda o dicionário**.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo; a minha estimativa (+3 campos e +2 FK) **se confirmou**:

| Medida | Revisão 72 | Revisão 73 | Diferença |
|---|---|---|---|
| Entidades | 1.326 | **1.326** | 0 |
| Campos | 15.689 | **15.692** | +3 |
| Campos de referência (FK) | 3.981 (3.979 para entidade) | **3.983** (3.981 para entidade) | +2 |
| Entidades mestres | 288 | **288** | 0 |
| Domínios em `Cad_Classe_Sistema` | 401 | **401** | 0 |
| Tabelas físicas esperadas | 1.614 | **1.614** | 0 |

**Nenhum erro de integridade**; avisos iguais (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0 (revisão 110)** e **Jurídico (revisão 13)**. Os outros módulos não foram alterados.

**O DDL foi regerado e executado no PostgreSQL 16 sem erro:** **1.614 tabelas, 4.270 chaves estrangeiras (+2), 4.672 índices (+2), 2.278 CHECK (+1, o `Papel`), 575 chaves únicas e 13.508 comentários (+3)**. O T-SQL foi gerado e **não foi executado no SQL Server**. Pacote: `DDL-Revisao73.zip`.

### 2. O que entrou

| Onde | O quê | Origem |
|---|---|---|
| Fase 8 (seção 13) | `Cad_Certificado_Digital_Uso.ID_Empresa_Representada` (referência a `Cad_Empresa`): a empresa em nome da qual o certificado transmite ou assina nesta linha | Q-MO01-2; D-N789 |
| Fase 8 (seção 13) | `Cad_Certificado_Digital_Uso.ID_Procuracao` (referência a `Cad_Procuracao`, opcional): **obrigatória quando o titular do certificado não é a empresa representada** | Q-MO01-2; D-N789 |
| Fase 8 (seção 13) | `Cad_Certificado_Digital_Uso.Papel` (`transmissao`, `assinatura`, `transmissao_e_assinatura`) | Q-MO01-2; D-N789 |
| Fase 8 (seção 20.1) | **Regra (10) do assinador:** com certificado de procurador, exige procuração vigente na data, não revogada e que cubra o uso, e consulta o parâmetro; papel não aceito é **recusado com ocorrência**. A regra (4) passou a refletir a Q-MO01-1 | Q-MO01-1 e Q-MO01-2 |
| Fase 8 | `Cad_Certificado_Digital.Cnpj_Titular`: a descrição aponta a linha de uso como quem diz a empresa representada e a procuração | Q-MO01-2 |
| Fase 0 (seção 46) | Parâmetro **`certificado_terceiro_aceito`** (dono: TI) e **8 linhas provisórias** de `Cad_Parametro_Vigente`, com início em 07/12/2026 | Q-MO01-2; D-N752 |

**Carga provisória (valor por uso do certificado):**

| Uso | Valor | Base |
|---|---|---|
| `esocial` | transmissão sim; assinatura sim; procuração do e-CAC | Manual do Desenvolvedor v1.16 (documento 277) |
| `reinf`, `dctfweb`, `ecac` | transmissão sim; assinatura sim; procuração do e-CAC | Mesma procuração; **a conferir** |
| `nfe`, `transmissao_dfe` | transmissão sim; assinatura **não** | Transmissão: **sua informação**; assinatura: **não aceita até conferir no MOC** |
| `assinatura_dfe` | transmissão não; assinatura não | Certificado da própria empresa até a conferência |
| `integracao_bancaria` | transmissão não; assinatura não | O certificado do banco é da empresa e do canal |

**Usos sem linha** (`nfse`, `sped`, `assinatura_contrato`, `portal_unico`, `outro`): sem carga; **sem linha vigente a validação falha com ocorrência** (D-N752).

### 3. O que não entrou

- **A conferência por fonte oficial (do meu lado, não bloqueia):** a **assinatura da NF-e** com certificado de procurador (o que achei foi página de suporte de um fabricante, não o MOC), a **procuração em cada SEFAZ** em que a Mlegate emite, a Reinf, a DCTFWeb, o Integra Contador, o CT-e, o MDF-e e a NFS-e.
- **O agente local do A3:** espera um caso real (Q-MO01-1); nada no dicionário.
- **As cargas da revisão 72 que seguem pendentes:** os 124 e 269 pares das Tabelas 12 e 22 do eSocial, as janelas e os fusos de envio, os códigos de retorno do provedor de loja, a linha «comunicação por WhatsApp» da LGPD e a conferência da Tabela 04.
- **O T-SQL executado numa instância do SQL Server.**

### 4. Leituras minhas, para você corrigir

- **A chave do parâmetro é o uso do certificado** (`uso_certificado_digital`), e não o «alvo» de assinatura, como o MO-01 dizia. Motivo: o assinador escolhe o certificado pela linha de uso, e o domínio de uso já separa a assinatura e a transmissão dos documentos fiscais (`assinatura_dfe` e `transmissao_dfe`).
- **`ID_Empresa_Representada` e `Papel` são obrigatórios; só `ID_Procuracao` é opcional.** Toda linha diz para quem o certificado vale, mesmo quando o titular é a própria empresa.
- **`ecac` cobre o Integra Contador** na carga (leitura minha, a conferir).
- **«Instalado no servidor»**, na sua resposta sobre o A1, continua lido como «carregado do cofre na memória do servidor ao assinar».

### 5. Perguntas para você

Nenhuma. O destino **MO-01 passou à versão 5**, os documentos 14, 29, 31, 38, 246 e 289 foram atualizados, e o **MO-14 (eSocial)** é o próximo destino do plano.

**Próximos números: D-N791, documento 292.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*

## Revisão 74: documento 293

*Origem: documento 293 (`293-Consolidacao-Revisao-74`), título original: Consolidação da Revisão 74 — Documento 293.*

*Mlegate · ERP · Dicionário de dados · 07/12/2026*

*Alberto escreveu «consolidar» depois de responder à Q221-5 (D-N796). Este documento diz o que entrou e o que ficou do meu lado.*

### 1. Resumo

A **revisão 74** é **só de carga**: ela aplica o único item aprovado que ainda não tinha entrado, a **linha do modelo DIR** em `Cad_Modelo_Documento_Fiscal`. **Nenhuma entidade nem campo mudou.** Os 14 arquivos de módulo **não foram alterados**; por isso o **DDL não foi regerado** (o da revisão 73 continua valendo) e **não há `DDL-Revisao74`**.

Conferi o que estava aprovado e não aplicado: a D-N789 e a D-N790 já entraram nas revisões 72 e 73; a D-N791 a D-N794 (multimoeda), a D-N797 a D-N800 (DIR e atributos), a D-N801 e a D-N802 (NF-e Ouro e DAO), a D-N803 (MO-11) e a D-N804 (Q-N11-1) **não mudam o dicionário**. **Sobrou só a D-N796**, que disse que a marca de descrição provisória da linha do DIR sairia «na próxima consolidação».

Contagem **medida de novo pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo; **igual à da revisão 73**:

| Medida | Revisão 73 | Revisão 74 | Diferença |
|---|---|---|---|
| Entidades | 1.326 | **1.326** | 0 |
| Campos | 15.692 | **15.692** | 0 |
| Campos de referência (FK) | 3.983 (3.981 para entidade) | **3.983** (3.981 para entidade) | 0 |
| Entidades mestres | 288 | **288** | 0 |
| Domínios em `Cad_Classe_Sistema` | 401 | **401** | 0 |

**Nenhum erro de integridade**; avisos iguais (45 domínios sem campo e 8 entidades isoladas).

### 2. O que entrou

Pasta **`Carga74`** (`Carga74-20261207.zip`), com **um arquivo CSV** que **substitui o de mesmo nome da Carga45**; o resto da Carga45 continua valendo.

| Arquivo | Linha | Antes | Depois |
|---|---|---|---|
| `02-cst-cclasstrib\Cad_Modelo_Documento_Fiscal_17.csv` | `DIR` | `Descricao` = «DIR (definição não publicada na IT; descrição provisória)» | `Descricao` = «**Declaração de Importação de Remessa (DIR)**» |
| (mesmo arquivo) | `DIR` | `Motivo_Vigencia` citava só a Carga45 e dizia «provisória» | `Motivo_Vigencia` cita a **Q221-5** (sua resposta), o **Ato Técnico Conjunto Suana/CGIBS nº 12/2026** (D-N797) e a **Nota Copad/Coana/Suana/RFB nº 78/2026 com o Anexo I** (D-N798); a descrição **deixa de ser provisória** |

**Mantido na linha:** `Codigo_Interno` = `DIR`, `Tipo_Modelo` = `outro`, `Eletronico` = `sim`, `Possui_Motor_Emissao` = `nao`, as quatro marcas `Exige_*` vazias, vigência de 01/01/2026 a 31/12/9999. As outras **16 linhas são idênticas, byte a byte, às da Carga45** (conferido). O arquivo tem 17 linhas e 12 colunas, como antes.

### 3. O que não entrou

- **O tipo do modelo e a marca de motor de emissão do DIR** seguem **leitura minha** (ver a seção 4). O **número do modelo** continua «a definir».
- **As quatro marcas `Exige_*` de todos os modelos**, que esperam a lista por modelo.
- **A entidade de DIR e de lote:** o dicionário não tem e **não ganhou**; depende da **Q-N7-2** (algum cliente é courier, Correios ou ECE?), recomendação: não desenhar agora.
- **NF-e Ouro e DAO** (documento 292): proposta **guardada, sem consolidar** (D-N802).
- **As cargas da revisão 72 que seguem pendentes, por falta de dado:** os 124 e 269 pares das Tabelas 12 e 22 do eSocial, as janelas e os fusos de envio (Q288-6), os códigos de retorno do provedor de loja, a linha «comunicação por WhatsApp» da LGPD e a conferência da Tabela 04.
- **O T-SQL executado numa instância do SQL Server** (o da revisão 73 foi gerado e não executado).

### 4. Leituras minhas, para você corrigir

- **«Marca `provisorio` sai da linha»** (D-N796) foi lido como: **a descrição** deixa de ser provisória. **A linha continua com dois valores que são leitura minha:** `Tipo_Modelo` = `outro` e `Possui_Motor_Emissao` = `nao`. Este segundo tem apoio na Nota nº 78 (a DIR é apresentada pelo courier ou pela ECT, e não por quem importa, D-N798), mas **ninguém confirmou**. O carregador da Carga45 grava **toda a carga como provisória**; **não mudei o carregador**, e o texto do `Motivo_Vigencia` é o que diz o que é confirmado e o que não é.
- **Revisão 74 sem módulo tocado.** Numerei esta como revisão (e não como «nenhuma revisão», como na D-N795) porque agora **há um arquivo novo para carregar**. O registro das revisões (documentos R2 e R3) e a auditoria reconstruída (documento 29) **não foram atualizados**, porque as contagens não mudaram.

### 5. Perguntas para você

Nenhuma nova. **O MO-07 passou à versão 7**; os documentos 14, 246 e 289 foram atualizados. Com você seguem a **Q-N7-1** e a **Q-N7-2** (MO-07) e a **Q-N11-2** (MO-11).

**Próximos números: D-N806, documento 294.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
