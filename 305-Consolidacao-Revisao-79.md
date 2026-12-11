# Consolidação da Revisão 79 — Documento 305

*Mlegate · ERP · Dicionário de dados · 09/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as 13 perguntas do documento 302 (gestão de caixa), as sete do 303 (plug-ins) e as 11 do 304 (capacidade e agenda da produção): D-N844 a D-N848. Este documento diz o que entrou no dicionário, o que ficou do meu lado e o que eu li por conta própria e você pode corrigir.*

# 1. Resumo

A **revisão 79** aplica três desenhos de uma vez: a **gestão de caixa** (motor nº 37, documento 302: projeção dia a dia com horizonte escolhido pelo usuário, duas camadas, orçado fora do cálculo), o **contrato comum dos plug-ins** (motor nº 13, documento 303: saúde da integração, pausa e fonte externa) e a **capacidade e agenda da produção** (PCP, documento 304: turno, parada, equivalência e a **máquina como recurso da agenda**, que você pediu). A projeção de caixa e a agenda da produção **são cálculo e nunca são guardadas** (só o retrato diário do caixa); a agenda **nunca trava**.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 78 | Revisão 79 | Diferença |
|---|---|---|---|
| Entidades | 1.343 | **1.353** | +10 |
| Campos | 15.843 | **15.972** | +129 |
| Campos de referência (FK) | 4.033 | **4.063** | +30 |
| Entidades mestres | 288 | **292** | +4 |
| Domínios em `Cad_Classe_Sistema` | 407 | **408** | +1 |
| Tabelas físicas | 1.631 | **1.645** | +14 |
| Parâmetros em `parametro_vigente` (nomes) | 74 | **98** | +24 |

Dos 129 campos novos, **125 estão nas dez entidades novas** (27 chaves) e **4 em entidades existentes** (3 chaves). Quatro das dez entidades são **mestres com vigência**, e por isso cada uma ganha a sua tabela `_Versao`: **10 entidades + 4 tabelas de versão = 14 tabelas físicas**. **Nada foi acrescentado além do que você aprovou.**

**Nenhum erro de integridade**; os avisos são os mesmos da revisão 78 (45 domínios sem campo e 8 entidades isoladas, que já existiam). As dez entidades novas **não ficaram isoladas** e o domínio novo (`familia_plugin`) **tem campo que o usa** (0 domínios referenciados fora da lista).

Módulos tocados: **Fase 0** (arquivo 01, **revisão 115**: anexos 50 e 51), **Produção** (arquivo 06, **revisão 19**: seção 16) e **Tesouraria** (arquivo 09, **revisão 18**: seção 18). Os outros 11 arquivos **não foram alterados**.

**DDL regerado e executado numa instância nova do PostgreSQL 16, sem erro:** 1.645 tabelas, 4.354 chaves estrangeiras, 4.761 índices (fora os das chaves primárias e únicas), 2.313 CHECK, 584 chaves únicas e 13.752 comentários. **Mudou em relação à revisão 78:** +14 tabelas, +34 chaves estrangeiras, +38 índices, +16 CHECK, +8 chaves únicas e +110 comentários. O T-SQL foi gerado e **não foi executado no SQL Server**.

# 2. O que entrou

**Arquivo 09, seção 18 (revisão 18): gestão de caixa.** Regras **CX1 a CX13**.

| Entidade nova | Campos | Chaves | O que é |
|---|---|---|---|
| `Cad_Conta_Aplicacao_Condicao` (mestre) | 16 | 1 | (Q302-6) Liquidez, vencimento, carência e indexador da conta de aplicação, com vigência |
| `Mov_Caixa_Movimento_Proprio` | 13 | 5 | (Q302-7) Aplicação, resgate e transferência entre contas da própria empresa, com a origem nova no lote contábil e na conciliação |
| `Cad_Caixa_Previsao_Avulsa` | 14 | 5 | (Q302-3) Entrada ou saída sem título, avulsa ou recorrente, na camada provável |
| `Mov_Caixa_Projecao_Retrato` | 11 | 2 | (Q302-9) O único dado guardado: o retrato diário da projeção, para comparar o previsto com o ocorrido |
| **Total** | **54** | **13** | |

Mais **um campo** em `Cad_Conta_Bancaria`: `Eh_Saldo_Restrito` (Q302-8), que tira a conta do cálculo da sobra. **Três valores de enumeração** em `Mov_Lote_Lancamento.Origem_Tipo` (`caixa_aplicacao`, `caixa_resgate`, `caixa_transferencia`) e **um** em `Mov_Conciliacao_Bancaria.Origem_Tipo` (`mov_caixa_movimento_proprio`).

As regras, resumidas: duas camadas, **firme** (títulos, parcelas sem título, Pix agendado, repasse da loja, tributos apurados e folha calculada) e **provável** (compromisso orçamentário do grupo B e estimativas); o **orçado (grupo C) fora de todo o cálculo**, como você pediu; a **sobra é o menor saldo projetado até o dia da liquidez**; a data de caixa (pagar no dia útil anterior, receber no seguinte mais um dia); a **CX11** (folha, 13º, férias e rescisão: apuração calculada e, antes dela, a estimativa da última mensal fechada); a **CX12** (impostos sobre vendas e o split do IBS e da CBS, sem dupla contagem); e a **CX13**, a sua exigência: **horizonte de X dias escolhido na tela** (padrão 30, teto 180), saldo dia a dia, **dia limite para contratar crédito** (primeiro dia de saldo negativo menos 10 dias úteis) e o mesmo cálculo para o resgate das aplicações.

**Arquivo 01, anexo 50 (revisão 115): plug-ins.** Regras **PI1 a PI12**.

| Entidade nova | Campos | Chaves | O que é |
|---|---|---|---|
| `Cad_Fonte_Externa` (mestre) | 14 | 2 | (Q303-3) A fonte externa de consulta cadastral ou de tabela oficial, com família, canal, endereço, versão do driver, segredo no cofre, intervalo mínimo entre chamadas e vigência |
| `Mov_Plugin_Saude` | 12 | 2 | (Q303-2) Cada falha de chamada, consulta de status e aviso de indisponibilidade, base da pausa e do painel |
| **Total** | **26** | **4** | |

| Entidade existente | Campo novo | Origem |
|---|---|---|
| `Mov_Consulta_Cadastro_Externo` | `ID_Fonte_Externa` (opcional) | Q303-3 |
| `Cad_Tabela_Oficial` | `ID_Fonte_Externa` (opcional) | Q303-3 |

O domínio **`familia_plugin`** (8 valores, aberto: família nova entra como valor, Q303-7) entra em `Cad_Classe_Sistema.Dominio`. O `Mov_Dfe_Status_Servico` **ficou como está** (Q303-2).

**Arquivo 06, seção 16 (revisão 19): capacidade e agenda da produção.** Regras **CP1 a CP13**.

| Entidade nova | Campos | Chaves | O que é |
|---|---|---|---|
| `Cad_Area_Producao_Turno` (mestre) | 13 | 2 | (Q304-2) Turno da área (dia da semana, hora de início e de fim, simultaneidade e eficiência), com vigência e com o ativo (máquina) opcional |
| `Cad_Area_Producao_Excecao` | 10 | 3 | (Q304-3) Parada, hora extra, dia extra e feriado trabalhado, por área, com a máquina opcional |
| `Cad_Recurso_Equivalente` | 7 | 2 | (Q304-4) Área alternativa que pode fazer o trabalho de outra, com fator de velocidade e prioridade |
| `Cad_Area_Producao_Maquina` (mestre) | 15 | 3 | (Q304-10) **A máquina como recurso da agenda**: liga a área ao ativo imobilizado, com fator de velocidade, simultaneidade, eficiência, vigência e a capacidade nominal só como informação (Q304-11) |
| **Total** | **45** | **10** | |

Mais **um campo** opcional em `Mov_Ordem_Producao_Fase_Alocacao`: `ID_Ativo_Imobilizado` (a alocação da fase numa máquina), uma chave.

**Arquivo 01, anexo 51 (revisão 115): carga de parâmetros.** **24 parâmetros novos**, todos `provisorio`, com os valores iniciais que eu propus e você aprovou: **17 da gestão de caixa** (`caixa_*`: horizonte padrão e teto, prazo de contratação, dias de compensação, tolerância do vencido, data da folha e do 13º, entre outros), **quatro dos plug-ins** (`plugin_falhas_para_instavel` 3, `plugin_falhas_para_pausar` 5, `plugin_pausa_minutos` 15 e `plugin_saude_retencao_dias` 90) e **três da capacidade** (`capacidade_horizonte_dias` 90, `capacidade_alerta_ocupacao_percentual` 90 e `capacidade_area_sem_turno`). Nenhuma linha em tabela de domínio além do `familia_plugin`.

# 3. O que não entrou, ou entrou desligado

- **A construção** (os cálculos, as telas, os alertas, os relatórios e o painel único de plug-ins): continua no fim do roteiro. A revisão 79 é só **dicionário**.
- **Gestão de caixa:** limite de conta garantida e linhas de crédito bancário (o prazo de 10 dias úteis é um valor único por empresa), desconto e antecipação de recebíveis como entrada, contrato recorrente (o faturamento previsto do arquivo 12 **não foi lido**), cenários e simulação, ressarcimento de crédito de IBS e CBS como entrada, IRPJ e CSLL por apuração prévia, imposto de renda e IOF do resgate, previsão de vendas, e o **alerta por mensagem**.
- **As respostas do contador às C386** (datas da folha, do 13º, das férias e da rescisão; se o sábado conta no quinto dia útil) **e C387** (retenção de cliente privado, split, apuração prévia): as datas e os valores seguem **provisórios** nos parâmetros até lá.
- **Plug-ins:** a **camada de acesso ao banco de dados** (D-12) segue sua; uma fila única; trocar o `Mov_Dfe_Status_Servico`; provedor novo (SMS, e-mail).
- **Capacidade e agenda:** trava de conflito; programação automática que grave datas; calendário por pessoa; **preparação (setup) entre produtos**; ferramental ou molde exigido junto com a máquina; apontamento do tempo realizado **por máquina**; hora extra lançada na folha; otimização do sequenciamento.
- **Ligação da reposição de estoque à data programada da fase** (Q304-8): só depois de eu conferir `Mov_Estoque_Sugestao`; **não conferi**, por isso não entrou. A terceirização antecipada fica só como sugestão de tela, porque **não achei o campo** que marca a fase terceirizada.
- **O T-SQL executado numa instância do SQL Server.**
- **As cargas das revisões 72 e 73 que seguem pendentes por falta de dado** (Tabelas 12 e 22 do eSocial, janelas e fusos de envio, códigos de retorno do provedor de loja, linha de WhatsApp da LGPD, conferência da Tabela 04): não foram tocadas.

# 4. Leituras minhas, para você corrigir

- **«Orçamento não entra»** (Q302-1): li como **o orçado do grupo C fora de todo o cálculo**, mas o **compromisso orçamentário aberto do grupo B** (pedido emitido, obrigação já assumida) **continua na camada provável**. Se você quis dizer que **nada** orçamentário entra, o grupo B também sai e a projeção fica só com o firme.
- **«Entrada no schedule das máquinas»** (Q304-10): li como a **máquina ocupando o seu lugar na agenda**, no mesmo eixo de tempo da produção e da manutenção. **Máquina compartilhada por duas áreas** tem **uma agenda só**; se na Mlegate ela tem capacidade própria em cada área, a regra muda. Quando a área tem máquinas, a simultaneidade e a eficiência do **turno da área deixam de valer** (valem as da máquina), para não contar duas vezes.
- **Valores iniciais** (prazo de contratação de 10 dias úteis, teto de 180 dias, limite de 30 dias para o título a receber vencido entrar na projeção, as falhas e a pausa dos plug-ins, o horizonte de 90 dias da capacidade e o alerta de 90%) **são meus**, aprovados como recomendação e marcados `provisorio` na carga. A **estimativa do 13º** (50% do bruto fixo da última mensal) é grosseira, de propósito.
- **Fase de ordem personalizada sem estrutura** só entra na carga se tiver alocação (CP3), e **turno que passa da meia-noite** vale (`Hora_Fim` menor que `Hora_Inicio`). Ambas leituras minhas.
- **A apuração prévia de tributos** depende de o motor fiscal poder rodar sobre a competência aberta; **não verifiquei**. Se não puder, vale `ultimo_fechado`.
- **Os três motores passam por nota minha no inventário** (documento 246, **versão 16**): **nº 37 de 35% para 70%** (D / R / C = 80 / 75 / 40), **nº 13 de 65% para 75%** (D 85 / R 65) e **o nº 64 entra em 65%** (capacidade e agenda da produção; D 80 / R 50), que **não constava dos 63 motores**. O inventário passa a ter **64 motores, 31 completos e 33 parciais, média de 81%** (exata 80,9%). O **grupo A fica em 85%, o C em 76% e o D em 85%**; o nº 37 sai da lista dos maiores buracos (resta o nº 40, 45%).

# 5. Perguntas para você

**Nenhuma nova.** Dos documentos 302, 303 e 304 **não ficou nada aberto**: as 31 perguntas foram aplicadas. As pendências são **do contador** (documento 188: C385, **C386** e **C387**) e as **duas leituras minhas do PJ2** da revisão 78 seguem à espera de você. O documento 14 ganhou a **D-N849**; os documentos 38, 246 (versão 16), 302, 303 e 304 foram atualizados.

**Próximos números: D-N850, documento 306.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
