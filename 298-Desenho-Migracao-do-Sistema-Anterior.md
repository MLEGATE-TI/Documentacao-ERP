# Desenho da migração do sistema anterior — Documento 298 (versão 3)

*Mlegate · ERP · Dicionário de dados · 08/12/2026*

*Versão 3 (08/12/2026): você escreveu **«consolidar»** e o desenho **foi aplicado na revisão 77 do dicionário** (documento 299; D-N829): **4 entidades, 39 campos e 13 chaves** (a estimativa «~38 campos e ~11 chaves» deste documento saiu curta: faltavam `Tipo_Lote`, `ID_Migracao_Lote_Ajustado` e `ID_Migracao_Lote` no de-para), **1.340 entidades, 15.805 campos e 4.023 chaves** medidos por `audit.py`, **1.628 tabelas** no PostgreSQL 16, sem erro (`DDL-Revisao77.zip`). **Este documento passa a ser histórico do desenho**; o que vale está no arquivo 01, seção 48.*

*Versão 2 (08/12/2026): você escreveu **«Q298-1 a 6 seguir com a recomendação»** (**D-N828**). **Ficam aprovadas as seis perguntas.** **Entra no próximo «consolidar» (revisão 77):** as quatro entidades, os quatro valores de enumeração e as regras M1 a M12, **com a depreciação acumulada a conferir** no módulo de Ativo (Q298-5). **Levada ao 188 a C384** (ano da virada, ECD, ECF e saldos fiscais de abertura; Q298-3; o 188 passa a 380 itens). Como a Q298-1 foi aprovada na recomendação, o desenho segue **genérico** (arquivo padrão por área); **os adaptadores por sistema ficam à espera** de você dizer o sistema e enviar uma amostra. **Nada foi aplicado ao dicionário** nesta versão (aplicado depois, na versão 3).*

*Depois da revisão 76 você escreveu «proximo» e escolheu **«Migração do sistema anterior»** (motor nº 61 do inventário, 55%). Este documento levanta **o que o dicionário já tem** para trazer dados de um sistema anterior, mostra **o que falta** e **propõe um desenho**. **É proposta: nada foi aplicado ao dicionário** (continua a revisão 76). Só entra no próximo «consolidar» o que você aprovar (versão 2: aprovado).*

# 1. Resumo

**Hoje só o RH tem migração desenhada.** O dicionário traz a `Mov_Rh_Base_Acumulada_Migrada` (as bases acumuladas, como o IRRF do ano) e o valor `migracao` na origem de duas entidades do RH (`Mov_Rh_Folha_Apuracao` e `Mov_Rh_Ferias_Gozo`), mais o histórico de remuneração do FGTS. Foi o que você pediu na Fase 5: *«trazer bases acumuladas para os cálculos futuros, e históricos que têm que ser trazidos, exemplo de férias»*. Para o resto (contabilidade, contas a pagar e a receber, estoque, ativo imobilizado, saldos fiscais e os cadastros) **não há desenho**: o que existe são os saldos de abertura de assuntos específicos (o estoque de abertura do PIS e da Cofins e o da CBS) e o cadastro da `Cad_Participante_Qualificacao_Cbs`, que aceita a origem `carga_inicial`.

**A proposta tem três partes.** (1) **Quatro entidades novas** para controlar uma carga de migração (o lote, os itens, o de-para de códigos e a conferência). (2) **Quatro valores novos de enumeração** nas entidades que já recebem os dados, para o registro dizer que veio do sistema anterior. (3) **Doze regras** (M1 a M12). A migração **não é o template de configuração** da revisão 75: o template leva **regras** de uma empresa do ERP para outra; a migração traz **dados de negócio** (saldos, títulos, estoque) de fora.

**Seis perguntas para você (Q298-1 a Q298-6), todas com recomendação.** A principal é a primeira: eu **não sei de qual sistema nem em que formato** os dados vão sair, e o desenho depende disso.

# 2. O que o dicionário já tem

Contei o que o modelo da revisão 76 diz sobre migração e abertura. Li o modelo (enumerações e nomes de entidade) e os trechos dos módulos por busca de texto; **não li os módulos inteiros**.

| Área | O que existe | O que falta |
|---|---|---|
| RH | `Mov_Rh_Base_Acumulada_Migrada`; `Origem_Tipo = migracao` em `Mov_Rh_Folha_Apuracao` e `Mov_Rh_Ferias_Gozo`; `Origem_Historico` em `Mov_Rh_Fgts_Historico_Remuneracao`; `Matricula_Esocial` para o vínculo migrado | Nada de estrutura; falta o **controle da carga** (quem trouxe, quando, o que deu certo) |
| Contabilidade | Os saldos (`Mov_Saldo_Contabil` e `_Base`) **são calculados dos lançamentos**; `Mov_Lote_Lancamento.Origem_Tipo` não tem origem de abertura | **O lote de abertura**: como entra o saldo do balancete do sistema anterior |
| Contas a pagar e a receber | `Mov_Titulo` com 35 origens, nenhuma de migração (só `avulso` e `outro`) | **O título em aberto na data de corte** |
| Estoque | `Mov_Estoque_Movimento.Origem_Tipo` tem `inventario` e `outro`; a conta do tipo de movimento diz o método de valoração | **O saldo inicial** com o valor e o custo médio de partida |
| Ativo imobilizado | `Cad_Ativo_Imobilizado` (data e valor de aquisição) e `Mov_Ativo_Depreciacao` (uma linha por competência, com ID do lançamento opcional) | **A depreciação acumulada** na data de corte |
| Fiscal | `Mov_Credito_Fiscal.Origem` tem `estoque_abertura`, `transicao_cbs` e outras, sem migração; `Mov_Lalur_Parte_B_Saldo` guarda o saldo inicial do mês | Os **saldos de crédito** (PIS e Cofins, ICMS, CIAP), a **parte B do LALUR** e o prejuízo fiscal trazidos de fora |
| Cadastros | A migração assistida de **códigos oficiais** encerrados (país, município, NCM, CST) existe na Fase 0, seção 2.3; é outro assunto | **A carga dos cadastros do cliente** (participantes, produtos, contas) com o de-para de códigos |
| Transmissões antigas | Fase 8: o que foi transmitido por outro sistema **não tem conteúdo guardado**; a migração **não inventa hash** (`Situacao_Dado` provisória) | Nada; a regra já está escrita |

# 3. O desenho proposto

## 3.1 Quatro entidades novas (estimativa minha: ~38 campos e ~11 chaves; a medir)

| Entidade | O que é |
|---|---|
| `Mov_Migracao_Lote` | **Uma carga**: a empresa, o sistema de origem (valor de um domínio aberto), a área (cadastros, contábil, financeiro, estoque, ativo, fiscal, RH), a **data de corte**, o arquivo recebido no GED com o hash, a situação (recebido, validado, aprovado, aplicado, revertido, cancelado), o usuário e a aprovação pela régua |
| `Mov_Migracao_Lote_Item` | **Um registro da carga**: a entidade de destino, o código no sistema anterior, a chave natural no ERP, o registro criado (referência genérica), o resultado (pendente, criado, igual e ignorado, conflito, erro), a mensagem e o evento de auditoria (para reverter) |
| `Cad_Migracao_De_Para` | **O de-para de códigos**: o código do sistema anterior e o registro do ERP, por empresa, sistema de origem e entidade; único por essa chave. Serve às cargas seguintes (o conta a pagar de hoje aponta para o participante de ontem) |
| `Mov_Migracao_Conferencia` | **A conferência de abertura** de um lote: o tipo (o balancete fecha; os títulos batem com a conta; o estoque bate com a conta; o ativo bate com a conta), a conta, o valor do sistema anterior, o valor no ERP, a diferença e se bateu |

## 3.2 Quatro valores novos de enumeração (sem campo novo)

| Onde | Valor novo | Para que |
|---|---|---|
| `Mov_Titulo.Origem_Tipo` | `migracao` | O título em aberto na data de corte |
| `Mov_Lote_Lancamento.Origem_Tipo` | `abertura_migracao` | O lote contábil de abertura, com o saldo de cada conta |
| `Mov_Estoque_Movimento.Origem_Tipo` | `migracao` | O saldo inicial do estoque |
| `Mov_Credito_Fiscal.Origem` | `migracao` | O saldo de crédito fiscal trazido de fora |

**A depreciação acumulada do ativo** não entra como valor de enumeração (`Mov_Ativo_Depreciacao` não tem origem): proponho **uma linha na competência da data de corte** com o acumulado, ligada ao lançamento de abertura. **Falta eu ler o texto do módulo de Ativo** para confirmar que isso não confunde o cálculo da depreciação seguinte; fica **a conferir**.

## 3.3 Doze regras

| Nº | Regra |
|---|---|
| M1 | **Um corte por empresa e por área.** A data de corte é o **último dia de um mês**. Depois da aplicação, o período anterior ao corte **fica fechado** (`Cad_Periodo_Fechamento`): nada nasce antes dele |
| M2 | **Saldo de corte, não histórico.** Entra o **saldo** na data de corte e o **histórico só quando uma regra depende dele** (como as férias gozadas e as bases acumuladas do RH, que você já pediu). Nota fiscal histórica **não é recriada**: o XML pode ir ao GED como documento, sem virar `Mov_Nota_Fiscal` |
| M3 | **Chave natural e de-para.** Cada registro entra pela chave natural; o código do sistema anterior vai para o `Cad_Migracao_De_Para`. A migração **cria** os cadastros que traz (participante, produto, conta), mas **nunca cria um registro só para resolver a referência de outro**: a referência que não acha é **conflito** e o registro fica de fora, como na R5 do template |
| M4 | **O lote contábil de abertura fecha.** Débitos iguais a créditos, ou o lote **é barrado**; o saldo de cada conta analítica vira uma linha. Os saldos de `Mov_Saldo_Contabil` são **calculados** dele, como de qualquer lote |
| M5 | **O título em aberto não gera lançamento próprio.** O saldo das contas de clientes e de fornecedores já está no lote de abertura; o título **só detalha**. A conferência exige que a **soma dos títulos abertos por conta é igual ao saldo da conta** |
| M6 | **Estoque:** um movimento de entrada por produto, local e lote, com a quantidade, o valor e o **custo médio de partida**; a conferência compara com a conta de estoque |
| M7 | **Ativo imobilizado:** cadastro do bem, valor de aquisição e a depreciação acumulada na data de corte; a depreciação do mês seguinte segue o motor normal |
| M8 | **Saldos fiscais** (crédito de PIS e Cofins, de ICMS e de CIAP, parte B do LALUR, prejuízo fiscal) entram com `Origem = migracao`, o valor e a data; o que cada saldo **significa** na norma é matéria do contador |
| M9 | **Aplicar exige aprovação** pela régua (`Mov_Aprovacao_Instancia`); **validar e simular não exigem**, como no template (R10) |
| M10 | **Tudo vai para a auditoria:** receber, validar, aplicar e reverter são eventos em `Mov_Auditoria_Evento`, e cada registro criado tem o seu em `Mov_Auditoria_Alteracao` |
| M11 | **Reverter o lote inteiro**, desfazendo item por item pelos eventos, **só enquanto nada posterior usou** o registro (senão, conflito). **Corrigir** um lote aplicado é **um lote novo de ajuste**, nunca a edição do original |
| M12 | **O dado migrado é identificável:** todo registro que veio da carga tem a origem `migracao`, e o relatório pode filtrar ou somar à parte |

# 4. O que eu não sei e não li

- **De qual sistema vêm os dados e em que formato.** Não há nada no Projeto sobre o sistema anterior (nome, banco, arquivos de exportação). A proposta é **genérica**: um arquivo padrão por área e, **depois**, adaptadores por sistema de origem. Sem amostra, **não há como desenhar o adaptador**.
- **Quem migra.** O dicionário é multi-tenant e a Mlegate faz BPO: a migração pode ser a **da Mlegate** ou a de **cada cliente** que entra no ERP. Desenhei para os dois; a diferença está na Q298-1.
- **O texto dos módulos** de Contas a Pagar e a Receber, Estoque, Ativo e Contabilidade: li as enumerações e os nomes, **não os módulos inteiros**. Uma regra de abertura escrita só em nota de rodapé pode ter escapado.
- **A norma.** O que digo sobre o **ano da virada** (a ECD e a ECF precisam do razão do ano inteiro?) **é conceito geral, não conferido**; só o contador responde (Q298-3).
- **O volume real:** quantas empresas, títulos, produtos e anos. As tabelas de movimento são as grandes; a carga em lote e a partição dependem disso (D-7 do documento 31).

# 5. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q298-1 | **De qual sistema e em que formato** vêm os dados? É a migração **da Mlegate**, **dos clientes** que entram no ERP, ou dos dois? | **Desenhar genérico agora**: um arquivo padrão (CSV) por área e o lote com o de-para; os **adaptadores por sistema** entram quando você me disser qual é e enviar uma **amostra** da exportação **Respondida em 08/12/2026 (D-N828): seguir a recomendação.** |
| Q298-2 | **Escopo da primeira carga:** só os **cadastros e os saldos na data de corte** (mais o histórico do RH que você já pediu), **sem** recriar notas e lançamentos históricos? | **Sim.** É o que dá para conferir (o balancete fecha); recriar o histórico multiplica o volume e o risco, e o XML da nota pode ir ao GED **Respondida em 08/12/2026 (D-N828): seguir a recomendação.** |
| Q298-3 | **Data de corte e o ano da virada.** Corte no **último dia de um mês**, de preferência no **fim do ano fiscal**? Se for **no meio do ano**, trazer o **razão do ano corrente** como lançamentos de origem migração, para a ECD e a ECF? **Levar ao 188 uma pergunta ao contador** sobre isso? | **Sim aos três.** O corte no fim do ano evita o problema; no meio do ano, só o contador diz se o razão do ano inteiro é exigido. **Levar ao 188: sim** (seria a C384) **Respondida em 08/12/2026 (D-N828): seguir a recomendação.** |
| Q298-4 | **Conferência de abertura obrigatória, com diferença zero:** o balancete fecha, a soma dos títulos bate com a conta, o estoque e o ativo batem com as contas; **sem isso o lote não é aprovado**? | **Sim.** A diferença que passa na abertura vai para todo balanço seguinte; arredondamento vira ajuste explícito, nunca tolerância silenciosa **Respondida em 08/12/2026 (D-N828): seguir a recomendação.** |
| Q298-5 | **Aprovar a estrutura** (quatro entidades, estimativa de ~38 campos e ~11 chaves, quatro valores de enumeração e as regras M1 a M12) para entrar no próximo «consolidar»? | **Sim**, com a depreciação acumulada **a conferir** no texto do módulo de Ativo **Respondida em 08/12/2026 (D-N828): seguir a recomendação.** |
| Q298-6 | **Reverter o lote inteiro** (M11): permitido enquanto nada posterior usou o registro, com o evento de auditoria por item? | **Sim.** É o mesmo mecanismo do template; sem reversão, um lote errado só se corrige com estorno de cada registro **Respondida em 08/12/2026 (D-N828): seguir a recomendação.** |

# 6. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N827 | Pedido de Alberto (08/12/2026): **«proximo»**, com a escolha **«Migração do sistema anterior»**. **Efeito:** abre o documento 298 (levantamento e proposta), **sem alterar o dicionário** (continua a revisão 76). Seis perguntas (Q298-1 a Q298-6), no documento 38, seção 1.68. O motor nº 61 **não muda de percentual** até a aprovação | Pedido de 08/12/2026 |
| D-N828 | Resposta de Alberto (08/12/2026): **«Q298-1 a 6 seguir com a recomendação»**. **Efeito:** ficam aprovadas as seis perguntas; entram no próximo «consolidar» as quatro entidades, os quatro valores de enumeração e as regras M1 a M12 (depreciação acumulada a conferir); **levada ao 188 a C384** (Q298-3); desenho genérico, à espera do sistema de origem e de uma amostra (Q298-1) | Q298-1 a Q298-6 |

**Próximos números: D-N830, documento 300.** (A D-N829 e o documento 299 registram a consolidação da revisão 77.)

*Mlegate · Alberto Beyeler · Dezembro de 2026*
