# Consolidação da Revisão 77 — Documento 299

*Mlegate · ERP · Dicionário de dados · 08/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as seis perguntas do documento 298 (D-N828). Este documento diz o que entrou no dicionário, o que ficou do meu lado e onde a conta que eu fiz no 298 saiu diferente da medida.*

# 1. Resumo

A **revisão 77** aplica o desenho do **motor nº 61, migração do sistema anterior**: **quatro entidades novas** (o lote da carga, os itens do lote, o de-para de códigos e a conferência de abertura), **um domínio novo** em `Cad_Classe_Sistema` (`sistema_origem_migracao`, sem valor inicial) e **quatro valores novos de enumeração** nas entidades que recebem os dados. As **doze regras** (M1 a M12) estão no anexo 48 do arquivo 01. A migração do RH (Fase 5) **não foi tocada**: entra no lote como a área `rh`.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo:

| Medida | Revisão 76 | Revisão 77 | Diferença |
|---|---|---|---|
| Entidades | 1.336 | **1.340** | +4 |
| Campos | 15.766 | **15.805** | +39 |
| Campos de referência (FK) | 4.010 (4.008 para entidade) | **4.023** (4.021 para entidade) | +13 |
| Entidades mestres | 288 | **288** | 0 |
| Domínios em `Cad_Classe_Sistema` | 406 | **407** | +1 |
| Tabelas físicas | 1.624 | **1.628** | +4 |

**A minha estimativa do documento 298 saiu um pouco curta:** eu disse «~38 campos e ~11 chaves» e a medida deu **39 campos e 13 chaves**. A diferença vem de três campos que eu não tinha contado: o `Tipo_Lote` e o `ID_Migracao_Lote_Ajustado` do lote (o lote de ajuste da regra M11 precisa dizer qual lote corrige) e o `ID_Migracao_Lote` do de-para (qual lote criou a correspondência). As quatro entidades e os quatro valores de enumeração são os que você aprovou; **nada foi acrescentado além disso**.

**Nenhum erro de integridade**; avisos iguais aos da revisão 76 (45 domínios sem campo e 8 entidades isoladas, que já existiam). As quatro entidades novas **não ficaram isoladas**: todas apontam para o lote ou são apontadas por ele. Módulos tocados: **Fase 0** (arquivo 01, **revisão 113**: anexo 48, `Cad_Classe_Sistema`, `Mov_Lote_Lancamento`), **Estoque** (arquivo 04, **revisão 20**), **Contas a Pagar e Receber** (arquivo 08, **revisão 34**) e **Contabilidade e Fiscal** (arquivo 10, **revisão 78**). Os outros 10 arquivos **não foram alterados**.

**DDL regerado e executado numa instância nova do PostgreSQL 16, sem erro:** 1.628 tabelas, 4.310 chaves estrangeiras, 4.713 índices (fora os das chaves primárias e únicas), 2.293 CHECK, 576 chaves únicas e 13.607 comentários. **Mudou em relação à revisão 76:** +4 tabelas, +13 chaves estrangeiras, +13 índices, +6 CHECK (as seis enumerações das entidades novas), +1 chave única (a do de-para: empresa, sistema de origem, entidade e código legado; conferi o texto da restrição na instância) e +35 comentários. O T-SQL foi gerado e **não foi executado no SQL Server**. Pacote: `DDL-Revisao77.zip`.

# 2. O que entrou

**Fase 0, anexo 48 (arquivo 01, revisão 113).** Seção 48.1 (as regras **M1 a M12**), seção 48.2 (as quatro entidades) e seção 48.3 (domínio, valores de enumeração e carga).

| Entidade | Campos | Chaves | Vigência | O que é |
|---|---|---|---|---|
| `Mov_Migracao_Lote` | 14 | 6 | não | Uma carga: empresa, sistema de origem, área, data de corte, tipo (carga ou ajuste), arquivo no GED com hash, situação e aprovação pela régua |
| `Mov_Migracao_Lote_Item` | 9 | 2 | não | Um registro da carga: entidade de destino, código legado, resultado (pendente, criado, igual, conflito, erro) e o evento de auditoria que permite reverter |
| `Cad_Migracao_De_Para` | 7 | 3 | não | O código do sistema anterior e o registro do ERP; único por empresa, sistema, entidade e código |
| `Mov_Migracao_Conferencia` | 9 | 2 | não | A conferência de abertura: o valor do sistema anterior, o valor no ERP, a diferença e se bateu |
| **Total** | **39** | **13** | | |

**Outras mudanças.**

| Onde | O quê | Origem |
|---|---|---|
| Fase 0, `Cad_Classe_Sistema.Dominio` | **1 domínio novo**, aberto e provisório, **sem valor inicial**: `sistema_origem_migracao` (a lista passa de 406 para 407) | Q298-1 |
| Fase 0, `Mov_Lote_Lancamento.Origem_Tipo` | **Valor novo `abertura_migracao`**: o lote contábil de abertura, que fecha ou é barrado | Q298-5; M4 |
| Estoque, `Mov_Estoque_Movimento.Origem_Tipo` | **Valor novo `migracao`**: o saldo inicial do estoque | Q298-5; M6 |
| Contas a Pagar e Receber, `Mov_Titulo.Origem_Tipo` | **Valor novo `migracao`**: o título em aberto na data de corte, sem lançamento próprio | Q298-5; M5 |
| Contabilidade e Fiscal, `Mov_Credito_Fiscal.Origem` | **Valor novo `migracao`**: o saldo de crédito fiscal trazido de fora | Q298-5; M8 |
| Cabeçalhos | Notas das revisões 113 (Fase 0), 20 (Estoque), 34 (Contas a Pagar e Receber) e 78 (Contabilidade e Fiscal) | |

**Carga:** nenhuma linha. Os sistemas de origem são cadastrados quando a migração é combinada (Q298-1: desenho genérico, adaptadores só com o sistema e uma amostra) e o de-para nasce das cargas.

# 3. O que não entrou

- **Os adaptadores por sistema de origem:** dependem de você dizer **qual é o sistema** e enviar **uma amostra da exportação** (Q298-1).
- **A construção** da migração (a leitura dos arquivos, a validação, a aplicação): continua no fim do roteiro. O 298 fechou só o **desenho**.
- **A depreciação acumulada do ativo** (M7): a proposta é uma linha de `Mov_Ativo_Depreciacao` na competência da data de corte, ligada ao lançamento de abertura, mas **não li o texto do módulo de Ativo** para confirmar que isso não confunde a depreciação seguinte. Ficou **a conferir**, e a descrição da M7 diz isso.
- **A resposta do contador sobre o ano da virada** (**C384**, documento 188): sem ela, o desenho **recomenda** o corte no fim do ano fiscal e a migração real no meio do ano fica sem aprovação.
- **As cargas das revisões 72 e 73 que seguem pendentes por falta de dado** (as Tabelas 12 e 22 do eSocial, as janelas e os fusos de envio, os códigos de retorno do provedor de loja, a linha de WhatsApp da LGPD e a conferência da Tabela 04): não foram tocadas.
- **O T-SQL executado numa instância do SQL Server.**

# 4. Leituras minhas, para você corrigir

- **As permissões da migração não entraram.** A Q298-5 aprovou entidades, valores de enumeração e regras; **não falou de `Cad_Permissao`**. Escrevi no anexo que as ações (importar, validar, aplicar e reverter) são «leitura minha, a decidir». Se quiser, a próxima revisão acrescenta as ações à enumeração `Acao`, como foi feito para o template na revisão 75.
- **A dimensão contábil das contas migradas.** `Cad_Conta_Contabil` pode apontar para uma dimensão (dado da empresa), e a regra M3 diz que a referência que o destino não acha é **conflito**. Numa empresa nova, **toda conta com dimensão obrigatória** pode ficar de fora da carga. Deixei como **a conferir**; se isso for comum, a saída é cadastrar as dimensões antes (ou trazê-las no lote, linha a linha).
- **A `Area` é uma enumeração de sete valores** (cadastros, contabil, financeiro, estoque, ativo, fiscal, rh), e não um domínio aberto, porque o lote precisa saber **qual corte** (M1) se aplica. Uma área nova exigiria um valor novo na enumeração.
- **O `sistema_origem_migracao` não tem valor inicial.** Cada sistema de origem é cadastrado quando a migração é combinada.
- **Os campos de entidade e de código em texto** (`Entidade_Destino` e `Codigo_Legado`) declarei como `texto (200)`, porque entram na chave única do de-para (a regra do tamanho em chave única é a da Q287-1).
- **O motor nº 61 passa de 55% para 75%** no inventário (documento 246). É **estimativa minha** (sem carga, a conta é 50% dados e 50% regras): D / R = 85 / 65. O que falta: os adaptadores, a depreciação acumulada, a dimensão das contas, as permissões, a resposta do contador e a construção. **Grupo E passa a 82% e o total continua 78%**; os estados não mudam (30 completos, 33 parciais, nenhum não iniciado).

# 5. Perguntas para você

**Nenhuma nova.** Do documento 298 **não ficou nada aberto**: as seis perguntas foram aplicadas. A **C384** continua com o contador (documento 188, 380 itens). O que **você** pode fazer para destravar o resto: **dizer qual é o sistema anterior e enviar uma amostra da exportação**. O documento 14 ganhou a **D-N829**; os documentos 38, 246, 29 e 298 (versão 3) foram atualizados.

**Próximos números: D-N830, documento 300.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
