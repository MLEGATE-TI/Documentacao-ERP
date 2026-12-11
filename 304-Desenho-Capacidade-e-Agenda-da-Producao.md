# Desenho da capacidade e da agenda da produção (PCP) — Documento 304 (versão 3)

*Mlegate · ERP · Dicionário de dados · 09/12/2026*

*Revisão 79 (09/12/2026): você escreveu «consolidar». **O que está neste documento foi aplicado ao dicionário na revisão 79** (documento 305; D-N849): arquivo 06, seção 16 (e a carga de parâmetros no anexo 51 do arquivo 01). O motor nº 64 entra no inventário em 65% (documento 246, versão 16). O texto abaixo é o da versão 3, sem outra mudança; onde ele diz «nada foi aplicado» ou «continua a revisão 78», leia «aplicado na revisão 79».*

*Versão 3 (09/12/2026): você escreveu «Q304-10 a 11 seguir recomendacao». **Aprovadas a Q304-10 (a máquina como recurso da agenda, CP13) e a Q304-11 (capacidade nominal só como informação da máquina).** **Agora todas as 11 perguntas deste documento estão aprovadas.** Nada foi aplicado ao dicionário (continua a revisão 78); só aplico quando você escrever «consolidar». O texto abaixo é o da versão 2, sem outra mudança.*

*Versão 2 (09/12/2026): você escreveu «Q304-1 a 9 seguir recomendacoes» e acrescentou que **sentiu falta das máquinas entrarem no schedule, porque a máquina tem que se encaixar junto com a produção**. **Tem razão.** Conferi: o desenho da versão 1 usava a **área** como unidade da agenda, e o dicionário liga uma área a **no máximo uma máquina** (arquivo 06, revisão 6, que já avisa que uma área com várias máquinas, ou uma máquina compartilhada, não cabe). Três tornos iguais viravam «capacidade simultânea 3» numa área só; a manutenção de **um** deles não aparecia na agenda do torno certo. A versão 2 põe a **máquina como recurso da agenda**: regra nova **CP13**, entidade nova `Cad_Area_Producao_Maquina`, um campo opcional de máquina no turno e na alocação, e as perguntas **Q304-10** e **Q304-11**. **Q304-1 a Q304-9: aprovadas.** Nada foi aplicado ao dicionário (continua a revisão 78); só aplico quando você escrever «consolidar».*

*Você escreveu «proximo motor». Procurei nos motores de 50% ou menos e nos de 70% e achei que o que falta neles depende de resposta sua, do contador ou de norma que não saiu. O que achei foi **um motor que não está no inventário**: a **capacidade e a agenda da produção**. O arquivo 06 o deixou fora «por decisão de escopo» (a trava de conflito de capacidade e a agenda para sugerir prazo ao CRM & Vendas), o arquivo 05 o chama de «gancho» desde a primeira revisão, e o seu levantamento original pede o contrário do que existe: capacidade nominal por máquina, rota entre máquinas equivalentes, identificação de gargalo e manutenção que se reconcilia com a produção. Este documento é uma **proposta de desenho: nada foi aplicado ao dicionário** (continua a revisão 78). As leituras são minhas e estão marcadas na seção 6.*

# 1. Resumo

1. **O que você pediu no levantamento original (histórico de decisões, seção de Produção).** (a) A máquina tem **capacidade nominal** (exemplo seu: 250 unidades por dia, 8 horas por dia, 10 toneladas), que permite **rotear a produção entre máquinas equivalentes com velocidades diferentes** e **identificar gargalos**. (b) O **PCM (manutenção industrial) não é separado do planejamento de produção**: o agendamento se reconcilia nos dois sentidos, deve **antecipar contratação de terceiros, requisição de materiais (compra automática se não houver estoque) e previsão de horas extras**, e distingue preventiva de corretiva (intervenção imediata).
2. **O que o dicionário tem hoje.** A fila de produção por filial (revisão 57); a fase com três estimativas e precedência; o recurso da fase com **capacidade por passada** (`Capacidade_Maxima_Lote` e `Tempo_Fixo_Processamento`); as **horas planejadas por recurso** (`Mov_Ordem_Producao_Fase_Alocacao`, revisão 78); o **relatório de conflito de recurso** (PJ8, que nunca trava); a manutenção do ativo (`Mov_Ativo_Manutencao` e o plano preventivo, Fase 0) ligada à área (`Cad_Area_Producao.ID_Ativo_Imobilizado`).
3. **O que falta, em quatro pontos.** (a) **Não existe a capacidade do recurso no tempo**: o PJ8 compara a carga com «a capacidade do dia (PJ2)», que é o **expediente único do projeto** (8 horas, segunda a sexta), igual para toda máquina; uma máquina de dois turnos, uma que para aos sábados ou três máquinas iguais na mesma área **não cabem**. (b) **Não existe parada** (manutenção, quebra, hora extra, feriado trabalhado) que a agenda enxergue. (c) **Não existe equivalência** entre máquinas. (d) **Ninguém calcula** a primeira data viável para o CRM & Vendas, que continua digitando a data. (e) **A máquina individual não entra na agenda** (versão 2): a unidade é a área, ligada a uma única máquina; uma área com várias máquinas, ou uma máquina compartilhada entre áreas, não cabe, e a manutenção de uma máquina não aparece na agenda **dela**.
4. **Proposta.** Um **motor de capacidade e agenda**, com **13 regras (CP1 a CP13)**, **4 entidades novas (45 campos)**, **1 campo opcional** na alocação da fase (revisão 78) e **3 parâmetros**. A **agenda continua sendo cálculo sob demanda, nunca dado guardado** (é o princípio do dicionário), e **nunca trava** (é a decisão do arquivo 06 e do PJ8). Só a alocação ganha um campo opcional; nenhuma outra entidade existente muda.
5. **Efeito no inventário (estimativa minha).** O motor **não consta** nos 63 do documento 246. Hoje valeria cerca de **25%** (D 30 / R 20: existem a fila, a alocação e o relatório do PJ8); com a proposta aplicada, cerca de **65%** (a máquina como recurso da versão 2 **não muda** a estimativa: é estrutura que eu já contava na régua). Não altero a contagem do inventário enquanto você não aprovar; se aprovar, entra como **nº 64**.

# 2. O que o dicionário já tem (conferido)

| Peça | Onde | O que faz | Limite para este desenho |
|---|---|---|---|
| Fila de produção | `Mov_Ordem_Producao_Fila` (revisão 57; documento 251) | Uma fila por filial; posição 1 é a próxima; a troca de posição recalcula o empenho | Diz **a ordem**, não **quando** nem **em qual máquina** |
| Recurso da fase | `Cad_Estrutura_Producao_Fase_Recurso` | Áreas necessárias à fase; capacidade máxima por passada e tempo fixo da passada | É propriedade da **estrutura**; não diz **quantas horas por dia** a área trabalha |
| Horas planejadas | `Mov_Ordem_Producao_Fase_Alocacao` (revisão 78) | Horas planejadas da área ou da pessoa na fase | Só existe quando alguém preenche |
| Conflito de recurso | PJ8 (revisão 78) | Relatório: soma de horas por recurso e dia acima da capacidade; nunca trava | A «capacidade do dia» é o **expediente único** do PJ2 |
| Base de tempo da fase | `Mov_Ordem_Producao_Fase.Base_Tempo` (`corrido` ou `util`) | `corrido` 24 horas; `util` expediente único | O próprio documento 300 registrou: **turno por área não existe** e «vira pergunta se a produção precisar» |
| Manutenção | `Mov_Ativo_Manutencao` (evento, com **data** apenas) e o plano preventivo com intervalo, em `Cad_Ativo_Imobilizado` | Registra a manutenção feita; o plano diz **quando vence a próxima** | Não há **janela de parada** (início e fim) nem ligação com a agenda |
| Área e máquina | `Cad_Area_Producao.ID_Ativo_Imobilizado` (arquivo 06, revisão 6) e `Cad_Ativo_Imobilizado` com plano de manutenção (Fase 0) | A área aponta para **no máximo um** ativo; o plano preventivo é **por ativo** | **Não cobre** área com várias máquinas nem máquina compartilhada (o próprio arquivo 06 avisa); sem máquina individual na agenda (CP13) |
| Prioridade | Q251-1 a Q251-7 (D-N661) | Venda, produção e demais; dentro da produção, a posição na fila | — |
| Feriado | `Cad_Feriado` | Dia não útil por abrangência, estado e município | — |
| Prazo ao cliente | `Mov_Cotacao_Venda_Item_Entrega_Programada` e o item do pedido | Data de entrega digitada | «Gancho» desde a revisão 1 do arquivo 05: **ninguém sugere a data** |

# 3. Regras propostas (CP1 a CP13)

| Regra | Texto |
|---|---|
| **CP1 (capacidade do dia, derivada)** | A capacidade de uma área num dia = **horas dos turnos** vigentes para o dia da semana, **menos as paradas**, **mais as horas extras** cadastradas, **vezes a capacidade simultânea** (quantas fases a área roda ao mesmo tempo) **vezes a eficiência** (por cento das horas realmente produtivas). Dia de `Cad_Feriado` da filial **zera**, salvo exceção `feriado_trabalhado`. **Nunca guardada**: calculada na hora. **Com máquinas cadastradas na área (CP13), o cálculo é por máquina e a capacidade da área é a soma das máquinas.** |
| **CP2 (área sem turno)** | Área **sem turno cadastrado** usa o expediente padrão dos parâmetros `projeto_*` (o do PJ2), **com aviso «sem turno»**. O PJ8 continua funcionando como está. Parâmetro `capacidade_area_sem_turno` (`usa_expediente` ou `sem_capacidade`; inicial `usa_expediente`). |
| **CP3 (carga)** | A carga de uma área num dia = as horas das fases programadas nela: **`Horas_Planejadas`** quando existe alocação; senão a **duração esperada** da fase (PJ1) para cada área do recurso da fase. A programação segue a **prioridade** (venda, produção, demais) e, dentro da produção, a **posição na fila** (D-N661). |
| **CP4 (ocupação e alerta)** | Ocupação = carga ÷ capacidade. Acima de `capacidade_alerta_ocupacao_percentual` (inicial 90) a área (e cada máquina) aparece em alerta; **acima de 100%** é **conflito**. **Relatório, nunca trava** (arquivo 06 e PJ8). |
| **CP5 (gargalo)** | **Gargalo** da ordem ou do pedido = a área de **maior ocupação** entre as que sustentam o caminho das fases dele no horizonte. Derivado. |
| **CP6 (rota alternativa)** | Com ocupação acima de 100% numa área, a tela **sugere** deslocar a fase para uma área **equivalente** (`Cad_Recurso_Equivalente`), com a duração **dividida pelo fator de velocidade** (0,8 = 20% mais lenta). **O usuário decide**; o ERP **nunca troca sozinho**. **Primeiro entre as máquinas da mesma área (CP13), depois entre áreas.** |
| **CP7 (manutenção reconcilia)** | A **próxima preventiva** do ativo da área (data do plano, `Cad_Ativo_Imobilizado`) aparece **como parada proposta** na agenda **da máquina** (CP13; da área, se ela não tem máquina cadastrada). O usuário vê o conflito com a produção e **decide nos dois sentidos**: mover a manutenção ou mover a produção (é o que você pediu). A parada confirmada vira uma linha de `Cad_Area_Producao_Excecao` (`parada_manutencao`). **Corretiva** é imediata: o usuário registra `parada_corretiva` com fim estimado e o ERP **recalcula as datas** das fases afetadas. |
| **CP8 (primeira data viável)** | Para o item de pedido ou de cotação com produção, o ERP percorre a fila na ordem, **aloca as fases na capacidade livre** (à frente, só para esta estimativa) e **sugere** a data de término. A sugestão aparece na tela do pedido; **só vira dado quando o usuário confirma**, gravada no **campo de data da entrega programada que já existe**. **Sem entidade nova.** |
| **CP9 (hora extra prevista)** | A carga que passa da capacidade normal e cabe numa exceção `hora_extra` cadastrada é **hora extra prevista**; a que passa e **não tem** exceção aparece como **«necessária e não autorizada»**. O custo estimado usa `Custo_Hora_Planejado` (opcional, digitado). **Informativo**: não cria apontamento nem lançamento na folha. |
| **CP10 (terceirizar e comprar antes)** | Quando a área está acima de 100% no horizonte, a tela **sugere** terceirizar a fase (se a estrutura admite) ou **adiantar a requisição de material**. **Só sugestão**; a ligação com a sugestão de reposição do estoque (`Mov_Estoque_Sugestao`) é a **Q304-8**. |
| **CP11 (nada guardado, nada trava)** | A agenda **não é gravada**: o que é dado é o **turno**, a **exceção** e a **equivalência**. A agenda sai do cálculo. A única gravação é a data confirmada no CP8. |
| **CP12 (horizonte)** | O cálculo vai até `capacidade_horizonte_dias` (inicial 90) a partir de hoje; fase além do horizonte aparece como «fora do horizonte». |
| **CP13 (máquina na agenda, nova na versão 2)** | **(a) A máquina é recurso da agenda.** Cada máquina cadastrada em `Cad_Area_Producao_Maquina` (área × ativo, com vigência) tem a **sua própria agenda de dias**: horas dos turnos **da máquina** (se não tiver turno próprio, os da área), menos as paradas **da máquina**, mais as extras, vezes a simultaneidade e a eficiência da máquina. A **capacidade da área** é a **soma das máquinas ativas**. Área **sem máquina cadastrada** continua sendo a unidade, como nas regras CP1 a CP12. **(b) Produção e manutenção na mesma grade.** A fase **ocupa a máquina** no mesmo eixo de tempo em que ficam a **preventiva** do plano do ativo (bloco proposto), a **corretiva** (bloco imediato) e as demais paradas: o conflito aparece na **mesma tela**, e o usuário decide nos dois sentidos (CP7). **(c) Qual máquina faz a fase.** Se a alocação da fase tem a máquina **fixada** (campo novo opcional), vale essa. Senão o cálculo **escolhe**, entre as máquinas ativas da área, a que **termina a fase mais cedo**, com a duração **dividida pelo `Fator_Velocidade`** da máquina; é **sugestão de tela**, nada gravado; o usuário pode **fixar** outra, e só a fixação é gravada. **(d) Máquina compartilhada** por mais de uma área tem **uma agenda só**: a hora que uma área usa **sai** da outra (uma hora de máquina não conta duas vezes). **(e) Equivalência.** As máquinas da **mesma área** já são alternativas entre si (pelo fator de velocidade); `Cad_Recurso_Equivalente` continua só para **áreas diferentes**. **(f) Capacidade nominal** (quantidade por período, como no seu exemplo: 250 unidades por dia) é **informação do cadastro da máquina** e entra no desempate do gargalo; **não calcula a duração da fase** (Q304-11). **(g) Nunca trava, nada guardado** além da fixação da máquina e dos cadastros. |

# 4. Estrutura proposta

**4 entidades novas, 45 campos; 1 campo opcional em `Mov_Ordem_Producao_Fase_Alocacao`; 3 parâmetros.** Nenhuma outra entidade existente muda.

## 4.1 `Cad_Area_Producao_Turno` (mestre, com vigência; 13 campos)

O turno de uma área **ou de uma máquina**, por dia da semana. Um recurso de dois turnos tem **duas linhas** por dia.

| Campo | Tipo lógico | Descrição |
|---|---|---|
| `ID_Turno` | identificador | — |
| `ID_Turno_Versao` | identificador da versão | Padrão de mestre da Fase 0, seção 2 |
| `ID_Area_Producao` | referência (`Cad_Area_Producao`) — identidade | A área |
| `ID_Ativo_Imobilizado` | referência (`Cad_Ativo_Imobilizado`), opcional (**novo na versão 2**) | A **máquina** do turno; vazio = turno da **área** (vale para as máquinas que não têm turno próprio) |
| `Dia_Semana` | enumeração {segunda, terca, quarta, quinta, sexta, sabado, domingo} — identidade | — |
| `Hora_Inicio` | hora — identidade | Início do turno |
| `Hora_Fim` | hora | Fim do turno; se menor que o início, o turno **passa da meia-noite** (leitura minha, seção 6) |
| `Capacidade_Simultanea` | número | Quantas fases a área roda ao mesmo tempo (padrão 1). **Só vale para área sem máquina cadastrada**; com máquinas, a simultaneidade é a de cada máquina (4.4) |
| `Eficiencia_Percentual` | número | Por cento das horas realmente produtivas (padrão 100; setup, parada pequena) |
| `Descricao` | texto, opcional | «Turno da manhã» |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Padrão da Fase 0, seção 2 |

## 4.2 `Cad_Area_Producao_Excecao` (sem vigência; 10 campos)

Parada ou capacidade extra num intervalo.

| Campo | Tipo lógico | Descrição |
|---|---|---|
| `ID_Excecao` | identificador | — |
| `ID_Area_Producao` | referência (`Cad_Area_Producao`) | A área |
| `Tipo_Excecao` | enumeração {parada_programada, parada_manutencao, parada_corretiva, hora_extra, dia_extra, feriado_trabalhado} | `parada_*` tira capacidade; os outros acrescentam |
| `Data_Hora_Inicio` | data/hora | — |
| `Data_Hora_Fim` | data/hora | Na corretiva, o **fim estimado**, que o usuário atualiza |
| `Capacidade_Simultanea` | número, opcional | Nas exceções que acrescentam, quantas fases a mais |
| `ID_Ativo` | referência (`Cad_Ativo_Imobilizado`), opcional | A **máquina**: preenchido, a parada ou a capacidade extra vale **só para ela**; vazio, vale para a **área toda** |
| `Motivo` | texto, opcional | — |
| `ID_Usuario` | referência (`Cad_Usuario`) | Quem registrou |
| `Data_Hora_Registro` | data/hora | Quando |

## 4.3 `Cad_Recurso_Equivalente` (sem vigência; 7 campos)

| Campo | Tipo lógico | Descrição |
|---|---|---|
| `ID_Recurso_Equivalente` | identificador | — |
| `ID_Area_Producao` | referência (`Cad_Area_Producao`) | A área que a fase pede |
| `ID_Area_Alternativa` | referência (`Cad_Area_Producao`) | A que pode fazer o mesmo |
| `Fator_Velocidade` | número | 1 = igual; 0,8 = 20% mais lenta; 1,25 = 25% mais rápida |
| `Prioridade` | número | Ordem de preferência quando há mais de uma alternativa |
| `Ativa` | booleano | — |
| `Observacao` | texto, opcional | — |


## 4.4 `Cad_Area_Producao_Maquina` (mestre, com vigência; 15 campos; nova na versão 2)

A **máquina** (um ativo) que trabalha numa área. É o vínculo **N:N** que a revisão 6 do arquivo 06 previa como extensão futura: uma área com várias máquinas e uma máquina que atende mais de uma área. **`Cad_Area_Producao.ID_Ativo_Imobilizado` não é alterado** (continua valendo para custeio); este cadastro só serve à agenda.

| Campo | Tipo lógico | Descrição |
|---|---|---|
| `ID_Area_Maquina` | identificador | — |
| `ID_Area_Maquina_Versao` | identificador da versão | Padrão de mestre da Fase 0, seção 2 |
| `ID_Area_Producao` | referência (`Cad_Area_Producao`) — identidade | A área |
| `ID_Ativo_Imobilizado` | referência (`Cad_Ativo_Imobilizado`) — identidade | A máquina |
| `Fator_Velocidade` | número | 1 = padrão da área; 0,8 = 20% mais lenta. A duração da fase naquela máquina é a duração esperada **dividida** por este fator |
| `Capacidade_Simultanea` | número | Quantas fases a máquina roda ao mesmo tempo (padrão 1; um forno de lote pode rodar mais) |
| `Eficiencia_Percentual` | número, opcional | Por cento das horas realmente produtivas; vazio = 100 |
| `Capacidade_Nominal` | número, opcional | Informativa (seu exemplo: 250 unidades por dia, 10 toneladas) |
| `ID_Unidade_Medida` | referência (`Cad_Unidade_Medida`), opcional | A unidade da capacidade nominal |
| `Periodo_Capacidade` | enumeração {hora, turno, dia}, opcional | O período da capacidade nominal |
| `Ativa` | booleano | — |
| `Observacao` | texto, opcional | — |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Padrão da Fase 0, seção 2 |

**Campo novo em entidade existente (1):** `Mov_Ordem_Producao_Fase_Alocacao.ID_Ativo_Imobilizado` (referência a `Cad_Ativo_Imobilizado`, **opcional**): a **máquina fixada** para a fase. Só vale junto com `ID_Area_Producao`; a máquina precisa pertencer à área em `Cad_Area_Producao_Maquina`.

## 4.5 Parâmetros com vigência (valores iniciais provisórios, meus)

`capacidade_horizonte_dias` = 90; `capacidade_alerta_ocupacao_percentual` = 90; `capacidade_area_sem_turno` = `usa_expediente`.

## 4.6 O que fica de fora

**Trava** de conflito (decisão do arquivo 06, mantida); **programação automática** que grave datas nas fases sem o usuário confirmar; **nivelamento e compressão** de recursos do projeto (ficaram fora do documento 300); **calendário por pessoa** (turno de colaborador é da Folha & RH); **tempo de preparação (setup) entre produtos diferentes na mesma máquina** (só a eficiência o cobre); **máquina e ferramental ou molde exigidos ao mesmo tempo** pela fase; **apontamento do tempo realizado por máquina** (o apontamento de horas é por área); **apontamento de horas extras** na folha; **otimização** (sequenciamento que minimiza atraso) — o desenho só **calcula e sugere**.

# 5. Como isso se liga ao que já existe

1. **PJ8** passa a comparar a carga com a **capacidade do CP1** em vez do expediente único; área sem turno cai no CP2 e **o resultado não muda**.
2. **Base de tempo** `corrido` e `util` continuam como estão (PJ2); a agenda do CP1 serve à **área**, e a base da fase continua dizendo como a **duração** corre.
3. **Fila** (revisão 57) dá a **ordem**; o CP3 a usa. Nada muda na reordenação.
4. **Estoque proativo** (revisão 57): a sugestão de reposição hoje parte da OP aberta; a **Q304-8** pergunta se passa a usar a **data programada da fase**.
5. **CRM & Vendas**: a data da entrega programada continua digitada; o CP8 só **sugere**.
6. **Máquina e manutenção (versão 2)**: o plano de manutenção continua **por ativo** (Fase 0); o CP7 e o CP13 o lêem como bloco na agenda **da máquina**. `Mov_Ativo_Manutencao` e o custeio não mudam.
7. **Custeio de área**: `Cad_Area_Producao.ID_Ativo_Imobilizado` e o apontamento de horas por área **não mudam**.

# 6. Minhas leituras e o que não conferi

1. **A lista do que existe** vem de arquivos 05, 06 e 01 e dos documentos 251 e 300; **não li** a Expedição para ver se ela tem agenda de saída que concorra com esta.
2. **Fonte da carga (CP3).** Confirmei que `Mov_Ordem_Producao_Fase` **não tem área própria**: o recurso vem da estrutura (`Cad_Estrutura_Producao_Fase_Recurso`) ou da alocação da revisão 78. Para a fase de ordem **personalizada** (sem estrutura), **só a alocação** dá a área; sem ela a fase **não entra na carga** (leitura minha).
3. **Manutenção.** Confirmei que `Mov_Ativo_Manutencao` guarda só a **data** do evento e que o plano preventivo tem intervalo; **não li** como o plano calcula o vencimento (por km, horas ou dias, como diz o arquivo 06) a ponto de saber se o vencimento por **horas de uso** pode ser projetado em **data**. Para vencimento por uso, o CP7 depende de uma estimativa de uso diário, **que não desenhei**.
4. **Turno que passa da meia-noite** (`Hora_Fim` menor que `Hora_Inicio`) é leitura minha.
5. **Terceirização da fase.** O levantamento diz que a fase pode ser terceirizada; **não conferi** qual campo da fase ou da estrutura marca isso. O CP10 fica só como sugestão por isso.
6. **Prazo de entrega no CRM.** Conferi que existe a entrega programada com data digitada; **não conferi** o nome exato do campo no item do pedido (o arquivo 05 menciona o campo único antigo `Prazo_Entrega_Estimado_Dias`, que a entrega programada substituiu).
7. **Valores iniciais** (90 dias, 90% de alerta) e as **estimativas** de 25% e 65% são **notas minhas**, a rever.
8. **Não li nenhuma fonte externa de PCP** (PMBOK, MRP II, teoria das restrições): o desenho parte **só dos seus textos e do dicionário**.
9. **«Entrada no schedule das máquinas» (versão 2).** Li como: a **máquina** passa a **ocupar o seu lugar na agenda**, no mesmo eixo de tempo da produção e da manutenção. Se você quis dizer outra coisa (por exemplo, o **apontamento do tempo realizado** de cada máquina, ou o **cadastro** das máquinas), me diga.
10. **Máquina compartilhada por duas áreas:** li como **uma agenda só** (a hora usada por uma sai da outra). Se na Mlegate a mesma máquina tem **capacidade própria em cada área**, a regra muda.
11. **Quais ativos são máquina de produção.** Pelo cadastro de ativos, **qualquer ativo imobilizado** pode ser ligado a uma área; **não conferi** se a classe do ativo distingue máquina de produção de outros bens.
12. **Área com máquinas e turno da área.** Quando a área tem máquinas, a simultaneidade e a eficiência do **turno da área** deixam de valer; valem as da máquina. É leitura minha para não contar duas vezes.

# 7. Perguntas

| Nº | Pergunta | Recomendação | Resposta |
|---|---|---|---|
| **Q304-1** | Criar o **motor de capacidade e agenda da produção** como motor próprio (nº 64 do inventário), mantendo **«nunca trava»** e **«agenda não é gravada»**? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-2** | Criar o **turno por área** (`Cad_Area_Producao_Turno`, com vigência, 12 campos)? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-3** | Criar a **exceção de capacidade** (`Cad_Area_Producao_Excecao`: paradas, hora extra, dia extra, feriado trabalhado; 10 campos)? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-4** | Criar a **equivalência entre máquinas** com **fator de velocidade** (`Cad_Recurso_Equivalente`, 7 campos)? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-5** | A **preventiva do plano** aparece como **parada proposta** e você decide nos **dois sentidos** (mover a manutenção ou a produção)? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-6** | **Prazo sugerido ao CRM** por cálculo sob demanda, gravado **só quando o usuário confirma**, no campo de data que já existe? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-7** | **Hora extra prevista** como relatório (carga acima da capacidade normal, com custo pelo `Custo_Hora_Planejado`), sem lançar na folha? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-8** | **Terceirização e compra antecipadas** só como **sugestão de tela** agora, e a sugestão de reposição do estoque passar a usar a **data programada da fase**? | **Sim** à sugestão; a mudança no estoque **só depois de eu conferir** `Mov_Estoque_Sugestao`. | **Aprovada** (seguir a recomendação). |
| **Q304-9** | Área **sem turno** usa o **expediente padrão** do projeto, com aviso? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q304-10** | **A máquina como recurso da agenda** (CP13): criar `Cad_Area_Producao_Maquina` (15 campos, com vigência), o campo opcional de máquina no turno e na alocação da fase, a agenda **por máquina** quando a área tem máquinas cadastradas, a preventiva e a corretiva **na agenda da máquina** e a máquina compartilhada com **agenda única**? | **Sim.** Resolve o limite que a revisão 6 do arquivo 06 já anotava e põe a máquina junto com a produção. | **Aprovada** (seguir a recomendação). |
| **Q304-11** | A **capacidade nominal** (quantidade por período, como 250 unidades por dia) fica **só como informação** do cadastro da máquina, **sem** calcular a duração da fase? | **Sim**, por ora. Calcular a duração pela quantidade exige ver antes como a fase estima o tempo (três estimativas e capacidade por passada). | **Aprovada** (seguir a recomendação). |

# 8. Efeito no inventário

Se você aprovar, entrariam na próxima consolidação **4 entidades e 45 campos**, **1 campo opcional** em entidade existente e 3 parâmetros (cerca de 1.347 entidades e 15.889 campos, sobre os 1.343 e 15.843 da revisão 78; conta minha, a medir pelo programa de auditoria na consolidação). Os 15 campos da máquina e o campo do turno (13 em vez de 12) são **os que a versão 2 acrescentou**; se a Q304-10 não for aprovada, voltam as **3 entidades e 29 campos** da versão 1. O motor **entra no inventário como nº 64**, em cerca de **65%** (D 80 / R 50, sem carga; notas minhas). Até lá, **a contagem de 63 não muda**.
