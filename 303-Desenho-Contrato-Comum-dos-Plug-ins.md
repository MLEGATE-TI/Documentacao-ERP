# Desenho do contrato comum dos plug-ins (motor nº 13) — Documento 303 (versão 2)

*Mlegate · ERP · Dicionário de dados · 09/12/2026*

*Revisão 79 (09/12/2026): você escreveu «consolidar». **O que está neste documento foi aplicado ao dicionário na revisão 79** (documento 305; D-N849): arquivo 01, anexo 50 (e a carga de parâmetros no anexo 51). O motor nº 13 passa de 65% para 75% no documento 246 (versão 16). O texto abaixo é o da versão 2, sem outra mudança; onde ele diz «nada foi aplicado», leia «aplicado na revisão 79».*

*Versão 2 (09/12/2026): você escreveu «Q303-1 a 10 seguir com as recomendacoes». **Este documento tem sete perguntas (Q303-1 a Q303-7); não existem Q303-8 a Q303-10.** Li como **as sete aprovadas, com a recomendação de cada uma**. Se você tinha outras três perguntas em mente, me diga quais. **Nada foi aplicado ao dicionário** (continua a revisão 78); só aplico quando você escrever «consolidar».*

*Você escreveu «proximo motor». Dos motores de 50% ou menos, o nº 37 espera as suas respostas (Q302), e o nº 40 tem o desenho aplicado desde a revisão 27: o que falta nele depende de norma que ainda não saiu e do contador. Sobrou o **nº 13, plug-ins e camada de integração** (65%). Este documento é uma **proposta de desenho: nada foi aplicado ao dicionário** (continua a revisão 78). A parte da camada de **banco de dados** (D-12) continua sendo decisão sua e **não está aqui**; o que desenho é o lado do dicionário: o que todo plug-in de integração externa tem de cumprir. As leituras são minhas e estão marcadas na seção 6.*

# 1. Resumo

1. **O dicionário já tem oito famílias de integração externa e um serviço comum, o cofre.** Cada família foi desenhada no seu tempo, com a sua própria tabela de registro e a sua própria trilha: documentos fiscais, banco, mensagens, pagamento de loja, Integra Contador, transmissão de obrigações, consulta cadastral externa e carga de tabela oficial.
2. **Os traços comuns já existem, mas repetidos.** Idempotência, tentativas com espera crescente, segredo no cofre e trilha da chamada aparecem em quase todas as famílias, cada uma com o seu campo e o seu texto.
3. **Achei três buracos.** (a) O **histórico de disponibilidade** só existe para os documentos fiscais (`Mov_Dfe_Status_Servico`); banco, mensagens e loja não têm. (b) A **consulta cadastral externa** e a **carga de tabela oficial** dizem «plugin» no texto, mas **não têm registro de plug-in**: a fonte é um valor de enumeração ou um texto. (c) **Não há regra de pausa**: quando um provedor cai, cada família faz o seu jeito, e **ninguém vê num lugar só** o que está fora do ar.
4. **Proposta, em ordem de peso.** Um **contrato comum** em doze regras (PI1 a PI12), que as famílias já aplicam em parte e passam a aplicar todas; **2 entidades novas** (`Cad_Fonte_Externa` e `Mov_Plugin_Saude`, 26 campos), **2 campos opcionais** em entidades existentes, **1 domínio aberto** (`familia_plugin`) e **4 parâmetros**. **Nenhuma entidade existente é trocada nem renomeada**: o que já está aplicado e no DDL fica como está.
5. **Efeito no inventário (estimativa minha).** O nº 13 passaria de 65% para cerca de **75%** (D 85 / R 65). Não chega mais alto porque a parte principal do motor, a camada de acesso ao banco de dados, depende da D-12.

# 2. O que o dicionário já tem

A tabela mostra só o que **encontrei escrito** no dicionário; «não achei» não quer dizer que não exista em outro lugar que eu não li (seção 6).

| Família | Registro do plug-in | Idempotência | Tentativas com espera | Limite de taxa | Aviso de entrada (webhook) | Disponibilidade | Trilha da chamada | Cofre |
|---|---|---|---|---|---|---|---|---|
| Documentos fiscais | `Cad_Dfe_Driver` e `Cad_Autoridade_Fiscal` | sim (`Mov_Dfe_Tarefa`) | sim (`Proxima_Execucao`, espera crescente; estado `represada`) | sim (intervalo mínimo de consulta) | não se aplica | **sim** (`Mov_Dfe_Status_Servico`: operação, instável, paralisado) | sim (`Mov_Dfe_Transmissao`) | sim (credencial) |
| Banco | `Cad_Banco_Driver` e `Cad_Banco_Driver_Capacidade` | sim (`Mov_Banco_Mensagem`) | sim, na trilha | sim (`Intervalo_Minimo_Entre_Chamadas_Segundos`) | sim (`Retorno_Por`) | só a **janela cadastrada** (`Indisponivel_De` e `_Ate`); não grava o que aconteceu | sim (`Mov_Banco_Mensagem`) | sim (canal da conta) |
| Mensagens | `Cad_Msg_Canal` (domínio `provedor_mensagem`) | sim (MS7) | sim (parâmetro `msg_max_tentativas`) | não achei | sim, com assinatura conferida (MS8) | só a qualidade do número | sim (`Mov_Msg_Mensagem`, `Mov_Msg_Status_Evento`) | sim (MS9) |
| Pagamento de loja | domínio `provedor_pagamento_loja` | sim (PL3) | não conferi | não conferi | não conferi | não achei | sim | não conferi |
| Integra Contador | `Cad_Integra_Contador_Configuracao` e `_Servico` | não achei | sim (`Tentativa`; no limite vira `aguardando_manual`) | não achei | não se aplica | motivo `fora_do_ar` no canal manual | sim (`Mov_Integra_Contador_Chamada`) | sim |
| Transmissão de obrigações | `Cad_Transmissao_Familia` | não achei | uma linha por tentativa | não achei | não se aplica | não achei | sim, imutável (`Mov_Transmissao_Registro`, `_Retorno`, `_Ocorrencia`) | não se aplica |
| Consulta cadastral externa | **nenhum** (`Fonte` é enumeração) | não achei | não achei | não achei | não se aplica | não achei | sim (`Mov_Consulta_Cadastro_Externo`) | **não** |
| Carga de tabela oficial | `Cad_Tabela_Oficial` (catálogo; «plugin» só no texto) | não se aplica | não achei | não achei | não se aplica | não achei | sim (`Mov_Carga_Tabela_Oficial`) | não |

Três peças já são **comuns** e ficam como estão: o **cofre** (`Cad_Cofre_Segredo`, revisão 70), a **área de inconsistências** (`Mov_Processo_Inconsistencia`, revisão 25: erro e pendência de qualquer processo que roda sozinho) e a **trilha de auditoria** (revisões 69 e 70).

# 3. O que falta

**Buraco 1: ninguém grava a disponibilidade fora dos documentos fiscais.** O banco sabe a janela em que a API sai do ar (cadastrada), mas não registra que **hoje** ela caiu às 14h. As mensagens e a loja não registram nada. Sem esse histórico, o ERP não distingue «o banco está fora» de «o meu pedido está errado», e não tem base para pausar.

**Buraco 2: duas famílias sem registro de plug-in.** A consulta cadastral (CNPJ, CEP, contribuinte do ICMS, GTIN) e a carga de tabela oficial **mudam de fonte com frequência** (a página da Receita muda; o Portal do SPED muda), e o texto do dicionário diz que isso é «plugin». Hoje a fonte é um valor fixo de enumeração (`Fonte`) ou um texto (`Fonte_Oficial`, `Familia_Fonte`): trocar de fonte é **alterar o dicionário ou o código**, o contrário do princípio framework e plug-in que você definiu (entrar numa fonte nova é linha nova, não código novo).

**Buraco 3: não há regra de pausa nem painel único.** Quando um provedor cai, o que acontece depende da família: a fila fiscal fica `represada`, o Integra Contador cai no canal manual, o banco espera a janela. Não existe uma regra comum de **quantas falhas seguidas pausam o plug-in**, nem um lugar em que o usuário veja **todos** os plug-ins fora do ar.

# 4. Regras propostas (PI1 a PI12)

As regras PI1 a PI12 são o **contrato**: toda família, atual ou futura, cumpre as doze. Onde a família já cumpre, a regra só a nomeia.

| Regra | Texto |
|---|---|
| **PI1 (família e registro)** | Toda integração externa pertence a uma **família** do domínio aberto `familia_plugin` e tem **registro** com código, versão e vigência. Trocar a versão é **versão nova do registro**, nunca mudança de código dos módulos (como já é no `Cad_Dfe_Driver` e no `Cad_Banco_Driver`). Família nova (SMS, e-mail, outro) é **valor novo do domínio**, sem entidade nova (como a MS13). |
| **PI2 (segredo)** | O registro **nunca** guarda segredo: só a referência ao `Cad_Cofre_Segredo`. Cada uso gera o evento `usar_segredo`, sem o valor (revisão 70). |
| **PI3 (idempotência)** | Toda operação com efeito fora do ERP leva uma `Chave_Idempotencia` **única**, criada pelo ERP quando o provedor não dá uma. Repetir o pedido devolve o existente. |
| **PI4 (tentativas)** | Falha de rede repete com **espera crescente** até um teto em parâmetro; falha **definitiva** (recusa do provedor) **não repete**. |
| **PI5 (limite de taxa)** | O plug-in respeita o intervalo mínimo entre chamadas do canal e **nunca dispara em rajada**; o valor é dado do registro ou da capacidade, não do código. |
| **PI6 (aviso de entrada)** | O aviso do provedor (webhook) chega por endereço fixo do ERP; o motor **confere a assinatura com o segredo do cofre** e **grava o evento mesmo se a conferência falhar** (`Assinatura_Valida` falso, sem efeito). Quando o provedor não reenvia, o motor **consulta** o que ficou sem resposta (como na MS8). |
| **PI7 (saúde)** | Cada falha de chamada, cada consulta de status e cada aviso de indisponibilidade grava uma linha em `Mov_Plugin_Saude`. `plugin_falhas_para_instavel` falhas seguidas marcam o plug-in **instável**; `plugin_falhas_para_pausar` marcam **paralisado** e acionam a pausa (PI8). A **janela cadastrada** do banco (`Indisponivel_De` e `_Ate`) entra como `janela_cadastrada` e **não conta como falha**. |
| **PI8 (pausa)** | Plug-in paralisado **não recebe chamadas** por `plugin_pausa_minutos`; os pedidos **ficam na fila** (como o estado `represada` dos documentos fiscais) e **nada se perde**. Passada a pausa, o ERP faz **uma sondagem**: se responder, volta a `operacao` e a fila anda na ordem, respeitando a idempotência; se não, nova pausa. |
| **PI9 (erro vira inconsistência)** | Falha definitiva ou pausa que passa de um limite abre uma linha em `Mov_Processo_Inconsistencia`, com o plug-in no texto, para o usuário tratar (revisão 25). **Onde existe canal manual** (o portal do Integra Contador, o upload do arquivo ao banco), a inconsistência **oferece o canal manual**. |
| **PI10 (trilha sem segredo)** | A trilha da chamada guarda o que foi enviado e recebido **sem segredo** (cabeçalho de autorização e token mascarados); o corpo vai ao GED. O prazo de guarda segue a regra de cada família (a transmissão de obrigações segue `Cad_Obrigacao_Guarda_Arquivo`) e, para a saúde, o parâmetro `plugin_saude_retencao_dias`. |
| **PI11 (a conta é da empresa)** | O que identifica a empresa no provedor (conta, número, convênio, credencial) é **da empresa**, nunca do provedor: é o que permite **trocar de provedor sem perder o histórico** (a MS12 vale para todas as famílias). |
| **PI12 (painel único)** | Uma **consulta** (não uma entidade) junta, por família: o último estado em `Mov_Plugin_Saude`, a fila parada, as tentativas esgotadas, o segredo que vence e a **versão do plug-in cuja vigência acaba**. É o painel «o que está fora do ar» (cálculo de tela, como o painel de caixa). |

# 5. Estrutura proposta

**2 entidades novas, 26 campos, 2 campos opcionais em existentes, 1 domínio e 4 parâmetros. Nenhuma entidade existente é trocada.**

## 5.1 `Cad_Fonte_Externa` (mestre, com vigência; 14 campos)

O registro de plug-in para as **duas famílias que não têm** (consulta cadastral e carga de tabela oficial). As outras seis famílias **mantêm** o registro que já têm.

| Campo | Tipo lógico | Descrição |
|---|---|---|
| `ID_Fonte_Externa` | identificador | — |
| `ID_Fonte_Externa_Versao` | identificador da versão | Padrão de mestre da Fase 0, seção 2 |
| `Codigo` | código (30), identidade | Ex.: `RECEITA_CNPJ`, `VIACEP`, `SEFAZ_CCC`, `GS1_CCG`, `PORTAL_SPED` |
| `Nome` | texto | Para tela e log |
| `ID_Familia` | referência (`Cad_Classe_Sistema`, domínio `familia_plugin`) | `consulta_cadastral` ou `carga_tabela_oficial` |
| `Tipo_Canal` | enumeração {rest, soap, arquivo} | Como o plug-in busca |
| `Url_Base` | texto, opcional | Dado da fonte, não do código |
| `Versao_Driver` | código (20) | Versão do plug-in |
| `ID_Segredo` | referência (`Cad_Cofre_Segredo`), opcional | Credencial, quando a fonte exige (PI2) |
| `Intervalo_Minimo_Entre_Chamadas_Segundos` | número, opcional | PI5 |
| `Ativa` | booleano | Fonte desligada não é consultada |
| `Vigencia_Inicio`, `Vigencia_Fim`, `Motivo_Vigencia` | data, data, texto opcional | Padrão da Fase 0, seção 2 |

**Dois campos opcionais** ligam a fonte ao que já existe: `Mov_Consulta_Cadastro_Externo.ID_Fonte_Externa` e `Cad_Tabela_Oficial.ID_Fonte_Externa` (referências opcionais). **A enumeração `Fonte` da consulta continua**, para não quebrar o que já está aplicado: o campo novo é a ponte; a migração leva cada valor de `Fonte` a uma linha da carga.

## 5.2 `Mov_Plugin_Saude` (movimento, sem vigência; 12 campos)

O histórico de disponibilidade **de todas as famílias**; generaliza o `Mov_Dfe_Status_Servico` **sem substituí-lo** (ele continua como está, e a consulta do painel junta os dois).

| Campo | Tipo lógico | Descrição |
|---|---|---|
| `ID_Plugin_Saude` | identificador | — |
| `ID_Empresa` | referência (`Cad_Empresa`), opcional | Vazio quando o plug-in é do sistema (fonte pública) |
| `ID_Familia` | referência (`Cad_Classe_Sistema`, domínio `familia_plugin`) | A família |
| `Codigo_Plugin` | código (40) | O código do registro da família, como texto (o mesmo padrão de referência genérica do dicionário) |
| `Ambiente` | enumeração {producao, homologacao} | — |
| `Data_Hora_Verificacao` | data/hora | — |
| `Situacao` | enumeração {operacao, instavel, paralisado, pausado_pelo_erp} | `pausado_pelo_erp` = o ERP parou de chamar (PI8) |
| `Origem_Verificacao` | enumeração {consulta_de_status, falha_de_chamada, aviso_do_provedor, janela_cadastrada, sondagem_de_retomada} | O que gerou a linha |
| `Falhas_Consecutivas` | número | Contagem no momento |
| `Codigo_Retorno` | código (20), opcional | — |
| `Tempo_Resposta_Ms` | número, opcional | — |
| `Mensagem` | texto, opcional | Sem segredo (PI10) |

## 5.3 Domínio e parâmetros

**Domínio aberto `familia_plugin`** (em `Cad_Classe_Sistema`, provisório): `documento_fiscal`, `banco`, `mensagem`, `pagamento_loja`, `integra_contador`, `transmissao_obrigacao`, `consulta_cadastral`, `carga_tabela_oficial`.

**Parâmetros com vigência** (no domínio `parametro_vigente`, valores provisórios meus): `plugin_falhas_para_instavel` = 3; `plugin_falhas_para_pausar` = 5; `plugin_pausa_minutos` = 15; `plugin_saude_retencao_dias` = 90.

## 5.4 O que fica de fora

A **camada de acesso ao banco de dados** (D-12) e as regras de uso do documento 31, seção 5; **uma fila única** (`Mov_Dfe_Tarefa` e as filas das outras famílias continuam, cada uma com o seu dado de domínio); **trocar** o `Mov_Dfe_Status_Servico` pelo `Mov_Plugin_Saude`; e **desenhar um provedor novo** (SMS, e-mail), que é só valor novo do domínio quando chegar a hora.

# 6. Minhas leituras e o que não conferi

1. **A lista das oito famílias é leitura minha.** Fiz a busca pelas palavras «plugin», «driver», «transmissão», «integra» e «provedor» nos arquivos 01, 09 e 10; pode haver outra integração em módulo que não li (por exemplo, a folha e o eSocial, o portal do cliente).
2. **As células «não achei» e «não conferi» da seção 2 não são afirmações de ausência.** Pagamento de loja (arquivo 09, seção do documento 288) eu só conferi na idempotência (PL3) e no domínio do provedor; o Integra Contador e a transmissão de obrigações eu li só nas entidades de chamada e de transmissão.
3. **Não conferi** se a loja e o Integra Contador guardam as credenciais no `Cad_Cofre_Segredo` (o Integra Contador diz «referência das credenciais no cofre»; a loja eu não li).
4. **Limites iniciais (3, 5, 15 minutos e 90 dias) são meus** e provisórios; o tempo de guarda da saúde é do usuário, como no texto bruto das mensagens (MS11).
5. **Não li documentação de nenhum provedor para este desenho**: ele parte do que o dicionário já diz de cada família, não de manuais.
6. **A estimativa de 75%** do nº 13 é nota minha (D 85 / R 65, sem carga, 50% e 50%); a D-12 segue pesando.

# 7. Perguntas

| Nº | Pergunta | Recomendação | Resposta |
|---|---|---|---|
| **Q303-1** | Adotar o **contrato comum PI1 a PI12** como regra única de toda família de integração, atual e futura? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q303-2** | Criar `Mov_Plugin_Saude` (12 campos) e **manter** o `Mov_Dfe_Status_Servico` como está? | **Sim**: não mexer no que já está aplicado. | **Aprovada** (seguir a recomendação). |
| **Q303-3** | Criar `Cad_Fonte_Externa` (14 campos) para a consulta cadastral e a carga de tabela oficial, com os 2 campos opcionais de ligação? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q303-4** | **Pausa:** 3 falhas seguidas marcam instável, 5 pausam por 15 minutos (parâmetros)? | **Sim**, valores iniciais provisórios. | **Aprovada** (seguir a recomendação). |
| **Q303-5** | O **painel único** de plug-ins fora do ar como consulta, sem entidade? | **Sim.** | **Aprovada** (seguir a recomendação). |
| **Q303-6** | A **retenção** do histórico de saúde em 90 dias (parâmetro seu, sem teto fixo)? | **Sim**, a empresa troca o valor. | **Aprovada** (seguir a recomendação). |
| **Q303-7** | Família nova (SMS, e-mail, outro) entra como **valor do domínio aberto**, sem entidade nova? | **Sim.** | **Aprovada** (seguir a recomendação). |

A **D-12** (camada de banco de dados em C#) continua aberta, como estava no documento 31, e **não é pergunta deste documento**.

# 8. Efeito no inventário

Se você aprovar, entrariam na próxima consolidação **2 entidades e 26 campos**, 2 campos opcionais, 1 domínio e 4 parâmetros (cerca de 1.345 entidades e 15.871 campos, sobre os 1.343 e 15.843 da revisão 78; conta minha, a medir pelo programa de auditoria na consolidação). O motor nº 13 passa de 65% para cerca de **75%**; a nota só sobe de verdade com a D-12.
