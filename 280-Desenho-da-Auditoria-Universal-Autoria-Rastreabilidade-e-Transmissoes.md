# Auditoria universal: autoria, rastreabilidade e transmissões — Documento 280

*Você escreveu que a auditoria que faltava são **duas coisas**: (1) **rastreabilidade**, ou seja, de onde cada dado veio e o que ele afetou, nativa em cada módulo, com acesso limitado por permissão e total para o administrador; e (2) **autoria**: quem lançou, quando, e quem alterou e quando, **mesmo quando for automático**. Em seguida pediu que isso cubra as **transmissões** (notas, eSocial, Reinf, DeRE): origem, hash de envio e retificações, e o **retorno** (sucesso, recusa e outros). A «auditoria» do documento 279 era só a conferência de contagem do dicionário; **não era isto**. Este documento é o desenho. **Nada foi aplicado ao dicionário**; ele só entra quando você escrever «consolidar».*


> **Atualização (04/12/2026, documento 282):** você corrigiu este desenho (rastreabilidade não linear; histórico completo; trilha independente da origem). **O documento 282 substitui a convenção das quatro colunas (seção 3.1, Q280-1), o «nível 1» do rastreio (seção 4.1), a «cadeia» da consulta (4.3), o registro único de transmissão (seção 5, Q280-8) e ajusta as Q280-5 e Q280-10.** O restante vale. **As perguntas Q280-1 a Q280-11 estão todas, reescritas, no documento 282 (Q282-1 a Q282-12); não responda por aqui.**

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado em parte na revisão 69 (04/12/2026; documento 284; D-N770): o que sobreviveu ao documento 282 (a trilha de alteração, o agente automático, o `Acesso_Total`, as ações, os parâmetros, a consulta de rastreio) está no dicionário (Fase 0, seção 43); **as quatro colunas de autoria, o «nível 1» lido da origem, o registro único editável de transmissão e as Q280 foram substituídos pelo documento 282**. Este documento fica como histórico.*

# 1. Resumo

**O que você pediu já é um princípio seu.** O documento 00 diz: «Auditabilidade universal: quem fez, quando e por quê é registrado em todo módulo e em toda exceção ou override». O inventário dos motores (documento 246, nº 12) marca esse motor em **35%**: hoje só existem logs específicos (aplicação de regra, acesso a dado sensível, fechamento) e falta a trilha geral. A **Q246-3** perguntava isso e está aberta; a sua mensagem a responde no sentido da trilha geral (**leitura minha**, a confirmar na Q280-2).

**O que o dicionário tem hoje, em três frases.** (1) **Autoria é avulsa:** 71 entidades têm algum campo `ID_Usuario…` (20 nomes diferentes: `ID_Usuario`, `ID_Usuario_Confirmacao`, `ID_Usuario_Registro`…), cada uma do seu jeito; nenhuma regra faz toda tabela dizer quem criou e quem alterou, e o `Cad_Usuario` só comporta pessoa, então **uma ação automática não tem autor**. (2) **A rastreabilidade é por módulo:** há 63 campos de «referência genérica» e algumas tabelas de origem (`Mov_Reinf_Evento_Origem`, `Mov_Dctfweb_Origem`, `Mov_Efd_Origem_Contabil`, `Mov_Desif_Compensacao_Origem`), mas **nenhuma forma de partir de um dado e andar para trás e para frente por todos os módulos**. (3) **As transmissões seguem cada uma o seu modelo:** só a Reinf e a DCTFWeb guardam o hash do conteúdo; cada módulo tem a sua própria lista de situações (7 na NF-e, 6 no eSocial, 8 na Reinf, 7 na DCTFWeb); e a **DeRE não tem entidade de transmissão** (seção 2.3).

**A proposta, em uma linha por parte.**

| **Parte** | **O que entra** |
|---|---|
| **A. Autoria** | Quatro colunas padrão em **toda** tabela (criou, quando, alterou, quando), por convenção geral. Usuário passa a poder ser **agente automático**, com «em nome de». **Trilha de alteração geral**: um evento por ação (`Mov_Auditoria_Evento`) e uma linha por campo mudado, com valor anterior e novo (`Mov_Auditoria_Alteracao`). Nível, motivo exigido e prazo de guarda **são parâmetros com vigência** (D-N752). |
| **B. Rastreabilidade** | **Catálogo de relações** (`Cad_Rastreio_Relacao`): cada módulo registra quais entidades derivam de quais, e como (campo, tabela de origem ou vínculo gravado). **Vínculo gravado** (`Mov_Rastreio_Vinculo`) só onde não há campo nem tabela de origem, e para valor calculado, com a contribuição. Consulta de **precedentes e dependentes** com permissão por nó; o administrador (**Acesso Total**) vê tudo, mas **a consulta também fica registrada** (`Mov_Auditoria_Consulta`). |
| **C. Transmissões** | Um **registro de transmissão único** (`Mov_Transmissao_Registro`), uma linha por envio: origem, **hash do conteúdo exato enviado**, assinatura, tipo de envio (original, retificação, exclusão, substituição, nova tentativa), **resultado** (aceita, aceita com ocorrência, recusada, falha de comunicação, expirada) e recibo ou protocolo. As **ocorrências** do retorno ficam em `Mov_Transmissao_Ocorrencia`. As entidades de cada módulo (eSocial, Reinf, NF-e…) **continuam**, com o que é próprio do leiaute. |

**Custo se aprovado:** 7 entidades novas, 4 campos novos em 2 existentes, 5 domínios novos, 3 parâmetros novos e **uma convenção na Fase 0**. As quatro colunas de autoria entram **no gerador do DDL, não repetidas nas 1.297 entidades do dicionário** (seção 8).

# 2. O que o dicionário já tem

## 2.1. Autoria

| **Situação hoje** | **Medido nos arquivos de módulo** |
|---|---|
| Campos de autoria avulsos | 74 campos `ID_Usuario…` em 71 entidades, com 22 nomes diferentes (`ID_Usuario` em 23, `ID_Usuario_Confirmacao` em 13, `ID_Usuario_Registro` em 6, e os demais com 1 a 4). Dois deles são só o nome da chave de uma tabela (`ID_Usuario_Perfil`, `ID_Usuario_Escopo`). São **fatos de negócio** («quem decidiu», «quem confirmou») e **ficam**. |
| Autoria sistemática (criou/alterou, quando) | **Não existe** em nenhuma das 1.297 entidades. |
| Quem alterou o quê (valor anterior e novo) | **Só onde há versão com vigência** (281 mestres: cada mudança é uma versão nova, com `Motivo_Vigencia`) e nos movimentos «imutáveis» (corrige-se por estorno, nunca editando). Campo que muda **sem** versão e sem estorno (status, saldo, situação) **não deixa rastro de quem mudou**. |
| Autor automático | `Cad_Usuario` tem `ID_Participante`, `Login` e `Status`: só pessoa. Rotina agendada, importação, retorno bancário e Motor de Regras **não têm onde assinar**. |

## 2.2. Rastreabilidade

Existem **peças soltas**: `Cad_Documento_Vinculo` (documento do GED ligado a um registro, com o par `Entidade_Relacionada_Tipo` e `ID_Entidade_Relacionada`), `Mov_Decisao_Motor` (por que o Motor decidiu o que decidiu, com a regra e o usuário), `Mov_Motor_Regra_Aplicacao_Log`, as quatro tabelas de origem acima e os 63 campos genéricos. **Faltam** (a) um catálogo de quais relações existem entre entidades, para a consulta saber por onde andar, e (b) o registro do que **foi calculado a partir de quê** quando não há um campo que aponte.

## 2.3. Transmissões (leitura dos campos de cada entidade)

| **Transmissão** | **Entidade hoje** | **Origem** | **Hash do envio** | **Retificação** | **Retorno** |
|---|---|---|---|---|---|
| NF-e, NFC-e, CT-e, MDF-e | `Mov_Dfe_Transmissao` e `Mov_Dfe_Transmissao_Documento` | liga ao documento fiscal | **não** (guarda o XML de envio e o de retorno como documentos, sem hash) | `ID_Transmissao_Anterior` (nova tentativa); a nota em si não se retifica (cancelamento e carta de correção são eventos) | `Situacao` com 7 valores, um `Codigo_Retorno` e uma `Descricao_Retorno`, recibo |
| NFS-e | `Mov_Nfse_Rps` | o próprio documento fiscal | **não** | `ID_Nfse_Substituida` e `ID_Nfse_Substituta` | número da NFS-e, código de verificação |
| eSocial | `Mov_Esocial_Evento` | `Origem_Tipo` e `ID_Origem` (**uma** origem) | **não** no evento (`Hash_Xml` só existe no histórico baixado) | `ID_Evento_Retificado` | `Status` (6 valores), recibo, `Mov_Esocial_Evento_Ocorrencia` (várias) e `Mov_Esocial_Retorno` |
| Reinf | `Mov_Reinf_Evento` e `Mov_Reinf_Lote` | `Mov_Reinf_Evento_Origem` (**várias**) | **sim** (`Hash_Evento`) | `Operacao` e `ID_Evento_Relacionado` | `Status` (8 valores), recibo, protocolo e código de resposta do lote |
| DCTFWeb | `Mov_Dctfweb_Declaracao` | `Mov_Dctfweb_Origem` | **sim** (`Hash_Xml`) | `Indicador_Retificacao`, `Numero_Recibo_Anterior`, `ID_Declaracao_Anterior` | `Status` (7 valores), recibo, `Xml_Retorno` |
| Simples e Integra Contador | `Mov_Simples_Transmissao`, `Mov_Integra_Contador_Chamada` | `Origem_Tipo` e `ID_Origem` | **não** | **não** | `Situacao`, `Codigo_Retorno`, `Mensagem_Retorno`, protocolo |
| DES-IF | `Mov_Desif_Declaracao` | `Origem_Dados` | **não** | pelo `Tipo` da declaração | protocolo externo, `Entregue_Fora_Do_Erp` |
| **DeRE** | **nenhuma** (só as linhas: `Mov_Dere_Linha_Mes`, `Mov_Dere_Individualizacao` e outras) | — | — | — | — (o leiaute oficial ainda é fonte secundária, Q198-12) |
| Assinatura (rev. 68) | `Mov_Assinatura` | — | **sim** (`Hash_Conteudo_Assinado`), mas **nenhuma transmissão aponta para ela** | — | — |

**O que isto mostra.** O mesmo assunto («o que mandei, de onde veio, o que a autoridade respondeu, o que retifiquei») está modelado **de sete jeitos**, e as três perguntas que você fez não têm resposta uniforme: *qual o hash do que foi enviado?* (só 2 das 8 transmissões), *de que registros veio?* (cada um do seu jeito) e *a recusa foi tratada?* (só o eSocial guarda a ocorrência com tratamento).

# 3. Parte A: Autoria

## 3.1. Quatro colunas em toda tabela (convenção da Fase 0)

Como a vigência (Fase 0, seção 2), a autoria é **convenção**: **toda tabela física** do ERP carrega

| **Coluna** | **Regra** |
|---|---|
| `Criado_Em` | Data e hora do servidor (UTC) em que a linha nasceu. Nunca vem da tela. |
| `ID_Agente_Criacao` | Quem criou: pessoa **ou agente automático** (seção 3.2). Obrigatório. |
| `Alterado_Em` | Data e hora da última alteração. Vazio se nunca foi alterada. |
| `ID_Agente_Alteracao` | Quem alterou por último. Vazio se nunca foi alterada. |

**O nome `ID_Agente_…` evita o choque com o `ID_Usuario_Alteracao` que já existe em `Mov_Ecf_Apuracao_Linha_Valor` (quem alterou a linha à mão, fato de negócio, que fica).** **Não escrevo as quatro colunas nas 1.297 entidades** (seriam 5.188 linhas repetidas, e qualquer mudança de nome viraria 1.297 edições). A convenção vale por regra e o **gerador do DDL as inclui** em todas as tabelas, inclusive nas de versão: **em tabela de versão elas dizem quem criou aquela versão**, e a tabela do mestre diz quem criou o cadastro.

**Quem preenche é o sistema, nunca o usuário**: a coluna sai do usuário autenticado na sessão (ou do agente que está executando). Linha sem autor é recusada na gravação.

**Movimento imutável** (nota, baixa, lançamento, evento) só tem `Criado_*`; `Alterado_*` fica vazio para sempre, e a correção é um registro novo (estorno), com autor próprio.

## 3.2. Agente automático: o autor quando não é uma pessoa

A regra é simples: **todo `ID_Usuario` do dicionário passa a aceitar um agente**, porque o agente é uma linha de `Cad_Usuario`.

| **Campo em `Cad_Usuario`** | **Regra** |
|---|---|
| `Tipo_Agente` (novo) | `pessoa`, `rotina_interna`, `integracao_externa`, `motor_de_regras`, `importacao` ou `portal_externo`. |
| `Nome_Agente` (novo, opcional) | Nome legível do agente não pessoa (por exemplo «Retorno bancário», «Distribuição de DF-e», «Apuração automática»). |
| `ID_Usuario_Responsavel` (novo, opcional) | A **pessoa responsável** pelo agente automático (quem responde por ele). Obrigatório nos agentes que não são pessoa. |
| `ID_Participante` (já existe) | **Passa a opcional**: só a pessoa e o usuário do portal têm participante. |

**Em nome de.** Quando uma pessoa dispara algo que o sistema executa sozinho (ela clica em «gerar apuração» e a rotina grava mil linhas), o autor das linhas é **o agente**, e o `Mov_Auditoria_Evento` guarda também **`ID_Usuario_Em_Nome_De`**: a pessoa que desencadeou. Quando é agendamento puro, o campo fica vazio e **o responsável do agente é quem responde**. Assim a pergunta «quem lançou?» sempre tem resposta: a pessoa, ou o agente + a pessoa que o disparou + o responsável pelo agente.

## 3.3. Trilha de alteração geral

Duas entidades **imutáveis** (só se grava, nunca se edita nem se apaga antes do prazo de guarda).

Mov_Auditoria_Evento

*Seção 3.3 deste documento. Um evento é **uma ação de um autor num momento**: criar, alterar, estornar, aprovar, importar, transmitir. Uma tela que mexe em 40 linhas gera **um evento** com `ID_Evento_Correlacao` igual para todos os 40; uma ação automática que nasce de outra aponta para ela em `ID_Evento_Causa`. **É daqui que sai a cadeia «este lançamento automático nasceu daquela importação, que o fulano disparou».** Guarda **só quem, quando, o quê e por quê**; os valores ficam em `Mov_Auditoria_Alteracao`.*

*Vigência: não — evento imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Evento** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa), opcional* | A empresa do registro afetado, quando houver. |
| **ID_Filial** | *referência (Cad_Filial), opcional* | A filial do registro afetado, quando houver. Serve ao escopo de quem pode ver o evento. |
| **Data_Hora** | *data/hora* | Quando aconteceu, do servidor (UTC). |
| **ID_Usuario** | *referência (Cad_Usuario)* | **Quem executou**: pessoa ou agente automático (seção 3.2). |
| **ID_Usuario_Em_Nome_De** | *referência (Cad_Usuario), opcional* | A pessoa que desencadeou a ação automática. Vazio quando o autor já é a pessoa ou quando foi agendamento. |
| **ID_Tipo_Acao** | *referência (Cad_Classe_Sistema, domínio = tipo_acao_auditoria)* | O que foi feito (seção 3.4). |
| **ID_Canal** | *referência (Cad_Classe_Sistema, domínio = canal_acao_auditoria)* | Por onde: tela, API, importação, lote agendado, portal, Motor de Regras, integração externa. |
| **Modulo** | *texto* | O módulo, com o mesmo nome de `Cad_Permissao.Modulo`. Serve à permissão da consulta. |
| **Entidade** | *texto* | A entidade do registro afetado. |
| **ID_Registro** | *referência genérica* | O registro afetado (entidade + identificador). |
| **ID_Evento_Correlacao** | *referência (Mov_Auditoria_Evento), opcional* | O primeiro evento da mesma operação do usuário (uma tela, um lote). Vazio no primeiro. |
| **ID_Evento_Causa** | *referência (Mov_Auditoria_Evento), opcional* | O evento que **provocou** este (cadeia automática). |
| **Motivo** | *texto, opcional* | O **porquê**. Obrigatório nas ações que o parâmetro `auditoria_exige_motivo` marcar (seção 3.5). |
| **ID_Aprovacao** | *referência (Mov_Aprovacao_Instancia), opcional* | A aprovação da Régua que autorizou a exceção ou o override, quando houve. |
| **Referencia_Execucao** | *texto, opcional* | A execução que fez a ação (número do lote, do agendamento, **versão do programa**). |
| **Identificador_Sessao** | *texto, opcional* | A sessão do usuário. |
| **Origem_Rede** | *texto, opcional* | O endereço de rede. Dado pessoal: só aparece com a permissão `ver_dado_sensivel`. |
| **Hash_Anterior** | *código (64), opcional* | O `Hash_Evento` do evento anterior da mesma sequência (seção 3.6). Vazio no primeiro. |
| **Hash_Evento** | *código (64)* | O resumo (SHA-256) dos campos deste evento mais o `Hash_Anterior`. |

Mov_Auditoria_Alteracao

*Seção 3.3 deste documento. **Uma linha por campo que mudou** num evento, com o valor anterior e o novo. Vale para a **criação** (valor anterior vazio) e para a alteração. Campo marcado em `Cad_Dado_Sensivel` com `Mascarar_Por_Padrao` é **guardado cifrado** e só aparece a quem tem `ver_dado_sensivel`; o dado sensível já catalogado passa a ser a **lista única** do que é mascarado também na trilha.*

*Vigência: não — imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Alteracao** | *identificador* | --- |
| **ID_Evento** | *referência (Mov_Auditoria_Evento)* | O evento a que a mudança pertence. |
| **Campo** | *texto* | O nome do campo, como no dicionário. |
| **Valor_Anterior** | *texto, opcional* | O valor antes. Vazio na criação. |
| **Valor_Novo** | *texto, opcional* | O valor depois. Vazio quando o campo foi esvaziado. |
| **Valor_Cifrado** | *booleano* | Verdadeiro quando os dois valores estão cifrados por serem dado sensível. |

## 3.4. Ações (domínio `tipo_acao_auditoria`, provisório)

`criou`, `alterou`, `estornou`, `cancelou`, `aprovou`, `reprovou`, `importou`, `gerou_automaticamente`, `transmitiu`, `reabriu`, `excluiu_logicamente`, `substituiu_vigencia`. **Canais** (domínio `canal_acao_auditoria`): `tela`, `api`, `importacao`, `lote_agendado`, `portal_externo`, `motor_de_regras`, `integracao_externa`. Os dois domínios são **abertos** e entram **provisórios**: os nomes são meus.

## 3.5. Nível, motivo e prazo: parâmetros com vigência (D-N752)

Nada disso fica escrito no código. Três parâmetros novos entram no domínio `parametro_vigente` e em `Cad_Parametro_Vigente`:

| **Parâmetro** | **Chave** | **Valor inicial (provisório)** |
|---|---|---|
| `auditoria_nivel_trilha` | a entidade, ou `*` para todas | `*` = `campo` (valor anterior e novo de **todo campo de toda entidade alterável**). Exceção explícita para as tabelas técnicas de volume: `Mov_Auditoria_Evento`, `Mov_Auditoria_Alteracao`, `Mov_Rastreio_Vinculo`, `Mov_Auditoria_Consulta` e `Mov_Motor_Regra_Aplicacao_Log` = `nenhum` (**já são o próprio registro**), com a razão na fonte. Valores possíveis: `campo`, `cabecalho` (só o evento, sem os valores), `nenhum`. |
| `auditoria_exige_motivo` | a ação (domínio `tipo_acao_auditoria`) | `verdadeiro` em `estornou`, `cancelou`, `reabriu`, `substituiu_vigencia` e `excluiu_logicamente`; `falso` nas demais. **Em toda exceção ou override, o motivo vem da Régua** (`ID_Aprovacao`). |
| `auditoria_prazo_guarda_meses` | a entidade, ou `*` | `*` = 60 (cinco anos, **o mesmo que o Motor de Regras já usa para a trilha e os precedentes**). Transmissões e folha podem pedir mais: **a confirmar com o contador**; vira pergunta do documento 188 quando você aprovar o desenho. |

**Regra do valor padrão (`*`)**: é uma **linha carregada e visível**, não um padrão escondido. Se a entidade não tem linha própria, vale a de `*`; se nem `*` existe na data do fato, **ocorrência «parâmetro sem valor na data»**, como em todo parâmetro (D-N752).

## 3.6. Inviolabilidade

O `Hash_Evento` de cada evento inclui o `Hash_Anterior`: **adulterar ou apagar um evento quebra a sequência dali em diante**, e uma rotina de conferência recalcula e acusa. A cadeia é **por empresa**. É barato, e responde «a trilha pode ter sido mexida?». Pergunta Q280-7.

# 4. Parte B: Rastreabilidade

## 4.1. Dois níveis, para não duplicar o que já existe

**Nível 1 — o catálogo de relações.** Cada módulo **declara** as relações de origem e consequência que as suas entidades têm, e **como** estão gravadas. A consulta anda por esse catálogo.

Cad_Rastreio_Relacao

*Seção 4.1 deste documento. **Uma linha por relação entre duas entidades**: «`Mov_Titulo` nasce de `Mov_Nota_Fiscal_Entrada`, pelo campo tal». Carga inicial **gerada do próprio dicionário** (cada campo de referência é uma relação candidata; os 63 genéricos e as tabelas de origem são classificados à mão, módulo a módulo). **Módulo novo só é aceito quando registra as suas relações**: é o critério de aceite da rastreabilidade nativa.*

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Rastreio_Relacao** | *identificador* | --- |
| **ID_Rastreio_Relacao_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Rastreio_Relacao_Versao). ID_Rastreio_Relacao é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **Entidade_Origem** | *texto --- identidade* | A entidade de onde o dado vem (a **precedente**). |
| **Entidade_Derivada** | *texto --- identidade* | A entidade que nasce, é calculada ou muda por causa dela (a **dependente**). |
| **Campo_Ligacao** | *texto, opcional --- identidade* | O campo da derivada que aponta para a origem. Vazio quando a ligação é por tabela de origem ou por vínculo gravado. |
| **Modulo_Origem** | *texto* | O módulo da origem, para a permissão. |
| **Modulo_Derivada** | *texto* | O módulo da derivada, para a permissão. |
| **ID_Tipo_Relacao** | *referência (Cad_Classe_Sistema, domínio = tipo_relacao_rastreio)* | A natureza da relação (seção 4.2). |
| **Forma_Ligacao** | *enumeração {campo_de_referencia, tabela_de_origem, vinculo_gravado}* | **Como a ligação existe**: o campo `Campo_Ligacao`; uma tabela de origem que já existe (por exemplo `Mov_Reinf_Evento_Origem`); ou linha gravada em `Mov_Rastreio_Vinculo`. |
| **Entidade_Ligacao** | *texto, opcional* | A tabela de origem usada, quando `Forma_Ligacao` = `tabela_de_origem`. |
| **Rotulo** | *texto* | Como a relação aparece na tela de rastreio («Título a pagar gerado pela nota de entrada»). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

**Nível 2 — o vínculo gravado.** Só onde **não há campo nem tabela de origem** e para **valor calculado**, em que importa **quanto** de cada origem entrou.

Mov_Rastreio_Vinculo

*Seção 4.1 deste documento. Uma linha diz «este destino veio daquela origem», **com a parte do valor que veio**, quando fizer sentido (um rateio, uma apuração que soma 300 notas, um lançamento contábil gerado de um documento). Quem gera dado derivado (apuração, contabilização, folha, rateio, geração de título) **grava os vínculos na mesma transação**. **Regra: não se grava vínculo onde já existe campo ou tabela de origem**; o catálogo diz qual é o caso, e assim nada é gravado duas vezes.*

*Vigência: não — imutável. Desfazer um vínculo é gravar outro que o estorna (`ID_Vinculo_Estornado`); o vínculo está **vigente** quando nenhum outro o estorna.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Vinculo** | *identificador* | --- |
| **Entidade_Origem** | *texto* | A entidade da origem. |
| **ID_Origem** | *referência genérica* | O registro de origem. |
| **Entidade_Destino** | *texto* | A entidade do destino (o dado derivado). |
| **ID_Destino** | *referência genérica* | O registro derivado. |
| **ID_Tipo_Relacao** | *referência (Cad_Classe_Sistema, domínio = tipo_relacao_rastreio)* | A natureza da relação. |
| **Campo_Destino** | *texto, opcional* | O campo do destino que recebeu o valor, quando a relação é de um valor e não do registro inteiro. |
| **Valor_Contribuido** | *número, opcional* | A parte do valor da origem que entrou no destino. |
| **ID_Vinculo_Estornado** | *referência (Mov_Rastreio_Vinculo), opcional* | O vínculo que esta linha desfaz. |
| **ID_Evento** | *referência (Mov_Auditoria_Evento)* | O evento que criou o vínculo (autor, momento, causa). |

## 4.2. Natureza da relação (domínio `tipo_relacao_rastreio`, provisório)

`origem_do_dado` (veio de), `gera` (deu origem a), `calcula` (calculado a partir de), `estorna`, `substitui`, `retifica`, `agrupa`, `rateia`, `comprova` (documento ou arquivo que sustenta), `transmite` (conteúdo enviado a uma autoridade), `decide` (decisão do Motor de Regras). Os nomes são meus; domínio **aberto**.

## 4.3. A consulta: precedentes e dependentes

A partir de **qualquer registro**, a tela e a API oferecem duas leituras:

- **Precedentes** (para trás): de onde o dado veio, nível a nível, até a origem primária (o XML recebido, o lançamento manual, a importação).
- **Dependentes** (para frente): o que foi gerado, calculado ou transmitido a partir dele, nível a nível, até o último efeito (a guia paga, o evento aceito pela autoridade, o lançamento contábil).

Cada nó mostra **a entidade, o registro, o rótulo da relação, quem criou e quando, quem alterou por último e quando** (as colunas da seção 3.1) e **a ligação para a trilha de alteração** daquele registro. A profundidade tem limite (parâmetro com vigência, `rastreio_profundidade_maxima`, valor inicial 10, provisório) e o cálculo é por **percurso do catálogo**: `campo_de_referencia` e `tabela_de_origem` são lidos onde já estão, `vinculo_gravado` de `Mov_Rastreio_Vinculo`.

## 4.4. Permissão, e o administrador

A permissão usa o que já existe, `Cad_Permissao` (módulo + ação) e `Cad_Usuario_Escopo` (filial e outras restrições), com **três ações novas** no domínio da coluna `Acao`: `rastrear_origem`, `rastrear_consequencia` e `ver_historico_alteracao`.

| **Regra** | **Efeito** |
|---|---|
| **Por nó** | O usuário vê um nó se tem `visualizar` no **módulo daquele nó**, está no escopo (filial, empresa) e tem a ação de rastreio do sentido pedido. |
| **Nó sem permissão** | Aparece como **«registro de outro módulo, sem permissão»**, **sem dado**, e a cadeia **para ali** (com a indicação de que há mais níveis ocultos). Assim ninguém deduz o conteúdo pelo caminho. Pergunta Q280-5. |
| **Histórico de alteração** | Só com `ver_historico_alteracao` no módulo do registro; valor cifrado só com `ver_dado_sensivel`. |
| **Administrador** | `Cad_Perfil` ganha o campo booleano **`Acesso_Total`**. Perfil com `Acesso_Total` vê **todos os nós**, em ambos os sentidos, e todo histórico, sem depender das ações acima. |
| **Quem consulta também é registrado** | Toda consulta de rastreio grava uma linha em `Mov_Auditoria_Consulta`, **inclusive a do administrador**. O dado sensível continua registrado em `Mov_Acesso_Dado_Sensivel`. Acesso Total não é acesso invisível. Pergunta Q280-6. |

Mov_Auditoria_Consulta

*Seção 4.4 deste documento. Quem consultou a rastreabilidade ou o histórico de um registro, quando, e quanto viu. Serve a auditar quem audita.*

*Vigência: não — imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Consulta** | *identificador* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem consultou. |
| **Data_Hora** | *data/hora* | Quando. |
| **Tipo_Consulta** | *enumeração {precedentes, dependentes, historico_alteracao}* | O que foi pedido. |
| **Entidade** | *texto* | A entidade do registro de partida. |
| **ID_Registro** | *referência genérica* | O registro de partida. |
| **Profundidade_Maxima** | *inteiro, opcional* | A profundidade pedida. |
| **Como_Administrador** | *booleano* | Verdadeiro quando o acesso veio do `Acesso_Total` e não das ações comuns. |
| **Quantidade_Nos** | *inteiro* | Quantos nós foram mostrados. |
| **Quantidade_Nos_Ocultos** | *inteiro* | Quantos ficaram ocultos por falta de permissão. |

# 5. Parte C: Transmissões

## 5.1. Um registro de transmissão único

Cada envio a uma autoridade (ou a um órgão, banco ou plataforma) gera **uma linha** em `Mov_Transmissao_Registro`, **além** da linha da entidade do módulo. A entidade do módulo continua com o que é do leiaute (os campos do S-1200, do R-2010, da NF-e); o registro único guarda **o que é comum e que hoje está espalhado**: a origem, o hash do que saiu, a assinatura, o tipo de envio, o retorno.

Mov_Transmissao_Registro

*Seção 5.1 deste documento. **Uma linha por tentativa de envio.** O conteúdo enviado é guardado **byte a byte** como documento imutável do GED (`ID_Documento_Conteudo`), e o `Hash_Conteudo_Enviado` permite **provar depois** que aquilo é exatamente o que saiu: a conferência recalcula o hash do documento e compara. **Uma retificação, uma exclusão ou uma nova tentativa é sempre uma linha nova** que aponta para a anterior; a linha já enviada **nunca é reescrita**, exceto nos campos do **retorno**, que são preenchidos quando a autoridade responde (e cada mudança vai para a trilha geral, `Mov_Auditoria_Alteracao`).*

*Vigência: não — registro de evento.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Transmissao_Registro** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | A empresa que transmite. |
| **ID_Filial** | *referência (Cad_Filial), opcional* | A filial, quando a transmissão é por filial. |
| **ID_Tipo_Transmissao** | *referência (Cad_Classe_Sistema, domínio = tipo_transmissao)* | O que foi transmitido (seção 5.4). |
| **ID_Autoridade** | *referência (Cad_Autoridade_Fiscal), opcional* | A autoridade, órgão ou plataforma de destino. |
| **ID_Ambiente_Envio** | *referência (Cad_Classe_Sistema, domínio = ambiente_envio)* | `producao` ou `producao_restrita` (domínio da revisão 68, D-N759; `homologacao` é sinônimo). |
| **Entidade_Transmissao** | *texto* | A entidade do módulo que tem o conteúdo (por exemplo `Mov_Esocial_Evento`, `Mov_Reinf_Evento`, `Mov_Dfe_Transmissao`). |
| **ID_Registro_Transmissao** | *referência genérica* | O registro daquela entidade. |
| **Tipo_Envio** | *enumeração {original, retificacao, exclusao_cancelamento, substituicao, nova_tentativa}* | **O que este envio é.** `nova_tentativa` reenvia o mesmo conteúdo (falha de comunicação, lote que não chegou); os outros mudam o conteúdo ou o estado do que a autoridade tem. |
| **ID_Transmissao_Anterior** | *referência (Mov_Transmissao_Registro), opcional* | O envio que este retifica, exclui, substitui ou repete. Vazio no original. **A cadeia de retificações se lê andando por este campo.** |
| **Numero_Recibo_Referenciado** | *código (até 60), opcional* | O recibo **do que está sendo retificado ou excluído**, como a autoridade o conhece (o recibo do evento original no eSocial e na Reinf, o recibo anterior na DCTFWeb). |
| **ID_Motivo_Retificacao** | *referência (Cad_Classe_Sistema, domínio = motivo_retificacao_transmissao), opcional* | Obrigatório em `retificacao`, `exclusao_cancelamento` e `substituicao`. |
| **Justificativa** | *texto, opcional* | O porquê em palavras, obrigatório quando o motivo é `outro`. |
| **Numero_Tentativa** | *inteiro* | 1 no original; cresce a cada `nova_tentativa` do mesmo conteúdo. |
| **Versao_Leiaute** | *código (até 20), opcional* | A versão do leiaute em que o conteúdo foi montado. |
| **ID_Documento_Conteudo** | *referência (Cad_Documento)* | O conteúdo **exato** que saiu (XML assinado, ZIP, arquivo de lote), guardado imutável. |
| **Hash_Conteudo_Enviado** | *código (64)* | O resumo do conteúdo exato, **depois da assinatura e do empacotamento**. |
| **ID_Algoritmo_Digest** | *referência (Cad_Classe_Sistema, domínio = algoritmo_digest_assinatura)* | O algoritmo do resumo (o domínio da revisão 68). |
| **Tamanho_Bytes** | *inteiro* | O tamanho do conteúdo enviado. |
| **ID_Assinatura** | *referência (Mov_Assinatura), opcional* | A assinatura do assinador único (certificado, perfil, hash do conteúdo assinado). Vazio no envio que não assina (autenticação só no transporte). |
| **Data_Hora_Envio** | *data/hora* | Quando saiu. |
| **ID_Usuario_Envio** | *referência (Cad_Usuario)* | **Quem enviou**: pessoa ou agente automático (seção 3.2). |
| **ID_Evento_Auditoria** | *referência (Mov_Auditoria_Evento)* | O evento de auditoria do envio (autor, em nome de, causa). |
| **Resultado** | *enumeração {aguardando_retorno, aceita, aceita_com_ocorrencia, recusada, falha_de_comunicacao, expirada}* | **O desfecho, na mesma régua para todas as autoridades** (seção 5.3). Nasce `aguardando_retorno`. |
| **Codigo_Retorno** | *código (até 20), opcional* | O código principal devolvido pela autoridade. |
| **Descricao_Retorno** | *texto, opcional* | O texto principal do retorno. |
| **Numero_Recibo_Protocolo** | *código (até 60), opcional* | O recibo ou protocolo que **a autoridade devolveu** para este envio. |
| **Data_Hora_Retorno** | *data/hora, opcional* | Quando a resposta chegou. |
| **ID_Documento_Retorno** | *referência (Cad_Documento), opcional* | O retorno **exato**, guardado imutável. |
| **Hash_Retorno** | *código (64), opcional* | O resumo do retorno guardado. |
| **Situacao_Tratamento** | *enumeração {nao_se_aplica, pendente, tratada}* | Em `recusada`, `aceita_com_ocorrencia` e `falha_de_comunicacao` nasce `pendente`; vira `tratada` quando alguém decide o que fazer (corrigir e retificar, reenviar, aceitar). Nos demais, `nao_se_aplica`. |
| **ID_Usuario_Tratamento** | *referência (Cad_Usuario), opcional* | Quem tratou. |
| **Data_Hora_Tratamento** | *data/hora, opcional* | Quando tratou. |

Mov_Transmissao_Ocorrencia

*Seção 5.1 deste documento. **Cada ocorrência que a autoridade devolveu** para um envio: uma rejeição, uma advertência, um aviso. Uma transmissão pode trazer várias. O `Mov_Esocial_Evento_Ocorrencia` **continua** para o que é próprio do eSocial (decisão de matrícula, tratamento por ocorrência); esta entidade é a leitura comum a todas as autoridades, e a carga de uma pela outra é regra do módulo.*

*Vigência: não — imutável.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|---|---|---|
| **ID_Transmissao_Ocorrencia** | *identificador* | --- |
| **ID_Transmissao_Registro** | *referência (Mov_Transmissao_Registro)* | O envio a que a ocorrência pertence. |
| **Codigo_Recebido** | *código (até 20)* | O código **como a autoridade devolveu**. |
| **Gravidade** | *enumeração {rejeicao, advertencia, informativo}* | Se a ocorrência **impede** o aceite (`rejeicao`), só alerta, ou só informa. |
| **Texto_Ocorrencia** | *texto* | O texto da autoridade. |
| **Localizacao** | *texto, opcional* | Onde no conteúdo (a tag, o campo, o trecho). |
| **Entidade_Item** | *texto, opcional* | A entidade do item do conteúdo a que a ocorrência se refere (o evento dentro do lote, o documento dentro do lote). |
| **ID_Item** | *referência genérica, opcional* | O item daquela entidade. |
| **Data_Hora_Recebimento** | *data/hora* | Quando a ocorrência chegou. |

## 5.2. A origem do conteúdo

A origem do que foi transmitido **não ganha campo novo**: entra pelo mecanismo da Parte B. Cada registro de origem (a nota, o item da folha, a apuração) é uma relação `transmite` entre a origem e o `Mov_Transmissao_Registro`. Onde o módulo **já** guarda a origem (`Mov_Reinf_Evento_Origem`, `Mov_Dctfweb_Origem`, `Origem_Tipo` e `ID_Origem` do eSocial e do Simples), o catálogo registra a relação como `tabela_de_origem` ou `campo_de_referencia` e **nada é gravado duas vezes**. Onde não há (DES-IF, DeRE, as notas com mais de uma origem), grava-se em `Mov_Rastreio_Vinculo`.

## 5.3. O resultado, na mesma régua

Hoje cada módulo tem a sua lista de situações (7 na NF-e, 6 no eSocial, 8 na Reinf, 7 na DCTFWeb). O `Resultado` do registro único **classifica** o desfecho do **envio** (a situação do módulo continua, com a sua riqueza), e o módulo preenche o `Resultado` pela regra abaixo:

| **Resultado** | **Quando** | **Exemplos nas listas de hoje** |
|---|---|---|
| `aguardando_retorno` | Saiu, a autoridade ainda não respondeu (envio assíncrono). | NF-e `enviada` e `em_processamento`; eSocial `enviado` e `processando`; Reinf `enviado` e `processando`. |
| `aceita` | A autoridade recebeu e aceitou, sem ocorrência. | NF-e `processada`; eSocial e Reinf `aceito`; DCTFWeb `transmitida_pelo_erp` com recibo. |
| `aceita_com_ocorrencia` | Aceitou **com advertência ou alerta**. | NF-e autorizada com alerta (`Autorizado_Com_Alerta`). |
| `recusada` | A autoridade **recusou** o conteúdo. | NF-e `rejeitada`; eSocial e Reinf `rejeitado`. |
| `falha_de_comunicacao` | **Não houve resposta** utilizável (rede, indisponibilidade, certificado). | NF-e `erro_comunicacao`. |
| `expirada` | Passou o prazo sem retorno que se possa esperar. | NF-e `expirada`. |

**Retorno recusado nunca se perde nem se «conserta» no lugar**: o envio recusado fica como está, com as ocorrências, com `Situacao_Tratamento` = `pendente`; a correção é **um novo envio** (`retificacao` ou `nova_tentativa`) apontando para ele, e só então o recusado passa a `tratada`. **A fila de tratamento da recusa** é, portanto, uma consulta: `Resultado` em (`recusada`, `aceita_com_ocorrencia`, `falha_de_comunicacao`) e `Situacao_Tratamento` = `pendente`.

**Mapeamento das situações dos módulos para o `Resultado`**: provisório, fechado módulo a módulo na onda de cada um; **nenhuma situação do módulo é apagada**.

## 5.4. Tipos de transmissão (domínio `tipo_transmissao`, provisório)

`nfe`, `nfce`, `cte`, `mdfe`, `nfse_nacional`, `nfse_municipal`, `nfcom`, `evento_dfe`, `esocial`, `reinf`, `dctfweb`, `desif`, `dere`, `efd_contribuicoes`, `efd_icms_ipi`, `ecd`, `ecf`, `simples_nacional`, `integra_contador`, `plataforma_cbs_ibs` e `remessa_bancaria`. **Aberto**: transmissão nova é valor novo. Os nomes são meus. **Motivos de retificação** (domínio `motivo_retificacao_transmissao`, provisório): `erro_de_dado`, `mudanca_de_calculo`, `mudanca_de_base_legal`, `solicitacao_da_autoridade`, `decisao_administrativa_ou_judicial`, `outro`.

## 5.5. Regras que ligam o registro único aos módulos

1. **Toda transmissão tem exatamente uma linha de registro por tentativa**, criada **antes** do envio (com o conteúdo e o hash) e completada quando o retorno chega. Envio sem registro é recusado pelo sistema.
2. **O hash é do que saiu**, depois da assinatura e do empacotamento. O `Hash_Evento` da Reinf, o `Hash_Xml` da DCTFWeb e o `Hash_Zip` do histórico do eSocial **ficam** como estão; o do registro único é o **oficial** da evidência.
3. **Retificação coerente**: onde a entidade do módulo já tem o seu campo (`ID_Evento_Retificado`, `ID_Evento_Relacionado`, `ID_Declaracao_Anterior`, `ID_Nfse_Substituida`), **ele e o registro único dizem a mesma coisa**; divergência é ocorrência do módulo.
4. **Conferência de integridade**: uma rotina recalcula o hash dos documentos guardados e compara. Diferença é ocorrência grave e vira evento de auditoria.
5. **Reenvio em lote** (por exemplo, o lote da Reinf com vários eventos): uma linha **do lote** (`Mov_Reinf_Lote` é a entidade do módulo) e uma linha **de cada evento** quando o evento tem retorno próprio; as ocorrências apontam o item pelo `Entidade_Item` e `ID_Item`.
6. **DeRE**: o registro único já cobre o **arquivo gerado**; **a entidade da declaração fica para depois do manual oficial** (Q198-12). Até lá, a DeRE tem origem, hash, retorno e retificação como as outras.

# 6. Três exemplos

**1. Uma nota de entrada cai no estoque, no contas a pagar e na apuração; quem lançou?** O XML chega pela distribuição de DF-e (`Mov_Dfe_Distribuicao`), o agente «Distribuição de DF-e» cria `Mov_Nota_Fiscal_Entrada` (autor: o agente; `ID_Evento_Causa`: o evento da importação; `ID_Usuario_Em_Nome_De`: vazio, foi agendamento; responsável: o usuário indicado no cadastro do agente). A conferência é feita por uma pessoa: segundo evento, com o autor dela. O **precedente** da nota é o XML e a distribuição; os **dependentes** são o movimento de estoque (`Mov_Estoque_Movimento`), o título a pagar (`Mov_Titulo`), os itens da apuração (`Mov_Apuracao_Tributo_Item`) e a escrituração. O comprador, sem permissão da contabilidade, vê o estoque e o título e vê a apuração como «registro de outro módulo, sem permissão». **Essa cadeia é um exemplo ilustrativo:** a real é a que o catálogo registrar módulo a módulo.

**2. Um evento do eSocial é recusado e retificado.** O `Mov_Esocial_Evento` S-1200 nasce de um item da folha (relação `transmite`, origem = item da folha). O envio 1 grava `Mov_Transmissao_Registro` (`original`, conteúdo e hash guardados, `ID_Assinatura` do assinador). A autoridade devolve a rejeição: `Resultado` = `recusada`, duas linhas em `Mov_Transmissao_Ocorrencia` (`Gravidade` = `rejeicao`), `Situacao_Tratamento` = `pendente`, e o evento cai na fila. O RH corrige o dado (a trilha de alteração guarda quem corrigiu, o valor anterior e o novo) e reenvia: o envio 2 é `retificacao` (se o 1 tinha sido aceito) ou `nova_tentativa` (se foi recusado), com `ID_Transmissao_Anterior` = 1 e novo hash. O envio 1 passa a `tratada`. **Qualquer pessoa consegue ler a história inteira andando pelo `ID_Transmissao_Anterior`.**

**3. Alguém altera um salário e a folha muda.** O campo de salário do vínculo é dado sensível: o evento de alteração guarda quem, quando e por quê (a Régua, se foi exceção), e os valores anterior e novo **cifrados**. Quem tem `ver_historico_alteracao` no módulo de Folha e RH vê que houve alteração e por quem, e só quem tem também `ver_dado_sensivel` vê os valores. O **dependente** do salário alterado é o cálculo da folha (`calcula`, com `Valor_Contribuido`), e dali o S-1200, a guia e o título. O administrador percorre tudo, e a consulta dele fica em `Mov_Auditoria_Consulta`.

# 7. O que já existe e **não** muda

Os campos de autoria de negócio (`ID_Usuario_Confirmacao`, `ID_Usuario_Decisao`, `ID_Gestor_Registro`…) **ficam**: dizem quem **decidiu** ou **confirmou** e não são o autor técnico. `Mov_Decisao_Motor` e `Mov_Motor_Regra_Aplicacao_Log` ficam (são a decisão do Motor). `Mov_Acesso_Dado_Sensivel` fica (acesso a dado sensível). As tabelas de origem e as de histórico (`Mov_Esocial_Historico_*`, `Cad_Participante_Historico_*`) ficam. A versão com vigência continua sendo o histórico dos 281 mestres; a trilha geral **complementa** o que muda **sem** versão.

# 8. Impacto no dicionário, se aprovado (nada aplicado)

| **Item** | **Efeito** |
|---|---|
| Entidades novas | **7**: `Mov_Auditoria_Evento`, `Mov_Auditoria_Alteracao`, `Cad_Rastreio_Relacao`, `Mov_Rastreio_Vinculo`, `Mov_Auditoria_Consulta`, `Mov_Transmissao_Registro` e `Mov_Transmissao_Ocorrencia`. **1 mestre** novo (`Cad_Rastreio_Relacao`). |
| Entidades existentes | `Cad_Usuario` (+3 campos, `ID_Participante` opcional) e `Cad_Perfil` (+1 campo, `Acesso_Total`); `Cad_Permissao.Acao` ganha 3 valores. |
| Domínios novos em `Cad_Classe_Sistema` | **5**: `tipo_acao_auditoria`, `canal_acao_auditoria`, `tipo_relacao_rastreio`, `tipo_transmissao` e `motivo_retificacao_transmissao`. |
| Parâmetros novos | **4** valores no domínio `parametro_vigente`: `auditoria_nivel_trilha`, `auditoria_exige_motivo`, `auditoria_prazo_guarda_meses` e `rastreio_profundidade_maxima`, com a carga inicial da seção 3.5. |
| Convenção | Nova seção na Fase 0 (**padrão de autoria**): as quatro colunas em toda tabela, geradas pelo DDL. |
| Onde entra | Fase 0 (documento 01): autoria, trilha, rastreabilidade, usuário e perfil; transmissão e ocorrência em **Contabilidade e Fiscal** (documento 10), onde ficam as transmissões fiscais, com o eSocial lendo o mesmo registro. |
| Ordem de construção | **Antes dos módulos de negócio**: a convenção de autoria, o agente automático e a trilha são **base**; cada módulo novo já nasce com o catálogo de relações. Para os módulos **já desenhados**, o catálogo inicial sai do dicionário (os campos de referência) por script, sem desenho módulo a módulo. |

**Contagens se aprovado** (medidas no texto deste documento): quadro abaixo, com o mesmo programa do documento 279.

| **Medida** | **Revisão 68** | **Se aprovado** | **Diferença** |
|---|---|---|---|
| Entidades | 1.297 | **1.304** | **+7** |
| Campos | 15.277 | **15.383** | **+106** (102 nas entidades novas, 4 nas existentes) |
| Chaves estrangeiras (FK) | 3.876 | **3.907** | **+31** (30 nas novas, 1 em `Cad_Usuario.ID_Usuario_Responsavel`) |
| Cadastros mestres | 281 | **282** | **+1** (`Cad_Rastreio_Relacao`) |
| Domínios de `Cad_Classe_Sistema` | 392 | **397** | **+5** |
| Tabelas físicas previstas | 1.578 | **1.586** | **+8** (7 entidades e 1 tabela de versão) |
| Colunas físicas de autoria (geradas, fora da contagem de campos) | 0 | **6.344** | 4 em cada uma das 1.586 tabelas |

As entidades novas, medidas pelo programa: `Mov_Auditoria_Evento` 20 campos e 9 FK; `Mov_Auditoria_Alteracao` 6 e 1; `Cad_Rastreio_Relacao` 14 e 1; `Mov_Rastreio_Vinculo` 10 e 3; `Mov_Auditoria_Consulta` 10 e 1; `Mov_Transmissao_Registro` 33 e 14; `Mov_Transmissao_Ocorrencia` 9 e 1. **Nenhuma FK aponta para entidade inexistente e nenhum nome colide com o dicionário.** Os totais da coluna «Se aprovado» são a soma da revisão 68 medida (documento 279) com estas medições; o DDL (FK físicas, índices, comentários) **não foi recalculado**.

# 9. Limites e riscos que você deve saber

- **Volume.** Trilha por campo em toda entidade alterável é a maior fonte de linhas do sistema. O desenho **permite** reduzir por parâmetro (`cabecalho` ou `nenhum` por entidade) e particionar por mês e arquivar depois do prazo, mas isso é decisão de **infraestrutura** (framework, D-12), não do dicionário.
- **LGPD.** A trilha guarda dado pessoal (valor anterior de salário, endereço de rede). Por isso o valor cifrado e o `Origem_Rede` ficam atrás de `ver_dado_sensivel`, e **a trilha tem o prazo de guarda como parâmetro**: guardar para sempre também é risco.
- **Transmissão antiga.** O registro único vale **daqui para frente**. O que já foi transmitido pelo sistema anterior não tem conteúdo guardado: a carga inicial não inventa hash; entra `Situacao_Dado` provisória na migração, se houver.
- **O resultado é leitura comum.** O mapeamento das situações de cada módulo para `Resultado` é o ponto mais sujeito a ajuste; por isso é provisório.
- **Não verifiquei normas.** Os prazos de guarda por tipo (folha, eSocial, Reinf, nota) dependem do contador. Os 5 anos são os do Motor de Regras, não um prazo legal verificado por mim.
- **Não li os módulos fora do dicionário** (documentos 14 a 20, 22 e 33 em diante, e os de desenho 250, 252 e 259) em busca de outro campo de autoria ou de hash; a tabela da seção 2.3 é **dos campos das entidades**.

# 10. Perguntas para você

**Recomendação marcada em todas; se «seguir com as recomendações», aplico todas.**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q280-1 | **Autoria por convenção.** Quatro colunas (`Criado_Em`, `ID_Agente_Criacao`, `Alterado_Em`, `ID_Agente_Alteracao`) em toda tabela, geradas pelo DDL e descritas uma vez na Fase 0, sem repetir nas 1.297 entidades? | **Sim.** |
| Q280-2 | **Trilha de alteração.** Valor anterior e novo de **todo campo de toda entidade alterável**, com exceções por parâmetro (e não só dos campos sensíveis, como eu recomendava na Q246-3)? | **Sim, todos**, com `nenhum` só nas tabelas técnicas da seção 3.5. Responde a Q246-3. |
| Q280-3 | **Agente automático.** O `Cad_Usuario` passa a ter tipo (pessoa, rotina, integração, Motor, importação, portal), um **responsável** para o agente que não é pessoa, e o evento guarda **em nome de** quem disparou? | **Sim.** |
| Q280-4 | **Rastreabilidade em dois níveis.** Catálogo de relações (gerado do dicionário) e vínculo gravado **só onde falta campo ou tabela de origem**, com a regra «módulo novo só é aceito com as relações registradas»? | **Sim.** |
| Q280-5 | **Nó sem permissão.** Aparece como «registro de outro módulo, sem permissão» e a cadeia **para ali**, em vez de sumir ou de continuar? | **Aparecer oculto e parar.** |
| Q280-6 | **Administrador.** `Acesso_Total` vê todos os nós, todo histórico e o dado sensível, **mas toda consulta fica registrada** em `Mov_Auditoria_Consulta`? | **Sim.** |
| Q280-7 | **Inviolabilidade.** Cada evento de auditoria leva o hash do anterior (cadeia por empresa), com conferência periódica? | **Sim.** |
| Q280-8 | **Transmissões.** Um **registro único** de envio para todas as autoridades, **mantendo** as entidades de cada módulo, em vez de completar cada uma com hash, origem e retificação? | **Sim, o registro único.** |
| Q280-9 | **Retorno e recusa.** Recusa fica `pendente` até alguém tratar; a correção é **sempre um envio novo** que aponta para o anterior, e o envio já feito só muda nos campos de retorno? | **Sim.** |
| Q280-10 | **Prazo de guarda.** Começar com 60 meses para tudo, provisório, e levar ao contador a pergunta do prazo por tipo (nota, folha, eSocial, Reinf)? | **Sim.** |
| Q280-11 | **DeRE.** Cobrir o arquivo gerado com o registro único agora e deixar a entidade da declaração para depois do manual oficial (Q198-12)? | **Sim.** |

**Próximos números: D-N764, documento 281.**
