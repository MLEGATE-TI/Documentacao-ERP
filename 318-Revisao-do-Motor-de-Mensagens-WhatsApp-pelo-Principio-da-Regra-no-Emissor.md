# Revisão do Motor de Mensagens (WhatsApp) pelo Princípio «a Regra Fica no Emissor» — Documento 318

*Mlegate · ERP · Dicionário de dados · 11/12/2026 · versão 2*

*Versão 2 (11/12/2026): você respondeu **«Q318 - 1 a 4 seguir com as recomendações»** (D-N880). **As quatro perguntas estão aprovadas:** (1) **MS3, MS5 e a janela de 24 horas da MS11 ficam no motor** (exigência do canal); (2) **sai o campo `Contem_Dado_Sensivel`** (`Cad_Msg_Modelo`, de 16 para 15 campos); (3) **a palavra de saída vai ao módulo de privacidade, Fase 8** (FE6); (4) **o emissor calcula a hora de envio** consultando as janelas (FE5). **Não há pergunta aberta neste documento.** Falta só o «consolidar». Nada aplicado.*

*Você escreveu «as regras sempre têm que estar no emissor, e nunca no mensageiro» (D-N878) e respondeu **«sim, faça esta revisão»** e **«Q317-6 - Seguir com as orientações»** (D-N879). Este documento lê, **regra a regra**, o motor de mensagens do documento 288 (WhatsApp, motor nº 62), que **já está no dicionário (revisão 72)**, e separa o que é **técnico do canal** (fica no mensageiro) do que é **regra de negócio ou legal** (vai para o emissor). É **proposta**: **nada foi alterado**, nem no dicionário nem no documento 288. Tudo que digo é **leitura minha**; **«não achei» não quer dizer que não existe**.*

# 1. Resumo

Das **13 regras** do motor (MS1 a MS13), **8 ficam como estão** (são técnicas do canal ou cadastrais), **4 têm a decisão de negócio passando para o emissor** (MS1, MS4, MS6 e a parte de revogação da MS2) e **1 precisa só de atualização de texto** (MS13, por causa do motor próprio de e-mail, D-N870). **Nenhuma entidade muda e nenhum campo novo nasce.** O efeito no dicionário é: **texto de 5 regras e 4 descrições**, **o código de bloqueio `sem_consentimento`** deixa de existir no motor e, **1 campo sai (Q318-2, aprovada)** (`Cad_Msg_Modelo.Contem_Dado_Sensivel`, de 16 para 15 campos; **aprovado na Q318-2**). O motor **continua barrando só o que o canal não aguenta**.

A ideia central: **a regra continua existindo, só muda de lugar**. O que o motor fazia por todos os módulos, **cada emissor passa a fazer por si**, com **um serviço de apoio compartilhado** onde a regra é comum (a janela de horário, a conferência do consentimento).

# 2. O critério

O mesmo do documento 317, seção 3.1: **se a regra existisse sem o canal** («a folha não manda holerite por canal nenhum»), ela é do **emissor**; só é do **mensageiro** o que **o canal físico não aguenta** (modelo aprovado pela Meta, janela de 24 horas, tamanho, conexão, autenticação, integridade do anexo).

# 3. Regra a regra

| Regra | O que faz hoje | Lado | Por quê | Proposta |
|---|---|---|---|---|
| **MS1** consentimento | Sem consentimento vigente, a mensagem nasce `barrada` (`sem_consentimento`) | **Emissor** | Saber se há base legal para falar com aquela pessoa é regra de privacidade, não limite do WhatsApp | O **emissor confere** `Mov_Lgpd_Consentimento` **antes** de pedir (a **FE3** do 317, igual para o e-mail). O motor **só guarda** o `ID_Consentimento` que veio no pedido. Sai o código `sem_consentimento` |
| **MS2** saída da lista | O motor reconhece a palavra («PARAR»), **revoga** o consentimento e confirma | **Mista** | Receber a resposta é do canal; **revogar o consentimento e confirmar** é regra de privacidade | O motor **registra a mensagem recebida** e a entrega a quem ouve (**módulo de privacidade, Fase 8**), que **reconhece a palavra, revoga** e **pede a confirmação** ao motor como qualquer emissor. O parâmetro `msg_palavra_saida` **já tem dono Jurídico** no dicionário |
| **MS3** modelo aprovado | Mensagem iniciada pela empresa só com modelo `aprovado`; nunca texto livre | **Mensageiro** | **A Meta exige** modelo aprovado fora da janela de 24 horas (documento 288, seção 3.2): é o que **o canal não aceita** | **Fica.** O **conteúdo** do modelo (que texto, que variáveis) continua sendo escolha do emissor |
| **MS4** o que nunca vai | Modelo de folha sem anexo e sem valor; modelo sensível **não envia**; o cadastro **recusa** | **Emissor** | O WhatsApp **aguenta** um anexo ou um valor; é a **folha** que decide que holerite não sai por canal nenhum | A **folha não pede** envio de holerite nem de dado sensível por **canal nenhum** (a **FE1** do 317, agora **para todos os canais**). Saem do motor: a recusa no cadastro e o bloqueio por `Contem_Dado_Sensivel`. A resposta que você deu na Q288-2 («nada de holerite, só comunicado básico») **continua valendo**, agora **na folha** |
| **MS5** anexo | Anexo é documento do GED, com hash conferido | **Mensageiro** | Integridade do arquivo que **o motor entrega**; o boleto vem pronto do item de cobrança | **Fica** |
| **MS6** horário | Só sai dentro da janela de `Cad_Msg_Janela_Envio`; **sem janela, não sai** | **Emissor** | **Quando** falar com alguém (de noite, no fuso do país) é decisão do emissor; o WhatsApp **envia a qualquer hora** | O **emissor calcula** o momento (`Data_Agendada`) **consultando** o cadastro de janelas, que **continua** (e serve também ao e-mail); o motor **envia na hora marcada** e **não bloqueia** nem inventa horário. Sem janela cadastrada, **o emissor decide** (vale a janela geral da carga) |
| **MS7** idempotência e tentativas | Mesma chave não duplica; falha de rede repete; falha definitiva não repete | **Mensageiro** | Comportamento técnico da entrega | **Fica** |
| **MS8** aviso do provedor | Confere a assinatura, grava o evento, consulta o que ficou sem resposta | **Mensageiro** | Técnico do canal | **Fica** |
| **MS9** segredo | Token e segredo no cofre cifrado | **Mensageiro** | Segurança do canal | **Fica** |
| **MS10** histórico no título | O histórico é a consulta da mensagem pela origem | **Mensageiro** | Só consulta; não decide nada | **Fica** |
| **MS11** mensagem recebida | Serve para a palavra de saída, para abrir a janela de 24 horas e para registrar a resposta; texto bruto apagado no prazo do parâmetro | **Mensageiro** | A janela de 24 horas é **do canal**; a guarda do texto é dado do próprio motor | **Fica**; a parte da palavra de saída segue a MS2 |
| **MS12** conta da empresa | A conta do WhatsApp é da empresa, nunca do provedor | **Mensageiro** | Estrutura do canal e da troca de provedor, **não decide envio** | **Fica** |
| **MS13** canal aberto | SMS, **e-mail** ou outro canal entram depois **no mesmo motor** | **Atualizar** | O e-mail **ganhou motor próprio** (D-N870) | Texto novo: `Tipo_Canal` segue aberto para **SMS e outros**; **o e-mail não entra aqui** |

# 4. Quem passa a fazer o quê (os emissores)

| Id | Emissor | Regra | Vem da |
|---|---|---|---|
| **FE1** (ampliada) | Folha de pagamento | **Não pede** envio de holerite nem de dado sensível por **canal nenhum** (e-mail, WhatsApp); só avisos, comunicados e documentos para assinatura | MS4 e Q288-2 |
| **FE3** | Qualquer emissor | Quando a base do envio é consentimento, **confere** o `Mov_Lgpd_Consentimento` vigente **antes** de pedir | MS1 |
| **FE5** (nova) | Qualquer emissor | **Escolhe o horário** do envio consultando as janelas e passa `Data_Agendada`; avisos urgentes passam o indicador de urgência | MS6 |
| **FE6** (nova) | Módulo de privacidade (Fase 8) | **Reconhece a palavra de saída** nas mensagens recebidas, **revoga** o consentimento e **pede a confirmação** ao motor | MS2 |

**Não achei** nenhuma destas regras escritas nos documentos desses módulos hoje: entram no desenho de cada um no «consolidar».

# 5. O que muda no dicionário (se você aprovar)

| O quê | Mudança |
|---|---|
| Regras MS1, MS2, MS4, MS6 e MS13 (seção 45.1 da Fase 0) | **Texto novo**: o que o motor faz e quem faz o resto |
| `Mov_Msg_Mensagem.Codigo_Erro` e `Situacao = barrada` | O exemplo `sem_consentimento` sai; **barrada** passa a valer só para **motivo técnico** (`modelo_nao_aprovado`, `canal_inativo`, `anexo_invalido`, `fora_da_janela_de_24h_sem_modelo`) |
| `Mov_Msg_Mensagem.ID_Consentimento` | **Fica**, só registro (texto: «consentimento que o emissor usou como prova») |
| `Cad_Msg_Janela_Envio` e `Cad_Fuso_Horario_Regiao` | **Ficam**, sem campo novo; o texto diz que são **consultadas pelo emissor** e servem a todos os canais |
| `Cad_Msg_Modelo.Contem_Dado_Sensivel` | **Sai (Q318-2, aprovada)** (16 → 15 campos) |
| Descrição do motor (seção 3.1 do 288 e MO-03) | Reescrita: o motor **não confere consentimento nem horário**, o emissor sim |
| Entidades e campos novos | **Nenhum** |
| Parâmetros | **Nenhum novo**; `msg_palavra_saida` e `msg_retencao_texto_recebido_dias` ficam |

**Documentos que acompanham:** 288 e MO-03 (texto das regras), 317 (FE1 ampliada, Q317-6 respondida) e, no «consolidar», a Fase 8 (consentimento e palavra de saída) e a Folha (FE1).

# 6. Perguntas para você

| Id | Pergunta | Situação |
|---|---|---|
| **Q318-1** | **MS3, MS5 e MS11 (a janela de 24 horas)** ficam no motor porque são **exigência do canal** (a Meta)? | **Aprovada em 11/12/2026 (D-N880): seguir a recomendação** |
| **Q318-2** | **Tirar o campo `Contem_Dado_Sensivel`** do modelo de mensagem? | **Aprovada (D-N880)** |
| **Q318-3** | **Palavra de saída (MS2):** o motor entrega a mensagem recebida ao módulo de privacidade (Fase 8), que reconhece, revoga e pede a confirmação (**FE6**)? | **Aprovada (D-N880)** |
| **Q318-4** | **Janela de horário (MS6):** o emissor calcula `Data_Agendada` consultando `Cad_Msg_Janela_Envio` (a entidade fica) e o motor só envia na hora marcada (**FE5**)? | **Aprovada (D-N880)** |

**Para o contador (documento 188):** nenhuma. **Para o jurídico (Fase 8):** a base legal de cada caso (já anotada) e a FE6. **Documento 38:** nada entra.

**Como aprovar o que falta:** escrever **«consolidar»**, que aplica os documentos 315, 316, 317 e 318 na revisão 81.

# 7. Efeito se você aprovar

**Dicionário (próximo «consolidar», revisão 81):** **nenhuma entidade nova**, **nenhum campo novo**, **1 campo a menos** (`Contem_Dado_Sensivel`, Q318-2 aprovada) e **texto novo** em 5 regras e 4 descrições. Somado aos documentos 315, 316 e 317, a revisão 81 teria **8 entidades** e **até 128 campos** (os 129 do documento 317, menos o campo que sai). **Documento 38:** nada.

# 8. Limites

- Li as **regras MS1 a MS13**, as **respostas Q288-1 a Q288-18** e a **seção 45 da Fase 0**. **Não li** campo a campo o `Cad_Msg_Canal`, o `Cad_Msg_Modelo_Variavel` nem o `Mov_Msg_Status_Evento`: nenhum deles carrega regra de bloqueio, **que eu tenha visto**.
- **Não conferi** se a Meta aceita enviar mensagem de utilidade **sem consentimento registrado** no ERP: a Meta exige que o destinatário tenha aceitado (documento 288, seção 3.2), e **isso é do emissor** (FE3), mas **não há mais trava no motor**. Se o emissor errar, **a mensagem sai**. É o preço do princípio e **o motivo** da FE3 ser regra escrita de cada emissor.
- **Só revisei o motor de WhatsApp.** **Outros motores** que enviam ou transmitem (envio bancário do documento 250, transmissão de documentos fiscais, os demais do inventário do documento 246) podem ter regras no mensageiro; **não li nesta revisão**.
- A **janela de horário** tem uma entidade aplicada (`Cad_Msg_Janela_Envio`); a proposta **não a remove**, mas muda quem a consulta.
- «Mista» na MS2 é **leitura minha**: a palavra de saída poderia ficar toda no motor; pus a revogação na privacidade pelo critério da seção 2.
