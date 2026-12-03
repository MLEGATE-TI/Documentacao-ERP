# Consolidação da Revisão 64 — Documento 264

*Você escreveu **«consolidar»**. Apliquei ao dicionário o **desenho do documento 263, versão 4** (D-N720 a D-N723), com as suas respostas **«Q263-1 a Q263-10, seguir com as orientações»**: o **XML do S-1010** (tabela de rubricas do eSocial) entra **pelo lote da folha externa** e **cadastra as verbas** (`Cad_Rh_Verba`) com os campos do eSocial prontos. **Inclusão cria, alteração cria nova versão (nunca sobrescreve) e exclusão só avisa.** **O dicionário não mudou de tamanho: continua com 1.289 entidades, 15.168 campos e 3.846 referências**; entraram **8 valores de enumeração** e descrições. **Não houve Carga.** O DDL foi executado em PostgreSQL 16 sem erro.*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

| **Medida** | **Revisão 63** | **Revisão 64** | **Diferença** |
|---|---|---|---|
| Entidades | 1.289 | **1.289** | 0 |
| Campos | 15.168 | **15.168** | 0 |
| Campos de referência (FK) | 3.846 | **3.846** | 0 |
| Entidades mestres (com vigência) | 277 | 277 | 0 |
| Domínios de `Cad_Classe_Sistema` | 376 | 376 | 0 (sem Carga) |
| Valores de enumeração | | | **+8** (3 no lote, 5 nas ocorrências) |
| Tabelas físicas (DDL) | 1.566 | **1.566** | 0 |
| Chaves estrangeiras (DDL) | 4.123 | **4.123** | 0 |
| Índices (DDL) | 4.211 | **4.211** | 0 |
| Comentários (DDL) | 12.851 | **12.851** | 0 (o texto de alguns mudou) |
| Comandos do T-SQL | 22.752 | **22.752** | 0 |
| Revisão dos módulos | Fase 0 104, Folha & RH 35 | Fase 0 **104** (não foi tocada), Folha & RH **36** | |

O DDL foi executado em ordem, em PostgreSQL 16, sem erro (1.566 tabelas, 4.123 chaves estrangeiras, 12.851 comentários). O T-SQL não mudou de tamanho e continua **só lido**, não executado num SQL Server. A auditoria fechou com **0 achados em aberto**.

# 2. O que entrou

| **Onde** | **O que entrou** | **Decisões** |
|---|---|---|
| **`Mov_Rh_Folha_Externa_Lote.Formato_Arquivo`** | Valor **`xml_s1010`**: o evento `evtTabRubrica` (um por rubrica), o **envio de lote** (`envioLoteEventos`, vários eventos) ou uma pasta compactada com os dois. Valida-se **só o conteúdo do evento** (sem exigir assinatura nem o espaço de nomes oficial); leiaute 2.x (2017) é barrado | D-N723; Q263-1, Q263-7 a Q263-9 |
| **`Mov_Rh_Folha_Externa_Lote.Indicador_Apuracao`** | Valor **`sem_apuracao`**: o lote de cadastro não tem competência nem ano (os dois campos ficam **vazios**) | D-N723; Q263-1 |
| **`Mov_Rh_Folha_Externa_Lote.Situacao`** | Valor **`cadastro_aplicado`**: lote do S-1010 confirmado (verbas criadas ou com nova versão, numa transação); **não se cancela** depois | D-N723; Q263-1 |
| **`Mov_Rh_Folha_Externa_Lote_Ocorrencia.Codigo_Ocorrencia`** | **5 valores:** `rubrica_divergente`, `rubrica_nao_cadastrada`, `versao_mesmo_inicio`, `natureza_rubrica_desconhecida` e `codigo_incidencia_invalido` | D-N723; Q263-2 a Q263-4 |
| **`Cad_Rh_Verba`** | Descrições de `Motivo_Vigencia`, `Origem`, `Formula` e `Contabilizavel`: a verba criada pelo S-1010 (ou pela pendência de classificação) nasce **`interna`**, com fórmula **«folha externa»** e **`Contabilizavel` vazio** (o contador classifica; C376). **Nenhum campo novo** | D-N723; Q263-3 |
| **Descrições do lote** | `Competencia`, `Ano_Referencia` e `Quantidade_Registros` dizem como se comportam no lote do S-1010 | D-N723 |

# 3. O que não entrou

- **Nenhuma entidade, nenhum campo e nenhuma Carga.**
- **As outras tabelas do eSocial** (S-1000, S-1005, S-1020 e S-1070; o S-1030 **não existe** no S-1.3, documento 265): propostas minhas, **uma por vez**, depois; os eventos S-2xxx e o S-3000 pedem desenho próprio (Q263-10).
- **As regras de validação não são restrição de tabela:** a ordem pelo `Id`, a dobra de eventos do mesmo início, a exclusão que só avisa e a recusa do leiaute antigo são **regras do ERP** (documento 263, RS1 a RS8); o banco de dados não as impõe.
- **A parte contábil continua do contador:** a verba criada pelo S-1010 nasce com `Contabilizavel` vazio; a **C376** não mudou.

# 4. Leituras minhas e limites

- **Códigos de incidência:** não conferi os valores de `Incide` dos códigos 31 e 41 na Carga; o ERP só confere o que `Cad_Rh_Codigo_Incidencia` guarda (vigência e `Restrito_Ao_Tipo_Rubrica`).
- **O envio de lote** foi lido pelos **exemplos** que você mandou (o esquema do envio não estava nos pacotes); a ordenação pelo `Id` é leitura minha e **confirmo no primeiro pacote real**.
- **T-SQL:** só lido, não executado.

# 5. O que fica aberto

- **Você:** uma **amostra de S-1010 de alteração, exclusão ou com `fimValid`** em S-1.x de uma folha real (não bloqueia), a **amostra do arquivo da folha** (Q259-8 b), as 37 perguntas do envio bancário, por banco, no documento 254 (inclusive a Q250-76 a, c, d, a Q250-56 b e c, a Q250-75 e a Q250-77 e Q250-78) e os demais itens do documento 38. **O documento 263 não tem pergunta aberta.**
- **Contador:** a **C374** (FGTS Digital) e a **C376** (folha externa), no documento 188; a **C375** (FGTS) é só proposta.
- **Meu lado, se você pedir:** a proposta de importação das outras tabelas do eSocial (**S-1020 lotação, já proposta no documento 265**, depois S-1005, S-1070 e S-1000; o S-1030 não existe no S-1.3), uma por vez.

*Atualização (02/12/2026): a **revisão 65** (documento 266, D-N730) aplicou a proposta do S-1020 (documento 265): 7 valores de enumeração, sem mudança nos números (1.289 / 15.168 / 3.846). Esta revisão 64 segue como foi entregue.*

Próximos números: D-N731, contador C375 (proposta no documento 252) e C377, documento 263 (RS9 e Q263-11), documento 259 (R28 e Q259-17), R159 (do documento 250), Q250-79, Q252-12, Q251-9, Q246-9, Q248-7, Q232-12, Q234-4, Q228-3, Q229-3, Q235-8, Q236-5, Q237-2, Q239-5; seções do doc 38 a partir de 1.57.
