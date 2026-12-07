# Proposta: importar o S-1020 (tabela de lotações tributárias) para cadastrar as lotações — Documento 265 (versão 3)

*Versão 4 (07/12/2026): você escreveu **«consolidar»** e a **revisão 72** aplicou a **RL7** (Q274-1: as Tabelas 12 e 22 do eSocial em duas entidades com vigência) e a **RM10** do documento 270 (`tpAmb`). Documento 290.*

*Versão 3 (02/12/2026): você escreveu **«consolidar»** e a **revisão 65** aplicou ao dicionário o desenho da versão 2: **7 valores de enumeração** (`xml_s1020` e seis ocorrências) e as descrições do lote, da ocorrência e das duas entidades de lotação; **nenhuma entidade, campo ou Carga** (**1.289 entidades, 15.168 campos e 3.846 referências**, sem mudança; documento 266, D-N730). Sem pergunta nova e sem mudança de desenho.*

*Versão 2 (02/12/2026): você respondeu **«Q265-1 a Q265-6, seguir recomendações»**. **Decidido (D-N729): as seis recomendações estão aprovadas**, **para o próximo «consolidar»**: o **S-1030 fica fora** (Q265-1); **S-1020 pelo lote da folha externa**, com as regras do documento 263 (Q265-2); **terceiros suspensos sem a linha e com aviso** (Q265-3); **operador portuário barra e proprietário da obra avisa** (Q265-4); **lote misto recusado** (Q265-5); **ordem S-1005, S-1070 e S-1000** (Q265-6). **Efeito:** **7 valores de enumeração**, nenhuma entidade, campo ou Carga (1.289 / 15.168 / 3.846); **nenhuma pergunta aberta**. **Nada aplicado.***

*No «próximo passo» fui ao que era meu na fila: a proposta das **outras tabelas do eSocial**, uma por vez (documento 263, Q263-10). **Isto foi aplicado ao dicionário na revisão 65** (02/12/2026, depois do seu «consolidar»; documento 266). **Achado que muda a lista:** o **S-1030 (tabela de cargos) não existe no esquema S-1.3**; os seus XML de cargo são do leiaute 2.2.2 (2017). Por isso comecei pelo **S-1020 (lotação tributária)**, que existe e já tem entidade no dicionário. **Resumo:** o S-1020 entra pelo **mesmo lote da folha externa** do S-1010, com **as mesmas regras** (documento 263, RS1 a RS8), **sem entidade nova e sem campo novo** (só **7 valores de enumeração**); ele **cadastra e atualiza** `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`. **Dois grupos do evento não têm lugar no dicionário** (operador portuário e proprietário da obra): decido com você nas perguntas abaixo.*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

1. **O S-1030 saiu do eSocial.** Os três pacotes de esquemas S-1.3 (vigências de 01/12/2026, 14/12/2026 e 18/01/2027) trazem só **cinco eventos de tabela**: **S-1000** (`evtInfoEmpregador`), **S-1005** (`evtTabEstab`), **S-1010** (`evtTabRubrica`), **S-1020** (`evtTabLotacao`) e **S-1070** (`evtTabProcesso`). **Não há `evtTabCargo`.** O cargo e o CBO hoje viajam **dentro do evento do contrato** (S-2200 e afins), que pede **desenho próprio** (documento 263, Q263-10). Os seus XML de cargo são de 2017 e **ficam barrados** pela regra do leiaute antigo (Q263-9).
2. **O S-1020 entra pelo lote da folha externa**, com `Formato_Arquivo` = **`xml_s1020`** (valor novo), `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado` (os dois **já existem** desde a revisão 64).
3. **As regras são as do S-1010** (documento 263): **inclusão cria, alteração cria nova versão (nunca sobrescreve), exclusão só avisa**; lote **tudo ou nada**; lê **evento solto, envio de lote e pasta compactada**; valida **só o conteúdo do evento** (sem exigir assinatura nem o espaço de nomes); **leiaute 2.x é barrado**; **o RH importa e o contador não participa** (a lotação não tem contabilização).
4. **O mapeamento fecha em quase tudo** (seção 3.2): `codLotacao`, `tpLotacao`, `fpas`, `codTercs`, `codTercsSusp`, a inscrição da lotação e a do contratante da empreitada têm campo. **Faltam dois grupos:** o **operador portuário** (`dadosOpPort`: alíquota RAT e FAP) e a **inscrição do proprietário da obra** (`tpInscProp` e `nrInscProp`).
5. **A suspensão de terceiros** (`codTercsSusp` com `infoProcJudTerceiros`) esbarra numa regra do dicionário: a linha de terceiros suspensa **exige o processo**, e o processo **fica no arquivo** (como no S-1010). **Proposta:** a linha suspensa **não é criada**, e a ocorrência diz para o RH cadastrar a suspensão (seção 3.4).
6. **Efeito no dicionário, se aprovado:** **7 valores de enumeração** (1 em `Formato_Arquivo` e 6 em `Codigo_Ocorrencia`) e descrições; **nenhuma entidade, nenhum campo, nenhuma Carga** (1.289 / 15.168 / 3.846).
7. **Perguntas novas: Q265-1 a Q265-6**, todas com recomendação. **Nenhuma pergunta nova ao contador.**

# 2. O que li

- **Esquema XSD do S-1020** (`evtTabLotacao`, S-1.3), **nos três pacotes**: o arquivo é **idêntico nos três**. Estrutura: `ideEvento`, `ideEmpregador`, `infoLotacao` com **uma** operação (`inclusao`, `alteracao` ou `exclusao`); `ideLotacao` (`codLotacao`, `iniValid`, `fimValid` opcional); `dadosLotacao` (`tpLotacao`, `tpInsc` e `nrInsc` opcionais, `fpasLotacao` com `fpas`, `codTercs`, `codTercsSusp` opcional e `infoProcJudTerceiros` opcional, `infoEmprParcial` opcional, `dadosOpPort` opcional); `novaValidade` na alteração.
- **Os seus dois exemplos de S-1020** (`S1020.xml` e `S1020_EnvioLote.xml`): **leiaute 2.2.2 (2017)**, **uma inclusão** (lotação `1`, tipo `01`, FPAS `507`, terceiros `0000`). **O formato é o mesmo do S-1.3** nesse trecho, mas o espaço de nomes é `v02_02_02`: **a regra do leiaute antigo os barra** (Q263-9). Como amostra do **mapeamento** servem; como arquivo de **teste da importação**, preciso de **um S-1020 do S-1.x** (seção 10).
- **O dicionário:** `Cad_Rh_Lotacao_Tributaria` (15 campos, com vigência) e `Cad_Rh_Lotacao_Terceiros` (8 campos, com vigência) e os domínios `tipo_lotacao_esocial` (Tabela 10), `fpas_esocial` e `codigo_terceiros_esocial` em `Cad_Classe_Sistema`.
- **Não li** o manual de orientação do eSocial para o S-1020: as **regras de preenchimento** (por exemplo, qual `tpLotacao` cabe em cada classificação tributária do S-1000, ou o `REGRA_TABLOTACAO_VALIDA_FPASTERCEIROS`) **não são conferidas pelo ERP** além do que os domínios já guardam.

# 3. Desenho

## 3.1 Como o S-1020 entra

Igual ao S-1010 (documento 263, seção 3.1): a tela de importação da folha externa recebe o arquivo, o ERP **lê, valida e mostra as ocorrências**, e, **sem ocorrência**, o usuário **confirma** e o lote vira `cadastro_aplicado`, **numa transação**. O lote guarda o arquivo, o hash, o usuário e a data e hora; `Quantidade_Registros` = eventos `evtTabLotacao` lidos. O **hash já importado** continua barrando o mesmo arquivo (R20 do documento 259).

## 3.2 Mapeamento do evento para o dicionário

| **S-1020 (S-1.3)** | **Dicionário** | **Observação** |
|---|---|---|
| `ideEmpregador` (`nrInsc`, raiz do CNPJ) | `ID_Empresa` de `Cad_Rh_Lotacao_Tributaria` | Igual ao S-1010: a raiz tem de ser a de **uma empresa do ERP** |
| `codLotacao` | `Codigo_Lotacao` | Código da empresa; é a **identidade** junto com a empresa |
| `iniValid` e `fimValid` | `Vigencia_Inicio` (1º dia do mês) e `Vigencia_Fim` (último dia do mês; ausente = 31/12/9999) | Mesma regra do S-1010 (RS3 e RS4) |
| `tpLotacao` | `ID_Tipo_Lotacao` (domínio `tipo_lotacao_esocial`, Tabela 10) | Código que o domínio não tem = `tipo_lotacao_desconhecido` |
| `tpInsc` e `nrInsc` da lotação | `Tipo_Inscricao_Lotacao` (cnpj, cpf, cno) e `Numero_Inscricao_Lotacao` | Opcionais no evento e no dicionário |
| `fpas` | `ID_Fpas` (domínio `fpas_esocial`) | FPAS que o domínio não tem = `fpas_desconhecido` |
| `codTercs` | linha de `Cad_Rh_Lotacao_Terceiros` com `Suspenso` = falso | Código de 4 posições; o que o domínio `codigo_terceiros_esocial` não tem = `codigo_terceiros_desconhecido` |
| `codTercsSusp` e `infoProcJudTerceiros` | linha com `Suspenso` = verdadeiro **exige** `ID_Processo_Suspensao` | **Esbarra na regra do dicionário** (seção 3.4; Q265-3) |
| `infoEmprParcial` (`tpInscContrat`, `nrInscContrat`) | `Tipo_Inscricao_Contratante` e `Numero_Inscricao_Contratante` | Empreitada parcial ou subempreitada (`tpLotacao` 02) |
| `infoEmprParcial` (`tpInscProp`, `nrInscProp`) | **não tem campo** | Proprietário da obra (opcional); **aviso** (Q265-4) |
| `dadosOpPort` (`aliqRat`, `fap`) | **não tem campo** | Só para `tpLotacao` 08 (operador portuário); **barra** (Q265-4) |
| (nada) | `ID_Filial` | O evento não diz o estabelecimento: fica **vazio**; o RH completa pelo cadastro, se quiser |

A versão criada traz `Motivo_Vigencia` = «Importação do S-1020, lote *n*, evento *Id*». As linhas de terceiros **nascem com a mesma vigência** da versão da lotação e, na alteração, são **refeitas a partir do evento** (o `codTercs` é obrigatório nele).

## 3.3 O que se repete do documento 263

Sem mudança: ordem pelo `Id` e dobra de eventos do mesmo início (RS2 d e e); inclusão cria e **igual = sem mudança**, **diferente no mesmo período = divergente** (RS3; aqui `lotacao_divergente`); alteração cria **nova versão** e encerra a anterior no dia anterior, `versao_mesmo_inicio` (RS4); exclusão **só avisa** (RS5); o que o evento não traz é **copiado** da versão anterior (inclusive `ID_Filial`); `tpAmb` 2 gera aviso; o lote só se cancela antes da confirmação (RS8). **Não há «valores de criação» nem pendência de classificação**: a lotação não tem contabilização e **nada nela é do contador**.

## 3.4 A suspensão de terceiros

`codTercsSusp` diz qual código de terceiros está **suspenso por decisão judicial**, e `infoProcJudTerceiros` traz o **número do processo** e o **código da suspensão** (`codSusp`). No dicionário, a linha suspensa de `Cad_Rh_Lotacao_Terceiros` **exige** `ID_Processo_Suspensao`, que aponta para `Mov_Processo_Suspensao` (e este para `Cad_Processo`). Como no S-1010 (RS7), **o processo fica no arquivo**: criar processo e suspensão por importação é **desenho à parte**. **Proposta (Q265-3):** o ERP cria a lotação **só com a linha de terceiros normal** (`codTercs`), **não cria a linha suspensa** e gera **aviso** («a lotação tem terceiros suspenso por decisão; cadastre o processo e a suspensão no ERP; veja o XML guardado no lote»). Assim **nenhuma regra do dicionário é quebrada** e **nada se perde**: o XML fica no lote.

# 4. Regras

- **RL1.** **O S-1020 entra pelo lote da folha externa (Q265-2).** `Formato_Arquivo` = `xml_s1020`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; `Quantidade_Registros` = eventos lidos. **Valem as regras RS1 a RS8 do documento 263** (inclusão, alteração, exclusão, divergência, `Id`, esquema, leiaute antigo, quem faz o quê), trocando verba por lotação e rubrica por lotação tributária.
- **RL2.** **Um tipo de evento por lote (Q265-5).** Um lote `xml_s1020` só lê `evtTabLotacao`; **evento de outro tipo** (inclusive S-1010) = `xml_fora_do_esquema`, com a mensagem «este lote é de S-1020; importe o S-1010 em outro arquivo». O mesmo vale ao contrário para o `xml_s1010`.
- **RL3.** **Tabelas do domínio (Q265-2).** `tpLotacao`, `fpas` e `codTercs` são **procurados** nos domínios `tipo_lotacao_esocial`, `fpas_esocial` e `codigo_terceiros_esocial`; código que o domínio **não tem** barra o lote (`tipo_lotacao_desconhecido`, `fpas_desconhecido` e `codigo_terceiros_desconhecido`); quem completa o domínio é a Carga, **não a importação**.
- **RL4.** **Terceiros suspensos não viram linha (Q265-3).** Ver 3.4: aviso, sem criar a linha suspensa.
- **RL5.** **Campos sem destino (Q265-4).** **Operador portuário** (`dadosOpPort`) **barra** o lote (`campo_sem_destino`: a alíquota RAT e o FAP não têm campo e a lotação ficaria **incompleta sem o usuário saber**); a **inscrição do proprietário da obra** (`tpInscProp` e `nrInscProp`) gera **aviso** e segue.
- **RL6.** **A lotação não é contábil.** Nenhuma pendência de classificação, nenhum valor de criação, nenhuma pergunta ao contador; **o contador não participa**.
- **RL7.** **Conferências das Tabelas 12 e 22 (documento 274, Q274-1; D-N777; aplicada na revisão 72).** A **classificação** vem da versão do empregador (`Cad_Rh_Empregador_Esocial`) vigente no `iniValid` da lotação. **(1)** O par tipo de lotação × classificação tem de estar em `Cad_Rh_Lotacao_Classificacao_Permitida`; **(2)** o par FPAS × classificação, em `Cad_Rh_Fpas_Classificacao_Permitida`; **(3)** na lotação tipo 08 o FPAS é 680 e os terceiros 0131 (parâmetro `esocial_lotacao_08_fpas_terceiros`). Quem falha **barra** (`xml_fora_do_esquema`). **Sem versão do empregador:** avisa e não confere. **Aviso**, sem barrar, para terceiros 0067, 0071 e 0075 com vigência de 05/2026 em diante (parâmetro `esocial_terceiros_convenio_encerrado`). **A carga das duas tabelas (124 e 269 pares) ainda não entrou.** Vale também **RM10** (`tpAmb` diferente de 1 barra; documento 270).

# 5. O que fica fora

- **S-1030 (cargo):** **não existe no S-1.3**; o cargo e o CBO vêm do evento do contrato (S-2200), **desenho próprio**.
- **S-1000, S-1005 e S-1070:** propostas minhas, **uma por vez, depois** (Q265-6): o S-1005 (estabelecimento) mexe em `Cad_Filial` e o S-1000 (empregador), em `Cad_Empresa`, que são **cadastros centrais**; o S-1070 (processo) é o que **permitiria** criar a suspensão da seção 3.4.
- **Eventos do trabalhador** (S-2xxx e S-3000): desenho próprio, como no documento 263.
- **Operador portuário e proprietário da obra:** sem campo (Q265-4).

# 6. Perguntas para você (**todas respondidas em 02/12/2026: «seguir recomendações», D-N729**)

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q265-1 | **O S-1030 não existe no S-1.3.** O cargo e o CBO ficam para o **desenho do contrato (S-2200)** e os seus XML de cargo de 2017 **não são lidos**? | **Sim**: não há o que importar como tabela; o `Cad_Rh_Cargo` continua cadastro do RH |
| Q265-2 | **S-1020 pelo mesmo lote da folha externa**, com o formato novo `xml_s1020` e **as regras do documento 263** (inclusão cria, alteração cria nova versão, exclusão só avisa, divergente barra; domínio desconhecido barra)? | **Sim** |
| Q265-3 | **Terceiros suspensos (`codTercsSusp`):** criar a lotação **sem a linha suspensa** e **avisar** (o processo fica no arquivo), em vez de criar a linha suspensa sem processo ou de criar o processo por importação? | **Sim, sem a linha suspensa e com aviso**: não quebra a regra do dicionário e o XML fica no lote; o processo por importação seria o S-1070, depois |
| Q265-4 | **Operador portuário (`dadosOpPort`):** o lote é **barrado** (`campo_sem_destino`); **proprietário da obra** (`tpInscProp`): só **aviso**. A Mlegate **tem** operador portuário ou obra de empreitada? | **Barrar o operador portuário e só avisar o proprietário**; se a Mlegate **tem** algum desses casos, peço os campos depois (**não sei**) |
| Q265-5 | **Lote misto** (S-1010 e S-1020 no mesmo envio): o ERP **recusa** com mensagem e o usuário separa o arquivo, ou lê os dois tipos no mesmo lote? | **Recusar com mensagem**: os seus exemplos são **um arquivo por tipo de evento**, e o hash do arquivo impede importá-lo duas vezes; ler os dois exigiria um formato único para todas as tabelas |
| Q265-6 | **A ordem das próximas tabelas:** S-1005 (estabelecimento), depois S-1070 (processo) e por último o S-1000 (empregador), ou outra ordem? | **S-1005, S-1070 e S-1000**, uma por vez, só quando você pedir |

# 7. O que muda para o contador

**Nenhuma pergunta nova.** A **C376** continua como está. A lotação **não tem parte contábil**.

# 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N728 | **«Próximo passo» (01/12/2026): proposta do S-1020 (documento 265, versão 1; nada aplicado).** **Achado:** o **S-1030 não existe no esquema S-1.3** (só S-1000, S-1005, S-1010, S-1020 e S-1070); os seus XML de cargo são do leiaute 2.2.2. **Proposto:** o **S-1020** pelo lote da folha externa (`xml_s1020`), com as regras do documento 263; **terceiros suspensos sem a linha e com aviso**; **operador portuário barra** e **proprietário da obra avisa**; **um tipo de evento por lote**. **Efeito se aprovado:** **7 valores de enumeração** (1 no lote, 6 nas ocorrências), **nenhuma entidade, campo ou Carga** (1.289 / 15.168 / 3.846); **6 perguntas** (Q265-1 a Q265-6); **sem pergunta nova ao contador**. **Nada aplicado** | Pedido |
| D-N729 | **Respostas de Alberto (02/12/2026): «Q265-1 a Q265-6, seguir recomendações».** **Decidido:** as **seis recomendações** do documento 265: (Q265-1) o **S-1030 fica fora** (não existe no S-1.3; o cargo vem do desenho do contrato) e os XML de cargo de 2017 não são lidos; (Q265-2) o **S-1020 entra pelo lote da folha externa** (`xml_s1020`) com as regras do documento 263; (Q265-3) **terceiros suspensos sem a linha suspensa e com aviso**; (Q265-4) **operador portuário barra** o lote e **proprietário da obra só avisa**; (Q265-5) **lote misto é recusado** com mensagem (um tipo de evento por lote); (Q265-6) a ordem das próximas tabelas é **S-1005, S-1070 e S-1000**, uma por vez, quando ele pedir. **Efeito:** **aprovado para o próximo «consolidar»**: **7 valores de enumeração** (`Formato_Arquivo` = `xml_s1020`; `Codigo_Ocorrencia` = `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino`) e as descrições de `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`; **nenhuma entidade, campo ou Carga** (1.289 / 15.168 / 3.846); **nenhuma pergunta aberta**. **Nada aplicado** | Resposta |
| D-N730 | **Consolidação da revisão 65 (02/12/2026).** Pedido de Alberto (02/12/2026): **«consolidar»**. **Decidido (leitura minha):** aplicar ao dicionário **o desenho do documento 265, versão 2** (D-N728 e D-N729): o **XML do S-1020** (tabela de lotações tributárias) entra **pelo lote da folha externa** (`xml_s1020`) e cadastra as lotações (`Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`), com as regras do S-1010; **7 valores de enumeração** (`xml_s1020` em `Formato_Arquivo` e seis ocorrências: `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino`) e as descrições do lote, da ocorrência e das duas entidades de lotação; **nenhuma entidade, nenhum campo e nenhuma Carga**. **Efeito:** **1.289 entidades, 15.168 campos e 3.846 referências** (sem mudança); 277 mestres e 376 domínios; Folha & RH na revisão 37 (Fase 0 continua na 104); DDL com 1.566 tabelas, 4.123 chaves estrangeiras, 4.211 índices e 12.851 comentários, executado em PostgreSQL 16 sem erro; T-SQL com 22.752 comandos (só lido); auditoria com 0 achados em aberto (documento 266) | Pedido |

# 9. O que foi aplicado

**Tudo, na revisão 65 (02/12/2026; documento 266).** O dicionário passou da revisão 64 para a **65** e **não mudou de tamanho** (1.289 entidades, 15.168 campos, 3.846 referências). Entraram **7 valores de enumeração** (`Formato_Arquivo` = `xml_s1020`; `Codigo_Ocorrencia` = `lotacao_divergente`, `lotacao_nao_cadastrada`, `tipo_lotacao_desconhecido`, `fpas_desconhecido`, `codigo_terceiros_desconhecido` e `campo_sem_destino`) e as descrições do lote, da ocorrência e de `Cad_Rh_Lotacao_Tributaria` e `Cad_Rh_Lotacao_Terceiros`. **Nenhuma entidade, campo ou Carga.** Folha & RH foi para a revisão 37; o DDL rodou em PostgreSQL 16 sem erro e a auditoria fechou com 0 achados.

# 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes; li o `evtTabLotacao` **nos três**, idêntico); **a lista dos cinco eventos de tabela** vem da pasta dos pacotes. **Não conferi** o manual de orientação do eSocial (S-1.3) do S-1020.
- **Os seus exemplos de S-1020 e S-1030** são do **leiaute 2.2.2**: o S-1020 tem o mesmo desenho nos campos que o dicionário usa, mas **não é do S-1.3**. **Preciso de um S-1020 do S-1.x** (de preferência com **alteração**, com **terceiros suspenso** ou com **`fimValid`**), **sem bloquear** a decisão.
- **Os domínios** (`tipo_lotacao_esocial`, `fpas_esocial`, `codigo_terceiros_esocial`) **estão no dicionário**, mas **não conferi os valores da Carga** contra a Tabela 10 e a Tabela 04 do eSocial.
- **O desenho da seção 3.4** (não criar a linha suspensa) é **leitura minha** da regra do dicionário («`ID_Processo_Suspensao` obrigatório quando `Suspenso`»).
- **Não testei** a importação: não há S-1020 do S-1.x para teste.

- **Correção (02/12/2026, documento 267):** na seção 5 deste documento escrevi que o **S-1005 «mexe em `Cad_Filial`»**; ele só **lê** `Cad_Filial` (acha a filial pela inscrição) e **grava** `Cad_Rh_Estabelecimento_Esocial`. O S-1000 é que mexe em `Cad_Empresa`.

Próximos números: D-N731, contador C377, RL8 e Q265-7 (deste documento), R28 e Q259-17 (do documento 259), RS9 e Q263-11 (do documento 263).
