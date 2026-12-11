# Desenho do isolamento multi-tenant, do template de configuração e do BI de ganho ou perda — Documento 294 (versão 3)

*Versão 3 (08/12/2026): você escreveu **«consolidar»** e o desenho **foi aplicado na revisão 75 do dicionário** (documento 295; **1.336 entidades, 15.766 campos e 4.010 chaves**, medidos por `audit.py`; **1.624 tabelas** no PostgreSQL 16, sem erro; `DDL-Revisao75.zip`). **Uma correção ao que está escrito abaixo:** o `Cad_Permissao.Modulo` é texto livre e a `Acao` é uma enumeração **sem «consultar»**; entraram os módulos `bi` (ação `visualizar`, que já existia) e `template_configuracao` e **três ações novas** (`exportar_template`, `simular_template` e `aplicar_template`), e não «dois valores de `Modulo`» (**D-N823**). A **Q294-3** (texto da Fase 0, seção 6) foi aplicada. **Este documento passa a ser histórico do desenho**; o que vale está no arquivo 01, seção 47.* *Nota de 08/12/2026 (revisão 76, documento 297; D-N826): a conferência da carga (documento 296) mudou o texto das regras R5, R14 e R15, acrescentou a R18 (frete) e a R19 (taxa de cartão), trocou `devolucao_entrada_item` por `devolucao_venda_item` em `Mov_Resultado_Venda_Item.Origem_Tipo` e ajustou a carga; **nenhuma entidade ou campo mudou**. Onde este documento diz «custo médio» como fonte do custo, vale o documento 296: o custo vem do `Valor_Total` do item do movimento de estoque.*

*Versão 2 (08/12/2026): você respondeu **«Q294-1 a 14 seguir com as recomendações»** (**D-N822**). **Ficam aprovadas as catorze perguntas** e, com elas, **o desenho inteiro**: as **dez entidades, 74 campos e 27 chaves de campo**, os **cinco domínios** novos e os **dois valores** de `Cad_Permissao.Modulo` **entram no próximo «consolidar»** (se aprovado e aplicado: **1.336 entidades, 15.766 campos e 4.010 chaves**, conta minha). **Decidido:** um **banco (ou esquema) por tenant**, sem coluna de tenant; o **cadastro do tenant fica fora** do dicionário; a **carga inicial** da lista do template é a da Q294-4; **cópia solta** depois do rollout; **razão de resultado** só com lançamento novo; **margem de contribuição** como definição do ganho ou perda. **Sem pergunta aberta neste documento.** **Nada foi aplicado ao dicionário** (continua a revisão 74). **A conferência que ficou com você ou comigo:** a **Q294-3** (corrigir o texto da Fase 0, seção 6, **só texto**) **e a conferência dos componentes do resultado contra o texto dos módulos** entram **na consolidação**; **a definição de «receita líquida» (Q294-9) não foi ao contador (188)**, porque você não pediu: **continua à sua escolha**.*

*Versão 1 (08/12/2026): você escreveu **«vamos para os motores»** e, entre os motores com menos desenho do inventário (documento 246), escolheu **«Multi-tenant e BI (nº 14 e 15)»**. Este documento é o **desenho** dos dois, feito a partir do que você já decidiu (histórico de decisões, seções 14 e 18; princípios «Isolamento multi-tenant» e «Tudo é insumo de BI» do documento analítico e da visão geral). **Era uma proposta; agora está aprovada (versão 2), mas nada foi aplicado ao dicionário** (continua a revisão 74: **1.326 entidades, 15.692 campos e 3.983 chaves de campo**); entra só se você aprovar as perguntas da seção 6 e escrever «consolidar».*

Mlegate · Alberto Beyeler · Dezembro de 2026

# 1. Resumo

1. **O que já estava decidido (e eu não mudei).** (a) **Multi-tenant:** dado de negócio **nunca** cruza de um tenant (cliente) para outro; entre tenants só se exporta **regra de configuração**, nunca dado, e isso respeita a modalidade de fornecimento: no **on-premise** o compartilhamento é só **dentro** do grupo do próprio cliente; no **SaaS** as regras pertencem ao **fornecedor** (você) e o fornecedor nunca transfere dado do cliente. **Dentro do mesmo tenant**, as empresas do **mesmo Grupo Societário** podem compartilhar **cadastro inteiro** (plano de contas único, por exemplo), o que é coisa diferente do template. (b) **BI:** **não** é o painel de gestão de cada módulo; mostra **ganho ou perda** por **visões independentes e trocáveis** (produto ou serviço, família, licenciado ou não, cliente, grupo econômico, mais e menos rentáveis dentro de um mesmo cliente, mix), **sem recalcular nada**, com o dado já **estruturado na origem**.
2. **O que o dicionário já tem:** o Grupo Societário e o compartilhamento de cadastro (3 entidades), o escopo de acesso por usuário, o catálogo de dado sensível, a auditoria universal (3 entidades), o motor de regras, a régua de aprovação, o histórico de custo médio e a dimensão do produto (classe, família, licenciamento, marca). **O que não tem:** nenhuma entidade de **template de configuração** nem de **resultado por venda** (o inventário marca o nº 14 em 20% e o nº 15 em 10%).
3. **O que proponho:** **dez entidades novas, 74 campos e 27 chaves de campo.** **Multi-tenant e template (6 entidades, 47 campos):** `Cad_Template_Entidade_Exportavel` (8), `Cad_Template_Entidade_Campo_Excluido` (4), `Mov_Template_Pacote` (12), `Mov_Template_Pacote_Item` (5), `Mov_Template_Aplicacao` (10) e `Mov_Template_Aplicacao_Item` (8). **BI (4 entidades, 27 campos):** `Cad_Bi_Visao` (5), `Cad_Bi_Visao_Nivel` (5), `Mov_Resultado_Venda_Item` (9) e `Mov_Resultado_Venda_Item_Componente` (8). Mais **cinco domínios novos** em `Cad_Classe_Sistema` e dois valores novos em `Cad_Permissao.Modulo`. **Se tudo for aprovado:** **1.336 entidades, 15.766 campos e 4.010 chaves de campo** (conta minha, a conferir na consolidação).
4. **A ideia central do multi-tenant:** o **isolamento não vira coluna** em cada tabela. Proponho **um banco (ou esquema) por tenant**, de modo que um tenant **não tem como enxergar** outro (seção 3.1). O dicionário só ganha o que o **template** precisa: uma **lista permitida** do que pode ser exportado (tudo o que não está na lista **nunca** sai), o **pacote** exportado e a **aplicação** do pacote, sempre com **simulação antes** e **registro na auditoria**.
5. **A ideia central do BI:** um **razão de resultado por item vendido**, que só recebe **lançamentos novos** (como o razão contábil): a receita, os tributos sobre a venda, o custo, a comissão, o royalty, o frete e o ajuste do custo no fechamento entram como **componentes** do item. **Nada é recalculado**: o que muda depois vira **componente de ajuste**. As **visões** são só a **lista ordenada de níveis de agrupamento**, escolhida na tela.
6. **Para você:** as **catorze perguntas** (seção 6) foram **respondidas em 08/12/2026** (D-N822: seguir as recomendações); **nenhuma ficou aberta**. **Para o contador:** nenhuma pergunta nova obrigatória; a definição de **receita líquida** (Q294-9) é minha leitura e pode ir ao 188 se você quiser conferir. **Quando construir** não muda: o inventário (Q246-6) já dizia que o multi-tenant e o BI **fecham o roteiro**; este documento fecha o **desenho**, e a **construção** fica na fase prevista.

# 2. O que o dicionário já tem

| O que existe (revisão 73 do DDL, 1.614 tabelas) | Para que serve aqui |
|---|---|
| `Cad_Empresa` (só `ID_Empresa` na chave estável; os dados cadastrais ficam no participante da matriz), `Cad_Filial` | A **empresa** é a pessoa jurídica do grupo. **A Fase 0, seção 6, diz «Empresa é o tenant operacional»**, o que **não bate** com a sua decisão (o tenant é o **cliente**, que tem várias empresas): ver Q294-3 |
| `Cad_Grupo_Societario`, `Cad_Grupo_Societario_Membro`, `Cad_Grupo_Societario_Cadastro_Compartilhado` | O **compartilhamento dentro do tenant** (plano de contas único etc.): **cadastro único, lido por várias empresas**. **Não muda** |
| `Cad_Usuario_Escopo` (filial, departamento, local de estoque, produto, classificação do produto, dimensão contábil) | Limita **o que cada usuário enxerga**. O BI **obedece** esse escopo (R17) |
| `Cad_Dado_Sensivel`, `Mov_Acesso_Dado_Sensivel` | Catálogo de campo sensível da LGPD. O pacote do template **nunca** leva campo sensível (R3) |
| `Mov_Auditoria_Evento`, `Mov_Auditoria_Alteracao`, `Mov_Auditoria_Consulta` | A **auditoria universal** (MO-01). Toda exportação, simulação, aplicação e reversão do template **gera evento** aqui (R9) |
| `Cad_Motor_Regra`, `Cad_Motor_Regra_Criterio`, `Cad_Motor_Regra_Resultado`, `Cad_Regua_Aprovacao`, `Cad_Regua_Faixa`, `Cad_Regua_Aprovador`, `Cad_Parametro_Vigente`, `Cad_Plano_de_Contas` | O que **é regra de configuração** e, portanto, candidato a sair no pacote (seção 3.2) |
| `Cad_Produto_Servico_Dimensao_Nivel` (com nível-pai), `Cad_Produto_Servico_Dimensao_Valor` e a **vigência** do valor | A **família, a classe, o licenciamento e a marca** do produto, **com vigência**: o BI **lê** daqui, não copia |
| `Cad_Grupo_Economico`, `Cad_Grupo_Economico_Membro` (**com vigência**) | O **grupo econômico do cliente em cada data**: a visão por grupo econômico lê daqui (Q294-11) |
| `Mov_Nota_Fiscal_Saida_Item` (inclui `Valor_Total` e `Valor_Total_Liquido`), `Mov_Estoque_Custo_Medio` (custo médio por produto, filial e data), `Mov_Estoque_Fechamento_Custo_Medio`, `Mov_Pedido_Venda_Item_Comissao`, `Mov_Expedicao_Saida_Custo_Frete` | **De onde vêm os componentes** do resultado: valor da venda, custo, ajuste de fechamento, comissão e frete (seção 3.6) |
| `Cad_Documento` (GED) | Guarda o **arquivo do pacote** exportado, com retenção e hash |

**O que não existe:** nenhuma tabela de tenant, de template, de pacote, de resultado por venda, de visão de BI. O dicionário também **não traz** coluna de tenant em tabela nenhuma (e a proposta é que continue assim).

# 3. Desenho

## 3.1 Onde mora o isolamento entre tenants (sem entidade)

**Proposta (Q294-1):** cada **tenant** tem o **seu próprio banco de dados** (ou, no mínimo, o seu próprio esquema), e a aplicação se liga ao banco do tenant **na entrada** (login). Não existe coluna `ID_Tenant` nas **1.614 tabelas**, e **nenhuma consulta** consegue cruzar tenants, porque o outro tenant **não está no mesmo banco**. É por isso que a sua regra «dado de negócio nunca cruza tenants» fica **garantida pela estrutura**, e não por um filtro que alguém pode esquecer numa consulta nova.

- **On-premise:** é a instalação do cliente, **um tenant só**; o banco é dele. Nada a fazer além de **não exportar para fora** o pacote do template (R4).
- **SaaS:** o fornecedor mantém **um banco por cliente** e uma **camada de controle própria** (cadastro dos clientes, contrato, cobrança, versão do ERP instalada), que **não é o dicionário do ERP**: é o painel do fornecedor, como o login e a senha, que o dicionário já deixa na camada de aplicação (Q294-2).
- **A modalidade de fornecimento** (`on_premise` ou `saas`) é **um parâmetro do sistema** (como os de `Cad_Parametro_Vigente`, leitura minha), lido pelo template para decidir **para onde o pacote pode ir** (R4).

**O que isso custa:** mais bancos para operar e atualizar (cada tenant recebe a versão do dicionário em separado). **O que evita:** o risco de vazamento entre clientes por erro de filtro e a necessidade de o ERP inteiro carregar uma coluna a mais em todas as chaves. **A alternativa** (uma coluna `ID_Tenant` em tudo, num banco só) está na Q294-1.

## 3.2 A lista permitida do que pode ser exportado: `Cad_Template_Entidade_Exportavel` (8 campos) e `Cad_Template_Entidade_Campo_Excluido` (4 campos)

**Regra de ouro (R1): o que não está na lista não sai.** Em vez de classificar as 1.326 entidades (e esquecer uma), o catálogo diz **só o que pode sair**, como o `Cad_Dado_Sensivel` diz só o que é sensível. É o mesmo padrão (catálogo por entidade e campo).

**`Cad_Template_Entidade_Exportavel`** — uma linha por entidade que pode ir no pacote. **Vigência: sim** (a lista muda com as revisões do dicionário).

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Template_Entidade_Exportavel` | identificador | |
| `Entidade` | texto | Nome da entidade, como no dicionário (ex.: `Cad_Motor_Regra`) |
| `ID_Grupo_Exportacao` | referência (Cad_Classe_Sistema, domínio `grupo_exportacao_template`) | O agrupador que o usuário escolhe na tela: motor de regras, régua de aprovação, parâmetros por obrigação, plano de contas… O domínio é aberto |
| `Ordem_Aplicacao` | número | Quem vem antes de quem na aplicação (a régua depende das contas, por exemplo). O pacote **respeita** essa ordem (R5) |
| `Chave_Natural` | texto | Os campos que identificam o registro **no destino** sem usar o identificador numérico (código, nome, versão). **É por ela que se casa** o que já existe (R5) |
| `Vigencia_Inicio` | data | Primeiro dia em que esta versão vale |
| `Vigencia_Fim` | data | Último dia (inclusive); 31/12/9999 quando em aberto |
| `Motivo_Vigencia` | texto, opcional | |

**`Cad_Template_Entidade_Campo_Excluido`** — campos que **nunca** vão, mesmo na entidade permitida. **Vigência: não.**

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Campo_Excluido` | identificador | |
| `ID_Template_Entidade_Exportavel` | referência (Cad_Template_Entidade_Exportavel) | |
| `Campo` | texto | O campo que fica de fora |
| `ID_Motivo_Exclusao` | referência (Cad_Classe_Sistema, domínio `motivo_exclusao_template`) | `identifica_pessoa`, `dado_de_negocio`, `referencia_a_dado`, `segredo` (o domínio é aberto) |

**Carga inicial proposta (Q294-4):** `Cad_Motor_Regra`, `Cad_Motor_Regra_Criterio`, `Cad_Motor_Regra_Resultado`, `Cad_Regua_Aprovacao`, `Cad_Regua_Faixa` (**sem** `Cad_Regua_Aprovador`, que aponta para **pessoas**), `Cad_Parametro_Vigente` e `Cad_Plano_de_Contas`. O resto entra **linha a linha**, quando alguém precisar, sem mudar o dicionário.

## 3.3 O pacote exportado: `Mov_Template_Pacote` (12 campos) e `Mov_Template_Pacote_Item` (5 campos)

O pacote é a **foto da configuração de uma empresa real** (a «realidade momentânea» da sua decisão, seção 14: nada de template estático mantido à parte). O conteúdo vai num **arquivo** guardado no **GED** (com hash); as duas tabelas só **registram** o que foi gerado.

**`Mov_Template_Pacote`** — **Vigência: não** (é um registro de evento).

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Template_Pacote` | identificador | |
| `ID_Empresa_Origem` | referência (Cad_Empresa) | A empresa «doadora» |
| `ID_Usuario` | referência (Cad_Usuario) | Quem gerou |
| `Data_Hora_Geracao` | data e hora | |
| `Escopo` | enumeração {total, parcial} | Parcial: só alguns grupos de exportação (cada um tem a sua linha em `Mov_Template_Pacote_Item`) |
| `Tipo_Destino` | enumeração {mesmo_grupo_societario, outro_tenant} | Decide as travas da R4 |
| `Modalidade_Fornecimento` | enumeração {on_premise, saas} | **Copiada do parâmetro** no momento da geração, para a auditoria |
| `Versao_Dicionario` | texto | A revisão do dicionário do pacote. Pacote de revisão diferente **só se aplica em simulação** (R6) |
| `Hash_Pacote` | texto | Impressão do arquivo; a aplicação confere (R7) |
| `ID_Documento` | referência (Cad_Documento) | O arquivo do pacote no GED |
| `Situacao` | enumeração {gerado, cancelado} | Pacote cancelado **não pode ser aplicado** |
| `Observacao` | texto, opcional | |

**`Mov_Template_Pacote_Item`** — uma linha por entidade do pacote.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Pacote_Item` | identificador | |
| `ID_Template_Pacote` | referência (Mov_Template_Pacote) | |
| `ID_Template_Entidade_Exportavel` | referência (Cad_Template_Entidade_Exportavel) | |
| `Quantidade_Registros` | número | |
| `Hash_Item` | texto | Para a conferência por item |

## 3.4 A aplicação do pacote: `Mov_Template_Aplicacao` (10 campos) e `Mov_Template_Aplicacao_Item` (8 campos)

Aplicar um pacote **sempre** passa por uma **simulação** (o ERP mostra o que criaria, atualizaria, ignoraria e o que daria conflito) e só depois pela **aplicação**. A aplicação **nunca é retroativa** (R8). Serve para os dois usos da sua decisão: **onboarding** de empresa nova (de outro tenant, no SaaS, ou do mesmo grupo) e o **rollout dentro do Grupo Societário** («ajustar uma vez e implantar nas demais»).

**`Mov_Template_Aplicacao`** — **Vigência: não.**

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Template_Aplicacao` | identificador | |
| `ID_Template_Pacote` | referência (Mov_Template_Pacote) | |
| `ID_Empresa_Destino` | referência (Cad_Empresa) | |
| `ID_Usuario` | referência (Cad_Usuario) | |
| `Data_Hora` | data e hora | |
| `Modo` | enumeração {simulacao, aplicacao} | |
| `Vigencia_Inicio_Aplicacao` | data | O dia em que as regras importadas passam a valer **no destino**. Hoje ou futuro; nunca no passado (R8) |
| `ID_Aprovacao` | referência (Mov_Aprovacao_Instancia), opcional | **Só na aplicação**: a régua de aprovação existente (R10) |
| `Situacao` | enumeração {simulada, aplicada, parcial, revertida} | Parcial: parte dos itens deu conflito e ficou de fora |
| `ID_Aplicacao_Simulada` | referência (Mov_Template_Aplicacao), opcional | A simulação que a aplicação confirma |

**`Mov_Template_Aplicacao_Item`** — o que aconteceu com **cada registro** do pacote.

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Aplicacao_Item` | identificador | |
| `ID_Template_Aplicacao` | referência (Mov_Template_Aplicacao) | |
| `ID_Template_Entidade_Exportavel` | referência (Cad_Template_Entidade_Exportavel) | |
| `Chave_Natural_Valor` | texto | O valor da chave natural do registro do pacote |
| `Acao` | enumeração {criar, atualizar, igual_ignorar, conflito, ignorado_pelo_usuario} | |
| `ID_Registro_Destino` | referência genérica, opcional | O registro criado ou atualizado no destino |
| `ID_Evento_Auditoria` | referência (Mov_Auditoria_Evento), opcional | O evento da auditoria dessa alteração: **é por ele que se reverte** (R9) |
| `Motivo_Conflito` | texto, opcional | Ex.: «a conta 1.1.01 não existe no destino» |

## 3.5 Template e compartilhamento do Grupo Societário não se misturam

| | **Template (esta proposta)** | **Compartilhamento do Grupo Societário (já existe)** |
|---|---|---|
| O que é | **Cópia** de regra para outra empresa | **Um cadastro só**, lido por várias empresas |
| Entre quem | Empresas do mesmo grupo **ou** de tenants diferentes (SaaS) | Só empresas do **mesmo Grupo Societário**, no mesmo tenant |
| O que passa | Só **regra de configuração**, nunca dado | Cadastro inteiro ou em parte (plano de contas único) |
| Depois de aplicado | A empresa de destino **pode mudar** a sua cópia | A mudança vale para **todas** |
| Entidade | `Mov_Template_*` (nova) | `Cad_Grupo_Societario_Cadastro_Compartilhado` |

Se a mesma empresa **já compartilha** um cadastro (plano de contas único), o pacote **não** o leva (R11). **Depois do rollout, a cópia fica solta** (Q294-6): não há vínculo para «sincronizar de novo»; refazer é um **pacote novo**.

## 3.6 O BI: o resultado de cada item vendido

**Ideia:** o BI não calcula nada na hora. Cada item de venda que sai (e cada devolução) **gera um registro de resultado** com os **componentes** do ganho ou perda, **na data em que cada um acontece**. As visões são **agrupamentos** desses registros por **dimensões que já existem** (produto, família, licenciamento, cliente, grupo econômico). É a sua regra «sempre dado já estruturado na origem».

**`Mov_Resultado_Venda_Item`** (9 campos) — um por item de venda ou de devolução. **Vigência: não** (o que muda é um componente novo).

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Resultado_Venda_Item` | identificador | |
| `ID_Filial` | referência (Cad_Filial) | A filial que emitiu (a empresa sai dela) |
| `Origem_Tipo` | enumeração {nota_saida_item, devolucao_entrada_item, ajuste_fechamento} | |
| `ID_Origem` | referência genérica | O item da nota de saída, o item da nota de devolução ou o fechamento de custo |
| `ID_Produto_Servico` | referência (Cad_Produto_Servico) | |
| `ID_Participante_Cliente` | referência (Cad_Participante) | O cliente. O **grupo econômico e a família não são gravados**: saem da vigência (Q294-11) |
| `Data_Competencia` | data | A da emissão da nota (ou da devolução) |
| `ID_Moeda` | referência (Cad_Moeda) | A **moeda funcional** da empresa na competência (Q294-12) |
| `Quantidade` | número | Com sinal: devolução é negativa |

**`Mov_Resultado_Venda_Item_Componente`** (8 campos) — cada parcela do ganho ou perda. **Só entram linhas novas** (R13).

| Campo | Tipo | Regra |
|---|---|---|
| `ID_Componente` | identificador | |
| `ID_Resultado_Venda_Item` | referência (Mov_Resultado_Venda_Item) | |
| `ID_Tipo_Componente` | referência (Cad_Classe_Sistema, domínio `componente_resultado_venda`) | Valores iniciais na tabela abaixo; domínio aberto |
| `Valor` | número | **Com sinal** na moeda do item: a receita positiva, o custo e as despesas negativos |
| `Data_Registro` | data e hora | Quando o componente foi lançado (o custo de fechamento chega **depois** da venda) |
| `ID_Origem_Componente_Tipo` | referência (Cad_Classe_Sistema, domínio `origem_componente_resultado`) | A nota, o custo médio, o fechamento do custo, a provisão da comissão, o royalty, a expedição… |
| `ID_Origem_Componente` | referência genérica, opcional | O registro de origem |
| `ID_Componente_Estornado` | referência (própria), opcional | Se este componente **corrige** outro: aponta para o que corrige (R13) |

**O resultado do item** é a **soma dos componentes** (uma consulta, não uma coluna: **não se grava o resultado**, para ele nunca ficar velho).

**Componentes iniciais (Q294-9, a confirmar):**

| Componente | De onde vem (leitura minha) |
|---|---|
| `receita_liquida` | O valor do item na nota de saída, **sem** os tributos sobre a venda |
| `tributo_sobre_venda` | ICMS, PIS, Cofins, ISS e, na transição, CBS e IBS do item (IPI não entra na receita) |
| `custo_produto` | O **custo médio** do produto na filial **na data da venda** (`Mov_Estoque_Custo_Medio`) |
| `ajuste_custo_fechamento` | A **diferença** quando o fechamento do custo (`Mov_Estoque_Fechamento_Custo_Medio`) muda o custo médio usado |
| `comissao` | A comissão **provisionada** da venda (`Mov_Pedido_Venda_Item_Comissao` é a **estimativa**; o valor real é o da provisão) |
| `royalty` | O royalty do produto licenciado |
| `frete_venda` | O frete rateado da expedição, vindo do CT-e (`Mov_Expedicao_Saida_Custo_Frete`): é a sua regra «o CT-e entra como despesa de vendas, com o cliente servido, e alimenta a visão de resultado por cliente» |
| `taxa_cartao` | A taxa da transação de cartão (documento 177) |
| `outra_despesa_venda` | O que for parametrizado como despesa de venda |

**As visões: `Cad_Bi_Visao` (5 campos) e `Cad_Bi_Visao_Nivel` (5 campos).** Uma visão é uma **lista ordenada de níveis**; a tela troca de visão sem refazer nada. **Vigência: não.**

| `Cad_Bi_Visao` | Tipo | Regra |
|---|---|---|
| `ID_Bi_Visao` | identificador | |
| `Codigo` | código | |
| `Nome` | texto | |
| `Padrao_Sistema` | booleano | As visões da sua lista vêm **carregadas** (a seguir) e não se apagam |
| `Ativa` | booleano | |

| `Cad_Bi_Visao_Nivel` | Tipo | Regra |
|---|---|---|
| `ID_Bi_Visao_Nivel` | identificador | |
| `ID_Bi_Visao` | referência (Cad_Bi_Visao) | |
| `Ordem` | número | 1 = nível de cima |
| `ID_Tipo_Agrupamento` | referência (Cad_Classe_Sistema, domínio `tipo_agrupamento_bi`) | `produto_servico`, `dimensao_produto`, `licenciamento`, `cliente`, `grupo_economico`, `filial`, `periodo` |
| `ID_Nivel_Dimensao_Produto` | referência (Cad_Produto_Servico_Dimensao_Nivel), opcional | Só quando o tipo é `dimensao_produto`: **qual** nível (família, classe, marca…) |

**Visões carregadas** (as da sua decisão, seção 18): **por produto ou serviço**; **por família** (`dimensao_produto` + o nível família); **por licenciado ou não** (`licenciamento`); **por cliente**; **por grupo econômico**; **produtos mais e menos rentáveis dentro de um mesmo cliente** (dois níveis: `cliente` e depois `produto_servico`, ordenado pelo resultado); e a **análise de mix** (a **participação** de cada produto no total).

**As medidas** (resultado, receita líquida, margem em % e participação no mix) são **fixas na aplicação**, não entidade: não há o que o usuário configurar nelas.

## 3.7 Painel de gestão não é BI (sem entidade)

Pela sua decisão (seção 18), o **painel de gestão** é **operacional**, **embutido em cada módulo** e **para o papel** de quem decide no dia a dia. **Proponho que continue sendo tela e consulta, sem entidade nova** (a mesma regra do «painel único é consulta, sem entidade» da Fase 0, e do inventário).

| Papel | O que o painel mostra (da sua decisão) | Onde o dado já está (leitura minha) |
|---|---|---|
| Estoque | Itens em quantidade crítica | `Cad_Estoque_Politica_Reposicao` e o saldo |
| Produção | A sequência de produção e se o material **já está separado antes** da fase começar | A ordem de produção e `Mov_Estoque_Reserva` |
| Vendedor | Estoque **disponível** para vender (sem o reservado) e o prazo médio da produção sob encomenda | `Mov_Estoque_Reserva` e as ordens de produção |
| Compras | Níveis de estoque, para saber o que cotar | O mesmo saldo e a política de reposição |
| Tesouraria | Recebimentos, pagamentos programados e saldos (**já definido**) | A Tesouraria |

O acesso a cada painel e ao BI usa **`Cad_Permissao`**, com dois valores novos em `Modulo`: **`bi`** (ação consultar) e **`template_configuracao`** (ações simular, aplicar, exportar). Isso **não muda campo nenhum**.

# 4. Regras

- **R1.** **O que não está na lista não sai.** Só sai entidade que está em `Cad_Template_Entidade_Exportavel` e só os campos que não estão em `Cad_Template_Entidade_Campo_Excluido`.
- **R2.** **Dado de negócio nunca vai no pacote.** Nota, título, lançamento, estoque, folha: nada. O pacote leva **regra**.
- **R3.** **Nunca vai** campo que identifica **pessoa** (participante, usuário, aprovador), **campo sensível** (`Cad_Dado_Sensivel`) nem **segredo** (certificado, credencial do cofre).
- **R4.** **Para onde o pacote pode ir.** **On-premise:** só para empresa **do mesmo tenant** (do mesmo Grupo Societário ou não); o arquivo **não sai** da instalação. **SaaS:** pode ir para empresa de **outro tenant** do **mesmo fornecedor**, porque as regras são do fornecedor; a escolha da empresa **doadora** é só do **usuário do fornecedor** (Q294-5). **Nunca** entre fornecedores.
- **R5.** **A chave natural manda.** O pacote leva o registro pelo **código**, não pelo identificador numérico; no destino o ERP casa pela chave natural e **resolve as referências** (a regra que cita uma conta contábil acha a conta pela chave natural). O que **não acha** vira **conflito** e **fica de fora**; o ERP **nunca cria dado de negócio** para resolver referência.
- **R6.** **Mesma revisão do dicionário.** Pacote de revisão diferente da do destino só roda em **simulação**; a **aplicação** exige a **mesma** revisão (ou a atualização do destino antes).
- **R7.** **O hash é conferido** antes de simular e antes de aplicar; hash diferente **barra**.
- **R8.** **Sem efeito retroativo.** A `Vigencia_Inicio_Aplicacao` é hoje ou futura; o que o destino já tinha **continua valendo até aquele dia** (vigência, convenção da Fase 0, seção 2). Se o destino **já tem** versão vigente da mesma chave, o pacote cria **versão nova** (nunca sobrescreve).
- **R9.** **Tudo vai para a auditoria.** Gerar, simular, aplicar, reverter: um evento em `Mov_Auditoria_Evento` cada, e **cada registro alterado** em `Mov_Auditoria_Alteracao` (o `ID_Evento_Auditoria` do item). **Reverter** uma aplicação desfaz item por item pelos eventos, **só se o destino não mudou** o registro depois (senão, conflito).
- **R10.** **Aplicar exige aprovação** pela régua que já existe (`Mov_Aprovacao_Instancia`); **simular não exige**.
- **R11.** **O que a empresa já compartilha no Grupo Societário não vai no pacote** (3.5).
- **R12.** **O BI só enxerga o seu tenant** (3.1) e, dentro dele, **só o que o usuário pode ver** (`Cad_Usuario_Escopo`: filial, produto, classificação do produto). **Não há comparação entre tenants** (nem «benchmark» do mercado): seria cruzar dado.
- **R13.** **O razão de resultado só recebe lançamento novo.** Corrigir um componente é **estornar** (linha com sinal contrário e `ID_Componente_Estornado`) **e lançar o novo**; nunca alterar. Assim a margem **de ontem** continua reproduzível.
- **R14.** **Devolução** gera um `Mov_Resultado_Venda_Item` próprio, com **quantidade e componentes negativos**, na data da devolução; **não mexe** no resultado da venda original.
- **R15.** **Quando nasce o resultado.** O item nasce **na autorização da nota de saída** com `receita_liquida`, `tributo_sobre_venda` e `custo_produto`; os outros componentes **chegam quando acontecem** (a comissão na provisão, o frete no rateio do CT-e, o ajuste no fechamento do custo).
- **R16.** **Venda em moeda estrangeira** (documento 100 e seguintes, multimoeda): os valores do componente ficam na **moeda funcional da empresa** (a que a contabilidade já usa); a conversão é a do **fato gerador**, como no lançamento contábil.
- **R17.** **A margem é sensível ao negócio.** Ver o resultado exige a permissão `bi`; quem só tem o painel do seu papel **não vê** margem (Q294-13).

# 5. O que fica fora

- **Construção do multi-tenant e do BI.** Segue a fase prevista (Q246-6); este documento só fecha o **desenho**.
- **Gestão de projetos, caixa, TEF/SAF** e os outros motores do inventário: não são tocados.
- **O painel de cada módulo** como **tela**: o desenho de tela não é do dicionário.
- **Consolidação contábil entre empresas** (balanço consolidado, eliminações): é do motor de ECD/ECF e da contabilidade; o BI mostra **resultado comercial**, não demonstração contábil.
- **O cadastro de clientes do fornecedor, a cobrança e o contrato do SaaS:** camada de controle do fornecedor (Q294-2).
- **Métricas fora de venda** (custo de produção por ordem, folha, financeiro): outras visões, depois, **sem mudar** a estrutura (o domínio de componentes e o de tipo de agrupamento são abertos).
- **Previsão e meta** (orçamento contra realizado): o BI mostra o **realizado**; o orçamento já tem o seu módulo.

# 6. Perguntas para você

| Nº | Pergunta | Recomendação |
|---|---|---|
| Q294-1 | **Onde mora o isolamento?** (a) **um banco (ou esquema) por tenant**, sem coluna de tenant nas tabelas; ou (b) **um banco só** com `ID_Tenant` em todas as tabelas e filtro obrigatório. | **(a).** Garante a regra «dado nunca cruza» pela **estrutura**, mantém o dicionário como está (**sem 1.614 chaves a mais**) e vale igual no on-premise e no SaaS. O custo é operar e atualizar mais bancos **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-2 | O **cadastro do tenant** (cliente do fornecedor, contrato, cobrança, versão instalada, modalidade) **fica fora** do dicionário, na camada de controle do fornecedor, e a **modalidade de fornecimento** entra no ERP **só como parâmetro**? | **Sim.** É o painel do fornecedor, não dado do ERP do cliente; o dicionário já deixa login e senha na camada de aplicação **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-3 | **Corrigir o texto da Fase 0, seção 6**, que diz «Empresa é o tenant operacional»: passa a dizer que a **empresa é a pessoa jurídica** do grupo e o **tenant é o ambiente do cliente** (as empresas do Grupo Societário). **Só texto**; nenhum campo. | **Sim**, na próxima consolidação. Hoje o texto contradiz a sua decisão (seção 14) e a regra de isolamento **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-4 | **Carga inicial da lista do que pode ser exportado:** motor de regras (3 entidades), régua de aprovação e faixas (**sem os aprovadores**), parâmetros vigentes e plano de contas. | **Sim, só isso.** O resto entra depois, linha a linha, com a necessidade real. Regra e plano de contas são o que mais acelera o onboarding **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-5 | **No SaaS, quem escolhe a empresa doadora?** (a) só o usuário **do fornecedor**; ou (b) o cliente também pode **pedir** um pacote de outro tenant. E **aplicar** exige simular antes e a aprovação do **administrador da empresa de destino**, pela régua. | **(a)**, com a aplicação **simulada primeiro e aprovada** pelo administrador do destino. As regras são do fornecedor (sua decisão), mas **quem recebe** decide se aplica. O cliente **nunca vê** de qual tenant veio o pacote **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-6 | **Depois de aplicar**, a empresa de destino **fica ligada** à origem (para sincronizar mudança depois) ou fica **com uma cópia solta**? | **Cópia solta.** Um vínculo permanente cria dependência entre empresas (e, no SaaS, entre tenants). Para atualizar, **gera-se um pacote novo** **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-7 | O **BI** guarda um **razão de resultado por item vendido**, que só recebe lançamento novo (seção 3.6), em vez de **somar tudo na hora** das notas, do custo e da comissão? | **Razão.** O custo médio e a comissão **mudam depois da venda**; somar na hora **recalcula** o passado (o contrário da sua regra «nunca dado recalculado») e é pesado. O razão guarda cada parcela **na data em que aconteceu** **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-8 | **Devolução e cancelamento:** devolução gera um resultado **próprio, negativo**, na data dela (R14); nota **cancelada** gera o **estorno** dos componentes do item. | **Sim.** A margem de um mês **fechado** não muda por uma devolução do mês seguinte **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-9 | **O que entra no ganho ou perda** (a tabela da seção 3.6): receita líquida (sem os tributos **sobre a venda**), tributos sobre a venda, custo do produto, comissão, royalty, frete, taxa de cartão e outra despesa de venda. **Ficam fora:** despesa administrativa, financeira e IRPJ e CSLL. | **Sim**, é **margem de contribuição**, o que a sua decisão pede para escolher o que vender. **A definição de «receita líquida»** é minha leitura; **posso levar ao contador (188)** se você quiser conferir **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-10 | **Serviço e produto fabricado:** o produto fabricado entra no estoque pelo **custo apurado da ordem**, então o **mesmo custo médio** serve; o **serviço** usa o **custo apurado da ordem ou do projeto** que o prestou. | **Sim.** Um só componente `custo_produto`, com origens diferentes (a tabela de origem). Sem custo apurado, o serviço fica **sem custo** e o BI **avisa** (nunca assume zero em silêncio) **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-11 | **Grupo econômico do cliente e família do produto: valem na data da venda ou hoje?** Ambos têm **vigência**. | **Os dois, e o usuário escolhe na tela**; o padrão é **na data da venda** (a análise do passado **não muda** quando um cliente troca de grupo). Nada é gravado no resultado **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-12 | **Várias empresas e várias moedas:** cada resultado fica na **moeda funcional** da empresa. Para **somar empresas** do mesmo Grupo Societário, o BI **converte** pela cotação do **dia da competência** (a que a contabilidade usa), mostrando a moeda de exibição. | **Sim.** É o que o seu princípio de multimoeda já usa; **sem somar moedas diferentes sem converter** **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-13 | **Quem vê a margem?** Resultado por produto e por cliente só para quem tem a permissão `bi` (gestor e diretoria); o **vendedor** vê o painel do papel dele (estoque disponível e prazo), **sem margem**. | **Sim.** Margem é dado sensível ao negócio; o escopo por filial e produto (`Cad_Usuario_Escopo`) **também vale** no BI **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |
| Q294-14 | **Painel de gestão por papel:** continuam **telas e consultas** nos módulos, **sem entidade nova** nem limiar configurável **onde ainda não existe** (o estoque crítico já tem a política de reposição). | **Sim.** Nenhuma regra sua pede um painel **configurado** pelo usuário. Se aparecer, entra depois, sem mexer no que ficou aprovado **Respondida em 08/12/2026 (D-N822): seguir a recomendação.** |

# 7. Para o contador (documento 188)

**Nenhum item novo.** Se a **Q294-9** for aprovada, **proponho** levar uma **pergunta de conferência** sobre o conceito de **receita líquida** (o que se deduz da receita bruta: tributos sobre a venda, devoluções e abatimentos) e o tratamento do **IPI** e da **CBS e do IBS** nessa conta; **só levo ao 188 se você pedir**.

# 8. Decisões para registrar

| Nº | Decisão | Origem |
|---|---|---|
| D-N819 | Pedido de Alberto (08/12/2026): **«vamos para os motores»**, com a escolha **«Multi-tenant e BI (nº 14 e 15)»**. **Efeito:** abre o documento 294 (desenho dos dois motores) | Pedido de 08/12/2026 |
| D-N820 | Desenhar com **dez entidades novas, 74 campos e 27 chaves de campo** (seis de multi-tenant e template, quatro de BI), mais **cinco domínios** em `Cad_Classe_Sistema` e dois valores de `Cad_Permissao.Modulo`; **aprovado na D-N822; nada aplicado** até «consolidar» | Documento 294, versão 1 |
| D-N821 | **Isolamento por banco (ou esquema) por tenant**, sem coluna de tenant nas tabelas (Q294-1); o cadastro do tenant fica na camada do fornecedor (Q294-2) | Documento 294, versão 1 |
| D-N822 | Resposta de Alberto (08/12/2026): **«Q294-1 a 14 seguir com as recomendações»**. **Efeito:** ficam **aprovadas** as catorze perguntas e o desenho inteiro (a D-N820 e a D-N821); **entra no próximo «consolidar»**: as dez entidades, 74 campos, 27 chaves, cinco domínios e dois valores de `Cad_Permissao.Modulo`, mais a correção de texto da Q294-3. **Sem efeito no 188** (a definição de receita líquida só vai ao contador se você pedir) | Q294-1 a Q294-14 |

# 9. Fontes e limites

- **Histórico de decisões (documento 14), seções 14 («Template de Configuração / Multi-tenant») e 18 («BI/Analytics») e a decisão do CT-e como despesa de vendas:** a base de tudo o que está nas seções 1 a 4. **O desenho de cada entidade** (campos, chaves, valores dos domínios) **é leitura minha**; o que é **decisão sua** está na seção 1, itens 1 e 2.
- **Visão conceitual (CT-04, de onde saem os princípios «Isolamento multi-tenant» e «Tudo é insumo de BI» do documento analítico e da visão geral):** só o texto dos princípios; não encontrei neles detalhe de entidade.
- **Dicionário:** os nomes e os campos das entidades existentes foram conferidos **no DDL da revisão 73** (1.614 tabelas, gerado a partir do dicionário da revisão 74, que não mudou a estrutura). **A descrição em prosa da Fase 0, seção 6,** eu li numa **cópia anterior** do arquivo 01 (a seção 6 e o Grupo Societário), **não na versão atual**; **confira a Q294-3** contra a atual. **Não li** o texto de Estoque, CRM e Contabilidade de cada tabela citada na seção 3.6 (li os **nomes e colunas do DDL**): o que digo de **onde vem cada componente** é **leitura minha** e precisa de conferência com o texto do módulo na consolidação.
- **Não consultei** nenhuma fonte externa (nem lei, nem norma, nem documentação de banco de dados). O que digo sobre **receita líquida** vem do conceito geral e **não foi conferido** (Q294-9, seção 7). O que digo sobre **banco por tenant** é **arquitetura**, não fonte; o custo de operar vários bancos **não foi estimado**.
- **Contagens** (1.336 / 15.766 / 4.010): **soma minha** sobre a revisão 74 (1.326 / 15.692 / 3.983), com as chaves contadas por campo de referência (as «referências genéricas» **não** são chaves). Confira na consolidação.
- **Percentuais do inventário (documento 246):** **não alterei**. **Proponho**, se você aprovar este desenho: **nº 14 de 20% para cerca de 70%** (o que falta é a carga da lista permitida e a decisão da Q294-1) e **nº 15 de 10% para cerca de 65%** (falta o texto de cada módulo conferido e as telas); estimativa minha, com margem de 10 pontos.
- **Sem código:** o projeto está na fase de dicionário e desenho; «completo» quer dizer **desenho fechado**.

Próximos números: D-N823, documento 295, Q294-15 (sem pergunta aberta).
