# Conferência da carga do documento 294 contra os módulos — Documento 296 (versão 3)

*Mlegate · ERP · Dicionário de dados · 08/12/2026*

*Versão 3 (08/12/2026): você escreveu **«consolidar»** e as sete perguntas **foram aplicadas na revisão 76 do dicionário** (documento 297; D-N826): **nenhuma entidade e nenhum campo novo**, **1.336 entidades, 15.766 campos e 4.010 chaves** (medidos por `audit.py`, iguais aos da revisão 75), **1.624 tabelas** no PostgreSQL 16, sem erro (`DDL-Revisao76.zip`). **Este documento passa a ser histórico da conferência**; o que vale está no arquivo 01, seção 47 (regras R1 a R19 e seção 47.4).*

*Versão 2 (08/12/2026): você escreveu **«Q296-1 a 7 seguir com a recomendação»** (**D-N825**). **Ficam aprovadas as sete perguntas.** **Entra no próximo «consolidar» (revisão 76), sem campo e sem entidade nova:** (1) o texto das regras (R15 para a comissão e o royalty, a regra de divisão do frete e a taxa de cartão, e a R5 com os **três tipos de referência**); (2) a **lista do template** passa de 7 a **8 linhas** (`Cad_Conta_Contabil` na ordem 15, depois do plano) e a primeira linha de `Cad_Template_Entidade_Campo_Excluido` (`Cad_Conta_Contabil.ID_Filial_Especifica`, motivo `referencia_a_dado`); (3) **um valor de enumeração** (`devolucao_entrada_item` passa a `devolucao_venda_item`) e os valores de `origem_componente_resultado` da seção 6; (4) a visão `familia` carregada **com o nível vazio**; (5) **um parâmetro novo**, `bi_frete_criterio_rateio` (valor, quantidade ou peso; carga: `valor`), para o rateio do frete da Q296-3. **Levada ao 188 a C383** (receita líquida e tributos sobre a venda; Q296-1). **Nada foi aplicado ao dicionário** nesta versão (aplicado depois, na versão 3).*

*Depois da revisão 75 você escolheu **«Conferir a carga do 294»**. Este documento é o resultado: li, nos arquivos de módulo do dicionário (revisão 75), o texto de Estoque, CRM e Vendas, Expedição, Contas a Pagar e Receber, Tesouraria e Contabilidade e Fiscal, e conferi **de onde vem cada componente do resultado** e **a lista do que pode ser exportado**. **Nada foi alterado no dicionário.** O que você aprovou (versão 2) entra no próximo «consolidar».*

# 1. Resumo

A **estrutura aprovada (10 entidades, 74 campos, 27 chaves) aguenta**, e **quatro dos nove componentes têm origem clara** no dicionário. Mas a conferência achou **oito pontos em que o documento 294 estava impreciso ou incompleto**, dois deles com efeito de desenho:

1. **O custo da venda** não vem de `Mov_Estoque_Custo_Medio`, e sim do **valor da própria saída de estoque** (`Mov_Estoque_Movimento_Item.Valor_Total`), que no modo mensal é **ajustado no fechamento**. O ajuste que eu desenhei (`ajuste_custo_fechamento`) **continua certo**, mas a fonte do `custo_produto` muda.
2. **A comissão e o royalty são provisionados no pedido**, antes da nota; o resultado do item nasce na nota. A regra R15 precisa dizer **de onde vem o valor**.
3. **O frete** é um custo **por embarque**, e o dicionário **não diz como dividir** entre os itens do embarque.
4. **A taxa de cartão não existe** no dicionário, fora do pagamento de loja. O documento 294 dizia que vinha do documento 177; **não vem** (o 177 só guarda o valor bruto).
5. **A lista do template** (Q294-4) tem **uma falta que faz o plano de contas não funcionar**: leva o cabeçalho (`Cad_Plano_de_Contas`) e **não leva as contas** (`Cad_Conta_Contabil`).
6. **A devolução** vem de `Mov_Devolucao_Venda_Item`, e não de «item da nota de devolução»; o valor `devolucao_entrada_item` da enumeração `Origem_Tipo` fica com **nome errado**.
7. **Os tributos** têm fonte clara (`Mov_Apuracao_Tributo_Item`, que **só aceita linha nova**, o que casa com o razão), mas **a definição de «receita líquida»** (o que entra e o que não entra) segue sem confirmação do contador.
8. **A visão «por família»** não pode ser carregada apontando para um nível, porque o nível da dimensão do produto **pertence a uma empresa** e tem nome livre.

**Perguntas para você: 7 (Q296-1 a Q296-7), todas com recomendação; respondidas em 08/12/2026 («seguir com a recomendação», D-N825).** A revisão 76 muda **só** o texto de regras, a carga (lista do template, uma exclusão de campo, as origens dos componentes e **um parâmetro novo**), **um valor de enumeração** e a visão `familia`; **nenhum campo e nenhuma entidade**.

# 2. Os componentes, um a um

| Componente | O que o 294 dizia | O que o dicionário diz (conferido) | Estado |
|---|---|---|---|
| `receita_liquida` | O valor do item na nota, sem os tributos sobre a venda | `Mov_Nota_Fiscal_Saida_Item.Valor_Total` é o valor **da nota, como emitido**. Há `Valor_Desconto_Item` (só o incondicional), `Valor_Desconto_Condicional_Item` e **`Valor_Total_Liquido`** (NT 2026.008: sem IBS, CBS e Imposto Seletivo; **opcional**). A nota também rateia **`Valor_Frete_Item`**, `Valor_Seguro_Item` e `Valor_Outras_Despesas_Item` **cobrados do cliente** | Origem clara; **uma dúvida** (Q296-1: o frete cobrado do cliente entra na receita?) |
| `tributo_sobre_venda` | ICMS, PIS, Cofins, ISS, CBS e IBS do item | **`Mov_Apuracao_Tributo_Item`**: uma linha por tributo e por item de nota (`Origem_Tipo = nota_fiscal_saida`, `ID_Item_Origem` = o item da nota, `ID_Imposto`, `Valor_Tributo`). **Uma correção gera linha nova de ajuste, nunca edição**, o que casa com o razão (R13). Nenhum valor de tributo mora no item da nota | **Origem clara.** O que **entra** (IPI não; ICMS-ST e Imposto Seletivo?) é a Q296-1 |
| `custo_produto` | O custo médio na data da venda (`Mov_Estoque_Custo_Medio`) | `Mov_Estoque_Custo_Medio` é só o **histórico do médio**. A **saída de estoque** gerada pela nota guarda o custo no **`Mov_Estoque_Movimento_Item.Valor_Total`** (quantidade × médio vigente, `Metodo_Valoracao = custo_medio`). O movimento aponta para o item do pedido (`Origem_Tipo = pedido_venda`) ou, na venda avulsa, para o **item da nota** (`venda_avulsa`); o consumo incluso num serviço (`consumo_servico`) aponta para o item da nota que o cobra | **Fonte corrigida** (seção 3.1) |
| `ajuste_custo_fechamento` | A diferença quando o fechamento do custo muda o médio usado | Confere: no modo **mensal**, o fechamento **ajusta retroativamente, uma única vez**, o `Valor_Total` das saídas do período; no modo **diário** não há ajuste. O fechamento é `Mov_Estoque_Fechamento_Custo_Medio` (`ID_Fechamento`) e o lançamento contábil já usa `Origem_Tipo = fechamento_estoque` com esse identificador | **Confere** |
| `comissao` | A comissão provisionada da venda | A **provisão nasce com o pedido** (não com a nota): `percentual × Valor_Total` do item do pedido, por beneficiário (`Mov_Pedido_Venda_Item_Comissao.Percentual_Comissao_Estimado`), em `Mov_Lote_Lancamento` com `Origem_Tipo = provisao_comissao_venda`. No **recebimento** a provisão é revertida em obrigação a pagar; **não existe valor «real» por item**. **Venda avulsa, sem pedido, não tem provisão** | **Precisa de regra** (seção 3.2; Q296-2) |
| `royalty` | O royalty do produto licenciado | Mesma lógica: `Mov_Pedido_Venda_Item.Percentual_Royalty_Estimado × Valor_Total`, provisionado no pedido | **Precisa de regra** (Q296-2) |
| `frete_venda` | O frete rateado da expedição, vindo do CT-e | O custo real é um **item de nota fiscal de entrada** (o CT-e do transportador) ligado ao embarque por `Mov_Expedicao_Saida_Custo_Frete` (com `Valor_Frete_Rateado` só quando a mesma nota cobre mais de um embarque). Com **contrato de frete** (`ID_Contrato`, Gestão de Contratos), o custo **não passa** por essa entidade. O item do embarque (`Mov_Expedicao_Saida_Item`) **liga ao item da nota de saída**. **Não há regra para dividir o frete do embarque entre os itens dele** | **Falta regra** (seção 3.3; Q296-3) |
| `taxa_cartao` | A taxa da transação de cartão (documento 177) | `Mov_Transacao_Cartao` (documento 177) guarda `Valor_Bruto`, datas, bandeira e NSU, **sem taxa nem valor líquido**. A única taxa gravada é `Mov_Pgto_Loja_Cobranca.Valor_Taxa` (pagamento de loja, PicPay e Celcoin). Na baixa do título só há `Valor_Desconto` e `Valor_Financeiro`, **sem campo que diga «taxa da credenciadora»** | **Sem fonte** para cartão de maquininha (seção 3.4; Q296-4) |
| `outra_despesa_venda` | O que for parametrizado como despesa de venda | Sem entidade ou parâmetro que diga o que é «despesa de venda» | **Sem fonte definida**; fica no domínio, sem origem automática |

# 3. Os pontos que mudam o desenho

## 3.1 O custo da venda

A saída de estoque gerada pela nota tem o valor **no próprio movimento**. O que muda no razão é só **a fonte do componente**: `custo_produto` lê o `Valor_Total` do `Mov_Estoque_Movimento_Item` da saída, e `ID_Origem_Componente` **grava qual item de movimento foi lido**. **Não há ambiguidade** quando a nota atende só parte de um pedido, porque o processo que gera a baixa conhece a nota e o movimento ao mesmo tempo e **grava o par no momento do nascimento do componente**. (O dicionário não tem chave direta entre o item da nota e o movimento: o movimento só guarda `Origem_Tipo` e `ID_Origem`, genéricos. Por isso o razão **não deve tentar descobrir o par depois**.) O ajuste do fechamento continua sendo um componente novo, calculado como a diferença entre o valor ajustado e o que já estava no razão.

**Serviço:** o item da nota de serviço tem `ID_Ordem_Servico_Item` e o consumo incluso entra como `consumo_servico`. **Não li** o texto da Produção sobre o custo apurado da ordem de serviço; a Q294-10 (um só componente `custo_produto`, com origens diferentes) continua valendo, **a conferir com a Produção**.

## 3.2 Comissão e royalty

A provisão existe **desde o pedido**, e o item de resultado nasce **na nota**. A regra R15 dizia «a comissão chega na provisão»; o certo é: **no nascimento do item de resultado, o componente `comissao` (e o `royalty`) é calculado com os percentuais congelados no item do pedido, sobre o valor do item da nota**. Assim a nota parcial (o item do pedido faturado em duas notas) **não duplica** nem esquece parte da comissão. Dois efeitos:

- **Venda avulsa** (sem pedido) **não tem comissão nem royalty provisionados** no dicionário; o resultado dela sai **sem esses dois componentes**, e o BI **avisa**.
- O que o dicionário chama de **valor real** da comissão **não existe por item**: o recebimento reverte a provisão em obrigação a pagar. O resultado **continua com a estimativa**, até você decidir se quer corrigir o componente no recebimento (estorno e novo lançamento, R13). Recomendo **não**: a comissão provisionada **é** o custo da venda.

## 3.3 Frete

O frete é um custo **por embarque**, e o embarque leva itens de vários pedidos e até de vários clientes. Para chegar ao **item**, falta uma regra de divisão. **Recomendo dividir pelo valor do item da nota de saída** (todo item tem valor; o peso nem sempre existe). Pode divergir da realidade para carga pesada e barata, e então um **parâmetro** passa a escolher valor, quantidade ou peso, **sem mudar o dicionário**. O custo chega **depois da venda**, o que o razão já comporta. **Frete com contrato** (Gestão de Contratos): **não li** o texto da Fase 6; fica **sem origem automática** até a conferência.

## 3.4 Taxa de cartão

O dicionário tem a **transação de cartão** (para o 1601 da EFD) e o **pagamento de loja**, e **só o segundo guarda a taxa**. O valor que a credenciadora desconta aparece no **extrato**, que o dicionário não lê. **Recomendo:** `taxa_cartao` **entra só com a taxa do pagamento de loja** (`Valor_Taxa`, que já segue a sua decisão de a taxa ser despesa no recebimento) e, para o cartão de maquininha, o **BI mostra «sem taxa»** até existir o dado; **não invento percentual**. O caminho depois é o extrato da credenciadora, o mesmo assunto da conciliação de cartão.

# 4. A lista do que pode ser exportado (Q294-4)

| Entidade da carga | Chave natural proposta no 294 | O que a conferência achou |
|---|---|---|
| `Cad_Plano_de_Contas` | `Nome_Plano`, `Vigencia_Inicio` | **Só o cabeçalho** (nome e finalidade). **As contas são `Cad_Conta_Contabil`** (mestre versionado: `ID_Plano_de_Contas`, `Codigo`, `ID_Conta_Pai`, `Hierarquia`, tipo e natureza), que **não está na lista**. Sem elas, o pacote leva um plano **vazio** e as regras que citam conta dão **conflito** (o exemplo da própria seção 3.4 do 294). **Falta incluir `Cad_Conta_Contabil`**, aplicada **depois do plano**, com a **conta-pai antes da filha** |
| `Cad_Conta_Contabil` (nova na lista) | `ID_Plano_de_Contas` (pelo nome), `Codigo`, `Vigencia_Inicio` | Tem dois campos que apontam para **dado da empresa**: **`ID_Filial_Especifica`** (a filial: **não vai**, motivo `referencia_a_dado`) e **`ID_Dimensao_Abertura_Obrigatoria`** (a dimensão contábil: **a conferir**, ver abaixo) |
| `Cad_Parametro_Vigente` | `ID_Parametro` (pelo valor), `Chave`, `Vigencia_Inicio` | Boa chave. **Risco:** os parâmetros por obrigação **já vêm das cargas do fornecedor** em todo tenant; o pacote os leva de novo. Se forem iguais, a aplicação dá `igual_ignorar`; se forem diferentes, cria **versão nova** do doador, **que pode ser provisória**. A **simulação mostra**, e a aprovação decide |
| `Cad_Regua_Aprovacao` | `Descricao`, `Vigencia_Inicio` | `ID_Empresa` é **a empresa de destino**: **não é exclusão**, é **troca** (o destino sempre usa a sua) |
| `Cad_Regua_Faixa` | A régua, `Ordem`, `Vigencia_Inicio` | Confere; `Cad_Regua_Aprovador` fica **de fora**, como já estava |
| `Cad_Motor_Regra` | `ID_Area_Negocio` (pelo valor), `Descricao`, `Vigencia_Inicio` | **`Descricao` pode não ser única** (o motor tem prioridade, não nome). **A conferir** com a base real; sem chave segura o pacote dá conflito, **nunca duplica** (R5) |
| `Cad_Motor_Regra_Criterio` | A regra, o campo, `Operador`, `Valor` | **Aponta para quatro tipos de coisa:** `Cad_Classe_Sistema` (campo e parâmetro), `Cad_Aliquota`, `Cad_Dimensao_Contabil` e `Cad_Imposto` (no resultado). Ver a seção 5 |
| `Cad_Motor_Regra_Resultado` | A regra, `Tipo_Resultado`, `Valor` | `ID_Imposto` aponta para `Cad_Imposto` (catálogo) |

# 5. Três tipos de referência dentro de um pacote

O que **as regras citam** se divide em três, e a R5 precisa dizer **o que fazer com cada um**:

| Tipo | Exemplos | Como o destino resolve |
|---|---|---|
| **Está no pacote** | A regra e os seus critérios; a régua e as faixas; a conta e a conta-pai | Pelo próprio pacote, na ordem de aplicação |
| **Catálogo que todo tenant recebe do fornecedor** | `Cad_Classe_Sistema` (domínio e código), `Cad_Imposto` (sigla), `Cad_Aliquota` (imposto, ente, estado ou município, vigência) | Pela **chave natural** do catálogo; **não achou, conflito** (o pacote **não cria** catálogo regulatório) |
| **Dado da empresa de destino** | `Cad_Empresa`, `Cad_Filial`, `Cad_Dimensao_Contabil` | A empresa é a **escolhida na aplicação**; **filial** e **dimensão** só se existirem com o mesmo código; **senão conflito** |

**`Cad_Dimensao_Contabil`** é cadastro **da empresa**, e a regra de classificação e a conta podem apontá-la. **Recomendo não levá-la** na carga inicial: a regra que cita uma dimensão que o destino não tem dá **conflito** e fica de fora, com o motivo na tela. Quando o onboarding mostrar que isso trava muita coisa, a dimensão entra **linha a linha**, sem mudar o dicionário.

# 6. As outras conferências

- **Devolução (R14).** A fonte é `Mov_Devolucao_Venda_Item` (`ID_Nota_Item`, `Quantidade_Devolvida`, `Valor_Devolvido`), da devolução **de venda**, e não um «item da nota de devolução». O valor **`devolucao_entrada_item`** de `Mov_Resultado_Venda_Item.Origem_Tipo` **passa a `devolucao_venda_item`**. É **a única mudança de enumeração**.
- **Visão «por família».** `Cad_Produto_Servico_Dimensao_Nivel` tem **`ID_Empresa`** e `Nome_Nivel` **livre** (família, classe, marca são nomes que **cada empresa** cria). A carga **não pode** apontar a visão `familia` para um nível. **Recomendo carregar a visão `familia` com o nível vazio**, e a tela **pergunta qual nível** (a mesma tela escolhe o nível da `dimensao_produto` em qualquer visão); a `Cad_Bi_Visao` **não ganha** empresa.
- **Receita líquida (Q294-9).** Os tributos vêm da apuração por item e a **definição de quais entram** (ICMS-ST? Imposto Seletivo? o crédito de PIS e Cofins e de CBS e IBS **não** é dedução do item) **é matéria do contador**. A Q296-1 propõe levar **uma pergunta de conferência ao documento 188**, e **só se você disser sim**.
- **Origens dos componentes (`origem_componente_resultado`).** Os oito valores que eu carreguei: `nota_saida`, `custo_medio`, `fechamento_custo`, `provisao_comissao`, `royalty_licenca`, `rateio_cte`, `taxa_transacao_cartao`, `parametrizacao`. Conferidos contra o texto: **`custo_medio` passa a `movimento_estoque_item`** (o item do movimento de saída), **`provisao_comissao` e `royalty_licenca` ficam, com `ID_Origem_Componente` = o item do pedido**, **`rateio_cte` fica**, **`taxa_transacao_cartao` passa a `taxa_pgto_loja`** e **`nota_saida` passa a `apuracao_tributo_item`** para os tributos (a receita continua `nota_saida`). Valores novos: **`devolucao_venda_item`**. É texto de carga, **sem mudar campo**.

# 7. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q296-1 | **O que entra em «receita líquida» e em «tributo sobre a venda»?** O frete, o seguro e as outras despesas **cobrados do cliente na nota** (`Valor_Frete_Item` e outros) entram na receita? E, nos tributos, o ICMS-ST e o Imposto Seletivo entram, além de ICMS, PIS, Cofins, ISS, CBS e IBS? **Levar uma pergunta de conferência ao 188?** | **Frete, seguro e outras despesas cobrados: entram na receita** (são receita do item). **Tributos: os seis do 294**; ICMS-ST (recolhido por conta de terceiro) e Imposto Seletivo (**a conferir**) ficam **fora** até o contador responder. **Levar ao 188: sim**, é a única forma de fechar a definição **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |
| Q296-2 | **Comissão e royalty no resultado:** calculados **no nascimento do item de resultado, com os percentuais congelados do pedido, sobre o valor do item da nota** (a nota parcial não duplica). **Venda avulsa:** sem componente e com aviso no BI. **Recebimento:** não corrige o componente. | **Sim aos três.** A comissão provisionada é o custo da venda; corrigir no recebimento mistura caixa e competência **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |
| Q296-3 | **Frete:** dividir o custo do embarque entre os itens **pelo valor do item da nota de saída**, com um parâmetro que troque para quantidade ou peso depois? Frete **com contrato** fica sem origem automática até eu ler a Fase 6? | **Sim e sim.** Valor sempre existe; o parâmetro cobre a exceção sem mudar o dicionário **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |
| Q296-4 | **Taxa de cartão:** o componente `taxa_cartao` **entra só com a taxa do pagamento de loja** (`Valor_Taxa`); para cartão de maquininha, o BI mostra «sem taxa» **até existir o dado** (o extrato da credenciadora), **sem percentual inventado**? | **Sim.** Inventar a taxa **distorce a margem** e o dicionário não tem de onde tirá-la **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |
| Q296-5 | **Lista do template:** **incluir `Cad_Conta_Contabil`** (depois do plano, conta-pai antes da filha, sem `ID_Filial_Especifica`) e **deixar `Cad_Dimensao_Contabil` de fora** da carga inicial? E a R5 passa a dizer os **três tipos de referência** (seção 5)? | **Sim.** Sem as contas o plano é um cabeçalho vazio. A dimensão entra depois, se o onboarding pedir **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |
| Q296-6 | **Origens e enumeração:** trocar `devolucao_entrada_item` por **`devolucao_venda_item`** e ajustar os valores de `origem_componente_resultado` como na seção 6? | **Sim.** É texto de carga e **um valor de enumeração**; nenhum campo **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |
| Q296-7 | **Visão «por família»:** carregar **com o nível vazio**, e a tela pergunta qual nível usar? | **Sim.** O nível é nome livre **de cada empresa**; um nível fixo na carga estaria sempre errado **Respondida em 08/12/2026 (D-N825): seguir a recomendação.** |

# 8. O que eu não li

- **A Produção** (custo apurado da ordem de serviço, para o `custo_produto` do serviço) e **a Gestão de Contratos** (frete com contrato, Fase 6): ficam **sem conferência**.
- **A base real**: não há dados de Mlegate no dicionário. A unicidade da `Descricao` do `Cad_Motor_Regra` **é leitura minha** e só se confirma com regras reais.
- **A norma:** nenhuma fonte externa. O que digo sobre **receita líquida**, ICMS-ST e Imposto Seletivo **é conceito geral, não conferido**.
- **Os módulos li por busca de entidade**, e **não inteiros**; uma regra escrita só em nota de rodapé pode ter escapado.

# 9. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N824 | Pedido de Alberto (08/12/2026): **«Conferir a carga do 294»**. **Efeito:** abre o documento 296, **sem alterar o dicionário** (continua a revisão 75). Achados: a fonte do custo (`Mov_Estoque_Movimento_Item`), a comissão e o royalty provisionados no pedido, o frete sem regra de divisão, a taxa de cartão sem fonte, a falta de `Cad_Conta_Contabil` na lista do template, a devolução vinda de `Mov_Devolucao_Venda_Item` e a visão «por família». **Sete perguntas (Q296-1 a Q296-7)**, no documento 38, seção 1.67 | Pedido de 08/12/2026 |
| D-N825 | Resposta de Alberto (08/12/2026): **«Q296-1 a 7 seguir com a recomendação»**. **Efeito:** ficam aprovadas as sete perguntas; entram no próximo «consolidar» o texto das regras (R5 e R15 e a divisão do frete), a lista do template com `Cad_Conta_Contabil` (8 linhas) e a exclusão de `ID_Filial_Especifica`, `devolucao_venda_item` no lugar de `devolucao_entrada_item`, os valores de `origem_componente_resultado` da seção 6, a visão `familia` com o nível vazio e o parâmetro `bi_frete_criterio_rateio`; **levada ao 188 a C383** (Q296-1) | Q296-1 a Q296-7 |

**Próximos números: D-N827, documento 298.** (A D-N826 e o documento 297 registram a consolidação da revisão 76.)

*Mlegate · Alberto Beyeler · Dezembro de 2026*
