# Consolidação da Revisão 65 — Documento 266

*Você escreveu **«consolidar»**. Apliquei ao dicionário o **desenho do documento 265, versão 2** (D-N728 e D-N729), com as suas respostas **«Q265-1 a Q265-6, seguir recomendações»**: o **XML do S-1020** (tabela de lotações tributárias do eSocial) entra **pelo lote da folha externa**, com as mesmas regras do S-1010 (revisão 64), e **cadastra as lotações** (`Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`). **Inclusão cria, alteração cria nova versão (nunca sobrescreve) e exclusão só avisa.** **O dicionário não mudou de tamanho: continua com 1.289 entidades, 15.168 campos e 3.846 referências**; entraram **7 valores de enumeração** e descrições. **Não houve Carga.** O DDL foi executado em PostgreSQL 16 sem erro.*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

| **Medida** | **Revisão 64** | **Revisão 65** | **Diferença** |
|---|---|---|---|
| Entidades | 1.289 | **1.289** | 0 |
| Campos | 15.168 | **15.168** | 0 |
| Campos de referência (FK) | 3.846 | **3.846** | 0 |
| Entidades mestres (com vigência) | 277 | 277 | 0 |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 (sem Carga) |
| Valores de enumeração | | | **+7** (1 no lote, 6 nas ocorrências) |
| Tabelas físicas (DDL) | 1.566 | **1.566** | 0 |
| Chaves estrangeiras (DDL) | 4.123 | **4.123** | 0 |
| Índices (DDL) | 4.211 | **4.211** | 0 |
| Comentários (DDL) | 12.851 | **12.851** | 0 (o texto de alguns mudou) |
| Comandos do T-SQL | 22.752 | **22.752** | 0 |
| Revisão dos módulos | Fase 0 104, Folha & RH 36 | Fase 0 **104** (não foi tocada), Folha & RH **37** | |

O DDL foi executado em ordem, em PostgreSQL 16, sem erro (1.566 tabelas, 4.123 chaves estrangeiras, 12.851 comentários). O T-SQL não mudou de tamanho e continua **só lido**, não executado num SQL Server. A auditoria fechou com **0 achados em aberto**.

# 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote.Formato_Arquivo`** | Valor **`xml_s1020`**: o evento `evtTabLotacao` (um por lotação), o **envio de lote** ou uma pasta compactada com os dois; mesmas regras do `xml_s1010`; **um tipo de evento por lote** (evento de outro tipo, inclusive S-1010, é `xml_fora_do_esquema`); leiaute 2.x é barrado | D-N729; Q265-2, Q265-5 |
| **`Mov_Rh_Folha_Externa_Lote`** (descrições) | `Indicador_Apuracao` (`sem_apuracao`), `Situacao` (`cadastro_aplicado`) e `Quantidade_Registros` valem também para o lote do S-1020 | D-N729 |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia.Codigo_Ocorrencia`** | **6 valores:** `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino` (**operador portuário**); `versao_mesmo_inicio` (revisão 64) vale também para a lotação | D-N729; Q265-2 a Q265-4 |
| **`Cad_Rh_Lotacao_Tributaria`** | Descrições de `Motivo_Vigencia`, `ID_Filial` (nasce **vazio**; a alteração **copia**) e `ID_Processo_Suspensao` (o S-1020 **não cria** processo nem suspensão). **Nenhum campo novo** | D-N729; Q265-2, Q265-3 |
| **`Cad_Rh_Lotacao_Terceiros`** | Descrição de `Suspenso`: a importação cria **só a linha normal** (`codTercs`); a linha suspensa (`codTercsSusp`) **não é criada** por importação, porque exige o processo; o ERP **avisa** | D-N729; Q265-3 |

# 3. O que não entrou

- **Nenhuma entidade, nenhum campo e nenhuma Carga.**
- **O S-1030 (cargos):** **não existe no S-1.3**; o cargo e o CBO vêm do evento do contrato (S-2200), desenho próprio (Q265-1).
- **As outras tabelas do eSocial** (S-1005, S-1070 e S-1000, nessa ordem): propostas minhas, **uma por vez**, quando você pedir (Q265-6).
- **Operador portuário e proprietário da obra:** sem campo no dicionário; o operador **barra** o lote e o proprietário **só avisa** (Q265-4); se a Mlegate tiver o caso, peço os campos depois.
- **As regras de validação não são restrição de tabela:** a recusa do lote misto, a recusa do leiaute antigo, a exclusão que só avisa e o aviso da suspensão de terceiros são **regras do ERP** (documento 265, RL1 a RL6); o banco de dados não as impõe.

# 4. Leituras minhas e limites

- **Domínios:** não conferi os valores da Carga de `tipo_lotacao_esocial`, `fpas_esocial` e `codigo_terceiros_esocial` contra a Tabela 10 e a Tabela 04 do eSocial; código que o domínio não tem barra o lote.
- **Não li** o manual de orientação do eSocial para o S-1020, e **não testei** a importação: **não há S-1020 do S-1.x para teste** (os seus exemplos são do leiaute 2.2.2, que o ERP barra).
- **A suspensão de terceiros sem a linha** é leitura minha da regra do dicionário («`ID_Processo_Suspensao` obrigatório quando `Suspenso`»).
- **T-SQL:** só lido, não executado.

# 5. O que fica aberto

- **Você:** um **S-1020 do S-1.x** (de preferência com alteração, com terceiros suspenso ou com `fimValid`; não bloqueia), uma amostra de **S-1010** de alteração, exclusão ou com `fimValid` (não bloqueia), a **Q252-12** (só avisar ou bloquear a rescisão com FGTS não recolhido), os três detalhes da **Q250-47 (b)** (qual sistema da Caixa, amostra, guardar ou importar), a **amostra da folha** (Q259-8 b), as 37 perguntas do envio bancário, por banco, no documento 254 e os demais itens do documento 38. **O documento 265 não tem pergunta aberta.**
- **Contador:** a **C374** (FGTS Digital: o dia 20; o item b foi respondido por você) e a **C376** (folha externa), no documento 188; a **C375** (FGTS) é só proposta.
- **Meu lado, se você pedir:** a proposta de importação do **S-1005** (estabelecimento), depois S-1070 (processo) e S-1000 (empregador), uma por vez.

Próximos números: D-N731, contador C375 (proposta no documento 252) e C377, documento 265 (RL7 e Q265-7), documento 263 (RS9 e Q263-11), documento 259 (R28 e Q259-17), documento 252 (R22 e Q252-13), R159 (do documento 250), Q250-79, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.58.
