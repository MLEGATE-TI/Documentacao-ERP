# Registro de revisões e validações (R3), volume 2 de 2: documentos 272, 278, 284, 285, 286

*Mlegate · ERP · 07/12/2026 · versão 2*

*Nota da versão 2 (07/12/2026): este destino **passou de 300 KB** (Q289-9) e foi **dividido em 2 volumes**, sem mudar nenhum texto nem os nomes R1, R2, R3 e R4: este é o **volume 2 de 2** do **R3**, com os documentos 272, 278, 284, 285, 286. O índice abaixo lista só os relatórios **deste** volume. Os volumes anteriores trazem o resumo e o «Como usar».*

# 2. Índice dos relatórios deste volume

| Parte | Documento | Título | Tamanho (KB) |
|---|---|---|---|
| B. Revisão 67 | 272 | Consolidação da Revisão 67 — Documento 272 | 9 |
| B. Revisão 68 | 278 | Consolidação da Revisão 68 — Documento 278 | 12 |
| B. Revisão 69 | 284 | Consolidação da Revisão 69 — Documento 284 | 13 |
| B. Revisão 70 | 285 | Consolidação da Revisão 70 — Documento 285 | 6 |
| B. Revisão 71 | 286 | Consolidação da Revisão 71 — Documento 286 | 4 |

# 3. Os relatórios (continuação)

## Revisão 67: documento 272

*Origem: documento 272 (`272-Consolidacao-Revisao-67`), título original: Consolidação da Revisão 67 — Documento 272.*

*Você escreveu **«consolidar»**. Apliquei ao dicionário o desenho do **documento 270 (versão 4)** (D-N741 a D-N745), com as suas respostas **Q270-1 a Q270-7**: o **XML do S-1000** (informações do empregador no eSocial) entra **pelo lote da folha externa**, com as mesmas regras do S-1010, S-1020, S-1005 e S-1070 (revisões 64 a 66). O S-1000 **cadastra o empregador** (`Cad_Rh_Empregador_Esocial`) **e a isenção** (`Cad_Rh_Empregador_Esocial_Isencao`), **confere o evento com o participante da matriz** e **guarda o XML transmitido** em `Mov_Esocial_Evento`. **O dicionário não muda de tamanho: continua com 1.289 entidades, 15.169 campos e 3.846 referências.** Entraram **6 valores de enumeração** e as descrições. **Aviso meu:** o **DDL e a auditoria automática não foram regerados** (a ferramenta que os gerava se perdeu numa troca de ambiente; seção 4).*

Mlegate · Alberto Beyeler · Dezembro de 2026

### 1. Resumo

| **Medida** | **Revisão 66** | **Revisão 67** | **Diferença** |
|---|---|---|---|
| Entidades | 1.289 | **1.289** | 0 |
| Campos | 15.169 | **15.169** | 0 |
| Campos de referência (FK) | 3.846 | **3.846** | 0 |
| Entidades mestres (com vigência) | 277 | 277 | 0 |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 (**nenhum valor de cadastro novo**, nenhuma Carga) |
| Valores de enumeração | | | **+6** (1 no lote, 5 nas ocorrências) |
| Campos que mudam de tipo ou de obrigatoriedade | | | **0** |
| Tabelas físicas, chaves estrangeiras, índices, comentários, T-SQL | 1.566 / 4.123 / 4.211 / 12.852 / 22.752, **não medidos** desde a revisão 65 | **não regerados** | esperado: tudo igual (nenhum campo novo) |
| Revisão dos módulos | Fase 0 104, Folha & RH 38, Contabilidade & Fiscal 74, Jurídico 9 | Fase 0 **104**, Folha & RH **39**, Contabilidade & Fiscal **74**, Jurídico **9** (as três últimas não foram tocadas, a Folha & RH sim) | |

**O DDL (PostgreSQL 16) e a auditoria automática NÃO foram executados nesta revisão** (seção 4). Como **nenhum campo, entidade ou tipo mudou**, o esperado é que o DDL da revisão 66 continue valendo sem alteração.

### 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote.Formato_Arquivo`** | Valor **`xml_s1000`** (evento `evtInfoEmpregador`): um evento por arquivo, o **envio de lote** ou uma pasta compactada; mesmas regras do `xml_s1010`; **um tipo de evento por lote**; leiaute 2.x barrado; **não gera título, lançamento nem retorno**; **não cria empresa nem filial** | D-N741; Q270-1 |
| **`Mov_Rh_Folha_Externa_Lote`** (descrições) | `Indicador_Apuracao` (`sem_apuracao`), `Situacao` (`cadastro_aplicado`) e `Quantidade_Registros` valem também para o lote do S-1000 | D-N741 |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia.Codigo_Ocorrencia`** | **5 valores:** `empregador_divergente`, `empregador_nao_cadastrado`, `classificacao_desconhecida`, `ente_desconhecido`, `participante_divergente`. `empresa_divergente`, `versao_mesmo_inicio`, `arquivo_duplicado`, `xml_fora_do_esquema` e `inscricao_nao_suportada` (CPF e classificações 21 e 22) valem também para o S-1000. **As doze conferências do leiaute** (que o esquema não impõe) dão `xml_fora_do_esquema`; **sem natureza jurídica** cadastrada as que dependem dela não rodam e o lote **avisa** | D-N741, D-N745; Q270-1 a Q270-4, Q270-7 |
| **`Cad_Rh_Empregador_Esocial`** | Descrição da entidade: **os dados vêm do participante da matriz** (inscrição, natureza, ente federativo); a importação **confere e nunca grava no participante**; **alteração = nova vigência** (a anterior encerra no dia anterior); a alteração **substitui o período** (só `Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico` são copiados; na inclusão ficam vazios com **aviso**). Descrições de `ID_Empresa`, `Data_Inicio_Eventos_Nao_Periodicos`, `ID_Classificacao_Tributaria` (21 e 22 barradas), `Micro_Pequena_Empresa` (não deriva do regime), `Opcao_Registro_Eletronico`, `ID_Ente_Federativo_Responsavel` (guarda o valor enviado; fonte = participante), `Forma_Envio_Orgao_Publico` e `Usa_Siafi` (só no pacote de 14/12/2026) | D-N742, D-N745; Q270-2, Q270-3, Q270-7 |
| **`Cad_Rh_Empregador_Esocial_Isencao`** | Descrição: **uma linha por versão do empregador que traz `dadosIsencao`, com a mesma vigência da versão** | D-N745; Q270-6 |
| **`Mov_Esocial_Evento`** | Descrições de `Xml_Evento` e `Evento_Importado`: **cada evento S-1000 lido** (inclusão, alteração e exclusão) vira **evento aceito e importado, com o XML**, sem recibo e sem data de envio; **a última versão enviada** é a da versão com o evento aceito mais recente; o histórico completo fica | D-N743, D-N745; Q270-5 |

### 3. O que não entrou

- **Nenhum campo, entidade, Carga ou valor de cadastro novo.** O S-1000 cabe nos campos que o dicionário já tinha desde a revisão 17.
- **Declarante pessoa física** (S-1000 por CPF, classificações 21 e 22, CAEPF): **barrado** na importação; **desenho próprio**, sem pedido ainda. **A incoerência do documento 10** («`Cad_Empresa` é pessoa jurídica») **não foi corrigida aqui**.
- **Os eventos do trabalhador (S-2xxx e S-3000):** a sua regra de 04/12/2026 (**D-N744**: dados do participante do colaborador e do vínculo, importação conferida, alteração em nova vigência, evento transmitido guardado com o XML) **está registrada, sem desenho e sem aplicação**; ela **muda a D-N218** («importado sem XML», S-2200). **Abro o desenho quando você pedir.**
- **O gerador do S-1000 de saída:** **não li e não alterei**. O aviso ao RH quando o participante da matriz muda (natureza ou ente federativo) é do gerador e fica para quando eu o ler.
- **A alocação temporária de colaborador e projeto em obra** (Q267-5): **documento 271**, quando você pedir.
- **As regras de validação não são restrição de tabela:** a comparação com a versão existente, a recusa do lote misto e do leiaute antigo, as doze conferências, o aviso de natureza ausente e a exclusão que só avisa são **regras do ERP** (documento 270, RM1 a RM9); o banco de dados não as impõe.

### 4. Leituras minhas e limites

- **DDL e auditoria não regerados.** Os scripts e o modelo que geravam o DDL, o T-SQL e a auditoria de 0 achados se perderam numa troca de ambiente do assistente. **Fiz só uma conferência manual dos textos:** cada valor novo aparece no campo e na nota da revisão. **O resultado «0 achados em aberto» da revisão 65 não está confirmado para as revisões 66 e 67.** Antes da próxima revisão que mexa em campos vale **reconstruir o gerador e regerar o DDL** (esperado: 1.566 tabelas, 4.123 chaves, 4.211 índices e 12.852 comentários).
- **Não testei a importação do S-1000.** O S-1000 que você mandou em 01/12/2026 é do **leiaute 2.2.2** (barrado pelo ERP) e **não consegui relê-lo** nesta sessão; **não há amostra do S-1.x**. **O mapeamento vem só do esquema XSD S-1.3** (`evtInfoEmpregador` e `tipos.xsd`). Para testar preciso de um **S-1000 do S-1.x**, de preferência **com alteração**, **com `dadosIsencao`** e **de órgão público com `cnpjEFR`**; não bloqueia nada.
- **Não li o manual de orientação do eSocial (S-1.3)**: o texto das regras que o esquema só cita pelo nome (`REGRA_VALIDA_EMPREGADOR`, `REGRA_INFO_EMP_VALIDA_DTINICIAL`, `REGRA_VALIDA_DT_FUTURA`, `REGRA_ENVIO_PROC_FECHAMENTO`, `REGRA_TAB_PERMITE_EXCLUSAO`) **não foi conferido**; o período sobreposto como divergência é **leitura minha**, pelo nome da regra `REGRA_INFO_EMP_PERIODO_CONFLITANTE`.
- **A escolha do pacote de esquema** (01/12/2026 sem `indSiafi`; 14/12/2026 e 18/01/2027 com) **não está definida**: **leitura minha** é que o ERP valida contra o pacote vigente na data da importação; **não conferi** como a validação escolhe o pacote.
- **A carga de `Cad_Natureza_Juridica`:** a conferência por natureza usa `Codigo` e `Grupo`; **não conferi** se a carga traz o `Grupo` para **todas** as naturezas citadas (101-5, 214-3, 126-0 etc.).
- **O Word** destes documentos é gerado por pandoc, agora **com Sumário**: o Word pergunta se deve atualizar os campos ao abrir; responda **Sim**.

### 5. O que fica aberto

- **Você:** os três detalhes da **Q250-47 (b)**, a **amostra da folha** (Q259-8 b), as **37 perguntas** do envio bancário (documento 254) e os demais itens do documento 38; **amostras do S-1.x** do S-1005, S-1010, S-1020, S-1070 e **S-1000** (não bloqueiam). **O documento 270 não tem pergunta aberta.**
- **Contador:** a **C374** (item a) e a **C376**, no documento 188; a **C375** (FGTS) é só proposta.
- **Meu lado, se você pedir:** o **desenho dos eventos do trabalhador** (D-N744), o **documento 271** (alocação temporária de colaborador e projeto em obra) e **reconstruir o gerador do DDL e da auditoria**.

Próximos números: D-N747, contador C377 (próxima do contador) e C375 (proposta no documento 252), documento 271 (alocação em obra, a abrir), documento 273, documento 270 (RM10 e Q270-8), documento 267 (RE7 e Q267-8), documento 268 (RP9 e Q268-9), documento 265 (RL7 e Q265-7), documento 263 (RS9 e Q263-11), documento 259 (R28 e Q259-17), documento 252 (R22 e Q252-13), R159 (do documento 250), Q250-79, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.56.

## Revisão 68: documento 278

*Origem: documento 278 (`278-Consolidacao-Revisao-68`), título original: Consolidação da Revisão 68 — Documento 278.*

*Você escreveu **«consolidar»**. Apliquei ao dicionário o que você aprovou e ainda não estava nele: os **documentos 275, 276 e 277 (versão 5)** (D-N752 a D-N761). A **regra permanente** (D-N752) agora está escrita no dicionário e na carga: **tudo que tem validade é parâmetro com vigência**, a validade se compara com a **data de referência do fato** (nunca com a de hoje) e, sem parâmetro vigente, a validação **falha com ocorrência**, nunca com padrão escondido. Entraram **8 entidades novas**, **16 domínios novos**, **104 linhas de parâmetro** e **16 campos novos em entidades existentes**: o dicionário passa a ter **1.297 entidades, 15.277 campos e 3.875 referências**. **O DDL e a auditoria automática NÃO foram executados** (o gerador continua perdido), e as contagens foram **refeitas por mim, somando os anexos, não medidas por programa**.*

Mlegate · Alberto Beyeler · Dezembro de 2026

### 1. Resumo

| **Medida** | **Revisão 67** | **Revisão 68** | **Diferença** |
|---|---|---|---|
| Entidades | 1.289 | **1.297** | **+8** |
| Campos | 15.169 | **15.277** | **+108** (92 nas entidades novas, 16 nas existentes) |
| Campos de referência (FK) | 3.846 | **3.875** | **+29** (23 nas entidades novas, 6 nas existentes) |
| Entidades mestres (com vigência) | 277 | **281** | **+4** |
| Domínios de `Cad_Classe_Sistema` | 376 | **392** | **+16** |
| Linhas de carga | | | **104** parâmetros (`Cad_Parametro_Vigente`), **2** perfis de assinatura com **3** alvos, valores dos 16 domínios |
| Tabelas físicas, chaves estrangeiras, índices, comentários, T-SQL | 1.566 / 4.123 / 4.211 / 12.852 / 22.752, **não medidos** desde a revisão 65 | **não regerados** | esperado: **1.578 tabelas**; o resto **não recalculado** |
| Revisão dos módulos | Fase 0 104, Folha & RH 39, Jurídico 9, Contabilidade & Fiscal 74 | Fase 0 **105**, Folha & RH **40**, Jurídico **10**, Contabilidade & Fiscal **74** (não tocada) | |

**Por onda do plano de implementação (documento 31):** Fase 0 (onda 0) **+1 entidade**; Jurídico (onda 2) **+4**; Folha & RH (onda 6) **+3**.

### 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **Fase 0 (documento 01, seção 42)** | **`Cad_Parametro_Vigente`** (15 campos; parâmetro, chave, tipo, cinco campos de valor, fonte, situação, vigência) e o domínio **`parametro_vigente`** (49 nomes, cada um com o dono, RH ou TI). **Carga de 104 linhas** com fonte e situação: jornada e repouso da EC 141, tempo parcial (25, 30 e 26 horas), tolerância de atraso da CLT (5 e 10 minutos), as datas que estavam escritas em regra, as listas do S-1000 (naturezas e classificações), os limites de envio e de histórico do eSocial, as cifras TLS e os endereços dos serviços | D-N752, D-N754 |
| **Fase 0** | **`Cad_Motor_Regra_Criterio.ID_Parametro`**: o valor de comparação da regra vem do parâmetro vigente, sem número nem data no texto | D-N752 |
| **Jurídico (documento 21, seção 20)** | **Serviço de assinatura único:** **`Cad_Assinatura_Perfil`** (com o campo novo `Transformacoes`), **`Cad_Assinatura_Perfil_Alvo`** (17 alvos) e **`Mov_Assinatura`** (a evidência). **Procuração do eSocial:** **`Cad_Procuracao_Perfil_Esocial`** (perfis 1 a 9, reaproveitando `Cad_Procuracao`). **6 domínios.** **Carga:** o perfil do eSocial por XML (RSA-SHA256, digest SHA-256, C14N 1.0, enveloped, só o certificado do assinante), validado no Manual do Desenvolvedor v1.16, e o do transporte | D-N754, D-N756 |
| **Folha & RH (documento 11, seção 35)** | **`Cad_Rh_Parametro_Abono`** (cota de faltas e atrasos abonados sem comprovante); **`Mov_Esocial_Historico_Pedido`** e **`Mov_Esocial_Historico_Evento`** (leitura do histórico pelo ZIP e pelo webservice); **9 domínios** (`tipo_jornada_esocial` com 14 valores, `tempo_parcial_esocial`, `regime_jornada_esocial`, `ambiente_envio` e mais cinco) | D-N757 a D-N761 |
| **`Cad_Vinculo_Horario_Contratual`** | **`Tipo_Jornada` e `Tempo_Parcial` deixaram de ser enumeração** e viraram **`ID_Tipo_Jornada` e `ID_Tempo_Parcial`** (domínios com vigência por valor). Regras reescritas **citando parâmetro**: a data de referência inclui a mudança de CPF; os contratos com os códigos 3 a 6 continuam válidos; só o admitido na janela de transição envia S-2206 até o prazo do parâmetro | D-N752, D-N755, D-N756 |
| **`Cad_Vinculo_Emprego`** | **`Novo_Cpf` e `Cpf_Desvinculado`** (mudança de CPF no desligamento, motivo 36) e o valor **`ec141_art8`** em `Motivo_Exclusao_Jornada` (mapeado para `tpRegJor` 3; elegibilidade só com **aviso**) | D-N756, D-N761 |
| **`Cad_Rh_Parametro_Dsr`** | **`Minimo_Atrasos_Semana_Perde_Dsr`, `Minutos_Atraso_Semana_Perde_Dsr`, `Tolerancia_Atraso_Minutos`, `Maximo_Dsr_Perdidos_Semana`** (valor inicial 1) e **`Regime_Trabalhista`** (nível opcional). **Atraso vazio** (não conta) como valor inicial | D-N758, D-N761 |
| **`Mov_Rh_Dsr_Perda_Confirmacao`** | **`Atrasos_Considerados`, `Minutos_Atraso_Considerados`, `Qtd_Dsr_Perdidos` e `Justificativa`**: **quem decide a perda do DSR é o RH** (a apuração só sugere) | D-N760 |
| **`Cad_Rh_Parametro_Jornada`** | **`ID_Cargo`** (nível mais específico) e **`Horas_Semanais_Padrao`**: o cargo que mantém 44 horas | D-N757, D-N761 |
| **`Mov_Rh_Ponto_Abono`** | **`ID_Ficha_Evento`** (o comprovante; vazio = abono sem comprovante, que consome a cota) | D-N758, D-N761 |
| **`Mov_Esocial_Evento`** | **`ID_Ambiente_Envio`** (obrigatório): **produção é o padrão sempre**, a produção restrita é a escolha de quem testa; regras de isolamento do teste | D-N759, D-N761 |
| **Datas e listas fora do texto** | Em mais de uma dezena de linhas do documento 11, as datas (22/04/2024, 26/10/2026, 19/07/2021, 23/11/2026, 14/12/2026, 02/2026, 20/03/2023, 03/2024) e as listas de naturezas e classificações do S-1000 passaram a **citar o parâmetro** | D-N752 |
| **Documentos 29, 31 e 246; 275, 276 e 277** | Contagens, ondas e notas de «aplicado na revisão 68» | |

### 3. O que não entrou

- **Os campos do reembolso de despesa de saúde (S-1210, `infoReembMed`, lacuna L1).** Só o **domínio `origem_reembolso_saude`** (3 valores) entrou. **Não há entidade do S-1210 no dicionário**; desenho próprio, quando você pedir.
- **A lista de naturezas da MS0646 (lacuna L5).** O MOS diz que o **CNPJ completo** só vale para órgão público com as naturezas **1015, 1040, 1074 e 1163**; o documento 270 e o dicionário têm **cinco** (101-5, 104-0, 107-4, 116-3 e 134-1). **Não resolvi a diferença**; carreguei a lista do documento 270 (parâmetro `s1000_natureza_inscricao_completa`) e **peço a conferência** (documento 38).
- **A regra do `nrInsc` em letra minúscula (lacuna L6)** e a regra de que o **`Id` do evento** usa a inscrição com zeros à direita: **não foram escritas** como regra do Motor. O parâmetro de **pacote de comunicação** (`esocial_pacote_comunicacao`, por empresa) entrou **no domínio, sem linha de carga**.
- **O teto do RGPS** para a elegibilidade do art. 8º: **não achei tabela com vigência no dicionário** (o documento 11 trata o teto como «parametrização»). **Não criei o parâmetro `teto_rgps_mensal`**, porque **não confirmei o valor**; o aviso do art. 8º depende dele.
- **A lista das regras do documento 11 que dependem de 44 horas, de 1 DSR e de 220 horas** (item 3 da seção 8 do documento 277): **não foi feita**. Os parâmetros e os avisos entraram; a varredura do texto antigo não.
- **Os perfis de assinatura dos outros alvos** (NF-e, NFC-e, CT-e, MDF-e, NFS-e, NFCom, DeRE, Reinf, SPED, DES-IF, LCDPR, bancos): **o alvo está no domínio (provisório), mas não há perfil carregado**. Sem perfil vigente, o assinador **recusa e avisa** (é o que o desenho quer até conferir o manual de cada documento).
- **As demais enumerações de código oficial** (cerca de 145 candidatas no levantamento do documento 276) e **os itens de datas do documento 10** (Contabilidade & Fiscal): **ondas seguintes** (Q276-1 b). O `Tempo_Parcial` do **S-2500** continua enumeração.
- **O texto do lote de importação** (documento 11, as seções do lote da folha externa): **não foi reescrito** para o arquivo de teste (`tpAmb` diferente de 1). A decisão (Q277-6 c: **barrar** quando alimenta o cadastro; **aceitar só como registro** de `producao_restrita`) está no **anexo 35.3**; **os valores de ocorrência do lote não foram criados**.
- **As regras de validação não são restrição de tabela:** o aviso do art. 8º, o salário que não pode cair, o prazo do S-2206, o isolamento do teste e a pré-validação do assinante são **regras do ERP** (Motor e aplicação); o banco de dados não as impõe.

### 4. Leituras minhas e limites

- **DDL e auditoria não regerados.** O gerador se perdeu numa troca de ambiente (desde a revisão 66). **As contagens da seção 1 são soma minha:** conferi, por programa, que as 8 entidades novas têm 15, 16, 7, 9, 3, 13, 18 e 11 campos e 1, 4, 2, 4, 2, 4, 4 e 2 referências; os **+16 campos e +6 referências nas entidades existentes** são contagem manual. **Antes da próxima revisão que mexa em campos vale reconstruir o gerador, regerar o DDL e rodar a auditoria** (o «0 achados em aberto» da revisão 65 **não está confirmado** para as revisões 66, 67 e 68).
- **Os nomes dos tipos de jornada 13 a 19 e os do `regime_jornada_esocial` são meus** (o código e o texto são do MOS): ficam com a nota «nome `provisorio`».
- **A permissão** (`confirmar_perda_dsr`, `manter_parametro_dsr`, `enviar_em_producao_restrita`): o dicionário só tem **módulo e ação** (`Cad_Permissao`); **expressei as três assim, sem estrutura nova**. É **leitura minha**; um modelo mais fino não existe.
- **Motivo 36 de desligamento:** vem da **Tabela 19** do eSocial (carga das tabelas oficiais). **Não conferi** se a carga traz o 36.
- **Parâmetros `provisorio`** (entram, com aviso): o limite de 40 horas de 16/12/2027, o repouso compensatório, os dois mapeamentos de `tpRegJor` que são meus, as datas de 22/04/2024 e 19/07/2021, o Tema 9 do TST, o corte do FGTS (03/2024), os limites do portal web de 2023 e os algoritmos SHA-1 dos documentos fiscais. **Cada um tem a fonte a conferir escrita na linha.**
- **A data do prazo de «1 ano depois» da EC 141** (16/12/2027) é **cálculo meu**; o seu «2027 para 42 horas» ficou **como o texto da Emenda** (16/12/2026), conforme o documento 277. **Confirme a data que a Mlegate pratica**: é uma linha de parâmetro.
- **Q270-8:** a Q277-6 (c) que você aprovou **cobre** a recomendação (barrar na importação que alimenta o cadastro). **Mantive a seção 1.56 do documento 38 aberta** até você confirmar que vale para as cinco tabelas (S-1000, S-1005, S-1010, S-1020, S-1070).
- **O Word** destes documentos é gerado por pandoc, **com Sumário**: o Word pergunta se deve atualizar os campos ao abrir; responda **Sim**.

### 5. O que fica aberto

- **Você:** o valor do **teto do RGPS** com vigência (ou autorizo-me a buscar na Portaria); a **conferência da lista da MS0646** (4 ou 5 naturezas); **A1 ou A3** (TI); **certificado próprio ou procurador**; **a data exata do «1 ano depois»**; **a lei ou o estatuto do primeiro cliente do ramo público** (cota de abono); **Q270-8 (confirmar para as cinco tabelas), Q270-9, Q270-10 e Q274-1**; os três detalhes da **Q250-47 (b)**, a **amostra da folha** (Q259-8 b), as **37 perguntas** do envio bancário (documento 254) e os demais itens do documento 38.
- **Contador:** a **C374** (item a) e a **C376**, no documento 188; a **C375** e a **C377** são só proposta.
- **Meu lado, se você pedir:** **reconstruir o gerador do DDL e da auditoria**, o **desenho do S-1210** (reembolso de saúde), a **varredura dos documentos que não abro na nuvem** (14 a 20, 22, 33 a 48, 49 em diante), a **segunda onda de conversão** das enumerações de código oficial, os **perfis dos outros alvos de assinatura**, os **eventos do trabalhador** (D-N744), o **documento 271** (alocação em obra) e a **auditoria do CNPJ alfanumérico**.

Próximos números: D-N763, documento 279, contador C378 (a C377, sobre o PIS/Pasep da folha a partir de 01/2027, está só proposta no documento 274), documentos 275, 276 e 277 (**aplicados na revisão 68**; sem pergunta aberta), documento 270 (**Q270-8** coberta pela Q277-6 c, a confirmar; **Q270-9** e **Q270-10** abertas; RM10 e RM11), documento 274 (**Q274-1** aberta), documento 272 (consolidação da revisão 67), documento 259 (R28 e Q259-17), documento 252 (R22 e Q252-13), documento 271 (alocação em obra, a abrir); seções do doc 38 a partir de 1.58.

## Revisão 69: documento 284

*Origem: documento 284 (`284-Consolidacao-Revisao-69`), título original: Consolidação da Revisão 69 — Documento 284.*

*Você escreveu **«consolidar»**. Apliquei ao dicionário o que você aprovou e ainda não estava nele: a **auditoria universal, versão 2** (documentos 281, 282 e 283; D-N764 a D-N769): as **Q282-1 a Q282-12**, as **Q283-1 a Q283-4** e as **Q281-2 a Q281-5**. Entraram **10 entidades novas** (a trilha de alteração, o grafo de rastreio, a consulta de auditoria e a transmissão independente), **3 entidades existentes alteradas** (`Cad_Usuario`, `Cad_Perfil`, `Cad_Permissao`), **5 domínios novos**, **6 parâmetros novos** com **20 linhas de carga**. **Nenhuma tabela ganhou coluna de autoria.** O dicionário passa a ter **1.307 entidades, 15.424 campos e 3.912 referências**, e desta vez **as contagens foram medidas pelo programa de auditoria** (`audit.py`), não somadas por mim: **bateram exatamente com a previsão dos documentos 282 e 283**.*

Mlegate · Alberto Beyeler · Dezembro de 2026

*Q284-1 e Q284-2 aplicadas na revisão 70 (04/12/2026; documento 285; D-N772).*

### 1. Resumo

| **Medida** | **Revisão 68** | **Revisão 69** | **Diferença** |
|---|---|---|---|
| Entidades | 1.297 | **1.307** | **+10** |
| Campos | 15.277 | **15.424** | **+147** (143 nas entidades novas, 4 nas existentes) |
| Campos de referência (FK, contagem do programa) | 3.876 | **3.912** | **+36** (35 nas novas, 1 em `Cad_Usuario.ID_Usuario_Responsavel`) |
| Entidades mestres (com vigência) | 281 | **284** | **+3** (`Cad_Rastreio_Relacao`, `Cad_Transmissao_Familia`, `Cad_Transmissao_Resultado_Mapa`) |
| Domínios de `Cad_Classe_Sistema` | 392 | **397** | **+5** |
| Tabelas físicas (entidades + mestres) | 1.578 | **1.591** | **+13** |
| Linhas de carga | | | **20** em `Cad_Parametro_Vigente` (de 104 para **124**) |
| Revisão dos módulos | Fase 0 105, Contabilidade & Fiscal 74 | Fase 0 **106**, Contabilidade & Fiscal **75** | Folha & RH 40 e Jurídico 10 **não tocados** |

**Por onda do plano de implementação (documento 31):** Fase 0 (onda 0) **+5 entidades** (a trilha, o grafo e a consulta); Contabilidade & Fiscal (onda 3) **+5** (a transmissão).

**Auditoria automática rodada** (primeira desde a revisão 65): **0 nome repetido, 0 campo duplicado, 0 versão fora do padrão, 0 domínio referenciado fora da lista, 0 chave estrangeira para entidade inexistente**; as duas FK a mais que a «declarada» são entidades que referenciam **a si mesmas** (`ID_Evento_Causa`, `ID_Transmissao_Anterior`…), como na revisão 68. Os avisos informativos **não mudaram**: 45 domínios sem campo que os referencie e 8 entidades isoladas (os mesmos da revisão 68, documento 279). Os cinco domínios novos **estão todos referenciados por campo**.

### 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **Fase 0 (documento 01, seção 43.1)** | **As regras gerais:** nenhuma coluna de autoria (a convenção do documento 280 **foi retirada**); referência por texto e **sem FK** para a origem; exclusão também é evento, com a imagem completa; só a guarda apaga; mesma transação; gatilhos no banco; cadeia de hash por empresa; dado sensível cifrado; nível da trilha por parâmetro; agente automático; dado migrado sem histórico anterior. | D-N765, D-N766, D-N769 |
| **Fase 0 (43.2)** | **`Mov_Auditoria_Evento`** (25 campos, 10 FK: os 20 do 280, mais `Sequencia_Registro`, `Rotulo_Registro` e `Nome_Usuario_Registrado` do 282 e `ID_Evento_Revertido` e `Versao_Dicionario` do 283) e **`Mov_Auditoria_Alteracao`** (6 campos: uma linha por campo, inclusive a exclusão com o valor anterior). | D-N765, D-N767 |
| **Fase 0 (43.3)** | **O grafo:** **`Cad_Rastreio_Relacao`** (mestre, 14 campos; `Forma_Ligacao` = `campo_de_referencia`, `tabela_de_origem` ou `informada_pelo_modulo`), **`Mov_Rastreio_Vinculo`** (16 campos, 4 FK: `Operacao` criar ou desfazer, rótulo e módulo das duas pontas) e **`Mov_Auditoria_Consulta`** (10 campos, com `simulacao_restauracao`). Regras da consulta: nós e arestas, dois sentidos, todos os caminhos, ciclo, limite por caminho, **nó sem permissão bloqueia só o seu caminho**. | D-N765, D-N766 |
| **Fase 0 (43.4)** | **A restauração (R1 a R11):** restaurar registro apagado, reverter alteração e reverter operação; ato novo com `ID_Evento_Revertido`; mesmo identificador nunca reaproveitado; mesmas regras da criação; simulação; o que saiu do ERP não volta (só aviso de retificação); permissão por módulo, motivo e aprovação da Régua. | D-N767, D-N768 |
| **Fase 0 (43.5)** | **5 domínios:** `tipo_acao_auditoria` (18 valores), `canal_acao_auditoria` (7), `tipo_relacao_rastreio` (11), `tipo_transmissao` (23) e `motivo_retificacao_transmissao` (6). | D-N766 |
| **Fase 0 (43.6)** | **6 parâmetros** em `parametro_vigente` (de 49 para **55 nomes**) e **20 linhas** de carga, todas `provisorio`: `auditoria_nivel_trilha` (`*` = campo; 5 tabelas técnicas = nenhum), `auditoria_exige_motivo` (9 ações), `auditoria_prazo_guarda_meses` (60), `rastreio_profundidade_maxima` (10), `auditoria_restauracao_prazo_dias` (1825) e `auditoria_restauracao_exige_aprovacao` (2 módulos). | D-N752, D-N766, D-N768 |
| **`Cad_Usuario`** | **`Tipo_Agente`** (pessoa, rotina interna, integração externa, Motor de Regras, importação, portal externo), **`Nome_Agente`** e **`ID_Usuario_Responsavel`**; **`ID_Participante` passa a opcional**. | Q282-9 |
| **`Cad_Perfil`** | **`Acesso_Total`**: vê todos os nós e todo o histórico, **com a consulta registrada**. | Q282-10 |
| **`Cad_Permissao`** | **`Acao`** ganha **5 valores**: `rastrear_origem`, `rastrear_consequencia`, `ver_historico_alteracao`, `restaurar_registro` e `reverter_alteracao`. | D-N766, D-N768 |
| **Contabilidade & Fiscal (documento 10, seção 63)** | **A transmissão independente:** **`Mov_Transmissao_Registro`** (30 campos, 13 FK, imutável: o envio), **`Mov_Transmissao_Retorno`** (11 campos, 3 FK: uma linha por resposta), **`Mov_Transmissao_Ocorrencia`** (9 campos, 1 FK), **`Cad_Transmissao_Familia`** (mestre, 13 campos) e **`Cad_Transmissao_Resultado_Mapa`** (mestre, 9 campos, 1 FK). **Sem campo novo nos módulos**; o hash, o recibo e a situação que eles já têm são **conferidos** contra o que o motor gravou. Régua comum de 7 resultados; DeRE entra pelo envio e retorno; guarda do transmitido pelo `Cad_Obrigacao_Guarda_Arquivo`. | Q282-5 a Q282-7, Q282-12, Q281-2, Q281-3 |
| **Documentos 14, 29, 31, 38, 246; 280 a 283** | Histórico (D-N770), contagens, ondas e notas de «aplicado na revisão 69». | |

### 3. O que não entrou

- **A carga de `Cad_Rastreio_Relacao`.** O desenho prevê a carga inicial **gerada do próprio dicionário por script** (cada campo de referência é uma relação candidata; as ligações genéricas e as tabelas de origem são classificadas à mão). Gerar e classificar umas **3.900 candidatas** é um trabalho próprio, **que não fiz nesta revisão**. Até lá o motor **não tem relação catalogada** e o grafo fica vazio para os módulos já desenhados. **Posso fazer como próximo passo, por módulo.**
- **A carga de `Cad_Transmissao_Familia` e de `Cad_Transmissao_Resultado_Mapa`.** O mapeamento do resultado de cada família é **provisório e fechado módulo a módulo** (documentos 280 e 282); preciso, para cada família, do campo exato de hash, recibo, envio anterior e situação, que está nos módulos (SPED, MIT, bancos, eSocial, Reinf, DCTFWeb, NF-e…). **Não preenchi nada que eu não tenha conferido.** Sem a linha da família, o motor **recusa o envio e avisa**, como em todo parâmetro sem valor (D-N752).
- **Nenhuma coluna física de autoria** (a convenção do 280 caiu) e **nenhum campo novo nos módulos de negócio**. Os campos de autoria **de negócio** (`ID_Usuario_Confirmacao`, `ID_Gestor_Registro`…) **ficam**.
- **As regras de gravação e de restauração não são restrição de tabela:** a trilha na mesma transação, os gatilhos no banco, a simulação, a ordem pai-antes-do-filho, a conferência de hash e o aviso de retificação são **regras do ERP e da infraestrutura**; o dicionário descreve, o banco não as impõe sozinho.
- **O DDL (T-SQL e PostgreSQL), os índices e os comentários de coluna não foram regerados** (o gerador continua perdido). As **tabelas físicas (1.591)** são entidades mais mestres; **as chaves estrangeiras físicas, os índices e os comentários não foram recalculados**.

### 4. Leituras minhas, para você corrigir

- **Três ações a mais no domínio `tipo_acao_auditoria`:** `excluiu` (exclusão física; o 280 só tinha `excluiu_logicamente`, e o 282 diz que toda exclusão é evento), `tratar_ocorrencia` (o 282 diz que o tratamento da recusa é evento da trilha) e `receber_retorno` (o exemplo do 283 grava um evento de retorno). O 283 contou «+3» valores sobre as 12 do 280; com os três acréscimos e os três do 283 ficaram **18**. Só `excluiu` entra também em `auditoria_exige_motivo` (como o 283 pede para a exclusão física).
- **O quinto domínio (`tipo_transmissao`) ficou como lista de códigos de `Cad_Transmissao_Familia.Nome`, sem chave estrangeira.** O 282 diz «+5 domínios» e só quatro têm campo que os referencie por FK; a família era a única que precisava de um tipo. Acrescentei `mit` e `fgts_digital` aos 21 valores do 280.
- **`auditoria_restauracao_exige_aprovacao`:** o 283 diz «fiscal, contábil e folha»; o dicionário tem **um módulo «Contabilidade & Fiscal»** e **um «Folha & RH»**, então a carga tem **duas linhas** (não três). Se você quiser fiscal e contábil separados, é preciso separar a permissão antes.
- **`auditoria_restauracao_prazo_dias` = 1825** (60 meses × 365 dias, aproximado), igual à guarda; **mudar um exige mudar o outro** (está escrito na fonte da linha).
- **Todo parâmetro novo entra `provisorio`** e com início em 04/12/2026: os valores iniciais (60 meses, 10 níveis, 1825 dias) são os dos documentos 280 e 283, e **os prazos de guarda por tipo (folha, eSocial, Reinf, nota) dependem do contador** (pergunta do documento 188, ainda por escrever).
- **A auditoria é de tudo que está no dicionário.** O que ainda não li inteiro (documento 281, seção 2: o 250 fora do desenho, o 252 e o 259 restantes, o 188 e o 167) **você dispensou na Q281-5**.

### 5. Perguntas (respondidas em 04/12/2026: seguir as recomendações, D-N771; nada aplicado, entram na próxima consolidação)

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| **Q284-1** | **Nível da trilha das entidades de transmissão.** As cinco tabelas da transmissão independente (`Mov_Transmissao_Registro`, `_Retorno`, `_Ocorrencia`, `Cad_Transmissao_Familia` e `_Resultado_Mapa`) **são imutáveis** (as duas primeiras e a terceira) ou mestres de pouca mudança. Gravar a trilha de criação campo a campo para as três imutáveis **duplicaria** o que já é o próprio registro. Marcá-las como `nenhum` em `auditoria_nivel_trilha`, como as outras tabelas técnicas (`Mov_Auditoria_Evento` e companhia)? Os dois cadastros (família e mapa) **continuam com trilha por campo**. | **APROVADA em 04/12/2026 (D-N771).** **Sim**: três linhas a mais na carga de `auditoria_nivel_trilha`. O evento de auditoria do envio e do retorno (`transmitiu`, `receber_retorno`) **continua**, só não repete cada campo. |
| **Q284-2** | **Certificado e senha: guardar a senha cifrada e tornar o vencimento ativo.** **O que já está no dicionário** (`Cad_Certificado_Digital`, Fase 8): `Data_Emissao`, `Data_Validade`, `Dias_Aviso_Vencimento`, `Situacao` (`ativo`, `vencido`, `revogado`, `substituido`), `ID_Certificado_Substituto` (renovação), `Local_Guarda`, `Referencia_Cofre`, e o uso por empresa e vigência (`Cad_Certificado_Digital_Uso`). **O que diverge do seu pedido:** o dicionário diz que a **chave e a senha nunca entram no banco** e ficam num «cofre» externo, mas **o cofre não é uma entidade**: só existe o campo de referência (também nos CSC, CSRT e Client Secret). **O que falta:** (a) onde e como a senha é cifrada; (b) o arquivo do certificado A1 (.pfx) como segredo cifrado; (c) o **aviso de vencimento** não é uma regra (o campo existe, mas nada o usa; `Dias_Aviso_Vencimento` devia ser parâmetro com vigência, D-N752); (d) o assinador **só recusa** certificado vencido no eSocial (regra 7), não em todo uso; (e) o `Situacao` `vencido` não tem quem o atualize; (f) falta a **impressão digital** e o **CNPJ do titular lido do certificado** (alfanumérico, D-N751) para conferir com a empresa. **Proposta:** **(1) uma entidade mestre `Cad_Cofre_Segredo`** (empresa, tipo do segredo: `certificado_pfx`, `senha_certificado`, `client_secret`, `csc`, `csrt`; conteúdo **cifrado** (AES-256-GCM, vetor e versão da chave), `Data_Rotacao`; **a chave mestra fica fora do banco**, em serviço de chaves ou HSM, e há uma chave de dados por empresa), **que substitui os campos `Referencia_Cofre*`** (cada um passa a apontar para ela); **(2)** o segredo **nunca** volta em consulta, relatório, log ou trilha: o assinador o decifra **só em memória**, na hora de assinar, e cada uso gera **evento de auditoria sem o valor**; **(3)** `Cad_Certificado_Digital` ganha `Impressao_Digital`, `Cnpj_Titular` (alfanumérico) e `ID_Segredo_Arquivo` e `ID_Segredo_Senha` (para o A3, só o PIN opcional, sem arquivo); **(4)** parâmetros com vigência: `certificado_aviso_dias` (por exemplo 60, 30, 15 e 7) e `certificado_bloquear_vencido` (**sim, em todo uso**); **(5)** uma rotina diária marca `vencido` e avisa o responsável (`ID_Participante_Responsavel_Guarda`) e o contador; **(6)** a **troca de senha ou de arquivo** é feita só por perfil com permissão própria (`Acao` nova `gerir_segredo`) e **é evento da trilha**. **Custo:** 1 entidade mestre nova (+1 entidade, +1 mestre, cerca de 11 campos, 4 FK), 3 campos novos no certificado, 2 parâmetros e 1 domínio (`tipo_segredo_cofre`). **Não aplicado**; entra na próxima consolidação. | **APROVADA em 04/12/2026 (D-N771).** **Sim**, as seis partes |

**Próximos números: D-N772, documento 285.**

## Revisão 70: documento 285

*Origem: documento 285 (`285-Consolidacao-Revisao-70`), título original: Consolidação da Revisão 70 — Documento 285.*

*Mlegate · ERP · Dicionário de dados · 04/12/2026*

*Alberto escreveu «consolidar» depois de aprovar a Q284-1 e a Q284-2 pela recomendação (D-N771). Este documento diz o que entrou no dicionário, o que mudou em relação ao que eu tinha proposto e o que ainda precisa de decisão.*

### 1. Resumo

A **revisão 70** aplica ao dicionário o **cofre de segredos cifrado** e o **vencimento ativo do certificado** (Q284-2) e a **trilha `nenhum`** das três entidades imutáveis da transmissão (Q284-1). Resposta à sua pergunta sobre o assinador universal: o certificado de cada empresa, a senha **cifrada** e a vigência estão agora desenhados.

A contagem foi **medida pelo programa de auditoria** (`audit.py`), sobre os 14 arquivos de módulo:

| Medida | Revisão 69 | Revisão 70 | Diferença |
|---|---|---|---|
| Entidades | 1.307 | **1.308** | +1 |
| Campos | 15.424 | **15.442** | +18 |
| Campos de referência (FK) | 3.912 | **3.921** (3.919 para entidade; 2 autorreferências) | +9 |
| Entidades mestres | 284 | **285** | +1 |
| Domínios em `Cad_Classe_Sistema` | 397 | **398** | +1 |
| Tabelas físicas esperadas | 1.591 | **1.593** | +2 |

**Nenhum erro de integridade:** nenhum nome repetido, campo duplicado, versão fora do padrão, domínio fora da lista ou chave estrangeira para entidade inexistente. Os avisos informativos não mudaram (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0, revisão 107** (seção 44) e **Jurídico (Fase 8), revisão 11**. Os outros 12 não foram alterados.

### 2. O que entrou

| Item | Onde | O que mudou |
|---|---|---|
| **`Cad_Cofre_Segredo`** (nova, mestre, 16 campos, 4 FK) | Fase 0, seção 44 | O cofre: certificado A1 (arquivo), senha ou PIN, Client Secret, CSC e CSRT, **cifrados** (AES-256-GCM, vetor, versão da chave de dados). Segredo substituído ou revogado não assina mais. |
| `Cad_Certificado_Digital` | Jurídico, seção 12 | **+4**: `Impressao_Digital`, `Cnpj_Titular` (alfanumérico, D-N751), `ID_Segredo_Arquivo`, `ID_Segredo_Senha`. **−2**: `Referencia_Cofre` e `Dias_Aviso_Vencimento`. Saldo +2 campos. |
| 3 campos de referência ao cofre | Fase 0 | `Referencia_Cofre_Csrt`, `Referencia_Cofre_Csc` (configuração de emissão) e `Referencia_Cofre_Segredo` (credencial das autoridades) viram `ID_Segredo_Csrt`, `ID_Segredo_Csc` e `ID_Segredo_Client`, **referência ao cofre**. |
| `Cad_Permissao.Acao` | Fase 0 | +`gerir_segredo`. |
| Domínio `tipo_segredo_cofre` (5 valores) | `Cad_Classe_Sistema` | `certificado_pfx`, `senha_certificado`, `client_secret`, `csc`, `csrt`. Aberto, provisório. |
| `tipo_acao_auditoria` | Fase 0, seção 43.5 | De 18 para **20 ações**: +`gerir_segredo` e +`usar_segredo`. |
| 2 parâmetros novos | `parametro_vigente` (55 para 57) | `certificado_aviso_dias` (60, 30, 15, 7) e `certificado_bloquear_vencido` (sim). |
| 7 linhas de carga | `Cad_Parametro_Vigente` (124 para 131) | Os 2 parâmetros acima; **Q284-1**: trilha `nenhum` em `Mov_Transmissao_Registro`, `_Retorno` e `_Ocorrencia`; trilha `cabecalho` em `Cad_Cofre_Segredo`; motivo obrigatório em `gerir_segredo`. Tudo provisório, início em 04/12/2026. |
| Regras do assinador | Jurídico, seção 20 | O assinador decifra o segredo só em memória; cada uso gera o evento `usar_segredo` **sem o valor**; **certificado vencido, revogado ou substituído é recusado em todo uso**. |

### 3. O que não entrou

- **A carga do catálogo de relações do grafo** e das **famílias de transmissão e do mapa de resultados** (documento 284, seção 3), como antes.
- **O DDL e o T-SQL** não foram regerados (o gerador continua perdido). Esperadas: **1.593 tabelas físicas**.
- **O serviço de chaves** (onde fica a chave mestra) é decisão de infraestrutura e não está no dicionário: Q285-2.

### 4. Leituras minhas, para você corrigir

- **O cofre tem 16 campos, não 11.** Eu tinha dito «cerca de 11». Por ser mestre, a entidade leva `ID_Segredo_Versao` e as três colunas de vigência (4 campos a mais). Se preferir o cofre **sem vigência** (versão nova = segredo novo, ligado pelo `ID_Segredo_Substituido`), cai para 12 campos e deixa de ser mestre.
- **O certificado ganhou 4 campos e perdeu 2** (saldo +2). A Q284-2 dizia «3 campos novos» e a D-N771 «4»; valeu a D-N771. A perda de `Dias_Aviso_Vencimento` é a «substituição pelo parâmetro» que você aprovou; o aviso deixa de poder ser diferente por certificado.
- **Só quatro dos nove campos `Referencia_Cofre*` foram trocados** (certificado, CSC, CSRT e Client Secret, os que a Q284-2 citou). **Ficaram como texto** os cinco do canal bancário (`Referencia_Cofre_Segredo`, `Referencia_Cofre_Chave_Aplicacao`, `Referencia_Cofre_Callback`; Tesouraria) e da credencial do PFE (`Referencia_Cofre_Credenciais` nas duas entidades; Contabilidade e Fiscal): Q285-1.
- **Duas ações novas** em `tipo_acao_auditoria` (`gerir_segredo` e `usar_segredo`), porque a Q284-2 manda gerar evento a cada uso e a cada troca e a lista não tinha. **O motivo é obrigatório** na troca (`auditoria_exige_motivo`).
- **`cabecalho` na trilha do cofre:** a trilha registra que o segredo mudou, nunca o conteúdo.
- **O `Acesso_Total` não vê o conteúdo do segredo** (nem o administrador). Está escrito na seção 44.1.
- **Valores iniciais meus:** avisos em 60, 30, 15 e 7 dias; bloqueio sim; todos `provisorio`.

### 5. Perguntas (respondidas em 04/12/2026: seguir as recomendações, D-N773; nada aplicado, entram na próxima consolidação)

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| **Q285-1** | **Migrar para o cofre os 5 campos que ficaram como texto?** Canal bancário (3 campos, Tesouraria) e credencial do PFE (2 campos, Contabilidade e Fiscal). Hoje só dizem «onde está» num cofre de fora. Migrar dá uma regra única para todo segredo do ERP, com cifra, rotação e evento de uso; custa 5 campos trocados por referência (+5 FK), sem entidade nova, e mexe no texto do documento 250. | **APROVADA em 04/12/2026 (D-N773).** **Sim**, os 5 na próxima consolidação |
| **Q285-2** | **Onde fica a chave mestra?** (a) **serviço de chaves gerenciado** (KMS, com HSM do provedor), (b) HSM próprio, (c) chave num arquivo protegido do servidor. A escolha **não muda o dicionário** (a entidade tem `Versao_Chave_Dados`), mas muda custo, a exigência do contador e o plano de recuperação. | **APROVADA em 04/12/2026 (D-N773).** **(a)**: serviço de chaves gerenciado; (c) só em desenvolvimento |

**Segue em aberto, sem bloquear:** A1 ou A3 (o A3 exige agente local ou HSM para assinar; o desenho do agente fica para o documento da transmissão) e certificado próprio ou procurador.

**Próximos números: D-N774, documento 286.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*

*Q285-1 e Q285-2 aplicadas na revisão 71 (04/12/2026; documento 286; D-N774).*

## Revisão 71: documento 286

*Origem: documento 286 (`286-Consolidacao-Revisao-71`), título original: Consolidação da Revisão 71 — Documento 286.*

*Mlegate · ERP · Dicionário de dados · 04/12/2026*

*Alberto escreveu «consolidar» depois de aprovar a Q285-1 e a Q285-2 pela recomendação (D-N773). Este documento diz o que entrou no dicionário e o que mudou em relação ao que eu tinha proposto.*

### 1. Resumo

A **revisão 71** migra para o cofre de segredos cifrado os **5 campos de texto** que tinham ficado com «onde está o segredo» (Q285-1) e registra a decisão da **chave mestra** (Q285-2). **Nenhuma entidade nova e nenhum campo a mais**: cada campo de texto foi **trocado** por uma referência a `Cad_Cofre_Segredo`. Agora **todo segredo do ERP** (certificado, senha, Client Secret, CSC, CSRT, chave da aplicação do banco, segredo do webhook e credencial do PFE) tem a mesma regra: cifrado, com rotação e evento de uso.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 70 | Revisão 71 | Diferença |
|---|---|---|---|
| Entidades | 1.308 | **1.308** | 0 |
| Campos | 15.442 | **15.442** | 0 |
| Campos de referência (FK) | 3.921 | **3.926** (3.924 para entidade; 2 autorreferências) | +5 |
| Entidades mestres | 285 | **285** | 0 |
| Domínios em `Cad_Classe_Sistema` | 398 | **398** | 0 (os valores de `tipo_segredo_cofre` vão de 5 para 8) |
| Tabelas físicas esperadas | 1.593 | **1.593** | 0 |

**Nenhum erro de integridade** (nome repetido, campo duplicado, versão fora do padrão, domínio fora da lista, FK para entidade inexistente); avisos iguais (45 domínios sem campo e 8 entidades isoladas). Módulos tocados: **Fase 0 (revisão 108)**, **Tesouraria (revisão 16)** e **Contabilidade e Fiscal (revisão 76)**; o texto do **documento 250** ganhou uma nota. Os outros 11 módulos não foram alterados.

### 2. O que entrou

| Módulo | Entidade | Saiu (texto) | Entrou (referência ao cofre) | Tipo do segredo |
|---|---|---|---|---|
| Tesouraria | `Cad_Conta_Bancaria_Canal` | `Referencia_Cofre_Segredo` | `ID_Segredo_Client` (opcional) | `client_secret` |
| Tesouraria | `Cad_Conta_Bancaria_Canal` | `Referencia_Cofre_Chave_Aplicacao` | `ID_Segredo_Chave_Aplicacao` (opcional) | `chave_aplicacao` |
| Tesouraria | `Cad_Conta_Bancaria_Canal_Webhook` | `Referencia_Cofre_Callback` | `ID_Segredo_Callback` (opcional) | `segredo_callback` |
| Contabilidade e Fiscal | `Cad_Integra_Contador_Configuracao` | `Referencia_Cofre_Credenciais` | `ID_Segredo_Credenciais` | `credencial_pfe` |
| Contabilidade e Fiscal | `Cad_Destda_Parametro_Uf` | `Referencia_Cofre_Credenciais` | `ID_Segredo_Credenciais` (opcional) | `credencial_pfe` |

Também entraram: **3 valores novos** em `tipo_segredo_cofre` (`chave_aplicacao`, `segredo_callback`, `credencial_pfe`), a **regra da chave mestra** na seção 44.1 da Fase 0 (**serviço de chaves gerenciado**, KMS com HSM do provedor; arquivo protegido do servidor só em desenvolvimento) e o **requisito de infraestrutura** no plano de implementação (documento 31).

### 3. O que não entrou

- **As cargas** do catálogo de relações do grafo (`Cad_Rastreio_Relacao`, ~3.900 candidatas) e das famílias de transmissão e do mapa de resultados.
- **O DDL e o T-SQL** não foram regerados (o gerador continua perdido). Esperadas: **1.593 tabelas físicas**.
- **A escolha do provedor do serviço de chaves** (nuvem e produto) e o plano de recuperação da chave mestra: é decisão de infraestrutura, fora do dicionário.

### 4. Leituras minhas, para você corrigir

- **Reaproveitei `client_secret` para o segredo do canal bancário** (em vez de criar um valor só para o banco). Os três valores novos (`chave_aplicacao`, `segredo_callback`, `credencial_pfe`) são nomes meus.
- **O `Dias_Aviso_Vencimento` do canal bancário (Tesouraria) ficou**: é o aviso de vencimento da credencial do banco; só o do **certificado** virou parâmetro (revisão 70).
- **Os campos novos mantêm a obrigatoriedade dos antigos**: o do Integra Contador continua obrigatório; os demais, opcionais.
- **No documento 250 não reescrevi as tabelas antigas**: acrescentei uma nota no fim dizendo que os nomes `Referencia_Cofre*` são lidos como os campos novos (o texto original fica como histórico).

### 5. Perguntas para você

Nenhuma nova. **Seguem abertas, sem bloquear:** A1 ou A3 (o A3 exige agente local ou HSM para assinar) e certificado próprio ou procurador.

**Próximos números: D-N775, documento 287.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
