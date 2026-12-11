# Consolidação da Revisão 76 — Documento 297

*Mlegate · ERP · Dicionário de dados · 08/12/2026*

*Alberto escreveu «consolidar» depois de aprovar as sete perguntas do documento 296 (D-N825). Este documento diz o que entrou no dicionário, o que não entrou e onde eu li o seu «seguir com a recomendação» de um jeito que você deve conferir.*

# 1. Resumo

A **revisão 76** aplica a conferência da carga do documento 294: **nenhuma entidade nova e nenhum campo novo**. Mudam o **texto das regras** (a R5, a R14 e a R15 foram reescritas; entram a R18, do frete, e a R19, da taxa de cartão), **um valor de enumeração**, a **carga** (a lista do template passa de 7 a 8 linhas, entra a primeira exclusão de campo, os valores de `origem_componente_resultado` mudam e a visão `familia` fica com o nível vazio) e **um parâmetro novo**, `bi_frete_criterio_rateio`. A seção 47.4 do anexo, nova, diz **de onde vem cada componente** do resultado.

Contagem **medida pelo programa de auditoria** (`audit.py`) sobre os 14 arquivos de módulo. A previsão do documento 296 (estrutura igual à da revisão 75) **se confirmou**:

| Medida | Revisão 75 | Revisão 76 | Diferença |
|---|---|---|---|
| Entidades | 1.336 | **1.336** | 0 |
| Campos | 15.766 | **15.766** | 0 |
| Campos de referência (FK) | 4.010 (4.008 para entidade) | **4.010** (4.008 para entidade) | 0 |
| Entidades mestres | 288 | **288** | 0 |
| Domínios em `Cad_Classe_Sistema` | 406 | **406** | 0 |
| Tabelas físicas | 1.624 | **1.624** | 0 |

**Nenhum erro de integridade**, e a saída do `audit.py` é **idêntica, linha por linha, à da revisão 75** (os mesmos 45 domínios sem campo e as mesmas 8 entidades isoladas, que já existiam). Módulo tocado: **só a Fase 0** (arquivo 01, **revisão 112**, anexo 47). Os outros 13 arquivos **não foram alterados**.

**DDL regerado e executado numa instância nova do PostgreSQL 16, sem erro:** 1.624 tabelas, 4.297 chaves estrangeiras, 4.700 índices (fora os das chaves primárias e únicas), 2.287 CHECK, 575 chaves únicas e 13.572 comentários, **os mesmos números da revisão 75**. O que mudou no banco é **uma só coisa**: o CHECK de `Mov_Resultado_Venda_Item.Origem_Tipo` agora aceita `devolucao_venda_item` no lugar de `devolucao_entrada_item` (conferi o texto do CHECK na instância). Alguns comentários de coluna mudaram de texto. O T-SQL foi gerado e **não foi executado no SQL Server**. Pacote: `DDL-Revisao76.zip`.

# 2. O que entrou

**Fase 0, anexo 47 (arquivo 01, revisão 112).** Título do anexo passa a «Documentos 294 e 296 … (revisões 75 e 76)»; seção 47.1 agora com as regras **R1 a R19**; seção 47.2 com duas descrições e uma enumeração mudadas; seção 47.3 com a carga; **seção 47.4 nova**.

| Onde | O quê | Origem |
|---|---|---|
| Regra R5 | Passa a dizer os **três tipos de referência**: o que está no pacote, o catálogo que todo tenant recebe do fornecedor (`Cad_Classe_Sistema`, `Cad_Imposto`, `Cad_Aliquota`) e o dado da empresa de destino (empresa, filial, dimensão contábil) | Q296-5 |
| Regra R14 | A devolução vem de `Mov_Devolucao_Venda_Item` (`ID_Nota_Item`, `Quantidade_Devolvida`, `Valor_Devolvido`) e a origem se chama `devolucao_venda_item` | Q296-6 |
| Regra R15 | Diz **de onde vem cada componente**: receita (inclui o frete, o seguro e as outras despesas cobrados do cliente), tributos (`Mov_Apuracao_Tributo_Item`: ICMS, PIS, Cofins, ISS, CBS e IBS; IPI, ICMS-ST e Imposto Seletivo fora), custo (`Valor_Total` do item do movimento de estoque, com o par gravado no nascimento), comissão e royalty (percentuais congelados no pedido, sobre o valor do item da nota; venda avulsa sem componente e com aviso; o recebimento não corrige) | Q296-1; Q296-2 |
| Regra R18 (nova) | O frete do embarque é rateado entre os itens do embarque pelo parâmetro `bi_frete_criterio_rateio` (`valor`, `quantidade` ou `peso`; a carga é `valor`); frete com contrato sem origem automática | Q296-3 |
| Regra R19 (nova) | A taxa de cartão só nasce com `Mov_Pgto_Loja_Cobranca.Valor_Taxa`; cartão de maquininha mostra «sem taxa» no BI; sem percentual inventado | Q296-4 |
| `Mov_Resultado_Venda_Item.Origem_Tipo` | O valor **`devolucao_entrada_item` passa a `devolucao_venda_item`**; a descrição de `ID_Origem` acompanha | Q296-6 |
| `Mov_Resultado_Venda_Item_Componente` | As descrições de `ID_Origem_Componente_Tipo` e `ID_Origem_Componente` dizem o que cada uma guarda | Q296-6 |
| `Cad_Bi_Visao_Nivel.ID_Nivel_Dimensao_Produto` | A descrição diz que, na visão `familia`, o nível fica **vazio** na carga e a tela pergunta qual usar | Q296-7 |
| Fase 0, cabeçalho | Nota da **revisão 112** (a revisão 76 do dicionário) | |

**Carga (Carga76), descrita nas seções 47.3 e 47.4 do arquivo 01.** Como nas revisões 72 a 75, a carga está **documentada no anexo**; não gerei pacote de arquivos CSV, porque as linhas são provisórias.

| Tabela | O que mudou |
|---|---|
| `Cad_Template_Entidade_Exportavel` | **8 linhas** (era 7): entra `Cad_Conta_Contabil`, grupo `plano_contas`, na **ordem 15**, depois do plano; a conta-pai antes da filha |
| `Cad_Template_Entidade_Campo_Excluido` | **1 linha** (era vazia): `Cad_Conta_Contabil.ID_Filial_Especifica`, motivo `referencia_a_dado` |
| `Cad_Classe_Sistema` (domínio `origem_componente_resultado`) | Passa a 10 valores: `nota_saida`, `apuracao_tributo_item`, `movimento_estoque_item`, `fechamento_custo`, `provisao_comissao`, `royalty_licenca`, `rateio_cte`, `taxa_pgto_loja`, `parametrizacao` e `devolucao_venda_item`; **saem** `custo_medio` e `taxa_transacao_cartao` |
| `Cad_Bi_Visao_Nivel` | A visão `familia` continua com o seu nível de `dimensao_produto`, mas com o **nível da dimensão vazio**; ainda são 8 níveis |
| `Cad_Classe_Sistema` (domínio `parametro_vigente`) | **1 valor novo**: `bi_frete_criterio_rateio` |
| `Cad_Parametro_Vigente` | **1 linha**: `bi_frete_criterio_rateio`, chave `*`, valor `valor`, de 08/12/2026 a 31/12/9999, **provisória** (dono: Financeiro) |

**`Cad_Dimensao_Contabil` ficou fora da lista**, como você aprovou (Q296-5).

# 3. O que não entrou

- **A construção** do multi-tenant e do BI: continua no fim do roteiro (Q246-6).
- **O custo do serviço** (a Produção) e o **frete com contrato** (a Gestão de Contratos, Fase 6): **não li** esses textos; ficam sem conferência e o frete com contrato fica sem origem automática.
- **A chave natural de cada linha da lista** contra o texto do módulo (a `Descricao` do `Cad_Motor_Regra` pode não ser única): **leitura minha**, só se confirma com regras reais.
- **As outras exclusões de campo** da lista, que se cadastram quando se confere o conteúdo de cada entidade.
- **A definição de «receita líquida» e dos tributos sobre a venda:** o BI usa a definição do documento 296 **como provisória**, até o contador responder a **C383** (documento 188).
- **`outra_despesa_venda`** continua sem fonte (fica no domínio, sem origem automática).
- **O T-SQL executado numa instância do SQL Server.**
- **As cargas das revisões 72 e 73 que seguem pendentes por falta de dado** (as Tabelas 12 e 22 do eSocial, as janelas e os fusos de envio, os códigos de retorno do provedor de loja, a linha de WhatsApp da LGPD e a conferência da Tabela 04): não foram tocadas.

# 4. Leituras minhas, para você corrigir

- **O parâmetro `bi_frete_criterio_rateio`.** Você aprovou «um parâmetro» sem eu dizer o dono nem o tipo. Escolhi **dono Financeiro**, tipo **texto** e chave `*` (vale para toda a empresa), com início em 08/12/2026, e marquei a linha como **provisória**. Se o dono for outro (por exemplo, Expedição), é troca de texto na carga.
- **A conta com dimensão obrigatória.** `Cad_Conta_Contabil` tem o campo `ID_Dimensao_Abertura_Obrigatoria`, que aponta para a dimensão contábil, e a dimensão **não vai no pacote** (Q296-5). Pela R5 (dado da empresa de destino), a conta cuja dimensão o destino não tem **dá conflito e fica de fora**. Isto pode derrubar **todas as contas com dimensão obrigatória** num tenant novo. Deixei como **a conferir no onboarding**; se a conta com dimensão obrigatória for comum, a saída é levar a dimensão **linha a linha**, sem mudar o dicionário. **Não é pergunta nova**: só me diga se prefere já levar a dimensão agora.
- **O texto da R15 sobre a receita.** O «seguir com a recomendação» da Q296-1 incluiu o frete, o seguro e as outras despesas **cobrados do cliente** na receita; escrevi assim e marquei no 47.4 que a definição segue provisória até a C383. Se o contador disser que o frete cobrado é receita de serviço de transporte e não do item, o texto muda **sem mexer na estrutura**.
- **O motor nº 14 passa de 70% para 80% e o nº 15 de 65% para 75%** no inventário (documento 246). É **estimativa minha** (40% dados, 40% regras, 20% cargas): nº 14 com D / R / C = 90 / 80 / 50 (a lista ganhou as contas e a primeira exclusão; faltam a chave natural conferida e a construção) e nº 15 com 85 / 80 / 40 (cada componente tem fonte conferida; faltam o custo do serviço, o frete com contrato, a C383 e a construção). **Grupo A passa a 82% e o total continua 78%**; os estados não mudam (30 completos, 33 parciais, nenhum não iniciado).

# 5. Perguntas para você

**Nenhuma nova.** Do documento 296 **não ficou nada aberto**: as sete perguntas foram aplicadas. A **C383** continua com o contador (documento 188, 379 itens). O documento 14 ganhou a **D-N826**; os documentos 38, 246, 29, 296 (versão 3) e 294 (nota) foram atualizados.

**Próximos números: D-N827, documento 298.**

*Mlegate · Alberto Beyeler · Dezembro de 2026*
