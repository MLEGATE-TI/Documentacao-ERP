**ERP — ESPECIFICAÇÃO TÉCNICA · FASE 1 · MÓDULO 8**

**Produção**

*Estrutura de produto, ordem de produção, áreas e drivers de custo, apuração de custo por rateio, terceirização/industrialização por encomenda e assistência técnica sobre máquinas próprias*

*Revisão 28 --- consolidação da revisão 117 do dicionário (documentos 420 e 421; D-N1055 a D-N1057): **7 entidades novas**: a garantia do produto, da política à peça com defeito que volta ao fabricante, e o seguro de garantia estendida. A ordem de serviço passa a atender produto de cliente e a ter custo.*

*Revisão 27 --- consolidação da revisão 115 do dicionário (documentos 410 a 416; D-N1035 a D-N1051): **28 entidades novas**: o que faltava para calcular a agenda, o rateio do indireto por driver em unidades com a ociosidade separada, número de série e peças por unidade, plano de produção, e a confecção (corte, pacotes, áreas e facção). Regras AG1 a AG12, CI1 a CI12, MO1 a MO4, PP1 a PP4 e CF1 a CF15.*

*Revisão 26 --- consolidação da revisão 109 do dicionário (documento 390; D-N1003 e D-N1004): nenhuma entidade nova e **1 valor novo** em `Cad_Driver_Custo.Tipo_Captura`. A explicação está no anexo, seção 23.*

*Revisão 25 --- consolidação da revisão 108 do dicionário (documento 386; D-N996 e D-N997): nenhuma entidade nova e **3 campos novos** no entregável do projeto, para a obra de ferrovia. A explicação está no anexo, seção 22.*

*Revisão 24 --- consolidação da revisão 107 do dicionário (documento 384; D-N993 e D-N994): nenhuma entidade nova e **2 campos novos** no entregável do projeto, para os juros da obra. A explicação está no anexo, seção 21.*

*Revisão 23 --- consolidação da revisão 103 do dicionário (documento 376; D-N979 a D-N982): o custo de produção diferido sai do projeto novo. Regras **PJ15 a PJ17**, na seção 20.*

*Revisão 22 --- consolidação da revisão 89 do dicionário (documento 334; D-N909 a D-N911): **4 entidades com vigência ganham chave e trava de período**. A lista está no anexo, seção 19.*

*Revisão 21 --- consolidação da revisão 88 do dicionário (documento 332; D-N903 a D-N907): **correção das definições** (identidades, obrigatoriedade, tamanhos e unicidades). Campo novo: `Mov_Ordem_Servico.ID_Filial`. A lista completa está no anexo, seção 18.*

*Revisão 20 --- consolidação da revisão 84 do dicionário (documento 324; D-N888 a D-N890): **nenhuma entidade nem campo novo**. Entra a **regra PC2** de Produção (anexo, seção 17): a situação de garantia do atendimento que o cliente vê no portal é decidida **aqui**, e **antes da inspeção** aparece como **«garantia a confirmar na inspeção»**, porque `Mau_Uso_Identificado` só se confirma depois.*

*Revisão 19 --- consolidação da revisão 79 do dicionário (documento 304 e D-N846 e D-N848: capacidade e agenda da produção, motor nº 64, aprovado em 09/12/2026): **4 entidades novas** (anexo, seção 16: `Cad_Area_Producao_Turno`, `Cad_Area_Producao_Excecao`, `Cad_Recurso_Equivalente` e `Cad_Area_Producao_Maquina`, 45 campos) e **1 campo novo** em `Mov_Ordem_Producao_Fase_Alocacao` (`ID_Ativo_Imobilizado`, a máquina fixada). A capacidade e a agenda são **cálculo sob demanda, nunca guardadas, e nunca travam** (CP1 a CP13); a máquina é recurso da agenda junto com a produção e a manutenção (CP13). **Três parâmetros** estão no arquivo 01, anexo 51.*

*Revisão 18 --- consolidação da revisão 78 do dicionário (documento 300 e D-N831, D-N834, D-N835 e D-N836: gestão de projetos, motor nº 47): **3 entidades novas** (anexo, seção 15: `Mov_Projeto_Linha_Base`, `Mov_Projeto_Linha_Base_Fase` e `Mov_Ordem_Producao_Fase_Alocacao`) e **9 campos novos em 4 entidades existentes**: `Tipo_Vinculo` e `Defasagem_Horas` nas duas entidades de precedência de fase, `Percentual_Concluido` e `Base_Tempo` em `Mov_Ordem_Producao_Fase`, e `ID_Lote_Conclusao`, `ID_Ativo` e `Valor_Capitalizado` em `Mov_Ordem_Producao_Entregavel`. O cálculo (prazo esperado, folga, caminho crítico, simulação de Monte Carlo) **não é guardado**: são as regras PJ1 a PJ14 da seção 15.*

*Revisão 17 --- consolidação da revisão 57 do dicionário (documento 251, versão 5 (D-N640, D-N661 e D-N662: estoque proativo, com a fila de produção, aprovado por Alberto)): 1 entidades novas (anexo, seção 14); 1 entidades existentes alteradas; a fila de produção (`Mov_Ordem_Producao_Fila`) e 2 campos de substituição de componente em `Mov_Ordem_Producao_Item` (documento 251).*

*Revisão 16 --- consolidação da revisão 30 do dicionário (documentos 156, 161, 164 e 168 e a Q138-3, com as respostas de Alberto de 03/11/2026): 1 entidades existentes alteradas; o texto da seção 8.2 sobre o material de terceiros corrigido e a saída física do componente do encomendante no item da ordem (documento 168, G10).*

*Revisão 15 --- consolidação da revisão 3 do dicionário (documentos 33 a 46, aprovada por Alberto em 12/10/2026): 6 entidades novas (anexo, seção 13); 3 entidades existentes alteradas. O dicionário passa de 543 para 829 entidades, construída junto com a Fase 0 e os demais módulos alterados.*

*Revisão 14 — Achado R-7 da revisão final cruzada (documento 30, 04/10/2026), construída junto com a revisão 50 da Fase 0: nos nove campos ID_Valor que apontavam para "Cad_Dimensao_Contabil_Valor / Cad_Area_Producao", o tipo passa a referência (Cad_Area_Producao). Não eram dois alvos: Cad_Area_Producao é extensão de Cad_Dimensao_Contabil_Valor e as duas compartilham a chave primária, e em todos os nove campos o valor é uma área. Nenhuma entidade nova.*

*Revisão 13 — construída junto com a revisão 42 da Fase 0: tipo lógico "código (n)" definido por Alberto — todo campo que identifica algo (inscrição, documento, agência, conta, número e série de nota, matrícula, código oficial) é caractere, nunca numérico: os zeros à esquerda fazem parte do código, e o padrão pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos revistos: Numero_Serie.*

*Revisão 12 — Bloco 1 (fundação) da validação geral do dicionário pedida por Alberto, construído junto com a revisão 41 da Fase 0 — vigência explícita em todas as tabelas com o trio Vigencia_Inicio/Vigencia_Fim/Motivo_Vigencia (fim inclusivo e sempre preenchido, 31/12/9999 quando indefinido) e ID da versão nos cadastros mestres referenciados; Classificacao_Producao aposentada — maquina_propria vira Gera_Equipamento_Rastreado e os demais valores passam a ser lidos do tipo do item do SPED (intermediário = 03), correção confirmada por Alberto; chaves primárias de Cad_Produto_Servico_Dados_Producao, Cad_Area_Producao e Cad_Area_Producao_Driver; períodos no tipo lógico competência.*

*Revisão 11 — custeio em tempo real por categoria, decorrente da revisão geral de módulos pedida por Alberto ("a entrada de custos indiretos tem que entrar em uma categoria. e as notas fiscais de terceiros também tem que entrar com categoria independente"; "item 7 primeira opção, evento a evento"; "sim adicionar esta categoria" — mão de obra direta): a apuração de custo deixa de ser um evento único na conclusão da ordem e passa a lançar em Estoque em Elaboração evento a evento, em quatro categorias (Mov_Ordem_Producao_Custo_Apurado vira soma derivada; cinco novos Origem_Tipo em Mov_Lote_Lancamento, Fase 0) — consumo de matéria-prima pela saída física, rateio mensal de custo indireto, alocação mensal de mão de obra direta (nova Mov_Ordem_Producao_Custo_Mao_Obra_Direta_Detalhe), e custo de terceiros casado com a própria nota fiscal; na conclusão, a entrada em Estoque de Produto Acabado baixa as quatro contas de Estoque em Elaboração acumuladas — ver seção 7 para o desenho completo*

*Revisão 10 — nova seção transversal de fechamento de período (Fase 0, seção 10, revisão 37): o bloco "producao" trava toda criação/alteração de Mov_Ordem_Producao, a liberação de material por fase e a apuração de custo (seção 7) datadas numa competência fechada para a Filial correspondente — comportamento de aplicação junto de Mov_Ordem_Producao (seção 6), sem campo novo. Diferente de Compras, Produção foi confirmada por Alberto como SEM validação de pendência no fechamento: ordens que atravessam a virada de mês continuam em andamento normalmente*

*Revisão 9 — Entregável de projeto, ponto que tinha ficado deliberadamente de fora ao fundir Gestão de Projetos nesta revisão 3: nova Mov_Ordem_Producao_Entregavel (destino contábil por entregável — Imobilizado/Custo diferido/Serviço —, prazo estimado e real de entrega, status) e Mov_Ordem_Producao_Fase ganha ID_Entregavel (um entregável agrupa 1 ou N fases) — construído junto com o patch em Gestão de Contratos (Fase 6, revisão 2), que referencia esta entidade para faturar por entregável concluído*

Mlegate

Alberto Beyeler

Setembro de 2026

Sumário

*Se os números de página não aparecerem automaticamente, clique sobre o sumário e pressione F9 (ou clique com o botão direito e escolha "Atualizar campo").*

1\. Introdução

Este documento especifica o oitavo módulo do dicionário — Produção — no mesmo formato usado nos módulos anteriores: função e dados juntos, entidade por entidade, sempre referenciando os motores transversais da Fase 0 (Cad_Produto_Servico, Cad_Dimensao_Contabil_Valor, Cad_Participante, Cad_Filial, Cad_Conta_Contabil, Mov_Lancamento) e o módulo de Estoque (Mov_Estoque_Movimento, Cad_Lote_Produto) em vez de redefini-los. Como CRM & Vendas antes dele, este módulo é especificado fora da ordem original do Documento Analítico — por decisão de Alberto — e por isso entra na mesma leva da Fase 1, como Módulo 8, em vez de carregar o número de fase original.

A Revisão 1 nasceu diretamente da descrição original que Alberto deu do módulo; a Revisão 2 incorporou industrialização por encomenda no sentido inverso (Mlegate como industrializadora), apontamento de tempo com horas efetivas/intervalos, e fases de produção sequenciadas com liberação de material por fase. Depois daquela entrega, Alberto trouxe uma questão de fundo: Gestão de Projetos (PPM, item da lista original de módulos, ainda não desenhado) "não foge de um processo produtivo correto" — e propôs fundir os dois em vez de construir um módulo separado do zero. Esta Revisão 3 é o resultado dessa fusão, em quatro pontos discutidos e confirmados por Alberto: (1) grafo de precedência entre fases — caminhos paralelos que se fundem num momento acontecem em produção comum, não só em projeto, então o grafo vira parte do motor central (seção 5 e 6), não uma extensão exclusiva de projeto; (2) uma ordem pode gerar mais de um produto — subproduto físico incidental (ex.: apara na produção de caderno, borra na produção de tinta vendida para zarcão), cada um podendo absorver um percentual configurável do custo total apurado, não necessariamente zero (seções 3, 6 e 7); (3) estimativa de prazo em três pontos (otimista/realista/pessimista) também fica no motor central — em produção comum os três valores vêm iguais (duração conhecida), em projeto vêm diferentes (incerteza real de estimativa) — mesma estrutura, padrão de preenchimento diferente (seção 6); (4) stakeholder (participante com papel de projeto) é o único ponto genuinamente exclusivo de projeto — fica na mesma estrutura interna, mas só se aplica quando a ordem é marcada como projeto, com apresentação (telas) diferente da de uma ordem de fabricação simples (seção 6).

Depois da entrega da Revisão 3, Alberto trouxe seis novos comentários técnicos, todos incorporados nesta Revisão 4 — nenhum conceito novo, todos sobre precisão de cálculo em cima do que já existia: (1) a receita nem sempre é escrita para 1 unidade do produto final — a estrutura ganha Quantidade_Base_Receita (seção 3), e o consumo de componentes e a geração de subproduto passam a ser proporcionais a essa base, não mais "por unidade" fixo; (2) alguns produtos só podem ser produzidos em lotes fixos (ex.: blocos de 0,2 kg) — a estrutura ganha Tamanho_Lote_Producao (seção 3), na receita e não no cadastro do produto, porque o mesmo produto pode ter receitas com lotes diferentes; a regra é sobre o NÚMERO de lotes ser inteiro, não sobre a quantidade final precisar ser um número inteiro; (3) falta configurar de onde vem o valor contábil de uma área — ganha filtro por conta contábil e por dimensões livres combinadas, além de poder localizar fisicamente a área numa filial (seção 4), cobrindo o caso de um centro de custo compartilhado entre filiais ou entre empresas diferentes na mesma base; (4) certos recursos têm capacidade limitada por passada (ex.: um reator processa até 5.000 kg no mesmo tempo fixo, independente da quantidade; acima disso, precisa de mais passadas e o tempo total multiplica) — a fase ganha Capacidade_Maxima_Lote e Tempo_Fixo_Processamento (seção 5), o que muda a leitura das três estimativas PERT (passam a valer por passada, não pela ordem inteira) e abre um driver adicional por número de passadas, sempre calculado on-the-fly, nunca por apontamento — mesmo princípio de nunca armazenar o que pode ser derivado já usado em todo o dicionário.

Depois da entrega da Revisão 4, Alberto apontou mais uma lacuna: todo o desenho de custo de área (seção 4 e 7) assume que o valor vem sempre da Contabilidade (Mov_Lancamento, Fase 0) — mas um cliente pode usar este sistema só para gestão/produção, com a contabilidade feita externamente, sem nenhum lançamento aqui para somar. A Revisão 5 fechou esse ponto: a área ganha uma origem de custo configurável (Cad_Area_Producao.Origem_Custo, seção 4) e, quando não há Contabilidade neste sistema, o valor do período passa a vir de um apontamento manual (Mov_Apontamento_Custo_Area, seção 4) em vez de Mov_Lancamento — mesma estrutura de rateio da seção 7, só muda a origem do dado de entrada.

A Revisão 6 fechou um ponto levantado durante a consolidação do módulo de Expedição: máquina de produção própria e veículo de frota são a mesma categoria (Ativo Imobilizado), precisando do mesmo controle de manutenção (preventiva com ciclo por km/horas/dias, corretiva por problema) e de depreciação (capitalizável pelo restante da vida útil, ou despesa do período) — motor novo e transversal na Fase 0 (Cad_Ativo_Imobilizado, seção 12, revisão 26), referenciado por este módulo via Cad_Area_Producao.ID_Ativo_Imobilizado (seção 4).

Esta Revisão 7 fecha outro ponto da mesma rodada de consolidação, agora sobre condição de estoque: Alberto confirmou que a venda de um item rejeitado e descartado (Condicao=descarte, novo motor no Estoque) é normal, mas quando o item é uma máquina produzida, ela nasce sem garantia — Cad_Equipamento ganhou Com_Garantia e ID_Condicao_Origem (seção 9). O mesmo comentário também confirmou que a Produção pode avaliar a condição de um item fabricado, não só a inspeção de saída da Expedição — hoje coberto via Mov_Estoque_Condicao.Origem_Tipo=outro (Estoque), sem inspeção dedicada neste módulo. Comente o que estiver errado ou faltando, como sempre, e no final me avise para consolidar.

Fica FORA desta revisão, por decisão de escopo (não por esquecimento): verificação automática/trava de conflito de capacidade entre ordens disputando o mesmo recurso no mesmo intervalo (fica como relatório/consulta sobre os dados desta revisão, não uma validação estrutural); agenda/capacidade produtiva para sugerir prazo de entrega ao módulo de CRM & Vendas (que continua com o campo manual, ver Notas daquele módulo); rastreamento físico, dentro do Estoque da Mlegate, do material de terceiro recebido para industrialização (seção 8.2 cobre a amarração fiscal/contábil, não um saldo de almoxarifado); número de série para rastreamento de estoque (distinto de Cad_Equipamento, seção 9, que só rastreia a máquina DEPOIS de vendida); e qualquer interação com o motor de orçamento/verba do módulo de Planejamento — a análise de Alberto foi que orçamento trava AQUISIÇÃO (compra, contratação), não o consumo de um material que a empresa já possui em estoque; se a Mlegate quiser um controle de verba também sobre consumo interno, é uma extensão futura, não assumida aqui.

Revisão 8 — patch pontual construído junto com o novo módulo Fase 6 Gestão de Contratos e o novo transversal de Índices e Taxas de Câmbio (Fase 0, seção 15): Mov_Apontamento_Tempo (seção 4) ganha ID_Contrato, referência opcional a Cad_Gestao_Contrato — quando um contrato é cobrado por hora corrida, ele reaproveita o MESMO apontamento de tempo já usado para ratear custo de área/driver, em vez de nascer um apontamento de horas próprio para Contratos, mesmo princípio já documentado no Documento Analítico de que timesheet é uma única entidade de dado, reaproveitada por Produção, Contratos e Projetos.

Esta Revisão 9 fecha o ponto que tinha ficado deliberadamente de fora ao fundir Gestão de Projetos nesta revisão 3: Alberto detalhou que "dentro do contrato, de um projeto, tenho que ter os entregáveis e os prazos estimados de entrega para cada um" e confirmou que "um entregável é composto por 1 ou N fases do projeto" — nova Mov_Ordem_Producao_Entregavel (seção 6), com destino contábil próprio por entregável (ID_Destinacao, Cad_Destinacao, Fase 0 — Imobilizado, Custo de Produção diferido ou Serviço/Produto em elaboração, reativando exatamente o exemplo do Documento Analítico original: um mesmo projeto de implantação de planta pode ter uma edificação indo para uma conta de Imobilizado, máquinas para outra, e deslocamentos para despesa), prazo estimado e real de entrega, e status; Mov_Ordem_Producao_Fase ganha ID_Entregavel (seção 6), agrupando as fases de um mesmo entregável. Construído junto com o patch em Gestão de Contratos (Fase 6, revisão 2), que referencia esta mesma Mov_Ordem_Producao_Entregavel para disparar o faturamento por entregável concluído, quando o contrato usa esse modelo de cobrança.

2\. Extensão do Cadastro de Produto para Produção

Mesmo princípio já usado em Cad_Produto_Servico_Dados_Produto/Servico (Fase 0): uma tabela de extensão, preenchida só quando o produto participa da produção — não uma mudança no cadastro central. Fecha também um gancho que o próprio módulo de Estoque deixou em aberto (revisão 5): a classificação matéria-prima/intermediário/produto-acabado não é necessária para o saldo em si (um produto acabado pode virar matéria-prima de outro sem mudar de cadastro, ver Estoque seção 8) — mas é útil para relatório gerencial de produção, e é aqui, não no Estoque, que ela faz sentido registrar.

Cad_Produto_Servico_Dados_Producao

Extensão de Cad_Produto_Servico (Fase 0), preenchida quando o item participa da produção — como matéria-prima consumida, como produto fabricado, ou ambos ao longo do tempo (não há exclusividade: o mesmo ID_Produto_Servico pode aparecer como componente numa estrutura e como produto final noutra).

*Vigência: não — a classificação pode ser corrigida sem abrir um novo período; se a Mlegate precisar de histórico de reclassificação, é uma extensão futura.*

|                                |                                                                                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|--------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                      | **Tipo lógico**                                                                  | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **ID_Produto_Servico**         | *referência (Cad_Produto_Servico, Fase 0) — chave primária (compartilhada, 1:1)* | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Gera_Equipamento_Rastreado** | *booleano, opcional*                                                             | Substitui Classificacao_Producao, aposentada na revisão 12 (correção confirmada por Alberto): o antigo valor maquina_propria não era um tipo fiscal — marca os modelos que geram Cad_Equipamento ao serem vendidos, rastreados por número de série (seção 9). Os demais valores passam a ser lidos do tipo do item do SPED (Cad_Produto_Servico.ID_Tipo_Item_Sped, Fase 0): materia_prima = 01, intermediario (semi-acabado fabricado por outra ordem) = 03 produto em processo — e não 06, que no Guia Prático é o item consumido no processo sem integrar o produto —, acabado = 04. |
| **Tipo_Producao_Padrao**       | *enumeração {estrutura_padrao, personalizada, receita}, opcional*                | O modo esperado quando este produto for o alvo de uma nova ordem de produção — só uma SUGESTÃO de pré-preenchimento; toda ordem confirma ou sobrescreve o Tipo_Producao explicitamente (seção 6), mesmo padrão de sugestão-nunca-obrigação já usado em todo o dicionário (ex.: Requer_Inspecao herdado de Cad_Produto_Servico_Dimensao_Valor).                                                                                                                                                                                                                                         |

3\. Estrutura de Produto (BOM)

Confirma os três modos que Alberto descreveu desde o levantamento original: produção a partir de uma estrutura conhecida/padrão (BOM registrado e reutilizável); produção personalizada, com estrutura própria de uma única ordem, sem BOM cadastrado; e produção por receita, que também usa BOM registrado, mas cujas quantidades finais podem ser ajustadas dentro de uma tolerância para atingir a qualidade-alvo (ex.: indústria química). Só os dois primeiros modos (padrão e receita) têm um cadastro de estrutura aqui — a personalizada é construída inteiramente dentro da própria ordem de produção (Mov_Ordem_Producao_Item, seção 6), sem cabeçalho prévio, porque por definição não se repete. Revisão 3: a estrutura passa a descrever não só o que ENTRA (componentes, abaixo) mas também o que PODE SAIR além do produto principal — subproduto físico incidental, confirmado por Alberto com exemplos reais da Mlegate (apara na produção de caderno, borra na produção de tinta vendida para zarcão). Revisão 4: a estrutura ganha também a base de quantidade para a qual a receita foi escrita (nem sempre 1 unidade) e, quando aplicável, o tamanho de lote fixo em que o produto só pode ser produzido — os dois a pedido de Alberto.

Cad_Estrutura_Producao

O cabeçalho de uma estrutura de produto (BOM) — o QUE compõe um produto final, antes de qualquer ordem de produção existir. Pode ter mais de uma versão vigente ao longo do tempo para o mesmo produto.

*Vigência: sim — nova Versao com sua própria Vigencia_Inicio/Fim quando a estrutura muda; uma ordem de produção sempre referencia a versão vigente no momento em que foi aberta, preservando o histórico do que de fato foi usado.*

*Único: (ID_Produto_Servico, Tipo_Estrutura, Versao) quando versão vigente.*

|                                  |                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------------------------------|------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                        | **Tipo lógico**                    | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **ID_Estrutura**                 | *identificador*                    | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **ID_Estrutura_Versao**          | *identificador da versão*          | Chave primária da versão (tabela física Cad_Estrutura_Producao_Versao). ID_Estrutura é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2.                                                                                                                                                                                                                                                                                                                                                                                                                |
| **ID_Produto_Servico**           | *referência (Cad_Produto_Servico)* | O produto final que esta estrutura descreve.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Tipo_Estrutura**               | *enumeração {padrao, receita}*     | "personalizada" não tem representação aqui — ver texto acima.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Versao**                       | *número*                           | Permite mais de uma versão da mesma estrutura ao longo do tempo — controlada junto com a vigência abaixo, não como um campo independente de "estrutura atual".                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Quantidade_Base_Receita**      | *número, opcional, default 1*      | NOVO na Revisão 4, a pedido de Alberto — a quantidade de produto final para a qual as linhas de Quantidade_Padrao (Cad_Estrutura_Producao_Item, abaixo) e Quantidade_Padrao_Gerada (Cad_Estrutura_Producao_Subproduto, abaixo) foram escritas; a receita real nem sempre é para 1 unidade — pode ser para 10, 100 etc. Vazio equivale a 1 (caso comum, sem mudança de comportamento das revisões anteriores).                                                                                                                                                                                                                 |
| **Tamanho_Lote_Producao**        | *número, opcional*                 | NOVO na Revisão 4 — quando este produto só pode ser produzido em lotes fixos (ex.: 0,2 kg por lote), Mov_Ordem_Producao.Quantidade_Planejada (seção 6) só pode ser um múltiplo inteiro deste valor: é o NÚMERO de lotes que precisa ser inteiro, não a quantidade em si, que pode continuar fracionária (ex.: lote de 0,2 kg permite planejar 0,4 / 0,6 / 5 kg...). Fica na receita, não no cadastro do produto (Cad_Produto_Servico_Dados_Producao, seção 2), porque o mesmo produto pode ter mais de uma receita com lotes diferentes; vazio significa sem restrição de lote (validação de camada de aplicação, ver Notas). |
| **Percentual_Tolerancia_Ajuste** | *número, opcional*                 | Só preenchido quando Tipo_Estrutura=receita: a margem percentual dentro da qual a quantidade real de um componente (Mov_Ordem_Producao_Item.Quantidade_Consumida, seção 6) pode se afastar da Quantidade_Padrao sem que isso seja tratado como desvio — decisão de negócio, não validada estruturalmente por este campo sozinho (fica como regra de camada de aplicação, ver Notas).                                                                                                                                                                                                                                          |
| **Metodo_Custo_Conjunto** | *enumeração {percentual, valor_venda, quantidade}, opcional* | Revisão 115 (documento 411): como dividir o custo entre coprodutos (CPC 16, item 14). Vazio vale `percentual`, o de hoje (CI9). |
| **Numero_Serie_Inicial** | *código (50), opcional* | Revisão 115 (documento 412): a partir de que unidade esta versão vale. Preenchido, manda mais do que a data. |
| **Uso_Quimico** | *enumeração {producao, transformacao, consumo, fabricacao}, opcional* | Revisão 115 (documento 412): em que parte do mapa da Polícia Federal entra o consumo desta receita. |
| **Reacao_Quimica** | *texto (200), opcional* | Revisão 115 (documento 412): obrigatória na transformação: vai escrita no mapa. |
| **Vigencia_Inicio**              | *data*                             | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Vigencia_Fim**                 | *data*                             | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Motivo_Vigencia**              | *texto, opcional*                  | Por que esta versão foi criada.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

Cad_Estrutura_Producao_Item

Uma linha da estrutura — um componente e a quantidade padrão para produzir uma unidade do produto final.

*Vigência: não — pertence a uma versão específica da estrutura (acima); uma mudança de quantidade nasce como nova Versao do cabeçalho, não como edição retroativa de uma linha existente.*

|                                   |                                                               |                                                                                                                                                                                                                                                                                                                                      |
|-----------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                         | **Tipo lógico**                                               | **Descrição / regra**                                                                                                                                                                                                                                                                                                                |
| **ID_Item**                       | *identificador*                                               | —                                                                                                                                                                                                                                                                                                                                    |
| **ID_Estrutura**                  | *referência (Cad_Estrutura_Producao)*                         | —                                                                                                                                                                                                                                                                                                                                    |
| **ID_Produto_Servico_Componente** | *referência (Cad_Produto_Servico)*                            | O insumo/componente — mesmo cadastro único, podendo ele mesmo ser um produto "intermediário" fabricado por outra ordem de produção (Cad_Produto_Servico.ID_Tipo_Item_Sped = 03 produto em processo, Fase 0 — revisão 12).                                                                                                            |
| **Quantidade_Padrao**             | *número*                                                      | Por Quantidade_Base_Receita unidades do produto final (acima) — a quantidade real de uma ordem específica é sempre Quantidade_Padrao × (Mov_Ordem_Producao.Quantidade_Planejada ÷ Quantidade_Base_Receita), pré-populada mas sobrescrevível linha a linha (seção 6). Antes da Revisão 4, a base era sempre implicitamente 1 unidade. |
| **ID_Unidade_Medida**             | *referência (Cad_Unidade_Medida, Fase 0, opcional)*           | Vazio herda a unidade de Cad_Produto_Servico_Dados_Produto do componente; preenchido aqui sobrescreve (ex.: componente comprado em KG, consumido em G na estrutura).                                                                                                                                                                 |
| **ID_Fase**                       | *referência (Cad_Estrutura_Producao_Fase, seção 5, opcional)* | A fase do processo produtivo à qual este componente pertence, quando a estrutura usa fases — vazio para estruturas simples, sem sequenciamento por fase (caso degenerado, mantém o comportamento de liberação única de material já descrito na Revisão 1, ver seção 6).                                                              |
| **ID_Estrutura_Opcional** | *referência (Cad_Estrutura_Producao_Opcional), opcional* | Revisão 115 (documento 411): o componente só entra na ordem que tem este opcional. |
| **Baixa_Automatica** | *booleano, opcional* | Revisão 115 (documento 411): verdadeiro: a baixa sai sozinha quando a fase termina, pela quantidade da estrutura. É o parafuso da linha de montagem. |

Cad_Estrutura_Producao_Subproduto

NOVO na Revisão 3, a partir do comentário de Alberto: um subproduto físico incidental previsto para esta estrutura — algo que a ordem também gera, além do produto principal, e que é vendido à parte (ex.: apara na produção de caderno, borra na produção de tinta, vendida para virar zarcão).

*Vigência: sim — acompanha a versão da estrutura pai, mesmo padrão de Cad_Estrutura_Producao_Item.*

*Único: (ID_Estrutura, ID_Produto_Servico_Subproduto, Vigencia_Inicio).*

|                                   |                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------------------|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Subproduto** | *identificador* | — |
| **ID_Estrutura** | *referência (Cad_Estrutura_Producao)* | — |
| **ID_Produto_Servico_Subproduto** | *referência (Cad_Produto_Servico)* | Mesmo cadastro único — o subproduto é um produto como outro qualquer, só que gerado incidentalmente por esta estrutura em vez de ser o alvo principal de uma ordem. |
| **Quantidade_Padrao_Gerada** | *número* | Por Quantidade_Base_Receita unidades do produto principal (Cad_Estrutura_Producao.ID_Produto_Servico) — mesma lógica de Quantidade_Padrao em Cad_Estrutura_Producao_Item, só que para uma SAÍDA em vez de uma entrada. Confirmado por Alberto com exemplo: para produzir 10 cadernos (Quantidade_Base_Receita=10) saem 1 kg de apara (Quantidade_Padrao_Gerada=1). A quantidade real gerada numa ordem é Quantidade_Padrao_Gerada × (Mov_Ordem_Producao.Quantidade_Planejada ÷ Quantidade_Base_Receita), mesma fórmula do consumo de componentes. |
| **Percentual_Custo_Alocado** | *número, opcional* | A fração (0 a 100%) do Custo_Total apurado da ordem (seção 7) que este subproduto absorve — Alberto confirmou que NÃO é sempre zero: a apara do caderno normalmente não recebe custo (0%, ou campo vazio), mas a borra de tinta pode absorver, por exemplo, 5%. Todo o custo não alocado a subprodutos fica com o produto principal (ver comportamento de aplicação, seção 6). |
| **Eh_Coproduto** | *booleano* | Novo na revisão 3 (documento 37). Verdadeiro quando o item da estrutura é coproduto; copiado para Mov_Ordem_Producao_Subproduto.Eh_Coproduto ao abrir a ordem. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 3 --- campos novos (documento 37): Eh_Coproduto.*

4\. Áreas de Produção e Drivers de Custo

Departamento/área, aqui, NÃO é um cadastro novo — é o mesmo Cad_Dimensao_Contabil_Valor (Fase 0) já usado para centro de custo em toda a Contabilidade, com uma extensão específica de produção. Isso significa que a mesma área que aparece num lançamento contábil (Mov_Lancamento, Fase 0) é a área que este módulo rateia — sem duplicar cadastro, e sem risco de a área de custo contábil e a área de produção divergirem. Revisão 4: a área ganha também como localizar fisicamente onde ela fica (filial) e, com mais precisão, de onde vem o valor contábil que a representa (quais contas e quais dimensões combinadas compõem esse valor) — a pedido de Alberto, que apontou que o módulo soma tudo o que está lançado no centro de custo, sem filtrar por conta nem considerar dimensões adicionais como filial.

Cad_Area_Producao

Extensão de Cad_Dimensao_Contabil_Valor (Fase 0, tipicamente dentro da dimensão "Centro de Custo"), preenchida quando aquele valor representa uma área relevante para o custeio de produção.

*Vigência: não — assumido estável; ver Notas se for necessário histórico de reclassificação de área.*

|                            |                                                                                                                     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------------------------|---------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                  | **Tipo lógico**                                                                                                     | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **ID_Valor**               | *referência (Cad_Dimensao_Contabil_Valor, Fase 0) — chave primária (compartilhada com Cad_Dimensao_Contabil_Valor)* | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **ID_Filial**              | *referência (Cad_Filial, Fase 0, opcional)*                                                                         | NOVO na Revisão 4 — localiza fisicamente esta área numa filial específica, a pedido de Alberto: o mesmo centro de custo (ID_Valor, acima) pode ser exclusivo de uma filial/galpão ou compartilhado entre várias filiais (e até entre empresas diferentes, na arquitetura multi-empresa da Fase 0) — quando preenchido, também escopa por filial a busca do valor contábil da área (Valor_Custo_Area_Periodo, seção 7, junto com Cad_Area_Producao_Conta e Cad_Area_Producao_Filtro_Dimensao, abaixo); vazio no caso comum de centro de custo já exclusivo de uma filial. |
| **Tipo_Area**              | *enumeração {produtiva, suporte_producao, apoio_geral, administrativa, vendas}*                                     | Confirma a classificação pedida por Alberto desde o levantamento original. "produtiva" é a área DIRETA — participa do rateio como destino final de custo indireto, nunca como origem. As demais são ÁREAS INDIRETAS — seu custo é distribuído (rateado) para as áreas produtivas via um ou mais drivers (abaixo), nunca fica "solto" nelas.                                                                                                                                                                                                                              |
| **Permite_Rateio_Parcial** | *booleano, opcional* | Confirma o pedido de Alberto: uma área de apoio geral pode ter parte do seu custo indo para PRODUTO (rateado às áreas produtivas, entrando no custo do item) e parte para DESPESA (não rateado, fica como despesa do período) — quando verdadeiro, a divisão entre as duas partes é decidida pelo driver/proporção configurado em Cad_Area_Producao_Driver (abaixo), não travada aqui num percentual fixo. Revisão 115 (documento 411): a divisão sai das **unidades**: o que for apontado para área administrativa ou de vendas é despesa. |
| **Ordem_Rateio** | *número, opcional* | Revisão 115 (documento 411): a posição da área na fila do rateio. Uma área só manda custo para outra de número maior (CI3). |
| **Origem_Custo**           | *enumeração {contabilidade, manual}, opcional, default contabilidade*                                               | NOVO na Revisão 5, a pedido de Alberto — quando a área usa contabilidade externa ao sistema (cliente usa este ERP só para gestão/produção, sem lançar a Contabilidade aqui), Valor_Custo_Area_Periodo (seção 7) passa a vir de um apontamento manual (Mov_Apontamento_Custo_Area, abaixo) em vez de Mov_Lancamento. Vazio equivale a "contabilidade" (caso comum, comportamento das revisões anteriores).                                                                                                                                                                |
| **ID_Ativo_Imobilizado**   | *referência (Cad_Ativo_Imobilizado, Fase 0, opcional)*                                                              | NOVO na Revisão 6, a pedido de Alberto: preenchido quando esta área corresponde a uma máquina própria específica, rastreada como Ativo Imobilizado (Fase 0, seção 12) — cadastro, contador de uso, plano de manutenção preventiva/corretiva e depreciação. Opcional porque nem toda área é uma máquina única (pode ser um conjunto de máquinas, uma célula, ou uma área administrativa sem ativo rastreado).                                                                                                                                                             |

Cad_Area_Producao_Conta

NOVO na Revisão 4, a pedido de Alberto — restringe quais contas contábeis compõem o valor apurado de uma área, para quando ela não deve simplesmente somar tudo que está lançado no seu centro de custo (ex.: Área de Pintura busca só as contas de Salário e Encargos, não todas as contas lançadas naquele centro de custo).

*Vigência: sim — uma área pode incluir/excluir contas ao longo do tempo; Mov_Ordem_Producao_Custo_Rateio_Detalhe (seção 7) sempre referencia a configuração vigente no período apurado.*

*Único: (ID_Valor, ID_Conta_Contabil, Vigencia_Inicio).*

|                       |                                                                |                                                                                                                                                          |
|-----------------------|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**             | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                    |
| **ID_Area_Conta**     | *identificador*                                                | —                                                                                                                                                        |
| **ID_Valor**          | *referência (Cad_Area_Producao)*                               | —                                                                                                                                                        |
| **ID_Conta_Contabil** | *referência (Cad_Conta_Contabil, Fase 0)*                      | —                                                                                                                                                        |
| **ID_Driver** | *referência (Cad_Driver_Custo), opcional* | Revisão 115 (documento 411): por qual driver esta conta é distribuída: o aluguel por m², a energia por kWh. Vazio usa o driver principal da área (CI2). |
| **Comportamento_Custo** | *enumeração {fixo, variavel}, opcional* | Revisão 115 (documento 411): aluguel é fixo; energia da máquina é variável. Vazio vale fixo (CI4). |
| **Vigencia_Inicio**   | *data*                                                         | Primeiro dia em que esta versão vale.                                                                                                                    |
| **Vigencia_Fim**      | *data*                                                         | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2. |
| **Motivo_Vigencia**   | *texto, opcional*                                              | Por que esta versão foi criada.                                                                                                                          |

Cad_Area_Producao_Filtro_Dimensao

NOVO na Revisão 4 — restringe a busca do valor contábil de uma área a dimensões livres ADICIONAIS, combinadas com a própria dimensão em que a área está definida (a estrutura contábil da Fase 0 é de dimensões livres: um lançamento pode carregar Centro de Custo + outras que o cliente configurar, ex.: "Pavilhão"). Não cobre filial — Cad_Filial é um cadastro estruturado à parte, não uma dimensão livre, e tem seu próprio campo em Cad_Area_Producao (ID_Filial, acima).

*Vigência: sim — mesmo padrão de Cad_Area_Producao_Conta, acima.*

*Único: (ID_Valor, ID_Dimensao_Valor_Filtro, Vigencia_Inicio).*

|                              |                                                                |                                                                                                                                                                                            |
|------------------------------|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                    | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                      |
| **ID_Filtro**                | *identificador*                                                | —                                                                                                                                                                                          |
| **ID_Valor**                 | *referência (Cad_Area_Producao)*                               | —                                                                                                                                                                                          |
| **ID_Dimensao_Valor_Filtro** | *referência (Cad_Dimensao_Contabil_Valor, Fase 0)*             | Outro item, de outra dimensão livre, que também precisa bater no lançamento — já carrega, pela sua própria FK, a qual dimensão pertence, sem precisar de um campo de tipo redundante aqui. |
| **Vigencia_Inicio**          | *data*                                                         | Primeiro dia em que esta versão vale.                                                                                                                                                      |
| **Vigencia_Fim**             | *data*                                                         | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                   |
| **Motivo_Vigencia**          | *texto, opcional*                                              | Por que esta versão foi criada.                                                                                                                                                            |

Cad_Driver_Custo

Cadastro parametrizável — cada driver que a Mlegate ou seus clientes precisarem, sem lista fechada no sistema.

*Vigência: não — cadastro de configuração.*

*Único: (Nome).*

|                       |                                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-----------------------|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**             | **Tipo lógico**                                   | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Driver**         | *identificador*                                   | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Nome**              | *texto*                                           | Ex.: "Horas-Máquina", "Quantidade Produzida", "Horas-Homem", "m² Ocupado" — nomes livres.                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Tipo_Captura** | *enumeração {manual, auto_ordem_producao, timer, cadastro_publico}* | "manual" exige apontamento digitado (Mov_Apontamento_Driver, abaixo). "auto_ordem_producao" confirma o pedido de Alberto de que alguns drivers (ex.: quantidade produzida no período) são alimentados automaticamente a partir dos dados da própria produção, sem digitação — o sistema soma Mov_Ordem_Producao.Quantidade_Produzida das ordens concluídas no período/área. "timer" confirma o cronômetro de início/parada pedido por Alberto para drivers de tempo — o operador liga/desliga (Mov_Apontamento_Tempo, abaixo) em vez de alguém cronometrar manualmente. **Revisão 109 (documento 390): ** cadastro_publico: a quantidade vem de `Mov_Objeto_Custo_Medida` (alunos, servidores, metros quadrados). É a base de rateio do setor público (arquivo 22, seção 15). |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida, Fase 0)*         | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

Cad_Area_Producao_Driver

Associa uma área (indireta) ao(s) driver(s) usados para distribuir o custo dela — uma área pode usar mais de um driver simultaneamente (ex.: parte por horas-máquina, parte por m² ocupado), sobretudo quando Permite_Rateio_Parcial=verdadeiro.

*Vigência: sim — uma área pode trocar de driver, ou mudar a proporção entre produto/despesa, ao longo do tempo, sem apagar o rateio já apurado em períodos anteriores (Mov_Ordem_Producao_Custo_Rateio_Detalhe, seção 6, sempre referencia o driver vigente no período apurado).*

*Único: (ID_Valor, ID_Driver, Vigencia_Inicio).*

|                             |                                                                |                                                                                                                                                                                                                                                              |
|-----------------------------|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                   | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                                                                                        |
| **ID_Area_Producao_Driver** | *identificador*                                                | Adicionado na revisão 12 (chave primária declarada). Único por (ID_Valor, ID_Driver, Vigencia_Inicio).                                                                                                                                                       |
| **ID_Valor**                | *referência (Cad_Area_Producao)*                               | —                                                                                                                                                                                                                                                            |
| **ID_Driver**               | *referência (Cad_Driver_Custo)*                                | —                                                                                                                                                                                                                                                            |
| **Eh_Principal** | *booleano* | Revisão 115 (documento 411): o driver das contas que não escolheram outro, e do custo que a área recebe. Um por área (CI2). |
| **Vigencia_Inicio**         | *data*                                                         | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                        |
| **Vigencia_Fim**            | *data*                                                         | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                                                                     |
| **Motivo_Vigencia**         | *texto, opcional*                                              | Por que esta versão foi criada.                                                                                                                                                                                                                              |

Mov_Apontamento_Driver

O valor de um driver, numa área, num período — a métrica real usada para ratear (seção 6), nunca uma taxa fixa presumida.

*Vigência: não — é um evento por período; um período já apontado não é sobrescrito, uma correção é um novo registro (positivo ou negativo), mesma filosofia de nunca sobrescrever histórico já usada em todo o dicionário.*

|                    |                                                                |                                                                                                                                                                                                                                  |
|--------------------|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**          | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                                                            |
| **ID_Apontamento** | *identificador*                                                | —                                                                                                                                                                                                                                |
| **ID_Valor**       | *referência (Cad_Area_Producao)*                               | —                                                                                                                                                                                                                                |
| **ID_Driver**      | *referência (Cad_Driver_Custo)*                                | —                                                                                                                                                                                                                                |
| **ID_Filial**      | *referência (Cad_Filial)*                                      | O rateio acontece por filial, mesma granularidade já usada no custo médio de Estoque.                                                                                                                                            |
| **Periodo**        | *competência*                                                  | —                                                                                                                                                                                                                                |
| **ID_OP** | *referência (Mov_Ordem_Producao), opcional* | Revisão 115 (documento 411): a ordem que consumiu estas unidades. Cada apontamento tem uma ordem **ou** uma área de destino. |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | Revisão 115 (documento 411): a fase, quando se sabe. |
| **ID_Area_Destino** | *referência (Cad_Area_Producao), opcional* | Revisão 115 (documento 411): a área que consumiu estas unidades: os m² que ela ocupa, as horas que a manutenção deu a ela. Área administrativa ou de vendas: o custo é despesa. |
| **Valor_Apontado** | *número* | A quantidade do driver naquela área/filial/período — ex.: 480 horas-máquina em setembro/2026, área "Produção — Planta 2". Revisão 115 (documento 411): sempre em **unidades** do driver, nunca em percentual. O ERP soma as unidades do mês e calcula a parte de cada destino (CI1). |
| **Origem**         | *enumeração {manual, auto_ordem_producao, timer}*              | Espelha Cad_Driver_Custo.Tipo_Captura no momento deste apontamento específico.                                                                                                                                                   |
| **ID_Origem**      | *identificador do registro de origem, opcional*                | Referência genérica, mesmo padrão já usado em todo o dicionário — vazio quando Origem=manual; aponta para a Mov_Ordem_Producao de origem quando auto_ordem_producao; aponta para o Mov_Apontamento_Tempo de origem quando timer. |

Mov_Apontamento_Custo_Area

NOVO na Revisão 5, a pedido de Alberto — o valor do custo de uma área, informado manualmente por período, para quando a área usa Origem_Custo=manual (Cad_Area_Producao, acima): cobre o caso de contabilidade externa ao sistema, sem Mov_Lancamento aqui para somar.

*Vigência: não — é um evento por período; uma correção de um período já informado é um novo registro (positivo ou negativo), mesma filosofia de nunca sobrescrever histórico já usada em todo o dicionário.*

|                          |                                                                |                                                                                                                                                                                                             |
|--------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                                       |
| **ID_Apontamento_Custo** | *identificador*                                                | —                                                                                                                                                                                                           |
| **ID_Valor**             | *referência (Cad_Area_Producao)*                               | —                                                                                                                                                                                                           |
| **ID_Filial**            | *referência (Cad_Filial, Fase 0, opcional)*                    | Mesma granularidade de Valor_Custo_Area_Periodo (seção 7) — preenchido quando a área não está amarrada a uma única filial (Cad_Area_Producao.ID_Filial vazio) e o valor precisa ser informado por filial.   |
| **Periodo**              | *competência*                                                  | Mesma granularidade mensal já usada no rateio (seção 7).                                                                                                                                                    |
| **ID_Driver** | *referência (Cad_Driver_Custo), opcional* | Revisão 115 (documento 411): o mesmo papel do driver na conta, para a área com custo digitado. Uma linha por driver. Vazio usa o principal. |
| **Comportamento_Custo** | *enumeração {fixo, variavel}, opcional* | Revisão 115 (documento 411): vazio vale fixo. |
| **Valor_Informado**      | *número*                                                       | O valor de custo da área naquele período, informado manualmente — substitui integralmente a soma de Mov_Lancamento para esta área/período; os dois não coexistem (ver comportamento de aplicação, seção 7). |

Mov_Apontamento_Tempo

O cronômetro de início/parada pedido por Alberto — o operador liga ao começar uma operação/permanência numa área e desliga ao terminar, em vez de alguém medir manualmente. Revisão 2: passa a suportar, lado a lado, os dois padrões de uso que Alberto confirmou que precisam coexistir — apontamentos discretos, um por operação (vários registros curtos), e um apontamento único e longo com pausas registradas à parte (abaixo) — porque a disciplina do operador/processo varia e um padrão só não cobre todo caso.

*Vigência: não — é um evento; cada início/parada é um novo registro.*

|                              |                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|------------------------------|----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                    | **Tipo lógico**                                                            | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **ID_Apontamento_Tempo**     | *identificador*                                                            | —                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **ID_OP**                    | *referência (Mov_Ordem_Producao, seção 6, opcional)*                       | Preenchido quando o tempo está ligado a uma ordem de produção específica; vazio para tempo de área que não se atribui a uma OP única (ex.: manutenção preventiva geral).                                                                                                                                                                                                                                                                      |
| **ID_Fase_OP**               | *referência (Mov_Ordem_Producao_Fase, seção 6, opcional)*                  | Quando a ordem usa fases (seção 5 e 6), amarra o tempo à fase específica — mais preciso que só ID_OP + ID_Valor. Opcional: nem toda ordem usa fases (caso degenerado) e nem todo apontamento está ligado a uma ordem.                                                                                                                                                                                                                         |
| **ID_Valor**                 | *referência (Cad_Area_Producao)*                                           | A área onde o tempo foi gasto.                                                                                                                                                                                                                                                                                                                                                                                                                |
| **ID_Participante_Operador** | *referência (Cad_Participante)*                                            | Quem operou — mesmo cadastro único do Fase 0.                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Data_Hora_Inicio**         | *data/hora*                                                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **Data_Hora_Fim**            | *data/hora, opcional*                                                      | Vazio enquanto o cronômetro está rodando.                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Horas_Efetivas**           | *número, opcional*                                                         | Calculado na conclusão: duração bruta (Data_Hora_Fim − Data_Hora_Inicio) menos a soma das durações de Mov_Apontamento_Tempo_Intervalo ligados a este apontamento (abaixo) — sem nenhum intervalo registrado, igual à duração bruta. É este campo, nunca a duração bruta, que alimenta o driver de tempo (ver comportamento de aplicação, abaixo) — confirma o pedido de Alberto de que horas efetivas importam mais do que início/fim brutos. |
| **Status**                   | *enumeração {em_andamento, concluido}*                                     | —                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| **ID_Contrato**              | *referência (Cad_Gestao_Contrato, Fase 6 — Gestão de Contratos, opcional)* | Adicionado nesta revisão (8): preenchido quando este apontamento está sendo cobrado sob um contrato por hora corrida (módulo Fase 6, novo, construído em paralelo). Reaproveita o MESMO apontamento já usado para ratear custo de área/driver (acima) — sem duplicar estrutura, mesmo princípio já documentado no Documento Analítico: "timesheet é uma única entidade de dado, reaproveitada por Produção, Contratos e Projetos".            |

Mov_Apontamento_Tempo_Intervalo

Uma pausa (café, almoço, outra) dentro de um único apontamento de tempo longo — o segundo padrão de uso pedido por Alberto, coexistindo com o padrão de apontamentos discretos (vários Mov_Apontamento_Tempo curtos, um por operação, acima); qual padrão usar em cada área/processo é decisão operacional, não uma trava do sistema.

*Vigência: não — é um evento; cada pausa é um novo registro.*

|                                |                                              |                                                                        |
|--------------------------------|----------------------------------------------|------------------------------------------------------------------------|
| **Campo**                      | **Tipo lógico**                              | **Descrição / regra**                                                  |
| **ID_Intervalo**               | *identificador*                              | —                                                                      |
| **ID_Apontamento_Tempo**       | *referência (Mov_Apontamento_Tempo)*         | —                                                                      |
| **Data_Hora_Inicio_Intervalo** | *data/hora*                                  | —                                                                      |
| **Data_Hora_Fim_Intervalo**    | *data/hora, opcional*                        | Vazio enquanto a pausa está em curso, mesmo padrão do apontamento pai. |
| **Tipo**                       | *enumeração {cafe, almoco, outro}, opcional* | —                                                                      |

*Comportamento de aplicação (não são campos novos): ao concluir um Mov_Apontamento_Tempo (Data_Hora_Fim preenchida, Status=concluido), o sistema calcula Horas_Efetivas — duração bruta menos a soma dos intervalos ligados a ele — e gera automaticamente um Mov_Apontamento_Driver (Origem=timer, ID_Origem=ID_Apontamento_Tempo) pelo valor de Horas_Efetivas, nunca pela duração bruta, para o driver de tempo associado àquela área em Cad_Area_Producao_Driver — sem digitação adicional. Vale igualmente para os dois padrões de uso: um apontamento discreto sem nenhum intervalo (Horas_Efetivas = duração bruta) e um apontamento único e longo com um ou mais intervalos registrados (Horas_Efetivas = duração bruta menos pausas), fechando o pedido original de Alberto de que o operador só liga/desliga o cronômetro e as pausas, sem cálculo manual.*

5\. Fases de Produção

Responde ao comentário de Alberto: cada fase do processo produtivo consome o seu próprio grupo de matérias-primas e o seu próprio conjunto de recursos — sequenciar essas fases permite montar um Gantt do projeto/produção, verificar recursos, e, sobretudo, fazer a Expedição separar material por fase em vez de colocar tudo do lado da máquina logo na abertura da ordem, o que pode não ser funcional por organização de fábrica (comportamento de aplicação detalhado na seção 6, junto com a Ordem de Produção). Só existe cadastro de fase para os dois modos com estrutura registrada (padrão e receita, seção 3) — a produção personalizada, por não ter cabeçalho de estrutura prévio, tem sua sequência de fases construída inteiramente dentro da própria ordem (Mov_Ordem_Producao_Fase, seção 6), mesmo padrão de "a personalizada só existe dentro da ordem" já usado para os itens de estrutura. Revisão 3: Alberto confirmou que caminhos paralelos que se fundem num momento também acontecem em produção comum (não só em projeto) — por isso o sequenciamento deixa de ser só um número linear e ganha um grafo de precedência de verdade (abaixo), parte do motor central de fase, não uma extensão exclusiva de Gestão de Projetos.

Cad_Estrutura_Producao_Fase

Uma fase padrão do processo produtivo de uma estrutura — o passo (ex.: "Corte", "Montagem", "Pintura", "Embalagem") e a sua posição na sequência.

*Vigência: sim — acompanha a versão da estrutura pai; uma mudança de sequência ou de fases nasce como nova Versao do cabeçalho (seção 3), preservando o que cada ordem já aberta usou.*

|                     |                                                |                                                                                                                                                                                                                                                                                                          |
|---------------------|------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**           | **Tipo lógico**                                | **Descrição / regra**                                                                                                                                                                                                                                                                                    |
| **ID_Fase**         | *identificador*                                | —                                                                                                                                                                                                                                                                                                        |
| **ID_Fase_Versao**  | *identificador da versão*                      | Chave primária da versão (tabela física Cad_Estrutura_Producao_Fase_Versao). ID_Fase é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2.                                                                                           |
| **ID_Estrutura**    | *referência (Cad_Estrutura_Producao, seção 3)* | A estrutura (BOM) à qual esta fase pertence — mesma versão vigente referenciada pelo cabeçalho.                                                                                                                                                                                                          |
| **Nome_Fase**       | *texto*                                        | —                                                                                                                                                                                                                                                                                                        |
| **Descricao_Fase**  | *texto, opcional*                              | NOVO na Revisão 3, a pedido de Alberto — orientação/instrução de trabalho para quem executa a fase (cuidados, sequência de operações, ponto de verificação), mais detalhada que o Nome_Fase curto.                                                                                                       |
| **Ordem_Sequencia** | *número*                                       | A posição da fase no caso simples e linear (1, 2, 3...) — funciona como sugestão de exibição/default quando a fase não tem nenhuma precedência declarada em Cad_Estrutura_Producao_Fase_Precedencia (abaixo); quando o processo ramifica ou converge, quem manda é o grafo, não este número (ver Notas). |
| **Terceirizacao** | *enumeração {nao, pode, sempre}, opcional* | Revisão 115 (documento 410): se a fase pode ser feita fora. Vazio vale `nao` (AG4). |
| **Prazo_Terceiro_Dias** | *número, opcional* | Revisão 115 (documento 410): dias corridos entre mandar e receber de volta. |
| **Vigencia_Inicio** | *data*                                         | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                                                                    |
| **Vigencia_Fim**    | *data*                                         | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                                                                                                                 |
| **Motivo_Vigencia** | *texto, opcional*                              | Por que esta versão foi criada.                                                                                                                                                                                                                                                                          |

Cad_Estrutura_Producao_Fase_Recurso

O "conjunto de recursos" pedido por Alberto — associa a uma fase uma ou mais áreas de produção necessárias para executá-la (ex.: uma célula de montagem e, ao mesmo tempo, inspeção de qualidade).

*Vigência: não — associação simples; uma mudança no conjunto de recursos necessário, ou na capacidade/tempo de um deles, é editada diretamente na linha, por ser atributo da estrutura (versão), não de uma ordem já em andamento.*

|                              |                                                                         |                                                                                                                                                                                                                                                                                                                                                                                                                     |
|------------------------------|-------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                    | **Tipo lógico**                                                         | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                               |
| **ID_Fase_Recurso**          | *identificador*                                                         | —                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Fase**                  | *referência (Cad_Estrutura_Producao_Fase)*                              | —                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Valor**                 | *referência (Cad_Area_Producao, seção 4)*                               | O recurso (área) necessário — mesmo cadastro de área usado no restante do módulo; uma fase pode ter mais de uma linha aqui quando precisa de mais de um recurso ao mesmo tempo.                                                                                                                                                                                                                                     |
| **Capacidade_Maxima_Lote**   | *número, opcional*                                                      | NOVO na Revisão 4, a pedido de Alberto — a quantidade máxima que este recurso processa de uma vez, no mesmo tempo fixo (ex.: um reator com capacidade de 5.000 kg por passada). Preenchido só quando o recurso tem essa limitação; vazio significa sem limite relevante (caso comum, duração linear/direta, ver comportamento de aplicação abaixo).                                                                 |
| **Tempo_Fixo_Processamento** | *número, opcional, em horas*                                            | NOVO na Revisão 4 — o tempo de uma passada dentro da capacidade acima, independente da quantidade (cozinhar 100 kg leva o mesmo tempo que cozinhar 5.000 kg). Quando a quantidade de uma ordem ultrapassa Capacidade_Maxima_Lote, o número de passadas necessárias é ARREDONDAR PARA CIMA(quantidade ÷ Capacidade_Maxima_Lote), e o tempo total multiplica por esse número (ver comportamento de aplicação abaixo). |
| **Quantidade_Por_Hora** | *número, opcional* | Revisão 115 (documento 410): quanto sai por hora, na unidade do produto da ordem, na velocidade 1. Não se usa junto com a passada (AG1). |
| **Tempo_Preparacao** | *número, opcional* | Revisão 115 (documento 410): horas de preparo antes de começar (acerto, troca de cor, limpeza). |
| **Grupo_Preparacao** | *código (30), opcional* | Revisão 115 (documento 410): o que torna o preparo menor quando se repete: mesma cor, mesmo papel, mesmo molde (AG2). |
| **Tempo_Preparacao_Mesmo_Grupo** | *número, opcional* | Revisão 115 (documento 410): horas de preparo quando a fase anterior na máquina é do mesmo grupo. Vazio vale o preparo cheio. |

Cad_Estrutura_Producao_Fase_Precedencia

NOVO na Revisão 3 — o grafo de precedência entre fases: cada linha diz "esta fase só pode começar depois daquela outra terminar". Uma fase com mais de uma linha aqui como sucessora exige TODAS as predecessoras concluídas (convergência); uma fase que aparece como predecessora em mais de uma linha libera vários caminhos ao mesmo tempo (paralelismo) — cobre exatamente o cenário de caminhos paralelos que se fundem que Alberto descreveu.

*Vigência: sim — acompanha a versão da estrutura pai, mesmo padrão das demais entidades desta seção.*

*Único: (ID_Fase_Predecessora, ID_Fase_Sucessora, Tipo_Vinculo, Vigencia_Inicio).*

|                          |                                            |                                                                                                                                                                      |
|--------------------------|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                | **Tipo lógico**                            | **Descrição / regra**                                                                                                                                                |
| **ID_Precedencia**       | *identificador*                            | —                                                                                                                                                                    |
| **ID_Fase_Predecessora** | *referência (Cad_Estrutura_Producao_Fase)* | A fase que precisa terminar primeiro.                                                                                                                                |
| **ID_Fase_Sucessora**    | *referência (Cad_Estrutura_Producao_Fase)* | A fase que depende da predecessora — as duas devem pertencer à mesma ID_Estrutura (regra de negócio, não travada estruturalmente por este campo sozinho, ver Notas). |
| **Tipo_Vinculo**         | *enumeração {fim_inicio, inicio_inicio, fim_fim, inicio_fim}, opcional* | Revisão 78 (documento 300; Q300-2): como a sucessora depende da predecessora. Vazio vale `fim_inicio` (o comportamento de sempre). |
| **Defasagem_Horas**      | *número, opcional*                         | Revisão 78 (documento 300; Q300-2): atraso (positivo) ou antecipação (negativo) em horas do vínculo; segue a base de tempo da fase sucessora (PJ2). Vazio vale zero. |
| **Vigencia_Inicio**      | *data*                                     | Primeiro dia em que esta versão vale.                                                                                                                                |
| **Vigencia_Fim**         | *data*                                     | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.             |
| **Motivo_Vigencia**      | *texto, opcional*                          | Por que esta versão foi criada.                                                                                                                                      |

*Comportamento de aplicação — capacidade do recurso por passada (não são campos novos, NOVO na Revisão 4): quando Capacidade_Maxima_Lote e Tempo_Fixo_Processamento estão preenchidos para um recurso desta fase, o número de passadas necessárias numa ordem específica é sempre ARREDONDAR PARA CIMA(Mov_Ordem_Producao.Quantidade_Planejada ÷ Capacidade_Maxima_Lote), e a duração real da fase usada no Gantt é esse número de passadas × Tempo_Fixo_Processamento — as três estimativas PERT de Mov_Ordem_Producao_Fase (Duracao_Estimada_Otimista/Realista/Pessimista, seção 6) passam a ser entendidas como o tempo de UMA passada, não da ordem inteira. O driver de custo associado a este recurso (Cad_Area_Producao_Driver, seção 4) continua livre: pode ser de horas (alimentado por esse cálculo), de quantidade produzida (já coberto por Cad_Driver_Custo.Tipo_Captura=auto_ordem_producao, quando o que importa é energia/custo proporcional ao volume processado, não ao tempo) ou de número de passadas ("Passagem") — este último nunca gera um Mov_Apontamento_Driver: é sempre calculado on-the-fly a partir dos mesmos dados, inclusive o total do período usado no rateio (Quantidade_Driver_Periodo, seção 7), mesmo princípio de nunca armazenar o que pode ser derivado já usado em todo o dicionário. Sem os dois campos preenchidos, o comportamento é o linear já usado nas revisões anteriores (caso degenerado).*

6\. Ordem de Produção

O evento central do módulo — o que efetivamente está sendo produzido, com que estrutura e em que status. Revisão 2: o cabeçalho passou a distinguir Mlegate como quem produz para si mesma (caso original, Revisão 1) de Mlegate como industrializadora de material de terceiro (seção 8.2), e a ordem passou a poder ter fases (seção 5), com liberação de material por fase em vez de tudo de uma vez. Revisão 3: a fusão com Gestão de Projetos (seção 1) chega até aqui — a mesma ordem que hoje cobre uma fabricação simples também cobre um projeto sob encomenda, com stakeholder, estimativa em três pontos por fase e grafo de precedência, sem nenhuma estrutura nova em paralelo.

Mov_Ordem_Producao

O cabeçalho de uma ordem de produção.

*Vigência: não — evento de produção; uma correção relevante depois de concluída é tratada como nova ordem (ex.: reprocesso), não como edição retroativa desta.*

*Único: (ID_Filial, Numero).*

|                                                        |                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|--------------------------------------------------------|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_OP** | *identificador* | — |
| **ID_Filial** | *referência (Cad_Filial)* | — |
| **Numero** | *código (20)* | Revisão 117 (documento 421): o número que a pessoa vê, sem buraco e por filial. Sai de `Cad_Numerador`. O identificador do banco é um só para todas as empresas e não serve para isso (NR1). |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | O produto final a ser produzido nesta ordem. |
| **Tipo_Producao** | *enumeração {estrutura_padrao, personalizada, receita}* | Confirmado/sobrescrito no momento de abrir a ordem — Cad_Produto_Servico_Dados_Producao.Tipo_Producao_Padrao (seção 2) é só a sugestão de pré-preenchimento. |
| **ID_Estrutura** | *referência (Cad_Estrutura_Producao, opcional)* | A versão vigente da estrutura usada como ponto de partida — vazio quando Tipo_Producao=personalizada, já que não existe cabeçalho de estrutura nesse caso (seção 3). |
| **ID_OP_Pai** | *referência (Mov_Ordem_Producao), opcional* | Revisão 115 (documento 411): a ordem que pediu esta. O motor do carro tem a ordem dele, filha da ordem do carro. |
| **ID_Plano_Producao_Item** | *referência (Mov_Plano_Producao_Item), opcional* | Revisão 115 (documento 411): a linha do plano que gerou a ordem. |
| **ID_Ordem_Corte** | *referência (Mov_Ordem_Corte), opcional* | Revisão 115 (documento 413): o corte que juntou esta ordem com as das outras cores e tamanhos. |
| **Quantidade_Planejada** | *número* | NOVO na Revisão 4: quando a estrutura usada (ID_Estrutura, acima) tem Tamanho_Lote_Producao preenchido (seção 3), este valor precisa resultar num número inteiro de lotes (Quantidade_Planejada ÷ Tamanho_Lote_Producao) — o lote em si pode ser fracionário, é a contagem de lotes que precisa ser inteira; validação de camada de aplicação, ver Notas. |
| **Quantidade_Produzida** | *número, opcional* | Preenchida na conclusão — pode divergir da planejada (sobra, quebra, ou ajuste de receita). |
| **Data_Abertura** | *data/hora* | — |
| **Data_Conclusao** | *data/hora, opcional* | — |
| **Status** | *enumeração {aberta, em_producao, concluida, cancelada}* | — |
| **ID_Lote_Produto_Acabado** | *referência (Cad_Lote_Produto, Fase 1 — Estoque, opcional)* | Preenchido na conclusão, só quando o produto final usa controle de lote e Tipo_Ordem=producao_propria (abaixo) — é este lote que recebe a entrada física em Estoque (ver comportamento de aplicação abaixo). |
| **Tipo_Ordem** | *enumeração {producao_propria, industrializacao_terceiro}* | NOVO nesta revisão, para o comentário de Alberto sobre industrialização por encomenda no sentido inverso (seção 8.2). "producao_propria" é o caso original da Revisão 1 — a ordem produz estoque da própria Mlegate. "industrializacao_terceiro" é a ordem aberta para processar material de um terceiro, que continua sendo propriedade dele, não da Mlegate. |
| **ID_Participante_Encomendante** | *referência (Cad_Participante, opcional)* | Preenchido quando Tipo_Ordem=industrializacao_terceiro — o dono do material recebido para industrialização (seção 8.2). |
| **ID_Nota_Fiscal_Entrada_Item_Remessa_Recebida** | *referência (Mov_Nota_Fiscal_Entrada_Item, Fase 1 — Compras, opcional)* | A nota de remessa do encomendante, recebida pela Mlegate, quando Tipo_Ordem=industrializacao_terceiro (seção 8.2). |
| **ID_Nota_Fiscal_Saida_Item_Retorno** | *referência (Mov_Nota_Fiscal_Saida_Item, Fase 1 — CRM & Vendas, opcional)* | A nota de retorno do produto industrializado ao encomendante, quando Tipo_Ordem=industrializacao_terceiro (seção 8.2). |
| **ID_Nota_Fiscal_Saida_Item_Servico_Industrializacao** | *referência (Mov_Nota_Fiscal_Saida_Item, Fase 1 — CRM & Vendas, opcional)* | A nota de cobrança do serviço de industrialização prestado, quando Tipo_Ordem=industrializacao_terceiro — receita da Mlegate, separada do valor do material (que nunca foi dela) (seção 8.2). |
| **Eh_Projeto** | *booleano, opcional* | NOVO na Revisão 3 — marca esta ordem como um projeto sob encomenda (Gestão de Projetos, seção 1) em vez de uma fabricação simples. Não substitui Tipo_Ordem — é um eixo independente: uma ordem pode ser projeto E industrialização de terceiro ao mesmo tempo. Quando verdadeiro, admite Mov_Ordem_Producao_Stakeholder (abaixo) e as três estimativas de Mov_Ordem_Producao_Fase tendem a divergir de fato entre si; quando falso/vazio (caso comum), Mov_Ordem_Producao_Stakeholder fica vazio e as três estimativas normalmente vêm iguais — mesma estrutura nos dois casos, só muda o padrão de preenchimento (ver comportamento de aplicação, abaixo). |
| **Codigo_Op_Sped** | *código (até 30), opcional* | Novo na revisão 3 (documento 37). COD_DOC_OP dos registros K230, K250 e K290: código da ordem com até 30 posições; vazio usa o número interno da ordem, desde que caiba. |

*Revisão 3 --- campos novos (documento 37): Codigo_Op_Sped.*

*Comportamento de aplicação — fechamento de período (NOVO na Revisão 10, não é um campo novo de dados): pelo mesmo motor transversal da Fase 0 (Cad_Bloco_Fechamento/Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial, seção 10 daquele documento, revisão 37), o bloco "producao" trava, por Filial e pela competência derivada da data de cada evento, o módulo INTEIRO — não só a apuração de custo, como poderia parecer à primeira vista. Confirmado por Alberto, literalmente: "na produção, travou não entra nada e nem altera nada com data do período fechado. nem requisições nem nada". Três pontos de gate, cada um consultando Cad_Periodo_Fechamento_Filial pela combinação Bloco="producao" + Filial + competência derivada da própria data do evento (mesmo regime fail-closed dos demais blocos travados — nenhuma combinação sem registro é tratada como aberta por omissão): (1) Mov_Ordem_Producao (acima) — nenhuma ordem nova, nem alteração de uma existente, com Data_Abertura cuja competência esteja fechada para a Filial (ID_Filial, acima); (2) requisição/liberação de material por fase — o mecanismo já descrito nesta seção, adiante: Mov_Ordem_Producao_Fase.Data_Inicio_Real, que dispara a saída física dos Mov_Ordem_Producao_Item daquela fase — uma fase só passa a em_andamento, liberando material, se a competência derivada dessa data, para a Filial da ordem, estiver aberta; (3) apuração de custo da produção — Mov_Ordem_Producao_Custo_Apurado (seção 7): nenhuma apuração nova com Data_Hora_Apuracao numa competência fechada. Diferente de Compras (único bloco do dicionário, até agora, com validação de PENDÊNCIA no próprio fechamento, seção 6 daquele documento), Produção foi expressamente confirmada por Alberto como SEM essa validação: "com relação a produção não \[valida\], pois existem ordens de produção que passam de um mês para o outro" — uma ordem, fase ou apuração já em andamento antes do fechamento continua normalmente depois dele, sem impedir o fechamento do período e sem ficar ela própria travada; o gate alcança só o que seria NOVO ou ALTERADO com data dentro da competência já fechada — os apontamentos/requisições da mesma ordem, feitos após a reabertura do período seguinte e já com data dentro do período aberto, seguem sem nenhuma restrição adicional.*

Mov_Ordem_Producao_Stakeholder

NOVO na Revisão 3 — um participante com papel específico de projeto (patrocinador, interessado, entre outros), preenchido só quando Eh_Projeto=verdadeiro. Mesma estrutura para os dois casos; a apresentação (telas) é que muda conforme a ordem é uma fabricação simples ou um projeto — decisão de camada de aplicação, fora deste dicionário de dados.

*Vigência: não — associação simples; uma mudança de papel é sobrescrita direta na linha, sem histórico nesta revisão (ver Notas se for necessário).*

|                       |                                   |                                                                                                                 |
|-----------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **Campo**             | **Tipo lógico**                   | **Descrição / regra**                                                                                           |
| **ID_Stakeholder_OP** | *identificador*                   | —                                                                                                               |
| **ID_OP**             | *referência (Mov_Ordem_Producao)* | —                                                                                                               |
| **ID_Participante**   | *referência (Cad_Participante)*   | Mesmo cadastro único do Fase 0.                                                                                 |
| **Papel**             | *texto*                           | Ex.: "Patrocinador", "Interessado", "Cliente final" — texto livre nesta revisão, sem lista fechada (ver Notas). |

Mov_Ordem_Producao_Fase

A instância real de uma fase dentro de uma ordem específica — quando começou, quando terminou, em que status; a fonte de dados do Gantt de produção (consulta/relatório sobre estes campos, não uma entidade adicional).

*Vigência: não — evento por ordem; cada OP constrói seu próprio conjunto de fases.*

|                                 |                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                       | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Fase_OP**                  | *identificador*                                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_OP**                       | *referência (Mov_Ordem_Producao)*                              | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_Fase**                     | *referência (Cad_Estrutura_Producao_Fase, seção 5, opcional)*  | Vazio quando Tipo_Producao=personalizada (sem estrutura cadastrada de origem) ou quando a ordem não usa fases (caso degenerado, ver comportamento de aplicação abaixo).                                                                                                                                                                                                                                                                                                                                                 |
| **ID_Entregavel**               | *referência (Mov_Ordem_Producao_Entregavel, abaixo, opcional)* | NOVO na Revisão 9 — o entregável do projeto ao qual esta fase pertence, quando a ordem é um projeto (Eh_Projeto=verdadeiro, acima) e este entregável agrupa esta fase; vazio quando a fase não pertence a nenhum entregável específico, ou quando a ordem não é um projeto. Um entregável é composto por 1 ou N fases (ver comportamento de aplicação, abaixo).                                                                                                                                                         |
| **Nome_Fase**                   | *texto*                                                        | Copiado de Cad_Estrutura_Producao_Fase.Nome_Fase quando ID_Fase preenchido; digitado diretamente quando personalizada — mesmo padrão de "a personalizada digita o que a estrutura cadastrada preveria" já usado em Mov_Ordem_Producao_Item.                                                                                                                                                                                                                                                                             |
| **Descricao_Fase**              | *texto, opcional*                                              | NOVO na Revisão 3 — copiado de Cad_Estrutura_Producao_Fase.Descricao_Fase quando ID_Fase preenchido; digitado diretamente quando personalizada, mesmo padrão de Nome_Fase.                                                                                                                                                                                                                                                                                                                                              |
| **Ordem_Sequencia**             | *número*                                                       | Idem — copiado ou digitado; sugestão de exibição/default quando não há precedência declarada (ver Cad_Estrutura_Producao_Fase_Precedencia, seção 5, e Mov_Ordem_Producao_Fase_Precedencia, abaixo).                                                                                                                                                                                                                                                                                                                     |
| **Data_Inicio_Planejada**       | *data/hora, opcional*                                          | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Data_Fim_Planejada**          | *data/hora, opcional*                                          | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Data_Inicio_Real**            | *data/hora, opcional*                                          | Preenchida ao iniciar a fase — é este preenchimento que dispara a liberação de material daquela fase (ver comportamento de aplicação abaixo).                                                                                                                                                                                                                                                                                                                                                                           |
| **Data_Fim_Real**               | *data/hora, opcional*                                          | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Duracao_Estimada_Otimista**   | *número, opcional*                                             | NOVO na Revisão 3 — estimativa em três pontos (estilo PERT), em horas. Em produção comum (Eh_Projeto=falso) os três valores costumam vir iguais entre si, refletindo uma duração conhecida, sem incerteza real; em projeto (Eh_Projeto=verdadeiro) costumam divergir de fato. O prazo esperado ponderado nunca fica armazenado — é sempre calculado quando precisar (fórmula clássica: (otimista + 4×realista + pessimista) ÷ 6), mesmo princípio de não guardar o que pode ser derivado já usado em todo o dicionário. |
| **Duracao_Estimada_Realista**   | *número, opcional*                                             | Idem.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Duracao_Estimada_Pessimista** | *número, opcional*                                             | Idem.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Status**                      | *enumeração {planejada, em_andamento, concluida, cancelada}*   | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Percentual_Concluido**        | *número, opcional*                                             | Revisão 78 (documento 300; Q300-5): de 0 a 100, digitado pelo responsável. Fase `concluida` vale 100. O avanço da ordem e do entregável é **derivado** dele (PJ7). |
| **Base_Tempo**                  | *enumeração {corrido, util}, opcional*                         | Revisão 78 (documento 300; Q300-1 e Q300-10, D-N834 e D-N836): **corrido** = tempo, as horas correm no relógio, 24 horas por dia, sem fim de semana nem feriado; **util** = período, as horas correm só no expediente, nos dias úteis e descontando os feriados da filial (PJ2). Vazio vale `util` quando a ordem é projeto (`Eh_Projeto`) e `corrido` quando não é. |
| **Executada_Por_Terceiro** | *booleano, opcional* | Revisão 115 (documento 410): verdadeiro: a fase é feita fora e não ocupa máquina. O material continua em `Mov_Ordem_Producao_Item.Terceirizado`. |
| **ID_Participante_Terceiro** | *referência (Cad_Participante), opcional* | Revisão 115 (documento 410): quem faz. |
| **Prazo_Terceiro_Dias** | *número, opcional* | Revisão 115 (documento 410): copiado da estrutura, e a pessoa pode mudar. |
| **Data_Hora_Confirmacao_Programacao** | *data/hora, opcional* | Revisão 115 (documento 410): quando alguém aceitou as datas sugeridas. Só então `Data_Inicio_Planejada` e `Data_Fim_Planejada` são gravadas (AG8). |
| **ID_Usuario_Confirmacao_Programacao** | *referência (Cad_Usuario), opcional* | Revisão 115 (documento 410): quem aceitou. |

Mov_Ordem_Producao_Entregavel

NOVO na Revisão 9 — o entregável de um projeto: um resultado do projeto mapeado a um subconjunto de fases (ID_Entregavel, acima), com destino contábil e prazo de entrega próprios — mais amplo que o subproduto físico (seção 3 e 6), porque nem sempre é uma saída física (ex.: uma etapa de instalação que vira Imobilizado diretamente). Fecha o ponto que tinha ficado deliberadamente de fora ao fundir Gestão de Projetos nesta revisão 3, a pedido do módulo Fase 6 Gestão de Contratos, que referencia esta mesma entidade para faturar por entregável concluído (ver Introdução e Notas).

*Vigência: não — evento por ordem; um entregável não muda de projeto depois de criado, mesma filosofia de imutabilidade de evento já usada no restante do dicionário.*

|                           |                                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|---------------------------|---------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                 | **Tipo lógico**                                   | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Entregavel**         | *identificador*                                   | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_OP**                 | *referência (Mov_Ordem_Producao, acima)*          | Só relevante quando a ordem está marcada como projeto (Eh_Projeto=verdadeiro, acima) — mesmo campo/flag já usado para isso no cabeçalho; não travei estruturalmente que só ordens de projeto possam ter entregável, mas é o uso esperado (ver Notas).                                                                                                                                                                                                                                                                                                                                                   |
| **Nome**                  | *texto*                                           | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Descricao**             | *texto, opcional*                                 | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_Destinacao**         | *referência (Cad_Destinacao, Fase 0)*             | O destino contábil/fiscal deste entregável especificamente — Imobilizado, Custo de Produção diferido, ou Serviço/Produto em elaboração —, não do projeto inteiro. Reativa exatamente o ponto que o Documento Analítico original já previa: um mesmo projeto de implantação de planta pode ter uma edificação indo para uma conta de Imobilizado, máquinas para outra, e deslocamentos para despesa — cada entregável com sua própria linha aqui, em vez de uma única destinação no cabeçalho da ordem (Cad_Destinacao já prevê esse uso, "reaproveitado por Compras, Importação e Gestão de Projetos"). |
| **Data_Entrega_Estimada** | *data*                                            | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Data_Entrega_Real**     | *data, opcional*                                  | Preenchida na conclusão do entregável (Status=concluido, abaixo).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Status**                | *enumeração {em_andamento, concluido, cancelado}* | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_Lote_Conclusao**     | *referência (Mov_Lote_Lancamento), opcional*      | Revisão 78 (documento 300; Q300-7): o lote contábil da transferência do custo do entregável. Só é preenchido depois que o contador responder a C385 (PJ10). |
| **ID_Ativo**              | *referência (Cad_Ativo_Imobilizado), opcional*    | Revisão 78 (documento 300; Q300-7): o ativo criado na conclusão, quando a rota da destinação é imobilizado (PJ10). |
| **Valor_Capitalizado**    | *número (19,4), opcional*                         | Revisão 78 (documento 300; Q300-7): o custo do entregável **na conclusão**, retrato imutável (PJ9 e PJ10). |
| **Capitaliza_Juros** | *booleano, opcional* | Revisão 107 (documento 384): verdadeiro na obra demorada: os juros do período entram no custo (VL23). |
| **Tratamento_Fiscal_Juros** | *enumeração {custo, exclusao_imediata}, opcional* | Revisão 107 (documento 384): (Q384-7) escolha da empresa, por obra: os juros ficam no custo também para o imposto de renda, ou são deduzidos já e somados de volta com a depreciação. Obrigatório quando `Capitaliza_Juros` é verdadeiro. |
| **Numero_Ato_Antt** | *código (40), opcional* | Revisão 108 (documento 386): obra de ferrovia: o ato da ANTT que a autorizou. |
| **Valor_Autorizado_Antt** | *número, opcional* | Revisão 108 (documento 386): o valor do ato. Sem ato, o orçado. |
| **Local_Obra** | *texto (200), opcional* | Revisão 108 (documento 386): município e trecho da ferrovia. |

Mov_Ordem_Producao_Fase_Precedencia

NOVO na Revisão 3 — o grafo de precedência real desta ordem, espelhando Cad_Estrutura_Producao_Fase_Precedencia (seção 5) quando a estrutura usa fases, ou digitado diretamente quando a ordem é personalizada (sem estrutura cadastrada de origem) — mesmo padrão de copiar-ou-digitar já usado no resto deste módulo.

*Vigência: não — evento por ordem.*

*Único: (ID_Fase_OP_Predecessora, ID_Fase_OP_Sucessora).*

|                             |                                        |                       |
|-----------------------------|----------------------------------------|-----------------------|
| **Campo**                   | **Tipo lógico**                        | **Descrição / regra** |
| **ID_Precedencia_OP**       | *identificador*                        | —                     |
| **ID_Fase_OP_Predecessora** | *referência (Mov_Ordem_Producao_Fase)* | —                     |
| **ID_Fase_OP_Sucessora**    | *referência (Mov_Ordem_Producao_Fase)* | —                     |
| **Tipo_Vinculo**            | *enumeração {fim_inicio, inicio_inicio, fim_fim, inicio_fim}, opcional* | Revisão 78 (documento 300; Q300-2): como a sucessora depende da predecessora. Vazio vale `fim_inicio`. |
| **Defasagem_Horas**         | *número, opcional*                     | Revisão 78 (documento 300; Q300-2): atraso (positivo) ou antecipação (negativo), em horas; segue a base de tempo da fase sucessora (PJ2). Vazio vale zero. |

Mov_Ordem_Producao_Item

Um componente desta ordem — o que a estrutura previa (ou o que foi digitado, se personalizada) e o que de fato foi consumido.

*Vigência: não.*

|                                                 |                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------------------------------------------------|----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Item** | *identificador* | — |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | — |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase, opcional)* | NOVO nesta revisão — a fase desta ordem à qual o componente pertence, refletida de Cad_Estrutura_Producao_Item.ID_Fase (seção 3) ou digitada quando personalizada; vazio quando a ordem não usa fases (caso degenerado, comportamento da Revisão 1 mantido, ver abaixo). |
| **ID_Produto_Servico_Componente** | *referência (Cad_Produto_Servico)* | — |
| **Quantidade_Planejada** | *número* | Vem de Cad_Estrutura_Producao_Item.Quantidade_Padrao × (Mov_Ordem_Producao.Quantidade_Planejada ÷ Cad_Estrutura_Producao.Quantidade_Base_Receita, seção 3) quando Tipo_Producao≠personalizada; digitada diretamente quando personalizada, sem estrutura cadastrada de origem. |
| **Quantidade_Consumida** | *número, opcional* | Preenchida no consumo real — pode divergir da planejada, sobretudo em Tipo_Producao=receita (dentro da tolerância de Cad_Estrutura_Producao.Percentual_Tolerancia_Ajuste, quando aplicável). |
| **ID_Movimento_Estoque_Item_Saida** | *referência (Mov_Estoque_Movimento_Item, Fase 1 — Estoque, opcional)* | A saída física correspondente (Tipo_Movimento "Envio para Produção", Origem_Tipo=ordem_producao, Estoque revisão 8) — vazio quando Terceirizado=verdadeiro (abaixo) ou quando Mov_Ordem_Producao.Tipo_Ordem=industrializacao_terceiro e este componente é material do próprio encomendante (ver ID_Nota_Fiscal_Entrada_Item_Origem_Terceiro, abaixo), porque em nenhum dos dois casos o componente sai do saldo próprio da Mlegate por este caminho. Revisão 30 (documento 168, seção 3.10, G10): na ordem industrializacao_terceiro, o componente do encomendante também tem a saída física (movimento de propriedade de terceiros, sem valor); isso dá o DT_SAIDA do K235 por derivação. A frase anterior, de que o componente do encomendante não tem saída, deixa de valer. |
| **Terceirizado** | *booleano, opcional* | Para o fluxo original de industrialização por encomenda (seção 8.1) — verdadeiro quando este componente/etapa, sendo material da PRÓPRIA Mlegate, foi processado por um terceiro fora das instalações dela. Não se aplica (fica falso/vazio) quando o sentido é o inverso — ver Tipo_Ordem no cabeçalho e o campo seguinte. |
| **ID_Participante_Terceiro** | *referência (Cad_Participante, opcional)* | Preenchido junto com Terceirizado=verdadeiro — mesmo cadastro único do Fase 0. |
| **ID_Nota_Fiscal_Saida_Item_Remessa** | *referência (Mov_Nota_Fiscal_Saida_Item, Fase 1 — CRM & Vendas, opcional)* | A nota de remessa para industrialização, quando Terceirizado=verdadeiro (seção 8.1). |
| **ID_Nota_Fiscal_Entrada_Item_Retorno** | *referência (Mov_Nota_Fiscal_Entrada_Item, Fase 1 — Compras, opcional)* | A nota de retorno (mercadoria industrializada) e/ou a nota de serviço de industrialização, quando Terceirizado=verdadeiro (seção 8.1). |
| **ID_Nota_Fiscal_Entrada_Item_Origem_Terceiro** | *referência (Mov_Nota_Fiscal_Entrada_Item, Fase 1 — Compras, opcional)* | NOVO nesta revisão, sentido inverso do anterior — preenchido quando Mov_Ordem_Producao.Tipo_Ordem=industrializacao_terceiro e este componente é o material recebido do encomendante: a origem passa a ser esta nota, não um Mov_Estoque_Movimento (seção 8.2), porque a Mlegate nunca é dona desse material. |
| **Data_Consumo_Terceiro** | *data, opcional* | Revisão 30 (documento 168, seção 3.10, G10; D-N460 e D-N461): DT_CONS do K255: data em que o terceiro consumiu o insumo da Mlegate. Obrigatório (aviso) quando Terceirizado é verdadeiro. |
| **ID_Produto_Servico_Componente_Estrutura** | *referência (Cad_Produto_Servico), opcional* | Revisão 57 (documento 251; D-N640, D-N661 e D-N662): O componente que a estrutura mestre previa, preenchido só quando houve troca na OP (substituição, Q251-7). ID_Produto_Servico_Componente passa a ser, sem ambiguidade, o que **de fato foi usado**; a estrutura mestre (Cad_Estrutura_Producao_Item) não muda: a troca é um desvio da OP, destacado no painel de Produção. |
| **Motivo_Substituicao** | *texto, opcional* | Revisão 57 (documento 251; D-N640, D-N661 e D-N662): Por que o componente foi trocado (por exemplo, falta do previsto); preenchido junto com ID_Produto_Servico_Componente_Estrutura. |

*Revisão 30 --- campos novos: Data_Consumo_Terceiro; campos alterados: ID_Movimento_Estoque_Item_Saida.*

*Revisão 57 --- campos novos: ID_Produto_Servico_Componente_Estrutura, Motivo_Substituicao.*

Mov_Ordem_Producao_Subproduto

NOVO na Revisão 3 — o subproduto físico realmente gerado nesta ordem, espelhando Cad_Estrutura_Producao_Subproduto (seção 3) ou digitado diretamente quando a ordem é personalizada.

*Vigência: não — evento por ordem.*

|                                       |                                                                       |                                                                                                                                                                                                                                                                   |
|---------------------------------------|-----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Subproduto_OP** | *identificador* | — |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | — |
| **ID_Produto_Servico_Subproduto** | *referência (Cad_Produto_Servico)* | Copiado de Cad_Estrutura_Producao_Subproduto.ID_Produto_Servico_Subproduto ou digitado quando personalizada. |
| **Quantidade_Gerada** | *número* | A quantidade real obtida nesta ordem — pode divergir de Quantidade_Padrao_Gerada × (Quantidade_Planejada ÷ Quantidade_Base_Receita, seção 3), mesma lógica planejado-vs-real do resto do módulo. |
| **Percentual_Custo_Alocado** | *número, opcional* | Copiado de Cad_Estrutura_Producao_Subproduto.Percentual_Custo_Alocado, sobrescrevível linha a linha por ordem — decide, junto com as demais linhas desta ordem, quanto do Custo_Total (seção 7) este subproduto absorve (ver comportamento de aplicação, abaixo). |
| **ID_Movimento_Estoque_Item_Entrada** | *referência (Mov_Estoque_Movimento_Item, Fase 1 — Estoque, opcional)* | A entrada física correspondente, valorizada por Custo_Total da ordem × Percentual_Custo_Alocado desta linha (ver comportamento de aplicação, abaixo). |
| **Eh_Coproduto** | *booleano* | Novo na revisão 3 (documento 37). Verdadeiro quando o item é coproduto (K290/K291, K300/K301); falso é subproduto, que vai nos K230/K250 e fora da produção conjunta. |

*Revisão 3 --- campos novos (documento 37): Eh_Coproduto.*

*Revisão 57 (documento 251): a OP entra na **fila de produção** (`Mov_Ordem_Producao_Fila`, anexo) quando é aberta, e a entrada empenha todos os componentes; se faltar produto para iniciar uma etapa, o ERP avisa o operador antes de ele começar.*

*Comportamento de aplicação — liberação de material (não são campos novos): quando a ordem usa fases (existe ao menos um Mov_Ordem_Producao_Fase associado à OP), abrir a ordem NÃO dispara mais, de uma vez, a saída de todos os componentes — em vez disso, cada fase só pode passar para em_andamento (Data_Inicio_Real preenchida) quando TODAS as suas predecessoras declaradas em Mov_Ordem_Producao_Fase_Precedencia (acima) estiverem com Status=concluida — cobre tanto a sequência simples (uma predecessora cada) quanto convergência (mais de uma predecessora, só libera quando todas terminarem) e paralelismo (uma fase que alimenta mais de uma sucessora libera vários caminhos ao mesmo tempo). Quando uma fase não tem nenhuma predecessora declarada, o início não fica travado por este mecanismo — cai no comportamento mais simples, com Ordem_Sequencia como sugestão de ordem, sem travar. Ao iniciar, cada fase dispara a saída física (mesmo mecanismo de Mov_Estoque_Movimento descrito abaixo) só dos Mov_Ordem_Producao_Item cujo ID_Fase_OP aponta para aquela fase — fechando o pedido de Alberto de que a matéria-prima fique disponível por fase, por organização de fábrica, não tudo de uma vez ao lado da máquina desde o início. Quando a ordem NÃO usa fases (nenhum Mov_Ordem_Producao_Fase associado — caso degenerado, compatível com o comportamento de toda ordem já aberta antes desta revisão), a liberação de material da Revisão 1 se mantém integralmente: abrir a ordem libera todos os componentes de uma vez. A conclusão da ordem (Status=em_producao → concluida) continua dependendo só do cabeçalho, não exige que todas as fases estejam com Status=concluida — a fase é informativa/Gantt, não uma trava de fechamento (ver Notas).*

*Comportamento de aplicação — saída e entrada física (não são campos novos): para cada Mov_Ordem_Producao_Item liberado (acima) com Terceirizado≠verdadeiro e sem ID_Nota_Fiscal_Entrada_Item_Origem_Terceiro preenchido, é gerado um Mov_Estoque_Movimento de saída (Tipo_Movimento "Envio para Produção", Metodo_Valoracao=custo_medio, Origem_Tipo=ordem_producao — Estoque, seção 5 e 8, revisão 8) pela Quantidade_Planejada (ajustável depois para refletir Quantidade_Consumida, quando divergir). Concluir a ordem (Status=em_producao → concluida) dispara sempre a apuração de custo (Mov_Ordem_Producao_Custo_Apurado, seção 7); e, na sequência, quando Tipo_Ordem=producao_propria (caso original da Revisão 1): um Mov_Estoque_Movimento de entrada do produto PRINCIPAL (Tipo_Movimento "Entrada de Produção", Metodo_Valoracao=valor_documento_origem, ID_Valor_Referencia_Tipo=ordem_producao_custo_apurado, Origem_Tipo=ordem_producao — Estoque revisão 8) pela Quantidade_Produzida, valorizado por Custo_Total × (1 − soma dos Percentual_Custo_Alocado de todos os Mov_Ordem_Producao_Subproduto desta ordem) — sem nenhum subproduto, ou todos com percentual zero, o principal recebe o Custo_Total cheio, mesmo comportamento da Revisão 2; mais, quando o produto usa lote, a criação/preenchimento de Cad_Lote_Produto referenciado por ID_Lote_Produto_Acabado. Cada Mov_Ordem_Producao_Subproduto, por sua vez, gera sua própria entrada física (mesmo Tipo_Movimento, mesmo Metodo_Valoracao) pela Quantidade_Gerada, valorizada por Custo_Total × o Percentual_Custo_Alocado daquela linha. Quando Tipo_Ordem=industrializacao_terceiro, a conclusão NÃO gera nenhuma entrada em Estoque da Mlegate para o produto principal — em vez disso dispara a nota de retorno (ID_Nota_Fiscal_Saida_Item_Retorno) devolvendo o produto ao encomendante e a nota de serviço de industrialização (ID_Nota_Fiscal_Saida_Item_Servico_Industrializacao) cobrando pelo processamento, ambas em CRM & Vendas (detalhado na seção 8.2) — porque o produto final, nesse fluxo, nunca foi propriedade da Mlegate; eventuais subprodutos gerados nesse fluxo continuam entrando normalmente, se houver.*

*Comportamento de aplicação — projeto (não são campos novos): quando Eh_Projeto=verdadeiro, a ordem passa a admitir Mov_Ordem_Producao_Stakeholder e as três estimativas de Mov_Ordem_Producao_Fase tendem a divergir de fato entre si, refletindo a incerteza real de um ciclo longo e sob encomenda — o grafo de precedência (acima) também tende a ser mais rico, com mais convergência e paralelismo, típico de um projeto com múltiplas frentes. Quando Eh_Projeto=falso/vazio (o caso comum de fabricação), Mov_Ordem_Producao_Stakeholder fica vazio e as três estimativas normalmente vêm iguais entre si — é a mesma estrutura nos dois casos, só muda o padrão de preenchimento; a apresentação (telas) para cada caso é decisão de camada de aplicação, fora deste dicionário de dados.*

*Comportamento de aplicação — entregável (não são campos novos, NOVO na Revisão 9): um entregável (Mov_Ordem_Producao_Entregavel, acima) é composto por 1 ou N fases desta ordem — cada Mov_Ordem_Producao_Fase aponta para no máximo um entregável (ID_Entregavel, acima), nunca o contrário. A soma/conclusão de todas as fases vinculadas a um mesmo entregável (Status=concluida em todas elas) é o que permite, junto com o módulo de Gestão de Contratos (Fase 6, que referencia esta mesma Mov_Ordem_Producao_Entregavel), disparar o faturamento por entregável concluído, quando o contrato com o cliente usa esse modelo de cobrança — este módulo não implementa o faturamento em si (isso vive em Gestão de Contratos), só expõe o dado de conclusão que o contrato consome. Nada aqui trava que uma fase SEM entregável (ID_Entregavel vazio) conviva, na mesma ordem, com fases que têm entregável — é o caso comum quando só parte do projeto foi quebrada em entregáveis contratuais. Também não modelei uma trava que impeça marcar Mov_Ordem_Producao_Entregavel.Status=concluido antes de todas as suas fases estarem concluídas — fica como validação de camada de aplicação, mesmo princípio de "nunca travar estruturalmente o que é regra de processo" já usado em outros pontos do dicionário (ver Notas).*

7\. Apuração de Custo da Produção

Confirma o pedido original de Alberto: o custo de uma ordem de produção NUNCA colapsa num valor único — fica sempre decomposto por tipo (materiais diretos, custos indiretos, mão de obra direta, serviços/industrialização de terceiros), preservado na origem, por ordem/lote. O Custo_Total, quando necessário (ex.: para valorizar a entrada em Estoque, seção 6), nunca é um campo armazenado — é sempre a soma dos campos de Mov_Ordem_Producao_Custo_Apurado (abaixo), mesmo princípio de "nunca armazenar o que pode ser derivado" já usado em todo o dicionário. Revisão 3: quando a ordem gera subproduto (Mov_Ordem_Producao_Subproduto, seção 6), o Custo_Total continua sendo essa mesma soma — o que muda é como ele é DISTRIBUÍDO na entrada em Estoque, fatiado entre o produto principal e o(s) subproduto(s) conforme o Percentual_Custo_Alocado de cada um (comportamento de aplicação, seção 6).

Revisão 11 — custeio em tempo real, por categoria, decorrente da revisão geral de módulos pedida por Alberto ("a entrada de custos indiretos tem que entrar em uma categoria. e as notas fiscais de terceiros também tem que entrar com categoria independente", "sim adicionar" — para mão de obra direta): até a revisão 8, a apuração de custo era um evento ÚNICO, calculado e lançado de uma vez só na conclusão da ordem. Alberto foi explícito de que isso não reflete a realidade contábil ("sim dispara lançamentos contábeis, pois o que esta em elaboração fica no saldos de produtos em elaboração... quando sai tem que baixa o elaboração e entrar no estoque de produtos acabados") e escolheu, entre as opções apresentadas, o modelo evento a evento: cada uma das QUATRO origens de custo (abaixo) passa a lançar em tempo real, contra sua PRÓPRIA conta de Estoque em Elaboração — nunca misturadas num lançamento único —, no exato momento em que o valor é conhecido, não mais só na conclusão. Cad_Conta_Contabil (Fase 0) ganha, por este módulo, quatro contas de Estoque em Elaboração — Matéria-Prima, Custos Indiretos, Mão de Obra Direta e Terceiros —, resolvidas pelo mesmo Motor de Regras (Fase 0) já usado no resto do dicionário, critério Natureza_Custo (abaixo), sem nenhuma estrutura nova além de uma configuração de regra. Mov_Ordem_Producao_Custo_Apurado deixa de ser o gatilho do lançamento e passa a ser a SOMA DERIVADA das quatro entradas já lançadas ao longo da vida da ordem, consultável a qualquer momento — não só na conclusão.

Mov_Ordem_Producao_Custo_Apurado

Revisão 11 — deixou de ser um evento de apuração e passou a ser a soma derivada, a qualquer momento (inclusive com a ordem ainda aberta), dos lançamentos de Estoque em Elaboração já gerados para esta ordem pelas quatro categorias abaixo; na conclusão, este mesmo valor é o que baixa o Estoque em Elaboração contra a entrada em Estoque de Produto Acabado (ver comportamento de aplicação, seção 6, e Mov_Lote_Lancamento, Fase 0, Origem_Tipo=producao_entrada_produto_acabado).

*Vigência: não — a soma é sempre recalculada por consulta; os quatro lançamentos que a compõem, esses sim, são eventos imutáveis (ver abaixo).*

|                             |                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-----------------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                   | **Tipo lógico**                   | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_Custo_Apurado**        | *identificador*                   | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **ID_OP**                   | *referência (Mov_Ordem_Producao)* | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **Custo_Materiais_Diretos** | *número, derivado*                | Soma do Valor_Total dos lançamentos Origem_Tipo=producao_consumo_material (Fase 0) desta ordem — um por saída física de componente (Mov_Estoque_Movimento_Item ligado aos Mov_Ordem_Producao_Item não terceirizados, seção 6), não mais um total calculado só na conclusão. Quando Tipo_Ordem=industrializacao_terceiro (seção 8.2), reflete só os materiais que são propriedade da própria Mlegate eventualmente adicionados ao processo (ex.: cola, tinta) — o material de origem do encomendante nunca entra aqui, porque nunca é propriedade da Mlegate.                                                                                                                            |
| **Custo_Indireto_Rateado**  | *número, derivado*                | Renomeado nesta revisão (11), fundindo os antigos Custo_Materiais_Indiretos e Custo_Mao_Obra_Indireta numa categoria única de Estoque em Elaboração — Alberto confirmou que o que importa contabilmente é que o custo "sai da área", não a natureza contábil de origem daquela fatia. Soma do Valor_Rateado de todos os Mov_Ordem_Producao_Custo_Rateio_Detalhe (abaixo) desta ordem, em qualquer período — cada um já lançado individualmente (Origem_Tipo=producao_custo_indireto) no fechamento mensal em que foi apurado.                                                                                                                                                           |
| **Custo_Mao_Obra_Direta**   | *número, derivado*                | Soma do Valor_Alocado de todos os Mov_Ordem_Producao_Custo_Mao_Obra_Direta_Detalhe (abaixo) desta ordem — custo de mão de obra alocado à área produtiva que executou a ordem, vindo da apuração contábil real daquela área no período (Mov_Lancamento, Fase 0), nunca um valor-hora presumido; cada apontamento mensal já lançado individualmente (Origem_Tipo=producao_custo_mao_obra_direta) no momento em que a área apura o período.                                                                                                                                                                                                                                                |
| **Custo_Terceiros**         | *número, derivado*                | Renomeado nesta revisão (11), fundindo os antigos Custo_Servicos_Terceiros e Custo_Industrializacao_Terceiros numa categoria única de Estoque em Elaboração — mesma razão da fusão de custo indireto: o que importa é que o valor nasce de uma nota fiscal de terceiro, não se é laudo técnico ou industrialização por encomenda. Soma do Valor_Total de toda nota de serviço de terceiro (seção 7, Custo_Servicos_Terceiros original) e de toda nota de retorno/serviço de industrialização (seção 8.1, Custo_Industrializacao_Terceiros original) desta ordem — cada uma já lançada individualmente (Origem_Tipo=producao_custo_terceiro) no momento em que a própria nota é lançada. |

Mov_Ordem_Producao_Custo_Rateio_Detalhe

O detalhe auditável de como uma fatia de custo indireto foi calculada E o gatilho do lançamento de transferência correspondente. Revisão 11 — deixou de referenciar Mov_Ordem_Producao_Custo_Apurado (que só existia na conclusão) e passou a referenciar a ordem e o período diretamente, porque agora roda MENSALMENTE, com a ordem ainda aberta, não mais uma única vez na conclusão.

*Vigência: não — memória de cálculo de um rateio mensal específico, imutável depois de gerada; uma correção é um novo registro de ajuste, não uma reescrita.*

|                               |                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                     | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **ID_Detalhe**                | *identificador*                                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **ID_OP**                     | *referência (Mov_Ordem_Producao)*                              | Substitui ID_Custo_Apurado (revisão 11) — este rateio agora acontece a cada fechamento mensal do período de custo de área, enquanto a ordem ainda pode estar aberta, não mais só na conclusão.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Periodo**                   | *competência*                                                  | Novo nesta revisão (11) — a competência mensal deste rateio; uma mesma ordem, se atravessar vários meses em produção, acumula um Mov_Ordem_Producao_Custo_Rateio_Detalhe por período.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **ID_Valor**                  | *referência (Cad_Area_Producao)*                               | A área indireta cujo custo está sendo rateado para esta ordem.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **ID_Driver**                 | *referência (Cad_Driver_Custo)*                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Valor_Custo_Area_Periodo**  | *número*                                                       | O custo REAL daquela área, no período. Quando Cad_Area_Producao.Origem_Custo=contabilidade (caso comum): Mov_Lancamento somado por Cad_Dimensao_Contabil_Valor (Fase 0) e, quando configurados, também filtrado por Cad_Area_Producao_Conta (só as contas contábeis configuradas, seção 4), por Cad_Area_Producao_Filtro_Dimensao (dimensões livres adicionais combinadas, seção 4) e por Cad_Area_Producao.ID_Filial (seção 4) — sem nenhum desses filtros configurados, soma tudo o que está lançado naquele centro de custo. NOVO na Revisão 5: quando Origem_Custo=manual, este valor vem inteiramente de Mov_Apontamento_Custo_Area (seção 4), nunca de Mov_Lancamento — cobre o caso de contabilidade externa ao sistema. Nunca uma taxa presumida, em nenhum dos dois casos. |
| **Quantidade_Driver_Periodo** | *número*                                                       | O total apontado do driver, naquela área/filial/período, somando TODAS as ordens (Mov_Apontamento_Driver, seção 4) — exceto para um driver do tipo "número de passadas" de um recurso com capacidade limitada (Capacidade_Maxima_Lote, seção 5, NOVO na Revisão 4), que nunca gera apontamento: nesse caso, este total é somado diretamente das ordens do período (ARREDONDAR PARA CIMA(Quantidade_Planejada ÷ Capacidade_Maxima_Lote) de cada uma), sempre derivado, nunca armazenado (ver comportamento de aplicação, seção 5).                                                                                                                                                                                                                                                   |
| **Quantidade_Driver_Esta_Op** | *número*                                                       | Quanto desta ordem específica consumiu do driver, neste período.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Valor_Rateado** | *número* | Resultado: Valor_Custo_Area_Periodo × (Quantidade_Driver_Esta_Op ÷ Quantidade_Driver_Periodo) — a fórmula clássica de rateio por driver, sempre calculada a partir de dados reais dos dois lados, nunca de uma taxa-hora fixa cadastrada. Revisão 115 (documento 411): na parte fixa, a divisão é pela maior das duas: as unidades do mês ou a capacidade normal (CI5). |
| **Valor_Rateado_Fixo** | *número, opcional* | Revisão 115 (documento 411): a parte fixa do valor rateado, já sem a ociosidade. |
| **ID_Lote**                   | *referência (Mov_Lote_Lancamento, Fase 0)*                     | Novo nesta revisão (11) — o lote de transferência gerado por este rateio (Origem_Tipo=producao_custo_indireto): débito na conta de Estoque em Elaboração — Custos Indiretos (Motor de Regras, critério Natureza_Custo=custo_indireto) e crédito na conta de resultado da própria área rateada (ID_Valor, acima) — o valor não é novo, é uma TRANSFERÊNCIA do que já estava lançado como custo daquela área para dentro do WIP, nunca um lançamento de valor original.                                                                                                                                                                                                                                                                                                               |

Mov_Ordem_Producao_Custo_Mao_Obra_Direta_Detalhe

Novo nesta revisão (11), pedido por Alberto ("sim adicionar esta categoria") como quarta categoria de Estoque em Elaboração, simétrica ao rateio de custo indireto acima, mas para mão de obra DIRETA — mesma mecânica de driver/rateio (Cad_Area_Producao_Driver, seção 4), aplicada a uma área do tipo direta em vez de indireta, mensalmente, com a ordem ainda aberta.

*Vigência: não — memória de cálculo de uma alocação mensal específica, imutável depois de gerada.*

|                               |                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------------------------------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                     | **Tipo lógico**                                                | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **ID_Detalhe**                | *identificador*                                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **ID_OP**                     | *referência (Mov_Ordem_Producao)*                              | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Periodo**                   | *competência*                                                  | A competência mensal desta alocação — mesmo critério de Mov_Ordem_Producao_Custo_Rateio_Detalhe, acima.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **ID_Valor**                  | *referência (Cad_Area_Producao)*                               | A área produtiva DIRETA que executou (ao menos em parte) esta ordem no período.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **ID_Driver**                 | *referência (Cad_Driver_Custo)*                                | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Valor_Custo_Area_Periodo**  | *número*                                                       | O custo real de mão de obra daquela área direta, no período — mesma leitura de Mov_Lancamento (ou Mov_Apontamento_Custo_Area, quando Origem_Custo=manual) já usada pelo rateio indireto, sem cadastro de custo de mão de obra próprio deste módulo.                                                                                                                                                                                                                                                                                                                                                  |
| **Quantidade_Driver_Periodo** | *número*                                                       | O total apontado do driver, naquela área/filial/período, somando todas as ordens que passaram por ela.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Quantidade_Driver_Esta_Op** | *número*                                                       | Quanto desta ordem específica consumiu do driver, neste período.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Valor_Alocado**             | *número*                                                       | Resultado: Valor_Custo_Area_Periodo × (Quantidade_Driver_Esta_Op ÷ Quantidade_Driver_Periodo) — mesma fórmula do rateio indireto; a diferença entre os dois não é a fórmula, é o TIPO de área (direta executa a própria ordem; indireta atende várias ordens/produtos ao mesmo tempo e por isso precisa de rateio proporcional entre elas — aqui o "rateio" já é, por definição, o que essa área específica gastou nesta ordem específica). Assumido nesta revisão — ver Notas se a Mlegate preferir um critério de alocação de mão de obra direta diferente do driver já usado para custo indireto. |
| **ID_Lote**                   | *referência (Mov_Lote_Lancamento, Fase 0)*                     | O lote de transferência gerado por esta alocação (Origem_Tipo=producao_custo_mao_obra_direta): débito na conta de Estoque em Elaboração — Mão de Obra Direta (Motor de Regras, critério Natureza_Custo=mao_obra_direta) e crédito na mesma conta de resultado da área de onde o valor veio — mesma lógica de transferência do rateio de custo indireto, nunca um lançamento de valor original.                                                                                                                                                                                                       |

*Mão de obra, própria ou de terceiros: confirma o pedido original de Alberto de que a apuração de custo de área deve vir DIRETO da Contabilidade quando ela existe neste sistema — incluindo a contabilização da folha de pagamento, própria ou terceirizada — sem que nada precise ser redigitado neste módulo. Valor_Custo_Area_Periodo (Mov_Ordem_Producao_Custo_Rateio_Detalhe e Mov_Ordem_Producao_Custo_Mao_Obra_Direta_Detalhe, acima) é sempre uma leitura de Mov_Lancamento já postado por aquela área (Cad_Dimensao_Contabil_Valor), qualquer que seja a origem contábil do lançamento (folha própria, nota de serviço de terceiro, depreciação, ou qualquer outra natureza) — este módulo não reintroduz um cadastro de custo de mão de obra próprio, só consome o que a Contabilidade já apurou. NOVO na Revisão 5: quando a área usa Origem_Custo=manual (seção 4) — cliente sem a Contabilidade deste sistema em uso — esse valor é informado diretamente por período (Mov_Apontamento_Custo_Area, seção 4), sem decompor por natureza de conta; o rateio/alocação (acima) seguem iguais dali em diante, só muda de onde o número veio.*

*Comportamento de aplicação — consumo de matéria-prima em tempo real (novo na revisão 11): no exato momento em que a saída física "Envio para Produção" (seção 6) é confirmada — não mais só na conclusão da ordem —, é gerado um Mov_Lote_Lancamento (Fase 0, Origem_Tipo=producao_consumo_material) com um único Mov_Lancamento: débito na conta de Estoque em Elaboração — Matéria-Prima (Motor de Regras, critério Natureza_Custo=material_direto) e crédito na própria conta de Estoque de onde o componente saiu, pelo mesmo Valor_Total da saída (custo médio) — exceção deliberada à regra geral de Estoque de que só o fechamento mensal agregado gera lançamento (Estoque, seção 7): esta categoria especificamente passa a se contabilizar sozinha, evento a evento, e por isso é excluída do agregado de Estoque em Elaboração no fechamento mensal (ver módulo de Estoque, seção 8, revisão correspondente).*

*Comportamento de aplicação — terceiros em tempo real (novo na revisão 11): no momento em que a nota fiscal de serviço de terceiro (seção 7, antigo Custo_Servicos_Terceiros) ou a nota de retorno/serviço de industrialização (seção 8.1, antigo Custo_Industrializacao_Terceiros) é lançada — já gerando seu próprio Mov_Lote_Lancamento normal de despesa/custo (Fase 0, Origem_Tipo=documento_fiscal) —, dispara-se JUNTO um segundo Mov_Lote_Lancamento (Origem_Tipo=producao_custo_terceiro): débito na conta de Estoque em Elaboração — Terceiros (Motor de Regras, critério Natureza_Custo=terceiro) e crédito na MESMA conta de custo/despesa que a nota original creditou — é sempre uma transferência da contrapartida já lançada pela própria nota, nunca um valor novo, mesmo princípio de transferência já usado no rateio de custo indireto e na mão de obra direta.*

*Comportamento de aplicação — baixa do Estoque em Elaboração na conclusão (novo na revisão 11, decorrente do pedido de Alberto "quando sai tem que baixa o elaboração e entrar no estoque de produtos acabados"): a mesma entrada física "Entrada de Produção" já descrita na seção 6 passa a gerar, no momento da conclusão da ordem, um Mov_Lote_Lancamento (Fase 0, Origem_Tipo=producao_entrada_produto_acabado) com até quatro Mov_Lancamento — um por categoria de Estoque em Elaboração com saldo acumulado nesta ordem (Custo_Materiais_Diretos, Custo_Indireto_Rateado, Custo_Mao_Obra_Direta, Custo_Terceiros, ver Mov_Ordem_Producao_Custo_Apurado acima) —, cada um creditando a respectiva conta de Estoque em Elaboração e debitando, em conjunto, a conta de Estoque de Produto Acabado pelo Custo_Total cheio; quando a ordem gera subproduto (seção 6), a mesma baixa é fatiada entre produto principal e subproduto(s) pelo Percentual_Custo_Alocado de cada um, exatamente como já descrito na seção 6 para a entrada física. Quando Tipo_Ordem=industrializacao_terceiro, não há baixa de Estoque de Produto Acabado da Mlegate (o produto nunca foi dela) — mas o Estoque em Elaboração acumulado (tipicamente só Custo_Materiais_Diretos, quando a Mlegate adicionou material próprio ao processo) ainda precisa ser baixado contra o custo da nota de retorno ao encomendante; fica como ponto de atenção explícito para quando esse fluxo for revisado com mais detalhe (ver Notas).*

8\. Terceirização e Industrialização por Encomenda

Confirma o pedido original de Alberto: parte da produção (ou de uma fase dela) pode ser terceirizada. A Revisão 1 só cobria o sentido em que a Mlegate é quem ENCOMENDA (seção 8.1, abaixo) — Alberto comentou, depois da entrega, que o sentido inverso também acontece: a Mlegate recebendo material de um terceiro para processar, como INDUSTRIALIZADORA (seção 8.2, nova nesta revisão). Pesquisa feita (mantida da Revisão 1, vale para os dois sentidos): a reforma tributária não cria uma estrutura fiscal nova para este fluxo — a remessa e o retorno de mercadoria para industrialização continuam sendo operações identificadas por CFOP próprio, com o tratamento de suspensão do IBS/CBS (quando aplicável) identificado pelo próprio ID_Cst, dentro da tabela de 18 códigos de situação tributária já pré-cadastrada em Cad_Cst (Fase 2 — Contabilidade & Fiscal, seção 6) — o mesmo mecanismo genérico que já cobre diferimento e suspensão para qualquer outra operação neste dicionário, sem precisar de um campo ou entidade fiscal específica para industrialização, em nenhum dos dois sentidos.

8.1 Mlegate como encomendante — envia material próprio para um terceiro processar

Este módulo não modela nenhuma entidade fiscal nova para este fluxo: a remessa é um Mov_Nota_Fiscal_Saida/Item comum (CRM & Vendas), com o CFOP/CST de remessa para industrialização sugerido pelo mesmo Motor de Regras que já sugere qualquer outro CFOP/CST de saída; o retorno é um Mov_Nota_Fiscal_Entrada/Item comum (Compras), da mesma forma; e a nota de SERVIÇO da industrialização (o valor cobrado pelo terceiro por processar) é, ela também, um Mov_Nota_Fiscal_Entrada/Item comum, de um fornecedor de serviço qualquer. O que este módulo adiciona é só a AMARRAÇÃO entre esses documentos, já existentes em outros módulos, e o componente da ordem de produção que foi terceirizado: Mov_Ordem_Producao_Item.Terceirizado/ID_Participante_Terceiro/ID_Nota_Fiscal_Saida_Item_Remessa/ID_Nota_Fiscal_Entrada_Item_Retorno (seção 6).

*Comportamento de aplicação (não são campos novos): quando Terceirizado=verdadeiro, o componente NÃO gera a saída física padrão "Envio para Produção" (seção 6) — a saída física, nesse caso, já é a própria emissão da nota de remessa (mesmo mecanismo de baixa física por nota de saída já usado em CRM & Vendas/Estoque, fora do escopo deste módulo redefinir). O valor da nota de retorno (mercadoria) e da nota de serviço (industrialização) alimentam, juntos, Mov_Ordem_Producao_Custo_Apurado.Custo_Terceiros (seção 7, renomeado na revisão 11) — nunca recalculado, sempre fiel ao valor das notas, mesmo princípio de fidelidade ao valor real já usado em todo o dicionário; revisão 11 — o lançamento em si (Origem_Tipo=producao_custo_terceiro) dispara junto com o Mov_Lote_Lancamento normal da própria nota (Origem_Tipo=documento_fiscal), não num momento separado.*

8.2 Mlegate como industrializadora — recebe material de um terceiro para processar

NOVO nesta revisão, a partir do comentário de Alberto: a Mlegate recebe matéria-prima de um encomendante (Cad_Participante), consome numa ordem de produção, precisa informar o que foi consumido, devolve o produto final e cobra separadamente pelo serviço de industrialização — sem que o material recebido, em nenhum momento, entre no custo médio ou no saldo próprio de Estoque da Mlegate, porque nunca é propriedade dela. Modelado no CABEÇALHO da ordem, não linha a linha, porque na prática uma ordem inteira costuma ser "para um terceiro" — Mov_Ordem_Producao.Tipo_Ordem=industrializacao_terceiro, com ID_Participante_Encomendante e as três referências de nota (remessa recebida, retorno, serviço de industrialização), todas detalhadas na seção 6. Cada componente que é material do encomendante aponta para a nota de remessa dele em vez de para um movimento de estoque próprio (Mov_Ordem_Producao_Item.ID_Nota_Fiscal_Entrada_Item_Origem_Terceiro, seção 6) — é essa referência, junto com Quantidade_Consumida (já existente desde a Revisão 1), que atende ao pedido de Alberto de informar o que foi de fato consumido do material recebido.

Custo e receita: o custo apurado de uma ordem Tipo_Ordem=industrializacao_terceiro (seção 7) reflete só o que é da própria Mlegate — materiais próprios eventualmente adicionados, mão de obra e rateio de áreas indiretas — nunca o valor do material do encomendante. A receita do serviço prestado é reconhecida à parte, pela nota de serviço de industrialização (CRM & Vendas) — este módulo não calcula margem/lucro da industrialização automaticamente (diferença entre custo apurado e receita da nota de serviço), por ser um cálculo gerencial simples de se fazer fora deste dicionário, mesma postura já adotada para não duplicar em Produção algo que a Contabilidade/gerencial já resolve com os dados aqui disponíveis.

*Revisão 30 (documento 168, G10; Q167-3, opção a; D-N460): o controle físico do material de terceiros em poder da Mlegate agora ENTRA no módulo de Estoque, sem valor: movimentos de propriedade de terceiros (tipos com Metodo_Valoracao = sem_valor) e saldo por propriedade e participante proprietário em Mov_Saldo_Estoque (módulo 04, revisão 30). A amarração fiscal e contábil continua pelas notas. O texto anterior, que deixava esse controle fora do desenho, está corrigido.*

9\. Máquinas Próprias — Venda, Instalação e Assistência Técnica

Confirma o cenário original de Alberto: a mesma fábrica que produz também vende máquinas (ex.: enchedoras/envasadoras) e presta assistência técnica sobre elas anos depois — ajustando moldes, mangueiras, peças de desgaste. Faturamento condicional: dentro do prazo de garantia, só custo, sem receita; fora da garantia, gera receita; e mesmo dentro da garantia, se for identificado mau uso pelo cliente, também gera receita.

Cad_Equipamento

Uma unidade específica de máquina vendida, rastreada por número de série — fecha, para este caso específico, o gancho que o módulo de Estoque deixou em aberto (revisão 5) sobre controle de número de série individual; distinto daquele gancho porque só nasce DEPOIS da venda, não enquanto a máquina é saldo de estoque.

*Vigência: sim — ID_Participante_Cliente pode mudar (revenda da máquina usada) ao longo do tempo, sem perder o histórico de OS já abertas sob o dono anterior.*

*Único: (ID_Produto_Servico, Numero_Serie) quando versão vigente.*

|                                     |                                                                                     |                                                                                                                                                                                                                                                                                                                                           |
|-------------------------------------|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                           | **Tipo lógico**                                                                     | **Descrição / regra**                                                                                                                                                                                                                                                                                                                     |
| **ID_Equipamento**                  | *identificador*                                                                     | —                                                                                                                                                                                                                                                                                                                                         |
| **ID_Equipamento_Versao**           | *identificador da versão*                                                           | Chave primária da versão (tabela física Cad_Equipamento_Versao). ID_Equipamento é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência — Fase 0, seção 2.                                                                                                                                 |
| **ID_Produto_Servico**              | *referência (Cad_Produto_Servico, Gera_Equipamento_Rastreado=verdadeiro — seção 2)* | O modelo vendido.                                                                                                                                                                                                                                                                                                                         |
| **Numero_Serie**                    | *código (até 50)*                                                                   | —                                                                                                                                                                                                                                                                                                                                         |
| **ID_Participante_Cliente**         | *referência (Cad_Participante)*                                                     | O dono atual — mesmo cadastro único do Fase 0.                                                                                                                                                                                                                                                                                            |
| **ID_Nota_Fiscal_Saida_Item_Venda** | *referência (Mov_Nota_Fiscal_Saida_Item, Fase 1 — CRM & Vendas)*                    | A nota que vendeu esta unidade específica — é dela que Data_Fim_Garantia normalmente deriva (prazo de garantia contado a partir da emissão), embora este campo fique explícito abaixo, não recalculado, para cobrir prazos negociados fora do padrão.                                                                                     |
| **Com_Garantia**                    | *booleano*                                                                          | Adicionado nesta revisão (7), pedido por Alberto: normalmente verdadeiro, sugerido falso quando ID_Condicao_Origem (abaixo) está preenchido — uma máquina vendida a partir de Condicao=descarte (Estoque) pode nascer sem garantia. Sempre sobreponível na venda, mesmo padrão de sugestão-nunca-obrigação já usado em todo o dicionário. |
| **ID_Condicao_Origem**              | *referência (Mov_Estoque_Condicao, Fase 1 — Estoque, opcional)*                     | Adicionado nesta revisão (7): preenchido quando esta máquina se origina de uma venda de saldo em Condicao=descarte — rastreabilidade até a classificação de condição que originou a venda, e base da sugestão de Com_Garantia=falso, acima.                                                                                               |
| **Data_Fim_Garantia**               | *data, opcional*                                                                    | Passou a opcional nesta revisão (7) — vazia/irrelevante quando Com_Garantia=falso.                                                                                                                                                                                                                                                        |
| **Status**                          | *enumeração {em_uso, desativado}*                                                   | —                                                                                                                                                                                                                                                                                                                                         |
| **Vigencia_Inicio**                 | *data*                                                                              | Primeiro dia em que esta versão vale.                                                                                                                                                                                                                                                                                                     |
| **Vigencia_Fim**                    | *data*                                                                              | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando o fim é indefinido (versão vigente) — convenção da Fase 0, seção 2.                                                                                                                                                                                  |
| **Motivo_Vigencia**                 | *texto, opcional*                                                                   | Por que esta versão foi criada.                                                                                                                                                                                                                                                                                                           |

Mov_Ordem_Servico

O cabeçalho de uma ordem de serviço técnica sobre um equipamento vendido.

*Vigência: não — evento de assistência técnica.*

*Único: (ID_Filial, Numero).*

|                             |                                                          |                                                                                                                                                                            |
|-----------------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                   | **Tipo lógico**                                          | **Descrição / regra**                                                                                                                                                      |
| **ID_OS**                   | *identificador*                                          | —                                                                                                                                                                          |
| **ID_Filial** | *referência (Cad_Filial)* | Revisão 88 (documento 332; D-N907: Q332-6): a filial que atende, de cujo estoque sai a peça e que fatura o que for cobrado. |
| **Numero** | *código (20)* | Revisão 117 (documento 421): o número que a pessoa vê, sem buraco e por filial. Sai de `Cad_Numerador`. O identificador do banco é um só para todas as empresas e não serve para isso (NR1). |
| **ID_Equipamento** | *referência (Cad_Equipamento), opcional* | Revisão 117 (documento 420): passa a opcional. Antes, só máquina própria com número de série tinha assistência (GA4). |
| **ID_Garantia_Cobertura** | *referência (Mov_Garantia_Cobertura), opcional* | Revisão 117 (documento 420): a garantia usada. Vazio: fora da garantia. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | Revisão 117 (documento 420): o que voltou com defeito, quando não há equipamento. |
| **Quantidade** | *número, opcional* | Revisão 117 (documento 420): quantas unidades. |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | Revisão 117 (documento 420): o lote, para achar outros iguais. |
| **ID_Participante_Cliente** | *referência (Cad_Participante), opcional* | Revisão 117 (documento 420): quem reclamou. Com equipamento, é o dono dele. |
| **ID_Chamado** | *referência (Mov_Portal_Chamado), opcional* | Revisão 117 (documento 420): quando o cliente abriu pelo portal. |
| **ID_Recall** | *referência (Mov_Recall), opcional* | Revisão 117 (documento 420): quando o conserto é do recall. |
| **Data_Limite_Conserto** | *data, opcional* | Revisão 117 (documento 420): da abertura, mais o prazo da política (GA5). |
| **Valor_Contador** | *número, opcional* | Revisão 117 (documento 420): km ou horas na abertura. A garantia pode acabar por uso. |
| **Causa** | *enumeração {fabricacao, componente, montagem, transporte, desgaste, mau_uso, outra}, opcional* | Revisão 117 (documento 420): por que quebrou. |
| **Solucao** | *enumeração {conserto, troca_peca, troca_produto, devolucao_dinheiro, abatimento, recusada}, opcional* | Revisão 117 (documento 420): como terminou (Código de Defesa do Consumidor, art. 18, § 1º). |
| **Tipo**                    | *enumeração {manutencao, reparo, instalacao}*            | —                                                                                                                                                                          |
| **Data_Abertura**           | *data/hora*                                              | —                                                                                                                                                                          |
| **Data_Conclusao**          | *data/hora, opcional*                                    | —                                                                                                                                                                          |
| **Mau_Uso_Identificado**    | *booleano, opcional*                                     | Confirma o cenário de Alberto: mesmo dentro da garantia, se o técnico identificar mau uso do cliente, a OS passa a gerar receita (ver comportamento de aplicação, abaixo). |
| **Status**                  | *enumeração {aberta, em_execucao, concluida, cancelada}* | —                                                                                                                                                                          |
| **ID_Participante_Tecnico** | *referência (Cad_Participante)*                          | Quem executou — mesmo cadastro único do Fase 0.                                                                                                                            |

Mov_Ordem_Servico_Item

Um material ou uma linha de mão de obra aplicado na OS — a peça trocada, a hora técnica gasta.

*Vigência: não.*

|                                     |                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------------------------------------|-----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Campo**                           | **Tipo lógico**                                                       | **Descrição / regra**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **ID_Item**                         | *identificador*                                                       | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **ID_OS**                           | *referência (Mov_Ordem_Servico)*                                      | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **ID_Produto_Servico**              | *referência (Cad_Produto_Servico)*                                    | A peça (Tipo_Item=produto) ou o serviço de mão de obra técnica (Tipo_Item=servico) aplicado.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Quantidade**                      | *número*                                                              | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Tipo_Custo** | *enumeração {peca, mao_obra, deslocamento, servico_terceiro, produto_novo, dinheiro}, opcional* | Revisão 117 (documento 420): o que foi gasto. |
| **Horas** | *número, opcional* | Revisão 117 (documento 420): só em `mao_obra`. |
| **Custo_Unitario** | *número, opcional* | Revisão 117 (documento 420): a peça pelo custo médio; a hora pelo custo da área. |
| **Custo_Total** | *número, opcional* | Revisão 117 (documento 420): é o que baixa a provisão (GA9). |
| **ID_Local_Estoque** | *referência (Cad_Local_Estoque), opcional* | Revisão 117 (documento 420): de onde sai a peça. |
| **Data_Necessidade** | *data, opcional* | Revisão 117 (documento 420): quando a peça precisa estar na mão. |
| **Vai_Ao_Cliente** | *booleano, opcional* | Revisão 117 (documento 420): verdadeiro: a peça ou o produto novo sai para o cliente ou para a oficina, e entra na rota. Falso: é usado aqui mesmo (GA14). |
| **ID_Nota_Fiscal_Entrada_Item** | *referência (Mov_Nota_Fiscal_Entrada_Item), opcional* | Revisão 117 (documento 420): a cobrança da oficina ou da concessionária. |
| **Faturavel**                       | *booleano*                                                            | Confirma o cenário de Alberto: nem todo material aplicado é cobrado — um parafuso usado no reparo pode não ser faturado, mesmo fora da garantia, por decisão do técnico/comercial; uma peça nova fabricada para substituir uma quebrada normalmente é. Sugerido por padrão ("dentro da garantia" — Cad_Equipamento.Com_Garantia=verdadeiro E hoje ≤ Data_Fim_Garantia — E Mau_Uso_Identificado≠verdadeiro → falso; fora dessa condição OU Mau_Uso_Identificado=verdadeiro → verdadeiro; atualizado nesta revisão (7) para considerar Com_Garantia, além da data), sempre sobrescrevível linha a linha — mesmo padrão de sugestão-nunca-obrigação já usado em todo o dicionário. |
| **ID_Movimento_Estoque_Item_Saida** | *referência (Mov_Estoque_Movimento_Item, Fase 1 — Estoque, opcional)* | Preenchido quando o item é material físico aplicado (não para linhas de mão de obra pura) — a saída física correspondente, mesmo padrão de origem genérica já usado no resto do dicionário (Estoque, Origem_Tipo=requisicao_interna ou ordem_producao, conforme o material vier de estoque geral ou de sobra de uma ordem de produção).                                                                                                                                                                                                                                                                                                                                         |

*Comportamento de aplicação (não são campos novos): uma linha com Faturavel=verdadeiro entra, na prática, como um item de Mov_Nota_Fiscal_Saida_Item (CRM & Vendas, revisão 7) com ID_Ordem_Servico_Item preenchido — a legislação de prestação de serviço já exige que material cobrado seja itemizado na nota, mesmo princípio confirmado por Alberto desde o levantamento original. Uma linha com Faturavel=falso não gera nenhuma nota — o custo do material/mão de obra fica só registrado aqui, para fins de controle interno de custo de garantia, sem lançamento de receita.*

*Venda de máquina sem garantia, adicionada nesta revisão (7): Alberto confirmou que a venda de um item em Condicao=descarte (Estoque, seção 11 daquele documento) é uma venda normal, sem tratamento fiscal específico — mas, quando o item é uma máquina produzida, a máquina nasce sem garantia. Ao criar Cad_Equipamento a partir dessa venda, ID_Condicao_Origem aponta para o Mov_Estoque_Condicao que originou o descarte, e Com_Garantia nasce sugerido falso (sempre sobreponível). Fora desse caso, Com_Garantia nasce verdadeiro por padrão, como sempre foi implicitamente. Alberto também confirmou, no mesmo comentário, que uma avaliação de condição não precisa vir só da inspeção de saída da Expedição — a própria Produção pode avaliar um item fabricado; até este módulo ganhar uma inspeção de qualidade dedicada, essa avaliação é registrada em Mov_Estoque_Condicao (Estoque) com Origem_Tipo=outro, sem entidade nova aqui.*

10\. Como este módulo se conecta com a Fase 0, Estoque, Compras e CRM & Vendas

Referência rápida do que este módulo consome — nunca redescrito aqui, só referenciado por chave estrangeira.

|                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                  |
|-----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Entidade referenciada**                                             | **Como este módulo usa**                                                                                                                                                                                                                                                                                                                                                                                       | **Observação**                                                                                                                                                                                   |
| **Cad_Produto_Servico (+ Cad_Produto_Servico_Dados_Producao)**        | O produto final e cada componente da estrutura; a classificação gerencial de produção e o tipo de produção padrão (seção 2).                                                                                                                                                                                                                                                                                   | *Mesmo cadastro único do Fase 0*                                                                                                                                                                 |
| **Cad_Dimensao_Contabil_Valor (+ Cad_Area_Producao)**                 | A área direta/indireta cujo custo é apurado e/ou rateado (seção 4), e o recurso associado a uma fase de produção (seção 5).                                                                                                                                                                                                                                                                                    | *Fase 0 — extensão em revisão anterior*                                                                                                                                                          |
| **Cad_Ativo_Imobilizado (Fase 0)**                                    | A máquina própria que uma área de produção pode representar (Cad_Area_Producao.ID_Ativo_Imobilizado, seção 4) — cadastro, contador de uso, plano de manutenção preventiva/corretiva e depreciação, tudo mantido inteiramente na Fase 0.                                                                                                                                                                        | *Fase 0, revisão 26, novo transversal*                                                                                                                                                           |
| **Cad_Destinacao (Fase 0)**                                           | Adicionado nesta revisão (9): o destino contábil/fiscal de cada entregável de um projeto (Mov_Ordem_Producao_Entregavel.ID_Destinacao, seção 6) — Imobilizado, Custo de Produção diferido, ou Serviço/Produto em elaboração.                                                                                                                                                                                   | *Fase 0, cadastro já existente, já previa esse uso ("reaproveitado por Compras, Importação e Gestão de Projetos")*                                                                               |
| **Mov_Estoque_Condicao (Estoque)**                                    | Adicionado nesta revisão (7): a origem de uma máquina vendida sem garantia (Cad_Equipamento.ID_Condicao_Origem, seção 9), quando a venda partiu de Condicao=descarte; e o destino de uma avaliação de condição feita pela própria Produção sobre um item fabricado, via Origem_Tipo=outro.                                                                                                                     | *Fase 1 — Estoque, revisão 9, novo transversal*                                                                                                                                                  |
| **Cad_Conta_Contabil**                                                | A natureza contábil de origem de um lançamento decide se uma fatia de custo indireto rateado é material ou mão de obra (seção 7); desde a Revisão 4, também restringe quais contas compõem o valor apurado de uma área (Cad_Area_Producao_Conta, seção 4).                                                                                                                                                     | *Fase 0, só referenciado*                                                                                                                                                                        |
| **Mov_Lancamento / Mov_Lote_Lancamento**                              | A fonte real do custo de uma área no período, usada no rateio — nunca uma taxa presumida (seção 4 e 7). Revisão 11 — este módulo passa também a GERAR Mov_Lote_Lancamento diretamente, um por evento de custeio em tempo real (seção 7).                                                                                                                                                                       | *Fase 0, Origem_Tipo=producao_consumo_material, producao_custo_indireto, producao_custo_mao_obra_direta, producao_custo_terceiro, producao_entrada_produto_acabado — novos na revisão 11*        |
| **Cad_Filial**                                                        | Cada ordem de produção, apontamento de driver e nota de industrialização pertence a uma filial; desde a Revisão 4, uma área de produção também pode ser localizada numa filial específica (Cad_Area_Producao.ID_Filial, seção 4).                                                                                                                                                                              | *Fase 0*                                                                                                                                                                                         |
| **Cad_Participante**                                                  | O terceiro que industrializa por encomenda e o encomendante que envia material para a Mlegate industrializar (seção 8), o operador do cronômetro (seção 4), o técnico e o cliente dono do equipamento (seção 9), e o stakeholder de um projeto (seção 6).                                                                                                                                                      | *Mesmo cadastro único do Fase 0*                                                                                                                                                                 |
| **Cad_Unidade_Medida**                                                | Unidade de um componente da estrutura e de um driver de custo.                                                                                                                                                                                                                                                                                                                                                 | *Fase 0*                                                                                                                                                                                         |
| **Mov_Estoque_Movimento / Mov_Estoque_Movimento_Item (Estoque)**      | O envio de material para produção (por fase, seção 6) e a entrada de produto acabado E de subproduto quando Tipo_Ordem=producao_propria (seção 6); a saída de material aplicado numa OS técnica (seção 9). Revisão 11 — as duas pontas (envio e entrada de produção) passam a disparar lançamento contábil em tempo real (seção 7) e são excluídas do agregado mensal do fechamento de Estoque correspondente. | *Origem_Tipo=ordem_producao, ID_Valor_Referencia_Tipo=ordem_producao_custo_apurado — Estoque revisão 8; exclusão do fechamento agregado, ver Estoque revisão correspondente à sua categorização* |
| **Cad_Lote_Produto (Estoque)**                                        | O lote do produto acabado, quando controlado e Tipo_Ordem=producao_propria (seção 6).                                                                                                                                                                                                                                                                                                                          | *Fase 1 — Estoque*                                                                                                                                                                               |
| **Mov_Nota_Fiscal_Saida / Mov_Nota_Fiscal_Saida_Item (CRM & Vendas)** | A remessa para industrialização por encomenda quando a Mlegate é encomendante (seção 8.1); o retorno e a cobrança de serviço quando a Mlegate é industrializadora (seção 8.2); a nota que vendeu um equipamento e o faturamento de OS técnica (seção 9).                                                                                                                                                       | *ID_Ordem_Servico_Item — CRM & Vendas revisão 7, construído numa rodada anterior, sem patch nesta*                                                                                               |
| **Mov_Nota_Fiscal_Entrada / Mov_Nota_Fiscal_Entrada_Item (Compras)**  | O retorno da industrialização por encomenda e a nota de serviço correspondente quando a Mlegate é encomendante (seção 8.1); a remessa recebida do encomendante e a origem de consumo direto por componente quando a Mlegate é industrializadora (seção 8.2).                                                                                                                                                   | *Fase 1 — Compras, sem patch*                                                                                                                                                                    |
| **Cad_Cst / Cad_Cclasstrib (Contabilidade & Fiscal)**                 | O CST de suspensão da remessa/retorno de industrialização, nos dois sentidos — já coberto pelo pré-cadastro existente, sem campo novo (seção 8).                                                                                                                                                                                                                                                               | *Fase 2, só referenciado*                                                                                                                                                                        |

11\. Notas para a sua revisão

Mesma lógica dos documentos anteriores: estas são decisões técnicas que assumi por conta própria para fechar uma estrutura concreta — nenhuma está travada. Esta Revisão 5 herda as assunções das revisões anteriores e adiciona a que nasceu do apontamento manual de custo de área — revise com atenção.

- Classificacao_Producao (Cad_Produto_Servico_Dados_Producao, seção 2) foi modelada como rótulo gerencial, sem nenhuma validação estrutural que impeça um item "matéria_prima" de também aparecer como produto final de uma ordem, ou um "acabado" de aparecer como componente de outro — decisão deliberada, pelo mesmo motivo que o módulo de Estoque já havia decidido não modelar essa classificação como restrição.

- Cad_Estrutura_Producao.Percentual_Tolerancia_Ajuste (seção 3) é só um campo informativo — não modelei uma trava estrutural que impeça Quantidade_Consumida de sair da tolerância; fica como validação de camada de aplicação, mesmo padrão já usado em outros pontos do dicionário (ex.: soma de Mov_Cotacao_Venda_Item_Entrega_Programada, CRM & Vendas).

- Cad_Area_Producao (seção 4) assume que a mesma dimensão contábil ("Centro de Custo", tipicamente) é usada tanto pela Contabilidade quanto pela Produção para identificar uma área — se a Mlegate preferir uma dimensão PRÓPRIA de produção, separada do centro de custo contábil, a extensão precisaria apontar para uma nova Cad_Dimensao_Contabil (Fase 0) dedicada, em vez de reaproveitar a existente; a estrutura de Cad_Area_Producao em si não muda, só qual dimensão ela referencia.

- O rateio (Mov_Ordem_Producao_Custo_Rateio_Detalhe, seção 7) assume que o período de apuração do custo de área é sempre mensal (Ano/Mês, mesma granularidade do fechamento de custo médio em Estoque) — se a Mlegate precisar ratear com outra cadência (ex.: diária, por ordem concluída), a estrutura de Mov_Apontamento_Driver/Periodo precisaria de ajuste.

- SUPERADA na revisão 11: a divisão de uma fatia rateada entre Custo_Materiais_Indiretos e Custo_Mao_Obra_Indireta, que esta nota original discutia, deixou de existir — os dois campos foram fundidos em Custo_Indireto_Rateado (seção 7), porque Alberto confirmou que o que importa contabilmente é só que o custo "sai da área", não a natureza contábil de origem daquela fatia; mantida aqui como registro histórico da decisão da época.

- Revisão 11 — Mov_Ordem_Producao_Custo_Mao_Obra_Direta_Detalhe (seção 7) assume o mesmo mecanismo de driver/rateio já usado para custo indireto, só trocando a área de indireta para direta — não modelei um critério de alocação alternativo (ex.: apontamento de horas por colaborador específico numa ordem específica, sem depender de driver de área); se a Mlegate tiver um controle de apontamento de mão de obra mais fino que isso, é uma extensão futura deste ponto.

- Revisão 11 — a baixa de Estoque em Elaboração no fluxo Tipo_Ordem=industrializacao_terceiro (seção 8.2, comportamento de aplicação da seção 7) ficou deliberadamente em aberto: quando a Mlegate agrega material próprio a um processo de industrialização de terceiro, esse valor acumula em Custo_Materiais_Diretos, mas este documento não detalhou contra o que ele é baixado no retorno ao encomendante (a nota de retorno normalmente cobra só o serviço, não o material agregado) — fica como ponto de atenção explícito para quando esse fluxo específico (ainda pouco usado, segundo o próprio módulo) for revisado com mais detalhe.

- Timer (Mov_Apontamento_Tempo e Mov_Apontamento_Tempo_Intervalo, seção 4) agora suporta, lado a lado, os dois padrões de uso que Alberto confirmou que precisam coexistir — apontamentos discretos (vários registros curtos, um por operação) e um apontamento único e longo com intervalos registrados à parte — e Horas_Efetivas, não a duração bruta, é sempre o que alimenta o driver de tempo. Qual padrão usar em cada área/processo é decisão puramente operacional da Mlegate, não travada pela estrutura; não modelei validação que impeça um intervalo maior que o próprio apontamento, ou intervalos sobrepostos entre si — fica como validação de camada de aplicação.

- Fases de Produção (seção 5 e 6) ganharam nesta revisão um grafo de precedência de verdade (Cad_Estrutura_Producao_Fase_Precedencia / Mov_Ordem_Producao_Fase_Precedencia), cobrindo convergência e paralelismo — mas não modelei detecção/trava de CICLO no grafo (uma fase sendo predecessora dela mesma, direta ou indiretamente, o que travaria a ordem para sempre) — fica como validação de camada de aplicação, mesmo princípio de "nunca travar estruturalmente o que é regra de processo" já usado em outros pontos do dicionário. Também não travei que as duas fases de uma linha de precedência pertençam à mesma ID_Estrutura, nem uma verificação automática de conflito de capacidade entre ordens diferentes disputando o mesmo recurso (Cad_Estrutura_Producao_Fase_Recurso) no mesmo intervalo de tempo — ambas ficam como validação/relatório de camada de aplicação. E a conclusão da ordem continua não exigindo que todas as fases estejam concluídas — decisão deliberada para não travar o fechamento por uma fase secundária esquecida em aberto, mas cabe à operação policiar isso.

- Cad_Estrutura_Producao_Fase_Recurso (seção 5) não distingue um recurso PRINCIPAL de um recurso de apoio dentro do conjunto de uma fase — todas as áreas associadas entram com o mesmo peso para fins de verificação de disponibilidade; se a Mlegate precisar diferenciar um recurso crítico de um auxiliar dentro da mesma fase, é uma extensão futura (ex.: um campo Tipo_Vinculo).

- Subproduto (Cad_Estrutura_Producao_Subproduto / Mov_Ordem_Producao_Subproduto, seção 3 e 6) não trava estruturalmente que a soma dos Percentual_Custo_Alocado de todos os subprodutos de uma ordem fique dentro de 100% — se ultrapassar, o produto principal ficaria com custo negativo, o que não faz sentido; fica como validação de camada de aplicação, mesmo padrão de outras tolerâncias/percentuais do dicionário (ex.: Percentual_Tolerancia_Ajuste da receita, seção 3). Também assumi que o subproduto sempre entra em Estoque pelo MESMO Metodo_Valoracao do produto principal (valor_documento_origem) — não criei um método de valoração específico para ele, já que o valor zero (caso mais comum, ex.: apara) é só um caso particular desse mesmo método.

- As três estimativas de duração (Duracao_Estimada_Otimista/Realista/Pessimista, seção 6) foram adicionadas como campos independentes de Data_Inicio_Planejada/Data_Fim_Planejada, que já existiam — não modelei a data de fim planejada como DERIVADA da data de início mais a duração ponderada; as duas coisas convivem soltas nesta revisão, cabendo à camada de aplicação decidir se/quando uma alimenta a outra. Se a Mlegate quiser que a data planejada seja sempre calculada a partir da estimativa PERT, é um refinamento futuro.

- Mov_Ordem_Producao_Stakeholder.Papel (seção 6) ficou como texto livre nesta revisão, sem lista fechada nem histórico de mudança de papel — mesma decisão de manter simples enquanto não há um caso concreto que peça mais estrutura, princípio já usado em outros campos deste módulo (ex.: Mov_Ordem_Servico.Tipo poderia ter sido mais granular e não foi).

- Eh_Projeto (Mov_Ordem_Producao, seção 6) é um eixo independente de Tipo_Ordem — uma ordem pode ser projeto e, ao mesmo tempo, industrialização de terceiro; não modelei nenhuma combinação como inválida ou incomum, fica livre.

- Entregável (Mov_Ordem_Producao_Entregavel, seção 6) foi FECHADO nesta Revisão 9, a pedido do módulo Fase 6 Gestão de Contratos — Alberto detalhou que precisa dos entregáveis e dos prazos estimados de entrega de um projeto, e confirmou que um entregável é composto por 1 ou N fases. Subproduto (acima) continua cobrindo só o caso de múltiplas saídas FÍSICAS com custo compartilhado, que é mais simples; entregável é mais amplo (pode nem ser uma saída física, ex.: uma etapa de instalação que vira Imobilizado diretamente) e tem destino contábil (ID_Destinacao) e prazo próprios, por entregável. Não modelei uma trava que exija que a soma das fases de uma ordem esteja toda coberta por algum entregável — pode sobrar fase sem entregável (ID_Entregavel vazio), é o caso comum quando só parte do projeto foi quebrada em entregáveis contratuais; nem uma trava que impeça concluir um entregável antes de todas as suas fases estarem concluídas — fica como validação de camada de aplicação (ver comportamento de aplicação, seção 6).

- Terceirização — sentido Mlegate-encomendante (seção 8.1) — assume que a remessa e o retorno são sempre eventos 1:1 com o componente terceirizado — não modelei o caso de uma única nota de remessa cobrindo componentes de mais de uma ordem de produção ao mesmo tempo (consolidação de remessa); a amarração de Mov_Ordem_Producao_Item já aponta para o ITEM da nota, não para o cabeçalho, então cada item de nota já pode, em tese, ficar amarrado a um componente específico — o ponto em aberto é só se a mesma LINHA de nota pode cobrir componentes de ordens diferentes ao mesmo tempo; assumi que não.

- Industrialização — sentido Mlegate-industrializadora (seção 8.2, nova) — assume o vínculo no nível do CABEÇALHO da ordem (Tipo_Ordem, um encomendante por ordem), não por componente individual; se a Mlegate precisar misturar, numa mesma ordem, material próprio e material de mais de um encomendante diferente, a estrutura atual não cobre — cada ordem seria de um encomendante só. Também não modelei rastreamento físico do material de terceiro dentro do Estoque da Mlegate (um saldo visível para o almoxarifado, mesmo sem ser propriedade dela) — a amarração é fiscal/contábil, via notas, não um saldo; fica como extensão futura de Estoque, se necessário para o dia a dia do armazém. E este módulo não calcula margem/lucro da industrialização (custo apurado vs. receita da nota de serviço) automaticamente — fica como cálculo gerencial simples fora deste dicionário.

- Cad_Equipamento (seção 9) não modela instalação em múltiplos endereços ao longo da vida do equipamento (ex.: máquina realocada dentro da fábrica do cliente) — só o dono (ID_Participante_Cliente) tem vigência; se for necessário rastrear localização física ao longo do tempo, é uma extensão futura, parecida com o padrão já usado em Cad_Local_Estoque/Cad_Posicao_Estoque (Estoque).

- Mau_Uso_Identificado (Mov_Ordem_Servico, seção 9) é um campo simples, sem workflow de contestação pelo cliente (ex.: cliente discordar da identificação de mau uso e disputar o faturamento) — fica como camada de aplicação/processo comercial, fora deste dicionário.

- Faturavel (Mov_Ordem_Servico_Item, seção 9) é sugerido por uma regra simples e fixa no texto deste documento (garantia + mau uso), não pelo Motor de Regras genérico (Cad_Motor_Regra, Fase 0) como em outros pontos do dicionário — decisão deliberada para não inflar a estrutura; se a Mlegate precisar de critérios mais sofisticados (ex.: por tipo de peça, por cliente), migrar essa sugestão para o Motor de Regras é uma extensão natural, sem mudança na tabela em si.

- Prazo de entrega automático para CRM & Vendas (Data_Entrega_Programada, gancho apontado naquele módulo desde a revisão 4) segue NÃO endereçado — as fases de produção agora dão a base de dados (datas planejadas/reais por fase, grafo de precedência, estimativa em três pontos) que uma futura estimativa de prazo poderia consumir, mas este módulo ainda não calcula nem sugere prazo automaticamente; é uma extensão de escopo maior, deixada para uma futura revisão.

- Revisão 4: Quantidade_Base_Receita e Tamanho_Lote_Producao (Cad_Estrutura_Producao, seção 3) não têm validação estrutural cruzada entre si — nada impede as duas serem preenchidas ao mesmo tempo (ex.: receita para 10 unidades E lote fixo de 2) nem exige que Tamanho_Lote_Producao seja compatível com Quantidade_Base_Receita; cabe à camada de aplicação avisar se a combinação não fizer sentido para aquele produto.

- Revisão 4: os três filtros de origem contábil de uma área (Cad_Area_Producao_Conta, Cad_Area_Producao_Filtro_Dimensao e Cad_Area_Producao.ID_Filial, seção 4) são todos independentes e opcionais — nenhum exige que os outros estejam preenchidos, e nenhum tem uma trava mínima (ex.: exigir ao menos uma conta configurada); quando todos vazios, mantém o comportamento das revisões anteriores (soma tudo do centro de custo). Complementa, sem substituir, a nota já registrada logo acima sobre Cad_Area_Producao poder usar uma dimensão contábil própria de produção em vez de reaproveitar o centro de custo contábil. Também não modelei histórico caso o ID_Filial de uma área mude (ex.: área realocada de filial) — mesma decisão de estabilidade já assumida para Cad_Area_Producao como um todo.

- Revisão 4: Capacidade_Maxima_Lote e Tempo_Fixo_Processamento (Cad_Estrutura_Producao_Fase_Recurso, seção 5) não têm validação que exija os dois preenchidos juntos — um recurso com só um dos dois preenchido fica em comportamento indefinido/incompleto; fica como validação de camada de aplicação. Também não modelei capacidade variável por tipo de produto processado no mesmo recurso (ex.: um reator que processa até 5.000 kg de um produto mas só 3.000 kg de outro) — a capacidade é por fase/recurso, não por produto; se isso for necessário, é uma extensão futura.

- A Revisão 2, a Revisão 3 e a Revisão 4 não exigiram nenhum patch em outros documentos (Estoque, CRM & Vendas, Compras, Fase 0) — todos os ajustes daquelas rodadas (base/lote de receita, filtros de área, capacidade de recurso) foram cobertos dentro do próprio módulo de Produção, só referenciando Cad_Conta_Contabil, Cad_Filial e Cad_Dimensao_Contabil_Valor (Fase 0), sem estendê-los. O mesmo vale para esta Revisão 5 — o apontamento manual de custo de área também não exigiu nenhum patch.

- Revisão 5: Mov_Apontamento_Custo_Area (seção 4) não tem nenhuma trava que impeça uma área com Origem_Custo=manual de também ter Mov_Lancamento postado nela (ex.: um lançamento contábil incidental, mesmo sem a Contabilidade estar em uso operacional) — nesse caso, assumi que o apontamento manual sempre prevalece, ignorando qualquer Mov_Lancamento existente; se a Mlegate precisar somar os dois, é uma extensão futura. Também não modelei uma trava que exija Valor_Informado preenchido para TODO período em que a área foi usada — um período sem apontamento manual e sem Mov_Lancamento resulta em Valor_Custo_Area_Periodo zerado (ou indefinido), cabendo à camada de aplicação alertar sobre a lacuna antes de fechar o rateio daquele mês.

- Revisão 5: não modelei se Origem_Custo é uma decisão por área isolada ou se, na prática, tende a ser a mesma para TODAS as áreas de uma mesma filial/empresa (ex.: um cliente que não usa a Contabilidade deste sistema normalmente não usaria para nenhuma área) — fica livre, área por área, sem validação cruzada; se a Mlegate preferir travar por filial/empresa, é uma extensão futura.

- Revisão 6: Cad_Area_Producao.ID_Ativo_Imobilizado (seção 4) é uma referência simples, 1:1 no sentido área→ativo (uma área aponta para no máximo um ativo) — não cobre uma área que corresponda a VÁRIAS máquinas ao mesmo tempo (ex.: uma célula com três equipamentos), nem o caso de uma máquina compartilhada por mais de uma área; se algum desses casos for real na Mlegate, é uma extensão futura (provavelmente um vínculo N:N em vez de uma referência direta). O motor de manutenção/depreciação em si (Fase 0, seção 12) não é redefinido aqui — este módulo só o referencia.

- Revisão 6 não alterou Cad_Equipamento nem Mov_Ordem_Servico (seção 9) — aquela estrutura continua servindo só a máquina VENDIDA a um cliente (assistência técnica faturável); o novo Cad_Ativo_Imobilizado (Fase 0) é para a máquina que a própria Mlegate possui e usa. A Revisão 7 criou o primeiro vínculo leve entre as duas estruturas — Cad_Equipamento.ID_Condicao_Origem — mas só como rastreabilidade da origem de descarte, não uma fusão dos dois cadastros.

- Revisão 7: Com_Garantia (Cad_Equipamento, seção 9) é sugerido, nunca travado — mesmo com ID_Condicao_Origem preenchido, o comercial pode oferecer garantia numa máquina de origem duvidosa, e vice-versa. Não modelei uma trava que exija Data_Fim_Garantia vazia quando Com_Garantia=falso — os dois campos convivem soltos, cabendo à camada de aplicação ignorar a data quando a garantia estiver desligada.

- Revisão 7: a avaliação de condição pela própria Produção (Alberto: "se for um produto produzido a produção pode avaliar") não ganhou uma inspeção de qualidade dedicada neste módulo — usa Mov_Estoque_Condicao.Origem_Tipo=outro (Estoque, seção 11 daquele documento). Se a Mlegate precisar de um fluxo formal de avaliação dentro da própria Produção (ex.: um gate ao concluir a ordem), é uma extensão futura deste módulo, não do Estoque.

- Revisão 10: o gate de fechamento (bloco="producao", seção 6) usa Data_Abertura (Mov_Ordem_Producao), Data_Inicio_Real da fase (Mov_Ordem_Producao_Fase, a liberação de material) e Data_Hora_Apuracao (Mov_Ordem_Producao_Custo_Apurado) como a data de cada evento gateado — cada ponto olha a data do PRÓPRIO evento, nunca a de um cabeçalho mais antigo, mesmo princípio já usado em Compras (revisão 13). Por isso, não modelei uma trava adicional sobre Quantidade_Consumida sendo corrigida numa Mov_Ordem_Producao_Item cuja fase foi liberada num período hoje já fechado: a correção em si não tem campo de data próprio nesta revisão, então assumi que ela segue a competência corrente no momento em que é lançada (o período efetivamente ABERTO), nunca a competência antiga de Data_Inicio_Real da fase. Também não modelei nenhuma trava sobre o avanço de Status (Mov_Ordem_Producao_Fase/Mov_Ordem_Producao_Entregavel, seção 6) de uma fase ou entregável cuja Data_Inicio_Real já esteja em competência fechada — mudar só o Status, sem alterar quantidade ou data, não é tratado como "alteração com data no passado fechado", decisão deliberada para não impedir o fluxo normal de conclusão de uma ordem/fase que atravessa a virada de período, coerente com a confirmação de Alberto de que Produção não valida pendência no fechamento.

- Revisão 12 — Bloco 1 da validação geral (Relatório de Validação Geral e Desenho do Bloco 1): Classificacao_Producao aposentada — maquina_propria vira Gera_Equipamento_Rastreado e os demais valores passam a ser lidos do tipo do item do SPED (intermediário = 03), correção confirmada por Alberto; chaves primárias de Cad_Produto_Servico_Dados_Producao, Cad_Area_Producao e Cad_Area_Producao_Driver; períodos no tipo lógico competência. A convenção completa (vigência, identidade + versão, sucessão de códigos oficiais, competência, CNPJ alfanumérico, um campo por informação, saldos guardados de período fechado, sequência de fechamento) vive na Fase 0, seções 2 e 10 (revisão 41).

- Revisão 13 — tipo lógico "código (n)" definido por Alberto — todo campo que identifica algo (inscrição, documento, agência, conta, número e série de nota, matrícula, código oficial) é caractere, nunca numérico: os zeros à esquerda fazem parte do código, e o padrão pode passar a aceitar letras ou mudar de tamanho, como aconteceu com o CNPJ alfanumérico. Campos revistos: Numero_Serie. Convenção completa na Fase 0, seção 2.6 (revisão 42).

12\. Próximo Passo

A Revisão 6 fechou um ponto levantado durante a consolidação da Expedição: máquina de produção própria e veículo de frota são a mesma categoria de ativo, precisando do mesmo controle de manutenção e depreciação — motor construído como novo transversal na Fase 0 (Cad_Ativo_Imobilizado, seção 12, revisão 26), referenciado via Cad_Area_Producao.ID_Ativo_Imobilizado (seção 4). Esta Revisão 7 fecha outro ponto da mesma rodada de consolidação: Cad_Equipamento ganhou Com_Garantia e ID_Condicao_Origem (seção 9) — uma máquina vendida a partir de um item em Condicao=descarte (Estoque) nasce sem garantia — e a avaliação de condição de um item fabricado pela própria Produção ficou registrada como possível via Mov_Estoque_Condicao.Origem_Tipo=outro (Estoque), sem inspeção dedicada aqui ainda.

Esta Revisão 9 fechou o ponto que ficava sinalizado desde a revisão 3 ("fica FORA"/"fica registrado para quando Alberto detalhar mais"): entregável de projeto — nova Mov_Ordem_Producao_Entregavel e Mov_Ordem_Producao_Fase.ID_Entregavel (seção 6), construído junto com o patch em Gestão de Contratos (Fase 6, revisão 2), que referencia esta entidade para faturar por entregável concluído.

Revisão 10, registrada aqui: Produção passou a consumir o mesmo mecanismo transversal de fechamento de período da Fase 0 (Cad_Bloco_Fechamento/Cad_Periodo_Fechamento/Cad_Periodo_Fechamento_Filial, seção 10 daquele documento, revisão 37) que Compras adotou primeiro (revisão 13) — bloco "producao" travando o módulo inteiro (Mov_Ordem_Producao, a liberação de material por fase e a apuração de custo, seção 6), por decisão explícita de Alberto ("nem requisições nem nada"), mas SEM a validação de pendência que Compras tem: uma ordem de produção que atravessa a virada de mês continua em andamento normalmente, o fechamento do período não espera por ela. Os demais módulos de Fase 1/2/5/6 já entregues (Estoque, CRM & Vendas, Planejamento & Orçamento, Expedição, Contas a Pagar/Receber, Tesouraria, Contabilidade & Fiscal, Folha & RH, Gestão de Contratos) ainda precisam da mesma revisão pontual, cada um descrevendo o que especificamente o fechamento do seu bloco trava.

Revisão 11, decorrente da revisão geral de módulos pedida por Alberto: a apuração de custo (seção 7) deixou de ser um evento único calculado na conclusão da ordem e passou a lançar em Estoque em Elaboração evento a evento, por categoria (matéria-prima, custo indireto rateado, mão de obra direta, terceiros), com a baixa correspondente na conclusão contra a entrada em Estoque de Produto Acabado — cinco novos Origem_Tipo em Mov_Lote_Lancamento (Fase 0). O módulo de Estoque precisa do patch correspondente (exclusão da categoria de produção do seu fechamento agregado); Contas a Pagar/Receber e Contabilidade & Fiscal também estão recebendo patches na mesma rodada, cada um descrito no documento do próprio módulo.

*Fica deliberadamente de fora, sinalizado: detecção de ciclo no grafo de precedência; verificação automática de conflito de capacidade entre ordens; agenda/capacidade produtiva para sugerir prazo de entrega a CRM & Vendas; qualquer interação com o motor de orçamento de Planejamento; e a baixa de Estoque em Elaboração no fluxo industrialização_terceiro quando a Mlegate agrega material próprio (ver Notas, revisão 11). Seguindo a ordem do Documento Analítico, os módulos naturais seguintes são Expedição, Portal do Cliente e RH & Folha de Pagamento — mas, como sempre neste projeto, a decisão de por onde continuar é sua.*

*Revisão 12 — Bloco 1 da validação geral consolidado junto com a Fase 0 (revisão 41). Próximos passos combinados com Alberto: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação antes de consolidar.*

*Revisão 13 — tipo lógico "código" aplicado junto com a revisão 42 da Fase 0. Próximos passos combinados com Alberto: Bloco 2 (fiscal) e Bloco 3 (folha e jurídico), cada um com desenho próprio para aprovação antes de consolidar.*



13\. Anexo --- Entidades e domínios da revisão 3 (documentos 33 a 46)

Revisão 3 do dicionário: este anexo reúne 6 entidades novas de Produção, vindas dos documentos de desenho 33 a 46, que Alberto aprovou e mandou consolidar em 12/10/2026. As alterações em entidades que já existiam aparecem nas próprias tabelas (campos marcados "Novo na revisão 3" ou "Alterado na revisão 3"). As regras legais citadas (alíquotas, prazos, versões de leiaute, códigos oficiais) são parâmetros com vigência, nunca valores fixos no código.

13.1. Manuais oficiais: EFD-ICMS/IPI, PGDAS-D, DOI, CNO, LCDPR, DEAP e Mafon (documento 37)

Mov_Ordem_Producao_Apontamento

Apontamento mensal de uma ordem de produção para o Bloco K da EFD ICMS/IPI (K230, K250, K290/K291 e K300/K301): quantidade produzida no período, se a ordem foi encerrada e, na industrialização por terceiros, a data de produção e a variação do estoque em poder do terceiro. Ordem aberta repete o registro todo mês; a quantidade produzida única de Mov_Ordem_Producao só existe na conclusão e não serve ao bloco.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ordem_Producao_Apontamento** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | Ordem de produção apontada (COD_DOC_OP vem de Mov_Ordem_Producao.Codigo_Op_Sped). |
| **Competencia** | *competência* | Mês do Bloco K em que o apontamento é escriturado (K100). |
| **Data_Inicio_Periodo** | *data* | DT_INI do K100; prevalece o período mais curto quando o IPI é decendial. |
| **Data_Fim_Periodo** | *data* | DT_FIN do K100. |
| **Tipo_Registro_Bloco_K** | *enumeração {producao_k230, producao_conjunta_k290, terceiros_k250, terceiros_conjunta_k300}* | Registro do Bloco K que o apontamento alimenta: produção própria, produção conjunta, industrialização por terceiros ou terceiros em produção conjunta. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico, opcional)* | Item produzido quando difere do produto da ordem (coproduto do K291/K301); vazio usa o produto da ordem. |
| **Quantidade_Produzida_Periodo** | *número* | QTD_ENC (K230, K291) ou QTD (K250, K301): produção do período, com 6 decimais; zero só se a ordem continua aberta e há consumo apontado. |
| **Encerrada** | *booleano* | Verdadeiro quando a ordem foi concluída no período (DT_FIN_OP preenchida); falso repete a ordem no mês seguinte com DT_FIN_OP vazia. |
| **Data_Producao_Terceiro** | *data, opcional* | DT_PROD do K250/K300: data do reconhecimento da produção feita pelo terceiro. |
| **Variacao_Estoque_Terceiro** | *número, opcional* | Variação do estoque em poder do terceiro, somada à quantidade recebida dele (QTD do K250/K300). |

Mov_Producao_Correcao

Correção de apontamento de período anterior do Bloco K (K270, K275 e K280): só é permitida entre dois inventários (H005). Registra a origem do erro (1 a 9), o período corrigido, o item e a quantidade positiva ou negativa; hoje o documento 06 manda abrir nova ordem, o que o Bloco K não aceita.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Producao_Correcao** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Estabelecimento que escritura o Bloco K. |
| **Tipo_Registro_Correcao** | *enumeração {apontamento_producao, insumo_ou_retorno, estoque}* | K270 (produção ou terceiros), K275 (insumo ou retorno, filho do K270) ou K280 (saldo de estoque). |
| **ID_Correcao_Principal** | *referência (Mov_Producao_Correcao, autorreferência, opcional)* | No K275, aponta o K270 a que a correção do insumo pertence. |
| **Competencia_Escrituracao** | *competência* | Mês do Bloco K em que a correção é escriturada. |
| **Origem_Correcao** | *enumeração {producao_k230_k235, terceiros_k250_k255, desmontagem_k210_k215, reprocesso_k260_k265, reclassificacao_k220, producao_conjunta_k291, consumo_conjunta_k292, terceiros_conjunta_k301, terceiros_consumo_k302}, opcional* | ORIGEM do K270 (1 a 9) na ordem do Guia; vazio no K280. |
| **Data_Inicio_Apontamento** | *data, opcional* | DT_INI_AP do K270/K275: início do período do apontamento corrigido. |
| **Data_Fim_Apontamento** | *data, opcional* | DT_FIN_AP do K270/K275: fim do período corrigido, anterior ao período do arquivo. |
| **Data_Estoque_Corrigido** | *data, opcional* | DT_EST do K280: data do estoque corrigido, anterior ao período do arquivo. |
| **ID_OP** | *referência (Mov_Ordem_Producao, opcional)* | Ordem corrigida (COD_OP_OS), quando a origem é uma ordem de produção. |
| **Codigo_Documento_Os** | *código (até 30), opcional* | COD_OP_OS quando a origem é ordem de serviço (desmontagem ou reprocesso). |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | Item corrigido (COD_ITEM); no K275, o insumo ou retorno. |
| **Quantidade_Corrigida_Positiva** | *número, opcional* | QTD_COR_POS: acréscimo ao apontamento ou ao estoque; só uma das duas quantidades é preenchida. |
| **Quantidade_Corrigida_Negativa** | *número, opcional* | QTD_COR_NEG: redução do apontamento ou do estoque; só uma das duas quantidades é preenchida. |
| **Propriedade** | *enumeração {proprio, de_terceiros_em_poder_da_empresa, da_empresa_em_poder_de_terceiros}, opcional* | IND_EST do K280, mesma lista de Mov_Inventario_Item.Propriedade. |
| **ID_Participante_Proprietario** | *referência (Cad_Participante, opcional)* | COD_PART do K280, obrigatório quando o estoque não é próprio em poder da empresa. |
| **ID_Inventario_Anterior** | *referência (Mov_Inventario, opcional)* | Inventário (H005) que antecede o período corrigido. |
| **ID_Inventario_Posterior** | *referência (Mov_Inventario, opcional)* | Inventário (H005) que sucede o período corrigido; a correção só vale entre os dois. |
| **Justificativa** | *texto, opcional* | Motivo da correção, para a auditoria. |

Mov_Producao_Desmontagem

Desmontagem de um item em outros (K210): ordem de serviço com data de início e fim, o item desmontado e a quantidade. Sem ordem de serviço, saída e entrada ocorrem no mesmo período.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Producao_Desmontagem** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Estabelecimento onde ocorre a desmontagem. |
| **Codigo_Documento_Os** | *código (até 30)* | COD_DOC_OS: código da ordem de serviço de desmontagem. |
| **Data_Inicio_Os** | *data* | DT_INI_OS: início da ordem de serviço. |
| **Data_Fim_Os** | *data, opcional* | DT_FIN_OS: fim da ordem; vazio enquanto a desmontagem está aberta. |
| **ID_Produto_Servico_Origem** | *referência (Cad_Produto_Servico)* | COD_ITEM_ORI: item desmontado. |
| **Quantidade_Origem** | *número* | QTD_ORI: quantidade desmontada, com 6 decimais. |
| **ID_Movimento_Estoque_Item_Saida** | *referência (Mov_Estoque_Movimento_Item, opcional)* | Saída de estoque do item desmontado. |

Mov_Producao_Desmontagem_Destino

Item resultante de uma desmontagem (K215): o item e a quantidade que voltam ao estoque; deve ser diferente do item de origem.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Producao_Desmontagem_Destino** | *identificador* | --- |
| **ID_Producao_Desmontagem** | *referência (Mov_Producao_Desmontagem)* | Desmontagem de que o item resulta. |
| **ID_Produto_Servico_Destino** | *referência (Cad_Produto_Servico)* | COD_ITEM_DES: item obtido, diferente do item de origem. |
| **Quantidade_Destino** | *número* | QTD_DES: quantidade obtida, com 6 decimais. |
| **ID_Movimento_Estoque_Item_Entrada** | *referência (Mov_Estoque_Movimento_Item, opcional)* | Entrada de estoque do item obtido. |

Mov_Producao_Reprocesso

Reprocesso ou reparo do próprio item no estabelecimento, que mantém o código (K260): saída e retorno com data e quantidade. Reprocesso fora do estabelecimento não tem registro.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Producao_Reprocesso** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | Estabelecimento onde o reprocesso ocorre. |
| **Codigo_Documento_Op_Os** | *código (até 30)* | COD_OP_OS: ordem de produção ou de serviço do reprocesso. |
| **ID_OP** | *referência (Mov_Ordem_Producao, opcional)* | Ordem de produção, quando o reprocesso nasce de uma. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | COD_ITEM: item reprocessado, que mantém o código. |
| **Data_Saida** | *data* | DT_SAÍDA: data em que o item sai do estoque para o reprocesso. |
| **Quantidade_Saida** | *número* | QTD_SAÍDA: quantidade enviada ao reprocesso. |
| **Data_Retorno** | *data, opcional* | DT_RET: data do retorno; entra na chave do registro desde 2020 e fica vazia enquanto o item não volta. |
| **Quantidade_Retorno** | *número, opcional* | QTD_RET: quantidade que volta ao estoque. |

Mov_Producao_Reprocesso_Item

Insumo consumido ou retornado num reprocesso (K265): item diferente do reprocessado, com quantidade consumida e/ou retornada.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Producao_Reprocesso_Item** | *identificador* | --- |
| **ID_Producao_Reprocesso** | *referência (Mov_Producao_Reprocesso)* | Reprocesso a que o insumo pertence. |
| **ID_Produto_Servico_Insumo** | *referência (Cad_Produto_Servico)* | COD_ITEM do K265: item diferente do reprocessado. |
| **Quantidade_Consumida** | *número, opcional* | QTD_CONS: quantidade consumida; ao menos uma das duas quantidades é preenchida. |
| **Quantidade_Retornada** | *número, opcional* | QTD_RET: quantidade que retorna ao estoque; ao menos uma das duas quantidades é preenchida. |
| **ID_Movimento_Estoque_Item** | *referência (Mov_Estoque_Movimento_Item, opcional)* | Movimento de estoque do consumo ou do retorno. |



14\. Anexo --- Documento 251: fila de produção (entidade nova da revisão 57)

Revisão 57 do dicionário (consolidação de 23/11/2026): 1 entidade nova neste módulo, do documento 251 (versão 5; D-N661 e D-N662): a **fila de produção** da filial. A OP entra no fim da fila quando é aberta e a entrada gera o empenho de todos os componentes (`Mov_Estoque_Reserva`, módulo 05); a posição na fila decide quem recebe o material quando falta. A OP também ganha 2 campos de substituição de componente (`Mov_Ordem_Producao_Item`).

14.1. Fila de produção: a ordem das OPs na filial, que decide o empenho e a prioridade do material (documento 251)

Mov_Ordem_Producao_Fila

Revisão 57 (documento 251; D-N640, D-N661 e D-N662): **A fila de produção.** O dicionário não tinha fila de produção: a OP tem só Status e as fases têm Ordem_Sequencia, que é a ordem das fases dentro de uma OP. A OP entra **automaticamente no fim da fila da filial quando é aberta** (Q251-8 a) e **nesse momento todos os componentes dela ficam empenhados** (Mov_Estoque_Reserva, R4). Uma fila por filial (Q251-8 b); o perfil de produção troca a ordem, com motivo opcional, e o ERP guarda quem trocou e quando, só a última troca nesta fase (Q251-8 c e d). A posição decide a prioridade dentro da produção (R11). Não há agendamento automático por capacidade: a ordem é a do operador.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Fila_Producao** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | A OP. No máximo uma linha ativa (na_fila ou em_producao) por OP (R16). |
| **ID_Filial** | *referência (Cad_Filial)* | A fila a que a OP pertence: uma fila por filial. |
| **Posicao** | *número* | 1 é a próxima a ser produzida. Única por fila; a troca da ordem recalcula as posições das demais e a cobertura dos empenhos (R16 e R17). |
| **Situacao_Fila** | *enumeração {na_fila, em_producao, encerrada}* | na_fila empenha; em_producao quando a primeira fase começa; encerrada se a OP é concluída ou cancelada. |
| **Data_Hora_Entrada** | *data/hora* | Quando a OP entrou na fila (nasce o empenho). |
| **Data_Hora_Saida** | *data/hora, opcional* | Quando saiu da fila. |
| **Motivo_Saida** | *texto, opcional* | Por exemplo, "OP cancelada". |
| **ID_Usuario_Ultima_Reordenacao** | *referência (Cad_Usuario), opcional* | Quem trocou a ordem por último. |
| **Data_Hora_Ultima_Reordenacao** | *data/hora, opcional* | Quando. |
| **Motivo_Reordenacao** | *texto, opcional* | Por que o operador trocou (opcional, Q251-8 c). |

15\. Anexo --- Documento 300: gestão de projetos (revisão 78)

Revisão 78 do dicionário (consolidação de 08/12/2026, «consolidar» de Alberto, depois das D-N831, D-N834, D-N835 e D-N836): o desenho do motor nº 47 do inventário (documento 246), **gestão de projetos**. O motor de fase é o **mesmo** da produção (revisão 3): a mesma fase, a mesma precedência, as mesmas três estimativas; o que muda é que a rede passa a ser **calculada** (prazo esperado, folga, caminho crítico, simulação) e a ter **linha de base**, avanço, alocação de recursos e custo por entregável. **Três entidades novas**, **nove campos** em quatro entidades existentes, **três valores de enumeração** (seção 49 da Fase 0) e **cinco parâmetros com vigência** (idem). Nada do que se deriva é guardado, exceto o retrato da linha de base. As referências a «seção 3.6», «seção 4» e às perguntas Q300-n são do documento 300.

15.1. Regras (PJ1 a PJ14)

| **Nº** | **Regra** |
|---|---|
| PJ1 | **Duração esperada e variância (derivadas, em horas).** `E = (O + 4R + P) ÷ 6` e `V = ((P − O) ÷ 6)²`. Fase de recurso com capacidade por passada: as três estimativas são o tempo de **uma** passada, e a duração é o número de passadas vezes a estimativa (a regra do arquivo 06 continua). |
| PJ2 | **Tempo e período: duas bases de duração no mesmo motor (versão 5; aprovada na D-N836).** As estimativas continuam **em horas** (arquivo 06) e as datas já são **data/hora**. Cada fase tem uma **base de tempo**: **`corrido` (tempo):** o fim é o início mais as horas no **relógio**, 24 horas por dia, **sem fim de semana nem feriado**; é o jeito da produção e do processo contínuo (cura, forno, fermentação). **`util` (período):** as horas só correm dentro do **expediente** (a partir de `projeto_hora_inicio_expediente`, inicial 08:00, por `projeto_horas_uteis_dia` horas, inicial 8), nos **dias úteis** (`projeto_dias_uteis_semana`, inicial 5, segunda a sexta), **descontando os feriados de `Cad_Feriado` da filial da ordem**. A base vem de `Base_Tempo` na fase; **vazio = `util` quando a ordem é projeto (`Eh_Projeto`) e `corrido` quando não é**, então a produção comum **não precisa preencher nada**. **Mistura na mesma rede:** o motor trabalha numa **linha do tempo única de data/hora**, e cada fase soma a sua duração pela **sua** base (a `util` pula noites, fins de semana e feriados; a `corrido` não). A ida e a volta do PJ3 usam as duas operações (somar e subtrair), e a **folga total** é medida em horas de relógio. A **defasagem** (`Defasagem_Horas`, Q300-2) segue a **base da fase sucessora** (**leitura minha, a confirmar**). **Tela:** fase `util` mostra a duração em **dias úteis** (horas ÷ `projeto_horas_uteis_dia`) e fase `corrido`, em **horas**; o que se grava continua **horas**. **Dois limites, leituras minhas:** início ou fim de fase `util` que caia fora do expediente é **empurrado** para o próximo início de expediente; e **turno por área de produção não existe** no dicionário e não é desenhado (ver 4). |
| PJ3 | **Caminho crítico.** Ida (início e fim mais cedo) e volta (início e fim mais tarde) sobre a rede, com os quatro tipos de vínculo e a defasagem. **Folga total = início mais tarde − início mais cedo**; fase **crítica = folga total ≤ 0**. Fase `concluida` ou `em_andamento` entra com as datas **reais**; o resto é recalculado a partir delas. Essa **previsão é derivada, nunca gravada**. |
| PJ4 | **Prazo do projeto e probabilidade (PERT, a referência rápida).** Prazo esperado = soma de `E` ao longo do caminho crítico. Desvio padrão = raiz da soma das `V` das fases críticas. **Probabilidade de cumprir uma data** = distribuição normal com esses dois números; se o desvio é zero, é 100% ou 0%. **Limite conhecido e agora medido:** o PERT só enxerga o caminho crítico e **ignora os paralelos que se encontram** (viés de convergência, em inglês *merge bias*); o padrão de cronograma do PMI diz que é complexo demais para analisar sem simulação, que mede a **grandeza** do viés (seção 3.4.5 do padrão). **No exemplo da seção 3.6, o PERT dá 50% de chance de terminar no prazo esperado de 21 dias e a simulação dá 30%.** Por isso o relatório mostra **sempre** a probabilidade do PERT **marcada como otimista** e, quando a simulação (PJ13) existe, mostra a dela em primeiro lugar. O relatório lista também as fases com folga total até o valor do parâmetro `projeto_folga_quase_critica_dias` (inicial 1 dia). |
| PJ5 | **Ciclo e coerência da rede.** Ao gravar uma precedência, o sistema **recusa** a que fecha ciclo (inclusive uma fase predecessora dela mesma) e a que liga fases de **ordens ou estruturas diferentes**. Sem campo novo. **Muda a nota do arquivo 06**, que deixava isso para depois. **Relatório de coerência (não trava), do padrão de cronograma do PMI:** (a) **fase sem predecessora ou sem sucessora**, exceto a primeira e a última, porque cria **folga falsa** e esconde risco (seção 3.4.7 do padrão); (b) **fase iniciada antes de a predecessora terminar** (*out of sequence*, seção 3.4.8), que o padrão manda corrigir ou desfazer antes de analisar risco; (c) **vínculo início-fim**, que o padrão diz ser raramente intencional e manda **revisar** para ver se não é erro de cronograma (seção 3.4.10). O dicionário **não tem restrição de data** (início não antes de, fim não depois de), de propósito: o padrão a desaconselha porque trava o cálculo (seção 3.4.6). |
| PJ6 | **Linha de base.** A primeira versão nasce quando o projeto é liberado (primeira fase `em_andamento`) ou quando alguém pede. Um replanejamento gera uma **proposta**; ao ser **aprovada pela régua** (origem nova `projeto_replanejamento`), a anterior vira `substituida` e as `Data_Inicio/Fim_Planejada` das fases passam a ser **as da versão aprovada**. **Desvio = previsão (PJ3) menos a linha de base aprovada**, derivado. **Com a Q300-9**, a aprovação da versão grava também o retrato da simulação (PJ13): `Data_Fim_P50`, `Data_Fim_P80`, `Iteracoes_Simulacao`, `Semente_Simulacao` e o `Indice_Criticidade` de cada fase. |
| PJ7 | **Avanço.** `Percentual_Concluido` por fase (digitado). Avanço do entregável e da ordem = **média das fases ponderada pela duração esperada** (derivado). Informativo: horas apontadas ÷ duração esperada. |
| PJ8 | **Carga e conflito de recurso.** A soma de `Horas_Planejadas` por recurso e por dia, **entre todos os projetos e ordens**, acima da capacidade do dia (PJ2) é **relatório de conflito, nunca trava** (é o princípio do 06). Realocar = deslocar fase **não crítica** dentro da folga total, sugestão de tela. |
| PJ9 | **Custo do entregável (derivado).** Soma, sobre as fases do entregável, de: **materiais** (`Mov_Ordem_Producao_Item.ID_Fase_OP`), **terceiros** e **mão de obra e indiretos** do mês, estes **alocados às fases pelas horas efetivas apontadas na fase** (o apontamento já traz `ID_Fase_OP`) dentro do rateio por driver que já existe. Fase **sem entregável** fica na ordem e segue a regra atual (entrada do produto principal). |
| PJ10 | **Capitalização e destino.** Conforme `Rota_Operacional` da destinação do entregável: **imobilizado** (transferência mensal para a conta de imobilizado em andamento; na conclusão cria o **`Cad_Ativo_Imobilizado`** com `Valor_Aquisicao = Valor_Capitalizado` e `Data_Inicio_Depreciacao` na entrada em uso), **custo de produção diferido** (**revisão 103, Q376-5: não se usa em projeto novo**; o antigo continua legível) e **serviço em elaboração** (fica em estoque em elaboração até o **faturamento** do entregável, quando vira custo; o faturamento é o de Gestão de Contratos, que não muda). |
| PJ11 | **Marco.** Fase com as **três estimativas iguais a zero**; sem campo. |
| PJ12 | **Fechamento de período.** O gate do bloco `producao` (arquivo 06) já alcança as fases e os apontamentos; a transferência mensal de PJ10 usa o mesmo gate. |
| PJ13 | **Simulação de Monte Carlo do prazo (aprovada, D-N835).** Calculada **no aplicativo, sob demanda**, não guardada (exceto o retrato do PJ6). Passos: (1) para cada fase, sortear a duração numa **distribuição beta-PERT** com as mesmas três estimativas (`O`, `R`, `P`), que tem **média exatamente igual ao PJ1** `(O + 4R + P) ÷ 6`; fase com as três iguais é constante. (2) Em cada iteração, fazer a **ida e a volta do PJ3** com os quatro tipos de vínculo e a defasagem (fixa, ver 4), anotando a **data de fim do projeto** e as fases com **folga total ≤ 0**. (3) Repetir `projeto_simulacao_iteracoes` vezes (inicial **10.000**) com **semente fixa** gravada, para o resultado ser repetível. (4) Saídas **derivadas**: **P50, P80 e P95** do fim do projeto; **probabilidade de cumprir uma data** (fração das iterações com fim até a data); **índice de criticidade** de cada fase (iterações em que ela ficou no caminho crítico ÷ iterações; é a definição do padrão do PMI); **sensibilidade** (correlação de postos de Spearman entre a duração da fase e o fim do projeto), para o gráfico de barras ordenado; **reserva de prazo** = P80 menos o prazo esperado do PJ3 (é a **reserva para contingências** do PMBOK 6ª edição, dentro da linha de base; a **reserva gerencial**, fora da linha de base, **não é modelada**); e o **erro da estimativa** `3σ ÷ √N`, que o relatório mostra. (5) Fase `concluida` entra com a duração real; fase `em_andamento` entra com a duração sorteada **vezes (1 − `Percentual_Concluido` ÷ 100)**, **leitura minha, a confirmar** (ver 4). (6) Datas pela base de cada fase (PJ2). **Escolha da distribuição:** a **triangular**, que dois dos textos usam, tem média `(O + R + P) ÷ 3`, **diferente** do PJ1 (no exemplo A da seção 3.6, 6,0 contra 5,5 dias); usar as duas daria dois prazos esperados para a mesma fase. O PMBOK 6ª edição usa a triangular como fórmula de exemplo e o de 2008 aceita também a média simples dos três pontos; **mantenho a beta-PERT** porque o PJ1 já está aprovado com `(O + 4R + P) ÷ 6`. **A escolha tem efeito medido** (3.6): na rede do exemplo da Verri Veritatis, a triangular dá P80 de 18,7 dias e a beta-PERT, 17,6 dias. **Repetir a simulação periodicamente** (o padrão de risco do PMI, seção 7.3.6): cada nova versão da linha de base (PJ6) roda de novo. |
| PJ14 | **Alerta de data prometida (relatório, nunca trava).** Se a `Data_Entrega_Estimada` de um entregável for **anterior ao P80** do fim das fases dele, o relatório marca **«prometido abaixo do P80»**, com a probabilidade de cumprir. A fonte (Wallace, Palisade) recomenda **não comprometer prazo abaixo do P80** e usar o P50 como meta interna; **é recomendação de fabricante de software, não regra**, e o limite fica como está até você decidir. |

15.2. Entidades novas

Mov_Projeto_Linha_Base

Seção 15.2. **Uma versão do plano** de uma ordem de projeto: o que foi prometido naquele momento. A primeira nasce na liberação do projeto; cada replanejamento é uma versão nova (PJ6). Única por ordem e número de versão. O prazo previsto **não é guardado** (é derivado, PJ3); só o retrato da versão e o da simulação (PJ13).

*Vigência: não.*

*Único: (ID_OP, Numero_Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Linha_Base** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | A ordem de projeto (`Eh_Projeto`). |
| **Numero_Versao** | *número* | 1, 2, 3...; **única por ordem**. |
| **Data_Hora_Versao** | *data/hora* | Quando a versão foi criada. |
| **ID_Usuario** | *referência (Cad_Usuario)* | O autor da versão. |
| **Motivo** | *texto, opcional* | Por que o plano foi refeito (obrigatório a partir da segunda versão, por regra da aplicação). |
| **Data_Fim_Projeto** | *data/hora* | O fim do projeto **naquela versão**, calculado pelo PJ3 e gravado como retrato. |
| **Situacao** | *enumeração {proposta, aprovada, substituida, rejeitada}* | Só a versão `aprovada` vale; ao aprovar uma nova, a anterior vira `substituida` (PJ6). |
| **ID_Aprovacao_Instancia** | *referência (Mov_Aprovacao_Instancia), opcional* | A aprovação pela régua (origem `projeto_replanejamento`). |
| **Data_Fim_P50** | *data/hora, opcional* | Retrato da simulação (PJ13): a data de fim com 50% de chance. |
| **Data_Fim_P80** | *data/hora, opcional* | Retrato da simulação: a data de fim com 80% de chance. |
| **Iteracoes_Simulacao** | *número, opcional* | Quantas iterações a simulação rodou (parâmetro `projeto_simulacao_iteracoes`). |
| **Semente_Simulacao** | *número, opcional* | A semente fixa, para o resultado ser repetível e auditável. |

*Revisão 78 --- entidade nova: Mov_Projeto_Linha_Base.*

Mov_Projeto_Linha_Base_Fase

Seção 15.2. **O retrato de cada fase** numa versão da linha de base: datas planejadas, duração esperada, variância, folga e se era crítica. Única por versão e fase. É o que permite medir o desvio depois (PJ6).

*Vigência: não.*

*Único: (ID_Linha_Base, ID_Fase_OP).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Linha_Base_Fase** | *identificador* | --- |
| **ID_Linha_Base** | *referência (Mov_Projeto_Linha_Base)* | A versão. |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase)* | A fase. **Única por versão e fase**. |
| **Data_Inicio_Planejada** | *data/hora* | O início naquela versão. |
| **Data_Fim_Planejada** | *data/hora* | O fim naquela versão. |
| **Duracao_Esperada_Horas** | *número* | `(O + 4R + P) ÷ 6`, em horas (PJ1). |
| **Variancia_Horas** | *número* | `((P − O) ÷ 6)²`, em horas ao quadrado (PJ1). |
| **Folga_Total_Horas** | *número* | A folga total na versão, em horas de relógio (PJ3). |
| **Eh_Critica** | *booleano* | Folga total menor ou igual a zero (PJ3). |
| **Indice_Criticidade** | *número, opcional* | De 0 a 100: o percentual das iterações da simulação em que a fase ficou no caminho crítico (PJ13). |

*Revisão 78 --- entidade nova: Mov_Projeto_Linha_Base_Fase.*

Mov_Ordem_Producao_Fase_Alocacao

Seção 15.2. **As horas planejadas** de um recurso numa fase: a área **ou** o participante (um dos dois), as horas e o custo por hora planejado (opcional). Sustenta o relatório de conflito entre projetos e ordens (PJ8), que **nunca trava**.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Alocacao** | *identificador* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase)* | A fase. |
| **ID_Area_Producao** | *referência (Cad_Area_Producao), opcional* | A área, quando o recurso é uma área. **Um dos dois**, `ID_Area_Producao` ou `ID_Participante`. |
| **ID_Participante** | *referência (Cad_Participante), opcional* | A pessoa, quando o recurso é uma pessoa. |
| **Horas_Planejadas** | *número* | As horas planejadas do recurso na fase. |
| **Custo_Hora_Planejado** | *número (19,4), opcional* | O custo por hora planejado. **Não sei de onde viria** (folha, área, cadastro): fica como valor digitado. |
| **ID_Ativo_Imobilizado** | *referência (Cad_Ativo_Imobilizado), opcional* | Revisão 79 (documento 304; Q304-10): a **máquina fixada** para a fase. Só vale junto com `ID_Area_Producao`, e a máquina precisa estar em `Cad_Area_Producao_Maquina` para aquela área (CP13). Vazio: o cálculo sugere a máquina e **nada é gravado**. |

*Revisão 78 --- entidade nova: Mov_Ordem_Producao_Fase_Alocacao.*

*Revisão 79 --- campo novo: ID_Ativo_Imobilizado (documento 304; Q304-10).*

15.3. Campos novos em entidades que existem

| **Entidade** | **Campo** | **O que é** |
|---|---|---|
| `Cad_Estrutura_Producao_Fase_Precedencia` e `Mov_Ordem_Producao_Fase_Precedencia` | `Tipo_Vinculo` | `fim_inicio` (padrão), `inicio_inicio`, `fim_fim`, `inicio_fim` |
| as duas acima | `Defasagem_Horas` | Número, opcional; negativo = antecipação |
| `Mov_Ordem_Producao_Fase` | `Percentual_Concluido` | 0 a 100, opcional; `Status = concluida` vale 100 |
| `Mov_Ordem_Producao_Fase` | `Base_Tempo` | `corrido` (tempo) ou `util` (período); vazio = `util` se a ordem é projeto, `corrido` se não |
| `Mov_Ordem_Producao_Entregavel` | `ID_Lote_Conclusao`, `ID_Ativo`, `Valor_Capitalizado` | Lote contábil da transferência, ativo criado e custo na conclusão (opcionais) |

*Revisão 78 --- campos novos: `Cad_Estrutura_Producao_Fase_Precedencia` (+Tipo_Vinculo, +Defasagem_Horas), `Mov_Ordem_Producao_Fase_Precedencia` (+Tipo_Vinculo, +Defasagem_Horas), `Mov_Ordem_Producao_Fase` (+Percentual_Concluido, +Base_Tempo) e `Mov_Ordem_Producao_Entregavel` (+ID_Lote_Conclusao, +ID_Ativo, +Valor_Capitalizado).* **Não entraram nesta revisão (ficam para a conferência):** a **resposta do contador** (C385 do documento 188) sobre capitalização, entrada em uso, custo diferido, serviço em elaboração e reflexos fiscais: **por leitura minha, a transferência mensal do custo e a criação do ativo só são ligadas, por conta, depois dela**; as duas leituras minhas do PJ2 (a defasagem segue a base da fase sucessora; início ou fim de fase `util` fora do expediente vai para o próximo expediente); o turno por área de produção, que **não existe** no dicionário; a correlação entre fases e os riscos discretos na simulação (o P80 do PJ13 é otimista nesse ponto); a compressão do cronograma e o nivelamento de recursos; e a origem do `Custo_Hora_Planejado`.

16\. Anexo --- Documento 304: capacidade e agenda da produção (revisão 79)

Revisão 79 do dicionário (consolidação de 09/12/2026, «consolidar» de Alberto, depois das D-N846 e D-N848: as onze perguntas do documento 304 aprovadas): o desenho do **motor nº 64, capacidade e agenda da produção (PCP)**, que não constava dos 63 motores do inventário. A capacidade do dia de uma área ou de uma máquina é **derivada** dos turnos, das exceções e da equivalência; a **agenda é cálculo sob demanda, nunca dado guardado, e nunca trava** (decisão do início deste arquivo e do PJ8). Só são dado o turno, a exceção, a equivalência, a máquina da área e a máquina fixada na alocação. **Não entraram:** trava de conflito, programação automática que grave datas sem o usuário confirmar, nivelamento e compressão, calendário por pessoa, tempo de preparação entre produtos, ferramental exigido junto com a máquina e apontamento de tempo por máquina. Os **três parâmetros** estão no arquivo 01, anexo 51.

16.1. Regras (CP1 a CP13)

| **Nº** | **Regra** |
|---|---|
| CP1 (capacidade do dia, derivada) | A capacidade de uma área num dia = **horas dos turnos** vigentes para o dia da semana, **menos as paradas**, **mais as horas extras** cadastradas, **vezes a capacidade simultânea** (quantas fases a área roda ao mesmo tempo) **vezes a eficiência** (por cento das horas realmente produtivas). Dia de `Cad_Feriado` da filial **zera**, salvo exceção `feriado_trabalhado`. **Nunca guardada**: calculada na hora. **Com máquinas cadastradas na área (CP13), o cálculo é por máquina e a capacidade da área é a soma das máquinas.** |
| CP2 (área sem turno) | Área **sem turno cadastrado** usa o expediente padrão dos parâmetros `projeto_*` (o do PJ2), **com aviso «sem turno»**. O PJ8 continua funcionando como está. Parâmetro `capacidade_area_sem_turno` (`usa_expediente` ou `sem_capacidade`; inicial `usa_expediente`). |
| CP3 (carga) | A carga de uma área num dia = as horas das fases programadas nela: **`Horas_Planejadas`** quando existe alocação; senão a **duração esperada** da fase (PJ1) para cada área do recurso da fase. A programação segue a **prioridade** (venda, produção, demais) e, dentro da produção, a **posição na fila** (D-N661). |
| CP4 (ocupação e alerta) | Ocupação = carga ÷ capacidade. Acima de `capacidade_alerta_ocupacao_percentual` (inicial 90) a área (e cada máquina) aparece em alerta; **acima de 100%** é **conflito**. **Relatório, nunca trava** (arquivo 06 e PJ8). |
| CP5 (gargalo) | **Gargalo** da ordem ou do pedido = a área de **maior ocupação** entre as que sustentam o caminho das fases dele no horizonte. Derivado. |
| CP6 (rota alternativa) | Com ocupação acima de 100% numa área, a tela **sugere** deslocar a fase para uma área **equivalente** (`Cad_Recurso_Equivalente`), com a duração **dividida pelo fator de velocidade** (0,8 = 20% mais lenta). **O usuário decide**; o ERP **nunca troca sozinho**. **Primeiro entre as máquinas da mesma área (CP13), depois entre áreas.** |
| CP7 (manutenção reconcilia) | A **próxima preventiva** do ativo da área (data do plano, `Cad_Ativo_Imobilizado`) aparece **como parada proposta** na agenda **da máquina** (CP13; da área, se ela não tem máquina cadastrada). O usuário vê o conflito com a produção e **decide nos dois sentidos**: mover a manutenção ou mover a produção (é o que você pediu). A parada confirmada vira uma linha de `Cad_Area_Producao_Excecao` (`parada_manutencao`). **Corretiva** é imediata: o usuário registra `parada_corretiva` com fim estimado e o ERP **recalcula as datas** das fases afetadas. |
| CP8 (primeira data viável) | Para o item de pedido ou de cotação com produção, o ERP percorre a fila na ordem, **aloca as fases na capacidade livre** (à frente, só para esta estimativa) e **sugere** a data de término. A sugestão aparece na tela do pedido; **só vira dado quando o usuário confirma**, gravada no **campo de data da entrega programada que já existe**. **Sem entidade nova.** |
| CP9 (hora extra prevista) | A carga que passa da capacidade normal e cabe numa exceção `hora_extra` cadastrada é **hora extra prevista**; a que passa e **não tem** exceção aparece como **«necessária e não autorizada»**. O custo estimado usa `Custo_Hora_Planejado` (opcional, digitado). **Informativo**: não cria apontamento nem lançamento na folha. |
| CP10 (terceirizar e comprar antes) | Quando a área está acima de 100% no horizonte, a tela **sugere** terceirizar a fase (se a estrutura admite) ou **adiantar a requisição de material**. **Só sugestão**; a ligação com a sugestão de reposição do estoque (`Mov_Estoque_Sugestao`) é a **Q304-8**. |
| CP11 (nada guardado, nada trava) | A agenda **não é gravada**: o que é dado é o **turno**, a **exceção** e a **equivalência**. A agenda sai do cálculo. A única gravação é a data confirmada no CP8. |
| CP12 (horizonte) | O cálculo vai até `capacidade_horizonte_dias` (inicial 90) a partir de hoje; fase além do horizonte aparece como «fora do horizonte». |
| CP13 (máquina na agenda, nova na versão 2) | **(a) A máquina é recurso da agenda.** Cada máquina cadastrada em `Cad_Area_Producao_Maquina` (área × ativo, com vigência) tem a **sua própria agenda de dias**: horas dos turnos **da máquina** (se não tiver turno próprio, os da área), menos as paradas **da máquina**, mais as extras, vezes a simultaneidade e a eficiência da máquina. A **capacidade da área** é a **soma das máquinas ativas**. Área **sem máquina cadastrada** continua sendo a unidade, como nas regras CP1 a CP12. **(b) Produção e manutenção na mesma grade.** A fase **ocupa a máquina** no mesmo eixo de tempo em que ficam a **preventiva** do plano do ativo (bloco proposto), a **corretiva** (bloco imediato) e as demais paradas: o conflito aparece na **mesma tela**, e o usuário decide nos dois sentidos (CP7). **(c) Qual máquina faz a fase.** Se a alocação da fase tem a máquina **fixada** (campo novo opcional), vale essa. Senão o cálculo **escolhe**, entre as máquinas ativas da área, a que **termina a fase mais cedo**, com a duração **dividida pelo `Fator_Velocidade`** da máquina; é **sugestão de tela**, nada gravado; o usuário pode **fixar** outra, e só a fixação é gravada. **(d) Máquina compartilhada** por mais de uma área tem **uma agenda só**: a hora que uma área usa **sai** da outra (uma hora de máquina não conta duas vezes). **(e) Equivalência.** As máquinas da **mesma área** já são alternativas entre si (pelo fator de velocidade); `Cad_Recurso_Equivalente` continua só para **áreas diferentes**. **(f) Capacidade nominal** (quantidade por período, como no seu exemplo: 250 unidades por dia) é **informação do cadastro da máquina** e entra no desempate do gargalo; **não calcula a duração da fase** (Q304-11). **(g) Nunca trava, nada guardado** além da fixação da máquina e dos cadastros. |

16.2. Entidades novas

Cad_Area_Producao_Turno

Seção 16.2. **O turno** de uma área **ou de uma máquina**, por dia da semana. Um recurso de dois turnos tem **duas linhas** por dia. Sustenta a capacidade do dia (CP1) e a agenda da máquina (CP13). Área **sem turno** usa o expediente padrão do projeto, com aviso (CP2).

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Turno** | *identificador* | --- |
| **ID_Turno_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Area_Producao_Turno_Versao). ID_Turno é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Area_Producao** | *referência (Cad_Area_Producao) --- identidade* | A área. |
| **ID_Ativo_Imobilizado** | *referência (Cad_Ativo_Imobilizado), opcional --- identidade* | A **máquina** do turno; vazio = turno da **área** (vale para as máquinas que não têm turno próprio). |
| **Dia_Semana** | *enumeração {segunda, terca, quarta, quinta, sexta, sabado, domingo} --- identidade* | O dia da semana. |
| **Hora_Inicio** | *código (5) --- identidade* | No formato `HH:MM`. Início do turno. |
| **Hora_Fim** | *código (5)* | No formato `HH:MM`. Fim do turno; se for menor que o início, o turno **passa da meia-noite** (leitura minha, documento 304, seção 6). |
| **Capacidade_Simultanea** | *número* | Quantas fases a área roda ao mesmo tempo (padrão 1). **Só vale para área sem máquina cadastrada**; com máquinas, vale a de cada máquina (`Cad_Area_Producao_Maquina`). |
| **Eficiencia_Percentual** | *número* | Por cento das horas realmente produtivas (padrão 100; setup, parada pequena). Também só vale para área sem máquina cadastrada. |
| **Descricao** | *texto, opcional* | Por exemplo «Turno da manhã». |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 79 --- entidade nova: Cad_Area_Producao_Turno.*

Cad_Area_Producao_Excecao

Seção 16.2. **Parada ou capacidade extra** num intervalo, de uma área ou de uma máquina: parada programada, de manutenção ou corretiva, hora extra, dia extra e feriado trabalhado. A parada confirmada da preventiva (CP7) e a corretiva (CP7 e CP13) são linhas desta entidade. A agenda não é gravada (CP11); só a exceção é dado.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Excecao** | *identificador* | --- |
| **ID_Area_Producao** | *referência (Cad_Area_Producao)* | A área. |
| **Tipo_Excecao** | *enumeração {parada_programada, parada_manutencao, parada_corretiva, hora_extra, dia_extra, feriado_trabalhado}* | `parada_*` tira capacidade; os outros acrescentam. |
| **Data_Hora_Inicio** | *data/hora* | Início do intervalo. |
| **Data_Hora_Fim** | *data/hora* | Fim do intervalo. Na corretiva, o **fim estimado**, que o usuário atualiza. |
| **Capacidade_Simultanea** | *número, opcional* | Nas exceções que acrescentam, quantas fases a mais. |
| **ID_Ativo** | *referência (Cad_Ativo_Imobilizado), opcional* | A **máquina**: preenchido, a parada ou a capacidade extra vale **só para ela**; vazio, vale para a **área toda**. |
| **Motivo** | *texto, opcional* | --- |
| **ID_Usuario** | *referência (Cad_Usuario)* | Quem registrou. |
| **Data_Hora_Registro** | *data/hora* | Quando foi registrada. |

*Revisão 79 --- entidade nova: Cad_Area_Producao_Excecao.*

Cad_Recurso_Equivalente

Seção 16.2. **A equivalência entre áreas**: a área que pode fazer o mesmo que outra, com um fator de velocidade. Sustenta a rota alternativa (CP6), que o usuário decide. As máquinas **da mesma área** já são alternativas entre si pelo fator de velocidade de `Cad_Area_Producao_Maquina` (CP13); esta entidade é só para **áreas diferentes**.

*Vigência: não.*

*Único: (ID_Area_Producao, ID_Area_Alternativa).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Recurso_Equivalente** | *identificador* | --- |
| **ID_Area_Producao** | *referência (Cad_Area_Producao)* | A área que a fase pede. |
| **ID_Area_Alternativa** | *referência (Cad_Area_Producao)* | A que pode fazer o mesmo. |
| **Fator_Velocidade** | *número* | 1 = igual; 0,8 = 20% mais lenta; 1,25 = 25% mais rápida. |
| **Prioridade** | *número* | Ordem de preferência quando há mais de uma alternativa. |
| **Ativa** | *booleano* | --- |
| **Observacao** | *texto, opcional* | --- |

*Revisão 79 --- entidade nova: Cad_Recurso_Equivalente.*

Cad_Area_Producao_Maquina

Seção 16.2. **A máquina** (um ativo) que trabalha numa área: o vínculo **N:N** que a revisão 6 deste arquivo previa como extensão futura (uma área com várias máquinas e uma máquina que atende mais de uma área). **`Cad_Area_Producao.ID_Ativo_Imobilizado` não muda** (continua valendo para o custeio); este cadastro serve à **agenda**: cada máquina tem a sua agenda de dias, com a produção, a manutenção preventiva e a corretiva no mesmo eixo de tempo (CP13). Máquina compartilhada por mais de uma área tem **uma agenda só**.

*Vigência: sim.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Area_Maquina** | *identificador* | --- |
| **ID_Area_Maquina_Versao** | *identificador da versão* | Chave primária da versão (tabela física Cad_Area_Producao_Maquina_Versao). ID_Area_Maquina é a identidade, única e referenciada pelas outras tabelas; cada versão guarda a sua janela de vigência --- Fase 0, seção 2. |
| **ID_Area_Producao** | *referência (Cad_Area_Producao) --- identidade* | A área. |
| **ID_Ativo_Imobilizado** | *referência (Cad_Ativo_Imobilizado) --- identidade* | A máquina. |
| **Fator_Velocidade** | *número* | 1 = padrão da área; 0,8 = 20% mais lenta. A duração da fase naquela máquina é a duração esperada **dividida** por este fator. |
| **Capacidade_Simultanea** | *número* | Quantas fases a máquina roda ao mesmo tempo (padrão 1; um forno de lote pode rodar mais). |
| **Eficiencia_Percentual** | *número, opcional* | Por cento das horas realmente produtivas; vazio vale 100. |
| **Capacidade_Nominal** | *número, opcional* | **Informativa** (Q304-11): por exemplo 250 unidades por dia ou 10 toneladas. **Não calcula a duração da fase**; entra no desempate do gargalo (CP13, item f). |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida), opcional* | A unidade da capacidade nominal. |
| **Periodo_Capacidade** | *enumeração {hora, turno, dia}, opcional* | O período da capacidade nominal. |
| **Ativa** | *booleano* | --- |
| **Observacao** | *texto, opcional* | --- |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia em que esta versão vale (inclusive). Sempre preenchida: 31/12/9999 quando aberta --- convenção da Fase 0, seção 2. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

*Revisão 79 --- entidade nova: Cad_Area_Producao_Maquina.*

16.3. Campo novo em entidade que existe

| **Entidade** | **Campo** | **O que é** |
|---|---|---|
| `Mov_Ordem_Producao_Fase_Alocacao` | `ID_Ativo_Imobilizado` | A máquina fixada para a fase (opcional; CP13) |

*Revisão 79 --- campo novo: `Mov_Ordem_Producao_Fase_Alocacao` (+ID_Ativo_Imobilizado).* **Não entraram nesta revisão:** a leitura da Expedição para ver se ela tem agenda de saída que concorra com esta; o vencimento do plano de manutenção por horas de uso projetado em data; o campo que marca a terceirização da fase; a ligação da sugestão de reposição do estoque (`Mov_Estoque_Sugestao`) à data programada da fase (Q304-8: só depois de conferir).

17\. Anexo --- Documento 324: a regra de Produção para a garantia que o cliente vê no portal (revisão 84)

Revisão 84 do dicionário (consolidação de 18/12/2026, depois das D-N888 e D-N889). **Nenhuma entidade e nenhum campo novo.** O documento 324 leu o **Open Finance**, a **Celcoin como agregador** (R114) e o **Portal do Cliente** pelo princípio da D-N878 (**a regra fica no emissor e nunca no mensageiro**). **Celcoin e Open Finance:** nada sai do canal (os nove itens da R114 são do canal; a devolução já está na BE5 e o saldo da conta BaaS, na CX10). **Portal:** duas regras de emissor estavam escritas **dentro do portal** (PC1 e PC2).

17.1. Regra (PC2)

| **Nº** | **Emissor** | **Regra** | **Vem de** |
|---|---|---|---|
| **PC2** | Contas a Receber e Produção | O portal **mostra, nunca calcula**: o **saldo em aberto** vem do Contas a Receber e a **situação de garantia** vem de **Produção**, que decide o texto antes da inspeção (**«garantia a confirmar na inspeção»**, porque `Mau_Uso_Identificado` só se confirma depois) | Seções 5 e 7.1 do arquivo 13, `Mov_Ordem_Servico` |

**Não achei** esta regra escrita neste módulo antes da revisão: o arquivo 13 (seção 7.1) dizia que o portal mostra «dentro ou fora da garantia» **derivada** de `Com_Garantia`, `Data_Fim_Garantia` e `Mau_Uso_Identificado`. **Risco que o desenho assume:** **se Produção esquecer o «a confirmar», o cliente lê «dentro da garantia» antes da inspeção**.

*Revisão 84 --- regra nova PC2 (sem entidade e sem campo).*


18\. Anexo --- Documento 332: as definições corrigidas (revisão 88)

Revisão 88 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N903 a D-N907; documento 332).

18.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Mov_Ordem_Servico.ID_Filial` | **campo novo** |
| `Cad_Area_Producao_Driver` | único: (ID_Valor, ID_Driver, Vigencia_Inicio) |
| `Mov_Projeto_Linha_Base` | único: (ID_OP, Numero_Versao) |
| `Mov_Projeto_Linha_Base_Fase` | único: (ID_Linha_Base, ID_Fase_OP) |

As regras de troca de vigência (VG1 a VG7), a convenção da linha «Único» e a do tamanho do número estão no arquivo 01 (seção 2 e anexo 60).


19\. Anexo --- Documento 334: chave das entidades com vigência (revisão 89)

Revisão 89 do dicionário (consolidação de «consolidar» de Alberto, depois das D-N909 a D-N911; documento 334).

19.1. O que mudou neste arquivo

| **Onde** | **O que mudou** |
|---|---|
| `Cad_Estrutura_Producao_Subproduto` | único: (ID_Estrutura, ID_Produto_Servico_Subproduto, Vigencia_Inicio) |
| `Cad_Area_Producao_Conta` | único: (ID_Valor, ID_Conta_Contabil, Vigencia_Inicio) |
| `Cad_Area_Producao_Filtro_Dimensao` | único: (ID_Valor, ID_Dimensao_Valor_Filtro, Vigencia_Inicio) |
| `Cad_Estrutura_Producao_Fase_Precedencia` | único: (ID_Fase_Predecessora, ID_Fase_Sucessora, Tipo_Vinculo, Vigencia_Inicio) |

A convenção da linha «Único» com período está no arquivo 01, seção 2.2; as regras EB1 a EB6, no anexo 61 dele.

20\. Anexo --- Documento 376: destino do custo do projeto (revisão 103)

Revisão 103 do dicionário (D-N980 a D-N982). **Nenhuma entidade e nenhum campo novo.** O ativo diferido acabou em 2008 (Lei 6.404, art. 299-A).

20.1. Regras

| **Nº** | **Regra** |
|---|---|
| **PJ15** | Entregável de projeto novo vai para estoque, imobilizado ou intangível. O que não couber em nenhum é despesa do mês |
| **PJ16** | No imobilizado entram material, serviço, mão de obra direta, frete, instalação e teste. Custo administrativo, desperdício anormal e lucro interno não entram (CPC 27, itens 16 a 22) |
| **PJ17** | A depreciação começa quando o bem fica disponível para uso (CPC 27, item 55) |

21\. Anexo --- Documento 384: intangível e juros da obra (revisão 107)

`Mov_Ordem_Producao_Entregavel` ganha `Capitaliza_Juros` e `Tratamento_Fiscal_Juros`. O entregável que termina em intangível (PJ15) agora tem onde nascer: `Cad_Ativo_Imobilizado`, com `Natureza_Ativo` = intangivel, depois da avaliação das seis condições. Os juros entram pela `Mov_Juros_Obra`. As regras são as VL13, VL14 e VL23 a VL27 (arquivo 10, anexo 78).

22\. Anexo --- Documento 386: obra de ferrovia (revisão 108)

`Mov_Ordem_Producao_Entregavel` ganha `Numero_Ato_Antt`, `Valor_Autorizado_Antt` e `Local_Obra`, para o relatório de imobilizado em andamento da ANTT (arquivo 10, anexo 79, ET30).

23\. Anexo --- Documento 390: a base de rateio serve ao setor público (revisão 109)

`Cad_Driver_Custo` passa a guardar também as bases de rateio do Guia de Custos. A apuração do setor público fica no arquivo 22, seção 15, e não usa as áreas de produção.

24\. Anexo --- Documento 410: agenda da produção, o que faltava para calcular (revisão 115)

24.1. Entidades novas


Mov_Ordem_Producao_Atendimento

Qual venda a ordem atende. Uma ordem pode juntar várias entregas, e uma entrega pode sair de várias ordens. Sem isto, o ERP não sabe que uma fase atrasada atrasa um cliente.

*Vigência: não.*

*Único: (ID_OP, ID_Entrega_Programada).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Atendimento** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | --- |
| **ID_Entrega_Programada** | *referência (Mov_Pedido_Venda_Item_Entrega_Programada)* | --- |
| **Quantidade_Atendida** | *número* | Quanto desta ordem vai para esta entrega. O que sobra é para estoque. |

Cad_Ferramental

A ferramenta que a fase exige além da máquina: faca de corte, clichê, molde, matriz.

*Vigência: não.*

*Único: (ID_Empresa, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ferramental** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Codigo** | *código (30)* | --- |
| **Descricao** | *texto (150)* | --- |
| **ID_Filial** | *referência (Cad_Filial), opcional* | Onde está. Vazio: serve a todas. |
| **Quantidade_Disponivel** | *número* | Quantas iguais existem. Duas facas iguais atendem duas máquinas ao mesmo tempo. |
| **ID_Ativo_Imobilizado** | *referência (Cad_Ativo_Imobilizado), opcional* | Quando a ferramenta é um ativo. |
| **Ativo** | *booleano* | --- |

Cad_Estrutura_Producao_Fase_Ferramental

Que ferramentas cada fase usa.

*Vigência: não.*

*Único: (ID_Fase, ID_Ferramental).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Fase_Ferramental** | *identificador* | --- |
| **ID_Fase** | *referência (Cad_Estrutura_Producao_Fase)* | --- |
| **ID_Ferramental** | *referência (Cad_Ferramental)* | --- |
| **Quantidade** | *número* | Quantas a fase usa ao mesmo tempo. |

24.2. Regras AG1 a AG12

| **Nº** | **Regra** |
|---|---|
| **AG1** | **Tempo da fase.** Vale o primeiro que existir: as três estimativas da ordem; a passada; ou a quantidade dividida pela quantidade por hora. O preparo soma uma vez. A velocidade da máquina muda o trabalho, e não o preparo. Sem nenhum dos três, a fase fica fora da agenda, com aviso |
| **AG2** | **Preparo menor.** Vale quando a fase anterior na mesma máquina é do mesmo grupo. A agenda não põe outra fase no meio de duas do mesmo grupo |
| **AG3** | **Ferramental.** A fase só começa com a máquina **e** a ferramenta livres |
| **AG4** | **Fase feita fora.** Não ocupa máquina. Dura o prazo do terceiro, em dias corridos. A tela só sugere mandar para fora a fase que a estrutura permite |
| **AG5** | **Ordem e venda.** A ordem aberta por um pedido já nasce ligada à entrega. A soma do que ela atende não passa da quantidade planejada |
| **AG6** | **Data sugerida ao cliente.** Fim da produção, mais a separação em dias úteis, mais o transporte em dias corridos, até um dia útil |
| **AG7** | **Material.** A necessidade é o início programado da fase, menos a folga. O último dia para pedir é a necessidade menos o prazo de reposição. Fase sem data confirmada usa a data calculada |
| **AG8** | **Confirmar.** A agenda só sugere. Quando a pessoa confirma, o ERP grava as datas e a máquina. Fase confirmada que começa em até `agenda_dias_congelados` não muda de lugar; as outras voltam para o cálculo. Em projeto, vale a linha de base (PJ6) |
| **AG9** | **Manutenção por uso.** Data provável = última leitura mais o que falta para o ciclo, dividido pela média diária de uso. Sem o contador da última manutenção, ou com uma leitura só, o ERP avisa e não estima |
| **AG10** | **Expedição não disputa máquina com a produção.** Ela só recebe a data de saída |
| **AG11** | **Ordem da conta.** Primeiro as confirmadas, depois a fila. Cada fase vai para a máquina que termina antes, nos espaços livres. Uma fase começada só para fora do turno ou na parada |
| **AG12** | **Limite.** A agenda dá uma sequência possível, e não a melhor de todas. Mudar a fila muda o resultado |

25\. Anexo --- Documento 411: rateio do indireto, montadora, química e safra (revisão 115)

25.1. Entidades do rateio


Cad_Area_Producao_Capacidade_Normal

Quanto a área produz num mês comum. Decide o que é custo do produto e o que é ociosidade (CPC 16, item 13).

*Vigência: sim.*

*Único: (ID_Valor, ID_Driver, Mes, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Capacidade_Normal** | *identificador* | --- |
| **ID_Valor** | *referência (Cad_Area_Producao)* | --- |
| **ID_Driver** | *referência (Cad_Driver_Custo)* | --- |
| **Mes** | *número* | Zero: a média do ciclo inteiro, igual em todos os meses. De 1 a 12: um número só para aquele mês, quando a empresa e o auditor escolhem assim. |
| **Quantidade_Nominal** | *número, opcional* | O que a máquina ou a área faria sem parar, na velocidade do fabricante. |
| **Quantidade_Sobra_Normal** | *número, opcional* | O que se perde sempre: acerto, reposição de material, velocidade abaixo da nominal, preventiva. **Fica no custo.** |
| **Quantidade_Normal** | *número* | A nominal menos a sobra normal. É a média esperada em vários períodos. |
| **Destino_Ociosidade** | *enumeração {despesa, custo}, opcional* | Só desta área. Vazio usa o da empresa. |
| **Memoria_Calculo** | *texto (2000), opcional* | De onde saiu o número. O auditor pergunta. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Area_Producao_Rateio

O fechamento do custo de cada área no mês, por driver. O percentual de cada destino não é gravado: é a unidade dele sobre a soma.

*Vigência: não.*

*Único: (ID_Valor, ID_Filial, Periodo, ID_Driver).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Area_Rateio** | *identificador* | --- |
| **ID_Valor** | *referência (Cad_Area_Producao)* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Periodo** | *competência* | --- |
| **ID_Driver** | *referência (Cad_Driver_Custo)* | --- |
| **Valor_Custo_Proprio** | *número* | --- |
| **Valor_Recebido** | *número* | O que veio de outras áreas. Só no driver principal. |
| **Valor_Fixo** | *número* | Do próprio e do recebido. |
| **Valor_Variavel** | *número* | --- |
| **Quantidade_Unidades** | *número* | A soma das unidades apontadas. |
| **Quantidade_Normal** | *número, opcional* | A capacidade normal do mês, copiada. |
| **Quantidade_Ociosa** | *número* | A normal menos a apontada, quando falta. A sobra normal não entra aqui. |
| **Destino_Ociosidade** | *enumeração {despesa, custo}* | O parâmetro que valeu no mês, copiado. |
| **Valor_Para_Areas** | *número* | --- |
| **Valor_Para_Ordens** | *número* | --- |
| **Valor_Para_Despesa** | *número* | O que foi para área administrativa ou de vendas. |
| **Valor_Ociosidade** | *número* | O fixo das unidades ociosas. Calculado sempre, mesmo quando fica no custo. |
| **ID_Lote_Ociosidade** | *referência (Mov_Lote_Lancamento), opcional* | Vazio quando o destino é o custo. |

Mov_Area_Producao_Rateio_Etapa

Quanto uma área mandou para outra.

*Vigência: não.*

*Único: (ID_Area_Rateio, ID_Area_Destino).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Rateio_Etapa** | *identificador* | --- |
| **ID_Area_Rateio** | *referência (Mov_Area_Producao_Rateio)* | A área que manda, no mês e no driver. |
| **ID_Area_Destino** | *referência (Cad_Area_Producao)* | --- |
| **Quantidade_Unidades** | *número* | As unidades que esta área consumiu. |
| **Valor_Fixo** | *número* | --- |
| **Valor_Variavel** | *número* | --- |
| **ID_Lote** | *referência (Mov_Lote_Lancamento), opcional* | --- |

Mov_Ordem_Producao_Custo_Complemento

O custo do mês que chegou depois de a ordem já ter dado entrada no estoque.

*Vigência: não.*

*Único: (ID_OP, Periodo, Natureza_Custo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Custo_Complemento** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | --- |
| **Periodo** | *competência* | --- |
| **Natureza_Custo** | *enumeração {custo_indireto, mao_obra_direta, terceiro}* | --- |
| **Valor_Complemento** | *número* | --- |
| **Quantidade_Saldo** | *número* | O que há em estoque no fechamento. |
| **Quantidade_Saida** | *número* | O que saiu desde a entrada da ordem. |
| **Valor_Estoque** | *número* | A parte do que ainda está em estoque. |
| **Valor_Cmv** | *número* | A parte do que já foi vendido. |
| **ID_Movimento_Estoque_Item** | *referência (Mov_Estoque_Movimento_Item), opcional* | O movimento só de valor. |
| **ID_Lote** | *referência (Mov_Lote_Lancamento), opcional* | --- |

Mov_Ordem_Producao_Perda

O que se perdeu na produção, e se foi normal.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Perda** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | O componente ou o próprio produto. |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **Data_Hora** | *data/hora* | --- |
| **Quantidade** | *número* | --- |
| **Motivo** | *enumeração {acerto_maquina, quebra, fora_especificacao, evaporacao, erro_operacao, outro}* | --- |
| **Eh_Anormal** | *booleano* | Verdadeiro: sai do custo da ordem e vai para o resultado (CPC 16, item 16). |
| **Valor_Custo** | *número, opcional* | --- |
| **ID_Lote_Lancamento** | *referência (Mov_Lote_Lancamento), opcional* | --- |

25.2. Entidades da montagem


Mov_Producao_Unidade

Cada unidade com número de série, desde a linha. O equipamento (`Cad_Equipamento`) só nascia depois da venda.

*Vigência: não.*

*Único: (ID_Produto_Servico, Numero_Serie).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Producao_Unidade** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Numero_Serie** | *código (50)* | No veículo é o chassi, com 17 posições. |
| **Numero_Motor** | *código (30), opcional* | Revisão 115 (documento 412): vai na nota e no Renavam. |
| **Sequencia_Linha** | *número, opcional* | A posição na linha. |
| **Ano_Fabricacao** | *número, opcional* | --- |
| **Ano_Modelo** | *número, opcional* | --- |
| **Data_Hora_Entrada_Linha** | *data/hora, opcional* | --- |
| **Data_Hora_Conclusao** | *data/hora, opcional* | --- |
| **Data_Hora_Pre_Cadastro** | *data/hora, opcional* | O pré-cadastro no Renavam, que vem antes do primeiro registro (Resolução Contran 1.027/2026, art. 3º, § 2º). |
| **Protocolo_Pre_Cadastro** | *código (50), opcional* | --- |
| **Data_Hora_Saida_Renave** | *data/hora, opcional* | Revisão 115 (documento 412): a saída do estoque no Renave, que abre o primeiro registro do veículo novo (Resolução Contran 1.027/2026, art. 5º). |
| **Protocolo_Renave** | *código (50), opcional* | Revisão 115 (documento 412): o número devolvido. |
| **ID_Nota_Fiscal_Saida_Item** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | --- |
| **ID_Equipamento** | *referência (Cad_Equipamento), opcional* | --- |
| **Status** | *enumeração {planejada, em_linha, concluida, vendida, sucateada}* | --- |

Mov_Producao_Unidade_Componente

Que peça foi montada em cada unidade. É a resposta ao recall: o lote com defeito está em quais carros.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Unidade_Componente** | *identificador* | --- |
| **ID_Producao_Unidade** | *referência (Mov_Producao_Unidade)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | A peça. |
| **ID_Lote** | *referência (Cad_Lote_Produto), opcional* | --- |
| **ID_Producao_Unidade_Filha** | *referência (Mov_Producao_Unidade), opcional* | A peça que também tem número de série próprio, como o motor. |
| **Numero_Serie_Fornecedor** | *código (50), opcional* | O número da peça comprada. |
| **Quantidade** | *número* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | --- |
| **Data_Hora_Montagem** | *data/hora* | --- |
| **Data_Hora_Retirada** | *data/hora, opcional* | Peça trocada antes de sair. O histórico fica. |

Mov_Ordem_Producao_Consumo_Lote

Que lotes a ordem consumiu. O item da ordem só aponta para uma saída, e a saída para um lote. Quem usa dois lotes perdia um deles.

*Vigência: não.*

*Único: (ID_Item, ID_Lote).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Consumo_Lote** | *identificador* | --- |
| **ID_Item** | *referência (Mov_Ordem_Producao_Item)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto)* | --- |
| **Quantidade** | *número* | --- |
| **ID_Decisao_Vencido** | *referência (Mov_Lote_Vencido_Decisao), opcional* | Revisão 115 (documento 416): a decisão que autorizou usar o lote vencido (VC4). |
| **ID_Movimento_Estoque_Item** | *referência (Mov_Estoque_Movimento_Item), opcional* | --- |

Cad_Estrutura_Producao_Opcional

O que o cliente pode escolher num produto: motor, cor, pacote.

*Vigência: não.*

*Único: (ID_Estrutura, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Estrutura_Opcional** | *identificador* | --- |
| **ID_Estrutura** | *referência (Cad_Estrutura_Producao)* | --- |
| **Codigo** | *código (30)* | --- |
| **Grupo** | *código (30)* | De cada grupo se escolhe um só: `motor`, `cor`. |
| **Descricao** | *texto (150)* | --- |
| **Grupo_Obrigatorio** | *booleano* | Verdadeiro: sem escolher, a ordem não abre. |
| **Valor_Acrescimo** | *número, opcional* | --- |
| **Ativo** | *booleano* | --- |

Mov_Ordem_Producao_Opcional

Os opcionais da ordem, copiados do pedido.

*Vigência: não.*

*Único: (ID_OP, ID_Estrutura_Opcional).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_OP_Opcional** | *identificador* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao)* | --- |
| **ID_Estrutura_Opcional** | *referência (Cad_Estrutura_Producao_Opcional)* | --- |

25.3. Plano de produção


Mov_Plano_Producao

Quanto produzir em cada mês, antes de existir pedido.

*Vigência: não.*

*Único: (ID_Filial, Codigo, Versao).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Plano_Producao** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Codigo** | *código (30)* | --- |
| **Versao** | *número* | --- |
| **ID_Temporada** | *referência (Cad_Temporada), opcional* | --- |
| **Competencia_Inicio** | *competência* | --- |
| **Competencia_Fim** | *competência* | --- |
| **Modo** | *enumeração {nivelado, acompanha_venda}* | `nivelado`: produz parecido todo mês e guarda estoque. `acompanha_venda`: produz no mês em que vende. |
| **Status** | *enumeração {rascunho, aprovado, substituido}* | Só o aprovado gera ordem e compra. |
| **ID_Usuario_Aprovacao** | *referência (Cad_Usuario), opcional* | --- |
| **Data_Hora_Aprovacao** | *data/hora, opcional* | --- |

Mov_Plano_Producao_Item

Uma linha por produto e mês.

*Vigência: não.*

*Único: (ID_Plano_Producao, ID_Produto_Servico, Competencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Plano_Producao_Item** | *identificador* | --- |
| **ID_Plano_Producao** | *referência (Mov_Plano_Producao)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **Competencia** | *competência* | --- |
| **Quantidade_Venda_Prevista** | *número* | Da previsão e dos pedidos já firmes: vale o maior dos dois. |
| **Quantidade_Produzir** | *número* | --- |
| **Quantidade_Estoque_Final** | *número* | --- |

25.4. Regras do rateio (CI1 a CI12)

| **Nº** | **Regra** |
|---|---|
| **CI1** | **O driver é em unidades.** Horas, m², kWh, peças. Ninguém digita percentual. A parte de cada ordem ou área é a unidade dela dividida pela soma das unidades do mês. O rateio é mensal, por filial, com o custo real |
| **CI2** | **Mais de um driver na área.** Cada conta contábil diz por qual driver é distribuída. A conta que não diz, e o custo recebido de outra área, vão pelo driver principal. Horas e m² nunca são somados |
| **CI3** | **Destino.** Cada apontamento diz a ordem ou a área que consumiu. No mesmo driver pode haver os dois. As áreas são fechadas em ordem, e nenhuma manda para trás. O custo recebido entra no custo de quem recebeu |
| **CI4** | **Fixo e variável.** O que é fixo continua fixo quando passa para outra área |
| **CI5** | **Ociosidade.** Capacidade normal = nominal menos a sobra normal (acerto, reposição, velocidade abaixo da nominal). **A sobra normal fica sempre no custo.** O que faltar para a normal é ociosidade, e segue o parâmetro da área ou da empresa. `despesa`: o fixo é dividido pela maior das duas, unidades do mês ou capacidade normal, e o resto vai para o resultado. `custo`: o fixo é dividido só pelas unidades do mês. O ERP mostra o valor da ociosidade nos dois casos. Mês sem nenhuma unidade: vai para despesa, porque não há ordem para receber |
| **CI6** | Acima da capacidade normal, o fixo é dividido pelas unidades reais, e o custo por unidade cai |
| **CI7** | Área sem capacidade normal rateia tudo, como hoje, e o ERP avisa. Área com custo e sem nenhuma unidade no mês não fecha |
| **CI8** | **Ordem que atravessa o mês.** O driver de quantidade usa a produção de cada mês (`Mov_Ordem_Producao_Apontamento`), e não só a ordem concluída |
| **CI9** | **Coproduto.** O custo é dividido pelo percentual, pela quantidade ou pelo valor de venda. A soma dos subprodutos não passa de 100 |
| **CI10** | **Ordem que terminou antes do rateio.** Com custo médio mensal, o rateio vem antes do fechamento do médio e não há acerto. Com custo médio diário, o complemento é dividido: saldo ÷ (saldo + saídas desde a entrada) fica no estoque, e o resto vai para o custo da venda |
| **CI11** | Perda anormal sai do custo da ordem pelo custo do material e do trabalho já feito, e vira despesa |
| **CI12** | A soma do que foi para ordens, áreas, despesa e ociosidade é igual ao custo da área, sem sobrar centavo. O centavo que sobra da divisão vai para a maior fração |

25.5. Regras de montagem, lote e plano

| **Nº** | **Regra** |
|---|---|
| **MO1** | Produto com número de série tem uma `Mov_Producao_Unidade` por peça. O número nasce antes da linha |
| **MO2** | A ordem abre com os componentes comuns e os dos opcionais escolhidos. Um por grupo |
| **MO3** | Componente que também é fabricado gera ordem filha |
| **MO4** | **Recall.** A busca parte do lote ou da peça, sobe por todas as ordens e unidades e termina na nota e no cliente |
| **LQ1** | Lote em quarentena, reprovado ou bloqueado não sai para produção nem para venda |
| **LQ2** | O lote só é liberado com todos os ensaios obrigatórios aprovados |
| **LQ3** | Entre quilo e litro vale a densidade do lote. Sem ela, vale o fator do produto |
| **LQ4** | Quantidade a usar = quantidade da receita × teor padrão ÷ teor do lote, dentro da tolerância da receita |
| **LQ5** | O lote misturado herda a validade mais curta |
| **PP1** | **Plano nivelado.** Produz por mês o menor valor constante que nunca deixa faltar, dentro da capacidade. Se a capacidade não alcança, o ERP diz em que mês falta e quanto |
| **PP2** | **Necessidade de material.** O plano aprovado abre a estrutura até a matéria-prima, desconta o estoque e o que já vem, e volta no tempo o prazo de cada nível |
| **PP3** | Quando chega um pedido, ele consome a previsão do mês. Os dois não somam |
| **PP4** | Depois do fim da temporada, a sobra é avaliada pelo destino dela: próxima temporada, liquidação ou destruição |

26\. Anexo --- Documento 412: regras para atender montadora, química e safra (revisão 115)

| **Nº** | **Regra** |
|---|---|
| **ED1** | O arquivo do programa é lido na ordem do horário dele. O mais novo substitui o anterior do mesmo item |
| **ED2** | O programa recebido atualiza as entregas do pedido. Só a parte `congelada` gera ordem firme; o resto entra na previsão |
| **ED3** | A quantidade acumulada do cliente é comparada com a nossa, até a última nota que ele contou. Diferença vira aviso |
| **ED4** | Cancelado o programa, o cliente deve o que já foi produzido e comprado até os meses de liberação |
| **VN1** | O chassi tem 17 posições, sem as letras I, O e Q. A décima é a do ano-modelo (Resolução Contran 968/2022, arts. 3º e 5º) |
| **VN2** | Veículo sem pré-cadastro aceito não sai da fábrica |
| **CO1** | Quota do mês = quota do ano ÷ 12. O estoque máximo é um percentual dela |
| **CO2** | No faturamento direto, a montadora recolhe o ICMS próprio para o Estado dela e o da substituição para o Estado da concessionária |
| **PQ1** | O mapa sai todo mês, mesmo sem movimento. Quantidade em quilo ou litro, com a densidade e a concentração do lote |
| **PQ2** | Estoque do mês anterior, mais entradas, menos saídas e usos, tem de bater com o estoque. Se não bate, o arquivo não sai |
| **RS1** | Resíduo só sai com manifesto. Sem o certificado de destinação, a carga continua em aberto |
| **TP1** | Temporário: até 180 dias, mais 90, contados todos os dias. Para voltar à mesma empresa, espera 90 dias (Lei 6.019, art. 10) |

27\. Anexo --- Documento 413: confecção (revisão 115)

27.1. Ficha técnica


Cad_Produto_Modelo_Material

A ficha técnica do modelo. Um item vale para todas as cores e tamanhos, e só a diferença é escrita.

*Vigência: não.*

*Único: (ID_Produto_Modelo, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Modelo_Material** | *identificador* | --- |
| **ID_Produto_Modelo** | *referência (Cad_Produto_Modelo)* | --- |
| **Sequencia** | *número* | --- |
| **Descricao** | *texto (150)* | Tecido do corpo, botão, linha. |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | Vazio quando muda com a cor. |
| **Quantidade** | *número* | Por peça, no tamanho padrão. |
| **ID_Unidade_Medida** | *referência (Cad_Unidade_Medida)* | --- |
| **Vai_Para_O_Corte** | *booleano* | Verdadeiro no tecido. O aviamento vai direto para a costura. |
| **ID_Fase** | *referência (Cad_Estrutura_Producao_Fase), opcional* | --- |

Cad_Produto_Modelo_Material_Variacao

O que muda por cor, por tamanho ou pelos dois.

*Vigência: não.*

*Único: (ID_Modelo_Material, ID_Cor, ID_Grade_Tamanho_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Modelo_Material_Variacao** | *identificador* | --- |
| **ID_Modelo_Material** | *referência (Cad_Produto_Modelo_Material)* | --- |
| **ID_Cor** | *referência (Cad_Cor), opcional* | --- |
| **ID_Grade_Tamanho_Item** | *referência (Cad_Grade_Tamanho_Item), opcional* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico), opcional* | O tecido desta cor. |
| **Quantidade** | *número, opcional* | O consumo deste tamanho. |

Cad_Produto_Modelo_Operacao

A sequência de costura, com o tempo de cada operação.

*Vigência: não.*

*Único: (ID_Produto_Modelo, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Modelo_Operacao** | *identificador* | --- |
| **ID_Produto_Modelo** | *referência (Cad_Produto_Modelo)* | --- |
| **Sequencia** | *número* | --- |
| **Descricao** | *texto (150)* | --- |
| **ID_Area_Producao** | *referência (Cad_Area_Producao)* | Corte, estamparia, costura, acabamento. A área que não está no roteiro do modelo não recebe a peça nem manda custo para ela (CF10). |
| **ID_Cor** | *referência (Cad_Cor), opcional* | Só nesta cor. A estampa pode existir na camisa branca e não na preta. Vazio vale para todas. |
| **Modo** | *enumeração {conjunto, peca_a_peca}* | `conjunto`: muitas peças de uma vez, como o corte. `peca_a_peca`: uma por uma, como a costura. |
| **Minutos_Fixos** | *número, opcional* | De cada execução, seja qual for a quantidade: o preparo e a passada. |
| **Minutos_Por_Folha** | *número, opcional* | No corte: estender cada folha. |
| **Minutos_Padrao** | *número, opcional* | De cada peça. É também a unidade do driver de rateio. |
| **Valor_Faccao** | *número, opcional* | O que se paga por peça quando é feita fora. |

27.2. Corte


Mov_Ordem_Corte

Um corte junta várias cores e tamanhos do mesmo modelo.

*Vigência: não.*

*Único: (ID_Filial, Codigo).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Ordem_Corte** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **Codigo** | *código (30)* | --- |
| **ID_Produto_Modelo** | *referência (Cad_Produto_Modelo)* | --- |
| **ID_Modelo_Material** | *referência (Cad_Produto_Modelo_Material), opcional* | O tecido cortado. |
| **Data_Corte** | *data, opcional* | --- |
| **Status** | *enumeração {planejada, em_corte, cortada, cancelada}* | --- |

Mov_Ordem_Corte_Risco

Cada risco: o desenho dos moldes sobre o tecido.

*Vigência: não.*

*Único: (ID_Ordem_Corte, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Corte_Risco** | *identificador* | --- |
| **ID_Ordem_Corte** | *referência (Mov_Ordem_Corte)* | --- |
| **Sequencia** | *número* | --- |
| **Comprimento** | *número* | Em metros. |
| **Largura** | *número* | Em metros. O rolo mais estreito não serve. |
| **Percentual_Aproveitamento** | *número, opcional* | O que o programa de encaixe informou. |
| **Folhas_Maximas** | *número, opcional* | A altura que a máquina corta neste tecido. |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O arquivo do risco. |

Mov_Ordem_Corte_Risco_Tamanho

Quantas vezes cada tamanho aparece no risco.

*Vigência: não.*

*Único: (ID_Corte_Risco, ID_Grade_Tamanho_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Corte_Risco_Tamanho** | *identificador* | --- |
| **ID_Corte_Risco** | *referência (Mov_Ordem_Corte_Risco)* | --- |
| **ID_Grade_Tamanho_Item** | *referência (Cad_Grade_Tamanho_Item)* | --- |
| **Repeticoes** | *número* | Peças deste tamanho por folha. |

Mov_Ordem_Corte_Rolo

Cada rolo estendido na mesa. Folhas × repetições = peças.

*Vigência: não.*

*Único: (ID_Corte_Risco, ID_Lote).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Corte_Rolo** | *identificador* | --- |
| **ID_Corte_Risco** | *referência (Mov_Ordem_Corte_Risco)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto)* | O rolo. |
| **ID_Cor** | *referência (Cad_Cor)* | --- |
| **Folhas** | *número* | --- |
| **Quantidade_Baixada** | *número* | Metros que saíram do rolo. |
| **Quantidade_Sobra** | *número* | Metros que voltaram, ou retalho. |
| **Destino_Sobra** | *enumeração {estoque, retalho, perda}, opcional* | --- |
| **ID_Movimento_Estoque_Item** | *referência (Mov_Estoque_Movimento_Item), opcional* | Revisão 115 (documento 415): a saída do rolo (LG5). |

Mov_Corte_Pacote

O pacote de peças cortadas que vai para a costura: uma cor, um tamanho, uma tonalidade.

*Vigência: não.*

*Único: (ID_Ordem_Corte, Numero_Pacote).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Corte_Pacote** | *identificador* | --- |
| **ID_Ordem_Corte** | *referência (Mov_Ordem_Corte)* | --- |
| **Numero_Pacote** | *número* | --- |
| **ID_OP** | *referência (Mov_Ordem_Producao), opcional* | --- |
| **ID_Cor** | *referência (Cad_Cor)* | --- |
| **ID_Grade_Tamanho_Item** | *referência (Cad_Grade_Tamanho_Item)* | --- |
| **ID_Lote** | *referência (Cad_Lote_Produto)* | De que rolo saiu. |
| **Quantidade** | *número* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase), opcional* | Onde está agora. |

Mov_Corte_Pacote_Movimento

Por onde o pacote passou: área, pessoa e quantas peças saíram boas. É o que diz onde está cada peça.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Pacote_Movimento** | *identificador* | --- |
| **ID_Corte_Pacote** | *referência (Mov_Corte_Pacote)* | --- |
| **ID_Modelo_Operacao** | *referência (Cad_Produto_Modelo_Operacao), opcional* | --- |
| **ID_Area_Producao** | *referência (Cad_Area_Producao)* | --- |
| **ID_Participante_Operador** | *referência (Cad_Participante), opcional* | Quem fez. |
| **Data_Hora_Entrada** | *data/hora* | --- |
| **Data_Hora_Saida** | *data/hora, opcional* | Vazio: ainda está na área. |
| **Quantidade_Boa** | *número, opcional* | --- |
| **Quantidade_Segunda** | *número, opcional* | --- |
| **Quantidade_Refazer** | *número, opcional* | --- |
| **Quantidade_Perdida** | *número, opcional* | --- |

Mov_Producao_Execucao_Conjunta

Uma passada só que serve a várias ordens: um corte com cinco cores e seis tamanhos são trinta ordens e **um** bloco na agenda.

*Vigência: não.*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Execucao_Conjunta** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **ID_Area_Producao** | *referência (Cad_Area_Producao)* | --- |
| **ID_Ativo_Imobilizado** | *referência (Cad_Ativo_Imobilizado), opcional* | A máquina. |
| **ID_Ordem_Corte** | *referência (Mov_Ordem_Corte), opcional* | --- |
| **Data_Hora_Inicio** | *data/hora* | --- |
| **Data_Hora_Fim** | *data/hora, opcional* | --- |
| **Minutos** | *número, opcional* | O tempo da passada, uma vez só. |
| **Status** | *enumeração {planejada, em_andamento, concluida, cancelada}* | --- |

Mov_Producao_Execucao_Conjunta_Fase

As ordens que entraram na passada, e a parte de cada uma.

*Vigência: não.*

*Único: (ID_Execucao_Conjunta, ID_Fase_OP).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Execucao_Conjunta_Fase** | *identificador* | --- |
| **ID_Execucao_Conjunta** | *referência (Mov_Producao_Execucao_Conjunta)* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase)* | --- |
| **Quantidade** | *número* | Peças desta ordem. |
| **Minutos_Rateados** | *número, opcional* | Os minutos da passada na proporção das peças. É a unidade que entra no driver da área. |

27.3. Facção


Cad_Faccao

A oficina que costura para a empresa.

*Vigência: sim.*

*Único: (ID_Empresa, ID_Participante, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Faccao** | *identificador* | --- |
| **ID_Faccao_Versao** | *identificador da versão* | Revisão 115 (documento 416): chave primária da versão (tabela física Cad_Faccao_Versao). ID_Faccao é a identidade, e é ela que as outras tabelas apontam. Sem isto, mudar uma data deixava os registros antigos presos à versão velha. |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **ID_Participante** | *referência (Cad_Participante)* | --- |
| **Capacidade_Minutos_Dia** | *número, opcional* | Na mesma unidade das operações. |
| **Data_Ultima_Visita** | *data, opcional* | --- |
| **Data_Validade_Habilitacao** | *data* | Sem habilitação válida, não recebe serviço (CF7). |
| **Situacao** | *enumeração {habilitada, suspensa, recusada}* | --- |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O relatório da visita e as certidões. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Faccao_Acerto

A conta de peças e de dinheiro, nos dois sentidos: a facção que contratamos e a facção que fazemos para outra marca.

*Vigência: não.*

*Único: (ID_Fase_OP, Sentido, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Faccao_Acerto** | *identificador* | --- |
| **ID_Fase_OP** | *referência (Mov_Ordem_Producao_Fase)* | --- |
| **Sentido** | *enumeração {contratada, prestada}* | `prestada`: as peças são do cliente, e nós cobramos a costura. |
| **ID_Faccao** | *referência (Cad_Faccao), opcional* | Na contratada. |
| **ID_Participante_Encomendante** | *referência (Cad_Participante), opcional* | Na prestada: o dono das peças. |
| **Sequencia** | *número* | --- |
| **Data_Envio** | *data* | --- |
| **Data_Limite_Fiscal** | *data, opcional* | O último dia para voltar sem pagar o ICMS. O prazo é de cada Estado. |
| **Quantidade_Enviada** | *número* | --- |
| **Data_Retorno** | *data, opcional* | --- |
| **Quantidade_Primeira** | *número, opcional* | --- |
| **Quantidade_Segunda** | *número, opcional* | --- |
| **Quantidade_Refazer** | *número, opcional* | Volta para a facção sem pagar de novo. |
| **Quantidade_Perdida** | *número, opcional* | --- |
| **Valor_Unitario** | *número* | --- |
| **Valor_Desconto** | *número, opcional* | Peça perdida ou estragada. |
| **Valor_Pagar** | *número, opcional* | --- |
| **ID_Titulo** | *referência (Mov_Titulo), opcional* | --- |

27.4. Regras CF1 a CF15

| **Nº** | **Regra** |
|---|---|
| **CF1** | O modelo gera os produtos: um por cor e tamanho escolhidos. Cada um com o seu código, GTIN, saldo e preço |
| **CF2** | A ficha é do modelo. O ERP monta a estrutura de cada produto: vale a variação de cor **e** tamanho; depois a de tamanho; depois a de cor; depois o item geral |
| **CF3** | **Corte.** Peças de cada cor e tamanho = folhas da cor × repetições do tamanho no risco. As folhas não passam da altura máxima, e o rolo não pode ser mais estreito que o risco |
| **CF4** | **Tonalidade.** Um pacote tem peças de um tingimento só |
| **CF5** | **Custo do tecido.** O valor baixado, menos a sobra que voltou, é dividido pelas peças em **metros da ficha**: peça de cada tamanho × consumo dela. O GG paga mais tecido que o P |
| **CF6** | **Facção.** Enviadas = primeira + segunda + refazer + perdidas. Se não fecha, o acerto não é pago |
| **CF7** | Facção sem habilitação válida não recebe serviço novo |
| **CF8** | **Etiqueta.** Sem composição somando 100 em cada parte, país e os cinco cuidados, o modelo não é aprovado |
| **CF9** | **Grade fechada.** O pedido abre um item por produto. Entregar a caixa incompleta exige aceite |
| **CF10** | **Roteiro.** Cada modelo diz por quais áreas passa. Sem operação de estamparia, a ordem não tem essa fase, e a estamparia não manda custo para ela |
| **CF11** | **Em conjunto.** Tempo da passada = minutos fixos + minutos por folha × folhas + minutos por peça × peças. É um bloco só na agenda. Os minutos são divididos entre as ordens pela quantidade de peças |
| **CF12** | **Peça a peça.** Tempo = minutos por peça × peças ÷ pessoas ou máquinas iguais. Cada pacote anda sozinho: a costura começa antes de todo o corte acabar |
| **CF13** | A soma das peças boas, de segunda, a refazer e perdidas que saem de uma área não passa das que entraram |
| **CF14** | **Facção que prestamos.** O tecido e as peças são do cliente e não entram no nosso custo nem no nosso saldo. O trabalho e o aviamento nosso ficam em elaboração até a nota de retorno, e então vão para o **custo do serviço prestado** |
| **CF15** | As duas produções, própria e para terceiros, usam as mesmas áreas. O driver em unidades divide o custo entre as duas |

28\. Anexo --- Documento 420: garantia do produto (revisão 117)


Cad_Garantia_Politica

O que a empresa promete: prazo, uso, o que cobre e quando começa.

*Vigência: sim.*

*Único: (ID_Empresa, Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Politica** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Codigo** | *código (30)* | --- |
| **Nome** | *texto (150)* | --- |
| **Tipo** | *enumeração {legal, contratual, estendida}* | `legal` vale por lei, mesmo sem papel. `contratual` é a do certificado e soma com a legal. `estendida` é vendida (GA2). |
| **Meses** | *número* | --- |
| **Limite_Uso** | *número, opcional* | Vale o que acabar primeiro: o tempo ou o uso. |
| **Unidade_Uso** | *enumeração {km, horas, ciclos}, opcional* | --- |
| **Garantidor** | *enumeração {propria, seguradora}* | Quem paga o conserto. `seguradora`: a empresa só vende o bilhete e ganha comissão (GS1). |
| **ID_Participante_Seguradora** | *referência (Cad_Participante), opcional* | Só em `seguradora`. |
| **Inicio_Contagem** | *enumeração {emissao_nota, entrega, instalacao}* | A lei conta da entrega (Código de Defesa do Consumidor, art. 26, § 1º). |
| **Cobre_Peca** | *booleano* | --- |
| **Cobre_Mao_Obra** | *booleano* | --- |
| **Cobre_Deslocamento** | *booleano* | --- |
| **Dias_Conserto** | *número, opcional* | Vazio: o parâmetro. A lei aceita combinar de 7 a 180 dias. |
| **Servico_Alem_Do_Defeito** | *booleano* | Verdadeiro: além de consertar defeito, faz revisão ou atende mau uso. Vira receita própria, como a vendida (CPC 47). |
| **ID_Documento** | *referência (Cad_Documento), opcional* | O termo escrito que vai com o produto (Código de Defesa do Consumidor, art. 50). |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Garantia_Classe

Produtos com garantia e defeitos parecidos. A provisão é feita por classe, e não peça por peça (CPC 25, item 24).

*Vigência: sim.*

*Único: (ID_Empresa, Codigo, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Classe** | *identificador* | --- |
| **ID_Empresa** | *referência (Cad_Empresa)* | --- |
| **Codigo** | *código (30)* | --- |
| **Nome** | *texto (150)* | --- |
| **Metodo** | *enumeração {historico, valor_esperado, percentual_receita}* | GA7. |
| **Meses_Historico** | *número, opcional* | Só em `historico`: até quantos meses para trás. |
| **Custo_Unitario_Inicial** | *número, opcional* | Quanto se espera gastar por unidade, enquanto não há história. |
| **Percentual_Receita** | *número, opcional* | Só em `percentual_receita`. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Cad_Garantia_Classe_Faixa

No valor esperado: que parte dos produtos dá cada defeito, e quanto custa.

*Vigência: não.*

*Único: (ID_Garantia_Classe, Sequencia).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Classe_Faixa** | *identificador* | --- |
| **ID_Garantia_Classe** | *referência (Cad_Garantia_Classe)* | --- |
| **Sequencia** | *número* | --- |
| **Descricao** | *texto (150)* | Sem defeito, defeito pequeno, defeito grande. |
| **Percentual** | *número* | A soma das faixas é 100. |
| **Custo_Unitario** | *número* | --- |

Cad_Garantia_Politica_Produto

Que garantia cada produto tem, e em que classe ele entra.

*Vigência: sim.*

*Único: (ID_Garantia_Politica, ID_Produto_Servico, ID_Participante_Cliente, Vigencia_Inicio).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Politica_Produto** | *identificador* | --- |
| **ID_Garantia_Politica** | *referência (Cad_Garantia_Politica)* | --- |
| **ID_Produto_Servico** | *referência (Cad_Produto_Servico)* | --- |
| **ID_Garantia_Classe** | *referência (Cad_Garantia_Classe), opcional* | Obrigatória na garantia que se provisiona. Vazia na vendida. |
| **ID_Participante_Cliente** | *referência (Cad_Participante), opcional* | Cliente com garantia combinada em contrato. Vazio: vale para todos. |
| **Vigencia_Inicio** | *data* | Primeiro dia em que esta versão vale. |
| **Vigencia_Fim** | *data* | Último dia (inclusive); 31/12/9999 quando aberta. |
| **Motivo_Vigencia** | *texto, opcional* | Por que esta versão foi criada. |

Mov_Garantia_Cobertura

A garantia de cada venda. Nasce com a nota.

*Vigência: não.*

*Único: (ID_Nota_Fiscal_Saida_Item, ID_Garantia_Politica, ID_Producao_Unidade).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Cobertura** | *identificador* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **ID_Garantia_Politica** | *referência (Cad_Garantia_Politica)* | --- |
| **ID_Garantia_Classe** | *referência (Cad_Garantia_Classe), opcional* | --- |
| **ID_Nota_Fiscal_Saida_Item** | *referência (Mov_Nota_Fiscal_Saida_Item)* | A venda do produto. |
| **ID_Producao_Unidade** | *referência (Mov_Producao_Unidade), opcional* | Produto com número de série: uma linha por unidade. |
| **ID_Equipamento** | *referência (Cad_Equipamento), opcional* | --- |
| **Quantidade** | *número* | --- |
| **Quantidade_Devolvida** | *número* | Produto devolvido sai da garantia e da provisão. |
| **Data_Inicio** | *data, opcional* | Vazia até a entrega ou a instalação, quando a política conta delas. |
| **Data_Fim** | *data, opcional* | --- |
| **ID_Item_Nota_Garantia** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | Só na vendida: o item da nota que cobrou a garantia. |
| **ID_Apropriacao_Mensal** | *referência (Cad_Apropriacao_Mensal), opcional* | Só na vendida: a receita, mês a mês (GA11). |
| **Situacao** | *enumeração {aguardando_inicio, vigente, vencida, cancelada}* | --- |

Mov_Garantia_Seguro

O bilhete de garantia estendida vendido em nome da seguradora. O prêmio não é nosso.

*Vigência: não.*

*Único: (ID_Participante_Seguradora, Numero_Bilhete).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Seguro** | *identificador* | --- |
| **ID_Garantia_Cobertura** | *referência (Mov_Garantia_Cobertura)* | --- |
| **ID_Filial** | *referência (Cad_Filial)* | --- |
| **ID_Participante_Seguradora** | *referência (Cad_Participante)* | --- |
| **Numero_Bilhete** | *código (40)* | --- |
| **Data_Venda** | *data* | --- |
| **Data_Aceite_Cliente** | *data/hora* | O cliente aceitou o seguro à parte da compra (Resolução CNSP 431, art. 13). |
| **Valor_Premio** | *número* | Recebido do cliente. Vai para uma conta a repassar. |
| **Valor_Comissao** | *número* | Esta é a nossa receita. Aparece no bilhete (Resolução CNSP 431, art. 10). |
| **Data_Limite_Repasse** | *data* | Do contrato com a seguradora. A norma não fixa prazo. |
| **ID_Titulo_Repasse** | *referência (Mov_Titulo), opcional* | O que devemos à seguradora. |
| **ID_Titulo_Comissao** | *referência (Mov_Titulo), opcional* | Vazio quando a comissão é descontada do repasse. |
| **Data_Cancelamento** | *data, opcional* | --- |
| **Valor_Devolvido** | *número, opcional* | --- |
| **Situacao** | *enumeração {vendido, repassado, cancelado}* | --- |

Mov_Garantia_Peca_Defeituosa

A peça que saiu do produto do cliente. Fica no local de estoque do tipo `garantia` até voltar ao fabricante.

*Vigência: não.*

*Único: (ID_Ordem_Servico_Item).*

| **Campo** | **Tipo lógico** | **Descrição / regra** |
|--------------------|----------------------------|----------------------------------------|
| **ID_Garantia_Peca** | *identificador* | --- |
| **ID_Ordem_Servico_Item** | *referência (Mov_Ordem_Servico_Item)* | --- |
| **Quantidade** | *número* | --- |
| **Valor_Atribuido** | *número* | 10% do preço da peça nova, por parâmetro (GA12). |
| **ID_Participante_Fabricante** | *referência (Cad_Participante), opcional* | --- |
| **ID_Nota_Item_Entrada** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | A nota de entrada, que é nossa. Pode ser uma por mês. |
| **ID_Nota_Item_Remessa** | *referência (Mov_Nota_Fiscal_Saida_Item), opcional* | A volta ao fabricante. |
| **Data_Limite_Isencao** | *data, opcional* | Até aqui a remessa sai sem ICMS. |
| **Situacao** | *enumeração {aguardando_nota, em_estoque, remetida, descartada}* | --- |

28.1. Regras GA1 a GA16 e GS1 a GS5

| **Nº** | **Regra** |
|---|---|
| **GA1** | A parte nasce **desligada**: módulo `garantia_produto`, por empresa. A garantia da obra continua na regra OB44, à parte |
| **GA2** | **Quem consertar defeito não vende nada a mais:** a garantia da lei e a do certificado viram **provisão** (CPC 25). A **vendida**, ou a que faz mais que consertar defeito, é **receita do período de cobertura** (CPC 47) |
| **GA3** | A cobertura nasce com a nota, pela política do produto. A do contrato do cliente vence a geral. Produto sem política: o ERP avisa e usa só a garantia da lei |
| **GA4** | Qualquer produto pode ter ordem de serviço, com ou sem número de série. Sem número, a pessoa aponta a nota ou o lote |
| **GA5** | O prazo do conserto corre desde a abertura. O ERP avisa antes. Passou: o cliente escolhe entre outro produto, o dinheiro ou o desconto |
| **GA6** | Mau uso ou fim do prazo **não** baixam a provisão: o conserto é cobrado. O texto que o cliente vê segue a regra PC2 |
| **GA7** | **Três jeitos de estimar**, por classe. `historico`: quanto cada safra de venda gastou em cada mês de vida, por unidade. `valor_esperado`: a chance de cada defeito vezes o custo. `percentual_receita`: uma parte da venda. O ERP mostra o gasto real ao lado, para a pessoa rever |
| **GA8** | A provisão do fim do mês é o que ainda se espera gastar com o que foi vendido e segue na garantia. O ERP refaz a conta todo mês. A diferença vai ao resultado |
| **GA9** | O gasto baixa a provisão da safra a que pertence. O que passar dela vai direto ao resultado. **Outro gasto nunca usa esta provisão** (CPC 25, itens 61 e 62) |
| **GA10** | Parte que vence depois de 12 meses fica no não circulante. O desconto a valor presente só entra se o efeito for relevante, por parâmetro |
| **GA11** | A garantia vendida começa a virar receita quando a do certificado acaba, em partes iguais por mês, salvo outra forma escolhida |
| **GA12** | **Peça com defeito:** nota de entrada sem ICMS por 10% do preço da nova, com a ordem de serviço e o certificado. A volta ao fabricante é isenta até 30 dias depois do fim da garantia. Regra por Estado. Veículo segue convênio próprio, que não vale no Paraná |
| **GA13** | A ordem de serviço **reserva** a peça no estoque. Sem peça, o ERP cria a sugestão de compra ou de produção. A peça com defeito fica em local que não conta no disponível |
| **GA14** | O produto ou a peça que vai ao cliente entra no **painel da expedição** e na rota; o que ele devolve entra na **coleta** |
| **GA15** | **Fornecedor que paga a parte dele:** o valor vira ativo separado, só quando é praticamente certo, e nunca maior que a provisão (CPC 25, itens 53 a 58) |
| **GA16** | **Imposto de renda:** a provisão é somada ao lucro, e o gasto real é excluído quando acontece (Lei 9.249, art. 13, I; Cosit 169/2025). O ERP lança na Parte B sozinho |
| **GS1** | **Garantia estendida de seguradora:** a loja é representante da seguradora e precisa de contrato com ela (Resolução CNSP 431, art. 18). O conserto é da seguradora: não há provisão nossa |
| **GS2** | O prêmio recebido **não é receita**. Fica a repassar. A receita é a comissão |
| **GS3** | O cliente aceita à parte, e o ERP não deixa a compra depender do seguro. Preço do produto e do seguro saem separados (arts. 13 e 17) |
| **GS4** | O repasse vira título a pagar, com a data do contrato. O ERP avisa quando passa |
| **GS5** | Cancelou: devolve ao cliente e estorna a comissão, conforme o contrato |
