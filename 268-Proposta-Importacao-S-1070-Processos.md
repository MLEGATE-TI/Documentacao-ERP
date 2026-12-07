# Proposta: importar o S-1070 (tabela de processos administrativos e judiciais) para o cadastro único de processos do Jurídico — Documento 268 (versão 3)

*Revisão 72 (07/12/2026; documento 290, D-N786): a regra **RM10** do documento 270 (Q270-8) vale também para este documento: evento com `tpAmb` diferente de 1 (2, 7, 8 ou 9) é **barrado** como `xml_fora_do_esquema`. Não se importa nada da produção restrita.*

*Versão 3 (04/12/2026): você escreveu **«consolidar»** e a **revisão 66** aplicou ao dicionário o desenho da versão 2 (**D-N740**, documento 269): **6 valores de enumeração** (`xml_s1070`; `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido` e `municipio_desconhecido`; `contestacao_fap` em `Cad_Processo.Formato_Numero`), **2 valores de cadastro em domínios abertos** (`area_processo` = `fgts`; `codigo_suspensao_esocial` = `14`) e as descrições de `Cad_Processo`, `Mov_Processo_Juizo` e `Mov_Processo_Suspensao`; **nenhum campo novo** (o +1 da revisão é do documento 267). **Sem pergunta aberta.** **Não testei com arquivo real** e **o DDL e a auditoria não foram regerados** (documento 269, seção 4).*

*Versão 2 (03/12/2026): você respondeu **«Q268-1 a Q268-8, seguir com as recomendações»**. **Decidido (D-N737): as oito recomendações estão aprovadas**, **para o próximo «consolidar»**: o S-1070 pelo lote da folha externa (`xml_s1070`) criando processo e suspensões (Q268-1); processo existente só comparado, o RH importa e o Jurídico completa (Q268-2); `Formato_Numero` = `contestacao_fap` (Q268-3); área `fgts` (Q268-4); indicativo 14 no domínio e lista por tipo conferida só na importação (Q268-5); valores de criação fixos (Q268-6); `fimValid` fecha só a suspensão e a suspensão começa na data da decisão (Q268-7); a importação nunca move nem encerra (Q268-8). **Efeito:** **6 valores de enumeração** e **2 valores de domínio** (Carga) a aplicar; nenhum campo ou entidade (1.289 / 15.168 / 3.846). **Sem pergunta aberta.** **Nada aplicado** até o «consolidar».*

*Versão 1 (03/12/2026): no «próximo passo» fui ao que era meu na fila, a **terceira tabela do eSocial** na ordem que você aprovou (Q265-6): o **S-1070**. **Nada foi aplicado ao dicionário** e **nada será aplicado** até você escrever «consolidar». Li o esquema XSD do evento (`evtTabProcesso`, S-1.3) **nos três pacotes** (idêntico nos três) e, no Jurídico, as entidades `Cad_Processo`, `Mov_Processo_Juizo` e `Mov_Processo_Suspensao`. **Resumo:** o S-1070 entra pelo **mesmo lote da folha externa** do S-1010, do S-1020 e do S-1005, com as **mesmas regras**; ele **cria e atualiza o processo no cadastro único de processos** (o do Jurídico, que serve a todos os módulos) e as **suspensões de exigibilidade** dele. **Achados que pedem decisão sua:** (1) o eSocial tem um **tipo de processo que o Jurídico não tem** (o **processo FAP de exercício anterior a 2019**, `tpProc` 4) e uma **matéria que o Jurídico não tem** (só FGTS, `indMatProc` 7); (2) o **indicativo de suspensão 14** (contestação administrativa do FAP) **não está no domínio** e as **listas de valores por tipo de processo do eSocial diferem das da Reinf** que o documento 21 descreve; (3) **o fim da validade (`fimValid`) do S-1070 não é o fim do processo**; (4) o evento **não traz** vários campos que o processo exige. **Oito perguntas** (Q268-1 a Q268-8; na versão 2, todas respondidas).*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

1. **O S-1070 cadastra o processo e as suspensões dele.** Ele **cria e atualiza** `Cad_Processo` (identidade e versão), `Mov_Processo_Juizo` (a vara, na **inclusão**) e `Mov_Processo_Suspensao` (uma linha por `infoSusp`, até 99 por processo). **Diferente do S-1005, ele cria cadastro:** o processo não depende de outro cadastro central (só da **empresa** do lote). **Não cria** o depósito (`Mov_Processo_Deposito_Garantia`) nem as partes do processo.
2. **Entra pelo lote da folha externa**, com `Formato_Arquivo` = **`xml_s1070`** (valor novo), `Indicador_Apuracao` = `sem_apuracao` e `Situacao` = `cadastro_aplicado`. **As regras são as do S-1010, do S-1020 e do S-1005** (documento 263, RS1 a RS8): inclusão cria, alteração cria nova versão (nunca sobrescreve), exclusão só avisa, tudo ou nada, evento solto, envio de lote ou pasta compactada, só o conteúdo do evento é validado, leiaute 2.x é barrado, um tipo de evento por lote, hash já importado é barrado.
3. **O processo pode já existir** (o Jurídico o cadastrou, e é o caso comum). A importação **só compara os campos que o evento traz**, **nunca sobrescreve** o resto (objeto, valor da causa, responsável, partes) e, havendo diferença, dá a ocorrência `processo_divergente` com a **diferença campo a campo** (como a `rubrica_divergente`). **O RH importa; o Jurídico completa** (Q268-2).
4. **O evento traz pouco, e o processo exige mais.** `Cad_Processo` tem campos obrigatórios que o S-1070 **não traz** (polo, situação, sigilo, objeto), e `Mov_Processo_Suspensao`, também (abrangência, situação da eficácia). **Proposta:** **valores de criação fixos, escritos numa regra e alteráveis pelo Jurídico** (Q268-6), no mesmo espírito da RS6 do documento 263.
5. **Dois itens do eSocial não têm lugar no dicionário** (Q268-3 e Q268-4): o **processo FAP anterior a 2019** (`tpProc` 4, número de 16 dígitos) e a **matéria só FGTS** (`indMatProc` 7). **Proposta:** `Formato_Numero` ganha **`contestacao_fap`** e o domínio de áreas ganha **`fgts`**.
6. **O indicativo de suspensão 14 não existe no domínio** (Q268-5): o domínio tem os 13 valores da Reinf (01 a 05, 08 a 13, 90 e 92) e o S-1070 usa também o **14** (contestação administrativa do FAP). **E as listas por tipo diferem:** no S-1070, o processo administrativo aceita **03, 14 e 92** (a Reinf: 03, 90 e 92, como diz o documento 21). **Proposta:** acrescentar o **14** ao domínio e **conferir a lista de cada destino só na importação**.
7. **A validade do evento não é a vida do processo** (Q268-7): `iniValid` abre a versão do processo; **`fimValid` não encerra o processo** (ele continua tramitando); só encerra a **suspensão**.
8. **O S-1070 nunca move nem encerra o que o Jurídico controla** (Q268-8): vara diferente de um processo que existe, suspensão que sumiu numa alteração e exclusão geram **aviso**, **sem** mudar o cadastro.
9. **Efeito no dicionário, se aprovado:** **6 valores de enumeração** (1 em `Formato_Arquivo`, 4 em `Codigo_Ocorrencia` e 1 em `Formato_Numero` de `Cad_Processo`) e **2 valores novos em domínios de `Cad_Classe_Sistema`** (Carga: `fgts` em `area_processo` e `14` em `codigo_suspensao_esocial`). **Nenhum campo novo, nenhuma entidade** (1.289 / 15.168 / 3.846, sem mudança de tamanho).
10. **Perguntas:** **oito** (Q268-1 a Q268-8), **todas respondidas na versão 2** (recomendações aprovadas). **Nenhuma pergunta nova ao contador** (seção 7).

# 2. O que li

- **Esquema XSD do S-1070** (`evtTabProcesso`, S-1.3), **nos três pacotes** (vigências de 01/12/2026, 14/12/2026 e 18/01/2027): o arquivo é **idêntico nos três**. Estrutura: `ideEvento`, `ideEmpregador`, `infoProcesso` com **uma** operação (`inclusao`, `alteracao` com `novaValidade` opcional, ou `exclusao`); `ideProcesso` (`tpProc` 1, 2 ou 4; `nrProc` de 16, 17, 20 ou 21 dígitos; `iniValid`; `fimValid` opcional); `dadosProc`: `indAutoria` (1 próprio contribuinte, 2 outra entidade, empresa ou empregado; obrigatório se judicial), `indMatProc` (1 tributária ou tributária e FGTS; 7 exclusivamente FGTS e Contribuição Social Rescisória da LC 110/2001), `observacao` (até 255), `dadosProcJud` (`ufVara`, `codMunic` do IBGE, `idVara` de até 4 dígitos; obrigatório se judicial **e** matéria 1) e `infoSusp` (de 0 a 99: `codSusp` numérico de até 14 dígitos, `indSusp`, `dtDecisao`, `indDeposito`; obrigatório se matéria 1); assinatura digital obrigatória no esquema.
- **O que a documentação do esquema diz e o esquema não impõe** (são «Validação» no texto, não restrição do XSD): o `nrProc` tem 17 ou 21 dígitos no administrativo (1), **20** no judicial (2) e **16** no FAP (4); o `indSusp` do tipo 1 é **03, 14 ou 92**, do tipo 2 é **01, 02, 04, 05, 08 a 13, 90 ou 92**, do tipo 4 é **só 14**; o `indDeposito` é **S** para 02 e 03 e **N** para 90. **O XSD aceita qualquer combinação**; quem confere é o ERP (RP3).
- **O tipo 4** é, no esquema, «processo FAP de exercício anterior a 2019».
- **O dicionário:** `Cad_Processo` (documento 21, com vigência; identidade = empresa, formato e número), `Mov_Processo_Juizo` (a vara e o histórico) e `Mov_Processo_Suspensao` (a suspensão e a eficácia), com os domínios `area_processo` e `codigo_suspensao_esocial` de `Cad_Classe_Sistema`.
- **Não tenho** exemplo de S-1070 seu (nenhum dos pacotes de amostra trouxe um): **o mapeamento vem do esquema**, sem teste com arquivo real (seção 10).
- **Não li** o manual de orientação do eSocial para o S-1070: as regras de preenchimento que **não estão na documentação do esquema** (por exemplo, o prazo do envio ou o que a Receita exige para cada indicativo) **não são conferidas pelo ERP**.

# 3. Desenho

## 3.1 Como o S-1070 entra

Igual ao S-1010 (documento 263, seção 3.1): a tela de importação da folha externa recebe o arquivo, o ERP **lê, valida e mostra as ocorrências**; **sem ocorrência**, o usuário **confirma** e o lote vira `cadastro_aplicado`, **numa transação**. O lote guarda o arquivo, o hash, o usuário e a data e hora; `Quantidade_Registros` = eventos `evtTabProcesso` lidos. O **hash já importado** continua barrando o mesmo arquivo (R20 do documento 259).

## 3.2 Mapeamento do evento para o dicionário

| **S-1070 (S-1.3)** | **Dicionário** | **Observação** |
|---|---|---|
| `ideEvento` (`tpAmb`, `procEmi`, `verProc`) | nada | `tpAmb` 2 (produção restrita) gera **aviso**, como nos outros eventos |
| `ideEmpregador` (`nrInsc`, raiz do CNPJ) | `ID_Empresa` de `Cad_Processo` (a empresa do lote) | A raiz tem de ser a da empresa do lote (`empresa_divergente`) |
| `tpProc` | `Tipo_Processo` e `Formato_Numero` | 1 = `administrativo`; 2 = `judicial`; **4 = `administrativo` com `Formato_Numero` = `contestacao_fap`** (Q268-3) |
| `nrProc` | `Numero_Processo` (só dígitos) e `Formato_Numero` | **Tipo 2, 20 dígitos:** `cnj`, com o **dígito verificador (módulo 97) conferido** (`numero_processo_invalido` se errado). **Tipo 1:** 17 dígitos = `nup`; 21 dígitos = `outro` (numeração antiga). **Tipo 4:** 16 dígitos = `contestacao_fap` |
| `iniValid` | `Vigencia_Inicio` da versão de `Cad_Processo` (1º dia do mês) | Regra do S-1010 (RS3 e RS4) |
| `fimValid` | **não encerra o processo**; encerra a `Mov_Processo_Suspensao` (último dia do mês) | **Q268-7**. Ausente = 31/12/9999 |
| `indAutoria` | `Autoria_Acao` (1 = `proprio_contribuinte`; 2 = `terceiro`) | Já existe no processo desde a revisão 2 (indAutoria do R-1070); **obrigatório no judicial** |
| `indMatProc` | `ID_Area_Processo` | 1 = `tributario`; **7 = `fgts`** (valor novo do domínio; Q268-4) |
| `observacao` | `Objeto` | Sem `observacao`, o `Objeto` da **criação** recebe o texto fixo da RP5 |
| `dadosProcJud` (`ufVara`, `codMunic`, `idVara`) | `Mov_Processo_Juizo`: `ID_Estado`, `ID_Municipio`, `Identificador_Vara` | **Só na inclusão** (Q268-8); `Instancia` = `primeiro_grau`, `Motivo_Movimentacao` = `distribuicao_inicial`, vigência = a da versão. Município que o cadastro não tem = `municipio_desconhecido` |
| `infoSusp/codSusp` | `Codigo_Suspensao` | É a **chave** da suspensão no processo (no esquema, a chave do grupo) |
| `infoSusp/indSusp` | `ID_Indicativo_Suspensao` | **Domínio ganha o 14** (Q268-5) |
| `infoSusp/dtDecisao` | `Data_Decisao` e `Vigencia_Inicio` da suspensão | A eficácia começa na data da decisão (Q268-7) |
| `infoSusp/indDeposito` | `Deposito_Integral` | **O depósito não é criado**: `ID_Deposito_Garantia` fica vazio e há **aviso** (RP6) |
| (nada) | `Polo_Empresa`, `Situacao`, `Sigiloso`, `Objeto` (sem `observacao`), `Abrangencia`, `Situacao_Eficacia` | **Valores de criação fixos** (RP5 e Q268-6) |
| (nada) | valor da causa, data de distribuição, responsável, processo principal, partes, tribunal, classe processual | **Ficam vazios** (já são opcionais) |

A versão criada traz `Motivo_Vigencia` = «Importação do S-1070, lote *n*, evento *Id*».

## 3.3 O que se repete dos documentos 263, 265 e 267

Sem mudança: ordem pelo `Id` e dobra de eventos do mesmo início (RS2 d e e); inclusão cria e **igual = sem mudança**; alteração cria **nova versão** e encerra a anterior no dia anterior; `versao_mesmo_inicio` (RS4); **alteração de processo que o ERP não tem** = `processo_nao_cadastrado`; `novaValidade` desloca o início; o que o evento não traz é **copiado** da versão anterior; o lote só se cancela antes da confirmação (RS8). **O que muda aqui:** (a) **a identidade do processo** é a **empresa + formato + número** (do `Cad_Processo`), e o evento muda a **chave** se mudar o `tpProc` ou o `nrProc` (no esquema a chave do grupo inclui os dois e o período): **processo com outro número é outro processo**; (b) o evento é **por processo e por período**, mas o **processo tem vida própria** (seção 3.4).

## 3.4 Processo que já existe, o fim da validade e o que o Jurídico controla

- **Processo que já existe** (cadastrado pelo Jurídico). **Inclusão:** o ERP **compara só o que o evento traz** (tipo, autoria, área, vara do juízo vigente e as suspensões por `codSusp`). **Tudo igual** = **sem mudança**; **diferença** = `processo_divergente`, com a **diferença campo a campo**, e **nada é sobrescrito**; o Jurídico corrige o cadastro (ou o remetente corrige o XML) e reenvia. **O objeto, o valor da causa, o responsável e as partes não são comparados.** **Suspensão do Jurídico sem `Codigo_Suspensao`** não casa com nenhum `codSusp`: o ERP a trata como **suspensão a mais** (aviso), não como divergência.
- **Alteração.** Nova versão de `Cad_Processo` **só se um campo do processo mudou** (autoria, área, objeto vindo de `observacao`); a anterior encerra no dia anterior. **Cada `codSusp` do evento** cria **nova versão da suspensão** se mudou (a anterior encerra no dia anterior); o que não mudou, não gera versão.
- **O fim da validade (`fimValid`).** Nas outras tabelas, o fim da validade encerra o cadastro (a verba, a lotação, o estabelecimento deixa de valer). **No processo, não:** um processo que a empresa deixou de informar ao eSocial **continua existindo e tramitando**. Por isso **`fimValid` fecha só a suspensão** (`Vigencia_Fim` da `Mov_Processo_Suspensao`) e **não** a versão de `Cad_Processo`, que continua até 31/12/9999 (Q268-7).
- **O que o S-1070 não faz.** Ele **não muda a vara** de processo que existe (o Jurídico registra a redistribuição, o declínio e o recurso); **não encerra** uma suspensão que **sumiu** de uma alteração (a cassação é decisão do Jurídico, em `Situacao_Eficacia`); **não apaga** nada na exclusão. Cada caso gera **aviso** (Q268-8).

## 3.5 As conferências do leiaute que o ERP faz

O esquema **não impõe** as regras abaixo, mas **sem elas o mapeamento gravaria dado errado**. Todas dão `xml_fora_do_esquema`, com o texto da regra (**exceto o dígito verificador do CNJ**, que dá `numero_processo_invalido`):

1. **`nrProc`** com o número de dígitos do tipo (17 ou 21 no tipo 1; 20 no tipo 2; 16 no tipo 4) e, no judicial, o **dígito verificador** (`numero_processo_invalido`).
2. **`indAutoria` obrigatório** se o tipo é 2.
3. **`dadosProcJud` obrigatório** se o tipo é 2 e a matéria é 1; **proibido** nos demais.
4. **`infoSusp` obrigatório** se a matéria é 1; **proibido** se é 7.
5. **`indSusp`** dentro da lista do tipo (03, 14, 92 no tipo 1; 01, 02, 04, 05, 08 a 13, 90, 92 no tipo 2; 14 no tipo 4).
6. **`indDeposito`**: **S** para 02 e 03; **N** para 90.
7. **`dtDecisao`** não pode ser posterior ao `fimValid` (a vigência da suspensão não pode terminar antes de começar).
8. **`codSusp` repetido** no mesmo processo.

**Não conferidos:** se o processo **existe de fato** no órgão, o dígito verificador do **NUP** e do número do **FAP** (o dicionário só valida o dígito do número do CNJ) e a **existência do empregador** no eSocial (`REGRA_EXISTE_INFO_EMPREGADOR`: o ERP **ainda não tem o S-1000**).

# 4. Regras

- **RP1.** **O S-1070 entra pelo lote da folha externa (Q268-1).** `Formato_Arquivo` = `xml_s1070`, `Indicador_Apuracao` = `sem_apuracao`, `Competencia` e `Ano_Referencia` vazios; `Quantidade_Registros` = eventos lidos. **Valem as regras RS1 a RS8 do documento 263**, trocando verba por processo. **Um tipo de evento por lote** (evento de outro tipo = `xml_fora_do_esquema`). O lote de S-1070 **não gera título, lançamento nem retorno**.
- **RP2.** **O S-1070 cria o processo, e o processo que já existe só é comparado (Q268-2).** Identidade = **empresa do lote + formato + número**. Processo novo: cria a identidade, a primeira versão e, se o evento traz, o juízo e as suspensões. Processo existente com o **mesmo conteúdo nos campos do evento**: **sem mudança** (reenviar o mesmo pacote não duplica). **Conteúdo diferente: `processo_divergente`**, nada sobrescrito. **Os campos que o evento não traz nunca são comparados nem alterados.**
- **RP3.** **Conferências do leiaute (3.5).** As oito conferências da seção 3.5 dão `xml_fora_do_esquema` (o dígito do CNJ errado dá `numero_processo_invalido`); `municipio_desconhecido` para o `codMunic` que `Cad_Municipio` não tem.
- **RP4.** **Alteração e exclusão.** Alteração de processo que **não existe** = `processo_nao_cadastrado`; nova versão do processo **só se algo do processo mudou**; **nova versão da suspensão** por `codSusp` que mudou. **Exclusão não apaga e não encerra** (RS5): **aviso** («o processo continua no cadastro; veja o Jurídico»), com a lista das suspensões **vigentes** que ele tem.
- **RP5.** **Valores de criação, iguais para quem criar o processo (Q268-6).** **`Cad_Processo`:** `Polo_Empresa` = `ativo` (tipos 1 e 4 e judicial com `indAutoria` 1) ou `terceiro_interessado` (judicial com `indAutoria` 2); `Situacao` = `em_andamento`; `Sigiloso` = falso; `Objeto` = `observacao` do evento ou, sem ela, o texto fixo «Importado do S-1070 (sem descrição do evento); o Jurídico completa». **`Mov_Processo_Suspensao`:** `Abrangencia` = `fap` (tipo 4 ou `indSusp` 14) ou `outra` (os demais: o evento não diz qual tributo a decisão alcança); `Situacao_Eficacia` = `transitada_em_julgado` para o `indSusp` 90 (decisão definitiva) e `vigente` para os demais; `ID_Imposto` vazio. **Só a importação aplica estes valores**; quem cria o processo pelo cadastro do Jurídico continua preenchendo tudo.
- **RP6.** **Depósito não é criado.** `indDeposito` = S grava `Deposito_Integral` = verdadeiro, deixa `ID_Deposito_Garantia` vazio e gera **aviso** («a suspensão informa depósito integral; cadastre o depósito no Jurídico»). O S-1070 não traz valor, data nem banco do depósito.
- **RP7.** **A importação não move nem encerra o que o Jurídico controla (Q268-8).** Vara diferente da do juízo vigente, suspensão que sumiu da alteração e exclusão geram **aviso** e **seguem**; **nada é movido, encerrado nem apagado**.
- **RP8.** **Quem faz o quê (leitura minha).** **O RH importa e confirma** (o S-1070 é da folha e já vem do eSocial); **o Jurídico completa** o que o evento não traz. **Processo criado pela importação** mostra o texto fixo do `Objeto` (RP5) até o Jurídico ajustar; **o contador não participa** (seção 7). O processo criado **não é sigiloso**; o Jurídico o marca se for.

# 5. O que fica fora

- **S-1000 (empregador):** próxima proposta na fila (Q265-6). **O S-1070 não confere se o empregador existe no eSocial** (seção 3.5).
- **As ligações dos processos com o S-1005, o S-1010 e o S-1020.** Hoje o RAT, o FAP, o aprendiz, o PCD e as rubricas e lotações com suspensão **deixam o processo no arquivo, com aviso** (RE5, RS7 e RL). Com o S-1070 importado, **essas ligações poderiam ser feitas** (`ID_Processo_Suspensao_Rat` e as outras). **Não proponho agora**: é um **acréscimo depois da consolidação**, **só se você pedir**.
- **Depósito e partes do processo:** continuam do Jurídico (RP6).
- **O Reinf (R-1070):** o mesmo `Cad_Processo` o alimenta, mas **a importação do R-1070 não é desta proposta**. As **listas de valores diferem** entre os dois eventos (Q268-5).
- **Eventos do trabalhador** (S-2xxx e S-3000): desenho próprio.

# 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q268-1 | **S-1070 pelo mesmo lote da folha externa** (`xml_s1070`), com as regras RS1 a RS8 do documento 263, e **criando** o processo e as suspensões? | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-2 | **Processo que o Jurídico já cadastrou:** a importação **compara só os campos que o evento traz** (tipo, autoria, área, vara, suspensões por `codSusp`), **nunca sobrescreve** o resto e, com diferença, dá `processo_divergente` com a diferença campo a campo. **O RH importa e confirma; o Jurídico completa** o processo criado. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-3 | **Processo FAP de exercício anterior a 2019** (`tpProc` 4, 16 dígitos): é um processo **administrativo** do Jurídico com **`Formato_Numero` = `contestacao_fap`** (valor novo), para o ERP **saber devolver o tipo 4** (e não o 1) ao gerar o evento. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-4 | **Matéria só FGTS e Contribuição Social Rescisória** (`indMatProc` 7): **`ID_Area_Processo` ganha o valor `fgts`** (a matéria 1, tributária ou tributária e FGTS, vira `tributario`). | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-5 | **Indicativo de suspensão 14** (contestação administrativa do FAP): **entra no domínio `codigo_suspensao_esocial`**, e a **lista de valores por tipo de processo é conferida só na importação** (S-1070: tipo 1 = 03, 14, 92; tipo 2 = 01, 02, 04, 05, 08 a 13, 90, 92; tipo 4 = 14), **sem mudar** a regra do documento 21 (administrativo = 03, 90, 92), que é a da Reinf. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-6 | **Valores de criação fixos** (RP5): polo `ativo` (ou `terceiro_interessado` se a autoria é de terceiro), situação `em_andamento`, sem sigilo, objeto = `observacao` ou o texto fixo; suspensão com abrangência `fap` (FAP) ou `outra`, eficácia `vigente` (ou `transitada_em_julgado` no 90). **O Jurídico pode mudar** pelo cadastro, com nova versão. | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-7 | **Vigência.** `iniValid` abre a versão do processo (1º dia do mês); **`fimValid` não encerra o processo** (continua até 31/12/9999) e **fecha só a suspensão**; a suspensão **começa na data da decisão** (`dtDecisao`). | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |
| Q268-8 | **A importação nunca move nem encerra o que o Jurídico controla:** vara diferente do juízo vigente, suspensão que sumiu numa alteração e exclusão geram **aviso**, sem mudar o cadastro (RP7). | **Respondida em 03/12/2026: «seguir com as recomendações» (D-N737)** |

# 7. O que muda para o contador

**Nenhuma pergunta nova** (a **C377** continua reservada). Dois pontos que **o contador pode querer saber**, sem decisão agora: (a) a suspensão importada tem **`Abrangencia` = `outra`** (o evento não diz o tributo); quem a usar na **apuração** (por exemplo, no `Mov_Apuracao_Decisao_Risco`) tem de **completar** a abrangência e o imposto no Jurídico; (b) o **depósito integral** vem **sem valor** (RP6).

# 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N736 | **«Próximo passo» (03/12/2026): proposta do S-1070 (documento 268, versão 1; nada aplicado).** **Proposto:** o S-1070 pelo lote da folha externa (`xml_s1070`), com as regras do S-1010, do S-1020 e do S-1005; **cria o processo, o juízo (só na inclusão) e as suspensões** de `Cad_Processo`, `Mov_Processo_Juizo` e `Mov_Processo_Suspensao`; **processo existente só é comparado** (campos do evento; `processo_divergente`); **valores de criação fixos** (polo, situação, sigilo, objeto, abrangência, eficácia); **`Formato_Numero` = `contestacao_fap`** para o processo FAP anterior a 2019 e **área `fgts`** para a matéria só FGTS; **indicativo de suspensão 14 entra no domínio** e a lista por tipo é conferida só na importação; **`fimValid` não encerra o processo**, só a suspensão; **a importação nunca move nem encerra** vara, suspensão ou processo (aviso). **Efeito se aprovado:** **6 valores de enumeração** (1 no lote, 4 nas ocorrências, 1 em `Formato_Numero`) e **2 valores de domínio** em `Cad_Classe_Sistema` (Carga); nenhum campo ou entidade (1.289 / 15.168 / 3.846); **8 perguntas** (Q268-1 a Q268-8); **sem pergunta nova ao contador**. **Nada aplicado** | Pedido |
| D-N737 | **Respostas de Alberto (03/12/2026): «Q268-1 a Q268-8, seguir com as recomendações».** **Decidido:** as **oito recomendações** do documento 268 (versão 2), **aprovadas para o próximo «consolidar»**: S-1070 pelo lote da folha externa (`xml_s1070`), criando processo e suspensões; processo existente só comparado (`processo_divergente`), RH importa e Jurídico completa; `Formato_Numero` = `contestacao_fap`; área `fgts`; indicativo 14 no domínio com a lista por tipo conferida só na importação; valores de criação fixos (RP5); `fimValid` fecha só a suspensão, que começa na data da decisão; a importação nunca move nem encerra. **Efeito:** **6 valores de enumeração** (`xml_s1070`; `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido`, `municipio_desconhecido`; `contestacao_fap`) e **2 valores de domínio** (`area_processo` = `fgts`; `codigo_suspensao_esocial` = `14`); nenhum campo ou entidade (1.289 / 15.168 / 3.846); **sem pergunta aberta**. **Nada aplicado** | Resposta |

# 9. O que foi aplicado

O dicionário **era** a revisão 65 (1.289 entidades, 15.168 campos e 3.846 referências) e passou a **revisão 66** (**15.169 campos**). **Aplicado na revisão 66 (04/12/2026, D-N740; documento 269):** entraram **6 valores de enumeração** (`Formato_Arquivo` = `xml_s1070`; `Codigo_Ocorrencia` = `processo_divergente`, `processo_nao_cadastrado`, `numero_processo_invalido` e `municipio_desconhecido`; `Cad_Processo.Formato_Numero` = `contestacao_fap`), **2 valores de domínio** (`area_processo` = `fgts`; `codigo_suspensao_esocial` = `14`) e as descrições do lote, da ocorrência, de `Cad_Processo`, de `Mov_Processo_Juizo` e de `Mov_Processo_Suspensao` ganham as regras RP1 a RP8 (a de `Mov_Processo_Suspensao` ganha também a nota sobre a lista de valores do eSocial).

# 10. Fontes e limites

- **Esquemas XSD S-1.3** (os três pacotes; li o `evtTabProcesso` **nos três**, idêntico, e os tipos simples `TS_codSusp`, `TS_nrProc_16_17_20_21`, `TS_codMunic` e `TS_tpProc_1_2_4` do `tipos.xsd`). **Não conferi** o manual de orientação do eSocial (S-1.3) do S-1070.
- **Não tenho S-1070 de exemplo** (nem do leiaute 2.x nem do S-1.x): o mapeamento vem **só do esquema**, **sem teste com arquivo real**. **Preciso de um S-1070 do S-1.x** (de preferência de **processo judicial com matéria 1, `dadosProcJud` e duas suspensões**, e um de **alteração**), **sem bloquear** a decisão.
- **As listas de `indSusp` por tipo, o `indDeposito` e as exigências de `indAutoria`, `dadosProcJud` e `infoSusp`** vêm da **documentação dentro do esquema** (e **não** de restrição do XSD): são **leitura do texto do esquema**, e o ERP as impõe (seção 3.5). **A diferença com as listas da Reinf** (documento 21, conferido no leiaute 2.1.2b) é **fato dos dois textos**; **não conferi** se a Reinf mudou no S-1.x.
- **A leitura de que o `fimValid` não deve encerrar o processo** é **minha** (o processo tem vida própria no Jurídico); o esquema só diz que é o fim da validade da informação.
- **Os valores de criação** (polo, abrangência, eficácia) são **leitura minha**, para o contador e o Jurídico confirmarem; **nenhum vem do evento**.
- **Não testei** a importação, e o **dígito verificador do CNJ** (módulo 97) é **o que o dicionário já diz**, não conferi o algoritmo de novo.

Próximos números: D-N738, contador C377, RP9 e Q268-9 (deste documento; sem pergunta aberta), RE7 e Q267-8 (do documento 267), RL7 e Q265-7 (do documento 265), RS9 e Q263-11 (do documento 263).
