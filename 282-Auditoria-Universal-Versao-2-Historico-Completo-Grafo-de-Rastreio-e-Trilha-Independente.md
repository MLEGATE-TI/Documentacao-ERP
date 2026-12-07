# Auditoria universal, versão 2: histórico completo, grafo de rastreio e trilha independente — Documento 282

*Você corrigiu o desenho do documento 280 em dois pontos: **(1)** a rastreabilidade **não é linear**: uma nota pode ir do fiscal direto para o contábil, outra do fiscal para o estoque e do estoque para a contabilidade; **(2)** a auditoria **não pode ficar em quatro campos na tabela**, porque isso guarda só a última alteração: você precisa do **histórico de todas as alterações, mesmo que o registro mude 100 vezes**, e, se o rastro ficasse no registro de origem e ele fosse apagado, **perderia o rastro**: **os registros de auditoria têm de ser independentes das tabelas de origem**. Este documento refaz o 280 com isso e incorpora a leitura do 281. **Nada foi aplicado ao dicionário.***


> **Situação (04/12/2026):** Alberto aprovou as **Q282-1 a Q282-12** («seguir com as recomendações»; D-N766 e D-N769); entram no próximo «consolidar». **Não resta pergunta aberta neste documento.** A restauração do que foi apagado (rollback), que este documento não descrevia, está no **documento 283**.

Mlegate · Alberto Beyeler · Dezembro de 2026

*Aplicado na revisão 69 (04/12/2026; documento 284; D-N770): as Q282-1 a Q282-12 entraram no dicionário (Fase 0, seção 43; Contabilidade e Fiscal, seção 63). Contagem medida pelo programa de auditoria: **1.307 entidades, 15.424 campos, 3.912 FK, 284 mestres, 397 domínios**, igual à prevista aqui (seção 7). Três acréscimos meus estão no documento 284, seção 4.*

# 1. Resumo

**Você tem razão nos dois pontos, e eles pegam em partes diferentes do 280.**

| **Ponto seu** | **O que o 280 fazia** | **O que muda** |
|---|---|---|
| **Histórico completo** | A trilha de alteração (`Mov_Auditoria_Evento` e `_Alteracao`) **já** guardava todas as alterações, uma linha por campo e por evento. Mas a **convenção das quatro colunas** (`Criado_Em`, `ID_Agente_Criacao`, `Alterado_Em`, `ID_Agente_Alteracao`) em toda tabela guardava só **o último** autor. | **As quatro colunas saem** (Q280-1 fica sem efeito). «Quem criou» e «quem alterou por último» passam a ser **leituras da trilha**, nunca colunas. O evento ganha o **número da alteração** do registro (1, 2, … 100) e o **rótulo do registro** como era na hora. |
| **Independência da origem** | A trilha de alteração já referenciava a entidade por **texto e identificador**, sem chave estrangeira. Mas a **rastreabilidade** era **lida dos campos** das tabelas de origem (nível 1) e só o resto era gravado (nível 2); e as **transmissões** do 281 ficariam nas entidades de cada módulo. Se a origem fosse apagada, o rastro sumia. | **Toda aresta do rastreio é gravada** na hora, numa tabela própria, com o **rótulo das duas pontas**; **todo envio e todo retorno de transmissão é gravado** numa tabela própria, **independente** da entidade do módulo. Nada da auditoria depende de a origem continuar existindo. |
| **Rastreio não linear** | O 280 falava em «nível a nível», «cadeia» e «a cadeia para ali». | O rastreio é um **grafo**: um nó tem **vários pais e vários filhos**, o mesmo nó pode ser alcançado por **caminhos de tamanhos diferentes**, e o que está oculto por permissão **bloqueia só o seu caminho**. |

**Custo se aprovado (calculado por mim, a conferir com o programa de auditoria depois de aplicar):** **10 entidades novas** (as 7 do 280 viram 10, porque a transmissão passa a ter envio, retorno e catálogo), **4 campos novos em 2 entidades existentes**, **nenhuma coluna de autoria nas 1.297 tabelas**. Contagem: **1.307 entidades, 15.422 campos, 3.911 FK, 284 mestres e 397 domínios**.

# 2. A trilha de alteração: histórico completo e independente

## 2.1. As quatro colunas saem

A convenção da seção 3.1 do 280 **é retirada**. Nenhuma tabela ganha colunas de criação e alteração. **Razão:** coluna na tabela guarda um estado, não uma história; a própria tabela é o que pode ser alterado, e, se o registro for apagado, as colunas vão com ele. O autor e o momento de cada ato ficam **só** na trilha.

**«Criado por», «criado em», «alterado por último», «alterado em» e «número de alterações»** aparecem em toda tela e relatório como **leitura da trilha** (o primeiro e o último evento do registro). Se o desempenho pedir, cria-se **um índice derivado e reconstruível** a partir da trilha; **nunca** uma fonte da verdade.

## 2.2. O que a trilha guarda (ajustes sobre o 280)

`Mov_Auditoria_Evento` (um evento por ação) e `Mov_Auditoria_Alteracao` (uma linha por campo e por evento) **continuam como no 280**, com **três campos novos no evento** (de 20 para **23**):

| **Campo novo** | **Regra** |
|---|---|
| `Sequencia_Registro` | **O número da alteração daquele registro**: 1 na criação, 2 na primeira alteração, 100 na centésima. Único por entidade e registro; **permite reconstruir o registro em qualquer ponto** e achar buracos. |
| `Rotulo_Registro` | **Como o registro se chamava na hora** («NF-e 1234, série 1, fornecedor X»). Fica legível mesmo que o registro seja apagado ou renomeado. |
| `Nome_Usuario_Registrado` | O nome e o login **do autor na hora**. Fica legível mesmo que o usuário seja inativado ou alterado. |

**Reconstituição.** Criação = uma linha por campo com o valor novo; alteração = só os campos que mudaram; **exclusão = uma linha por campo com o valor anterior** (a imagem completa do registro no momento em que foi apagado). Repetir a trilha do registro, em ordem de `Sequencia_Registro`, **reconstrói o registro em qualquer data**, inclusive de um registro que já não existe.

## 2.3. As regras da independência

| **Regra** | **Efeito** |
|---|---|
| **Sem chave estrangeira para a origem** | O registro auditado é referenciado por **entidade (texto) e identificador (texto)**, como no 280; **nunca** por FK. Apagar ou alterar a origem **não toca** a trilha. |
| **Exclusão também é evento** | Apagar um registro **grava o evento e a imagem completa antes de apagar**, na mesma transação. Sem a gravação, a exclusão é recusada. |
| **Só a regra de guarda apaga** | Nenhuma tela, rotina ou cascata apaga linha de auditoria. Só o descarte pelo prazo de guarda (seção 5), com registro próprio. |
| **A trilha é gravada pela camada de persistência, na mesma transação** | Se o dado gravou, a trilha gravou; se a trilha falhou, o dado não grava. |
| **Alteração por fora do sistema** | Um comando direto no banco **escapa** da camada de persistência. Para pegá-la, a trilha precisa de **gatilhos no banco** como segunda rede, **ou** o acesso direto ao banco de produção é proibido por regra. **Peço a sua decisão (Q282-2).** |
| **Cadeia de hash** | Como no 280: cada evento leva o hash do anterior, por empresa, com conferência periódica. |

# 3. A rastreabilidade como grafo

## 3.1. O que é o grafo

**Nó** = um registro (entidade e identificador). **Aresta** = «este nó veio daquele», com a natureza da relação e, quando fizer sentido, **a parte do valor** que veio. Um nó pode ter **vários pais** (um lançamento contábil que nasce de uma nota **e** de uma movimentação de estoque) e **vários filhos** (uma nota que gera escrituração fiscal, movimento de estoque, título e lançamento contábil). **Não há «nível» fixo:** o mesmo nó pode ser alcançado por um caminho curto e por um longo.

| **Exemplo** | **Caminhos no grafo** |
|---|---|
| **Nota de entrada de mercadoria** | Nota → escrituração fiscal (EFD) · Nota → movimento de estoque → custo → lançamento contábil · Nota → título a pagar → baixa → lançamento contábil |
| **Lançamento contábil do custo** | Tem **dois pais**: o movimento de estoque (que veio da nota) **e** a própria nota (pela apropriação). O mesmo lançamento aparece por **dois caminhos de tamanhos diferentes**, e a tela o mostra **uma vez**, com as duas arestas de entrada. |
| **Nota de serviço** | Nota → lançamento contábil **direto** (sem estoque) · Nota → apuração de ISS → guia. |

## 3.2. Regras da consulta (substituem a seção 4.3 do 280)

| **Regra** | **Efeito** |
|---|---|
| **Resultado em grafo** | A consulta devolve **nós e arestas**, não uma lista em níveis. A tela pode mostrar como árvore, mas **cada nó aparece uma vez** com todas as suas arestas. |
| **Dois sentidos** | **Precedentes** (para trás), **dependentes** (para frente) ou **ambos**, a partir de qualquer nó. |
| **Caminhos** | A tela lista **todos os caminhos** entre dois nós (por exemplo, da nota ao lançamento: por estoque, por título e direto) e destaca o de maior valor contribuído. |
| **Ciclo** | Se a consulta volta a um nó já visitado, **marca o ciclo** e não repete (por exemplo, estorno que refaz o lançamento). |
| **Limite** | `rastreio_profundidade_maxima` (10, provisório) vale **por caminho**; o que passa do limite aparece como «há mais». |
| **Filtro** | Por módulo, por natureza da relação (só `gera`, só `transmite`) e por período. |
| **Nó sem permissão** | Aparece como **«registro de outro módulo, sem permissão»**, sem dado, e **só o caminho que passa por ele para ali**: **os outros caminhos continuam**. |
| **Administrador** | `Acesso_Total` vê todos os nós e arestas; toda consulta fica registrada (Q280-6, sem mudança). |

## 3.3. O grafo é gravado, não lido da origem

**Mudança principal.** No 280, o «nível 1» **lia** as ligações nos campos das tabelas de origem (`campo_de_referencia`, `tabela_de_origem`) e só o resto ia para `Mov_Rastreio_Vinculo`. Com a sua correção, **isso deixa de servir**: se o registro de origem fosse apagado ou o campo mudasse, a ligação sumiria. Agora:

- **`Mov_Rastreio_Vinculo` passa a ser a única fonte do grafo.** Cada aresta é **gravada na hora** em que a ligação nasce, **na mesma transação** do dado, com **a entidade, o identificador e o rótulo das duas pontas** e o **módulo** de cada uma (para a permissão), **independente** das duas tabelas.
- **Quem grava é o motor, não o módulo.** O catálogo `Cad_Rastreio_Relacao` continua, e passa a dizer **ao motor** quais campos e tabelas geram arestas: ao gravar uma linha cujo campo de referência está catalogado, o motor grava a aresta. O módulo **não escreve vínculo à mão**, e módulo novo só é aceito com as relações no catálogo (critério do 280, mantido). Onde o dado é **calculado** (apuração que soma 300 notas, rateio), o módulo informa as arestas e o `Valor_Contribuido`.
- **Desfazer é gravar.** Se o campo de referência muda ou o registro é apagado, **grava-se uma aresta de desfazer** que aponta para a original. A aresta original **não é apagada nem editada**: o grafo **na data X** pode ser reconstituído, e o que foi apagado continua no histórico.

**`Mov_Rastreio_Vinculo` (16 campos, 4 FK; era 10 campos e 3 FK):** `ID_Vinculo`; `Operacao` {criar, desfazer}; `ID_Empresa`; `Entidade_Origem`, `ID_Origem`, `Rotulo_Origem`, `Modulo_Origem`; `Entidade_Destino`, `ID_Destino`, `Rotulo_Destino`, `Modulo_Destino`; `ID_Tipo_Relacao`; `Campo_Destino` (opcional); `Valor_Contribuido` (opcional); `ID_Vinculo_Desfeito` (opcional, a aresta que esta desfaz; substitui `ID_Vinculo_Estornado`); `ID_Evento` (o evento da trilha que criou a aresta). **Vigente** é a aresta de criar que nenhuma de desfazer aponta.

**`Cad_Rastreio_Relacao` (14 campos, sem mudança de quantidade):** só os valores de `Forma_Ligacao` mudam, de {campo_de_referencia, tabela_de_origem, vinculo_gravado} para {**campo_de_referencia**, **tabela_de_origem**, **informada_pelo_modulo**}, e a descrição passa a dizer **«como o motor descobre a aresta»**, não «onde a consulta a lê».

**Custo e volume.** Gravar cada aresta cria **muitas linhas** (uma nota com 50 itens, estoque e contabilidade pode gerar centenas). É o preço de o rastro não depender da origem. Contenção: partição por empresa e ano; descarte pela regra de guarda (seção 5); **nenhuma aresta** para tabelas técnicas (`nenhum` no parâmetro de nível).

# 4. Transmissões: envio, retorno e catálogo, independentes dos módulos

Esta seção **substitui a seção 5 do 280 e as opções A, B e C do 281**. Com a independência, a transmissão tem de ser **gravada à parte**, mas **sem criar campos de hash nos módulos** nem duplicar à mão.

## 4.1. O princípio

- **Cada envio é uma linha** (`Mov_Transmissao_Registro`) e **cada resposta, consulta de situação ou webhook é outra linha** (`Mov_Transmissao_Retorno`). **Nada é atualizado:** o envio nunca muda, e o resultado vem dos retornos, o último vale. Assim o histórico tem **todos** os envios e **todas** as respostas, mesmo que sejam 100.
- **O motor de transmissão grava as duas linhas** na mesma transação em que o módulo muda o seu estado, **a partir do conteúdo exato** (o hash sai dos bytes enviados, depois da assinatura). **Os módulos não precisam de campo novo** (cai a Q281-4): onde já existe hash ou recibo (SPED, Reinf, DCTFWeb, MIT, bancos), o motor **confere** o valor do módulo contra o que gravou e **alerta** se divergir.
- **O catálogo `Cad_Transmissao_Familia`** diz ao motor, para cada família (NF-e, NFS-e, eSocial, Reinf, DCTFWeb, SPED, MIT, bancos, FGTS, Simples e Integra Contador, DES-IF, DeRE, CBS, cooperativas…), **em que entidade e campos do módulo** estão o hash, o recibo, o envio anterior e o resultado, e **`Cad_Transmissao_Resultado_Mapa`** traduz o resultado de cada família (os 7 do banco, os 7 de DF-e, os 6 do eSocial, os 8 da Reinf) para o **resultado comum**, sem trocar o valor local.
- **A origem do conteúdo** (de que registros veio o envio) **é o grafo**: cada envio gera arestas de natureza `transmite` em `Mov_Rastreio_Vinculo`, uma por registro de origem. Por isso o envio **não** guarda lista de origens.

## 4.2. As entidades

**`Mov_Transmissao_Registro` (30 campos, 13 FK):** `ID_Transmissao`; `ID_Empresa`; `ID_Filial` (opc.); `ID_Transmissao_Familia`; `Entidade_Modulo` e `ID_Registro_Modulo` (a entidade do módulo que tem o conteúdo, **por texto, sem FK**); `Rotulo_Registro`; `Tipo_Envio` {original, retificacao, exclusao_cancelamento, substituicao, nova_tentativa}; `ID_Transmissao_Anterior` (opc., o envio que este retifica, substitui ou repete); `Numero_Recibo_Referenciado` (opc., o recibo do envio anterior, como a autoridade exige); `ID_Motivo_Retificacao` (opc.; domínio `motivo_retificacao_transmissao`) e `Motivo` (opc.); `ID_Autoridade_Fiscal` (opc.) e `Destinatario` (texto, para o banco e outros); `Servico`; `ID_Ambiente_Envio`; `Canal` {api, webservice, arquivo, portal, manual}; `Data_Hora_Envio`; `ID_Usuario` e `ID_Usuario_Em_Nome_De`; `ID_Evento` (da trilha); `Hash_Conteudo_Enviado` e `Tamanho_Bytes`; `ID_Documento_Conteudo`; `ID_Assinatura` (liga a `Mov_Assinatura`) e `ID_Certificado`; `Versao_Leiaute`; `Periodo_Referencia`; `Numero_Tentativa`; `Chave_Idempotencia`. **Imutável.**

**`Mov_Transmissao_Retorno` (11 campos, 3 FK):** `ID_Transmissao_Retorno`; `ID_Transmissao`; `Data_Hora_Retorno`; `Origem_Retorno` {resposta_imediata, consulta, webhook, arquivo_retorno, informado_manual}; `Resultado` {aguardando_processamento, aceita, aceita_com_ocorrencia, recusada, falha_de_comunicacao, expirada, duplicada}; `Resultado_Local` (o valor como a autoridade ou o módulo disse); `Codigo_Retorno`; `Descricao_Retorno`; `Numero_Recibo_Protocolo`; `ID_Documento_Retorno`; `ID_Evento`. **Imutável.** (`duplicada` vem do 250, dos bancos.)

**`Mov_Transmissao_Ocorrencia` (9 campos, 1 FK):** as mesmas do 280, agora ligadas ao **retorno** (e não ao envio): cada crítica ou rejeição de cada resposta. **O tratamento de uma recusa é um evento da trilha** (ação `tratar_ocorrencia`, com motivo), não uma coluna que se edita; a recusa está «pendente» enquanto não houver o evento, e **a correção é sempre um envio novo** (`retificacao` ou `nova_tentativa`) que aponta para o anterior (Q280-9, mantida e reforçada).

**`Cad_Transmissao_Familia` (mestre, 13 campos, 0 FK):** `Nome`, `Modulo`, `Entidade_Modulo`, `Campo_Hash`, `Campo_Recibo`, `Campo_Envio_Anterior`, `Campo_Resultado_Local`, `Campo_Conteudo` (os campos opcionais), mais identidade, versão e vigência. **`Cad_Transmissao_Resultado_Mapa` (mestre, 9 campos, 1 FK):** `Valor_Local`, `Resultado_Comum`, `Exige_Tratamento` (a recusa precisa de tratamento), mais identidade, versão, família e vigência.

**DeRE.** Sem entidade de declaração (Q198-12), o DeRE entra por esta estrutura **sem esperar o manual**: o envio do arquivo é gravado como qualquer outro, com `Entidade_Modulo` vazia.

# 5. Prazo de guarda (ajusta a Q280-10 e a Q281-2)

- **Registro transmitido** (envio, retorno e a trilha dele): segue **`Cad_Obrigacao_Guarda_Arquivo`**, 5 anos da última transmissão aceita, reiniciado a cada retificação, **suspenso em fiscalização** (`Mov_Escrituracao_Retencao_Fiscalizacao`).
- **Trilha comum e grafo:** parâmetro `auditoria_prazo_guarda_meses` (60, provisório), contado **da data do evento** e **não da existência da origem**: apagar a origem não encurta a guarda.
- **Descartar** é um ato que se registra (quem, quando, o quê, pelo quê); fiscalização em curso suspende o descarte.

# 6. O que muda, resumido

| **Item** | **280** | **282** |
|---|---|---|
| Autoria | 4 colunas em toda tabela + trilha | **Só a trilha**, com nº da alteração, rótulo e nome do autor na hora |
| Histórico | Já completo na trilha | Completo, **reconstituível a qualquer data**, inclusive de registro apagado |
| Rastreio | Lido dos campos da origem + vínculo onde faltava; «níveis» e «cadeia» | **Grafo gravado**; vários pais e filhos; caminhos; ciclo; o oculto bloqueia só o seu caminho |
| Transmissão | Um registro por envio, resultado editável | Envio **imutável** + retorno **a cada resposta** + catálogo; **independente** dos módulos |
| Campos novos nos módulos | 1 por família sem hash (281) | **Nenhum** |
| Entidades novas | 7 | **10** |

**Não mudam:** o agente automático (`Cad_Usuario` com tipo, responsável e «em nome de»), a permissão por nó e o `Acesso_Total` com consulta registrada, a cadeia de hash, os parâmetros com vigência (D-N752), os logs que já existem (`Mov_Acesso_Dado_Sensivel`, `Mov_Motor_Regra_Aplicacao_Log`) e as entidades operacionais de cada módulo.

# 7. Impacto no dicionário, se aprovado (nada aplicado)

| **Medida** | **Revisão 68** | **Se aprovado** |
|---|---|---|
| Entidades | 1.297 | **1.307** (+10) |
| Campos | 15.277 | **15.422** (+145: 141 nas novas, 3 em `Cad_Usuario`, 1 em `Cad_Perfil`) |
| FK | 3.876 | **3.911** (+35) |
| Mestres | 281 | **284** (+3: relação, família, mapa) |
| Domínios | 392 | **397** (+5, como no 280) |
| Tabelas físicas | 1.578 | **1.591** |
| Colunas de autoria | — | **0** (a convenção cai) |

Os campos novos de `Cad_Usuario` (`Tipo_Agente`, `Nome_Agente`, `ID_Usuario_Responsavel`), de `Cad_Perfil` (`Acesso_Total`) e de `Cad_Permissao.Acao` (valores novos) **são os do 280**. As contagens são **minhas**; refaço com o programa de auditoria depois de aplicar.

# 8. Limites e riscos

- **Volume.** Trilha de todo campo + toda aresta + todo envio e retorno é muito dado. É a consequência direta do que você pediu; a contenção é partição e guarda, e o nível da trilha segue **parâmetro** (`auditoria_nivel_trilha`).
- **Gravação por fora do sistema** (seção 2.3): sem gatilho no banco ou sem proibir o acesso direto, a trilha tem um buraco.
- **Dado antigo.** O ERP é novo; o que for **migrado** de outro sistema entra sem histórico anterior (a trilha começa na migração, com o evento de importação como origem).
- **O que ainda não li inteiro** (documento 281, seção 2): o 250 fora do desenho, o 252 e o 259 restantes, o 188 e o 167. Nada do que li indica que mude isto.
- **Os nomes dos domínios e das enumerações são meus** e provisórios.

# 9. Perguntas para você

**Doze perguntas, todas aprovadas com a recomendação (Q282-1 a Q282-7 em D-N766; Q282-8 a Q282-12 em D-N769).**

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q282-1 | **Retirar as quatro colunas** (Q280-1) e ler «criado» e «alterado» da trilha, com o nº da alteração, o rótulo do registro e o nome do autor na hora no evento? | **Sim.** |
| Q282-2 | **Alteração por fora do sistema.** Gatilhos no banco como segunda rede **ou** acesso direto ao banco de produção proibido por regra? | **Gatilhos no banco**, e acesso direto só por conta registrada. |
| Q282-3 | **Rastreio em grafo**, com as arestas **gravadas na hora pelo motor** (a partir do catálogo) e independentes das tabelas de origem? | **Sim.** |
| Q282-4 | **Nó sem permissão** bloqueia **só o seu caminho**, e os outros continuam? (Ajusta a Q280-5.) | **Sim.** |
| Q282-5 | **Transmissão independente**: envio imutável, um retorno por resposta, catálogo de famílias e mapa de resultados, **sem campo novo nos módulos**? Substitui a Q280-8 e as Q281-1 e Q281-4. | **Sim.** |
| Q282-6 | **Régua comum de resultado por tradução** (Q281-3) e **guarda** conforme a seção 5 (Q281-2)? | **Sim.** |
| Q282-7 | **DeRE** entra pelo envio e retorno agora, sem esperar a entidade da declaração (Q280-11)? | **Sim.** |

**As perguntas do 280 que continuam valendo** (reescritas aqui, para que **toda pergunta aberta esteja neste documento**):

| **Id** | **Pergunta** | **Recomendação** |
|---|---|---|
| Q282-8 | **Trilha de alteração** (era Q280-2). Valor anterior e novo de **todo campo de toda entidade alterável**, com exceções por parâmetro (`nenhum` só nas tabelas técnicas), e não só dos campos sensíveis? Responde a Q246-3. | **Sim, todos.** |
| Q282-9 | **Agente automático** (era Q280-3). `Cad_Usuario` com tipo (pessoa, rotina, integração, Motor, importação, portal), **responsável** pelo agente que não é pessoa, e «em nome de» no evento? | **Sim.** |
| Q282-10 | **Administrador** (era Q280-6). `Acesso_Total` vê todos os nós, todo o histórico e o dado sensível, **mas toda consulta fica registrada** em `Mov_Auditoria_Consulta`? | **Sim.** |
| Q282-11 | **Inviolabilidade** (era Q280-7). Hash de cada evento encadeado com o anterior, por empresa, com conferência periódica? | **Sim.** |
| Q282-12 | **Retorno e recusa** (era Q280-9, reescrita para o 282). A recusa fica **pendente** até alguém tratar (o tratamento é um evento da trilha, com motivo); a correção é **sempre um envio novo** que aponta para o anterior; **o envio nunca muda e cada resposta é uma linha nova**? | **Sim.** |

**Correspondência com o 280:** Q280-1 → Q282-1; Q280-2 → Q282-8; Q280-3 → Q282-9; **Q280-4 (dois níveis) → fica sem efeito, vale a Q282-3** (arestas gravadas); Q280-5 → Q282-4; Q280-6 → Q282-10; Q280-7 → Q282-11; Q280-8 → Q282-5; Q280-9 → Q282-12; Q280-10 → Q282-6; Q280-11 → Q282-7. **Das Q281, as Q281-1 e Q281-4 foram substituídas pela Q282-5, e as Q281-2 e Q281-3 estão na Q282-6.**

**Próximos números: D-N770, documento 284.**
