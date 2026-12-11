# MD-05 Módulo Ativo Imobilizado (depreciação em n tipos, acelerada e incentivada, ajuste de valor, pausas e tabela de vidas úteis fiscais): destino MD-05

*Mlegate · ERP · 07/12/2026 · versão 1*

*Versão 1 (07/12/2026): você escreveu **«proximos passos»** e, depois do MD-02, entreguei o **MD-05**. Ele reúne os **dois documentos** do plano para a depreciação do ativo, **inteiros e sem alteração**: **247** (o desenho da depreciação em n tipos, com a acelerada das usinas de cana e da química, o ajuste de valor e as pausas) e **248** (o Anexo III da IN RFB 1.700/2017, a tabela de vidas úteis fiscais). **As decisões dos dois já estão no dicionário** (seção 3.2); **não há pergunta aberta com você** (seção 4). **Nada foi aplicado ao dicionário** (revisão 74) e os documentos de origem **não mudaram**. O módulo é o **nº 39** do inventário (documento 246).*

*Este destino tem **1 volume** (os dois documentos somam cerca de 47 KB).*

# 1. Resumo

É o **módulo que calcula a depreciação do ativo imobilizado**: **quantos tipos a empresa quiser correndo ao mesmo tempo** (fiscal, gerencial, acelerada, incentivada), cada um com vida útil, residual e saldo próprios, definidos **por grupo de bem**. Do que os dois documentos trazem: **(1)** o **catálogo de tipos** (`Cad_Tipo_Depreciacao`), os **parâmetros por grupo e por ativo**, o **ajuste de valor** (redução ao valor recuperável e reavaliação) e as **pausas de depreciação** (247); e **(2)** a **tabela de vidas úteis fiscais** do Anexo III da IN 1.700, com **220 linhas** conferidas contra o Anexo I do Decreto 12.955, e a correção da tabela da CBS, de 208 para 210 linhas (248).

| Item | Situação |
|---|---|
| **Tipo e nº no inventário** | **Módulo** nº 39 (depreciação do ativo; documento 246). O 246 aponta para o documento 247; os percentuais **não foram recalculados** por esta reunião e a proposta do 247 foi registrada no 246 **sem efeito no percentual** |
| **Origens** | **2 documentos inteiros**: 247 e 248 (cerca de 47 KB) |
| **No dicionário** | **Aplicado**, na **revisão 55** (documento 249, D-N638): 6 entidades novas (seção 3.2). A seção 3.3 lista o que **não** entrou |
| **Entidades ligadas ao módulo** | **8**, com **91 campos** e **24 chaves estrangeiras** (medido na revisão 73; seção 3.1) |
| **Perguntas em aberto para você** | **Nenhuma.** As **Q247-1 a Q247-14** e as **Q248-1 a Q248-6** foram aprovadas «seguindo as recomendações» (D-N634, D-N635, D-N637) |
| **Perguntas para o contador** | No documento 188: **C365 a C371** (247) e **C372 e C373** (248), **respondidas por você** em 18/11/2026 e **a confirmar pelo contador** |
| **Decisões** | Documento 14: **D-N631 a D-N637** e a aplicação na **D-N638** |
| **O que não está pronto** | **A baixa do ativo** (venda, sucata, perda; Q247-8), **a depreciação por unidades produzidas**, **o cálculo do valor recuperável e do valor justo** (o ERP só registra o valor informado), **o arrendamento (CPC 06)** e **a carga das outras acelerações** (o catálogo fica preparado, sem preencher) |

# 2. O desenho vigente (resumo meu; vale sobre as origens)

*O que segue é **resumo meu**, feito do início, das tabelas-resumo, das seções «o que fica fora», das perguntas e das fontes dos dois documentos. **Não conferi linha a linha** as regras de cálculo (R1 em diante), as tabelas de campos nem as 220 linhas do Anexo III. **Vale o texto das origens** e, onde houve resposta sua depois, o documento 14.*

## 2.1 Os tipos e o grupo de bem (documento 247)

Você pediu **n tipos de depreciação em paralelo**: uma **fiscal** (para o Fisco) e uma **gerencial** (da empresa), mais a **acelerada** das usinas de cana e da química (IN 1.700, art. 260 e seguintes). O desenho: **cada ativo corre todos os tipos que o grupo de bem tem, ao mesmo tempo e de forma independente**; **quem decide é o grupo de bem** (a classe do ativo), que diz quais tipos valem, a vida útil e o residual de cada um e **qual é o fiscal principal e qual o gerencial principal**. **Cada tipo decide se lança na contabilidade**, e as contas saem do Motor de Regras (tipo, grupo e centro de custo). O F120 da EFD-Contribuições lê o **tipo marcado como fiscal principal**, seja ele normal, por turnos ou incentivado. A **carga inicial** tem **4 tipos**, editáveis: gerencial (o único que lança), fiscal, acelerada por turnos e acelerada incentivada rural; outras acelerações entram como **tipos novos**, sem mudar a estrutura (C371: «deixe preparado para receber outras, mas não precisa preencher agora»).

## 2.2 O cálculo do mês e a contabilização (documento 247)

**Uma regra para todos os tipos:** a quota do mês é o **saldo depreciável dividido pelos meses que faltam**, em **cota cheia no mês**, começando no mês da data de início da depreciação do cadastro do ativo (C365), e **sem contar os meses de pausa**. A **vida útil** do ativo no tipo vem, na ordem, do parâmetro do ativo, da linha do grupo (a vigente na data de início) e, por último, da vida padrão. O Motor gera, em cada mês aberto, **um registro de `Mov_Ativo_Depreciacao` por ativo, base e tipo** (a aquisição e cada manutenção capitalizada contam como bases); o campo `Tipo_Depreciacao` virou a referência `ID_Tipo_Depreciacao` ao catálogo. O **crédito de PIS e Cofins** usa o tipo fiscal (se o fiscal for o por turnos, é esse). **O Anexo I da CBS** e o crédito da cooperativa leem o resultado.

## 2.3 O ajuste de valor e as pausas (documento 247)

Você pediu para considerar a **redução ao valor recuperável (CPC 01)**, a **reavaliação** e **outras acelerações incentivadas**. O desenho: **`Mov_Ativo_Ajuste_Valor`** (11 campos) **só registra o valor informado** (o ERP não calcula o valor recuperável nem o valor justo; Q247-12), com o campo `Considera_Ajuste_Valor` no tipo; e as **pausas** (`Mov_Ativo_Depreciacao_Pausa`): o bem parado não deprecia, **também na fiscal** (C369: «sim, fica parada»), sem crédito de PIS e Cofins no mês parado (leitura minha). O texto da C370 confirma o tratamento, mas **não diz se a Mlegate usa reavaliação nem em quais grupos**: o ERP fica preparado e **nenhum grupo é ligado** até você dizer.

## 2.4 A tabela de vidas úteis fiscais (documento 248)

O **Anexo III da IN 1.700** tem **220 linhas** (vida útil de 2 a 25 anos; em todas a taxa é 100 dividido pela vida), inclusive as **instalações** (10 anos) e **edificações** (25 anos), que não têm NCM. **Ele e o Anexo I do Decreto 12.955 são a mesma lista.** A conferência achou **2 linhas que a carga do decreto deixou de fora por erro de leitura** (instalações e edificações; a Carga52 leu que não tinham prazo) e **10 que ficaram fora por decisão sua** (Q239-3: NCM que não existe mais na tabela de 16/11/2026), e o documento **corrige um erro meu** (eu havia atribuído as 12 a falha minha). O desenho: **`Cad_Taxa_Depreciacao_Fiscal`** (16 campos, com vigência, 222 linhas de carga provisórias) e **2 campos** na linha do grupo de bem (a referência ao anexo e a justificativa); o ERP **sugere** a vida útil fiscal pelo NCM e **avisa** quando a vida do tipo fiscal é **menor** que a do anexo (art. 124, § 1º da IN), pedindo a justificativa. **Quem decide continua sendo o grupo de bem** (C373: «deixar isto no grupo de imobilizado»).

## 2.5 Regras que valem para o módulo inteiro

- **Provisório até o contador:** as cargas (a do Anexo III e a correção da tabela da CBS) e as respostas C365 a C373 estão **provisórias**.
- **Nada fica no código:** vidas úteis, percentuais e coeficientes ficam **em campos**, para o contador e a empresa ajustarem.
- **O módulo só registra** o valor recuperável e o valor justo; **não os calcula**.
- **Fora do módulo:** o motor que **apura** as obrigações que leem a depreciação (EFD-Contribuições, o F120 e o F130, no MO-11; o Anexo I da CBS, no MO-08).

# 3. O que está no dicionário

## 3.1 As entidades ligadas ao módulo (medido na revisão 73)

O critério é meu: contei **as entidades que os dois documentos criam ou alteram** (as 6 novas e as 2 em que há campo novo ou campo trocado) **e que não foram contadas em outro destino**. **Fora da contagem:** **as entidades que o módulo só lê ou usa**, contadas em outro destino: no **MO-08**, `Cad_Taxa_Depreciacao_Cbs` (a tabela da CBS, 208 linhas, passa a 210 pela correção do 248) e `Mov_Cooperativa_Transferencia_Credito`; no **MO-11**, `Cad_Ativo_Direito_Credito_Pis_Cofins` (o F120 e o F130); no **MO-09**, as subcontas (`Cad_Subconta_Contabil`, `Mov_Item_Subconta` e `Mov_Subconta_Movimento`, as subcontas do valor justo); no **MO-16**, `Mov_Lancamento_CTA`. **Citadas e sem destino de motor ou de outro módulo:** `Cad_Ativo_Imobilizado_Classe` (o grupo de bem, que o 247 lê e que o 248 liga por referência, sem campo novo nele), `Mov_Ativo_Contador`, `Cad_Area_Producao` e `Cad_Motor_Regra`. **Não contei** as linhas de carga (os 4 tipos, as 222 linhas do Anexo III e as 2 de correção da tabela da CBS), **nem** as regras e os avisos do Motor. 

| Grupo | Entidades | Campos | FK |
|---|---|---|---|
| A. Catálogo de tipos, parâmetros por grupo e por ativo e tabela de vidas úteis fiscais (documentos 247 e 248) | 4 | 49 | 8 |
| B. Ajuste de valor, pausas, depreciação mensal e o ativo (documento 247) | 4 | 42 | 16 |
| **Total** | **8** | **91** | **24** |

**Entidades por grupo.** **A.** `Cad_Tipo_Depreciacao`, `Cad_Ativo_Imobilizado_Classe_Depreciacao`, `Cad_Ativo_Imobilizado_Depreciacao_Parametro`, `Cad_Taxa_Depreciacao_Fiscal`. **B.** `Mov_Ativo_Ajuste_Valor`, `Mov_Ativo_Depreciacao_Pausa`, `Mov_Ativo_Depreciacao`, `Cad_Ativo_Imobilizado`.

## 3.2 Em que revisão cada assunto entrou

| Assunto (documentos) | Revisão | Decisões |
|---|---|---|
| **A depreciação em n tipos, o grupo de bem, o ajuste de valor e as pausas** (5 entidades novas e 51 campos: 48 nelas e 3 no ativo) (247) | **55** (documento 249) | D-N631 a D-N635 (Q247-1 a Q247-14, C365 a C371) |
| **A tabela de vidas úteis fiscais** (1 entidade nova, 16 campos, e 2 campos na linha do grupo de bem) e a correção da tabela da CBS (248) | **55** (documento 249; **1.249 entidades e 14.529 campos** naquela revisão) | D-N636, D-N637 (Q248-1 a Q248-6, C372, C373) e D-N638 |

*Leitura minha:* a coluna das revisões vem do registro das consolidações no documento 14 e do cabeçalho dos dois documentos. **Conferi no dicionário** que existem hoje as **8 entidades** da seção 3.1. **Não conferi** campo a campo, nem as cargas, que são **arquivos**.

## 3.3 O que não está no dicionário

- **A baixa do ativo** (venda, sucata, perda, o mês da baixa e o saldo da Parte B na alienação): **documento próprio**, ainda não escrito (Q247-8); **até lá, sem quota no mês da baixa**.
- **A depreciação por unidades produzidas** (km ou horas): os contadores existem (`Mov_Ativo_Contador`); entra depois como **valor novo** de `Tipo_Calculo`.
- **O cálculo do valor recuperável e do valor justo**, o **arrendamento (CPC 06)** e o **rateio do ajuste de valor** entre a aquisição e as manutenções capitalizadas.
- **As 10 linhas de NCM obsoleto** do Anexo III: fora da tabela da CBS por decisão sua (Q239-3); na tabela fiscal ficam com a chave de NCM **vazia** e o código só em texto.
- **O tratamento da reavaliação:** nenhum grupo é ligado até você dizer se a Mlegate usa reavaliação (C370).
- **O código e a tela:** o módulo tem **desenho e dicionário**, sem protótipo.

# 4. Perguntas em aberto, cada uma com a minha recomendação

**Com você:** **nenhuma.** Todas as perguntas dos dois documentos foram **respondidas**. **Um ponto meu, sem pergunta:** a C370 não diz se a Mlegate usa reavaliação e em quais grupos; **recomendo** deixar o ERP preparado e ligar a reavaliação só quando houver um caso.

**Do contador (só no 188; sem bloqueio):** **C365 a C371** (247) e **C372 e C373** (248), **todas respondidas por você** em 18/11/2026 e **a confirmar pelo contador**; a **C372** pergunta, entre outras coisas, se o Anexo III teve **alteração depois de 2017** (o texto que você enviou é uma **transcrição do COSIF**, e não o do Diário Oficial). **Enquanto isso, o ERP usa a carga provisória e avisa.**

# 5. Fontes e limites

**Fontes:** a **IN RFB 1.700/2017** (PDF do Diário Oficial: arts. 89, 97, 98, 102, 103, 120 a 124, 129, 130, 200 § 4º, 260 e §§ 1º a 8º, 266, 268 e as notas do Anexo III), o **Anexo I do Decreto 12.955/2026** (DOU), a **transcrição do Anexo III do site COSIF** (18/11/2026) e, como fontes secundárias, o boletim da Lefisc de janeiro de 2025 e o artigo da Tributo Devido sobre a Solução de Consulta Cosit 152/2019. **Limites que os próprios documentos declaram:** **não leram** as tabelas dos Anexos I e II da IN (imagens no PDF), o texto do RIR/2018 (arts. 313 e 317 a 324), o CPC 01 e o CPC 27 (a descrição do ajuste de valor segue o que a IN fiscal pressupõe), nem o art. 394 do Decreto 12.955; e **nada passou por validação do contador**. **Limites desta reunião:** li o início, as tabelas-resumo, as seções finais e as perguntas dos dois documentos, **mas não conferi linha a linha** as regras de cálculo nem as 220 linhas; **a contagem do módulo** (seção 3.1) é do dicionário, **por nome de entidade**, e o critério é meu; os percentuais do inventário **não foram recalculados**. **Os documentos de origem não mudaram**; o texto inteiro deles segue abaixo.

*Duas origens inteiras (247 e 248), sem pergunta aberta com você; as decisões estão no 14 e entraram na revisão 55; nada foi aplicado ao dicionário agora (revisão 74).*

# Origem: documento 247

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Desenho da Depreciação do Ativo — Documento 247 (versão 6)

*Você escreveu "vamos desenhar a depreciação que é simples", pediu **n tipos de depreciação** correndo em paralelo, com **contabilização por tipo**, e enviou a **IN RFB 1.700/2017** pedindo a **acelerada** das usinas de cana e da química. Na **versão 6** entrou o **Anexo III da IN 1.700**, que você enviou em texto (documento 248). Na **versão 5** você aprovou as **Q247-11 a Q247-14** ("seguir com as recomendações") e respondeu as **C369 a C371**; antes, na versão 4, tinha aprovado as Q247-1 a Q247-10, respondido as C365 a C368 e pediu para **considerar a redução ao valor recuperável (CPC 01), a reavaliação e outras acelerações incentivadas**; os parâmetros passaram a ser **por grupo de bem** e o desenho ganhou as **pausas de depreciação**. O desenho está **todo aprovado**, mas **nada foi aplicado ao dicionário** (revisão 54): ele só muda com o seu "consolidar".*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

1. **A empresa cadastra quantos tipos de depreciação quiser** (fiscal, gerencial, acelerada, incentivada, de gestão etc.), e cada ativo corre todos os tipos que o **grupo de bem** (a classe do ativo) tem, **ao mesmo tempo e de forma independente**: cada tipo tem vida útil, valor residual e saldo próprios.
2. **Quem decide é o grupo de bem.** É na linha do grupo que se diz quais tipos valem, a vida útil e o residual de cada um, e **qual tipo é o fiscal principal** (e qual é o gerencial principal). Mesmo numa empresa química, um grupo pode ter acelerada e outro não.
3. **Cada tipo decide se lança na contabilidade**, e as contas saem do Motor de Regras (tipo, grupo e centro de custo). O F120 da EFD-Contribuições lê o **tipo marcado como fiscal principal do grupo**, seja ele normal, por turnos ou incentivado.
4. **Estrutura aprovada: 5 entidades novas e 51 campos** (48 nas entidades e 3 no ativo): o catálogo de tipos, os parâmetros por grupo e por ativo, o **ajuste de valor** (impairment e reavaliação) e as **pausas de depreciação**. Revisão 54: 1.243 entidades e 14.460 campos; depois: **1.248 e 14.511**.
5. **Uma regra de cálculo para todos os tipos:** a quota do mês é o saldo depreciável dividido pelos meses que faltam; **cota cheia no mês**, começando no mês da data de início da depreciação do cadastro do ativo, e **sem contar os meses de pausa**.
6. **Carga inicial de 4 tipos, editável:** gerencial (lança), fiscal, acelerada por turnos e acelerada incentivada rural (art. 260 da IN 1.700). **Outras acelerações** entram como tipos novos, sem mudar estrutura.
7. **Para você:** nenhuma pergunta nova; o Anexo III chegou (Q247-10 c respondida) e virou o documento 248, já aprovado (Q248-1 a Q248-6). **Para o contador:** C365 a C371 respondidas por você, a confirmar por ele. O próximo passo é o seu "consolidar".

## 2. O que foi decidido nesta rodada

| Item | Decisão | Onde está no desenho |
|---|---|---|
| Q247-1 a Q247-10 | **Aprovadas** com as recomendações (D-N634) | Seção 6 |
| Q247-10 (c) | **Respondida:** você enviou o Anexo III da IN 1.700 em texto (D-N636) | Documento 248 |
| Q247-11 a Q247-14 | **Aprovadas** com as recomendações (D-N635): ajuste de valor, só registra o valor informado, pausas, outras acelerações como tipos novos sem carga | 4.7, 4.8 e 4.9 |
| C369 | "Sim fica parada": a pausa vale também para a depreciação **fiscal** (o bem parado não deprecia) | 4.9 |
| C370 | "Sim correto": tratamento da redução ao valor recuperável e da reavaliação como no documento | 4.8 |
| C371 | "Ok deixe preparado para receber outras, mas não precisa preencher agora" | 4.7 |
| C365 | Quota cheia no mês, usando o parâmetro "depreciar a partir de" do cadastro do ativo | R3 (4.3) |
| C366 | O crédito de PIS e Cofins usa o tipo fiscal; se o fiscal for o por turnos, é esse, e o crédito fica proporcional a ele | 4.5 |
| C367 | "Sim, correto": acelerada por turnos sem lançamento contábil, diferença na Parte B, coeficientes 1,5 e 2,0, bem usado e bem de pequeno valor | 4.1 e 4.2 |
| C368 (a) e (b) | Parâmetros **por grupo de bem**; na química, itens com acelerada e itens sem | 4.2 |
| C368 (c) | F120 pela base marcada como fiscal, incentivada ou não | 4.5 |
| C368 (d) | Quota integral a partir do mês de início da depreciação; o bem pode ser comprado e usado meses depois; **a depreciação pode ser pausada** | R3 e R11 (4.3) |
| Pedido novo | Considerar **redução ao valor recuperável (CPC 01)**, **reavaliação** e **outras acelerações incentivadas** | 4.1, 4.7 e 4.8 |

## 3. O que o dicionário já tem

| Peça | Onde está | O que faz |
|---|---|---|
| Ativo e grupo de bem | `Cad_Ativo_Imobilizado`, `Cad_Ativo_Imobilizado_Classe` | Data e valor de aquisição, vida útil (do ativo, ou da classe quando vazio), conta de imobilizado, centro de custo, nota de aquisição, componente e bem principal, data da baixa |
| Resultado mensal | `Mov_Ativo_Depreciacao` | Um registro por ativo, base e período, com o tipo; `ID_Lancamento` já é opcional |
| Bases em paralelo | `Mov_Ativo_Depreciacao.ID_Manutencao_Origem` | Manutenção capitalizada deprecia pelo **restante** da vida útil do ativo, com saldo próprio (Fase 0, seção 12) |
| Fechamento | Bloco `ativo_imobilizado` | Mês fechado não recebe nem altera depreciação |
| Moedas | `Mov_Lancamento_CTA` | A réplica do lançamento em cada moeda é automática |
| Contas | Motor de Regras (`Cad_Motor_Regra`, `_Criterio` em domínio aberto e `_Resultado` com `conta_contabil_debito` e `conta_contabil_credito`) | Novos critérios e uma nova área de negócio são linhas de domínio |
| Subcontas (Lei 12.973) | `Cad_Subconta_Contabil`, `Mov_Item_Subconta`, `Mov_Subconta_Movimento` | Já guardam a subconta vinculada ao ativo e a realização por depreciação ou baixa |
| Teste de impairment do ágio | `Mov_Agio_Teste_Impairment` | Valor recuperável informado, perda e lançamento; "o cálculo em si é de aplicação, não de estrutura" |
| Quem lê o resultado | `Cad_Ativo_Direito_Credito_Pis_Cofins` (F120 e F130), `Mov_Cooperativa_Transferencia_Credito`, `Cad_Area_Producao.ID_Ativo_Imobilizado` | F120 e F130 leem a depreciação em `Mov_Ativo_Depreciacao` |
| Tabela do Anexo I da CBS | `Cad_Taxa_Depreciacao_Cbs` (208 linhas provisórias; 210 com a correção da Carga55) | Taxa e vida útil por item e NCM, com vigência |

## 4. Desenho

### 4.1 O catálogo de tipos: `Cad_Tipo_Depreciacao` (com vigência, 15 campos)

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Tipo_Depreciacao` e `ID_Tipo_Depreciacao_Versao` | identificadores | Identidade e versão (padrão da Fase 0, seção 2) |
| `Codigo` | código, único | Ex.: GERENCIAL, FISCAL, ACELERADA |
| `Nome` | texto | Nome que o usuário vê |
| `Finalidade` | enumeração {fiscal, gerencial, outra} | A quem o tipo serve; pode haver vários tipos com a mesma finalidade. **Qual é o principal é decidido no grupo de bem** (4.2) |
| `Tipo_Calculo` | enumeração {linear, linear_com_turnos, integral_no_ano, linear_com_multiplicador} | **Linear:** saldo depreciável dividido pelos meses que faltam. **Com turnos:** quota do tipo-base vezes o coeficiente de turnos do ativo. **Integral no ano:** toda a base no mês de início (incentivada rural, 4.7). **Com multiplicador:** quota do tipo-base vezes o `Multiplicador` do tipo (outras acelerações). Domínio aberto: unidades produzidas entram depois como valor novo |
| `ID_Tipo_Depreciacao_Base` | referência a si mesmo, opcional | Obrigatório nos cálculos com turnos e com multiplicador: o tipo que dá a quota normal |
| `Multiplicador` | número, opcional | Só no cálculo com multiplicador |
| `Usa_Valor_Residual` | booleano | Verdadeiro na gerencial (CPC 27); falso na fiscal |
| `Considera_Ajuste_Valor` | booleano | Verdadeiro na gerencial: a redução ao valor recuperável e a reavaliação (4.8) mudam a base. Falso na fiscal, que segue o custo de aquisição (IN 1.700, art. 123) |
| `Gera_Lancamento` | booleano | Se verdadeiro, cada quota gera lançamento; as contas saem do Motor de Regras (4.4) |
| `Fundamento_Legal` | texto, opcional | A norma do tipo (por exemplo "IN RFB 1.700/2017, art. 260"), para as acelerações incentivadas |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Padrão de vigência |

**Carga inicial (4 linhas, editáveis; a empresa liga cada tipo aos grupos que o usam):**

| Código | Finalidade | Cálculo | Residual | Considera ajuste | Lança |
|---|---|---|---|---|---|
| GERENCIAL | gerencial | linear | sim | sim | **sim** |
| FISCAL | fiscal | linear | não | não | não |
| ACELERADA | fiscal | linear com turnos (base: FISCAL) | não | não | não |
| INCENTIVADA_RURAL | fiscal | integral no ano | não | não | não |

### 4.2 Parâmetros por grupo de bem e por ativo

Um tipo **vale para um ativo** quando o grupo dele tem uma linha para o tipo (ou o próprio ativo tem), e a linha do ativo não diz `Aplica` falso. **Sem linha, sem depreciação naquele tipo**: é assim que o terreno não deprecia (IN 1.700, art. 122, parágrafo único). A linha do grupo vale pela **data de início da depreciação do ativo**: bem adquirido na vigência de uma incentivada continua com ela depois que a norma acabar.

| Entidade | Campos | Regra |
|---|---|---|
| `Cad_Ativo_Imobilizado_Classe_Depreciacao` (**com vigência**, 10 campos) | `ID_Ativo_Imobilizado_Classe_Depreciacao` e `_Versao`, `ID_Ativo_Classe`, `ID_Tipo_Depreciacao`, `Vida_Util_Meses` (opcional), `Percentual_Valor_Residual` (opcional), **`Principal`** (booleano), `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | A vida útil e o residual **do grupo para aquele tipo**; vazio na vida útil usa a vida padrão da classe. **`Principal`:** marca, entre os tipos de finalidade fiscal do grupo, **o fiscal principal**, e entre os de finalidade gerencial, **o gerencial principal**. O Motor avisa se o grupo tiver tipo fiscal sem principal ou mais de um. Na química, o grupo das máquinas industriais leva a vida fiscal de **60 meses** (nota 2 do Anexo III) |
| `Cad_Ativo_Imobilizado_Depreciacao_Parametro` (sem vigência, 6 campos) | `ID_Ativo_Imobilizado_Depreciacao_Parametro`, `ID_Ativo`, `ID_Tipo_Depreciacao`, `Aplica` (booleano, padrão verdadeiro), `Vida_Util_Meses` (opcional), `Valor_Residual` (opcional) | Sobrepõe o grupo, para **um ativo e um tipo** (bem usado, prova de taxa diferente pelo art. 124, § 1º, ou bem fora da atividade incentivada: `Aplica` falso, art. 260, § 6º). Revisão de vida útil ou de residual vale daí para frente (R6) |

**Três campos novos no ativo** (`Cad_Ativo_Imobilizado`), todos opcionais:

| Campo | Regra |
|---|---|
| `Data_Inicio_Depreciacao` | É o parâmetro "depreciar a partir de": o mês em que o bem entra em uso (IN 1.700, art. 121, § 2º: instalado, posto em serviço ou em condições de produzir). O bem pode ser comprado e usado meses depois; vazio usa `Data_Aquisicao` |
| `Coeficiente_Turnos` | 1,5 (dois turnos) ou 2,0 (três turnos); vazio é um turno. Só os tipos com cálculo "linear com turnos" o leem. O Motor avisa se o valor for outro |
| `ID_Taxa_Depreciacao_Cbs` | A linha do Anexo I da CBS; o Motor sugere pela NCM da nota de aquisição e o usuário confirma na linha (como na habilitação do REIDI, D-N269) |

**Em `Mov_Ativo_Depreciacao`:** o campo `Tipo_Depreciacao` (lista fixa) vira `ID_Tipo_Depreciacao` (referência ao catálogo); o registro continua único por ativo, base, tipo e período.

### 4.3 O cálculo do mês (regra do Motor, sem campo)

| Nº | Regra |
|---|---|
| R1 | Para cada ativo, em cada mês aberto, para cada tipo que vale para o ativo e para cada base (a aquisição e cada manutenção capitalizada), o Motor gera um registro de `Mov_Ativo_Depreciacao`. Os tipos correm **em paralelo e sem depender uns dos outros**, salvo os que leem um tipo-base (turnos e multiplicador) |
| R2 | **Vida útil** do ativo no tipo, na ordem: o parâmetro do ativo, a linha do grupo e, por último, a vida padrão (`Cad_Ativo_Imobilizado.Vida_Util_Meses` ou `Vida_Util_Padrao_Meses` da classe). A linha do grupo é a vigente na data de início da depreciação do ativo |
| R3 | **Cota cheia no mês** (sem proporção por dia; IN 1.700, art. 123, § 2º): o primeiro mês é o da `Data_Inicio_Depreciacao`. O mês da **baixa** fica para o documento da baixa do ativo (Q247-8); até lá, sem quota no mês da baixa |
| R4 | **Saldo depreciável** = base, mais a soma dos ajustes de valor (só nos tipos com `Considera_Ajuste_Valor`, 4.8), menos o valor residual (só nos tipos com `Usa_Valor_Residual`), menos o que o tipo já depreciou naquela base. O residual vem do parâmetro do ativo, ou do percentual do grupo sobre a base, ou zero |
| R5 | **Meses que faltam** = vida útil em meses menos os **meses já depreciados** (meses com quota; os meses de pausa não contam). A manutenção capitalizada usa os meses que faltam do ativo |
| R6 | **Quota** = saldo depreciável dividido pelos meses que faltam, em centavos; no último mês a quota é o saldo inteiro, sem sobra de arredondamento. **Revisão** de vida útil, de residual ou ajuste de valor vale daqui para frente (a fórmula já faz o ajuste), e os meses fechados não mudam |
| R7 | **Cálculo com turnos ou com multiplicador:** quota do tipo-base vezes o `Coeficiente_Turnos` do ativo (turnos) ou o `Multiplicador` do tipo, limitada ao que falta do custo; sem coeficiente, o tipo por turnos não gera quota para o ativo. Tipo-base e tipo acelerado somados nunca passam do custo |
| R8 | **Fechamento:** mês fechado não gera nem altera quota; correção é lançamento de ajuste, não reescrita (como já está na Fase 0) |
| R9 | O Motor **sugere** a vida útil fiscal quando o bem tem linha no Anexo III da IN RFB 1.700/2017, e o contador confirma; a tabela está no **documento 248** (`Cad_Taxa_Depreciacao_Fiscal`, 222 linhas), ligada ao grupo de bem pela linha do tipo fiscal |
| R10 | **Cálculo integral no ano:** no mês de início, a quota é toda a base menos o que o tipo já depreciou; nos meses seguintes, zero |
| R11 | **Pausa:** os meses de uma pausa (4.9) **não geram quota** nos tipos afetados, a vida útil **não corre** nesses meses (R5) e o valor não pago **não é recuperado** depois (IN 1.700, art. 121, § 6º) |

### 4.4 Contabilização por tipo

Para cada registro de um tipo com `Gera_Lancamento` verdadeiro, o Motor pede ao **Motor de Regras** as contas, com a área de negócio `depreciacao_ativo` e três critérios (linhas novas no domínio aberto, sem mudar a estrutura):

| Critério | Exemplo |
|---|---|
| `tipo_depreciacao` | O tipo GERENCIAL usa a despesa X; um tipo de gestão para um investidor usa a conta Y |
| `classe_ativo` | Máquina de produção vai para custo; equipamento de informática vai para despesa administrativa |
| `centro_custo_ativo` | O centro de custo do ativo (`ID_Dimensao_Contabil_Valor_Centro_Custo`) vai na dimensão do lançamento; assim a depreciação de uma máquina de produção entra no custo da área |

O resultado é `conta_contabil_debito` e `conta_contabil_credito` (já existem). O lote leva `Origem_Tipo` = `depreciacao_ativo_imobilizado`. **Sem regra para a combinação**, a quota sai **sem lançamento e pendente**, com aviso ao contador, e o fechamento do bloco `ativo_imobilizado` não conclui até não restar pendência (Q247-9, aprovada).

### 4.5 Quem lê o resultado

| Consumidor | Lê | Observação |
|---|---|---|
| EFD-Contribuições (F120 e F130) | O tipo **principal de finalidade fiscal do grupo do ativo**, qualquer que seja (normal, por turnos ou incentivado) | Resposta da C366 e da C368 (c): o crédito de PIS e Cofins fica proporcional à quota desse tipo. **Leitura minha:** você escreveu "F200"; o F200 é o registro da atividade imobiliária, e o encargo de depreciação do ativo é o F120. Confirme |
| ECD | Os lançamentos dos tipos que lançam | Já vale pelo `Origem_Tipo` |
| e-Lalur | A diferença entre **cada tipo de finalidade fiscal** e o **principal gerencial**, mais os ajustes de valor (4.8) | Consulta por ativo e período; o contador lança na Parte A ou B (como na Q93-8). A IN 1.700 confirma o caminho: art. 124, §§ 4º e 5º, e art. 260, §§ 1º a 5º |
| Custo da área de produção | Os lançamentos, pelo centro de custo | Sem estrutura nova |
| Crédito do ativo da cooperativa (art. 394 do Decreto 12.955) | A linha do Anexo I que o ativo aponta | Seção 4.6; independe dos tipos |

### 4.6 O Anexo I da CBS e o crédito da cooperativa

`Cad_Taxa_Depreciacao_Cbs` **não** é um tipo de depreciação: é a tabela do art. 48, § 1º, usada só em `Valor_Creditos_Depreciacao_Ativo` (§ 3º, I, "b"). O ativo aponta a sua linha (`ID_Taxa_Depreciacao_Cbs`), e o Motor aplica a regra provisória do documento 188 (C157, parte c): **taxa anual do Anexo I dividida por 12**, sobre o crédito de CBS do bem, até esgotá-lo, só para bens com nota de aquisição (Q247-7, aprovada). A unicidade da tabela (Q239-4) continua "não agora". Não consegui ler o texto do art. 394 nem do art. 48 do Decreto 12.955.

### 4.7 Acelerações incentivadas: usina de cana, química e outras

**Usina de cana (atividade rural).** O art. 260 da IN 1.700 permite depreciar integralmente no ano da aquisição os bens do imobilizado, exceto a terra nua, adquiridos por pessoa jurídica rural para uso na atividade rural. O tipo **INCENTIVADA_RURAL** (cálculo "integral no ano") cobre isso:

| O que a IN diz | Como o desenho cobre |
|---|---|
| A depreciação **normal** fica na escrituração comercial e o **complemento** é exclusão fiscal, controlada na Parte B (art. 260, §§ 1º e 2º) | O tipo gerencial lança; a incentivada guarda a quota integral sem lançar; a **diferença** por ativo é o saldo da Parte B (consulta; o contador lança) |
| Nos períodos seguintes, a depreciação normal contabilizada é **adicionada** e baixa o saldo (§ 3º) | A incentivada fica em zero e a gerencial continua; a diferença cai até zero |
| O total não passa do custo (§ 4º) | Cada tipo tem teto no custo |
| Na alienação o saldo é adicionado (§ 5º); se o bem sai da atividade rural, há adição (§§ 6º e 7º) | O ERP **mostra o saldo**; o contador lança. O bem fora da atividade rural fica fora pelo `Aplica` falso |

Segundo um comentário sobre decisão do CARF (Acórdão 1101-001.476), a agroindústria canavieira verticalizada tem o benefício para os bens usados na atividade rural (base: art. 6º da MP 2.159-70/2001); é **decisão isolada**. Por isso **o grupo de bem decide**: o tipo só vale para os grupos que a empresa ligar a ele.

**Indústria química.** A nota (2) do Anexo III diz que as máquinas, equipamentos e instalações industriais do anexo, **usados na indústria química**, são depreciados em **5 anos, à taxa de 20%**. É a **vida fiscal de 60 meses na linha do grupo** (FISCAL), sem estrutura nova, e só nos grupos de máquinas industriais; os grupos que não têm a regra ficam sem a linha. Se houver acelerada para a química, ela é um tipo ligado ao grupo que a permite (resposta C368 (b)).

**Outras acelerações incentivadas (você pediu para considerar).** O catálogo comporta qualquer uma sem mudar estrutura: o tipo diz como calcula (integral no ano, por turnos ou com multiplicador), em que **norma** se baseia (`Fundamento_Legal`) e de qual tipo parte (`ID_Tipo_Depreciacao_Base`); a **linha do grupo** diz a que bens vale e **por qual período de aquisição** (vigência da linha, pela data de início do ativo, 4.2). A IN 1.700 cita a "depreciação acelerada incentivada de que trata o art. 313 do RIR" (art. 200, § 4º; o texto do artigo não está na IN). **Nenhuma outra é carregada** até você ou o contador dizerem qual (C371).

**Limite desta leitura.** No PDF do DOU, o Anexo III (as taxas por NCM) e os Anexos I e II são imagens. O Anexo III chegou depois em texto e está no documento 248; os Anexos I e II da IN seguem não lidos.

### 4.8 Redução ao valor recuperável (CPC 01) e reavaliação

**O que a IN 1.700 diz (fiscal).**

| Assunto | Regra da IN | Efeito no ERP |
|---|---|---|
| Perda por **redução ao valor recuperável** | Só é reconhecida no lucro real **na alienação ou baixa** do ativo, e se não foi revertida; numa unidade geradora de caixa, proporcional ao valor contábil do ativo. A perda é **adicionada na Parte A** no período em que se reconhece e registrada na **Parte B** para a exclusão (art. 129); a **reversão não é computada** (art. 130) | O ERP registra o ajuste e mostra, por ativo, o saldo da Parte B; o contador lança |
| **Valor justo** de ativo (reavaliação) | O ganho não é tributado desde que o aumento fique em **subconta vinculada ao ativo**; é tributado à medida que o ativo se realiza (depreciação, alienação, baixa), e pode ser diferido (arts. 97 e 98). A perda segue a mesma subconta (arts. 102 e 103). Para bem depreciável, a baixa da subconta acompanha a depreciação (art. 89, § 2º; art. 98, § 4º) | O ajuste aponta o item da subconta que o dicionário já tem (`Mov_Item_Subconta`); a parte da quota que realiza a subconta é mostrada em consulta |

**O desenho:** uma entidade nova, **`Mov_Ativo_Ajuste_Valor`** (11 campos), registra cada ajuste do valor contábil do ativo:

| Campo | Regra |
|---|---|
| `ID_Ajuste_Valor` | Identificador |
| `ID_Ativo` | O ativo |
| `Tipo_Ajuste` | {reducao_valor_recuperavel, reversao_reducao_valor_recuperavel, reavaliacao_aumento, reavaliacao_reducao} |
| `Data_Ajuste` | Data do teste, do laudo ou da reavaliação |
| `Valor_Contabil_Antes` | O valor contábil na data (cálculo do Motor, que o usuário confere) |
| `Valor_Referencia` (opcional) | Valor recuperável (teste) ou valor justo (laudo), **como informado**; o ERP não calcula o valor recuperável nem o valor justo, como já é no teste do ágio |
| `Valor_Ajuste` | Valor do ajuste, com sinal |
| `ID_Lancamento` (opcional) | O lançamento, quando o tipo de ajuste lança |
| `ID_Item_Subconta` (opcional) | A subconta que evidencia o ajuste (reavaliação, art. 97) |
| `Codigo_Unidade_Geradora_Caixa` (opcional) | A unidade geradora de caixa do teste (art. 129, § 1º) |
| `Motivo` | Texto livre (indício da perda, laudo) |

**Efeito na depreciação:** nos tipos com `Considera_Ajuste_Valor` (a gerencial), a soma dos ajustes entra no saldo depreciável (R4) e a nova quota **vale daqui para frente** (R6); os tipos fiscais seguem o custo. A **reversão** não pode passar da perda acumulada ainda não revertida (aviso do Motor). O ajuste entra na base da aquisição; o rateio entre a aquisição e as manutenções capitalizadas fica para quando houver caso.

### 4.9 Pausas de depreciação

Uma entidade nova, **`Mov_Ativo_Depreciacao_Pausa`** (6 campos), registra os períodos em que o bem fica sem depreciar:

| Campo | Regra |
|---|---|
| `ID_Pausa` | Identificador |
| `ID_Ativo` | O ativo |
| `ID_Tipo_Depreciacao` (opcional) | O tipo afetado; **vazio é todos os tipos**. Pausa **todos os tipos, inclusive o fiscal** (C369: "sim, fica parada"); o campo só serve para pausar um tipo isolado, se um dia for preciso |
| `Data_Inicio_Pausa` | O primeiro mês sem quota |
| `Data_Fim_Pausa` (opcional) | O último mês sem quota; vazio é pausa em curso |
| `Motivo` | Texto livre (bem parado, em reforma, sem uso) |

Pela C369, a pausa vale também para a **fiscal**: sem quota fiscal no mês, o F120 não tem encargo de depreciação do bem naquele mês e, portanto, **não há crédito de PIS e Cofins dele** (leitura minha: o crédito acompanha a quota; o contador confirma). A regra é a R11: meses inteiros sem quota, vida útil que **não corre** (o fim da vida é adiado) e valor que **não se recupera** depois. O mês fechado não muda (R8): a pausa que começa em mês já fechado só vale dali em diante.

## 5. O que fica fora

| Assunto | Tratamento |
|---|---|
| Baixa do ativo (venda, sucata, perda), o mês da baixa e o saldo da Parte B na alienação | Documento próprio (Q247-8, aprovada); até lá, sem quota no mês da baixa |
| Depreciação por unidades produzidas (km ou horas) | Os contadores existem (`Mov_Ativo_Contador`); entra depois como valor novo de `Tipo_Calculo` (Q247-2, aprovada) |
| Cálculo do valor recuperável e do valor justo | O ERP só registra o valor informado (Q247-12) |
| Arrendamento e direito de uso (CPC 06) | Sem desenho |
| Tabela completa da Receita (Anexo III da IN 1.700) | Resolvida no documento 248 (R9, R12 a R15) |
| Bem de pequeno valor | Direto à despesa pela Destinação na compra (art. 120: R$ 1.200,00 por unidade ou vida útil de até 1 ano, salvo conjunto de bens; Q247-6, aprovada); o limite é parâmetro por empresa com vigência |
| Rateio de ajuste de valor entre a aquisição e as manutenções capitalizadas | Para quando houver caso |

## 6. Perguntas

**Aprovadas por você em 18/11/2026 ("seguir com as recomendações", D-N634):** Q247-1 (4 tipos na carga inicial; só o gerencial lança), Q247-2 (linear e com turnos, sem unidades produzidas), Q247-3 (cota cheia no início e sem quota na baixa; o seu C365 confirma a cota cheia e o início pelo cadastro do ativo), Q247-4 (entidades e campos, agora na forma da seção 9), Q247-5 (contas pelo Motor de Regras), Q247-6 (bem de pequeno valor pela Destinação, limite de R$ 1.200,00), Q247-7 (crédito da cooperativa pelo Anexo I, taxa dividida por 12), Q247-8 (baixa em documento próprio), Q247-9 (quota pendente sem contas) e Q247-10 ((a) química e usina como na seção 4.7; (b) respondida na C368; (c) o Anexo III chegou em texto: documento 248).

**Aprovadas por você em 18/11/2026 ("seguir com as recomendações", D-N635):** Q247-11 (entidade `Mov_Ativo_Ajuste_Valor`, 11 campos, e o campo `Considera_Ajuste_Valor` do tipo), Q247-12 (o ERP só registra o valor recuperável ou o valor justo informado, sem calcular), Q247-13 (pausas de depreciação, `Mov_Ativo_Depreciacao_Pausa`, 6 campos, tipo opcional) e Q247-14 (outras acelerações incentivadas como tipos novos do catálogo, sem carregar nenhuma).

**Novas, para você:** nenhuma neste documento. O Anexo III chegou em 18/11/2026 (Q247-10 c respondida) e o desenho dele está no documento 248, já aprovado (Q248-1 a Q248-6).

## 7. Para o contador (documento 188)

**Respondidas por você em 18/11/2026**, a confirmar pelo contador (documento 188): **C365** (cota cheia no mês, início pelo cadastro do ativo), **C366** (F120 pelo fiscal, inclusive por turnos), **C367** ("sim, correto"), **C368** (grupo de bem; F120 pelo fiscal; cota integral a partir do mês de início; pausas), **C369** ("sim fica parada": a fiscal também pausa), **C370** ("sim correto": tratamento do ajuste de valor) e **C371** ("deixe preparado para receber outras, mas não precisa preencher agora").

Duas leituras minhas a conferir: (a) na C369 li "sim" como a pausa valer também para a fiscal e, por isso, sem crédito de PIS e Cofins do bem no mês parado; (b) na C370 "sim correto" confirma o tratamento do documento, mas **não respondeu** se a Mlegate usa reavaliação e em quais grupos: o ERP fica preparado para os dois casos e nenhum grupo é ligado até você dizer.

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N631 a D-N633 | Já registradas: desenhar a depreciação, n tipos com contabilização por tipo e a acelerada (IN 1.700) | 18/11/2026 |
| D-N634 | Aprovação das **Q247-1 a Q247-10**; respostas às **C365 a C368**; parâmetros **por grupo de bem** (inclusive o fiscal principal); **pausas de depreciação**; **considerar** redução ao valor recuperável, reavaliação e outras acelerações incentivadas | "Q247-1 a Q247-10 Seguir com as Recomendações", C365 a C368 e "considerar Redução ao valor recuperável (CPC 01) e reavaliação e Outras acelerações incentivadas", 18/11/2026 |

| D-N635 | Aprovação das **Q247-11 a Q247-14**; respostas às **C369 a C371** (pausa vale também para a fiscal; tratamento do ajuste de valor confirmado; catálogo preparado para outras acelerações, sem carga) | "Q247- 11 a Q247-14 Seguir com as recomendações", C369 a C371, 18/11/2026 |

## 9. O que muda no "consolidar"

| Medida | Revisão 54 | Depois (aplicado na revisão 55, documento 249; com o 248: 1.249 entidades e 14.529 campos) |
|---|---|---|
| Entidades | 1.243 | **1.248** (+5: catálogo de tipos, parâmetros por grupo, parâmetros por ativo, ajuste de valor e pausas) |
| Campos | 14.460 | **14.511** (+48 nas entidades novas e +3 no ativo; `Tipo_Depreciacao` só muda de tipo) |
| Comentários do DDL | 12.200 | a conferir no ensaio de consolidação |

Muda também o texto de `Mov_Ativo_Depreciacao.Tipo_Depreciacao` na Fase 0 ("as três depreciações simultâneas... cada uma com seu próprio lançamento"), que passa a dizer que o tipo vem do catálogo e que o lançamento é parâmetro do tipo. O documento 248 acrescenta mais **1 entidade e 18 campos** (1.249 e 14.529 no total). **Está tudo aprovado neste documento:** o "consolidar" aplica as 5 entidades e os 51 campos. O que não entra aqui é a carga das vidas úteis (documento 248) e de outras acelerações incentivadas (nenhuma carregada).

## 10. Fontes e limites

**Fonte oficial lida (IN RFB 1.700/2017, PDF do Diário Oficial que você enviou):** art. 120 (bem de pequeno valor); arts. 121 a 124 (depreciação, bens depreciáveis, quota mensal, taxa e diferença na Parte B); arts. 89, 97, 98, 102 e 103 (subcontas e valor justo); arts. 129 e 130 (teste de recuperabilidade); art. 200, § 4º; art. 260 e §§ 1º a 8º, arts. 266 e 268 (atividade rural) e as notas do Anexo III. **Não li:** as tabelas dos Anexos I e II da IN (imagens no PDF; o Anexo III chegou em texto e está no documento 248), o texto do RIR/2018 (arts. 313 e 317 a 324), o CPC 01 e o CPC 27 (a descrição do impairment e da reavaliação segue o que a IN fiscal pressupõe e o que o dicionário já tem para o ágio) e o art. 6º da MP 2.159-70/2001.

**Fontes secundárias:** o boletim da Lefisc de janeiro de 2025 e o artigo da Tributo Devido sobre a Solução de Consulta Cosit 152/2019 (coeficientes de turnos, bem usado e diferença no Lalur), e um comentário da Tributo Devido sobre o Acórdão CARF 1101-001.476 (agroindústria canavieira; decisão isolada). O art. 394 do Decreto 12.955 não pôde ser lido. A estrutura só guarda vidas úteis, percentuais e coeficientes em campos, e não no código, para o contador e a empresa ajustarem.

# Origem: documento 248

*Título original, texto inteiro e sem alteração (os títulos descem um nível). Data da origem (linha de autoria): Novembro de 2026.*

## Anexo III da IN RFB 1.700/2017: a tabela de vidas úteis fiscais — Documento 248 (versão 3)

*Você enviou o **Anexo III da IN RFB 1.700/2017 em texto** (as taxas anuais de depreciação por NCM, que no PDF do Diário Oficial eram imagens) e uma nova cópia da IN, igual à que eu já tinha. Este documento transforma a tabela em **carga e desenho**: uma tabela de referência das vidas úteis fiscais, ligada ao grupo de bem do documento 247. Na conferência com o Anexo I do Decreto 12.955 achei **2 linhas que a carga do decreto deixou de fora** (instalações e edificações). Na **versão 2** você aprovou as **Q248-1 a Q248-6** e respondeu as **C372 e C373**. Na **versão 3**, depois do seu "consolidar", o desenho foi **aplicado ao dicionário na revisão 55** (documento 249) e **corrigi um erro meu**: eu havia dito que eram 12 linhas de falha minha, mas 10 delas foram **decisão sua** (Q239-3: NCM que não existe mais na tabela de 16/11/2026 não entra na carga). A Q248-4 foi aprovada com essa premissa errada; ver a seção 3.*

Mlegate · Alberto Beyeler · Novembro de 2026

## 1. Resumo

1. **A tabela está completa:** 220 linhas com vida útil e taxa (de 2 a 25 anos), mais as notas (1) a (3). Inclui as linhas "instalações" (10 anos) e "edificações" (25 anos), que não têm NCM, e a do capítulo 57 inteiro (tapetes).
2. **O Anexo III da IN e o Anexo I do Decreto 12.955 são a mesma lista:** os 220 itens têm a mesma vida útil e a mesma taxa. O decreto, de abril de 2026, reproduz a tabela da IN, o que é um bom sinal de que ela segue em uso.
3. **Falha minha, só em 2 linhas:** a carga do Anexo I do decreto (Carga52, 208 linhas) deixou de fora os itens **1 (instalações, 10 anos, 10%) e 2 (edificações, 25 anos, 4%)**, que têm prazo e taxa no Diário Oficial (a Carga52 leu que não tinham). Outras 10 linhas também não estão nela, mas por **decisão sua** (Q239-3), e **não foram corrigidas** (seção 3). A correção é só carga: 208 para 210 linhas.
4. **Desenho proposto:** uma tabela nova, `Cad_Taxa_Depreciacao_Fiscal` (**16 campos**, com vigência), e **2 campos** na linha do grupo de bem do documento 247 (a referência ao anexo e a justificativa quando a empresa usa outra vida). Total: **+1 entidade e +18 campos**.
5. **Como o ERP usa a tabela:** ao montar o grupo de bem, o ERP procura a linha pelo NCM e **sugere** a vida útil fiscal; se a vida do tipo fiscal for **menor** que a do anexo (taxa maior que a admitida), o ERP **avisa** e pede a justificativa (art. 124, § 1º da IN). Quem decide continua sendo o grupo de bem.
6. **Carga:** 222 linhas (as 220 mais as notas (1) e (2) como linhas com condição de uso), provisórias até o contador confirmar; as 10 linhas de NCM que não existe mais na tabela de 16/11/2026 ficam com a chave de NCM vazia e o código só em texto. Na Carga55: `Cad_Taxa_Depreciacao_Fiscal_222.csv` e `Cad_Taxa_Depreciacao_Cbs_correcao_2.csv`.
7. **Para você:** nenhuma pergunta nova; **confirme** se quer manter as 10 linhas de NCM obsoleto fora da tabela da CBS (como na Q239-3) ou carregá-las com a chave vazia. **Para o contador:** C372 e C373 respondidas por você, a confirmar por ele. Aplicado na **revisão 55** (documento 249): 1.249 entidades e 14.529 campos.

## 2. O que foi recebido e conferido

| Arquivo | O que é | O que fiz |
|---|---|---|
| Anexo III da IN RFB 1.700/2017 (19 páginas, texto) | Impressão do site COSIF (18/11/2026), com a tabela por NCM e as notas (1) a (3). A nota bibliográfica do COSIF é de 13/05/2020 | Extraí por tabela e por posição das palavras (a primeira extração perdeu 5 linhas que quebram de uma página para a outra; refiz) e conferi: **220 linhas com vida útil e taxa, e em todas a taxa é 100 dividido pela vida** |
| IN RFB 1.700/2017 (110 páginas, DOU) | Cópia nova | Comparei com a que eu já tinha: **o texto é idêntico**, só muda a hora da impressão |
| Anexo I do Decreto 12.955/2026 (DOU, que você enviou antes) | A mesma tabela, com os itens numerados de 1 a 258 | Usei como **fonte oficial** para conferir o Anexo III e para conferir a carga do decreto |

**Limite:** o texto do Anexo III que você enviou é uma **transcrição do COSIF**, não o texto do Diário Oficial (no PDF do DOU as tabelas são imagens). A conferência com o Anexo I do decreto cobre isso, mas a pergunta se a IN teve alteração depois de 2017 vai ao contador (C372).

## 3. O que a conferência achou

| Comparação | Resultado |
|---|---|
| Anexo III da IN × Anexo I do decreto | **Os mesmos 220 itens**, com a mesma vida útil e a mesma taxa |
| Anexo I do decreto × a carga do dicionário (`Cad_Taxa_Depreciacao_Cbs`, 208 linhas) | **12 linhas não estão na carga, de dois tipos.** **(a) 2 linhas que ficaram de fora por erro de leitura:** itens 1 (instalações, 10 anos, 10%) e 2 (edificações, 25 anos, 4%). **(b) 10 linhas que ficaram de fora por decisão sua (Q239-3):** o NCM não existe mais na tabela vigente de 16/11/2026 (Res. Gecex 926/2026) e a chave estrangeira falharia: itens 20 (4204, correias), 130 (8469, máquinas de escrever), 135 (8470.40, máquinas de contabilidade), 169 (8520, gravadores de dados de voo), 174 a 177 (8524.3, 8524.40, 8524.5 e 8524.60, discos, fitas e cartões), 211 (8903.10, barcos infláveis) e 224 (9009, fotocópia e termocópia) |
| Outras diferenças | Nenhuma. As 208 linhas da carga batem com o decreto |

**A causa das duas linhas é minha:** a Carga52 leu que "instalações" e "edificações" não tinham prazo nem taxa, e o texto do LEIA-ME da carga repetiu isso; o DOU traz os dois. Sem elas, o crédito da cooperativa de uma instalação ou de uma edificação **não encontraria a taxa**. A correção é a carga `Cad_Taxa_Depreciacao_Cbs_correcao_2.csv` (2 linhas, mesmo formato da Carga52, Decreto 12.955/2026, Anexo I, itens 1 e 2, vigência de 30/04/2026, provisória): a tabela passa de 208 para **210** linhas. **Erro que corrijo nesta versão:** nas versões 1 e 2 eu disse que as 12 linhas eram falha minha e propus carregar todas; as 10 de NCM obsoleto foram decisão sua, e **mantive-as fora** da tabela da CBS. Elas estão na tabela fiscal (que guarda o NCM só em texto, com a chave vazia), então a informação não se perde. Se você quiser as 10 também na tabela da CBS, é só dizer: a chave ficaria vazia e o crédito não acharia a taxa pelo NCM.

## 4. Desenho

### 4.1 A tabela `Cad_Taxa_Depreciacao_Fiscal` (com vigência, 16 campos)

Tabela de referência (o dado vem da norma, não da empresa), com o mesmo desenho da tabela do Anexo I da CBS:

| Campo | Regra |
|---|---|
| `ID_Taxa_Depreciacao_Fiscal` e `ID_Taxa_Depreciacao_Fiscal_Versao` | Identificador e chave da versão |
| `Numero_Item_Anexo` (identidade) | O número da linha na carga (1 a 222), na ordem da tabela. Existe porque o **mesmo NCM aparece em duas linhas** (3926.90: correias, 2 anos; artigos de laboratório, 5 anos) |
| `ID_Classificacao_Mercadoria` (opcional) | O NCM, em qualquer nível (capítulo, posição, subposição ou item, como o anexo publica). Vazio nas linhas sem NCM (instalações, edificações e a nota (2)) |
| `NCM_na_Tabela` (opcional) | O código como o anexo publica ("Capítulo 57", "8470.40") |
| `Descricao_Bem` | A descrição da linha, como a norma publica |
| `Descricao_Cabecalho` (opcional) | A descrição da posição "pai", quando a linha é uma subposição ("-Pontes e elementos de pontes" sob "Construções, de ferro fundido..."): 44 linhas |
| `Vida_Util_Anos` | De 2 a 25 anos |
| `Percentual_Anual` | A taxa do anexo (por exemplo 10, 20, 33,3) |
| `Condicao_Uso` (opcional) | Preenchida só nas linhas das notas (1) e (2): "Indústria de vidro", "Indústria química" |
| `Fundamento_Legal` | "IN RFB 1.700/2017, Anexo III, NCM 8470.40" ou "..., Nota (2)" |
| `Situacao_Dado` | Provisório até a conferência; `ID_Instancia_Aprovacao` (opcional) guarda a validação |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` (opcional) | Início em 16/03/2017 (a publicação da IN no DOU); fim em 31/12/9999 |

**Carga proposta:** 222 linhas: 220 do anexo, mais a **nota (1)** (fornos para a indústria de vidro, posição 8417: **3 anos, 33,3%**, no lugar dos 10 anos da linha) e a **nota (2)** (máquinas, equipamentos e instalações industriais do anexo usados na indústria química: **5 anos, 20%**). A distribuição: 148 linhas de 10 anos, 44 de 5 anos, 8 de 4 anos, 6 de 3 anos, 6 de 20 anos, 5 de 25 anos e 5 de 2 anos.

### 4.2 A ligação com o grupo de bem

Na linha `Cad_Ativo_Imobilizado_Classe_Depreciacao` do documento 247 entram **2 campos opcionais** (a linha passa de 10 para 12 campos):

| Campo | Regra |
|---|---|
| `ID_Taxa_Depreciacao_Fiscal` | A linha do anexo que fundamenta a vida útil deste grupo para este tipo. Quem preenche a vida útil continua sendo o grupo: a referência dá a **sugestão e a rastreabilidade** |
| `Justificativa_Vida_Util` | Texto livre (laudo, prova de taxa diferente). Exigida quando a vida do tipo fiscal é menor que a do anexo |

### 4.3 Regras novas (continuam a numeração do documento 247)

| Regra | O que faz |
|---|---|
| R12 | **Busca por NCM:** ao montar a linha do grupo, o Motor procura a linha do anexo pelo NCM do bem (do item da nota de aquisição, `ID_Item_Nota_Entrada_Origem`) do mais específico para o mais geral (item, subposição, posição, capítulo) e **sugere** a vida. Se achar duas linhas (3926.90), mostra as duas. As linhas "instalações" e "edificações" são escolhidas direto pelo grupo. **Terreno não tem linha** (art. 122, parágrafo único) |
| R13 | **Aviso de taxa acima da admitida:** no tipo marcado como fiscal, se a vida útil do grupo for menor que a do anexo (taxa maior), o ERP avisa e exige a `Justificativa_Vida_Util`; **não bloqueia**, porque o art. 124, § 1º admite outra taxa com prova. Não vale para os tipos incentivada e acelerada, que têm regra própria (seção 4.7 do documento 247) |
| R14 | **Notas (1) e (2):** viram linhas com `Condicao_Uso`. Quem escolhe a linha é o **grupo de bem** (um grupo de máquinas de uma indústria química aponta para a nota (2) e usa 60 meses), nunca o ativo isolado, como você disse na C368 e **reforçou na C373**: o que está no grupo "já está classificado", o ativo **herda a parametrização do grupo** e nada disso fica no item, "que dificulta alterações". Leitura minha: a linha por ativo do documento 247 (`Cad_Ativo_Imobilizado_Depreciacao_Parametro`) fica **só para a exceção** (bem usado, bem fora da atividade incentivada), nunca para a regra |
| R15 | **Nota (3), partes e acessórios:** o bem **componente** (`Identificacao_Bem` = componente, com `ID_Ativo_Principal`) **sem `Data_Inicio_Depreciacao` não deprecia** (exceção à regra de usar a data de aquisição); quando o usuário informa a data da incorporação, ele passa a depreciar **pelo restante da vida do bem principal**, como a manutenção capitalizada (documento 247, R1), o que equivale a "integrar a base da quota do principal". **Confirmada na C373 (c):** a parte avulsa só começa a depreciar na incorporação |

### 4.4 A correção da tabela da CBS

As **2 linhas** de `Cad_Taxa_Depreciacao_Cbs` (itens 1 e 2) entram como carga (seção 3). Como a tabela fiscal e a da CBS têm a mesma lista de 220 itens, o Motor da carga compara as duas e avisa se um dia divergirem; as 10 linhas de NCM obsoleto aparecem como diferença conhecida.

## 5. O que fica fora

| Item | Por quê |
|---|---|
| Os Anexos I e II da IN 1.700 | Não foram pedidos e, no PDF do DOU, continuam em imagens |
| Vidas úteis de outros normativos (por exemplo, a IN SRF 162/1998) | A IN 1.700 trouxe a tabela atual |
| Uma tabela única para IRPJ e CBS | É a alternativa da Q248-1; a recomendação é manter separadas |
| Preencher os grupos de bem da Mlegate | Só a empresa sabe os grupos; o ERP sugere a vida e o contador confirma |

## 6. Perguntas

**Aprovadas por você em 18/11/2026 ("seguir com as recomendações", D-N637):** Q248-1 (tabela `Cad_Taxa_Depreciacao_Fiscal` separada da tabela da CBS, 16 campos), Q248-2 (2 campos na linha do grupo de bem e aviso, sem bloqueio, de taxa acima da admitida), Q248-3 (carga das 222 linhas como provisórias, vigência desde 16/03/2017), Q248-4 (correção da carga do Anexo I do decreto: aprovada como "12 linhas, 208 para 220"; **aplicada só às 2 linhas sem NCM, 208 para 210**, porque as outras 10 são decisão sua da Q239-3; ver a seção 3), Q248-5 (nota (3): o componente só deprecia depois de incorporado, pelo restante da vida do principal) e Q248-6 (notas (1) e (2) como linhas com condição de uso, escolhidas pelo grupo de bem).

**Novas, para você:** nenhuma.

## 7. Para o contador (documento 188)

**Respondidas por você em 18/11/2026**, a confirmar pelo contador:

| Id | Sua resposta | Como ficou no desenho |
|---|---|---|
| **C372** | "Correto, pode colocar esta carga provisória" | Carga de 222 linhas, provisória, vigência desde 16/03/2017 (a data foi lida como confirmada junto com a carga) |
| **C373** (a) | A nota (2) fica **no grupo de imobilizado**: o que está no grupo já está classificado; não deixar no item, que dificulta alterações; prever sempre isto no grupo, e quem está no grupo herda a parametrização do grupo | R14: o grupo escolhe a linha da nota; o ativo herda. Não há regra por NCM para dizer o que é "máquina industrial": é o grupo que diz |
| **C373** (b) | "Não se preocupar com isto, deixar parametrizados e definirmos isto no grupo" | Nota (1) (fornos de vidro) é uma linha da tabela; quem usa é o grupo de bem; o ERP não confere o NCM 8417 |
| **C373** (c) | "A parte avulsa só começa a depreciar na incorporação" | R15 confirmada |

Leitura minha a conferir: na C372 você não falou da data de início, e li "correto" como valendo para a carga inteira, inclusive a vigência de 16/03/2017.

## 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N637 | Aprovação das **Q248-1 a Q248-6**; respostas às **C372 e C373** (carga provisória; as notas e a parametrização ficam no grupo de bem, que o ativo herda; a parte avulsa só deprecia na incorporação) | "Q248-1 a Q248-6 Seguir com as recomendações", C372 e C373, 18/11/2026 |
| D-N636 | Recebido o Anexo III da IN 1.700 em texto (resolve a Q247-10 (c)); desenho da tabela fiscal de vidas úteis ligada ao grupo de bem; **achada a falha da carga do Anexo I do decreto (2 linhas; as outras 10 eram decisão da Q239-3)**; perguntas Q248-1 a Q248-6 e C372 e C373 | Envio do Anexo III e da IN, 18/11/2026 |

## 9. O que mudou no "consolidar" (revisão 55, documento 249)

**Aplicado em 18/11/2026.** O "consolidar" aplicou o desenho dos documentos 247 e 248 e as cargas (Carga55); o resultado é o do documento 249.


| Medida | Revisão 54 | Com o 247 aprovado | Com o 247 e o 248 |
|---|---|---|---|
| Entidades | 1.243 | 1.248 | **1.249** (+1: `Cad_Taxa_Depreciacao_Fiscal`) |
| Campos | 14.460 | 14.511 | **14.529** (+16 na entidade e +2 na linha do grupo) |
| Cargas | 208 linhas em `Cad_Taxa_Depreciacao_Cbs` | igual | CBS com **210** linhas (+2) e `Cad_Taxa_Depreciacao_Fiscal` com **222** |

## 10. Fontes e limites

**Lido:** o Anexo III da IN RFB 1.700/2017 (transcrição do COSIF), a IN 1.700 (DOU, dois PDFs idênticos) e o Anexo I do Decreto 12.955/2026 (DOU). Conferência: os 220 itens do Anexo III contra o Anexo I do decreto, por NCM, vida útil e taxa; as 12 linhas que não estavam na carga foram conferidas uma a uma no texto do DOU do decreto e, depois, contra a decisão da Q239-3 e o arquivo `NCM_do_decreto_fora_da_tabela_vigente_14.csv` da Carga52, o que separou as 2 falhas das 10 decisões.

**Limites:** o Anexo III é transcrição de um site; uma busca na internet sobre alterações da IN depois de 2017 não achou nada conclusivo, e por isso a pergunta vai ao contador (C372). Cinco linhas quebram de uma página para a outra (7322, 8207, 8460, 8515 e 8705) e tiveram a descrição juntada por posição: a quebra de linha pode diferir do original, sem efeito na NCM, na vida útil e na taxa. O desenho não preenche os grupos de bem da Mlegate.

