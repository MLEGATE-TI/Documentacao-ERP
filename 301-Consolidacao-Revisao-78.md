# Consolidação da Revisão 78 — Documento 301

*Mlegate · ERP · Dicionário de dados · 08/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as dez perguntas do documento 300 (D-N831, D-N834, D-N835 e D-N836). Este documento diz o que entrou no dicionário, o que ficou do meu lado e o que eu li por conta própria e você pode corrigir.*

# 1. Resumo

A **revisão 78** aplica o desenho do **motor nº 47, gestão de projetos** (PERT, caminho crítico, linha de base, avanço, carga de recurso, custo por entregável até o ativo e simulação de prazo). O motor de fase é **o mesmo** da produção (arquivo 06): a mesma fase, a mesma precedência, as mesmas três estimativas em horas. O que a revisão acrescenta é a **rede calculada**, com **duas bases de duração na mesma rede**: `corrido` (tempo, horas de relógio) e `util` (período, dias úteis no expediente, com os feriados da filial), como você pediu na Q300-1. **Três entidades novas**, **nove campos novos em quatro entidades existentes**, **três valores de enumeração**, **cinco parâmetros** na carga e as **catorze regras** PJ1 a PJ14.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 77 | Revisão 78 | Diferença |
|---|---|---|---|
| Entidades | 1.340 | **1.343** | +3 |
| Campos | 15.805 | **15.843** | +38 |
| Campos de referência (FK) | 4.023 | **4.033** | +10 |
| Entidades mestres | 288 | **288** | 0 |
| Domínios em `Cad_Classe_Sistema` | 407 | **407** | 0 |
| Tabelas físicas | 1.628 | **1.631** | +3 |
| Parâmetros em `parametro_vigente` (nomes) | 69 | **74** | +5 |

**A estimativa do documento 300 saiu exata:** eu tinha dito 3 entidades, 38 campos e 10 chaves, e a medida deu os mesmos números (29 campos nas entidades novas e 9 nas existentes; 8 chaves nas novas e 2 nas existentes). **Nada foi acrescentado além do que você aprovou.**

**Nenhum erro de integridade**; os avisos são os mesmos da revisão 77 (45 domínios sem campo e 8 entidades isoladas, que já existiam). As três entidades novas **não ficaram isoladas**. Módulos tocados: **Produção** (arquivo 06, **revisão 18**: seção 15) e **Fase 0** (arquivo 01, **revisão 114**: anexo 49). Os outros 12 arquivos **não foram alterados**.

**DDL regerado e executado numa instância nova do PostgreSQL 16, sem erro:** 1.631 tabelas, 4.320 chaves estrangeiras, 4.723 índices (fora os das chaves primárias e únicas), 2.297 CHECK, 576 chaves únicas e 13.642 comentários. **Mudou em relação à revisão 77:** +3 tabelas, +10 chaves estrangeiras, +10 índices, +4 CHECK e +35 comentários. O T-SQL foi gerado e **não foi executado no SQL Server**. Pacote: `DDL-Revisao78.zip`.

# 2. O que entrou

**Arquivo 06, seção 15 (revisão 18).** A seção 15.1 traz as regras **PJ1 a PJ14**; a 15.2, as entidades novas; a 15.3, os campos novos.

| Entidade nova | Campos | Chaves | O que é |
|---|---|---|---|
| `Mov_Projeto_Linha_Base` | 13 | 3 | (Q300-4) Uma versão do plano da ordem de projeto: número da versão, autor, motivo, fim do projeto naquela versão, situação (proposta, aprovada, substituída, rejeitada), aprovação pela régua e o retrato da simulação (P50, P80, iterações e semente) |
| `Mov_Projeto_Linha_Base_Fase` | 10 | 2 | O retrato de cada fase naquela versão: datas planejadas, duração esperada, variância, folga, se era crítica e o índice de criticidade da simulação |
| `Mov_Ordem_Producao_Fase_Alocacao` | 6 | 3 | (Q300-6) As horas planejadas de um recurso (área **ou** pessoa) numa fase, com o custo por hora planejado opcional |
| **Total** | **29** | **8** | |

| Entidade existente | Campos novos | Origem |
|---|---|---|
| `Cad_Estrutura_Producao_Fase_Precedencia` e `Mov_Ordem_Producao_Fase_Precedencia` | `Tipo_Vinculo` (fim-início, início-início, fim-fim, início-fim; vazio vale fim-início) e `Defasagem_Horas` (atraso ou antecipação) em cada uma: 4 campos | Q300-2 |
| `Mov_Ordem_Producao_Fase` | `Percentual_Concluido` (0 a 100) e `Base_Tempo` (`corrido` ou `util`; vazio vale `util` se a ordem é projeto e `corrido` se não): 2 campos | Q300-5; Q300-1 e Q300-10 |
| `Mov_Ordem_Producao_Entregavel` | `ID_Lote_Conclusao`, `ID_Ativo` e `Valor_Capitalizado`: 3 campos | Q300-7 |
| **Total** | **9** | |

**Arquivo 01, anexo 49 (revisão 114).**

| Onde | O quê | Origem |
|---|---|---|
| `Mov_Lote_Lancamento.Origem_Tipo` | Valores novos `projeto_entregavel_custo` (transferência mensal do custo do entregável) e `projeto_entregavel_conclusao` (a transferência da conclusão, que cria o ativo) | Q300-7; PJ10 |
| `Mov_Aprovacao_Instancia.Origem_Tipo` | Valor novo `projeto_replanejamento`: o gatilho da régua para aprovar uma nova versão da linha de base | Q300-4; PJ6 |
| `parametro_vigente` | **Cinco parâmetros novos**, todos `provisorio`: `projeto_horas_uteis_dia` (8), `projeto_dias_uteis_semana` (5), `projeto_hora_inicio_expediente` (08:00), `projeto_simulacao_iteracoes` (10.000) e `projeto_folga_quase_critica_dias` (1) | Q300-1, Q300-9 e Q300-10 |

**As regras PJ1 a PJ14**, resumidas: esperado e variância (PJ1), as duas bases de tempo (PJ2), caminho crítico com os quatro tipos de vínculo (PJ3), prazo e probabilidade pelo PERT (PJ4), ciclo e coerência da rede (PJ5, Q300-3: **agora recusa o ciclo ao gravar**), linha de base com aprovação pela régua (PJ6), avanço (PJ7), carga de recurso, **relatório que nunca trava** (PJ8), custo do entregável (PJ9), capitalização e destino (PJ10), marco (PJ11), fechamento de período (PJ12), simulação de Monte Carlo sob demanda, beta-PERT, 10.000 iterações, semente fixa (PJ13) e alerta de data prometida abaixo do P80 (PJ14).

**Carga:** só os cinco parâmetros acima. Nenhuma linha em tabela de domínio.

# 3. O que não entrou, ou entrou desligado

- **A transferência mensal do custo e a criação do ativo (PJ10) estão no dicionário, mas só devem ser ligadas por conta depois da resposta do contador à C385** (documento 188, 381 itens: imobilizado em andamento, entrada em uso, custo diferido, serviço em elaboração e reflexos fiscais, inclusive CIAP). Os campos `ID_Lote_Conclusao`, `ID_Ativo` e `Valor_Capitalizado` ficam vazios até lá. **Essa trava é leitura minha**, não está escrita assim nas suas respostas; veja a seção 4.
- **Turno por área** (a capacidade do dia é a mesma para toda área).
- **Correlação entre fases e risco discreto** na simulação: o P80 calculado é **otimista** em projeto com fases que dependem do mesmo recurso ou do mesmo fornecedor.
- **Compressão e nivelamento automáticos** do cronograma (o sistema mostra o conflito, não resolve).
- **Valor-ganho (EVM).**
- **A origem do `Custo_Hora_Planejado`** (folha, área ou cadastro): hoje é valor digitado.
- **A construção** (os cálculos, as telas e os relatórios): continua no fim do roteiro. A revisão 78 é só **dicionário**.
- **O T-SQL executado numa instância do SQL Server.**
- **As cargas das revisões 72 e 73 que seguem pendentes por falta de dado** (Tabelas 12 e 22 do eSocial, janelas e fusos de envio, códigos de retorno do provedor de loja, linha de WhatsApp da LGPD, conferência da Tabela 04): não foram tocadas.

# 4. Leituras minhas, para você corrigir

- **A defasagem segue a base de tempo da fase sucessora.** Numa ligação entre uma fase `corrido` e uma `util`, a defasagem de 8 horas conta no relógio ou no expediente conforme a **sucessora**. É a leitura mais natural, mas você não disse isso.
- **Início ou fim fora do expediente é empurrado para o próximo expediente** (na base `util`): uma fase que, pela conta, termina às 22h numa fase de período termina às 8h do dia útil seguinte. Também é leitura minha.
- **C385 desliga a capitalização por conta.** A Q300-7 aprovou a transferência mensal e a criação do ativo; eu entendi que o contador precisa responder **antes** de uma conta ligar isso. Se você preferir ligar já e corrigir depois, é só dizer.
- **Estimativas em horas, tela em dias úteis.** Na base `util` a tela mostra dias úteis (horas ÷ `projeto_horas_uteis_dia`); no banco fica sempre em horas.
- **O motor nº 47 passa de 20% para 70%** no inventário (documento 246, versão 14): estrutura 80, regras 70, cargas 50 (D / R / C), pela régua de 40/40/20. É **estimativa minha**. **Grupo D passa de 81% para 84% e o total de 78% para 79%** (média exata 79,3%); os estados não mudam (30 completos, 33 parciais, nenhum não iniciado). O 70% (e não mais) conta a C385, as duas leituras acima e as limitações da seção 3.

# 5. Perguntas para você

**Nenhuma nova.** Do documento 300 **não ficou nada aberto**: as dez perguntas foram aplicadas. A **C385** é a única pendência de gestão de projetos, e é **do contador** (documento 188). O documento 14 ganhou a **D-N837**; os documentos 38, 246 (versão 14) e 300 foram atualizados.

**Próximos números: D-N838, documento 302.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
