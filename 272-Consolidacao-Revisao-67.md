# Consolidação da Revisão 67 — Documento 272

*Você escreveu **«consolidar»**. Apliquei ao dicionário o desenho do **documento 270 (versão 4)** (D-N741 a D-N745), com as suas respostas **Q270-1 a Q270-7**: o **XML do S-1000** (informações do empregador no eSocial) entra **pelo lote da folha externa**, com as mesmas regras do S-1010, S-1020, S-1005 e S-1070 (revisões 64 a 66). O S-1000 **cadastra o empregador** (`Cad_Rh_Empregador_Esocial`) **e a isenção** (`Cad_Rh_Empregador_Esocial_Isencao`), **confere o evento com o participante da matriz** e **guarda o XML transmitido** em `Mov_Esocial_Evento`. **O dicionário não muda de tamanho: continua com 1.289 entidades, 15.169 campos e 3.846 referências.** Entraram **6 valores de enumeração** e as descrições. **Aviso meu:** o **DDL e a auditoria automática não foram regerados** (a ferramenta que os gerava se perdeu numa troca de ambiente; seção 4).*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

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

# 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote.Formato_Arquivo`** | Valor **`xml_s1000`** (evento `evtInfoEmpregador`): um evento por arquivo, o **envio de lote** ou uma pasta compactada; mesmas regras do `xml_s1010`; **um tipo de evento por lote**; leiaute 2.x barrado; **não gera título, lançamento nem retorno**; **não cria empresa nem filial** | D-N741; Q270-1 |
| **`Mov_Rh_Folha_Externa_Lote`** (descrições) | `Indicador_Apuracao` (`sem_apuracao`), `Situacao` (`cadastro_aplicado`) e `Quantidade_Registros` valem também para o lote do S-1000 | D-N741 |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia.Codigo_Ocorrencia`** | **5 valores:** `empregador_divergente`, `empregador_nao_cadastrado`, `classificacao_desconhecida`, `ente_desconhecido`, `participante_divergente`. `empresa_divergente`, `versao_mesmo_inicio`, `arquivo_duplicado`, `xml_fora_do_esquema` e `inscricao_nao_suportada` (CPF e classificações 21 e 22) valem também para o S-1000. **As doze conferências do leiaute** (que o esquema não impõe) dão `xml_fora_do_esquema`; **sem natureza jurídica** cadastrada as que dependem dela não rodam e o lote **avisa** | D-N741, D-N745; Q270-1 a Q270-4, Q270-7 |
| **`Cad_Rh_Empregador_Esocial`** | Descrição da entidade: **os dados vêm do participante da matriz** (inscrição, natureza, ente federativo); a importação **confere e nunca grava no participante**; **alteração = nova vigência** (a anterior encerra no dia anterior); a alteração **substitui o período** (só `Data_Inicio_Eventos_Nao_Periodicos` e `Forma_Envio_Orgao_Publico` são copiados; na inclusão ficam vazios com **aviso**). Descrições de `ID_Empresa`, `Data_Inicio_Eventos_Nao_Periodicos`, `ID_Classificacao_Tributaria` (21 e 22 barradas), `Micro_Pequena_Empresa` (não deriva do regime), `Opcao_Registro_Eletronico`, `ID_Ente_Federativo_Responsavel` (guarda o valor enviado; fonte = participante), `Forma_Envio_Orgao_Publico` e `Usa_Siafi` (só no pacote de 14/12/2026) | D-N742, D-N745; Q270-2, Q270-3, Q270-7 |
| **`Cad_Rh_Empregador_Esocial_Isencao`** | Descrição: **uma linha por versão do empregador que traz `dadosIsencao`, com a mesma vigência da versão** | D-N745; Q270-6 |
| **`Mov_Esocial_Evento`** | Descrições de `Xml_Evento` e `Evento_Importado`: **cada evento S-1000 lido** (inclusão, alteração e exclusão) vira **evento aceito e importado, com o XML**, sem recibo e sem data de envio; **a última versão enviada** é a da versão com o evento aceito mais recente; o histórico completo fica | D-N743, D-N745; Q270-5 |

# 3. O que não entrou

- **Nenhum campo, entidade, Carga ou valor de cadastro novo.** O S-1000 cabe nos campos que o dicionário já tinha desde a revisão 17.
- **Declarante pessoa física** (S-1000 por CPF, classificações 21 e 22, CAEPF): **barrado** na importação; **desenho próprio**, sem pedido ainda. **A incoerência do documento 10** («`Cad_Empresa` é pessoa jurídica») **não foi corrigida aqui**.
- **Os eventos do trabalhador (S-2xxx e S-3000):** a sua regra de 04/12/2026 (**D-N744**: dados do participante do colaborador e do vínculo, importação conferida, alteração em nova vigência, evento transmitido guardado com o XML) **está registrada, sem desenho e sem aplicação**; ela **muda a D-N218** («importado sem XML», S-2200). **Abro o desenho quando você pedir.**
- **O gerador do S-1000 de saída:** **não li e não alterei**. O aviso ao RH quando o participante da matriz muda (natureza ou ente federativo) é do gerador e fica para quando eu o ler.
- **A alocação temporária de colaborador e projeto em obra** (Q267-5): **documento 271**, quando você pedir.
- **As regras de validação não são restrição de tabela:** a comparação com a versão existente, a recusa do lote misto e do leiaute antigo, as doze conferências, o aviso de natureza ausente e a exclusão que só avisa são **regras do ERP** (documento 270, RM1 a RM9); o banco de dados não as impõe.

# 4. Leituras minhas e limites

- **DDL e auditoria não regerados.** Os scripts e o modelo que geravam o DDL, o T-SQL e a auditoria de 0 achados se perderam numa troca de ambiente do assistente. **Fiz só uma conferência manual dos textos:** cada valor novo aparece no campo e na nota da revisão. **O resultado «0 achados em aberto» da revisão 65 não está confirmado para as revisões 66 e 67.** Antes da próxima revisão que mexa em campos vale **reconstruir o gerador e regerar o DDL** (esperado: 1.566 tabelas, 4.123 chaves, 4.211 índices e 12.852 comentários).
- **Não testei a importação do S-1000.** O S-1000 que você mandou em 01/12/2026 é do **leiaute 2.2.2** (barrado pelo ERP) e **não consegui relê-lo** nesta sessão; **não há amostra do S-1.x**. **O mapeamento vem só do esquema XSD S-1.3** (`evtInfoEmpregador` e `tipos.xsd`). Para testar preciso de um **S-1000 do S-1.x**, de preferência **com alteração**, **com `dadosIsencao`** e **de órgão público com `cnpjEFR`**; não bloqueia nada.
- **Não li o manual de orientação do eSocial (S-1.3)**: o texto das regras que o esquema só cita pelo nome (`REGRA_VALIDA_EMPREGADOR`, `REGRA_INFO_EMP_VALIDA_DTINICIAL`, `REGRA_VALIDA_DT_FUTURA`, `REGRA_ENVIO_PROC_FECHAMENTO`, `REGRA_TAB_PERMITE_EXCLUSAO`) **não foi conferido**; o período sobreposto como divergência é **leitura minha**, pelo nome da regra `REGRA_INFO_EMP_PERIODO_CONFLITANTE`.
- **A escolha do pacote de esquema** (01/12/2026 sem `indSiafi`; 14/12/2026 e 18/01/2027 com) **não está definida**: **leitura minha** é que o ERP valida contra o pacote vigente na data da importação; **não conferi** como a validação escolhe o pacote.
- **A carga de `Cad_Natureza_Juridica`:** a conferência por natureza usa `Codigo` e `Grupo`; **não conferi** se a carga traz o `Grupo` para **todas** as naturezas citadas (101-5, 214-3, 126-0 etc.).
- **O Word** destes documentos é gerado por pandoc, agora **com Sumário**: o Word pergunta se deve atualizar os campos ao abrir; responda **Sim**.

# 5. O que fica aberto

- **Você:** os três detalhes da **Q250-47 (b)**, a **amostra da folha** (Q259-8 b), as **37 perguntas** do envio bancário (documento 254) e os demais itens do documento 38; **amostras do S-1.x** do S-1005, S-1010, S-1020, S-1070 e **S-1000** (não bloqueiam). **O documento 270 não tem pergunta aberta.**
- **Contador:** a **C374** (item a) e a **C376**, no documento 188; a **C375** (FGTS) é só proposta.
- **Meu lado, se você pedir:** o **desenho dos eventos do trabalhador** (D-N744), o **documento 271** (alocação temporária de colaborador e projeto em obra) e **reconstruir o gerador do DDL e da auditoria**.

Próximos números: D-N747, contador C377 (próxima do contador) e C375 (proposta no documento 252), documento 271 (alocação em obra, a abrir), documento 273, documento 270 (RM10 e Q270-8), documento 267 (RE7 e Q267-8), documento 268 (RP9 e Q268-9), documento 265 (RL7 e Q265-7), documento 263 (RS9 e Q263-11), documento 259 (R28 e Q259-17), documento 252 (R22 e Q252-13), R159 (do documento 250), Q250-79, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.56.
